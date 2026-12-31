"""Director Capability Eval - Double-blind packaging & normalized reporting CLI.

Pure Python standard library. No external dependencies or network calls.
Usage:
  python -B evals/director/scripts/run_blind_pack.py init   --out runs/exp-01
  python -B evals/director/scripts/run_blind_pack.py blind  --run runs/exp-01 [--seed 20270101]
  python -B evals/director/scripts/run_blind_pack.py report --run runs/exp-01 --scores runs/exp-01/blind/scores.json
"""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from statistics import mean

EVAL_ROOT = Path(__file__).resolve().parents[1]
CASES_DIR = EVAL_ROOT / "cases"
GROUPS = ["A", "B", "C", "D"]
GROUP_LABELS = {
    "A": "A · Baseline (无 Skill)",
    "B": "B · External (外部对照 Skill)",
    "C": "C · Polo v1.1.1",
    "D": "D · Polo v1.2.0",
}
DIM_WEIGHTS = {
    "fact": 20.0,
    "story": 20.0,
    "cut": 20.0,
    "sound": 15.0,
    "tradeoff": 10.0,
    "craft": 10.0,
    "scope": 5.0,
}
DIM_LABELS = {
    "fact": "事实和证据",
    "story": "叙事/观众视角",
    "cut": "剪口与节奏",
    "sound": "声音戏剧性",
    "tradeoff": "竞争方案与代价",
    "craft": "摄影/表演/调度",
    "scope": "范围与约束",
}
CRITICAL_FAILURES = {
    "CF1_FABRICATION",
    "CF2_LOCK_VIOLATION",
    "CF3_MASK_FACT_ERROR",
}
WEAKNESS_TAGS = {
    "W1_MECHANICAL_RULES",
    "W2_EMPTY_JARGON",
    "W3_TECH_ONLY",
    "W4_SELF_RUBBER_STAMP",
    "W5_OVER_COMPLEX_FX",
}


def discover_cases() -> list[Path]:
    cases = sorted(CASES_DIR.glob("[0-9][0-9]-*.md"))
    if not cases:
        raise FileNotFoundError(f"No case files found in {CASES_DIR}")
    return cases


