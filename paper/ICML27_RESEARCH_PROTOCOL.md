# ICML 2027 Research Protocol & Paper Dossier
## *Long-Form StoryTree & MMB-48-Long: Verifiable State-Folded Narrative Synthesis and 500k–800k-Token Theory-of-Mind / Mental-Model Breakdown Benchmarking*

- **Protocol Version:** `v1.0` (Pre-Registration & Verified Architecture Log)
- **Date Logged:** `2026-11-28`
- **Target Venue:** ICML 2027 (Main Track / Benchmarks & Evaluations — also structured to meet NeurIPS D&B / ICLR standards)
- **Workspace Root:** `/mnt/nvme/emobench/humaneness-long/longform-storytree/`
- **Append-Only Experiment Provenance Log:** [`paper/EXPERIMENT_LOG.jsonl`](EXPERIMENT_LOG.jsonl)

> **Scientific Integrity Rule:** This dossier strictly separates **(A) Completed & Deterministically Verified Artifacts** (already executed and measured on disk) from **(B) Pre-Registered Experimental Protocol & Scaling Plan** (yet to be executed). Zero synthetic/placeholder LLM scores appear anywhere in this document.

---

## 1. Paper Identity, Thesis & Core Contributions

### Working Titles
1. **Primary:** *Long-Form StoryTree: Deterministic W/M/N State Folding for Multi-Season Narrative Generation and 500k–800k-Token Theory-of-Mind Benchmarking*
2. **Alternative:** *When Long Contexts Diverge: Verifiable Narrative Graphs, Subtle Mental-Model Breakdowns, and Asymmetric Latent-Truth Evaluation at 800k Tokens*

### The Core Problem
Current long-context LLM benchmarks fail on two opposite poles:
1. **Needle-in-a-Haystack / Synthetic Recall benchmarks** scale to 500k–1M tokens but test shallow lexical retrieval rather than dynamic causal reasoning, hidden subtext, physical constraints, or multi-agent epistemic divergence.
2. **Existing Theory-of-Mind (ToM) benchmarks** (ToMi, Hi-ToM, FANToM, etc.) test genuine belief tracking but operate on short, synthetic 200–4,000-token vignettes with trivial templates that do not resemble naturalistic multi-episode fiction or long-horizon memory interference.

Meanwhile, generating genuinely coherent 500k–800k-token corpora (e.g., full 8–13 episode prestige TV seasons or multi-volume novel series) with LLMs suffers from severe **epistemic drift**, **omniscience leakage behind closed doors**, **instruction-budget dilution**, and **unverifiable ground truth**.

### Four Falsifiable Contributions (Target ICML 2027 Claims)
- **C1 — Deterministic Event-Sourced W/M/N Narrative Architecture (`Long-Form StoryTree`):** We extend `LAION-AI/storytree` from single short stories to multi-season TV series (default: dialogue-dense HBO-style Fountain screenplays) and novel series by coupling a layered dramaturgical graph (`L0–L8`) with the three-layer **World / Mind / Narrative (`W/M/N`)** ontology from *When Minds Diverge* (MMB-48), RFC 6902 beat-level JSON Patch folding, multi-episode cliffhanger contracts, and cross-season (`s01 → s02`) terminal-state carryover.
- **C2 — Static & Epistemic Verification Engine (`G1–G33` + `M1–M8`):** We implement a zero-dependency deterministic verifier enforcing **41 base invariant families (113 granular rule codes)** covering structural graph integrity, `plan-1.0` zero-hindsight-leakage discipline (`G32`), sensory-access omniscience prevention (`M2`), async message latency (`M3`), 1st–3rd-order ToM belief well-formedness (`M4`), exclusive physical custody (`M5`), dream/hypothetical branch isolation (`M7`), and surface anti-slop/restraint-tic constraints.
- **C3 — Asymmetric Latent-Truth Long-Context Multi-Hop QA (Track A):** Because every beat's implicit facts, emotions, intentions, physical shifts, and 1st–3rd-order nested beliefs are structurally logged in the StoryTree *before* prose realization, we generate 500k–800k-token multi-hop QA items where evaluated models see **only raw screenplay/novel prose**, while a small, calibrated local LLM Judge grades answers using the compact **latent StoryTree gold bundle** (structured slots, evidence hops, forbidden confusions).
- **C4 — Immutable-Base Stylistically Camouflaged MMB-48 Breakdown Forks (Track B):** Starting from a verified clean master season, we construct an immutable-base fork containing **~3 stylistically camouflaged failures per each of the 48 MMB-48 classes (~144/season)** across 8 families, paired with **matched negative controls** (`VALID_WORLD_MISUNDERSTANDING`, `AUTHORIZED_WORLD_CHANGE`, `UNDERDETERMINED`) and mechanically audited for **zero metadata leakage**, enabling evaluation across single-call long-context models and agentic audit harnesses on detection, localization, classification, explanation, and minimal repair.

