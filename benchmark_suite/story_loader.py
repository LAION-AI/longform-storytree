"""Unified loader and Clean-Gold exporter for all Series and 5-Season RPG worlds."""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parent.parent

DUAL_LEDGER_STORY_IDS: frozenset[str] = frozenset({
    "06_hotel_paradiso_84",
    "10_the_tenth_axiom",
    "w57_the_tenth_axiom",
    "w61_hotel_paradiso_84",
})


@dataclass
class StoryUnit:
    unit_id: str
    title: str
    text: str
    words: int
    source_file: str = ""
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class LoadedStory:
    story_id: str
    story_format: str  # "series" | "rpg"
    cohort: str  # "pilots" | "series_wave1" | "series_wave2" | "rpg_batch1" | "rpg_core5" | "rpg_batch2"
    source_dir: Path
    units: list[StoryUnit]
    full_text: str
    sha256: str
    words: int
    estimated_tokens: int
    is_dual_ledger: bool = False

    def unit_map(self) -> dict[str, StoryUnit]:
        return {u.unit_id: u for u in self.units}


def estimate_tokens(text: str) -> int:
    return int(round(len(text.split()) * 1.33))


def _natural_sort_key(path: Path) -> list[Any]:
    parts = re.split(r"(\d+)", path.name)
    return [int(p) if p.isdigit() else p.lower() for p in parts]


def _assemble_units(units: list[StoryUnit], story_format: str) -> str:
    blocks: list[str] = []
    for u in units:
        header = (
            f"==================== [{u.unit_id}] {u.title} ===================="
            if story_format == "series"
            else f"-------------------- [{u.unit_id}] {u.title} --------------------"
        )
        blocks.append(f"{header}\n{u.text.strip()}\n")
    return "\n".join(blocks).strip() + "\n"


def load_series_story(series_dir: Path, cohort: str, season_id: str = "s01") -> LoadedStory:
    """Load any pilot, Wave-1, or Wave-2 series (episode-level or scene-level .fountain)."""
    sdir = series_dir / season_id
    prose_dir = sdir / "prose"
    if not prose_dir.is_dir():
        raise FileNotFoundError(f"Missing prose directory: {prose_dir}")

    expose: dict[str, Any] = {}
    expose_path = sdir / "expose.json"
    if expose_path.is_file():
        expose = json.loads(expose_path.read_text(encoding="utf-8"))
    ep_meta = expose.get("episode_exposes", {})

    prose_files = sorted(
        (p for p in prose_dir.iterdir() if p.is_file() and p.suffix in {".fountain", ".md", ".txt"}),
        key=_natural_sort_key,
    )
    if not prose_files:
        raise FileNotFoundError(f"No prose files found in {prose_dir}")

    units: list[StoryUnit] = []
    for f in prose_files:
        text = f.read_text(encoding="utf-8").strip()
        stem = f.stem
        ep_match = re.search(r"ep-(\d+)", stem)
        ep_key = f"ep-{ep_match.group(1)}" if ep_match else stem
        ep_info = ep_meta.get(ep_key, {}) if isinstance(ep_meta, dict) else {}
        title = ep_info.get("title") or stem
        units.append(
            StoryUnit(
                unit_id=stem,
                title=str(title),
                text=text,
                words=len(text.split()),
                source_file=str(f.relative_to(REPO_ROOT)),
                metadata={"episode_id": ep_key},
            )
        )

    full_text = _assemble_units(units, "series")
    sha = hashlib.sha256(full_text.encode("utf-8")).hexdigest()
    sid = series_dir.name
    return LoadedStory(
        story_id=sid,
        story_format="series",
        cohort=cohort,
        source_dir=series_dir,
        units=units,
        full_text=full_text,
        sha256=sha,
        words=len(full_text.split()),
        estimated_tokens=estimate_tokens(full_text),
        is_dual_ledger=(sid in DUAL_LEDGER_STORY_IDS),
    )