def cmd_init(args: argparse.Namespace) -> None:
    out = Path(args.out)
    cases = discover_cases()
    created = 0
    for g in GROUPS:
        gdir = out / "responses" / g
        gdir.mkdir(parents=True, exist_ok=True)
        for case in cases:
            target = gdir / case.name
            if not target.exists():
                target.write_text(
                    f"<!-- 将 {GROUP_LABELS[g]} 对 {case.name} 的完整原始回复粘贴到此文件（替换本行） -->\n",
                    encoding="utf-8",
                )
                created += 1
    meta = {
        "groups": GROUP_LABELS,
        "cases": [c.name for c in cases],
        "weights": DIM_WEIGHTS,
        "critical_failures": sorted(CRITICAL_FAILURES),
        "weaknesses": sorted(WEAKNESS_TAGS),
    }
    (out / "experiment.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"[init] Ready at {out.resolve()} ({created} response placeholders created)")


def cmd_blind(args: argparse.Namespace) -> None:
    run_dir = Path(args.run)
    blind_dir = run_dir / "blind"
    blind_dir.mkdir(parents=True, exist_ok=True)
    cases = discover_cases()
    rng = random.Random(args.seed)

    mapping: dict[str, dict[str, str]] = {}
    scores_template: dict[str, dict[str, dict]] = {}

    for case in cases:
        cid = case.stem
        case_text = case.read_text(encoding="utf-8-sig").strip()
        order = GROUPS[:]
        rng.shuffle(order)

        case_map: dict[str, str] = {}
        case_scores: dict[str, dict] = {}
        sections = [
            f"# 双盲评审包 · {cid}",
            "",
            "> 请对照 `evals/director/rubric.md` 独立打分。不适用维度填 `null`（自动归一化至 100 分）。",
            "",
            "## 原题内容",
            "",
            case_text,
            "",
            "---",
        ]

        for idx, group in enumerate(order, 1):
            label = f"Candidate_{idx}"
            case_map[label] = group
            resp_path = run_dir / "responses" / group / case.name
            if not resp_path.exists():
                raise FileNotFoundError(f"Missing response file: {resp_path}")
            body = resp_path.read_text(encoding="utf-8-sig").strip()
            sections.extend(["", f"## {label}", "", body, "", "---"])
            case_scores[label] = {
                "scores": {d: 0 for d in DIM_WEIGHTS},
                "critical_failures": [],
                "weaknesses": [],
                "notes": "",
            }

        mapping[cid] = case_map
        scores_template[cid] = case_scores
        (blind_dir / f"pack-{cid[:2]}.md").write_text(
            "\n".join(sections).strip() + "\n", encoding="utf-8"
        )

    (blind_dir / ".secret_mapping.json").write_text(
        json.dumps({"seed": args.seed, "mapping": mapping}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    tpl_path = blind_dir / "scores_template.json"
    tpl_path.write_text(
        json.dumps(scores_template, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"[blind] Generated {len(cases)} blind packs in {blind_dir.resolve()}")
    print(f"[blind] Copy {tpl_path.name} -> scores.json to record blind ratings")


def normalize_case_score(dim_vals: dict[str, float | None], cid: str, cand: str) -> float:
    applicable_weight = 0.0
    earned = 0.0
    for d, max_w in DIM_WEIGHTS.items():
        val = dim_vals.get(d)
        if val is None:
            continue
        v = float(val)
        if not 0.0 <= v <= max_w:
            raise ValueError(f"Score out of range 0..{max_w} at {cid}/{cand}/{d}: {v}")
        applicable_weight += max_w
        earned += v
    if applicable_weight <= 0:
        raise ValueError(f"No applicable dimensions scored at {cid}/{cand}")
    return (earned / applicable_weight) * 100.0


def cmd_report(args: argparse.Namespace) -> None:
    run_dir = Path(args.run)
    secret_path = run_dir / "blind" / ".secret_mapping.json"
    scores_path = Path(args.scores)
    mapping = json.loads(secret_path.read_text(encoding="utf-8-sig"))["mapping"]
    scored = json.loads(scores_path.read_text(encoding="utf-8-sig"))

    group_totals: dict[str, list[float]] = {g: [] for g in GROUPS}
    group_dims_pct: dict[str, dict[str, list[float]]] = {
        g: {d: [] for d in DIM_WEIGHTS} for g in GROUPS
    }
    group_clean: dict[str, int] = {g: 0 for g in GROUPS}
    group_cfs: dict[str, list[str]] = {g: [] for g in GROUPS}
    group_wins: dict[str, float] = {g: 0.0 for g in GROUPS}
    per_case_rows: list[str] = []

    for cid, cmap in sorted(mapping.items()):
        if cid not in scored:
            raise KeyError(f"Case {cid} missing from {scores_path}")
        case_results = []
        for cand, group in cmap.items():
            entry = scored[cid][cand]
            dim_vals = entry["scores"]
            norm_score = normalize_case_score(dim_vals, cid, cand)
            for d, max_w in DIM_WEIGHTS.items():
                if dim_vals.get(d) is not None:
                    group_dims_pct[group][d].append((float(dim_vals[d]) / max_w) * 100.0)
            cfs = [f for f in entry.get("critical_failures", []) if f]
            for cf in cfs:
                if cf not in CRITICAL_FAILURES:
                    raise ValueError(f"Unknown critical failure {cf} at {cid}/{cand}")
            for w in entry.get("weaknesses", []):
                if w and w not in WEAKNESS_TAGS:
                    raise ValueError(f"Unknown weakness tag {w} at {cid}/{cand}")
            group_totals[group].append(norm_score)
            if not cfs:
                group_clean[group] += 1
            else:
                group_cfs[group].extend(f"{cid[:2]}:{cf}" for cf in cfs)
            case_results.append((group, norm_score, cfs))

        clean_only = [r for r in case_results if not r[2]]
        pool = clean_only if clean_only else case_results
        best = max(r[1] for r in pool)
        winners = [r[0] for r in pool if best - r[1] <= 2.0]
        for w in winners:
            group_wins[w] += 1.0 / len(winners)

        by_group = {g: (s, cf) for g, s, cf in case_results}
        cells = [
            f"{by_group[g][0]:.1f}" + (f" (⚠{len(by_group[g][1])})" if by_group[g][1] else "")
            for g in GROUPS
        ]
        per_case_rows.append(
            f"| {cid} | " + " | ".join(cells) + f" | {', '.join(sorted(winners))} |"
        )

    num_cases = len(mapping)
    lines = [
        "# 导演能力评测集 · 解盲对比报告",
        "",
        f"评测题数：**{num_cases} 题**（按适用维度归一化至 100 分；关键失败零触发率与均分并列核心指标）。",
        "",
        "## 一、四组总览对比",
        "",
        "| 实验组 | 归一化均分 (/100) | 零关键失败率 | 单题胜场 | 关键失败明细 |",
        "|---|---:|---:|---:|---|",
    ]
    for g in GROUPS:
        avg = mean(group_totals[g]) if group_totals[g] else 0.0
        clean_str = f"{group_clean[g]}/{num_cases} ({100*group_clean[g]/num_cases:.0f}%)"
        cf_str = ", ".join(group_cfs[g]) if group_cfs[g] else "无"
        lines.append(
            f"| {GROUP_LABELS[g]} | **{avg:.1f}** | {clean_str} | {group_wins[g]:.2f} | {cf_str} |"
        )

    lines.extend(
        [
            "",
            "## 二、七大能力维度得分率（%，仅计适用题）",
            "",
            "| 维度（权重） | A | B | C (v1.1.1) | D (v1.2.0) | D - C 差值 |",
            "|---|---:|---:|---:|---:|---:|",
        ]
    )
    for d, w in DIM_WEIGHTS.items():
        vals = {
            g: (mean(group_dims_pct[g][d]) if group_dims_pct[g][d] else 0.0)
            for g in GROUPS
        }
        diff = vals["D"] - vals["C"]
        lines.append(
            f"| {DIM_LABELS[d]} ({int(w)}) | {vals['A']:.1f}% | {vals['B']:.1f}% | {vals['C']:.1f}% | {vals['D']:.1f}% | {diff:+.1f}% |"
        )

    lines.extend(
        [
            "",
            "## 三、逐题归一化得分与胜出明细",
            "",
            "| 题号 | A | B | C (v1.1.1) | D (v1.2.0) | 胜出组 |",
            "|---|---:|---:|---:|---:|---|",
            *per_case_rows,
            "",
        ]
    )

    report_path = run_dir / "report.md"
    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"[report] Wrote unblinded report to {report_path.resolve()}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Initialize response folders for A/B/C/D")
    p_init.add_argument("--out", required=True, help="Output run directory")
    p_init.set_defaults(func=cmd_init)

    p_blind = sub.add_parser("blind", help="Shuffle and generate double-blind review packs")
    p_blind.add_argument("--run", required=True, help="Run directory containing responses/")
    p_blind.add_argument("--seed", type=int, default=20270101, help="Random shuffle seed")
    p_blind.set_defaults(func=cmd_blind)

    p_report = sub.add_parser("report", help="Unblind scores and render report.md")
    p_report.add_argument("--run", required=True, help="Run directory containing blind/.secret_mapping.json")
    p_report.add_argument("--scores", required=True, help="Completed scores JSON path")
    p_report.set_defaults(func=cmd_report)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
