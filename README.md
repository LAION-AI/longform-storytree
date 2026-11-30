# Long-Form StoryTree

> **[Technical Report v2.0 (PDF)](docs/STORYTREE_MMB48_TECHNICAL_REPORT.pdf)** · **[Live Multi-Series Explorer (Standard Cut)](https://projects.laion.ai/longform-storytree/)** · **[Live Nocturne Cut 18+ Explorer](https://projects.laion.ai/longform-storytree/dark-edition.html)** · **[Live RPG Rollouts Explorer (11 Worlds · 3,520 Beats)](https://projects.laion.ai/longform-storytree/rpg-rollouts.html)** · **[Plain-English Architecture Guide](https://projects.laion.ai/longform-storytree/GUIDE.html)** · **[Scaling to 10–50+ Series (`orchestrator/`)](docs/SCALING_ARCHITECTURE.md)**

**An agentic harness, original-StoryTree-faithful Series & Season Root specification, craft playbook, silent anti-cliché guard (`G34`), deterministic W/M/N state/ToM engine, and multi-series API fleet orchestrator (`10–50+` series) for planning and writing multi-season TV series (HBO-style prestige screenplays by default) and long-form novel series — and for generating 500k–800k+ token long-context Theory-of-Mind (MMB-48) benchmarks.**

Long-Form StoryTree merges two foundations:

1. **[`LAION-AI/storytree`](https://github.com/LAION-AI/storytree)** — layered narrative graph (`root → exposé → meta → drama structure → plots → entities → events → scenes → prose`), RFC 6902 JSON Patch event-sourcing, deterministic `timeline.fold()`, graph invariants, scaffolded one-structure-per-call generation, Frey I & II + screen-craft discipline, anti-slop prose constraints, and hard-marking rubrics.
2. **MMB-48 (*When Minds Diverge*)** — the 3-layer **W / M / N** ontology (World truth vs. per-agent Minds vs. Narrative/Control), 48 mental-model and narrative-state breakdown classes (`F01–F48`), 4-way validity judgments (`VALID`, `GENERATOR_FAILURE`, `AUTHORIZED_WORLD_CHANGE`, `UNDERDETERMINED`), nested Theory of Mind up to 3rd order (`B_A(B_B(B_C(p)))`), observability/provenance/message-latency tracking, and clean-vs-corrupted long-context evaluation (`T1–T7`).

---

## Why This Exists (Two Coupled Goals)

### Goal 1 — High-Quality Long-Form Generation (500k–800k+ Tokens)
Generate full TV seasons (8–13+ hour-long episodes, multi-season continuable) or multi-volume novel series where:
- **Prose is the last thing written.** Every episode, scene, and beat is grounded in an inspectable, diffable, mechanically folded state graph.
- **Default medium is HBO-style prestige TV screenplay**: dialogue-forward (~65–75% speech), sharp subtext, distinct character voices, lean camera-only action lines, zero bloated narration. Novel-series prose is supported as a first-class alternative medium.
- **Zero accidental state drift or omniscience leaks.** Every world change, belief update, alias reveal, delayed message, goal shift, and promise is tracked mechanically in `W / M / N` ledgers.

### Goal 2 — Long-Context ToM & Mental-Model Breakdown Benchmark
Because the clean season's latent StoryTree records every character's hidden mental state, perception, subtext, implicit facts, and nested beliefs beat-by-beat across 500k–800k tokens:
1. **Multi-Hop Long-Context QA**: Generate questions requiring synthesis across multiple scenes and episodes (emotions, intentions, physical shifts, 1st–3rd-order ToM, implicit subtextual facts). A tested model sees *only* the finished 500k–800k screenplay/novel prose; a small local LLM Judge grades answers using the latent StoryTree ground truth + evidence spans.
2. **MMB-48 Subtle Planted Breakdown Benchmark**: Fork the verified clean season (never mutating the clean master) and plant **~3 subtle, stylistically camouflaged breakdowns per each of the 48 MMB-48 classes (~144 per season)** plus matched negative controls (valid character misunderstandings, valid improvisations, authorized edits, underdetermined cases). Evaluate tested models (single long-context call or agentic harness) on detection, localization, classification, causal explanation, and minimal repair.

---

## Repository Map

| Path | Role |
|---|---|
| [`AGENT_HARNESS.md`](AGENT_HARNESS.md) | **Start here if you are an AI agent.** End-to-end execution protocol from `series_root` to finished episode screenplays, QA packs, and MMB-48 forks. |
| [`CHANGELOG_FROM_STORYTREE.md`](CHANGELOG_FROM_STORYTREE.md) | Explicit catalogue of every bug, inconsistency, and scale limitation in `LAION-AI/storytree` and how Long-Form StoryTree fixes each one. |
| [`skills/`](skills/) | **9 sliced, load-on-demand agent skills** (load ONLY the skill for your active stage to preserve instruction-attention budget). |
| [`reference/`](reference/) | Distilled Frey I & II + screen-craft sheet, dramaturgy cheat sheet, provenance-backed prose anti-slop rules, hard-marking judge rubrics, and `mmb48_taxonomy.json`. |
| [`engine/`](engine/) | Pure Python 3.11+ stdlib deterministic runtime: RFC 6902 JSON Patch (`jsonpatch.py`), full schemas (`schemas.py`), W/M/N multi-episode/multi-season fold (`fold.py`), G1–G38 + M1–M12 validator (`validate.py`), benchmark/fork packager (`benchmark.py`), and CLI (`cli.py`). |
| [`examples/mini_season_pilot/`](examples/mini_season_pilot/) | Complete, zero-error validated 2-episode HBO prestige mini-season pilot exercising every layer, a multi-episode cliffhanger event, 3rd-order ToM beat patches, Fountain scripts, multi-hop QA, and a subtle MMB-48 fork. |
| [`tests/test_engine.py`](tests/test_engine.py) | Deterministic unit and injected-error test suite verifying the fold, validator, carryover, leakage checks, and pilot fixture. |
| [`rpg_pipeline/`](rpg_pipeline/) | Long-form Text-RPG Rollout Pipeline (`state_engine.py`, `validators.py`, `player_personas.py`, `rollout_runner.py`, `build_fleet_explorer.py`, `prompts/storyteller_system_v2.txt`, `test_rpg_pipeline.py`) for deterministic multi-chunk W/M/N text-RPG rollouts with complex conditional triggers & multi-hop QA export. |
| [`benchmark_suite/`](benchmark_suite/) | **StoryTree-MMB48 Working Benchmark Harness** (`story_loader.py`, `schema.py`, `eval_harness.py`, `audit_tracker.py`, `build_whitepaper_pdf.py`) — Mode 1 (Single-Pass) + Mode 2 (Agentic Scratchpad), `0/1/2` scoring rubric, Stage-1 Flash Judge & Stage-2 Local Open-Weights Judge (OpenAI-compatible endpoint). |
| [`benchmarks/`](benchmarks/) | **37 / 37 Verified Benchmark Worlds** (`26` Multi-Episode Series + `11` 5-Season 320-Beat RPGs, `3,826,572` Clean-Gold words / `~5.09M` tokens): immutable `clean_gold/`, **3,552 Uniform Track-A QA items** (`8×12 = 96`/world, `13,824` exact verbatim evidence spans), and **5,328 subtle Track-B MMB-48 breakdowns** (`3×48 = 144`/world) + **768 unedited negative controls** (`0` collisions, `0` leakage). |
| [`docs/STORYTREE_MMB48_TECHNICAL_REPORT.pdf`](docs/STORYTREE_MMB48_TECHNICAL_REPORT.pdf) | **14-Page Technical Report (v2.0)** with a standalone plain-English 1-page Executive Summary for outsiders, full QA & 48-class MMB-48 specs, worked scoring examples, and live 37/37 corpus table. |
| [`tests/test_benchmark_suite.py`](tests/test_benchmark_suite.py) | Automated regression tests verifying all 37 stories, strict `8×12` QA quotas, immutable `3×48` fork collision/leakage guards, Mode-2 sandbox, and `0/1/2` scoring (`4/4` passing). |
| [`rpg_rollouts/`](rpg_rollouts/) | **11 Complete 5-Season Text-RPG Worlds (320 beats each = 3,520 validated beats, 0 errors/0 warnings/0 em-dashes, 1.45M visible words / ~8.62M total tokens w/ notes, 10,215 inline W/M/N ops, 387 conditional triggers, 8,522 Benchmark QA items)** — including 18+ HBO worlds & Strict Clean PG (`08_odd_tuesday_in_moss_creek`), explorable live at [`docs/rpg-rollouts.html`](https://projects.laion.ai/longform-storytree/rpg-rollouts.html). |

---

## The Layer Stack (Long-Form Forward Planning Order)

```
L0  series_root.json         Series identity, multi-season engine, medium (screenplay_hbo | novel_series),
                             world rules, canon versioning, cross-season arcs
      │
L0s sNN/season_root.json     Season identity, serialization mode (serialized | episodic | hybrid),
                             cliffhanger & transition policy, pacing/density, episode count & token budget,
                             carryover state link from s(NN-1)
      │
L1  sNN/expose.json          Two-part Exposé:
                             (a) Season Exposé (2–3 pages, ending-first, full spoilers, sentence-addressable)
                             (b) Episode Exposés (1–2 pages per episode: cold open, A/B/C threads,
                                 cliffhanger/button, transition to next episode)
      │
L2  sNN/meta.json            Big questions, central dilemma (two genuinely costed horns), external &
                             internal conflicts, relationship arcs, Story Mind perspectives (THEY/I/YOU/WE)
      │
L2b sNN/drama_structure.json Structural plan (version: "plan-1.0" — ZERO event IDs during planning!):
                             season macro-lens, planned anchors, acts/sequences, per-episode rhythm,
                             5-axis ending plan, Hero's Journey (with not_applicable allowed)
      │
L3  sNN/plots.json           Multi-scope causal chains (series_arc, season_arc, multi_episode_arc,
                             episode A/B/C), each with agent, resistance, stakes, spine, interference
      │
L4  sNN/entities.json        World + Mind + Control state at Season t0 (or folded from Season N-1):
                             characters, creatures, locations, objects, groups, rules/codewords.
                             Patchable dicts only (no arrays in patchable subtrees), sentence-addressable
                             backstories, speech_signature, W/M/N initial slots (beliefs up to 3rd order,
                             aliases known, goals, commitments, thresholds, affect, memories)
      │
L5  sNN/events.json          Causal Event DAG in story time.
                             - Exactly ONE primary_plot (+ secondary plots[])
                             - One OR MULTIPLE episodes[] (supports cliffhanger events spanning ep-k -> ep-k+1!)
                             - Declares W, M, and N state changes to be realized by beats
      │
L6  sNN/scenes.json          Discourse-ordered Scene Nodes (no redundant Episode Layer needed):
                             - Exactly ONE episode_id + episode_scene_index + global discourse_index
                             - Exactly ONE primary_event (whose episodes[] must contain scene.episode_id)
                             - Focalization, branch tag (canonical/flashback/dream/hypothetical)
                             - Fold-verified entry_states & exit_states, continuity_facts, bad-behaviour check
                             - CONCRETE BEATS: sensory_access, dialogue_plan, minds_delta (ToM 1st–3rd order
                               + accuracy gap + whole-life pressure), RFC 6902 W/M/N patches, async
                               messages_in_flight, implicit_facts_planted
                             - Falsifiable 6–10 line dialogue specimen + voice-swap test
      │
L7  sNN/prose/               Finished screenplay episodes (HBO Fountain default) or novel chapters,
                             checked by anti-slop scanner, restraint-cap checker, & W/M/N verifier
      │
L8  sNN/benchmark/           (a) Multi-Hop Long-Context QA + local LLM Judge ground-truth packs
                             (b) Immutable-base MMB-48 subtle breakdown forks (~3 x 48 = ~144/season)
                                 + matched negative controls + zero-leakage visible export
```

---

## Quick Start (CLI)

Requires only Python 3.11+ standard library (zero external dependencies):

```bash
cd /mnt/nvme/emobench/humaneness-long/longform-storytree

# 1. Validate the included 2-episode HBO mini-season pilot
python3 -m engine validate --series examples/mini_season_pilot --season s01

# 2. Fold W/M/N state and inspect any entity's World + Mind state at any beat/scene/episode
python3 -m engine state --series examples/mini_season_pilot --season s01 --entity ch-01 --at ep-01
python3 -m engine state --series examples/mini_season_pilot --season s01 --entity ch-02 --at sc-002#b2

# 3. Export Season 1 terminal state as Season 2 t0 carryover
python3 -m engine carryover --series examples/mini_season_pilot --from-season s01 --out /tmp/s02_entities_t0.json

# 4. Assemble clean benchmark prose + verify zero leakage + scan for AI slop
python3 -m engine assemble-prose --series examples/mini_season_pilot --season s01 --out /tmp/clean_s01.txt
python3 -m engine slop-scan --series examples/mini_season_pilot --season s01

# 5. Build and verify the MMB-48 planted breakdown fork + leakage check
python3 -m engine build-fork --series examples/mini_season_pilot --season s01 \
    --manifest examples/mini_season_pilot/s01/benchmark/mmb48_fork_manifest.json \
    --out /tmp/fork_s01

# 6. Run the full test suite (unit + injected-error detection tests)
python3 -m unittest discover -s tests -v
```
