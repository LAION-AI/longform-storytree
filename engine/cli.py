"""Unified CLI for Long-Form StoryTree (`python3 -m engine <command>`)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import benchmark, fold as fold_mod, validate as val_mod


def _cmd_validate(args: argparse.Namespace) -> int:
    bundle = val_mod.load_season_bundle(Path(args.series), args.season)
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
        stage=args.stage,
        up_to_episode=args.up_to_episode,
    )
    scope_tag = f", up_to={args.up_to_episode}" if args.up_to_episode else ""
    print(f"Validation ({args.season}, stage={args.stage}{scope_tag}): {report.summary()}")
    if report.findings:
        print(report.as_text())
    return 0 if report.ok else 1


def _cmd_state(args: argparse.Namespace) -> int:
    bundle = val_mod.load_season_bundle(Path(args.series), args.season)
    fres = fold_mod.fold(bundle["entities"], bundle["events"], bundle["scenes"])
    if fres.errors:
        print("Fold errors:", file=sys.stderr)
        for e in fres.errors:
            print(" ", e, file=sys.stderr)
        return 1
    snap = fres.state_at(args.at)
    if args.entity:
        if args.entity not in snap:
            print(f"Entity {args.entity!r} not found at {args.at!r}", file=sys.stderr)
            return 1
        ent = snap[args.entity]
        view = {
            "entity_id": args.entity,
            "at": args.at,
            "world_state": ent.get("state"),
            "mind": ent.get("mind"),
            "relationships": ent.get("relationships"),
        }
        print(json.dumps(view, indent=2))
    else:
        print(json.dumps(snap, indent=2))
    return 0


def _cmd_carryover(args: argparse.Namespace) -> int:
    bundle = val_mod.load_season_bundle(Path(args.series), args.from_season)
    seed = fold_mod.export_season_carryover(
        bundle["entities"],
        bundle["events"],
        bundle["scenes"],
        next_season_id=args.next_season,
    )
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(seed, indent=2), encoding="utf-8")
    print(f"Exported carryover from {args.from_season} -> {args.next_season} ({len(seed['entities'])} entities) to {out}")
    return 0


def _cmd_assemble_prose(args: argparse.Namespace) -> int:
    res = benchmark.assemble_clean_prose(Path(args.series), args.season)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(res["text"], encoding="utf-8")
    leaks = benchmark.check_leakage(res["text"])
    print(
        f"Assembled {res['scene_count']} scene(s), {res['words']} words "
        f"(~{res['estimated_tokens']} tokens), sha256={res['sha256'][:12]}, leaks={len(leaks)} -> {out}"
    )
    return 0 if not leaks else 1


def _cmd_slop_scan(args: argparse.Namespace) -> int:
    bundle = val_mod.load_season_bundle(Path(args.series), args.season)
    medium = (bundle.get("series_root") or {}).get("medium", "screenplay_hbo")
    is_sp = medium == "screenplay_hbo"
    all_ok = True
    for sid, txt in sorted((bundle.get("prose") or {}).items()):
        r = benchmark.slop_scan_scene(sid, txt, is_screenplay=is_sp)
        status = "OK" if r["ok"] else "FAIL"
        extra = f" dialogue_ratio={r['dialogue_ratio']:.2f}" if is_sp else ""
        print(f"[{status}] {sid}: words={r['words']}{extra} banned={len(r['banned_hits'])} restraint_tics={r['restraint_tic_count']} em_dashes={r['em_dash_count']}")
        for h in r["banned_hits"]:
            print(f"   - {h['kind']}: {h['match']!r}")
        if not r["ok"]:
            all_ok = False
    return 0 if all_ok else 1


def _cmd_check_leakage(args: argparse.Namespace) -> int:
    txt = Path(args.file).read_text(encoding="utf-8")
    leaks = benchmark.check_leakage(txt)
    print(f"Leakage check on {args.file}: {len(leaks)} finding(s)")
    for lk in leaks[:20]:
        print(f"  - [{lk['kind']}] {lk['match']!r} in ...{lk['context']}...")
    return 0 if not leaks else 1


def _cmd_build_fork(args: argparse.Namespace) -> int:
    cov = benchmark.build_mmb48_fork(
        Path(args.series),
        args.season,
        Path(args.manifest),
        Path(args.out),
    )
    print(
        f"Fork {cov['fork_id']}: ok={cov['ok']} items={cov['total_items']} "
        f"status={cov['counts_by_status']} classes>=1={cov['classes_with_ge_1_failure']}/48 "
        f"leaks={len(cov['fork_leaks'])}"
    )
    for err in cov["errors"]:
        print(f"  ERROR: {err}")
    return 0 if cov["ok"] else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="longform-storytree", description="Long-Form StoryTree deterministic engine")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("validate", help="Run G1-G33 + MMB-48 M1-M8 validation")
    p.add_argument("--series", required=True)
    p.add_argument("--season", required=True)
    p.add_argument("--stage", default="all", choices=["root", "expose", "meta_drama", "plots", "entities", "events", "all"])
    p.add_argument("--up-to-episode", default=None, help="Restrict scene/realization completeness checks to episodes 1..K during incremental authoring")
    p.set_defaults(func=_cmd_validate)

    p = sub.add_parser("state", help="Inspect folded W/M/N state at any marker (t0, ep-01, ev-002, sc-002#b1, end)")
    p.add_argument("--series", required=True)
    p.add_argument("--season", required=True)
    p.add_argument("--at", default="end")
    p.add_argument("--entity", default=None)
    p.set_defaults(func=_cmd_state)

    p = sub.add_parser("carryover", help="Export Season N terminal W/M/N state as Season N+1 t0 seed")
    p.add_argument("--series", required=True)
    p.add_argument("--from-season", required=True)
    p.add_argument("--next-season", default="s02")
    p.add_argument("--out", required=True)
    p.set_defaults(func=_cmd_carryover)

    p = sub.add_parser("assemble-prose", help="Concatenate clean season prose with neutral headers")
    p.add_argument("--series", required=True)
    p.add_argument("--season", required=True)
    p.add_argument("--out", required=True)
    p.set_defaults(func=_cmd_assemble_prose)

    p = sub.add_parser("slop-scan", help="Run anti-slop, restraint-tic, and HBO dialogue-ratio scan")
    p.add_argument("--series", required=True)
    p.add_argument("--season", required=True)
    p.set_defaults(func=_cmd_slop_scan)

    p = sub.add_parser("check-leakage", help="Audit a public benchmark text file for zero gold/ID leakage")
    p.add_argument("--file", required=True)
    p.set_defaults(func=_cmd_check_leakage)

    p = sub.add_parser("build-fork", help="Build an immutable-base MMB-48 breakdown fork and coverage report")
    p.add_argument("--series", required=True)
    p.add_argument("--season", required=True)
    p.add_argument("--manifest", required=True)
    p.add_argument("--out", required=True)
    p.set_defaults(func=_cmd_build_fork)

    args = ap.parse_args(argv)
    return args.func(args)
