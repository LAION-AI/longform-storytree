#!/usr/bin/env python3
"""Validate and ingest a chunk of RPG beats into an RPGStateEngine rollout directory.

Usage:
  python3 rpg_pipeline/ingest_chunk.py \
    --seed rpg_rollouts/seeds/06_hotel_paradiso_84.json \
    --world-dir rpg_rollouts/06_hotel_paradiso_84 \
    --chunk-file rpg_rollouts/06_hotel_paradiso_84/chunk_01_beats.jsonl \
    --arc-summary "Season 1 Act 1 summary..."
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from rpg_pipeline.state_engine import RPGStateEngine
from rpg_pipeline.validators import validate_beat
from orchestrator.storytree_neon_batch import check_ip_clean


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", required=True)
    ap.add_argument("--world-dir", required=True)
    ap.add_argument("--chunk-file", required=True)
    ap.add_argument("--arc-summary", default="")
    ap.add_argument("--strict-warnings", action="store_true")
    args = ap.parse_args()

    world_dir = Path(args.world_dir)
    seed = json.loads(Path(args.seed).read_text(encoding="utf-8"))
    if (world_dir / "world_state.json").exists():
        eng = RPGStateEngine.load_checkpoint(world_dir)
    else:
        eng = RPGStateEngine(seed)

    chunk_path = Path(args.chunk_file)
    lines = [l for l in chunk_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    if not lines:
        print("ERROR: empty chunk file", file=sys.stderr)
        sys.exit(1)

    all_errors: list[str] = []
    all_warnings: list[str] = []
    ingested = 0

    for idx, line in enumerate(lines, 1):
        item = json.loads(line)
        player_input = item.get("player_input", "")
        beat_json = item.get("beat_json") or item
        raw_thinking = item.get("raw_thinking", "")

        # Extra IP / PERMA / em-dash checks across full JSON
        full_txt = json.dumps(item, ensure_ascii=False)
        if "—" in full_txt or "–" in full_txt:
            all_errors.append(f"Line {idx}: em-dash or en-dash detected in JSON")
        if re.search(r"\bPERMA\b", full_txt, re.I):
            all_errors.append(f"Line {idx}: forbidden word PERMA detected")
        ip_hits = check_ip_clean(full_txt)
        if ip_hits:
            all_errors.append(f"Line {idx}: G35_IP_CLEAN hits={ip_hits}")

        vres = validate_beat(beat_json, eng, player_input=player_input)
        for e in vres.errors:
            all_errors.append(f"Beat +{idx} (id={eng.beat_count+1}): {e}")
        for w in vres.warnings:
            all_warnings.append(f"Beat +{idx} (id={eng.beat_count+1}): {w}")

        if all_errors:
            break

        eng.apply_beat(player_input=player_input, beat_json=beat_json, raw_thinking=raw_thinking)
        ingested += 1

    if all_errors or (args.strict_warnings and all_warnings):
        print("VALIDATION FAILED!", file=sys.stderr)
        for e in all_errors:
            print("  ERROR:", e, file=sys.stderr)
        for w in all_warnings:
            print("  WARN:", w, file=sys.stderr)
        sys.exit(2)

    if args.arc_summary:
        eng.arc_summaries.append(args.arc_summary)

    eng.save_checkpoint(world_dir)
    vis_w = sum(b.get("visible_words", 0) for b in eng.beat_log)
    tot_w = sum(b.get("total_words_with_notes", 0) for b in eng.beat_log)
    print(
        f"INGESTED OK: +{ingested} beats -> total={eng.beat_count} beats | "
        f"clock={eng.clock_iso} | vis={vis_w:,}w (~{int(vis_w*1.33):,} tok) | "
        f"tot={tot_w:,}w (~{int(tot_w*1.33):,} tok) | warnings={len(all_warnings)}"
    )
    for w in all_warnings:
        print("  WARN:", w)


if __name__ == "__main__":
    main()
