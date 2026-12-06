"""Render accuracy-only SVG charts and Markdown summary tables for MAGA 100-question v2 benchmark."""

import argparse
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CATEGORIES = [
    "english_keyword",
    "chinese_keyword",
    "english_scenario",
    "chinese_scenario",
    "ALL",
]
CAT_LABELS = {
    "english_keyword": "英文关键词 (25)",
    "chinese_keyword": "中文关键词 (25)",
    "english_scenario": "英文场景题 (25)",
    "chinese_scenario": "中文场景题 (25)",
    "ALL": "全部题目 (100)",
}
CAT_SHORT = {
    "english_keyword": "英文关键词",
    "chinese_keyword": "中文关键词",
    "english_scenario": "英文场景题",
    "chinese_scenario": "中文场景题",
    "ALL": "总平均",
}
SERIES = [
    {"key": "baseline", "name": "标准检索", "color": "#2F6FED", "cls": "s1"},
    {"key": "llm_assisted", "name": "AI 增强检索", "color": "#E67E22", "cls": "s2"},
    {"key": "hybrid", "name": "混合检索", "color": "#16A085", "cls": "s3"},
]

STYLE = """
  .bg { fill: #ffffff; }
  .ink { fill: #1a2233; }
  .sub { fill: #526075; }
  .muted { fill: #7f8ea3; }
  .grid { stroke: #e5eaf2; stroke-width: 1; }
  .axis { stroke: #b8c4d6; stroke-width: 1.2; }
  .divider { stroke: #d3dce8; stroke-width: 1; stroke-dasharray: 4 3; }
  .s1 { fill: #2F6FED; }
  .s2 { fill: #E67E22; }
  .s3 { fill: #16A085; }
  .s1t { fill: #2457BD; font-weight: 600; }
  .s2t { fill: #C06312; font-weight: 600; }
  .s3t { fill: #0F7B66; font-weight: 600; }
  text { font-family: "Microsoft YaHei", "PingFang SC", "Segoe UI", system-ui, sans-serif; }
"""


def esc(v):
    return html.escape(str(v), quote=True)


def bar_path(x, y, w, h, r=4):
    if h <= 0.5:
        return ""
    r = min(r, h, w / 2)
    return (
        f"M{x:.1f},{y + h:.1f} V{y + r:.1f} "
        f"Q{x:.1f},{y:.1f} {x + r:.1f},{y:.1f} "
        f"H{x + w - r:.1f} Q{x + w:.1f},{y:.1f} "
        f"{x + w:.1f},{y + r:.1f} V{y + h:.1f} Z"
    )


def render_grouped_chart(title, subtitle, metric_key, data, out_path, as_pct=True):
    width, height = 880, 440
    left, right, top, bottom = 68, 28, 108, 64
    plot_w = width - left - right
    plot_h = height - top - bottom

    agg = data["aggregates"]
    groups = CATEGORIES
    n_groups = len(groups)
    n_series = len(SERIES)
    group_w = plot_w / n_groups
    bar_w = 34
    gap = 6
    cluster_w = n_series * bar_w + (n_series - 1) * gap

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title)}">',
        f"<style>{STYLE}</style>",
        f'<rect class="bg" x="0" y="0" width="{width}" height="{height}" rx="12"/>',
        f'<text class="ink" x="32" y="36" font-size="19" font-weight="700">{esc(title)}</text>',
        f'<text class="sub" x="32" y="58" font-size="12.5">{esc(subtitle)}</text>',
    ]

    # Legend
    lx = 32
    ly = 84
    for s in SERIES:
        parts.append(f'<rect class="{s["cls"]}" x="{lx}" y="{ly - 10}" width="12" height="12" rx="3"/>')
        parts.append(f'<text class="sub" x="{lx + 18}" y="{ly}" font-size="13" font-weight="600">{esc(s["name"])}</text>')
        lx += 36 + len(s["name"]) * 15

    # Y-axis grid & ticks
    for t in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0):
        y = top + plot_h - t * plot_h
        cls = "axis" if t == 0.0 else "grid"
        parts.append(f'<line class="{cls}" x1="{left}" y1="{y:.1f}" x2="{left + plot_w}" y2="{y:.1f}"/>')
        label = f"{int(round(t * 100))}%" if as_pct else f"{t:.1f}"
        parts.append(f'<text class="muted" x="{left - 10}" y="{y + 4:.1f}" font-size="11.5" text-anchor="end">{label}</text>')

    # Divider before ALL
    div_x = left + 4 * group_w
    parts.append(f'<line class="divider" x1="{div_x:.1f}" y1="{top - 8}" x2="{div_x:.1f}" y2="{top + plot_h}"/>')

    # Bars
    for gi, cat in enumerate(groups):
        gx = left + gi * group_w
        start_x = gx + (group_w - cluster_w) / 2
        for si, s in enumerate(SERIES):
            val = agg[f"{s['key']}|{cat}"][metric_key]
            h = max(0.0, min(1.0, val) * plot_h)
            x = start_x + si * (bar_w + gap)
            y = top + plot_h - h
            text_val = f"{val * 100:.1f}%" if as_pct else f"{val:.3f}"
            parts.append(f'<path class="{s["cls"]}" d="{bar_path(x, y, bar_w, h)}"/>')
            parts.append(
                f'<text class="{s["cls"]}t" x="{x + bar_w / 2:.1f}" y="{max(top - 4, y - 6):.1f}" '
                f'font-size="10.5" text-anchor="middle">{text_val}</text>'
            )
        font_w = "700" if cat == "ALL" else "600"
        parts.append(
            f'<text class="ink" x="{gx + group_w / 2:.1f}" y="{top + plot_h + 26}" '
            f'font-size="13" font-weight="{font_w}" text-anchor="middle">{esc(CAT_LABELS[cat])}</text>'
        )

    parts.append("</svg>")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(parts), encoding="utf-8")


