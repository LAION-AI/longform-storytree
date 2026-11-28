# AGENT HARNESS — Operating Manual for Long-Form StoryTree

**Audience**: An autonomous AI agent (or multi-agent team) tasked with planning, validating, and writing a complete TV season / multi-season series (default: HBO-style prestige screenplay) or long-form novel series, and optionally compiling a 500k–800k+ token Long-Context ToM & MMB-48 Benchmark from the finished tree.

---

## 0. Six Non-Negotiable Operating Laws

Every rule below exists because of a **measured failure** in `LAION-AI/storytree` or a structural requirement of MMB-48:

1. **Slice Your Context — Load One Skill at a Time.**
   Never dump every skill and reference file into one prompt. Instruction attention is a finite budget (`storytree` EXP-001). Load ONLY the active stage's file from `skills/` plus the specific reference sheet it names.
2. **One Deep Structure per Call — Never Batch Psychology or Entities.**
   Models divide a fixed per-call output budget across requested items (`storytree` `docs/05` §1). Asking for 4 character psychologies or 35 entity dossiers in one pass produces hollow shells. Generate **one entity dossier**, **one episode exposé**, **one event block (8–15 events)**, **one scene card**, and **one character's deep psychology** per focused pass, then assemble deterministically.
3. **Structure and Validators Beat Prompt Pleading.**
   Never rely on "remembering" continuity across 500k tokens. Run `python3 -m engine validate` after **every single stage**. Never proceed to stage `N+1` while stage `N` has validator errors.
4. **Never Save a Regressive Repair.**
   Before accepting any revision or repair patch, re-run `python3 -m engine validate` and confirm the error count **strictly decreased** (or stayed 0). Reject patches that introduce new errors.
5. **Strict W / M / N Separation (MMB-48 Law).**
   - **W (World)**: Canonical ground truth (locations, custody, roles, physical facts, institutional rules, objective event timestamps).
   - **M (Minds)**: Per-agent beliefs (1st–3rd order), epistemic status (`true_belief | false_belief | unknown | contested | uncertain`), provenance (`origin_event`, `source_agent`, `acquisition_time`), known names/aliases, active goals, commitments, private thresholds, affect, memories.
   - **N (Narrative & Control)**: Focalization, branch tag (`canonical | flashback | dream | hypothetical | alternate`), canon version, administrator edits, author notes.
   - **NEVER update M simply because W changed.** A character's mind updates *only* via an explicit perception (`sensory_access`), message reading (`read_at` + `uptake_at`), licensed inference, or documented memory/admin event.
6. **Never Poison the Clean Master.**
   The clean canonical StoryTree and clean prose MUST contain **zero generator failures**. All valid character misunderstandings belong in the clean master. All MMB-48 planted generator failures live exclusively in `benchmark/` forks derived from an immutable copy of the clean master.
7. **Silent Anti-Promptonym & Structural Antithesis Law (`G34`).**
   LLMs default to overused "promptonyms" (*Elara, Vance, Thorne, Mercer, Kael, Cassian, Varek, Corvus, Malakor*) and generic genre slop (*obsidian, iron spire, hollow crown, whispering woods, Three Seals*). Follow `reference/anti_cliche_naming_and_tropes.md` **implicitly and silently** while naming characters, places, factions, and plots. **NEVER write anti-cliché meta-chatter, `onomastic_palette`, `structural_antitheses`, or `G34` flags into `series_root.json` or `season_root.json`!** The Story Root must remain pure, timeless creative drama; the validator enforces `G34` silently in the background.

---

## 1. Medium Profiles & Target Budgets

Choose `medium` in `series_root.json` before writing anything:

| Parameter | `screenplay_hbo` *(DEFAULT)* | `novel_series` |
|---|---|---|
| Installment unit | Episode (`ep-01` .. `ep-10`) | Book/Part (`bk-01` .. `bk-04`) or Arc-Part |
| Prose format | Fountain screenplay (`.fountain`) | Markdown chapters (`.md`) |
| Dialogue share | **65%–75%** (dialogue-driven, subtext-heavy) | 30%–55% (varied by scene) |
| Action/description rule | Lean, camera-and-microphone only; zero interior narration or literary bloat | Sensory fictive-dream prose; varied POV distance |
| Target per episode / part | 50–65 screenplay pages (~12k–18k words, ~18k–25k tokens) or extended 50k–80k token episodes for ultra-long benchmarks | 80k–150k words (~110k–200k tokens) per book |
| Full season / series target | 8–12 episodes (standard TV: ~180k–300k tokens; **benchmark long-form mode**: 20–30 episodes or 3–4 linked seasons = **500k–800k+ tokens**) | 3–5 volumes = **500k–800k+ tokens** |

