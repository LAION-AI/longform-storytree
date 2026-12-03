#!/usr/bin/env python3
"""Fleet Status & Protocol Report Generator for the 5 x 800k-Token Long-Form RPG Games."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from rpg_800k_pipeline.tier4_rpg_engine import RPG_800K_ROOT, RPG_CATALOG  # noqa: E402


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        return []
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


def build_rpg_fleet_status(root: Path = RPG_800K_ROOT, benchmarks_root: Path = REPO_ROOT / "benchmarks") -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    total_sessions = 0
    total_beats = 0
    total_vis_words = 0
    total_sim_words = 0

    for rid, cfg in RPG_CATALOG.items():
        rdir = root / rid
        bible_ok = (rdir / "tier0_campaign_bible.json").is_file()
        exts = _read_jsonl(rdir / "tier2_session_extracts.jsonl")
        beats = _read_jsonl(rdir / "beats.jsonl")
        recaps_path = rdir / "tier2_season_recaps.json"
        recaps = json.loads(recaps_path.read_text(encoding="utf-8")) if recaps_path.is_file() else {}
        logs = _read_jsonl(rdir / "protocol_log.jsonl")

        n_sess = len(exts)
        n_beats = len(beats)
        vis_w = sum(int(b.get("visible_words", 0)) for b in beats)
        sim_w = sum(int(b.get("stripped_simulation_words", 0)) for b in beats)
        sealed = len(recaps)

        # Benchmark stage checks
        bdir = benchmarks_root / rid
        cg_meta = bdir / "clean_gold" / "clean_gold_meta.json"
        gate0 = "-"
        if cg_meta.is_file():
            m = json.loads(cg_meta.read_text(encoding="utf-8"))
            if m.get("audit_status") == "CLEAN_GOLD_VERIFIED":
                gate0 = "CLEAN_GOLD"

        qa_rep = bdir / "track_a_qa" / "qa_validation_report.json"
        track_a = "-"
        if qa_rep.is_file():
            q = json.loads(qa_rep.read_text(encoding="utf-8"))
            if q.get("ok") and int(q.get("total_items", 0)) >= 96:
                track_a = f"{int(q['total_items'])} QA"

        mmb_rep = bdir / "track_b_mmb48" / "private_gold" / "corruption_report.json"
        track_b = "-"
        if mmb_rep.is_file():
            mm = json.loads(mmb_rep.read_text(encoding="utf-8"))
            if mm.get("ok") and int(mm.get("generator_failure_count", 0)) >= 144:
                track_b = f"{int(mm['generator_failure_count'])}/48"

        total_sessions += n_sess
        total_beats += n_beats
        total_vis_words += vis_w
        total_sim_words += sim_w

        rows.append({
            "rpg_id": rid,
            "title": cfg["title"],
            "style": cfg["style"].split("(")[0].strip(),
            "bible": "OK" if bible_ok else "-",
            "sessions_done": n_sess,
            "sessions_target": 60,
            "beats_done": n_beats,
            "beats_target": 300,
            "seasons_sealed": sealed,
            "visible_words": vis_w,
            "est_gemini_tokens": int(round(vis_w * 1.58)),
            "stripped_sim_words": sim_w,
            "gate0": gate0,
            "track_a": track_a,
            "track_b": track_b,
            "log_events": len(logs),
        })

    status = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "total_rpgs": len(rows),
        "total_sessions_done": total_sessions,
        "total_sessions_target": len(rows) * 60,
        "total_beats_done": total_beats,
        "total_beats_target": len(rows) * 300,
        "total_visible_words": total_vis_words,
        "total_est_gemini_tokens": int(round(total_vis_words * 1.58)),
        "total_stripped_sim_words": total_sim_words,
        "rpgs": rows,
    }
    root.mkdir(parents=True, exist_ok=True)
    (root / "fleet_rpg_status.json").write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")

    md_lines = [
        "# StoryTree 4-Tier 800k-Token RPG Fleet Protocol Report",
        "",
        f"- Updated: `{status['updated_at']}`",
        f"- Total Beats: **{total_beats} / {status['total_beats_target']}** ({total_sessions} / {status['total_sessions_target']} Sessions)",
        f"- Stripped Pure Screenplay Words: **{total_vis_words:,}** | Est. Gemini Tokens: **~{status['total_est_gemini_tokens']:,}** | Stripped Reasoning+Sim Words: **{total_sim_words:,}**",
        "",
        "| RPG ID | Style | Bible | Sessions | Beats | Sealed | Stripped Words | ~Gemini Tok | Stripped Sim W | Gate-0 | Track-A (96) | Track-B (144) | Logs |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in rows:
        md_lines.append(
            f"| `{r['rpg_id']}` | {r['style']} | {r['bible']} | {r['sessions_done']}/60 | {r['beats_done']}/300 | {r['seasons_sealed']}/6 | "
            f"{r['visible_words']:,} | ~{r['est_gemini_tokens']:,} | {r['stripped_sim_words']:,} | "
            f"{r['gate0']} | {r['track_a']} | {r['track_b']} | {r['log_events']} |"
        )
    (root / "FLEET_RPG_PROTOCOL_REPORT.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    return status


if __name__ == "__main__":
    s = build_rpg_fleet_status()
    print(json.dumps({k: v for k, v in s.items() if k != "rpgs"}, indent=2))
