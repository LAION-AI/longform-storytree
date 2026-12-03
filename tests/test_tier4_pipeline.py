"""Unit tests for the StoryTree 4-Tier 6-Season Longform Series Pipeline."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from storytree_6season_pipeline.tier4_engine import (
    SERIES_CATALOG,
    build_writer_context,
    ingest_episode,
    init_series,
    seal_season,
    validate_episode_text,
)


def _sample_episode(n_scenes: int = 10, words_per_scene: int = 800, seed: int = 1) -> str:
    blocks = []
    for i in range(1, n_scenes + 1):
        # Unique distinct prose per scene so zero duplicate paragraphs
        body = " ".join(f"token{seed}_{i}_{j}" for j in range(words_per_scene))
        blocks.append(f"INT. HARBOR OFFICE {seed}-{i} - NIGHT\n\nELENA\nWatch the tide line carefully.\n\n{body}.\n")
    blocks.append("FADE OUT.")
    return "\n\n".join(blocks)


def _sample_extract(tag: str) -> str:
    return " ".join(f"summary_{tag}_{i}" for i in range(220)) + "."


def test_validate_episode_rejects_dashes_and_short() -> None:
    bad = "INT. ROOM - DAY\n\nHello \u2014 world."
    v = validate_episode_text(bad, min_words=100, min_sluglines=2)
    assert not v["ok"]
    assert any("TOO_SHORT" in e for e in v["errors"])
    assert any("EM_DASH_FOUND" in e for e in v["errors"])


def test_four_tier_ingest_context_and_season_seal(tmp_path: Path) -> None:
    sid = "s6_01_villa_solstice_84"
    assert len(SERIES_CATALOG) == 5
    sdir = init_series(sid, root=tmp_path)
    assert (sdir / "tier0_master_bible.json").is_file()
    assert (sdir / "tier1_world_ledger.json").is_file()

    # Ingest 10 episodes of Season 1
    for ep in range(1, 11):
        res = ingest_episode(
            sid,
            1,
            ep,
            f"Episode {ep}",
            _sample_episode(n_scenes=10, words_per_scene=760, seed=ep),
            _sample_extract(f"s1e{ep}"),
            {
                "in_world_date": f"1984-06-{ep:02d}",
                "entities_upsert": {"carmen": {"age": 31, "location": f"dock_{ep}"}},
                "epistemic_updates": {"carmen": {"knows": [f"clue_{ep}"]}},
                "object_custody_updates": {"leica": {"holder": "carmen", "status": "intact", "note": f"ep {ep}"}},
                "chronology_entry": f"Event {ep} occurs cleanly.",
                "open_promises_add": {f"seed_{ep}": {"description": f"Long range seed {ep}"}} if ep == 1 else {},
            },
            min_words=7200,
            root=tmp_path,
        )
        assert res["validation"]["ok"]

    # Seal Season 1 and verify Tier 1 compaction + Tier 2 recap
    rec = seal_season(sid, 1, "Season 1 complete master recap with all anchors.", gate0_notes="0 issues", root=tmp_path)
    assert rec["episodes"] == 10
    assert rec["words"] >= 72000

    # Build writer context for S02E01 with explicit callback to s01_ep-01
    ctx = build_writer_context(sid, 2, 1, callback_unit_ids=["s01_ep-01"], rolling_full_episodes=2, root=tmp_path)
    assert ctx["rolling_units"] == ["s01_ep-09", "s01_ep-10"]
    assert ctx["callback_units"] == ["s01_ep-01"]
    assert ctx["extracts_included"] == 10
    assert "CALLBACK [s01_ep-01]" in ctx["context_text"]

    # Protocol log recorded init + 10 ingests + 1 seal = 12 events
    proto_lines = (sdir / "protocol_log.jsonl").read_text(encoding="utf-8").splitlines()
    assert len(proto_lines) == 12
    ledger = json.loads((sdir / "tier1_world_ledger.json").read_text(encoding="utf-8"))
    assert len(ledger["object_custody"]["leica"]["history"]) <= 6  # compacted!