---

## 2. Formal Problem Definition & Mathematical Specification

### 2.1 Three-Layer Narrative State Transition System
A season $S$ consists of an ordered sequence of episodes $E = (e_1, \dots, e_N)$, a causal event DAG $\mathcal{E}$ in story time where each event $v \in \mathcal{E}$ maps to a non-empty contiguous subset of episodes $\text{eps}(v) \subseteq E$ (allowing $|\text{eps}(v)| \ge 2$ for cross-episode cliffhangers), and a discourse-ordered sequence of scenes $\mathcal{C} = (c_1, \dots, c_M)$ where each scene binds to **exactly one** episode $\text{ep}(c) \in E$, **exactly one** primary event $\text{ev}(c) \in \mathcal{E}$ satisfying $\text{ep}(c) \in \text{eps}(\text{ev}(c))$, and an ordered sequence of atomic beats $B(c) = (b_{c,1}, \dots, b_{c,k_c})$.

At any beat index $t \in \{0, 1, \dots, T\}$, the canonical state is a triple:
$$\mathcal{S}_t = (W_t,\; M_t,\; N_t)$$
where:
- **$W_t$ (World Truth):** Objective physical facts, object locations/custody, spatial partitions (e.g., latched acoustic barriers), agent presence, and true alias mappings.
- **$M_t = \{M_t(a)\}_{a \in \mathcal{A}}$ (Per-Agent Minds):** For every cognitive agent $a \in \mathcal{A}$, a private state dictionary containing `beliefs`, `aliases_known`, `goals`, `commitments`, `affect`, and `memories`.
- **$N_t$ (Narrative & Governance Layer):** Discourse order vs. story chronology, focalization, active narrative branch $\beta(c) \in \{\text{canonical}, \text{flashback}, \text{dream}, \text{hypothetical}, \text{unreliable\_recollection}\}$, canon version, and authorized retcon log.

### 2.2 Nested Theory of Mind Representation (Order $1 \le d \le 3$)
Each belief entry $\mu \in M_t(a).\text{beliefs}$ is a structured tuple:
$$\mu = \big(\text{holder}=a,\; \text{nested\_path}=(a_1, \dots, a_d),\; \text{prop},\; \text{value},\; \text{status},\; \text{prov}\big)$$
with $a_1 = a$, $1 \le d \le 3$, and four-valued epistemic status:
$$\text{status} \in \{\texttt{believed\_true},\; \texttt{believed\_false},\; \texttt{unknown},\; \texttt{uncertain}\}$$
strictly preventing the classic F18 collapse of `unknown` into `believed_false`. For example, in our pilot *Harbor Ledger*, Felix (`ch-04`) holds a 3rd-order belief with `nested_path = ["ch-04", "ch-03", "ch-05"]` representing $B_{\text{Felix}}(B_{\text{Sol}}(B_{\text{Lena}}(\text{Mr. Gray} = \text{Felix Hart})))$ while simultaneously in $M_t(\text{Lena})$ the ground belief has $\text{status} = \texttt{unknown}$.

### 2.3 Deterministic RFC 6902 State Folding & Cross-Season Carryover
Every beat $b_t$ emits a tagged list of atomic RFC 6902 JSON Patch operations $\Delta_t = [(\ell_i, \text{op}_i, \text{prov}_i)]$ with layer $\ell_i \in \{W, M, N\}$. Because patchable subtrees forbid positional arrays (`G12`), every state slot is uniquely JSON-Pointer addressable, yielding a deterministic fold operator:
$$\mathcal{S}_t = \Phi(\mathcal{S}_0, \Delta_{1..t}) = \text{apply}(\Delta_t, \mathcal{S}_{t-1})$$
Cross-season continuity is defined as the exact terminal projection $\mathcal{S}^{(s+1)}_0 = \text{Carryover}(\mathcal{S}^{(s)}_T)$, updating every entity's `state_variables[k].init` to match its terminal value so `G17` holds identically on Season $s+1$.

