"""Export a validated Long-Form StoryTree season into a static JSON bundle for the GitHub Pages Explorer."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import benchmark, fold as fold_mod, validate as val_mod


def export_season_for_explorer(series_dir: Path, season_id: str, out_path: Path) -> dict:
    bundle = val_mod.load_season_bundle(series_dir, season_id)
    report = val_mod.validate_season(
        series_root=bundle["series_root"],
        season_root=bundle["season_root"],
        expose=bundle["expose"],
        meta=bundle["meta"],
        drama_structure=bundle["drama_structure"],
        plots_doc=bundle["plots"],
        entities_doc=bundle["entities"],
        events_doc=bundle["events"],
        scenes_doc=bundle["scenes"],
        prose=bundle["prose"],
        stage="all",
    )
    fres = fold_mod.fold(bundle["entities"], bundle["events"], bundle["scenes"])

    ep_ids = sorted(
        (bundle["expose"] or {}).get("episode_exposes", {}).keys(),
        key=lambda k: bundle["expose"]["episode_exposes"][k].get("episode_number", 999),
    )

    checkpoints: dict[str, dict] = {}
    for cp in ["t0"] + ep_ids:
        snap = fres.state_at(cp)
        slim: dict[str, dict] = {}
        for eid, ent in snap.items():
            slim[eid] = {
                "state": ent.get("state", {}),
                "mind": ent.get("mind", {}),
            }
        checkpoints[cp] = slim

    is_sp = (bundle.get("series_root") or {}).get("medium", "screenplay_hbo") == "screenplay_hbo"
    slop_stats = {}
    total_words = 0
    for sid, txt in sorted((bundle.get("prose") or {}).items()):
        r = benchmark.slop_scan_scene(sid, txt, is_screenplay=is_sp)
        slop_stats[sid] = r
        total_words += r["words"]

    world_bible = ""
    for candidate in ("WORLD_BIBLE_V2.md", "WORLD_BIBLE_PANTHEON.md", "WORLD_BIBLE.md"):
        p = series_dir / candidate
        if p.exists():
            world_bible = p.read_text(encoding="utf-8")
            break

    payload = {
        "meta_export": {
            "series_id": (bundle["series_root"] or {}).get("series_id"),
            "season_id": season_id,
            "validation_errors": len(report.errors),
            "validation_warnings": len(report.warnings),
            "validation_summary": report.summary(),
            "total_scenes": len((bundle["scenes"] or {}).get("scenes", {})),
            "total_events": len((bundle["events"] or {}).get("events", {})),
            "total_entities": len((bundle["entities"] or {}).get("entities", {})),
            "total_words": total_words,
            "estimated_tokens": benchmark.estimate_tokens(" ".join((bundle.get("prose") or {}).values())),
            "slop_all_ok": all(v["ok"] for v in slop_stats.values()),
            "checkpoints": ["t0"] + ep_ids,
        },
        "world_bible_md": world_bible,
        "series_root": bundle["series_root"],
        "season_root": bundle["season_root"],
        "expose": bundle["expose"],
        "meta": bundle["meta"],
        "drama_structure": bundle["drama_structure"],
        "plots": bundle["plots"],
        "entities": bundle["entities"],
        "events": bundle["events"],
        "scenes": bundle["scenes"],
        "prose": bundle["prose"],
        "slop_stats": slop_stats,
        "folded_states": checkpoints,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return payload["meta_export"]


def main() -> None:
    ap = argparse.ArgumentParser(description="Export StoryTree season bundle for GitHub Pages Explorer")
    ap.add_argument("--series", required=True)
    ap.add_argument("--season", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    info = export_season_for_explorer(Path(args.series), args.season, Path(args.out))
    print("Exported explorer bundle:", json.dumps(info))


if __name__ == "__main__":
    main()
