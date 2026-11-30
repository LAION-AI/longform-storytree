"""Fleet-wide status scanner for Clean-Gold Audit -> Uniform QA -> 3x48 MMB-48 Corruption."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .story_loader import REPO_ROOT, discover_completed_stories, load_story


def scan_fleet_benchmark_status(
    repo_root: Path = REPO_ROOT,
    benchmarks_root: Path | None = None,
) -> dict[str, Any]:
    broot = benchmarks_root or (repo_root / "benchmarks")
    broot.mkdir(parents=True, exist_ok=True)
    discovered = discover_completed_stories(repo_root, min_rpg_beats=320)

    rows: list[dict[str, Any]] = []
    totals = {
        "total_stories": len(discovered),
        "series_count": 0,
        "rpg_count": 0,
        "total_words": 0,
        "total_estimated_tokens": 0,
        "clean_gold_verified": 0,
        "qa_96_ready": 0,
        "mmb_3x48_ready": 0,
    }

    for entry in discovered:
        st = load_story(entry["story_id"], repo_root)
        sid = st.story_id
        sdir = broot / sid
        cg_meta_path = sdir / "clean_gold" / "clean_gold_meta.json"
        qa_val_path = sdir / "track_a_qa" / "qa_validation_report.json"
        mmb_rep_path = sdir / "track_b_mmb48" / "private_gold" / "corruption_report.json"

        cg_status = "PENDING_TIER2_AUDIT"
        if cg_meta_path.is_file():
            cg_status = json.loads(cg_meta_path.read_text(encoding="utf-8")).get("audit_status", cg_status)
        elif st.story_format == "rpg" and (st.source_dir / "FORENSIC_MMB48_AUDIT_REPORT.md").is_file():
            cg_status = "PRIOR_1M_AUDIT_REVERIFY"

        qa_ok = qa_val_path.is_file() and bool(json.loads(qa_val_path.read_text(encoding="utf-8")).get("ok"))
        mmb_ok = mmb_rep_path.is_file() and bool(json.loads(mmb_rep_path.read_text(encoding="utf-8")).get("ok"))

        if st.story_format == "series":
            totals["series_count"] += 1
        else:
            totals["rpg_count"] += 1
        totals["total_words"] += st.words
        totals["total_estimated_tokens"] += st.estimated_tokens
        if cg_status == "CLEAN_GOLD_VERIFIED":
            totals["clean_gold_verified"] += 1
        if qa_ok:
            totals["qa_96_ready"] += 1
        if mmb_ok:
            totals["mmb_3x48_ready"] += 1

        rows.append({
            "story_id": sid,
            "story_format": st.story_format,
            "cohort": st.cohort,
            "units": len(st.units),
            "words": st.words,
            "estimated_tokens": st.estimated_tokens,
            "is_dual_ledger": st.is_dual_ledger,
            "clean_gold_sha256": st.sha256[:16],
            "clean_gold_status": cg_status,
            "track_a_qa_ready": qa_ok,
            "track_b_mmb_3x48_ready": mmb_ok,
        })

    out = {"summary": totals, "stories": rows}
    (broot / "fleet_benchmark_status.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return out


if __name__ == "__main__":
    res = scan_fleet_benchmark_status()
    print(json.dumps(res["summary"], indent=2))