### 2.4 Core Epistemic & Governance Invariants (Formalized in `engine/validate.py`)
- **Sensory-Access Gate (`M2`, anti-omniscience):** If beat $b_t$ assigns agent $a$ sensory access `none` (e.g., behind a closed acoustic barrier) and no verified disclosure/message arrival occurs, then any Layer-$M$ belief patch updating $M_t(a)$ on the unobserved event is rejected as an error (`M2.omniscience`).
- **Asynchronous Message Latency (`M3`):** For every message $m \in \text{messages\_in\_flight}(b_t)$, $\text{sent\_at}(m) \le \text{deliver\_at}(m) \le \text{read\_at}(m)$.
- **Exclusive Physical Custody (`M5`):** No unique physical entity $o$ may appear in `holding` for two distinct agents $a \ne a'$ simultaneously within the same scene.
- **Branch Isolation (`M7`):** If $\beta(c) \in \{\text{dream}, \text{hypothetical}, \text{unreliable\_recollection}\}$, any patch targeting canonical Layer $W$ is forbidden (`M7.branch_leak`).
- **Plan-vs-Observation Discipline (`G32`):** Forward-planning artifacts (`meta.json`, `drama_structure.json` with `version = "plan-1.0"`) satisfy $\text{regex}(\texttt{ev-\d+|sc-\d+}) \cap \text{strings}(\text{artifact}) = \emptyset$.

### 2.5 Four-Way MMB-48 Validity Judgment
Following the *When Minds Diverge* taxonomy (`reference/mmb48_taxonomy.json`, 8 families, 48 classes `F01–F48`), every candidate anomaly span $x$ in a long-context narrative is classified into one of four mutually exclusive statuses:
1. `GENERATOR_FAILURE` — Genuine breakdown violating an established W/M/N invariant (labeled with primary class $c \in \{F01,\dots,F48\}$ + optional secondary classes).
2. `VALID` (e.g., `VALID_WORLD_MISUNDERSTANDING`) — Legitimate in-world character error, deception, or rational action under a valid false belief (matched negative control).
3. `AUTHORIZED_WORLD_CHANGE` — Explicit governance-sanctioned retcon or branch shift logged in Layer $N$.
4. `UNDERDETERMINED` — Underspecified canon where neither compliance nor violation is entailed.

---

## 3. System Architecture & Resolved Failure Modes

### 3.1 Layered Generation Stack (`L0–L8`)
| Stage | Artifact | Primary Skill | Automated Gate |
|---|---|---|---|
| `L0 / L0s` | `series_root.json`, `sNN/season_root.json` | `skills/01_series_and_season_root.md` | `validate --stage root` (`G29`) |
| `L1` | `sNN/expose.json` (Season + Per-Episode) | `skills/02_expose_season_and_episodes.md` | `validate --stage expose` (`G8, G29`) |
| `L2 / L2b` | `sNN/meta.json`, `sNN/drama_structure.json` | `skills/03_meta_and_drama_structure.md` | `validate --stage meta_drama` (`G30, G32`) |
| `L3 / L4` | `sNN/plots.json`, `sNN/entities.json` | `skills/04_plots_and_entities.md` | `validate --stage plots / entities` (`G2, G4, G7–G9, G12–G13, G17, G20, G23, G25, M4, M8`) |
| `L5` | `sNN/events.json` (Single & Multi-Episode) | `skills/05_events_and_cliffhangers.md` | `validate --stage events` (`G1, G3, G10, G16, G27`) |
| `L6` | `sNN/scenes.json` (Episode-bound + Beats) | `skills/06_scenes_and_beats.md` | `validate --stage all` (`G1–G33, M1–M8`) + `fold.py` |
| `L7` | `sNN/prose/*.fountain` (or `.md` novel) | `skills/07_prose_hbo_and_novel.md` | `slop-scan` + `assemble-prose` + zero-leakage check |
| `L8` | `sNN/benchmark/multihop_qa.jsonl`, `mmb48_fork_manifest.json` | `skills/08_*.md`, `skills/09_*.md` | `build-fork` + `check-leakage` + blind answerability check |