> **Token Scaling Note for 500k–800k Token Benchmarks**: A standard 10-episode HBO hour-long season is ~200k–260k tokens (~150k–190k words). To reach **500k–800k tokens** cleanly without padding scenes with bloat:
> - **Option A (Multi-Season Arc)**: Generate **2–3 continuous seasons** of 10–12 episodes each (~600k–750k tokens) using `engine carryover` so season-to-season state folds seamlessly.
> - **Option B (24-Episode Prestige/Network-Length Season)**: Generate a 22–26 episode single season (~550k–700k tokens) structured into 3 macro-pods of 7–9 episodes.
> - **Option C (Novel Series)**: Generate a 4-volume novel series (~130k–180k tokens/volume = ~520k–720k tokens).
> **Never inflate a 10-episode plot with filler scenes to hit a token count.** Scale the number of episodes/seasons or volumes instead.

---

## 2. Complete Stage-by-Stage Execution Workflow

Follow this exact sequence. Every stage names the **skill to load**, the **artifacts produced**, and the **mandatory mechanical gate** before advancing.

### Stage 0 — Series Root & Season Root
- **Load**: `skills/01_series_and_season_root.md`, `reference/craft_sheet.md` (§1–§4)
- **Produce**:
  - `series_root.json` (once per series; defines series engine, overarching multi-season premise, medium, hard world rules, canon version, tone, serialization contract).
  - `s01/season_root.json` (defines this season's serialization mode: `serialized | episodic | hybrid`; cliffhanger policy & transition rules; pacing & plot density; episode count & per-episode budgets; carryover source if `s02+`; `state_dimensions`; `plot_embedding` or narrative vector).
- **Gate**: `python3 -m engine validate --series <dir> --season s01 --stage root`

### Stage 1 — Two-Part Exposé (Season Overview + Per-Episode Exposés)
- **Load**: `skills/02_expose_season_and_episodes.md`
- **Produce**: `s01/expose.json`
  - **Pass 1A (Season Exposé)**: Decide `ending_first` (ending, concrete cost, final image), jacket copy (withholds ending), short summary, **2–3 page `season_summary_long`** (chronological, full spoilers, plain encyclopedia register), and sentence-addressable `season_synopsis` (`s01, s02, ...`).
  - **Pass 1B (Per-Episode Exposés — ONE episode per call!)**: Write `episode_exposes["ep-01"]`, `ep-02`, ... (1–2 pages / 500–900 words each): cold open/hook, A/B/C storylines, key turning points, **cliffhanger or button ending**, **transition into `ep-(k+1)`**, and sentence-addressable `episode_synopsis` (`ep01_s01`, ...).
- **Gate**: `python3 -m engine validate --series <dir> --season s01 --stage expose`
  - Also run the **Processing Fluency & World-Fact Consumption Audit** (every world fact stated is consumed later; zero named plots like "the B-plot advances").

### Stage 2 — Meta Layer & Drama Structure Plan
- **Load**: `skills/03_meta_and_drama_structure.md`, `reference/dramaturgy_cheatsheet.md`
- **Produce**:
  - `s01/meta.json` (5 focused passes: `themes` [big questions + central dilemma with two costed horns], `external_conflicts`, `internal_conflicts`, `relationship_arcs`, `perspectives` [THEY / I / YOU / WE / society]).
  - `s01/drama_structure.json` with `version: "plan-1.0"` (**CRITICAL**: during forward planning, ZERO `ev-` or `sc-` IDs may appear anywhere in `drama_structure.json` — anchors express *intended_change* and *intended_episode_window*, preventing hindsight leakage!). Covers both season-level lens/anchors/acts AND per-episode rhythm/cliffhanger map.
- **Gate**: `python3 -m engine validate --series <dir> --season s01 --stage meta_drama`

### Stage 3 — Multi-Scope Plots
- **Load**: `skills/04_plots_and_entities.md` (§ Plots), `reference/craft_sheet.md` (§2–§3)
- **Produce**: `s01/plots.json` (generate **one plot per call** for major season/series arcs, then episode-level A/B/C plots).
  - Scope tags: `series_arc`, `season_arc`, `multi_episode_arc`, `episode_a`, `episode_b`, `episode_c`.
  - Every plot has concrete `goal`, active `resistance`, `stakes`, causal `spine` (`st1, st2, ...` with `because` cross-plot edges), `interference`, `covers_synopsis`, and `outcome` (`success | partial_success | failure | transformation_of_goal | deferred_to_next_season`).
  - Forward-declare every entity ID referenced in `agent` and `resistance` so Stage 4 cannot under-declare entities.
- **Gate**: `python3 -m engine validate --series <dir> --season s01 --stage plots`

### Stage 4 — Entities Layer (`t0` World + Mind + Control State)
- **Load**: `skills/04_plots_and_entities.md` (§ Entities)
- **Produce**: `s01/entities.json`
  - **Season 2+**: Initialize first via `python3 -m engine carryover --from-season s01`, then add new season entities and time-skip deltas!
  - **Roster Completeness Pass first**: Collect every character, creature, location, key object, group/faction, and institutional rule/codeword demanded by `season_root`, `expose`, `meta`, and `plots`. (Fixes `storytree`'s under-declaration failure!)
  - **One Entity per Call**: Generate each entity dossier individually:
    - Strict **`t0` discipline** (zero ending leakage — validator G23 checks this!).
    - **No arrays in patchable subtrees** (validator G12); sentence-addressable `backstory` (`b01, b02, ...`, <=180 chars each, G13).
    - Distinct `speech_signature` for every speaking character (G25).
    - Asymmetric `relationships` to every other relevant character.
    - `state_variables` + matching `state` at `t0` (W-layer).
    - `mind` at `t0` (M-layer: `known_names_and_aliases`, `beliefs` with provenance & nested paths up to 3rd order, `goals` with effective_time/priority, `commitments`, `private_thresholds`, `affect`, `memories`).
    - `control` metadata (N-layer: `canon_version`, `active_branch`).
- **Gate**: `python3 -m engine validate --series <dir> --season s01 --stage entities`

### Stage 5 — Causal Event DAG (with Multi-Episode Cliffhanger Support)
- **Load**: `skills/05_events_and_cliffhangers.md`
- **Produce**: `s01/events.json` (generate in blocks of **8–15 events** per call, maintaining exact running state via `fold` checkpoints).
  - Every event has **exactly ONE `primary_plot`** (+ optional secondary `plots[]`) and binds to `plot_bindings` (`plot:step`).
  - Every event has **`episodes[]`** (non-empty ordered list):
    - Single-episode event: `["ep-03"]`
    - **Multi-episode cliffhanger / bridging event**: e.g., `["ep-03", "ep-04"]` with `cliffhanger_bridge` specifying where the episode cut falls, what outcome is withheld, and how `ep-04` resumes!
  - Strict causal DAG (`caused_by` / `causes` symmetric, acyclic, weakly connected, monotonic `story_time.index`).
  - Declares explicit `state_changes` tagged by layer (`W`, `M`, or `N`) with anchored `magnitude` (`10 | 25 | 50 | 75 | 100`) and `before != after`.
  - Records `observability` rules (who witnesses, who misses, who hears partially) and `async_messages` (for F29 latency).
- **Gate**: `python3 -m engine validate --series <dir> --season s01 --stage events`

### Stage 6 — Scenes & Concrete Beats (Scaffolded, Fold-Verified)
- **Load**: `skills/06_scenes_and_beats.md`, `reference/craft_sheet.md` (§5–§9)
- **Produce**: `s01/scenes.json` — **ONE SCENE AT A TIME** (or scaffolded per scene: structure → 1 call per character's deep psychology → concrete beats + RFC 6902 patches → falsifiable dialogue specimen → assemble).
  - Every scene has **exactly ONE `episode_id`** + `episode_scene_index` + global `discourse_index`.
  - Every scene has **exactly ONE `primary_event`** (and `scene.episode_id` MUST appear in `primary_event.episodes`).
  - Explicit `focalization`, `branch` (`canonical | flashback | dream | hypothetical | alternate`), `location`, `present[]`, `continuity_facts`, `someone_behaves_badly`.
  - **Concrete Beats (`beats[]`)**:
    - `sensory_access` map per present/nearby actor (`full | partial | none`, modality, attention, perceived/omitted spans).
    - `action_summary` + `dialogue_plan` (subtext, tactics, interruptions, codewords/irony).
    - `minds_delta` (per-character wants/feels/shows/conceals + **1st–3rd-order ToM** + `accuracy_gap` + **whole-life pressure** from StoryTree's People-not-Puppets checklist).
    - `changes[]` carrying exact **RFC 6902 JSON Patch ops** against `W`, `M`, or `N`, with `before != after`, provenance (`origin_event`, `source_agent`, `acquisition_time`), and `plot_justification` (which plot step & dramaturgical goal it serves).
    - `messages_in_flight[]` (send / deliver / read / uptake timestamps).
    - `implicit_facts_planted[]` (subtextual facts the prose must imply without lecturing — gold seeds for long-context multi-hop QA!).
  - **Falsifiable `specimen_exchange`**: 6–10 lines of actual dialogue at the scene's turning point + explicit **voice-swap test**.
  - **Fold Check after every episode (or every 5 scenes)**: Run `python3 -m engine fold` and verify `entry_states` / `exit_states` match the mechanical fold to the exact value!
- **Gate**: `python3 -m engine validate --series <dir> --season s01` (MUST report **0 errors** across G1–G38 & M1–M12!).

### Stage 7 — Prose Realization (Default: HBO Prestige TV Screenplay; Optional: Novel Series)
- **Load**: `skills/07_prose_hbo_and_novel.md`, `reference/prose_constraints.md`
- **Produce**: `s01/prose/ep-XX_sc-YYY.fountain` (or `.md` for novel series), **one scene per call**.
  - Feed the prose writer ONLY: the scene card, its concrete beats, the characters' `speech_signature` and `minds_delta`, the folded `entry_states` (filtered by character access!), the immediately preceding scene's closing lines for rhythm continuity, and `reference/prose_constraints.md`.
  - **Verify after every scene**:
    1. Run `python3 -m engine slop-scan` (catches banned somatic tells, "not just X, but Y", voice-modifier tags, restraint-tic overuse).
    2. Semantic & W/M/N audit: every beat's required event, implicit fact, and epistemic boundary is realized; ZERO unpermitted character knowledge leaked from narrator/author notes (F01, F02, F07, F08, F13, F29, F43, F47).
    3. Cross-model / blind rubric spot-check (`reference/judge_rubrics.md`) — never trust the composer's self-praise.
- **Post-Generation Structural Audit**: Optionally run observed drama-structure check comparing `drama_structure.json` (`plan-1.0`) against actual realized `events.json` (`observed-1.0`) to measure structural drift.

### Stage 8 — Multi-Season Carryover (Optional: Season 2..N)
- Run `python3 -m engine carryover --series <dir> --from-season s01 --out <dir>/s02/entities_t0_seed.json`.
- Records `s01` terminal `W / M / N` snapshot, resolves inter-season time-skip events explicitly as stamped transitions (never silent resets!), and starts `s02/season_root.json`.

### Stage 9 — Long-Context Benchmark Compilation (QA + MMB-48 Planted Forks)
- **Load**: `skills/08_long_context_benchmark.md` and `skills/09_mmb48_breakdown_injection.md`, `reference/mmb48_taxonomy.json`
- **Produce**:
  1. **Clean Master Corpus**: `python3 -m engine assemble-prose` → single concatenated 500k–800k token season screenplay/novel with neutral headers (`EPISODE 1 — SCENE 1 [S001]`), zero metadata/gold leakage.
  2. **Multi-Hop Long-Context QA Pack** (`sNN/benchmark/multihop_qa.jsonl`): Multi-scene/multi-episode questions probing hidden emotions, intentions, physical state changes, and 1st–3rd-order ToM, bundled with latent StoryTree ground-truth excerpts for the small local LLM Judge.
  3. **MMB-48 Subtle Planted Breakdown Fork** (`sNN/benchmark/mmb48_fork_manifest.json` → `python3 -m engine build-fork`):
     - ~3 subtle, stylistically camouflaged instances per each of the 48 MMB-48 classes (~144 breakdowns per ~700k-token season) + matched negative controls (`VALID` misunderstandings, `AUTHORIZED_WORLD_CHANGE`, `UNDERDETERMINED`).
     - Verified by `python3 -m engine check-leakage` to ensure ZERO F-IDs, gold labels, or author notes leak into the visible test text.

---

## 3. Parallelization Rules (When Running Multi-Agent Teams)

From MMB-48 (Part III) and `storytree` (`distill/WHITEPAPER-SWARM.md`):
- **Parallelism is NOT independence.** Never generate two scenes concurrently if their write sets touch the same exclusive resource or character location without precomputed fixed boundary snapshots.
- **Two-Phase Commit Workflow**:
  1. **Phase A (Central Semantic Commit)**: Plan and fold `events.json` and scene boundary snapshots (`entry_states` / `exit_states`) centrally so every scene has an immutable, conflict-free contract (`base_version`).
  2. **Phase B (Parallel Realization)**: Once `scenes.json` passes `engine validate` with 0 errors, prose writing for all scenes in an episode (or across episodes) can run **embarrassingly in parallel**, because every scene's state contract, dialogue specimen, and epistemic boundaries are already locked.
  3. If a prose writer invents an unplanned canonical detail, place it in a proposal queue; either trim it back to contract or update the central event/scene ledger and re-validate only its downstream dependency cone.

---

## 4. Minimum Quality Gate Checklist (Before Shipping Any Season)

- [ ] `python3 -m engine validate` reports **0 errors** (G1–G38, M1–M12).
- [ ] `python3 -m engine slop-scan` reports **0 hard banned tells** and within-cap restraint tics.
- [ ] Every speaking major/supporting character passes the **attribution-removed voice-swap test**.
- [ ] Every episode delivers its declared `cliffhanger_or_button` and clean transition into the next episode.
- [ ] At least 20% of scenes contain genuine friction / `someone_behaves_badly` (no polite-ethics-only theatre).
- [ ] `python3 -m engine check-leakage` reports **0 leaks** in all public benchmark exports.
- [ ] Clean master and MMB-48 breakdown fork are strictly separated; clean master has **0 generator failures**.