def build_markdown(data):
    agg = data["aggregates"]
    meta = data["meta"]
    lines = [
        "# MAGA 检索准确率评测结果（100 题四分类）",
        "",
        f"- 测试集：`{meta['fixture']}`（共 {meta['queries']} 题，每类 25 题；Top-{meta['k']} 来源上限）",
        f"- 课件索引：{meta['index']['pages']} 页（全书 19 份 PPTX，向量模型 `{meta['index']['model']}`）",
        f"- 大模型：`{meta['llmModel']}`，AI 增强策略版本：`{meta['plannerVersion']}`",
        "",
        "## 一、核心准确率总览（按题目类型 × 检索策略）",
        "",
        "| 题目类型 | 检索策略 | nDCG@8（排序准确率） | 方向覆盖率 Aspect@8 | 全方向命中率 | Recall@8（召回率） | Hit@8（命中率） | MRR | 规划回退 |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for cat in CATEGORIES:
        for s in SERIES:
            a = agg[f"{s['key']}|{cat}"]
            lines.append(
                f"| {CAT_LABELS[cat]} | {s['name']} | "
                f"{a['ndcg@8']*100:.1f}% ({a['ndcg@8']:.3f}) | "
                f"{a['aspect@8']*100:.1f}% | "
                f"{a['full_aspect@8']*100:.1f}% | "
                f"{a['recall@8']*100:.1f}% | "
                f"{a['hit@8']*100:.1f}% | "
                f"{a['mrr']:.3f} | "
                f"{a['fallbacks']} |"
            )

    lines += [
        "",
        "## 二、各题型最优策略对照（按 nDCG@8 / 方向覆盖率）",
        "",
        "| 题目类型 | 标准检索 nDCG@8 | AI 增强 nDCG@8 | 混合检索 nDCG@8 | 标准 方向覆盖 | AI 增强 方向覆盖 | 混合 方向覆盖 |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for cat in CATEGORIES:
        b = agg[f"baseline|{cat}"]
        l = agg[f"llm_assisted|{cat}"]
        h = agg[f"hybrid|{cat}"]
        lines.append(
            f"| {CAT_LABELS[cat]} | {b['ndcg@8']*100:.1f}% | {l['ndcg@8']*100:.1f}% | {h['ndcg@8']*100:.1f}% | "
            f"{b['aspect@8']*100:.1f}% | {l['aspect@8']*100:.1f}% | {h['aspect@8']*100:.1f}% |"
        )
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path,
                        default=ROOT / "docs/evaluation/results/retrieval-benchmark-v2-100.json")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "docs/evaluation")
    args = parser.parse_args()

    data = json.loads(args.results.read_text(encoding="utf-8"))
    charts_dir = args.out_dir / "charts"

    render_grouped_chart(
        "四类题目检索排序准确率对比（nDCG@8）",
        "100 道测试题（每类 25 题）· 全书 823 页课件 · Top-8 来源排序质量，越高越准确",
        "ndcg@8", data, charts_dir / "v2-ndcg8.svg", as_pct=True,
    )
    render_grouped_chart(
        "四类题目回答方向覆盖准确率对比（Aspect@8）",
        "100 道测试题 · 关键词题为 Top-8 命中率，多方向场景题为所需架构方向覆盖比例，越高越好",
        "aspect@8", data, charts_dir / "v2-aspect8.svg", as_pct=True,
    )
    render_grouped_chart(
        "四类题目核心课件页召回率对比（Recall@8）",
        "100 道测试题 · 前 8 个检索结果召回的标准答案课件页占比，越高越好",
        "recall@8", data, charts_dir / "v2-recall8.svg", as_pct=True,
    )
    render_grouped_chart(
        "四类题目 Top-8 命中率对比（Hit@8）",
        "100 道测试题 · 前 8 个检索结果至少命中 1 页核心课件的题目比例，越高越好",
        "hit@8", data, charts_dir / "v2-hit8.svg", as_pct=True,
    )

    md_path = args.out_dir / "generated-tables-v2.md"
    md_path.write_text(build_markdown(data), encoding="utf-8")
    print("Generated charts and", md_path)


if __name__ == "__main__":
    main()