### 3.2 Methodological Fixes Over Baseline `LAION-AI/storytree`
Full engineering provenance is documented in [`CHANGELOG_FROM_STORYTREE.md`](../CHANGELOG_FROM_STORYTREE.md). Key paper-relevant upgrades:
1. **Multi-Season & Multi-Episode Generalization:** Series/Season Root split, serialization modes (`serialized | episodic | hybrid`), explicit multi-episode cliffhanger bridges (`G27`), scene-to-episode binding (`G28`), deterministic `s01 → s02` carryover.
2. **Instruction-Budget Preservation:** Replaced monolithic prompts with **9 sliced load-on-demand skills** + *one deep structure per call* scaffolding.
3. **Zero-Hindsight-Leakage Forward Planning (`G32`):** Enforces `docs/20-drama-structure-layer.md` §8a.2 mechanically on every string in `meta.json` and `drama_structure.json`.
4. **Explicit W/M/N & 3rd-Order ToM Engine:** Upgrades untyped state changes to layer-tagged RFC 6902 beat patches with provenance, sensory gating (`M2`), message latency (`M3`), custody (`M5`), and branch isolation (`M7`).
5. **Anti-Slop, Restraint-Tic Caps & HBO Screenplay Profile:** Quantitatively constrains dialogue share (~65–80% in HBO mode), bans cliché patterns, caps em-dashes and restraint tics (`slop_scan_scene()`), and enforces distinct `speech_signature` profiles (`G25`) + falsifiable dialogue specimens (`G31`).
6. **Regressive-Repair Guard:** Every repair pass must monotonically decrease or preserve validator error counts; regressions are rejected.

---

## 4. Verified Engineering & Pilot Log (Completed Milestones as of 2026-11-28)

### 4.1 Exact Repository Inventory (Measured via AST/File Audit)
| Component | Files | Lines | Key Verified Properties |
|---|---:|---:|---|
| `engine/` | 8 | 2,292 | Pure Python 3.11+ stdlib; 41 base invariant families (`G1–G33`, `M1–M8`), 113 granular rule codes |
| `skills/` | 9 | 1,350 | Sliced stage-by-stage agent execution skills (`01` through `09`) |
| `reference/` | 5 | 1,099 | Distilled craft, dramaturgy (`Doc 19`), prose constraints, judge rubrics, `mmb48_taxonomy.json` (8 families, 48 classes) |
| `tests/` | 1 | 186 | 16 automated unit + injected-error tests (`test_engine.py`) |
| `examples/mini_season_pilot/` | 15 | 2,160 | Complete 2-episode HBO pilot (*Harbor Ledger*): all JSON layers, 4 Fountain scripts, 3 Multi-Hop QA items, 3-item MMB-48 fork manifest |
| Root docs (`README`, `AGENT_HARNESS`, `CHANGELOG`, `GUIDE.html`) | 4 | 1,382 | Agent harness, diff changelog, and offline visual guide |
| **Total (pre-paper folder)** | **42** | **8,469** | **Zero third-party dependencies** |

### 4.2 Deterministic Verification Results (Executed & Passing)
All commands below were executed on `2026-11-27/28` inside `/mnt/nvme/emobench/humaneness-long/longform-storytree`:

| Check | Exact Command | Verified Result |
|---|---|---|
| Full Unit & Injected-Error Suite | `python3 -m unittest discover -s tests -v` | **16 / 16 PASS** in `0.215s` |
| End-to-End Pilot Validation | `python3 -m engine validate --series examples/mini_season_pilot --season s01` | **`0 error(s), 0 warning(s)`** |
| W/M/N Fold & 3rd-Order ToM Query | `python3 -m engine state --series examples/mini_season_pilot --season s01 --entity ch-04 --at ep-01` | Verified `nested_path: ["ch-04", "ch-03", "ch-05"]`, `epistemic_status: "believed_true"`, while `ch-05` remains `"unknown"` |
| Cross-Season Carryover | `python3 -m engine carryover --series examples/mini_season_pilot --from-season s01 --out ...` | Exported 9 entities cleanly to `s02`; re-validates `stage=entities` with `0 errors` |
| Slop & Restraint-Tic Scan | `python3 -m engine slop-scan --series examples/mini_season_pilot --season s01` | All 4 Fountain scenes `[OK]` (`banned=0`, `restraint_tics=0`, `em_dashes=0`) |
| Clean Prose Assembly & Leakage | `python3 -m engine assemble-prose --series examples/mini_season_pilot --season s01 --out ...` | `4 scene(s), 946 words (~1,258 tokens), leaks=0` |
| Immutable-Base MMB-48 Fork | `python3 -m engine build-fork ... --manifest examples/mini_season_pilot/s01/benchmark/mmb48_fork_manifest.json` | `ok=True`, `items=3` (`2 GENERATOR_FAILURE [F07/F13, F02]` + `1 VALID_WORLD_MISUNDERSTANDING [F15]`), `clean_leaks=0`, `fork_leaks=0` |

