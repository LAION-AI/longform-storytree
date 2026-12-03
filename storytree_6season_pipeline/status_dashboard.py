#!/usr/bin/env python3
"""Generate live protocol report (`series_6season/FLEET_PROTOCOL_REPORT.md` & `fleet_status.json`)."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from storytree_6season_pipeline.tier4_engine import (  # noqa: E402
    SERIES_6S_ROOT,
    SERIES_CATALOG,
    episode_file_path,
)


def build_fleet_protocol_report(root: Path = SERIES_6S_ROOT) -> dict[str, Any]:
    root.mkdir(parents=True, exist_ok=True)
    broot = REPO_ROOT / "benchmarks"
    rows: list[dict[str, Any]] = []
    tot_eps = 0
    tot_words = 0

    for sid, meta in SERIES_CATALOG.items():
        sdir = root / sid
        t0_p = sdir / "tier0_master_bible.json"
        t2_rec_p = sdir / "tier2_season_recaps.json"
        t2_ext_p = sdir / "tier2_episode_extracts.jsonl"
        proto_p = sdir / "protocol_log.jsonl"

        bible_ready = False
        if t0_p.exists():
            t0 = json.loads(t0_p.read_text(encoding="utf-8"))
            bible_ready = len(t0.get("season_arcs") or []) >= 6 and len(t0.get("long_range_seeds") or []) >= 6

        season_counts: dict[str, int] = {}
        ep_count = 0
        words = 0
        for s in range(1, 7):
            c = 0
            for e in range(1, 11):
                p = episode_file_path(sdir, s, e)
                if p.exists():
                    c += 1
                    ep_count += 1
                    words += len(p.read_text(encoding="utf-8").split())
            season_counts[f"S{s}"] = c

        sealed_seasons = 0
        if t2_rec_p.exists():
            sealed_seasons = len(json.loads(t2_rec_p.read_text(encoding="utf-8")))
        extracts = 0
        if t2_ext_p.exists():
            extracts = sum(1 for ln in t2_ext_p.read_text(encoding="utf-8").splitlines() if ln.strip())
        events = 0
        if proto_p.exists():
            events = sum(1 for ln in proto_p.read_text(encoding="utf-8").splitlines() if ln.strip())

        cg_meta = broot / sid / "clean_gold" / "clean_gold_meta.json"
        qa_rep = broot / sid / "track_a_qa" / "qa_validation_report.json"
        mmb_rep = broot / sid / "track_b_mmb48" / "private_gold" / "corruption_report.json"
        cg_ok = cg_meta.exists() and json.loads(cg_meta.read_text(encoding="utf-8")).get("audit_status") == "CLEAN_GOLD_VERIFIED"
        qa_data = json.loads(qa_rep.read_text(encoding="utf-8")) if qa_rep.exists() else {}
        qa_ok = bool(qa_data.get("ok"))
        qa_count = int(qa_data.get("total_items", 0)) if qa_ok else 0
        mmb_data = json.loads(mmb_rep.read_text(encoding="utf-8")) if mmb_rep.exists() else {}
        mmb_ok = bool(mmb_data.get("ok"))
        mmb_count = int(mmb_data.get("generator_failure_count", 0)) if mmb_ok else 0

        tot_eps += ep_count
        tot_words += words
        rows.append({
            "series_id": sid,
            "title": meta["title"],
            "style": meta["style"],
            "rating": meta["rating"],
            "bible_ready": bible_ready,
            "episodes_done": ep_count,
            "episodes_target": 60,
            "season_counts": season_counts,
            "sealed_seasons": sealed_seasons,
            "tier2_extracts": extracts,
            "words": words,
            "est_gemini_tokens": int(round(words * 1.58)),
            "clean_gold_verified": cg_ok,
            "track_a_ok": qa_ok,
            "track_a_count": qa_count,
            "track_b_ok": mmb_ok,
            "track_b_count": mmb_count,
            "protocol_events": events,
        })

    doc = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "total_series": len(rows),
        "total_episodes_done": tot_eps,
        "total_episodes_target": len(rows) * 60,
        "total_words": tot_words,
        "total_est_gemini_tokens": int(round(tot_words * 1.58)),
        "series": rows,
    }
    (root / "fleet_status.json").write_text(json.dumps(doc, indent=2, ensure_ascii=False), encoding="utf-8")

    md = [
        "# StoryTree 4-Tier 6-Season Fleet Protocol Report",
        "",
        f"- Updated: `{doc['updated_at']}`",
        f"- Total Episodes: **{tot_eps} / {len(rows) * 60}** | Total Words: **{tot_words:,}** | Est. Gemini Tokens: **~{doc['total_est_gemini_tokens']:,}**",
        "",
        "| Series ID | Style | Bible | Episodes | S1-S6 Sealed | Words | ~Gemini Tok | Gate-0 | Track-A QA | Track-B MMB-48 | Log Events |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in rows:
        qa_cell = f"{r['track_a_count']} QA" if r["track_a_ok"] else "-"
        mmb_cell = f"{r['track_b_count']}/48" if r["track_b_ok"] else "-"
        md.append(
            f"| `{r['series_id']}` | {r['style'].split('(')[0].strip()} | "
            f"{'OK' if r['bible_ready'] else '-'} | {r['episodes_done']}/60 | {r['sealed_seasons']}/6 | "
            f"{r['words']:,} | ~{r['est_gemini_tokens']:,} | "
            f"{'CLEAN_GOLD' if r['clean_gold_verified'] else '-'} | "
            f"{qa_cell} | {mmb_cell} | {r['protocol_events']} |"
        )
    (root / "FLEET_PROTOCOL_REPORT.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return doc


if __name__ == "__main__":
    res = build_fleet_protocol_report()
    print(json.dumps({k: v for k, v in res.items() if k != "series"}, indent=2))
