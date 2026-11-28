"""Fleet runner: spawn 10-50+ autonomous SeriesBuilderAgents in parallel & refresh Explorer catalog."""

from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from engine import export_explorer, fold as fold_mod, validate as val_mod
from orchestrator.api_client import LLMClient
from orchestrator.diversity_matrix import SeriesSeed, generate_fleet_seeds
from orchestrator.series_agent import SeriesBuilderAgent


def run_fleet(
    *,
    count: int,
    workers: int,
    episodes: int,
    medium: str,
    provider: str,
    model: str,
    base_url: str | None,
    series_root_dir: Path,
    dry_run: bool,
    resume: bool,
    plan_out: Path | None,
    rebuild_catalog: bool,
) -> dict[str, Any]:
    seeds = generate_fleet_seeds(count, medium=medium, episodes=episodes)
    plan_doc = {
        "fleet_count": count,
        "workers": workers,
        "episodes_per_season": episodes,
        "medium": medium,
        "provider": provider,
        "model": model,
        "estimated_api_calls_total": count * (18 + episodes * 8),
        "seeds": [s.to_dict() for s in seeds],
    }
    if plan_out:
        plan_out.parent.mkdir(parents=True, exist_ok=True)
        plan_out.write_text(json.dumps(plan_doc, indent=2, ensure_ascii=False), encoding="utf-8")

    if dry_run:
        return {"mode": "dry_run", **plan_doc}

    client = LLMClient(provider=provider, model=model, base_url=base_url)
    results: list[dict[str, Any]] = []

    def _run_one(seed: SeriesSeed) -> dict[str, Any]:
        agent = SeriesBuilderAgent(
            client=client,
            series_dir=series_root_dir / seed.series_slug,
            season_id="s01",
            seed=seed,
        )
        try:
            return {"status": "ok", "slug": seed.series_slug, **agent.run_full_season(resume=resume)}
        except Exception as exc:
            return {"status": "failed", "slug": seed.series_slug, "error": str(exc)}

    with ThreadPoolExecutor(max_workers=workers) as pool:
        futs = [pool.submit(_run_one, s) for s in seeds]
        for fut in as_completed(futs):
            results.append(fut.result())

    if rebuild_catalog:
        export_explorer.export_catalog(REPO_ROOT, REPO_ROOT / "docs" / "data")

    return {"mode": "executed", "completed": sum(1 for r in results if r["status"] == "ok"), "results": results}


def run_next_season(
    *,
    series_dir: Path,
    from_season: str,
    to_season: str,
    provider: str,
    model: str,
    base_url: str | None,
    resume: bool,
) -> dict[str, Any]:
    b = val_mod.load_season_bundle(series_dir, from_season)
    fres = fold_mod.fold(b["entities"], b["events"], b["scenes"])
    carry_path = series_dir / to_season / "entities_t0_carryover.json"
    carry_path.parent.mkdir(parents=True, exist_ok=True)
    carry_path.write_text(
        json.dumps(fold_mod.export_carryover(fres, from_season=from_season, next_season=to_season), indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    client = LLMClient(provider=provider, model=model, base_url=base_url)
    agent = SeriesBuilderAgent(client=client, series_dir=series_dir, season_id=to_season)
    return agent.run_full_season(resume=resume)


def main() -> None:
    ap = argparse.ArgumentParser(description="Scale Long-Form StoryTree across 10-50+ autonomous series/season agents")
    ap.add_argument("--count", type=int, default=10, help="Number of distinct series to plan/build")
    ap.add_argument("--workers", type=int, default=4, help="Parallel Series Agents")
    ap.add_argument("--episodes", type=int, default=8, help="Episodes per season")
    ap.add_argument("--medium", default="screenplay_hbo", choices=["screenplay_hbo", "novel_series"])
    ap.add_argument("--provider", default="openai_compat", choices=["openai_compat", "anthropic", "gemini"])
    ap.add_argument("--model", default="anthropic/claude-sonnet-4")
    ap.add_argument("--base-url", default=None)
    ap.add_argument("--out", default=None, help="Optional path to write the fleet plan JSON")
    ap.add_argument("--dry-run", action="store_true", help="Generate orthogonal diversity fleet plan without API calls")
    ap.add_argument("--resume", action="store_true", help="Skip already-validated stages on disk")
    ap.add_argument("--next-season", default=None, help="Path to existing series_dir to continue to next season")
    ap.add_argument("--from-season", default="s01")
    ap.add_argument("--to-season", default="s02")
    args = ap.parse_args()

    if args.next_season:
        res = run_next_season(
            series_dir=Path(args.next_season),
            from_season=args.from_season,
            to_season=args.to_season,
            provider=args.provider,
            model=args.model,
            base_url=args.base_url,
            resume=args.resume,
        )
    else:
        res = run_fleet(
            count=args.count,
            workers=args.workers,
            episodes=args.episodes,
            medium=args.medium,
            provider=args.provider,
            model=args.model,
            base_url=args.base_url,
            series_root_dir=REPO_ROOT / "series",
            dry_run=args.dry_run,
            resume=args.resume,
            plan_out=Path(args.out) if args.out else None,
            rebuild_catalog=True,
        )
    print(json.dumps({k: v for k, v in res.items() if k != "seeds"}, indent=2))
    if "seeds" in res:
        print(f"Generated {len(res['seeds'])} orthogonal series seeds (sample 1..3):")
        for s in res["seeds"][:3]:
            print(f"  - {s['series_slug']} | {s['genre_key']} | {s['cultural_key']} | {s['dilemma_key']} | {s['serialization_mode']}")


if __name__ == "__main__":
    main()