def load_multiseason_series_story(series_dir: Path, cohort: str = "series_6season") -> LoadedStory:
    """Load a multi-season (s01..s06) Fountain screenplay series."""
    season_dirs = sorted(
        (p for p in series_dir.iterdir() if p.is_dir() and re.match(r"^s\d{2}$", p.name)),
        key=_natural_sort_key,
    )
    units: list[StoryUnit] = []
    for sdir in season_dirs:
        prose_dir = sdir / "prose"
        if not prose_dir.is_dir():
            continue
        expose: dict[str, Any] = {}
        expose_path = sdir / "expose.json"
        if expose_path.is_file():
            expose = json.loads(expose_path.read_text(encoding="utf-8"))
        ep_meta = expose.get("episode_exposes", {})
        prose_files = sorted(
            (p for p in prose_dir.iterdir() if p.is_file() and p.suffix in {".fountain", ".md", ".txt"}),
            key=_natural_sort_key,
        )
        for f in prose_files:
            text = f.read_text(encoding="utf-8").strip()
            stem = f.stem
            ep_info = ep_meta.get(stem, {}) if isinstance(ep_meta, dict) else {}
            title = ep_info.get("title") or stem
            units.append(
                StoryUnit(
                    unit_id=stem,
                    title=str(title),
                    text=text,
                    words=len(text.split()),
                    source_file=str(f.relative_to(REPO_ROOT)),
                    metadata={"season": sdir.name, "episode_id": stem},
                )
            )
    if not units:
        raise FileNotFoundError(f"No multi-season prose files found in {series_dir}")
    full_text = _assemble_units(units, "series")
    sha = hashlib.sha256(full_text.encode("utf-8")).hexdigest()
    sid = series_dir.name
    return LoadedStory(
        story_id=sid,
        story_format="series",
        cohort=cohort,
        source_dir=series_dir,
        units=units,
        full_text=full_text,
        sha256=sha,
        words=len(full_text.split()),
        estimated_tokens=estimate_tokens(full_text),
        is_dual_ledger=(sid in DUAL_LEDGER_STORY_IDS),
    )


