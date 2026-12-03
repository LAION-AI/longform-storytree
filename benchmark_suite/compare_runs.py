#!/usr/bin/env python3
"""Print a side-by-side StoryTree-MMB48 comparison table across multiple model runs."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
RUNS_DIR = REPO_ROOT / "runs"

DEFAULT_RUNS = [
    ("Inkling-2-Mini (26B local)", RUNS_DIR / "inkling2_mini_flagship"),
    ("Gemini 4 Neon (High)", RUNS_DIR / "neon_high_flagship"),
    ("Gemini 4 Hydrogen (High)", RUNS_DIR / "hydrogen_high_flagship"),
]


def fmt(x) -> str:
    return "-" if x is None else f"{x:.1f}%"


def main() -> None:
    targets = DEFAULT_RUNS
    if len(sys.argv) > 1:
        targets = [(Path(p).name, Path(p)) for p in sys.argv[1:]]

    print("# StoryTree-MMB48 Model Comparison\n")
    print("| Model | Story | Mode | QA graded | Balanced QA | ±CI95 | MMB F1 | Recall_q | Prec_q | NC-FPR |")
    print("|---|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for label, rdir in targets:
        pfile = rdir / "progress.json"
        if not pfile.exists():
            continue
        d = json.loads(pfile.read_text(encoding="utf-8"))
        for s in d.get("streams", []):
            a = s.get("track_a") or {}
            b = s.get("track_b") or {}
            ci = f"±{a['ci95_pct']:.1f}" if a.get("ci95_pct") is not None else "-"
            print(
                f"| {label} | `{s['story_id']}` | `{s['mode']}` | "
                f"{a.get('graded', 0)}/96 | **{fmt(a.get('qa_macro_balanced_pct'))}** | {ci} | "
                f"{fmt(b.get('mmb_f1_pct'))} | {fmt(b.get('recall_q_pct'))} | "
                f"{fmt(b.get('precision_q_pct'))} | {fmt(b.get('negative_control_fpr_pct'))} |"
            )


if __name__ == "__main__":
    main()
