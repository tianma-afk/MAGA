"""Evaluate MAGA's 3 retrieval strategies on the 100-question 4-category benchmark v2.

Strategies (all evaluated at K=8, the product source budget):
  1. baseline     - Standard lexical search (search_all)
  2. llm_assisted - AI-enhanced search (split scenario into architectural directions,
                    run standard search per direction, merge round-robin)
  3. hybrid       - Hybrid RAG search (LLM English translation + FTS5 BM25 + Jina cosine)

Outputs real accuracy metrics (no fabricated values) across the 4 categories:
  - english_keyword  (英文关键词, 25)
  - chinese_keyword  (中文关键词, 25)
  - english_scenario (英文场景题, 25)
  - chinese_scenario (中文场景题, 25)
"""

import argparse
import asyncio
import csv
import json
import os
import sqlite3
import sys
import time
from pathlib import Path

# Fix httpx parsing bug on bare ::1 in Windows NO_PROXY while keeping proxy routing intact.
os.environ["NO_PROXY"] = ",".join(
    p for p in os.environ.get("NO_PROXY", "").split(",") if p.strip() not in ("::1", "[::1]")
)

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from dotenv import load_dotenv

load_dotenv(ROOT / ".env")

from eval_metrics import hit_at_k, mean, ndcg_at_k, recall_at_k, reciprocal_rank
from server.chapters import ChapterStore
from server.design_planner import PROMPT_HASH, PROMPT_VERSION, plan_sources
from server.design_sources import legacy_sources
from server.hybrid_search import hybrid_search
from server.models import DesignScenarioRequest
from server.search import search_all

TOP_K = 8
CATEGORIES = ["english_keyword", "chinese_keyword", "english_scenario", "chinese_scenario"]
STRATEGIES = ["baseline", "llm_assisted", "hybrid"]


def aspect_coverage(ranked, aspects, k=TOP_K):
    top = set(ranked[:k])
    if not aspects:
        return 0.0, 0.0
    covered = 0
    for asp in aspects:
        expected = {(item["chapterId"], item["slide"]) for item in asp["relevant"] if item["grade"] > 0}
        if top & expected:
            covered += 1
    frac = covered / len(aspects)
    full = 1.0 if covered == len(aspects) else 0.0
    return frac, full


def score_case(pages, case, k=TOP_K):
    relevant = {(item["chapterId"], item["slide"]): item["grade"] for item in case["relevant"]}
    asp_cov, full_cov = aspect_coverage(pages, case.get("aspects", []), k)
    return {
        "ndcg@8": ndcg_at_k(pages, relevant, k),
        "recall@8": recall_at_k(pages, relevant, k),
        "hit@8": hit_at_k(pages, relevant, k),
        "mrr": reciprocal_rank(pages, relevant),
        "aspect@8": asp_cov,
        "full_aspect@8": full_cov,
    }


def run_baseline(store, query):
    resp = search_all(store, query, TOP_K)
    pages = [(r.chapterId, r.slide) for r in resp.results]
    return pages, {}


async def run_llm_assisted(store, query):
    req = DesignScenarioRequest(title="课程检索评测", scenario=query, requirements="")
    sources, info = await plan_sources(store, req, query, legacy_sources, None)
    pages = [(s["chapterId"], s["slide"]) for s in sources][:TOP_K]
    return pages, {
        "fallback": info.get("mode") != "normal",
        "reason": info.get("reason"),
        "queries": info.get("queries", []),
        "plan": info.get("plan"),
    }


def run_hybrid_sync(query):
    last_err = None
    for attempt in range(3):
        try:
            resp = hybrid_search(query, TOP_K)
            pages = [(r.chapterId, r.slide) for r in resp.results]
            return pages, {}
        except Exception as exc:
            last_err = exc
            time.sleep(0.8 * (attempt + 1))
    raise last_err


async def eval_one(sem, store, case, strategy):
    async with sem:
        try:
            if strategy == "baseline":
                pages, diag = await asyncio.to_thread(run_baseline, store, case["query"])
            elif strategy == "llm_assisted":
                pages, diag = await run_llm_assisted(store, case["query"])
            else:
                pages, diag = await asyncio.to_thread(run_hybrid_sync, case["query"])
            metrics = score_case(pages, case, TOP_K)
            row = {
                "id": case["id"],
                "strategy": strategy,
                "category": case["category"],
                "concept": case["concept"],
                "query": case["query"],
                "ranked": [{"chapterId": c, "slide": s} for c, s in pages],
                "error": None,
                "diagnostics": diag,
                "metrics": metrics,
            }
        except Exception as exc:
            row = {
                "id": case["id"],
                "strategy": strategy,
                "category": case["category"],
                "concept": case["concept"],
                "query": case["query"],
                "ranked": [],
                "error": f"{type(exc).__name__}: {exc}"[:240],
                "diagnostics": {"fallback": None},
                "metrics": {
                    "ndcg@8": 0.0, "recall@8": 0.0, "hit@8": 0.0,
                    "mrr": 0.0, "aspect@8": 0.0, "full_aspect@8": 0.0,
                },
            }
        print(
            f"[{row['category']:<16}] {row['id']:<34} {strategy:<12} "
            f"nDCG={row['metrics']['ndcg@8']:.3f} Asp={row['metrics']['aspect@8']:.2f} "
            f"Hit={row['metrics']['hit@8']:.0f}"
            + (f" ERR={row['error'][:40]}" if row["error"] else ""),
            flush=True,
        )
        return row