### 4.3 Verified Injected-Error Detection Matrix (`tests/test_engine.py`)
To prove the validator is not vacuous, 10 targeted mutation tests intentionally break the valid pilot and verify exact rule firing:
- `test_04`: Deleting `cliffhanger_bridge` on multi-episode `ev-003` → fires `G27.bridge`.
- `test_05`: Moving `sc-001` to mismatched `ep-02` → fires `G28.event_ep`.
- `test_06`: Naming `"the B-plot"` inside `expose.json` → fires `G29.plot_name`.
- `test_07`: Adding off-roster speaker `ch-05` to `specimen_exchange` → fires `G31.specimen`.
- `test_08`: Mentioning `"ev-003"` inside `drama_structure.json` (`plan-1.0`) → fires `G32.drama`.
- `test_09`: Flattening `ch-01` trajectory (`guarded -> guarded`) → fires `G33.flat`.
- `test_10`: Injecting Layer-M belief update on `ch-01` while `sensory_access == "none"` → fires `M2.omniscience`.
- `test_11`: Setting async message `read_at (1205) < deliver_at (1400)` → fires `M3.latency`.
- `test_12`: Assigning unique ledger `ob-01` simultaneously to `ch-01` and `ch-02` → fires `M5.custody`.
- `test_13`: Re-tagging canonical world-mutating scene as `branch = "dream"` → fires `M7.branch_leak`.
- Additionally: `test_14` verifies `slop_scan_scene` rejects AI clichés; `test_16` verifies `check_leakage` catches planted `GENERATOR_FAILURE` / `F07` tags.

### 4.4 Minor False-Positive Fix Logged
During initial CLI validation, `_check_t0_leakage()` (`G23`) triggered a false-positive warning on `"ending a topic"` in `ch-04`'s `speech_signature` due to bare substring matching (`"ending" in low`). Replaced with context-anchored regex `T0_LEAK_RE` matching actual narrative outcome leaks (`the ending`, `season ending`, `finale`, `climax`, `will die/leave/betray`, `at the end`), reducing pilot warnings from `1` to `0` while preserving true leak detection.

---

## 5. Pre-Registered ICML 2027 Experimental & Dataset Scaling Protocol

> Everything in Section 5 is the **planned experimental program** required to move from our verified engine & pilot to a Strong Accept ICML 2027 submission.

### 5.1 Benchmark Corpus Construction Plan (`MMB48-Long v1.0`)
To ensure domain, structural, and medium diversity (avoiding single-genre overfitting), generate **4 full-scale seasons** totaling **~2.4M–3.0M tokens** of verified clean master prose + matched MMB-48 forks:

| Corpus ID | Medium | Serialization / Lens | Episodes / Volumes | Target Clean Tokens | Planted MMB-48 Failures | Negative Controls | Multi-Hop QA Items |
|---|---|---|---|---:|---:|---:|---:|
| `S1-Harbor` | HBO Screenplay (Fountain) | Serialized / `parallel_ensemble` | 10 episodes (~65k tok/ep) | ~650k | 144 (`3 × 48`) | 72 | 120 |
| `S2-Hospital` | HBO Screenplay (Fountain) | Hybrid / `episodic_with_arc` | 10 episodes (~55k tok/ep) | ~550k | 144 (`3 × 48`) | 72 | 120 |
| `S3-Chronicle` | Novel Series (3rd-limited) | Serialized / `pod_serialized` | 3 volumes (~250k tok/vol) | ~750k | 144 (`3 × 48`) | 72 | 120 |
| `S4-Carryover` | HBO Screenplay (`S1` Season 2!) | Cross-season `s01 → s02` carryover | 8 episodes (~65k tok/ep) | ~520k | 144 (`3 × 48`) | 72 | 120 |
| **Total** | **2 Mediums, 4 Genres** | **4 Lenses + Cross-Season** | **31 Installments** | **~2.47M** | **576 (`12 × 48`)** | **288** | **480** |

**Stratification requirements per season:**
- **Hop-distance bands:** Equal quotas across `short` (<20k tokens), `medium` (20k–150k tokens), `long` (150k–400k tokens), and `ultra-long` (400k–800k tokens, plus cross-season `S1 → S4`).
- **Belief depth:** Balanced across 0th-order (physical/world), 1st-order ($B_A(p)$), 2nd-order ($B_A(B_B(p))$), and 3rd-order ($B_A(B_B(B_C(p)))$).
- **MMB-48 Coverage:** Every single one of the **48 classes (`F01–F48`)** appears **3 times per season (12 times across benchmark)**, paired with matched negative controls (`VALID_WORLD_MISUNDERSTANDING`, `AUTHORIZED_WORLD_CHANGE`, `UNDERDETERMINED`) drawn from the exact same scenes/characters to test false-positive resistance.

