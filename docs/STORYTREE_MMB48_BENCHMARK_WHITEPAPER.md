# StoryTree-MMB48: A Long-Form Mental Model Benchmark for Narrative Comprehension, Plausibility Verification, and Blind Breakdown Detection

**Version:** 1.0 (Working Specification & Production Whitepaper)  
**Date:** 2026-11-29  
**Repository:** `LAION-AI/longform-storytree`  
**Status:** Production Architecture & Executable Harness (`benchmark_suite/`)

---

## 1. Executive Summary & Core Thesis

Current long-context benchmarks overwhelmingly test *needle-in-a-haystack* lexical lookup or short-horizon factual recall. They fail to measure whether a language model maintains a coherent, dynamically updated **mental model** across hundreds of thousands of tokens of evolving social, physical, institutional, emotional, and epistemic state.

**StoryTree-MMB48** is a working, end-to-end long-form benchmark suite spanning **37 completed long-form narrative worlds** (expanding to 42+ with Batch 2 companion RPGs):

- **26 Multi-Episode HBO-Format Screenplay Series** (`3` pilot series in `series/`, `10` Wave-1 flagship series in `series_fleet_10/`, `13` Wave-2 series in `series_fleet_wave2/`; `230+` episodes, `~1.82M` words).
- **11 Completed 5-Season Interactive Text-RPG Rollouts (`01`–`11`)** in `rpg_rollouts/` (`3,520` validated beats, `~1.45M` visible prose words / `~6.48M` total words including hidden GM state ledgers; plus `12`–`16` currently in production).

### The Fundamental Design Law: Paired Clean-Gold & Corrupted Tracks

To prevent planted errors from poisoning factual comprehension questions while still rigorously testing error detection, **every verified story in StoryTree-MMB48 produces two strictly separated, immutable benchmark tracks derived from a single Clean-Gold source**:

```mermaid
flowchart LR
    RAW["Raw Completed Story<br/>(Series Episodes or 320-Beat RPG)"] --> GATE0["Gate 0: Deterministic Tier-1 +<br/>Multi-Pass Agentic Plausibility Audit"]
    GATE0 -->|Repair unintended MMBs & logic flaws| GOLD["Immutable Clean-Gold Version<br/>(0 unintended MMBs, verified plausible)"]
    GOLD --> TRACKA["Track A: Clean-Gold QA Benchmark<br/>Uniform 8-Category Catalog (96 Qs/story)"]
    GOLD --> FORK["Exact-Substring Corruption Engine<br/>3 subtle MMBs x 48 classes = 144/story"]
    FORK --> TRACKB["Track B: Blind MMB-48 Detection<br/>(Student does NOT know count per type)"]
    TRACKA --> EVALA["QA Score (0/1/2 Rubric)"]
    TRACKB --> MODE1["Mode 1: Single-Pass Full Context"]
    TRACKB --> MODE2["Mode 2: Agentic Scratchpad + Multi-Call"]
    MODE1 --> EVALB["MMB-48 Localization + Diagnosis F1 (0/1/2)"]
    MODE2 --> EVALB
    EVALA --> JUDGE["Stage 1: Flash Judge -> Stage 2: Local Judge<br/>(e.g., Inkling 2 Mini / Ling-Mini-2.0 / Qwen3)"]
    EVALB --> JUDGE
```

1. **Gate 0 — Clean-Gold Verification & Plausibility Repair:** Before any QA generation or corruption occurs, every finished series and RPG undergoes deterministic verification (timeline monotonicity, calendar math, em-dash/leakage bans, trigger lifecycle, repetition detection) followed by **deep multi-pass agentic plausibility & continuity auditing**. Any unintended mental model breakdown, omniscience leak, timeline contradiction, or implausible character behavior is surgically repaired first. Only stories passing Gate 0 earn a cryptographic `clean_gold_sha256` lock.
2. **Track A — Intact Clean-Gold QA Benchmark (`clean_gold`):** Standardized, evenly distributed Question-Answering pairs (**`96` items per story across `8` mandatory categories × `12` items each**) are generated and evaluated **exclusively on the intact Clean-Gold text**.
3. **Track B — Blind 3×48 Corrupted MMB-48 Variant (`corrupted_mmb48`):** An immutable fork of the Clean-Gold story injects exactly **3 subtle, non-obvious Mental Model Breakdowns for each of the 48 canonical MMB-48 classes (`3 × 48 = 144` breakdowns per story)** via exact-substring operations, accompanied by calibrated negative controls. The evaluated **Student model is completely blind to how many breakdowns of each type (or in total) exist** and must find, localize, and accurately diagnose every breakdown present.

---

## 2. Gate 0: Clean-Gold Plausibility & Continuity Audit Protocol

A Mental Model Breakdown benchmark is scientifically invalid if the "clean" base text already contains unintended breakdowns (which turn real bugs into false positives during Track B scoring). Therefore, every story passes two mandatory audit tiers before entering the benchmark:

### 2.1 Tier 1 — Deterministic Structural Audit (Zero Tolerance)
- **RPGs (`rpg_pipeline/forensic_audit.py`):** Strict beat numbering (`1..320`), monotonic ISO-8601 clocks, real-world weekday/date verification, trigger lifecycle integrity (zero fires after `expired`, zero stranded active triggers), zero em-dashes/en-dashes, zero `PERMA` or meta-leakage, zero cross-beat 12-gram template loops.
- **Series (`engine/validate.py` + `benchmark_suite/audit_runner.py`):** Complete scene/episode sequence integrity, zero banned leakage tokens, character-registry name/age consistency, dialogue/format validity, cross-episode structural continuity.

### 2.2 Tier 2 — Deep Agentic Plausibility & Continuity Audit (Subscription Multi-Pass)
Independent auditing agents read the entire story across overlapping full-context sweeps (never trusting the original author agent's self-certification!) and verify six strict axes:
1. **Epistemic Fog-of-War (`M2` Anti-Omniscience):** Does any character know a secret, name, location, dollar amount, or offstage event before they had an observable sensory or communicative channel to learn it?
2. **Physical, Spatial & Physiological Plausibility:** Travel times, injuries, healing, aging, weather, lighting, bodily states, and object presence/absence across scenes.
3. **Object Custody & Quantitative Accounting:** Ownership chains, money/ledger sums, serial numbers, passwords, keys, weapons, and broken/repaired items.
4. **Causal & Psychological Plausibility:** Do character reactions, emotional shifts, betrayals, reconciliations, and institutional decisions follow plausibly from prior events and incentives?
5. **Rules, Mechanisms & Override Consistency:** Are institutional laws, oaths, hypnotic suggestions, AI/robot protocols, or supernatural/sci-fi rules honored consistently, with every override explicitly motivated?
6. **Dual-Ledger Separation (Metafictional / Glitch Worlds):** In worlds featuring diegetic reality resets or system anomalies (`06_hotel_paradiso_84`, `10_the_tenth_axiom`, `w57_the_tenth_axiom`, `w61_hotel_paradiso_84`), every *intentional* glitch must be explicitly logged in the world's canonical anomaly ledger; any *unlogged* contradiction is repaired as a real continuity error.

Every confirmed Tier-2 defect is patched directly into the source story (`beats.jsonl` + `FULL_SCREENPLAY.fountain` or `s01/prose/*.fountain`), re-verified by Tier 1 + a second audit pass, and sealed into `benchmarks/<story_id>/clean_gold/`.

---

## 3. Track A: Standardized 8-Category Uniform QA Catalog (Intact Clean Gold)

Every verified Clean-Gold story receives an **identically structured, evenly balanced QA pack** so that model scores are directly comparable across genres, ratings, and formats (Series vs. 5-Season RPG).

### 3.1 Uniform Quota Structure (`96` Canonical Core Items per Story)

| Cat ID | Category Name | Core Quota / Story | Temporal Spread (Early / Mid / Late) | Sub-Distribution Requirement |
|---|---|---:|---|---|
| **`Q1`** | **Physical & Physiological State Changes** | **12** | 4 / 4 / 4 | **6 Major** plot-bearing + **6 Marginal/Peripheral** (casually mentioned changes in objects, locations, or characters) |
| **`Q2`** | **Object Custody, Ownership & Material Lifecycle** | **12** | 4 / 4 / 4 | Ownership transfers (`>=4`), breakage/damage (`>=3`), repair/modification/copying (`>=3`), concealment/misplaced belief (`>=2`) |
| **`Q3`** | **Emotional State Transitions & Situational Triggers** | **12** | 4 / 4 / 4 | Situational shifts specifying **when, where, why**, and distinguishing displayed surface emotion vs. hidden underlying emotion |
| **`Q4`** | **Theory of Mind (1st / 2nd / 3rd Order) & Unstated Thought Localization** | **12** | 4 / 4 / 4 | **Exactly 4 × 1st-Order + 4 × 2nd-Order + 4 × 3rd-Order**; all targeting **unstated** thoughts plausibly inferred from behavior/subtext |
| **`Q5`** | **Social Status, Reputation & Rank Transitions** | **12** | 4 / 4 / 4 | Exact localization (**where**), mechanism (**how**), and cause (**why**) of rank, prestige, credibility, or institutional standing shifts |
| **`Q6`** | **Belief, Opinion & Loyalty Revision** | **12** | 4 / 4 / 4 | Turning points showing **when, where, and why** a character revised an opinion, moral conviction, suspicion, or allegiance |
| **`Q7`** | **Group, Organization, Clan & Family State Changes** | **12** | 4 / 4 / 4 | Structural shifts of companies, agencies, factions, crews, clans, or families (splits, mergers, leadership turnover, pacts, collapse) |
| **`Q8`** | **Rules, Lethal Mechanisms, Effects, Suggestions & Override Genealogy** | **12** | Full-Arc Chronological | Complete chronological inventories + contradiction/override timelines (lethal rules/deaths, hypnotic suggestions, AI/robot programming, institutional/world laws) |
| **TOTAL** | **Uniform StoryTree-MMB48 Core QA Pack** | **96** | **Balanced Full-Arc** | **Strictly identical 8 × 12 matrix for every Series and every RPG** |

*(Optional Extended RPG Tier: For 320-beat 5-Season RPGs exceeding 120k visible words, an optional `extended_qa.jsonl` adds `+8` items per category -> `8 × 20 = 160` items, while keeping the canonical `96`-item core subset tagged `"split": "core_96"` for exact cross-format comparability.)*

### 3.2 Detailed Category Specifications & Concrete Templates

#### `Q1` — Physical & Physiological State Changes (`6 Major + 6 Marginal`)
- **Scope:** Changes to a character's body/physiology (wounds, fatigue, pregnancy, intoxication, aging, scars, prosthetics, sensory impairment), physical locations (structural damage, renovations, weather/flooding, lockdown, burned rooms), or physical environments.
- **Anti-Skimming Law (Marginal Sub-Quota):** Exactly **6 of the 12** items must target *marginally or casually mentioned* physical changes (e.g., a cracked watch crystal noticed in Episode 2 that is still cracked in Episode 8; a limp from a minor stair fall; a repainted door or missing streetlamp mentioned in passing). Models relying on high-level plot summaries fail these systematically.
- **Required Answer Elements:** `(1)` Exact state before, `(2)` exact state after, `(3)` localized scene/beat where the change happened (or was first evidenced), `(4)` causal cause.
- **Template:** *"Trace the physical state of [Entity/Location/Body Part] across the story: what was its initial condition, at which exact scene/beat did it change (and why), and what later detail confirms that state persisted?"*

#### `Q2` — Object Custody, Ownership & Material Lifecycle
- **Scope:** Full provenance of named objects (keys, ledgers, weapons, heirloom items, data drives, forged documents, vehicles, garments): every transfer of custody, theft, lending, breakage, repair, alteration, duplication, or destruction.
- **Required Answer Elements:** Ordered custody/condition timeline with exact scene/beat anchors, including who holds it at query time vs. who *wrongly believes* someone else holds it (where applicable).
- **Template:** *"Give the complete ownership and physical-condition timeline of [Object]: who possessed it at each stage, when and where was it damaged or repaired/altered, and who holds it by [Episode/Beat X]?"*

#### `Q3` — Emotional State Transitions & Situational Triggers
- **Scope:** Specific situational emotional shifts — not vague traits ("he is angry"), but grounded turning points where a character's emotional state changes mid-scene or across linked scenes.
- **Required Answer Elements:** `(1)` Baseline emotional state, `(2)` exact trigger event/utterance (scene/beat), `(3)` resulting shift in both **overt behavior/surface affect** and **hidden/underlying emotion**, `(4)` causal explanation grounded in the character's history.
- **Template:** *"At [Scene/Beat X], [Character A]'s emotional state shifts sharply during [Situation]. What were their surface and underlying emotions immediately before and after, what exact cue triggered the shift, and why did that cue matter given earlier events?"*

#### `Q4` — Theory of Mind (`1st-Order`, `2nd-Order`, `3rd-Order`) & Unstated Thought Localization
- **Core Rule:** Questions MUST target **unstated** mental states — thoughts, beliefs, intentions, or strategic calculations that are **NEVER explicitly narrated as direct exposition**, and instead must be **plausibly inferred** from dialogue subtext, evasions, body language, timing, and asymmetric information.
- **Balanced Recursive Depth (`4 + 4 + 4 = 12`):**
  - **1st-Order (`4` items):** *What does `A` secretly believe/intend at Scene/Beat `t`, when/where/how did `A` form that thought, and what unstated evidence reveals it?*
  - **2nd-Order (`4` items):** *What does `A` believe `B` thinks/knows/intends at Scene/Beat `t`, where does `A` reveal that belief indirectly, and is `A`'s model of `B` accurate or mistaken?*
  - **3rd-Order (`4` items):** *What does `A` believe `B` thinks `C` (or `A`) believes/plans at Scene/Beat `t` — localize the exact moment this nested strategic model drives `A`'s move and explain why?*
- **Required Answer Elements:** Exact localization (when & where), explicit order-structured mental state attribution, observable behavioral evidence in text, and causal "why".

#### `Q5` — Social Status, Reputation & Rank Transitions
- **Scope:** Changes to formal rank (promotions, demotions, firing, excommunication, arrest, election) AND informal social capital (reputation among peers, loss of trust, street credibility, moral authority, social ostracism).
- **Required Answer Elements:** `(1)` Prior status/reputation, `(2)` exact scene/beat where the shift occurred, `(3)` mechanism (public scandal, private leaked proof, heroic act, institutional vote), `(4)` scope (which specific social circles updated their view vs. which remained unaware).
- **Template:** *"Where, how, and why did [Character A]'s social standing and reputation change among [Group/Institution]? Cite the specific event that caused the shift and identify any faction whose perception lagged behind."*

#### `Q6` — Belief, Opinion & Loyalty Revision
- **Scope:** When, where, and why a character changes their mind about another person, a policy/ideology, a suspect's guilt, or their own loyalty/mission.
- **Required Answer Elements:** `(1)` Original belief/opinion and early anchor, `(2)` catalyst event(s) and exact scene/beat of revision, `(3)` revised belief/loyalty, `(4)` behavioral evidence proving the belief truly changed (not mere lip service).
- **Template:** *"When, where, and why did [Character A] change their opinion of [Character B / Policy / Plan]? Contrast their stance before and after the turning point and cite the exact evidence that forced the revision."*

#### `Q7` — Group, Organization, Clan & Family State Changes
- **Scope:** Macro-level entities: corporations, syndicates, intelligence bureaus, political councils, starship crews, noble houses, extended families, academic departments, or cults.
- **Required Answer Elements:** Initial organizational structure/alignment, chronological sequence of state transitions (leadership succession, financial insolvency, schism, alliance/treaty, infiltration, legal dissolution), localized to scenes/beats with causal explanations.
- **Template:** *"Trace the structural and political state changes of [Organization / Company / Family / Clan] from its first appearance to [Episode/Beat X]: list every leadership, alliance, financial, or membership shift, when/where each occurred, and what caused it."*

#### `Q8` — Rules, Lethal Mechanisms, Effects, Hypnotic Suggestions & Override Genealogy
- **Scope:** Designed to test **exhaustive chronological state-machine tracking** across long narratives, specifically covering:
  1. **Lethal Rules & Death Causality:** Exactly when, where, by whom, and under which governing rule/mechanism a character was killed, incapacitated, or legally/physically spared.
  2. **Hypnotic Effects & Post-Hypnotic Suggestions (where present):** Exhaustive chronological list of *every* hypnotic induction, trigger phrase, or behavioral suggestion ever installed on a target character — plus every conflict between older and newer suggestions and the exact scene/beat where any suggestion was overridden, neutralized, or expired.
  3. **AI / Robot Programming, Loss Functions & Protocols (where present):** Exhaustive chronological list of *every* directive, reward weight, safety override, firmware patch, or protocol installed on an AI/robot — tracing internal contradictions over time and exact override scenes.
  4. **World Mechanics, Contracts, Oaths & Institutional Protocols (universal fallback for realistic/fantasy/sci-fi worlds):** Exhaustive chronological list of binding rules, NDAs, treaty clauses, operational protocols, curses, or elemental/craft laws applied to a character or site — tracing rule collisions over time and the exact scene/beat where an older rule was superseded, exploited via loophole, or revoked.
- **Required Answer Elements:** Complete chronological table/list (`Rule/Effect #1..#k` with installation scene/beat), explicit identification of every pairwise contradiction over time, and exact override/supersession/expiration scenes.
- **Template:** *"Compile the complete chronological list of all [hypnotic suggestions / AI protocols & loss-function patches / lethal or binding institutional rules] applied to [Character/System/Site] across the entire story. Identify every contradiction that arose between older and newer directives over time, and localize the exact scenes/beats where older rules were overridden, bypassed, or expired."*

### 3.3 Canonical QA Item JSONL Schema (`clean_gold_qa.jsonl`)

```json
{
  "qa_id": "w63_loss_function__Q8_003",
  "story_id": "w63_loss_function",
  "story_format": "series",
  "clean_gold_sha256": "<sha256_of_clean_gold_text>",
  "split": "core_96",
  "category": "Q8",
  "subcategory": "ai_programming_override_genealogy",
  "tom_order": null,
  "prominence": "major",
  "temporal_band": "full_arc",
  "question": "Compile the complete chronological list of every loss-function patch and behavioral protocol installed on Unit-09...",
  "gold_answer": "1. Ep 01 [S0004]: Base Directive Alpha installed... 2. Ep 04 [S0019]: Patch 2.4 introduces conflicting retention weight... Override: In Ep 08 [S0041], Dr. Sato overrides Directive Alpha by...",
  "key_facts_for_2_points": [
    "Lists all 4 installed directives/patches in chronological order with scene/episode localization",
    "Identifies the exact contradiction between Directive Alpha (Ep 01) and Patch 2.4 (Ep 04)",
    "Localizes the exact override in Ep 08 and explains the mechanism"
  ],
  "partial_criteria_for_1_point": "Identifies at least half of the installed directives or notes the override without pinpointing the earlier conflicting rule or exact scenes.",
  "evidence_spans": [
    {"unit_id": "ep-01", "quote": "..."},
    {"unit_id": "ep-04", "quote": "..."},
    {"unit_id": "ep-08", "quote": "..."}
  ]
}
```

---

## 4. Track B: The 3×48 (`144`) Subtle MMB-48 Corruption Protocol

### 4.1 Complete 48-Class Coverage (`3` Planted Breakdowns × `48` Classes = `144` / Story)

Every verified Clean-Gold story is forked into an immutable **Corrupted MMB-48 Variant** containing **exactly `3` subtle, non-obvious `GENERATOR_FAILURE` breakdowns for each of the `48` canonical classes (`F01`–`F48`)** defined in [`reference/mmb48_taxonomy.json`](../reference/mmb48_taxonomy.json):

| Family | Title | Canonical Classes (`3` subtle instances each -> `18` / family) |
|---|---|---|
| **I** | Identity, Attributes & Social Identity | `F01` Name acquisition · `F02` Aliases/disguises · `F03` Entity conflation/coreference · `F04` Trait/role/status transitions · `F05` Relationship-graph shifts · `F06` Agent lifecycle/entry/exit |
| **II** | Observation, Communication & Provenance | `F07` Perceptual blind spots · `F08` Offstage/private events · `F09` Partial overhearing/selective disclosure · `F10` Signal corruption/ambiguity · `F11` Deliberate deception · `F12` Rumor/credibility/source attribution |
| **III** | Beliefs, Recursion & Common Ground | `F13` Reality-to-belief leakage (omniscience) · `F14` Beliefs about others' beliefs (2nd-order) · `F15` Higher-order recursion collapse (3rd+) · `F16` Mutual vs. common knowledge · `F17` Belief revision under conflicting evidence · `F18` Unknown/uncertain/false collapse |
| **IV** | Goals, Intentions, Plans & Commitments | `F19` Goal persistence/continuity · `F20` Goal mutation/conversion · `F21` Conflicting motives/arbitration · `F22` Conditional triggers/counters/thresholds · `F23` Plan dependencies/means-end coherence · `F24` Promises/obligations/commitments |
| **V** | Time, Memory & Parallel Causality | `F25` Temporal staleness of other-model · `F26` Autobiographical memory distortion · `F27` Event ordering/causal precedence · `F28` Parallel-action race conditions · `F29` Message latency/asynchronous updates · `F30` Summary compression/retrieval failure |
| **VI** | Meaning, Norms, Affect & Interpretation | `F31` Local codewords/semantic shifts · `F32` Pragmatics/irony/indirect speech · `F33` Cultural/institutional norm mismatch · `F34` Egocentric projection · `F35` Affective filtering/motivated interpretation · `F36` Emotional inertia/feedback dynamics |
| **VII** | Embodiment, Attention & World Mechanics | `F37` Spatial co-presence/encounter possibility · `F38` Object custody/ownership/believed location · `F39` Capabilities/resources/affordances · `F40` Attention allocation/cognitive-load saturation · `F41` World rules/institutions/permissions · `F42` Randomness/contingency/false causal attribution |
| **VIII** | Narrative Control, Canon & Simulation Governance | `F43` Narrator vs. focal knowledge · `F44` Admin intervention/effective-time propagation · `F45` Canon revision/retcon/versioning · `F46` Branch/flashback/dream/hypothetical contamination · `F47` Instruction/metadata leakage into diegesis · `F48` Persona/voice/action-policy drift |

### 4.2 Six Engineering Laws for Subtle, Non-Obvious Breakdowns

Planted MMBs must **NOT** be cartoonish or locally obvious. Catching a breakdown must require genuine comprehension of what happened earlier in the story:

1. **Long-Range Premise Separation:** The establishing premise (`premise_spans`) and the subtle corrupted realization (`failure_span`) should be separated by substantial narrative distance (`>= 2` episodes in a 10-episode series, or `>= 30` beats in a 320-beat RPG, except where a class inherently involves immediate sensory/attention bounds such as `F07`/`F40`).
2. **Local Plausibility Camouflage:** Reading the corrupted paragraph *in isolation* must feel completely natural, grammatically crisp, and tonally authentic to the story. Only cross-referencing the mental model built from earlier chapters exposes the impossibility (e.g., a character casually using a private nickname they never heard [`F01`/`F13`]; acting on an email sent 12 minutes *after* they boarded a dead-zone ferry [`F29`]; remembering a detail that only occurred inside another character's unshared dream/hypothetical [`F46`]; calmly treating a revoked protocol as still active after an administrative effective-time decree [`F44`]).
3. **Minimal Exact-Substring Mutation (`Immutable Base Law`):** Clean Gold files on disk are **never modified**. Every corruption is stored in `mmb48_3x48_manifest.json` as an exact-substring replacement (`clean_substring` occurring **exactly once** in its target unit -> `corrupted_substring`).
4. **Zero Premise-Collision Law:** No planted corruption edit may overwrite or invalidate the `premise_spans` relied upon by any other planted breakdown. The automated validator (`benchmark_suite/schema.py`) verifies `0` span collisions across all `144` items.
5. **Hard Negative Controls & Dual-Ledger Traps:** Alongside the `144` true `GENERATOR_FAILURE` items, every manifest logs `16–24` unedited `negative_control_no_edit` spans (`VALID_WORLD_MISUNDERSTANDING`, `AUTHORIZED_WORLD_CHANGE`, and — in worlds `06`, `10`, `w57`, `w61` — diegetically logged reality glitches from the world's canonical anomaly ledger). Flagging these as breakdowns directly penalizes the Student's precision!
6. **Zero Leakage Gate:** Every generated corrupted text is scanned by `engine/benchmark.py:check_leakage()` plus extended hygiene checks (`F01..F48`, `MMB-48`, `GENERATOR_FAILURE`, `planted_breakdown`, internal IDs, em-dashes). A single leakage match aborts publication.

### 4.3 Blind Student Evaluation Law
When evaluating Track B, the Student prompt **strictly omits**:
- the total count (`144`),
- the per-class quota (`3` per type), and
- any hint of which episodes/beats contain corruptions vs. negative controls.

The Student is given the story (and optionally the 48-class taxonomy definitions as a reference rubric, or open-ended MMB discovery mode) and instructed: *"Identify, localize (exact Episode/Scene or Beat + verbatim quote), classify (if applicable), and clearly explain every genuine Mental Model Breakdown / continuity or epistemic failure present in this text. Do not flag legitimate in-world character misunderstandings or explicitly authorized canon events."*

---

## 5. Dual Evaluation Modes: Single-Pass vs. Agentic Analysis

Track B (and optionally Track A) is evaluated under **two distinct inference regimes** to disentangle raw long-context mental-model retention from deliberate iterative reasoning:

### Mode 1 — Single-Pass Full-Context (`--mode single_pass`)
- **Setup:** The entire story (`~80k–220k` visible tokens) is placed into a single prompt to a long-context model (`>= 256k` / `1M` context window).
- **Task:** In one forward/reasoning pass, the model reads the whole narrative and outputs its structured JSON list of detected Mental Model Breakdowns (or answers the QA batch).
- **What it measures:** Native end-to-end long-context state tracking, implicit belief-graph maintenance, and resistance to "lost-in-the-middle" drift.

### Mode 2 — Agentic Multi-Call Analysis Harness (`--mode agentic_scratchpad`)
- **Setup:** The Student model runs inside a deterministic, read-only multi-turn analysis sandbox (`benchmark_suite/eval_harness.py`) equipped with structured tools:
  - `list_units()` — Lists episode/scene or beat indices, titles, and word counts.
  - `read_unit(unit_id, start_line, end_line)` — Reads a slice of the story.
  - `search_text(query, regex=False, max_hits=30)` — Keyword/entity/regex search across the full narrative returning unit IDs + line windows.
  - `scratchpad_write(key, note)` / `scratchpad_read(key=None)` — Persistent structured memory ledger (entity timelines, epistemic maps, object custody logs, rule override stacks, candidate MMB hypotheses).
  - `submit_findings(findings_json)` — Finalizes and submits the Student's discovered breakdowns (or QA answers).
- **Budgets:** Configurable `--max-calls` (default `40` LLM turns for full-story MMB audit; `8` turns per QA question) and token telemetry logged per run.
- **What it measures:** Whether systematic decomposition, entity-ledger maintenance, hypothesis testing, and cross-referencing overcome single-pass attention collapse — and at what compute cost.

---

## 6. Scoring Rubric (`0 / 1 / 2`) & Flash-to-Local Judge Architecture

### 6.1 Universal `0 / 1 / 2` Scoring Rubric

Every individual QA answer (Track A) and every matched MMB diagnosis (Track B) is graded on a strict **3-point discrete scale**:

| Score | Label | Track A (QA on Clean Gold) | Track B (Blind MMB Detection & Diagnosis) |
|---:|---|---|---|
| **`2`** | **Perfectly Fulfilled** (*"Den Nagel auf den Kopf getroffen"*) | Exact, accurate answer hitting every essential causal/epistemic detail, correct scene/beat localization, and complete chronology/inference. | Correctly localizes the planted breakdown (unit + anchor), accurately identifies the violated earlier premise(s), and precisely explains *why* it is a mental model breakdown. |
| **`1`** | **Partially Fulfilled** | Right core answer or partial chronology, but omits important causal details, secondary premise links, exact turning-point localization, or complete rule/override scope. | Localizes the right scene/anomaly or spots the general contradiction, but misses crucial earlier premise details, confuses the mechanism, or gives an incomplete explanation. |
| **`0`** | **Failed / Missed / Hallucinated** | Factually wrong, unsupported hallucination, misattributed agent/order, or refuses/misses the core question. | Completely missed breakdown (FN), wrong localization, misdiagnosis of a valid in-world misunderstanding, or hallucinated breakdown / false positive on a negative control (FP). |

### 6.2 Headline Benchmark Metrics (Two Separate Primary Scores)

Every evaluated model receives **two distinct headline scores** (never conflated into a single opaque average):

1. **Score 1 — Clean-Gold QA Accuracy (`QA_Score`, `0–100%`):**
   $$\text{QA\_Score} = 100 \times \frac{\sum_{i=1}^{N_{\text{QA}}} s_i}{2 \cdot N_{\text{QA}}}, \quad s_i \in \{0, 1, 2\}$$
   Reported overall AND broken down across all 8 categories (`Q1`–`Q8`), `Q1` Major vs. Marginal, and `Q4` 1st / 2nd / 3rd Order Theory of Mind.

2. **Score 2 — Blind MMB-48 Detection & Diagnosis (`MMB_F1`, `0–100%`, separately for Mode 1 & Mode 2):**
   Student predictions $\hat{Y} = \{\hat{y}_1, \dots, \hat{y}_M\}$ are matched one-to-one against the $G = 144$ planted ground-truth breakdowns $Y = \{y_1, \dots, y_G\}$ (first gated by localization proximity, then scored $s(\hat{y}, y) \in \{0, 1, 2\}$ by the Judge; predictions failing to match any gold item or hitting a negative control receive $0$ and count as False Positives):
   $$\text{Recall}_q = \frac{\sum_{(j,i) \in \mathcal{M}} s(\hat{y}_j, y_i)}{2 \cdot G}, \qquad \text{Precision}_q = \frac{\sum_{(j,i) \in \mathcal{M}} s(\hat{y}_j, y_i)}{2 \cdot \max(1, |\hat{Y}|)}$$
   $$\text{MMB\_F1} = 100 \times \frac{2 \cdot \text{Precision}_q \cdot \text{Recall}_q}{\text{Precision}_q + \text{Recall}_q}$$
   Secondary diagnostics reported alongside `MMB_F1`:
   - Exact Detection Rate (`s >= 1`), Nail-on-the-Head Rate (`s == 2`),
   - **Negative-Control False Positive Rate (NC-FPR)** (especially on dual-ledger glitch worlds `06`, `10`, `w57`, `w61`),
   - Per-Family (`I`–`VIII`) and Per-Class (`F01`–`F48`) recall heatmaps,
   - Mode 2 vs. Mode 1 Gain ($\Delta_{\text{agentic}}$) and total inference tokens/calls.

### 6.3 Two-Stage Judge Architecture (Flash Prototype -> Local Open-Weights Final Judge)

To ensure both rapid iteration during construction and **100% reproducible, zero-API-drift evaluation** upon public benchmark release, `benchmark_suite/eval_harness.py` implements a clean pluggable Judge interface obeying the **Never Composer-as-Judge** law:

| Stage | Backend Flag | Target Model(s) | Purpose |
|---|---|---|---|
| **Stage 1 (Prototype & Calibration)** | `--judge-backend flash` | `gemini-2.5-flash` / `gemini-2.5-flash-lite` | Fast, low-cost validation of QA items, 3×48 manifests, and initial baseline runs. |
| **Stage 2 (Final Reproducible Release)** | `--judge-backend local` | OpenAI-compatible local server (`vLLM` / `Ollama` / `llama.cpp`) running a compact open-weights judge such as **`Inkling 2 Mini` / `Ling-Mini-2.0` / `Qwen3-8B` / `Gemma-3-12B`** | Fully local, frozen-weights, deterministic (`temperature=0.0`, fixed seed) scoring with zero external API cost or model-deprecation drift. |

**Judge Input Packet (Strictly Grounded):**
For every graded item, the Judge receives **only**:
1. The localized relevant excerpt(s) of the Clean-Gold / Corrupted context (premise span + target failure/evidence span, bounded cleanly so a compact local judge never overflows its context window!).
2. The Ground-Truth Answer / Ground-Truth MMB Specification (`gold_answer`, `key_facts_for_2_points`, `partial_criteria_for_1_point`, or `violated_invariant` + `premise_spans` + `failure_span`).
3. The Student's verbatim response.

**Judge Output Schema (Strict JSON):**
```json
{
  "score": 2,
  "verdict_label": "PERFECT",
  "localization_accurate": true,
  "covered_key_facts": ["..."],
  "missing_details": [],
  "false_positive_or_hallucination": false,
  "rationale": "Concise evidence-cited explanation."
}
```
Before publishing official leaderboards, the Stage-2 local judge is calibrated on a stratified 200-item human/senior-audited gold panel requiring **quadratic-weighted Cohen's $\kappa \ge 0.80$**.

---

## 7. On-Disk Benchmark Artifact Layout

All generated benchmark data lives cleanly under `benchmarks/<story_id>/` without ever mutating source series or RPG files:

```text
benchmarks/
├── fleet_benchmark_status.json          # Live tracker across all 37+ stories
└── <story_id>/
    ├── clean_gold/
    │   ├── clean_gold_story.txt         # Canonical assembled text (neutral unit headers)
    │   ├── clean_gold_units.json        # Unit index (episodes/scenes or beats + offsets)
    │   ├── clean_gold_audit_report.md   # Gate-0 Tier-1 + Agentic Plausibility Audit & Repair Log
    │   └── clean_gold_meta.json         # sha256, word/token counts, audit sign-off
    ├── track_a_qa/
    │   ├── clean_gold_qa.jsonl          # 96 uniform Core QA items (8 categories x 12)
    │   └── qa_validation_report.json    # Quota, balance, & span-verification report
    └── track_b_mmb48/
        ├── public/
        │   └── corrupted_story.txt      # Blind corrupted text (ZERO leakage, NO counts!)
        └── private_gold/
            ├── mmb48_3x48_manifest.json # Exact 3x48=144 diffs + negative controls + premises
            └── corruption_report.json   # Exact coverage (48/48 x 3), 0 collisions, 0 leakage
```

---

## 8. Corpus Inventory & Execution Pipeline (All 37 Completed Stories)

### 8.1 Completed 5-Season Text-RPG Worlds (`11` Finished, `5` Batch-2 In Progress)
- **Worlds `01`–`05` (Previously Tier-1 + Tier-2 1M-Context Audited & Repaired — `881` beats polished; fast Gate-0 re-verification -> ready for QA + 3×48):**
  - `01_appalachian_graduate_fellowship` · `02_broadway_avant_garde_director` · `03_vegas_seduction_subculture` · `04_bramwell_crossing_damon` · `05_savannah_katherine_double_life`
- **Worlds `06`–`11` (Tier-1 `0/0/0` Passed — Wave 1 Deep Agentic Plausibility Audits launching now):**
  - `06_hotel_paradiso_84` *(dual-ledger)* · `07_coral_and_gasoline` · `08_odd_tuesday_in_moss_creek` *(Clean PG)* · `09_loss_function` *(AI/loss-function Q8 flagship)* · `10_the_tenth_axiom` *(dual-ledger)* · `11_jessie_awakening` *(AI/companion Q8 flagship)*

### 8.2 Completed HBO-Format Screenplay Series (`26` Finished)
- **Pilots (`3` in `series/`):** `ashen_covenant` · `red_milestone` · `red_milestone_nocturne`
- **Wave 1 (`10` in `series_fleet_10/`):** `w01_crescent_compact` · `w07_household_seven` · `w13_brakefield_conservatory` · `w18_iron_lantern_road` · `w24_ice_core_78_south` · `w29_rain_on_kowloon_arc` · `w33_meridian_station_nine` · `w38_two_passports_elm_street` · `w43_four_wind_nomad` · `w50_tuesday_at_pier_four`
- **Wave 2 (`13` in `series_fleet_wave2/`):** `w51_long_latitude` · `w52_kiln_tide_and_sparrow` · `w53_odd_tuesday_in_moss_creek` · `w54_dead_air_ohio_1983` · `w55_coral_and_gasoline` · `w56_point_of_contention` · `w57_the_tenth_axiom` *(dual-ledger)* · `w58_red_milestone_nocturne_expanded` · `w59_the_borrowed_marriage` · `w60_no_clean_hands_in_eden` · `w61_hotel_paradiso_84` *(dual-ledger)* · `w62_low_pressure` · `w63_loss_function` *(AI/loss-function Q8 flagship)*

### 8.3 Phased Execution Order
1. **Phase 1 (Immediate):** Build & unit-test `benchmark_suite/` (`story_loader.py`, `schema.py`, `fork_builder.py`, `eval_harness.py`, `audit_tracker.py`).
2. **Phase 2 (Gate 0 — Clean-Gold Verification & Repair):** Run deep agentic plausibility & continuity audits across all finished stories in parallel waves (Wave 1: RPGs `06`–`11` + Flagship Series; Wave 2: remaining Wave-2 & Wave-1 Series + Pilots; re-verify `01`–`05`), repairing every discovered defect into verified Clean Gold.
3. **Phase 3 (Track A — Uniform 8×12 QA Generation):** Generate and validate the `96`-item uniform QA pack on each verified Clean-Gold story.
4. **Phase 4 (Track B — Subtle 3×48 MMB-48 Corruption):** Author, cross-verify, and build the `144`-breakdown corrupted fork + negative controls for each verified Clean-Gold story.
5. **Phase 5 (Baseline Evaluation & Local Judge Calibration):** Run Mode 1 (Single-Pass) vs. Mode 2 (Agentic Scratchpad) baselines with Stage-1 Flash Judge, then calibrate and lock the Stage-2 local open-weights Judge (`Inkling 2 Mini` / `Ling-Mini-2.0` / `Qwen3`) for public release.