def aggregate(rows):
    groups = {}
    for row in rows:
        for cat in (row["category"], "ALL"):
            groups.setdefault((row["strategy"], cat), []).append(row)
    out = {}
    for (strategy, cat), items in sorted(groups.items()):
        out[f"{strategy}|{cat}"] = {
            "strategy": strategy,
            "category": cat,
            "count": len(items),
            "errors": sum(bool(r["error"]) for r in items),
            "fallbacks": sum(bool(r["diagnostics"].get("fallback")) for r in items),
            "ndcg@8": round(mean(r["metrics"]["ndcg@8"] for r in items), 4),
            "recall@8": round(mean(r["metrics"]["recall@8"] for r in items), 4),
            "hit@8": round(mean(r["metrics"]["hit@8"] for r in items), 4),
            "mrr": round(mean(r["metrics"]["mrr"] for r in items), 4),
            "aspect@8": round(mean(r["metrics"]["aspect@8"] for r in items), 4),
            "full_aspect@8": round(mean(r["metrics"]["full_aspect@8"] for r in items), 4),
        }
    return out


def index_info():
    p = ROOT / "data" / "retrieval" / "index.sqlite3"
    if not p.is_file():
        return {"pages": 0, "model": None}
    with sqlite3.connect(p) as conn:
        cnt = conn.execute("SELECT COUNT(*) FROM slides").fetchone()[0]
        m = conn.execute("SELECT model FROM slides LIMIT 1").fetchone()
    return {"pages": cnt, "model": m[0] if m else None}


async def run_all(store, cases, strategies, concurrency):
    rows = []
    # Preload all 19 chapters in main thread so worker threads hit cache cleanly
    for cid in store.files():
        store.read(cid)
    sem = asyncio.Semaphore(concurrency)
    tasks = []
    for case in cases:
        for strategy in strategies:
            tasks.append(eval_one(sem, store, case, strategy))
    rows = await asyncio.gather(*tasks)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=Path,
                        default=ROOT / "docs/fixtures/retrieval-benchmark-v2-100.json")
    parser.add_argument("--output", type=Path,
                        default=ROOT / "docs/evaluation/results/retrieval-benchmark-v2-100.json")
    parser.add_argument("--csv", type=Path,
                        default=ROOT / "docs/evaluation/results/retrieval-benchmark-v2-100.csv")
    parser.add_argument("--concurrency", type=int, default=6)
    parser.add_argument("--max-queries", type=int, default=0)
    parser.add_argument("--rerun-strategy", default="",
                        help="If set, re-run only this strategy and merge into existing --output JSON.")
    args = parser.parse_args()

    fixture = json.loads(args.cases.read_text(encoding="utf-8"))
    cases = fixture["queries"][:args.max_queries or None]
    store = ChapterStore(ROOT / "book", ROOT / "data" / "slides")

    t0 = time.time()
    if args.rerun_strategy:
        existing = json.loads(args.output.read_text(encoding="utf-8"))
        kept = [r for r in existing["rows"] if r["strategy"] != args.rerun_strategy]
        new_rows = asyncio.run(run_all(store, cases, [args.rerun_strategy], args.concurrency))
        rows = kept + new_rows
    else:
        rows = asyncio.run(run_all(store, cases, STRATEGIES, args.concurrency))
    elapsed = round(time.time() - t0, 1)

    agg = aggregate(rows)
    report = {
        "meta": {
            "generatedAt": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
            "elapsedSec": elapsed,
            "fixture": str(args.cases.relative_to(ROOT)),
            "queries": len(cases),
            "k": TOP_K,
            "llmModel": os.getenv("LLM_MODEL"),
            "plannerVersion": PROMPT_VERSION,
            "plannerPromptHash": PROMPT_HASH,
            "index": index_info(),
            "categories": fixture["categories"],
        },
        "aggregates": agg,
        "rows": rows,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")

    with args.csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "category", "concept", "strategy", "ndcg@8", "recall@8",
                         "hit@8", "aspect@8", "full_aspect@8", "mrr", "fallback", "error", "planned_queries"])
        for r in rows:
            m = r["metrics"]
            writer.writerow([
                r["id"], r["category"], r["concept"], r["strategy"],
                f"{m['ndcg@8']:.4f}", f"{m['recall@8']:.4f}", f"{m['hit@8']:.4f}",
                f"{m['aspect@8']:.4f}", f"{m['full_aspect@8']:.4f}", f"{m['mrr']:.4f}",
                r["diagnostics"].get("fallback", ""),
                r["error"] or "",
                " | ".join(r["diagnostics"].get("queries", [])[:-1]) if r["strategy"] == "llm_assisted" else "",
            ])

    print(f"\n=== SUMMARY ({len(cases)} queries, {elapsed}s) ===")
    for cat in CATEGORIES + ["ALL"]:
        print(f"\nCategory: {cat}")
        for strat in STRATEGIES:
            a = agg[f"{strat}|{cat}"]
            print(f"  {strat:<13} nDCG@8={a['ndcg@8']:.3f}  Aspect@8={a['aspect@8']:.3f}  "
                  f"FullAsp={a['full_aspect@8']:.3f}  Recall@8={a['recall@8']:.3f}  "
                  f"Hit@8={a['hit@8']:.3f}  MRR={a['mrr']:.3f}  fb={a['fallbacks']} err={a['errors']}")


if __name__ == "__main__":
    main()