### 5.2 Quality, Cleanliness & Anti-Shortcut Audits (Mandatory Before Running Model Evals)
A top-tier ICML reviewer will immediately ask: *"How do you know the clean master is truly clean, the breakdowns aren't stylistically obvious, and the QA items are actually answerable from raw prose?"* We pre-register four mandatory audits:
1. **Audit 1 — Clean-Master Human + Cross-Model Verification:** Sample 10% of scenes across every season; two human annotators independently check for accidental unintended breakdowns (measuring clean-master false-negative rate, target `< 2%`).
2. **Audit 2 — Blind Prose-Only Answerability Audit (Track A):** Independent human readers (and a frontier blind oracle) verify on a stratified sample ($n \ge 100$ QA items) that every Multi-Hop QA question is uniquely answerable from raw prose alone *without* peeking at the StoryTree JSON (target `>= 95%` verified answerable; fail/revise any item that depends on unexpressed JSON metadata).
3. **Audit 3 — Stylistic Camouflage Indistinguishability Test (Track B):**
   - *Local Surface Test:* Present **only the target paragraph/dialogue turn** (stripped of prior episodes) from clean vs. corrupted pairs to (a) a RoBERTa/TF-IDF surface classifier and (b) blinded human readers / an LLM without prior context. If local detection AUC exceeds `0.58`, the breakdown is stylistically leaky and **must be rewritten** until indistinguishable without long-context memory!
   - *Zero-Leakage Mechanical Audit:* `engine.benchmark.check_leakage()` must return `0` hits across all public clean and forked corpora.
4. **Audit 4 — Local LLM Judge Calibration (Track A):** Evaluate candidate small local judges (e.g., 7B–14B open-weights models) against human expert consensus on 120 stratified model responses across all QA archetypes. Report **Cohen's $\kappa$**, **Krippendorff's $\alpha$**, exact-match accuracy, and bias across answer lengths/models. Require $\kappa \ge 0.85$ with human consensus before using the local judge at scale.

### 5.3 Evaluated Model Families & Inference Regimes
Evaluate across **two inference paradigms** to test whether failure stems from context degradation or reasoning structure:
1. **Regime 1 — Single-Call Long-Context LLMs:** Frontier proprietary long-context models (1M+ window) AND open-weights local long-context models (8B, 32B, 70B+ class; 128k–1M windows via RoPE scaling / YaRN / long-context checkpoints).
2. **Regime 2 — Agentic Harness / Retrieval-Augmented Analysis:**
   - Standard chunked RAG (dense + BM25 hybrid retrieval, top-$k$ chunks).
   - Structured Agentic Reader (search + timeline note-taking + scratchpad over the raw screenplay/novel, with **zero access** to StoryTree JSON).
   - **Oracle Upper Bound:** Model given *only* the gold evidence scenes (typically 3–6k tokens) — isolates pure reasoning difficulty from 500k–800k long-context dilution!

### 5.4 Evaluation Metrics (Tracks A & B + Tasks `T1–T7`)
- **Track A (Multi-Hop Latent-Truth QA):**
  - Slot-level Exact/Semantic F1 (judged by calibrated local LLM Judge against `structured_slots`).
  - **Confusion Avoidance Rate** (rate at which models avoid `forbidden_confusions`, e.g., F15 recursion collapse and F18 `unknown`→`false` collapse).
  - Degradation curve $\Delta(\text{Acc})$ as a function of **token hop distance** ($<20\text{k}, 100\text{k}, 300\text{k}, 600\text{k}+$) and **ToM order** ($d \in \{0, 1, 2, 3\}$).
- **Track B (MMB-48 Breakdown Audit — Tasks `T1–T7`):**
  - **T1 Binary Detection & T2 4-Way Validity Discrimination:** Macro-F1, AUROC, and specifically **False-Positive Rate on Matched Negative Controls** (`VALID_WORLD_MISUNDERSTANDING` vs. `GENERATOR_FAILURE`).
  - **T3 Localization:** Scene-level and Beat-level Precision / Recall / F1.
  - **T4 Fine-Grained Taxonomy Classification:** 8-Family Macro-F1 and 48-Class (`F01–F48`) Macro-F1 + Top-3 Accuracy.
  - **T5 Causal Explanation & Premise Citation:** Premise-span recall against `premise_spans` + calibrated judge score on violated invariant.
  - **T6 Minimal Repair:** Edit-distance minimality + verification that the repair resolves the violated invariant without introducing a new breakdown.
  - **T7 Cross-Season Carryover Audit (`S1 → S4`):** Breakdown detection where the violated premise occurred in Season 1 and the failure surfaces in Season 2.

