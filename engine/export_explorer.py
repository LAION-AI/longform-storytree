"""Export validated Long-Form StoryTree seasons & a multi-series catalog for GitHub Pages Explorer."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from . import benchmark, fold as fold_mod, validate as val_mod


def export_season_for_explorer(series_dir: Path, season_id: str, out_path: Path) -> dict[str, Any]:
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

    sr = bundle.get("series_root") or {}
    sn = bundle.get("season_root") or {}
    is_sp = sr.get("medium", "screenplay_hbo") == "screenplay_hbo"
    slop_stats = {}
    total_words = 0
    for sid, txt in sorted((bundle.get("prose") or {}).items()):
        r = benchmark.slop_scan_scene(sid, txt, is_screenplay=is_sp)
        slop_stats[sid] = r
        total_words += r["words"]

    world_bible = ""
    for candidate in ("WORLD_BIBLE_NOCTURNE.md", "WORLD_BIBLE_V2.md", "WORLD_BIBLE_PANTHEON.md", "WORLD_BIBLE.md"):
        p = series_dir / candidate
        if p.exists():
            world_bible = p.read_text(encoding="utf-8")
            break

    meta_export = {
        "series_id": sr.get("series_id") or series_dir.name,
        "series_title": sr.get("title") or series_dir.name,
        "season_id": season_id,
        "season_title": sn.get("title") or season_id,
        "medium": sr.get("medium", "screenplay_hbo"),
        "genre_primary": sr.get("genre_primary", ""),
        "episodes": len(ep_ids),
        "validation_errors": len(report.errors),
        "validation_warnings": len(report.warnings),
        "validation_summary": report.summary(),
        "total_scenes": len((bundle["scenes"] or {}).get("scenes", {})),
        "total_events": len((bundle["events"] or {}).get("events", {})),
        "total_entities": len((bundle["entities"] or {}).get("entities", {})),
        "total_words": total_words,
        "estimated_tokens": benchmark.estimate_tokens(" ".join((bundle.get("prose") or {}).values())),
        "slop_all_ok": all(v["ok"] for v in slop_stats.values()) if slop_stats else True,
        "checkpoints": ["t0"] + ep_ids,
        "bundle_file": out_path.name,
    }

    payload = {
        "meta_export": meta_export,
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
    return meta_export


def discover_validated_seasons(repo_root: Path) -> list[tuple[Path, str]]:
    """Auto-discover all complete seasons (series/* and examples/*) ready for the Explorer."""
    found: list[tuple[Path, str]] = []
    # Prioritize series/red_milestone first if present, then remaining series/*, then examples/*
    candidates: list[Path] = []
    series_base = repo_root / "series"
    if series_base.is_dir():
        for d in sorted(series_base.iterdir()):
            if d.is_dir() and (d / "series_root.json").exists():
                candidates.append(d)
    ex_base = repo_root / "examples"
    if ex_base.is_dir():
        for d in sorted(ex_base.iterdir()):
            if d.is_dir() and (d / "series_root.json").exists():
                candidates.append(d)

    # Sort so red_milestone is default #1, skipping incomplete legacy drafts without full scenes/validation
    candidates.sort(key=lambda p: (0 if p.name == "red_milestone" else 1 if p.parent.name == "series" else 2, p.name))

    for sdir in candidates:
        for child in sorted(sdir.iterdir()):
            if child.is_dir() and child.name.startswith("s") and (child / "scenes.json").exists():
                bundle = val_mod.load_season_bundle(sdir, child.name)
                rep = val_mod.validate_season(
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
                if rep.ok:
                    found.append((sdir, child.name))
    return found


def export_catalog(repo_root: Path, out_dir: Path) -> dict[str, Any]:
    """Export all validated series/seasons into `out_dir/` and write `catalog.json`."""
    out_dir.mkdir(parents=True, exist_ok=True)
    entries: list[dict[str, Any]] = []
    for sdir, season_id in discover_validated_seasons(repo_root):
        slug = sdir.name
        out_file = out_dir / f"{slug}_{season_id}.json"
        info = export_season_for_explorer(sdir, season_id, out_file)
        entries.append(info)

    scaling_md = ""
    sp = repo_root / "docs" / "SCALING_ARCHITECTURE.md"
    if sp.exists():
        scaling_md = sp.read_text(encoding="utf-8")

    catalog = {
        "schema_version": "2.0",
        "total_seasons": len(entries),
        "default_bundle": entries[0]["bundle_file"] if entries else None,
        "seasons": entries,
        "scaling_architecture_md": scaling_md,
    }
    (out_dir / "catalog.json").write_text(json.dumps(catalog, indent=2, ensure_ascii=False), encoding="utf-8")
    return catalog


def main() -> None:
    ap = argparse.ArgumentParser(description="Export StoryTree season bundle(s) for GitHub Pages Explorer")
    ap.add_argument("--series", default=None)
    ap.add_argument("--season", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--catalog", action="store_true", help="Auto-discover and export all validated series/seasons + catalog.json")
    ap.add_argument("--out-dir", default="docs/data")
    args = ap.parse_args()

    if args.catalog:
        repo_root = Path(__file__).resolve().parent.parent
        cat = export_catalog(repo_root, Path(args.out_dir))
        print("Exported multi-series catalog:", json.dumps({k: v for k, v in cat.items() if k != "scaling_architecture_md"}, indent=2))
    else:
        if not (args.series and args.season and args.out):
            ap.error("Provide --catalog OR all of --series, --season, --out")
        info = export_season_for_explorer(Path(args.series), args.season, Path(args.out))
        print("Exported explorer bundle:", json.dumps(info))


if __name__ == "__main__":
    main()