def load_rpg_story(rpg_dir: Path, cohort: str, *, repo_root: Path = REPO_ROOT) -> LoadedStory:
    """Load a completed 5-Season or 6-Season 800k-token RPG rollout using visible prose from beats.jsonl."""
    beats_path = rpg_dir / "beats.jsonl"
    if not beats_path.is_file():
        raise FileNotFoundError(f"Missing beats.jsonl in {rpg_dir}")

    units: list[StoryUnit] = []
    with beats_path.open(encoding="utf-8") as fh:
        for idx, line in enumerate(fh, 1):
            line = line.strip()
            if not line:
                continue
            b = json.loads(line)
            beat_num = int(b.get("beat_id") or b.get("beat") or idx)
            season = b.get("season", ((beat_num - 1) // 64) + 1)
            clock = b.get("in_world_timestamp") or b.get("clock_iso") or ""
            loc = b.get("location_id") or b.get("location") or ""
            scene_title = b.get("scene_title") or ""
            player_action = (b.get("player_input") or b.get("player_action") or "").strip()
            visible_prose = (b.get("clean_script") or b.get("visible_prose") or b.get("prose") or "").strip()
            body_parts = []
            if player_action:
                body_parts.append(f"[PLAYER ACTION]\n{player_action}")
            body_parts.append(visible_prose)
            body = "\n\n".join(p for p in body_parts if p)
            unit_id = f"beat-{beat_num:03d}"
            title_parts = [f"Season {season}", scene_title, clock, loc]
            title = " | ".join(p for p in title_parts if p)
            units.append(
                StoryUnit(
                    unit_id=unit_id,
                    title=title,
                    text=body,
                    words=len(body.split()),
                    source_file=str(beats_path.relative_to(repo_root)) if str(beats_path).startswith(str(repo_root)) else str(beats_path),
                    metadata={
                        "beat": beat_num,
                        "season": season,
                        "clock_iso": clock,
                        "location": loc,
                        "scene_title": scene_title,
                    },
                )
            )

    units.sort(key=lambda u: u.metadata["beat"])
    full_text = _assemble_units(units, "rpg")
    sha = hashlib.sha256(full_text.encode("utf-8")).hexdigest()
    sid = rpg_dir.name
    return LoadedStory(
        story_id=sid,
        story_format="rpg",
        cohort=cohort,
        source_dir=rpg_dir,
        units=units,
        full_text=full_text,
        sha256=sha,
        words=len(full_text.split()),
        estimated_tokens=estimate_tokens(full_text),
        is_dual_ledger=(sid in DUAL_LEDGER_STORY_IDS),
    )


def discover_completed_stories(
    repo_root: Path = REPO_ROOT,
    *,
    min_rpg_beats: int = 320,
    min_6season_episodes: int = 60,
    min_rpg800k_beats: int = 300,
) -> list[dict[str, Any]]:
    """Discover all completed Series, 6-Season Series, 320-beat RPGs, and 800k-token 300-beat RPGs."""
    found: list[dict[str, Any]] = []

    series_roots = [
        ("pilots", repo_root / "series"),
        ("series_wave1", repo_root / "series_fleet_10"),
        ("series_wave2", repo_root / "series_fleet_wave2"),
    ]
    for cohort, root in series_roots:
        if not root.is_dir():
            continue
        for d in sorted(p for p in root.iterdir() if p.is_dir()):
            prose_dir = d / "s01" / "prose"
            if prose_dir.is_dir() and any(prose_dir.glob("*.fountain")):
                found.append({
                    "story_id": d.name,
                    "story_format": "series",
                    "cohort": cohort,
                    "path": d,
                    "is_dual_ledger": d.name in DUAL_LEDGER_STORY_IDS,
                })

    s6_root = repo_root / "series_6season"
    if s6_root.is_dir():
        for d in sorted(p for p in s6_root.iterdir() if p.is_dir()):
            ep_files = list(d.glob("s[0-9][0-9]/prose/*.fountain"))
            if len(ep_files) >= min_6season_episodes:
                found.append({
                    "story_id": d.name,
                    "story_format": "series_6season",
                    "cohort": "series_6season",
                    "path": d,
                    "episodes": len(ep_files),
                    "is_dual_ledger": d.name in DUAL_LEDGER_STORY_IDS,
                })

    rpg_root = repo_root / "rpg_rollouts"
    if rpg_root.is_dir():
        for d in sorted(p for p in rpg_root.iterdir() if p.is_dir() and re.match(r"^\d{2}_", p.name)):
            beats_file = d / "beats.jsonl"
            if not beats_file.is_file():
                continue
            with beats_file.open(encoding="utf-8") as fh:
                n_beats = sum(1 for ln in fh if ln.strip())
            if n_beats >= min_rpg_beats:
                idx = int(d.name[:2])
                cohort = "rpg_core5" if idx <= 5 else ("rpg_batch1" if idx <= 11 else "rpg_batch2")
                found.append({
                    "story_id": d.name,
                    "story_format": "rpg",
                    "cohort": cohort,
                    "path": d,
                    "beats": n_beats,
                    "is_dual_ledger": d.name in DUAL_LEDGER_STORY_IDS,
                })

    rpg800k_root = repo_root / "rpg_rollouts_800k"
    if rpg800k_root.is_dir():
        for d in sorted(p for p in rpg800k_root.iterdir() if p.is_dir() and re.match(r"^r6_\d{2}_", p.name)):
            beats_file = d / "beats.jsonl"
            if not beats_file.is_file():
                continue
            with beats_file.open(encoding="utf-8") as fh:
                n_beats = sum(1 for ln in fh if ln.strip())
            if n_beats >= min_rpg800k_beats:
                found.append({
                    "story_id": d.name,
                    "story_format": "rpg",
                    "cohort": "rpg_800k",
                    "path": d,
                    "beats": n_beats,
                    "is_dual_ledger": d.name in DUAL_LEDGER_STORY_IDS,
                })
    return found


def load_story(story_id: str, repo_root: Path = REPO_ROOT) -> LoadedStory:
    for entry in discover_completed_stories(
        repo_root, min_rpg_beats=1, min_6season_episodes=1, min_rpg800k_beats=1
    ):
        if entry["story_id"] == story_id:
            if entry["story_format"] == "series_6season":
                return load_multiseason_series_story(entry["path"], entry["cohort"])
            if entry["story_format"] == "series":
                return load_series_story(entry["path"], entry["cohort"])
            return load_rpg_story(entry["path"], entry["cohort"], repo_root=repo_root)
    raise KeyError(f"Story not found: {story_id}")


def export_clean_gold_bundle(
    story: LoadedStory,
    out_root: Path,
    *,
    audit_status: str = "PENDING_TIER2_AUDIT",
    audit_notes: str = "",
) -> dict[str, Any]:
    """Write immutable Clean-Gold artifacts under benchmarks/<story_id>/clean_gold/."""
    cg_dir = out_root / story.story_id / "clean_gold"
    cg_dir.mkdir(parents=True, exist_ok=True)
    story_txt_path = cg_dir / "clean_gold_story.txt"
    story_txt_path.write_text(story.full_text, encoding="utf-8")

    units_index = [
        {
            "unit_id": u.unit_id,
            "title": u.title,
            "words": u.words,
            "source_file": u.source_file,
            "metadata": u.metadata,
        }
        for u in story.units
    ]
    (cg_dir / "clean_gold_units.json").write_text(
        json.dumps(units_index, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    meta = {
        "story_id": story.story_id,
        "story_format": story.story_format,
        "cohort": story.cohort,
        "clean_gold_sha256": story.sha256,
        "unit_count": len(story.units),
        "words": story.words,
        "estimated_tokens": story.estimated_tokens,
        "is_dual_ledger": story.is_dual_ledger,
        "audit_status": audit_status,
        "audit_notes": audit_notes,
    }
    (cg_dir / "clean_gold_meta.json").write_text(
        json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return meta