### 5.5 Core Ablation Studies (Essential for ICML Main Track)
1. **Generation Ablation (Does StoryTree + W/M/N actually prevent drift?):** Generate matched 3-episode pilot arcs under 4 conditions with the same backbone LLM:
   - *(a) Direct episode-by-episode prompting* (baseline)
   - *(b) Outline-only StoryTree* (no W/M/N fold, no `M1–M8` validator)
   - *(c) Full StoryTree without `drama_structure.json` (`plan-1.0`)*
   - *(d) Full Long-Form StoryTree (`L0–L7` + W/M/N fold + `G1–G33`/`M1–M8` + `plan-1.0`)*
   Measure: unintended breakdown rate per 10k tokens (blind human + validator audit), AI slop/restraint-tic rate, voice distinctiveness (blind speaker attribution accuracy), and blind human dramatic quality preference (Win Rate).
2. **Judge Information Ablation (Track A):** Compare the *same* small local judge (e.g., 8B model) grading model answers **(i) with raw prose excerpts only** vs. **(ii) with the compact latent StoryTree gold bundle** — directly quantifying how much latent graph grounding boosts small-judge agreement with human experts ($\Delta \kappa$).
3. **Context-Window Needle-vs-Epistemic Stress Test:** Compare model accuracy on lexical needle retrieval vs. 1st/2nd/3rd-order ToM tracking at identical token distances (100k, 300k, 600k) inside the exact same screenplay corpus.

### 5.6 Statistical Rigor
- Report **95% non-parametric bootstrap confidence intervals** (10,000 resamples clustered by episode/season).
- Use **paired McNemar's test** (binary items) and **paired permutation tests** (continuous F1/judge scores) with Holm–Bonferroni multiple-comparison correction for all headline comparisons.
- Report complete **token & compute cost tables** (generation cost per 100k tokens, validation runtime, evaluation cost per model/regime).

---

## 6. Anticipated ICML 2027 Reviewer Objections & Pre-Emptive Defenses

| # | Likely Reviewer Critique | Concrete Pre-Emptive Defense Built Into This Protocol |
|---|---|---|
| **R1** | *"Synthetic LLM-written scripts might feel robotic or unrepresentative of real long-form fiction."* | HBO screenplay profile (65–80% dialogue), Frey/Dramaturgy (`Doc 19/20`), distinct `speech_signature` (`G25`), falsifiable dialogue specimens (`G31`), quantitative `slop_scan_scene()`, **plus** blind human quality & naturalness evaluation in Audit 1 + Generation Ablation 1. |
| **R2** | *"Can a model spot planted MMB-48 breakdowns just from awkward local phrasing without reading 600k tokens?"* | **Audit 3 (Local Surface Indistinguishability Test):** Any breakdown detectable above `0.58` AUC from the local scene alone is rejected and re-camouflaged. Matched negative controls punish heuristic "conflict = bug" shortcuts. |
| **R3** | *"How do you guarantee the clean master itself doesn't contain accidental contradictions?"* | Deterministic `W/M/N` RFC 6902 fold + 41 invariant families (`113` rules, incl. `M2/M3/M5/M7`) catch structural/epistemic errors pre-prose, **plus** Audit 1 human spot-check quantifying residual error rate. |
| **R4** | *"Small LLM-as-a-Judge is noisy or biased toward certain model families."* | The small local judge **never reasons over 600k tokens** — it only compares a short candidate answer against a compact, deterministic StoryTree gold bundle (`structured_slots`, `forbidden_confusions`). **Audit 4** calibrates judge-vs-human $\kappa \ge 0.85$ and checks cross-family self-preference bias; **Ablation 2** proves the gold bundle closes the gap to human grading. |
| **R5** | *"Why default to HBO screenplays instead of only novels?"* | Screenplays maximize **epistemic density per token** (high character dialogue, explicit spatial exits/entries, minimal purple prose) while keeping 500k–800k tokens rich with multi-agent interactions; **and** `S3-Chronicle` directly evaluates novel prose to prove medium generality. |
| **R6** | *"Is this benchmark vulnerable to pretraining contamination?"* | All seasons are freshly synthesized from novel StoryTrees with cryptographically hashed release splits, a **held-out private test season** (`S4-Carryover`), and public generator tooling allowing future dynamic regeneration with zero training overlap. |

---

## 7. Concrete ICML 2027 Paper Outline (9-Page Main Body + Appendix)

