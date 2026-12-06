"""Build and verify the 100-question, 4-category MAGA retrieval benchmark v2.

Categories (25 queries each, 100 total):
  - english_keyword:  English terminology / tactic / pattern keyword queries
  - chinese_keyword:  Chinese terminology / tactic / pattern keyword queries
  - english_scenario: Multi-aspect English software architecture scenario questions
  - chinese_scenario: Multi-aspect Chinese software architecture scenario questions

Every ground-truth slide label is verified against the live PPTX course shelf.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from server.chapters import ChapterStore, meaningful_text

VIRT = "chapter-4b0013e9c968"

# 25 core concepts spanning the 19-chapter curriculum -> 25 English + 25 Chinese keyword queries
KEYWORD_CONCEPTS = [
    {
        "concept": "heartbeat",
        "en": "heartbeat",
        "zh": "心跳检测",
        "relevant": [
            ("chapter-5", 17, 2), ("chapter-5", 18, 2),
            ("chapter-5", 10, 1), ("chapter-5", 16, 1),
        ],
    },
    {
        "concept": "ping_echo",
        "en": "ping echo",
        "zh": "回声探测",
        "relevant": [
            ("chapter-5", 15, 2),
            ("chapter-5", 16, 1), ("chapter-13", 84, 1), ("chapter-13", 85, 1),
        ],
    },
    {
        "concept": "active_redundancy",
        "en": "active redundancy",
        "zh": "主动冗余",
        "relevant": [
            ("chapter-5", 24, 2), ("chapter-14", 10, 2),
            ("chapter-5", 26, 1), ("chapter-5", 39, 1),
        ],
    },
    {
        "concept": "passive_redundancy",
        "en": "passive redundancy",
        "zh": "被动冗余",
        "relevant": [
            ("chapter-5", 25, 2), ("chapter-14", 10, 2),
            ("chapter-5", 26, 1), ("chapter-5", 39, 1),
        ],
    },
    {
        "concept": "rollback",
        "en": "rollback",
        "zh": "状态回滚",
        "relevant": [
            ("chapter-5", 27, 2),
            ("chapter-5", 24, 1), ("chapter-5", 29, 1), ("chapter-5", 39, 1),
        ],
    },
    {
        "concept": "degradation",
        "en": "degradation",
        "zh": "服务降级",
        "relevant": [
            ("chapter-5", 31, 2),
            ("chapter-5", 32, 1), ("chapter-5", 39, 1),
        ],
    },
    {
        "concept": "voting_tmr",
        "en": "triple modular redundancy voting",
        "zh": "三模冗余投票",
        "relevant": [
            ("chapter-5", 22, 2), ("chapter-5", 23, 2),
            ("chapter-5", 39, 1),
        ],
    },
    {
        "concept": "semantic_interoperability",
        "en": "semantic interoperability",
        "zh": "语义互操作性",
        "relevant": [
            ("chapter-6", 2, 2), ("chapter-6", 3, 2),
            ("chapter-6", 4, 1), ("chapter-6", 41, 1),
        ],
    },
    {
        "concept": "service_discovery",
        "en": "service discovery",
        "zh": "服务发现",
        "relevant": [
            ("chapter-6", 22, 2), ("chapter-6", 23, 2), ("chapter-6", 28, 2), ("chapter-6", 29, 2),
            ("chapter-6", 6, 1), ("chapter-6", 13, 1), ("chapter-6", 16, 1), ("chapter-6", 35, 1),
        ],
    },
    {
        "concept": "encapsulation",
        "en": "encapsulate",
        "zh": "封装接口",
        "relevant": [
            ("chapter-7", 29, 2),
            ("chapter-7", 26, 1), ("chapter-7", 31, 1), ("chapter-7", 62, 1),
        ],
    },
    {
        "concept": "defer_binding",
        "en": "defer binding",
        "zh": "延迟绑定",
        "relevant": [
            ("chapter-7", 41, 2), ("chapter-7", 42, 2),
            ("chapter-4", 24, 1), ("chapter-7", 62, 1),
        ],
    },
    {
        "concept": "cohesion_coupling",
        "en": "increase cohesion",
        "zh": "高内聚低耦合",
        "relevant": [
            ("chapter-7", 26, 2), ("chapter-7", 27, 2), ("chapter-7", 28, 2),
            ("chapter-7", 29, 1), ("chapter-7", 62, 1),
        ],
    },
    {
        "concept": "publish_subscribe",
        "en": "publish subscribe",
        "zh": "发布订阅模式",
        "relevant": [
            ("chapter-7", 45, 2), ("chapter-7", 46, 2), ("chapter-7", 51, 2), ("chapter-13", 21, 2),
            ("chapter-7", 43, 1), ("chapter-7", 52, 1), ("chapter-7", 56, 1), ("chapter-7", 60, 1),
        ],
    },
    {
        "concept": "increase_concurrency",
        "en": "increase concurrency",
        "zh": "提高并发性",
        "relevant": [
            ("chapter-8", 29, 2),
            ("chapter-8", 28, 1), ("chapter-8", 30, 1), ("chapter-1", 58, 1),
        ],
    },
    {
        "concept": "data_caching",
        "en": "data caching",
        "zh": "数据缓存",
        "relevant": [
            ("chapter-8", 32, 2),
            ("chapter-8", 28, 1), ("chapter-8", 30, 1),
        ],
    },
    {
        "concept": "task_scheduling",
        "en": "task scheduling",
        "zh": "任务调度策略",
        "relevant": [
            ("chapter-8", 33, 2), ("chapter-8", 39, 2), ("chapter-8", 43, 2), ("chapter-8", 57, 2),
            ("chapter-8", 44, 1), ("chapter-8", 45, 1), ("chapter-8", 58, 1),
        ],
    },
    {
        "concept": "authenticate_authorize",
        "en": "authenticate authorize actors",
        "zh": "身份认证与授权",
        "relevant": [
            ("chapter-9", 29, 2), ("chapter-9", 30, 2),
            ("chapter-9", 5, 1), ("chapter-9", 37, 1),
        ],
    },
    {
        "concept": "encrypt_data",
        "en": "encrypt data",
        "zh": "数据加密",
        "relevant": [
            ("chapter-9", 32, 2),
            ("chapter-9", 3, 1), ("chapter-9", 27, 1), ("chapter-9", 37, 1),
        ],
    },
    {
        "concept": "record_playback",
        "en": "record playback",
        "zh": "录制与回放",
        "relevant": [
            ("chapter-10", 16, 2),
            ("chapter-10", 14, 1), ("chapter-10", 17, 1), ("chapter-10", 24, 1),
        ],
    },
    {
        "concept": "layered_pattern",
        "en": "layered pattern",
        "zh": "分层架构模式",
        "relevant": [
            ("chapter-13", 8, 2), ("chapter-13", 9, 2), ("chapter-13", 11, 2),
            ("chapter-13", 13, 1), ("chapter-1", 50, 1), ("chapter-1", 84, 1),
        ],
    },
    {
        "concept": "broker_pattern",
        "en": "broker pattern",
        "zh": "代理架构模式",
        "relevant": [
            ("chapter-13", 15, 2), ("chapter-13", 17, 2), ("chapter-13", 18, 2),
            ("chapter-13", 20, 1), ("chapter-7", 31, 1),
        ],
    },
    {
        "concept": "pipe_and_filter",
        "en": "pipe and filter",
        "zh": "管道过滤器模式",
        "relevant": [
            ("chapter-13", 36, 2), ("chapter-13", 37, 2), ("chapter-13", 38, 2),
        ],
    },
    {
        "concept": "utility_tree",
        "en": "utility tree",
        "zh": "效用树",
        "relevant": [
            ("chapter-16", 24, 2), ("chapter-16", 25, 2), ("chapter-16", 26, 2),
            ("chapter-16", 27, 1), ("chapter-21", 21, 1), ("chapter-16", 38, 1),
        ],
    },
    {
        "concept": "atam",
        "en": "ATAM",
        "zh": "架构权衡分析法",
        "relevant": [
            ("chapter-21", 8, 2), ("chapter-21", 9, 2), ("chapter-21", 13, 2), ("chapter-21", 17, 2),
            ("chapter-21", 20, 1), ("chapter-21", 22, 1), ("chapter-21", 25, 1), ("chapter-21", 33, 1),
        ],
    },
    {
        "concept": "container_virtualization",
        "en": "container virtual machine hypervisor",
        "zh": "容器虚拟化",
        "relevant": [
            (VIRT, 18, 2), (VIRT, 19, 2), (VIRT, 20, 2), (VIRT, 23, 2),
            (VIRT, 6, 1), (VIRT, 7, 1), (VIRT, 28, 1),
        ],
    },
]

from benchmark_v2_scenarios import SCENARIOS

def merge_relevant(aspects):
    best = {}
    for asp in aspects:
        for ch, sl, gr in asp["slides"]:
            key = (ch, sl)
            if key not in best or gr > best[key]:
                best[key] = gr
    return [{"chapterId": ch, "slide": sl, "grade": gr}
            for (ch, sl), gr in sorted(best.items())]


def main():
    store = ChapterStore(ROOT / "book", ROOT / "data" / "slides")
    assert len(KEYWORD_CONCEPTS) == 25, len(KEYWORD_CONCEPTS)
    assert len(SCENARIOS) == 25, len(SCENARIOS)

    queries = []
    # 1 & 2: english_keyword (25) + chinese_keyword (25)
    for item in KEYWORD_CONCEPTS:
        rel = [{"chapterId": ch, "slide": sl, "grade": gr} for ch, sl, gr in item["relevant"]]
        asp = [{"name": item["concept"], "relevant": rel}]
        queries.append({
            "id": f"kw-{item['concept']}-en",
            "concept": item["concept"],
            "category": "english_keyword",
            "query": item["en"],
            "englishQuery": item["en"],
            "aspects": asp,
            "relevant": rel,
        })
        queries.append({
            "id": f"kw-{item['concept']}-zh",
            "concept": item["concept"],
            "category": "chinese_keyword",
            "query": item["zh"],
            "englishQuery": item["en"],
            "aspects": asp,
            "relevant": rel,
        })

    # 3 & 4: english_scenario (25) + chinese_scenario (25)
    for item in SCENARIOS:
        rel = merge_relevant(item["aspects"])
        asps = [
            {
                "name": a["name"],
                "relevant": [{"chapterId": ch, "slide": sl, "grade": gr} for ch, sl, gr in a["slides"]],
            }
            for a in item["aspects"]
        ]
        queries.append({
            "id": f"{item['concept']}-en",
            "concept": item["concept"],
            "category": "english_scenario",
            "query": item["en"],
            "englishQuery": item["en"],
            "aspects": asps,
            "relevant": rel,
        })
        queries.append({
            "id": f"{item['concept']}-zh",
            "concept": item["concept"],
            "category": "chinese_scenario",
            "query": item["zh"],
            "englishQuery": item["en"],
            "aspects": asps,
            "relevant": rel,
        })

    # Verify every single slide reference exists and has non-empty content
    empty_warnings = []
    for q in queries:
        for r in q["relevant"]:
            ch = store.read(r["chapterId"])
            assert 1 <= r["slide"] <= ch.slideCount, f"Out of range: {q['id']} -> {r}"
            slide = ch.slides[r["slide"] - 1]
            txt = meaningful_text(slide.text)
            if len(txt) < 10:
                empty_warnings.append((q["id"], r["chapterId"], r["slide"], slide.title))

    assert len(queries) == 100
    counts = {}
    for q in queries:
        counts[q["category"]] = counts.get(q["category"], 0) + 1

    payload = {
        "version": 2,
        "date": "2026-12-06",
        "description": (
            "100-question 4-category retrieval benchmark grounded in all 19 MAGA course PPTX decks "
            "(823 slides). 25 English keywords, 25 paired Chinese keywords, 25 multi-aspect English "
            "scenarios, and 25 paired multi-aspect Chinese scenarios."
        ),
        "labels": {
            "grade2": "Primary slide directly defining or explaining the target concept, tactic, or pattern.",
            "grade1": "Supporting slide with related context, example, summary, or adjacent tactic.",
            "aspects": "For multi-aspect scenarios, each distinct architectural direction has its own labeled relevant slides to measure multi-direction coverage.",
        },
        "categories": {
            "english_keyword": "英文关键词",
            "chinese_keyword": "中文关键词",
            "english_scenario": "英文场景题",
            "chinese_scenario": "中文场景题",
        },
        "queries": queries,
    }

    out = ROOT / "docs" / "fixtures" / "retrieval-benchmark-v2-100.json"
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Wrote:", out)
    print("Category counts:", counts)
    print("Empty slide warnings:", len(empty_warnings))
    for w in empty_warnings[:15]:
        print("  WARN:", w)


if __name__ == "__main__":
    main()