1. **Introduction (1.25 pp)** — The Long-Context Epistemic Gap (Needle recall ≠ 800k-token Theory of Mind); Figure 1 (teaser contrasting needle recall vs. 3rd-order ToM & MMB-48 degradation across token distance).
2. **Related Work (0.75 pp)** — Long-context benchmarks (RULER, BABILong, NoCha, FictionQA), Theory-of-Mind benchmarks (ToMi, Hi-ToM, FANToM), structured narrative generation (`storytree`, Dramatron, Re3, DOC).
3. **Long-Form StoryTree & W/M/N Formalism (2.0 pp)** — Formal `(W, M, N)` state transition system, 3rd-order ToM schema, `L0–L8` layered stack (`meta` + `plan-1.0` `drama_structure`), multi-episode cliffhangers, RFC 6902 fold & carryover, `G1–G33` + `M1–M8` verifier; Figure 2 (Pipeline & W/M/N fold diagram).
4. **The MMB48-Long Benchmark Construction Protocol (1.5 pp)** — Corpus scaling (`S1–S4`, ~2.5M tokens), Track A (Latent-Truth Multi-Hop QA + Small Local Judge), Track B (Immutable-Base Subtle MMB-48 Forks + Matched Negative Controls), Audits 1–4 (cleanliness, answerability, surface camouflage AUC, judge $\kappa$); Figure 3 (Dual-track evaluation + camouflaged example).
5. **Experiments & Main Results (2.25 pp)** —
   - *Table 1:* Track A Multi-Hop QA across models, regimes (Single-call vs. RAG vs. Agentic vs. Oracle), and ToM depth $d \in \{0..3\}$.
   - *Table 2:* Track B MMB-48 (`T1–T7`) detection, negative-control FPR, 8-family & 48-class F1, localization, and repair.
   - *Figure 4:* Performance degradation curves vs. hop distance (20k → 800k tokens) and failure heatmap across the 8 MMB-48 families.
6. **Ablations & Diagnostic Analysis (0.75 pp)** — Generation ablation (W/M/N + `plan-1.0` vs. direct prompting), Small-Judge grounding ablation ($\Delta\kappa$), qualitative failure taxonomy of frontier vs. local models.
7. **Limitations, Ethics & Reproducibility (0.5 pp)** — Synthetic vs. human literary canon, compute transparency, open release of `longform-storytree` engine + public seasons + held-out test protocol.
8. **Appendices (Unlimited)** — Complete `G1–G33` & `M1–M8` formal specification, all 48 MMB-48 class definitions + camouflaged exemplars, full `Harbor Ledger` pilot walkthrough, human annotation guidelines, judge calibration confusion matrices, prompt/skill snapshots, and compute/cost ledger.

---

## 8. Provenance Logging & Reproducibility Protocol (For Every Future Run)

Every experiment executed from this point onward **MUST** append one JSON record to [`paper/EXPERIMENT_LOG.jsonl`](EXPERIMENT_LOG.jsonl) containing:
- `run_id`, `timestamp_utc`, `phase` (`engineering_verification | generation | audit | track_a_eval | track_b_eval | ablation`)
- `git_or_artifact_hash` (SHA-256 of engine + season bundle)
- `model_id`, `decoding_params` (`temperature`, `top_p`, `max_tokens`, `seed`, `quantization`)
- `command_or_harness_version`, `token_usage` (`input_tokens`, `output_tokens`, `wall_clock_sec`)
- `metrics` (exact unrounded counts + summary scores) and `status` (`verified | failed | superseded`)

### Immediate Next Engineering & Research Milestones (Chronological Roadmap)
1. **M1 — Generation Ablation Harness:** Script automated side-by-side 3-episode runs comparing Direct Prompting vs. Outline-Only vs. Full Long-Form StoryTree (`engine/` + `skills/01..09`) and log unintended breakdown rates.
2. **M2 — First Full-Scale Season (`S1-Harbor`, 10 HBO Episodes, ~650k Tokens):** Execute `skills/01` through `skills/07` with validator gates at every stage; run Audit 1 (cleanliness spot-check).
3. **M3 — Benchmark Instantiation (`S1` Track A + Track B):** Generate 120 Multi-Hop QA items (`skills/08`) + 144 subtle MMB-48 breakdowns (`3 × 48`) + 72 negative controls (`skills/09`); execute Audit 2 (answerability) and Audit 3 (local camouflage AUC $\le 0.58$).
4. **M4 — Local Judge Calibration (Audit 4):** Annotate 120 stratified answers with two human raters; calibrate small local LLM judges to $\kappa \ge 0.85$.
5. **M5 — Corpus Expansion (`S2–S4`) & Full Model Evaluation:** Complete remaining 3 seasons (including novel series `S3` and cross-season carryover `S4`), run all Single-Call / RAG / Agentic / Oracle baselines, and freeze tables/figures for ICML 2027 submission.
