# Scaling Long-Form StoryTree to 10–50+ Series via Autonomous API Agents

> How to fan out autonomous Series-Builder and Season-Builder agents over LLM API calls so you can generate **10, 20, or 50+ distinct multi-season series** in parallel—preserving **every intermediate tree node, state fold, validator audit, and repair trace in full detail**—and publish the entire corpus automatically into the multi-series GitHub Pages Explorer.

---

## 1. Architectural Overview (Two-Level Parallelism)

Scaling from 1 hand-guided series to 50 autonomous series fails if you either (a) cram an entire season into one giant prompt (attention dilution & drift) or (b) sample 50 independent prompts without coordination (mode collapse into 50 near-identical tropes and names).

Long-Form StoryTree solves both via **Two-Level Parallelism + Orthogonal Diversity Seeding + Deterministic Stage-Gating**:

```mermaid
flowchart TD
    DM["1. Orthogonal Diversity Matrix<br/>(Genre x Culture x Audience x Human Dilemma x Serialization x Medium)"] --> FL["2. Fleet Coordinator (orchestrator/fleet.py)<br/>--count 50 --workers 10 --resume"]
    FL --> A1["Series Agent #01<br/>series/salt-and-chalk/s01/"]
    FL --> A2["Series Agent #02<br/>series/harbor-of-bells/s01/"]
    FL --> AN["Series Agent #50<br/>series/copper-meridian/s01/"]

    subgraph STAGE["Inside Every Autonomous Series Agent (Sliced 1-Skill-Per-Call Loop)"]
      direction TB
      S0["L0 + L0s: Series & Season Root<br/>(audiences, identification_value, human_experience_dilemmas)"] --> V0{"engine.validate<br/>--stage root"}
      V0 -- "errors > 0" --> R0["Targeted Monotonic Repair"] --> V0
      V0 -- "0 errors" --> S1["L1: Season Exposé + 1 Call/Episode Exposé"]
      S1 --> S2["L2 + L2b: Meta + Drama Structure (plan-1.0)"]
      S2 --> S3["L3 + L4: Plots + 1 Call/Entity (t0 W/M/N)"]
      S3 --> S4["L5: Causal Event DAG (blocks of 8-12)"]
      S4 --> S5["L6: 1 Call/Scene + Concrete Beats + RFC 6902 Fold Check"]
      S5 --> V6{"engine.validate<br/>--stage all<br/>(G1-G34 + M1-M8)"}
      V6 -- "0 errors (LOCKED CONTRACT)" --> S7["L7: Embarrassingly Parallel Prose<br/>(All K Scenes Simultaneously + slop-scan)"]
      S7 --> S8["L8: Carryover to s02 + Multi-Hop QA + MMB-48 Fork"]
    end

    A1 --> CAT["3. Multi-Series Explorer Catalog Builder<br/>python3 -m engine.export_explorer --catalog"]
    A2 --> CAT
    AN --> CAT
    CAT --> UI["Live Multi-Series Explorer UI<br/>(Switch Across All 50 Series & Inspect Every Node)"]
```

---

## 2. How Every Intermediate Result & Tree Node Is Preserved in Full Detail

Every single Series Agent runs in its own isolated directory `series/<series_slug>/` and never overwrites or compresses intermediate work. Every node, version, and validator check is persisted on disk:

```text
series/<series_slug>/
├── series_root.json                      # L0  Full Series Story Root (audiences, identification_value, dilemmas...)
├── s01/
│   ├── season_root.json                  # L0s Full Season Story Root + serialization/cliffhanger policy
│   ├── expose.json                       # L1  Full Season Exposé + every Episode Exposé (with synopsis keys)
│   ├── meta.json                         # L2  Themes, central dilemma, conflicts, relationship arcs, perspectives
│   ├── drama_structure.json              # L2b Structural plan (plan-1.0, zero hindsight leaks)
│   ├── plots.json                        # L3  All multi-scope plots + causal spines
│   ├── entities.json                     # L4  Every W/M/N entity dossier at t0
│   ├── events.json                       # L5  Full causal Event DAG + multi-episode cliffhanger bridges
│   ├── scenes.json                       # L6  Every scene, beat, sensory_access, ToM delta, RFC 6902 patch, specimen
│   ├── prose/
│   │   ├── ep-01_sc-001.fountain         # L7  Individual scene scripts (or .md chapters)
│   │   └── ...
│   ├── SEASON_01_FULL_SCREENPLAY.fountain# Assembled clean master screenplay
│   ├── benchmark/                        # L8  Multi-Hop QA + immutable MMB-48 breakdown forks
│   └── _run_trace/                       # Complete audit trail for paper reproducibility & debugging
│       ├── seed_brief.json               # Exact Diversity Matrix assignment
│       ├── stage_ledger.jsonl            # Every API call: stage, model, latency, tokens, validator errors before/after
│       └── snapshots/                    # Pre-repair & post-repair JSON snapshots per stage
└── s02/
    ├── entities_t0_carryover.json        # Deterministic terminal fold from s01
    └── season_root.json                  # Spawned via `--next-season`
```

---

## 3. Preventing 50-Series Mode Collapse (The Orthogonal Diversity Matrix)

If you ask an LLM 50 times to *"write an original HBO fantasy or thriller series,"* you get 40 variations of the same brooding detective or chosen-one rebellion using the same promptonyms.

`orchestrator/diversity_matrix.py` enforces **fleet-wide orthogonality** before any Series Agent makes its first API call:
1. **Six Orthogonal Creative Axes**:
   - `genre_tradition` (e.g., *dark feudal political drama*, *maritime institutional noir*, *alpine medical-border thriller*, *near-future orbital logistics drama*, *post-industrial small-town family tragedy*, *17th-century guild espionage*, *desert hydrological mystery*, *cold-war archival thriller*, ...)
   - `cultural_phonetic_root` (grounded regional naming roots across 12+ linguistic traditions — injected silently as harness context, **never written into the Story Root**)
   - `audience_focus` (distinct adult/YA literary, prestige-drama, puzzle-mystery, philosophical, or historical audience combinations)
   - `fundamental_human_dilemma` (e.g., *loyalty to kin vs. civic truth*, *painless numbness vs. painful meaning*, *mercy vs. deterrence*, *belonging vs. self-authorship*, *institutional survival vs. whistleblower conscience*, *debt forgiveness vs. earned accountability*)
   - `serialization_profile` (`serialized` with high cliffhangers, `hybrid` case-of-the-week + season arc, or tight `pod_serialized` anthology-linked)
   - `medium` (`screenplay_hbo` default or `novel_series`)
2. **Fleet-Wide Uniqueness Registry**: Every completed series registers its character names and primary locations in `fleet_registry.json`, which is appended silently to subsequent agents' prompt-time exclusion context alongside `G34`.

---

## 4. API Call Budget & Scaling Estimates (10, 20, and 50 Seasons)

Because every layer is sliced to **one deep structure per call** (Law #2) and prose scenes run in parallel after `L6` validates cleanly:

| Scale | Series / Seasons | Approx. API Calls / Season (8-ep) | Total API Calls | Wall-Clock Time (`--workers 10`) | Approx. Clean Prose Output |
|---|---:|---:|---:|---:|---:|
| **Pilot Batch** | 10 seasons | ~95–120 calls | ~1,050 calls | ~35–55 min | ~150k–500k words (~200k–670k tok) |
| **Benchmark Tier** | 20 seasons | ~95–120 calls | ~2,100 calls | ~1.2–1.8 hrs | ~300k–1.0M words (~400k–1.3M tok) |
| **Full Corpus** | 50 seasons | ~95–120 calls | ~5,250 calls | ~3–4.5 hrs | ~750k–2.5M words (~1.0M–3.3M tok) |

> **Cost-Saving Split-Model Routing**: Use a strong reasoning/creative model (e.g., Claude Opus/Sonnet, Gemini 2.5 Pro, GPT-4.1/o3, DeepSeek-R1/V3, Qwen3-235B) for **Structural Layers (`L0–L6`)** (~45 calls/season), and route **Parallel Scene Prose (`L7`)** + mechanical JSON repair to a fast high-craft model or local vLLM cluster.

---

## 5. Quick Start Commands (`orchestrator/fleet.py`)

```bash
# 1. Dry-run: generate a 20-series orthogonal fleet plan (zero API spend) and inspect every seed
python3 -m orchestrator.fleet --count 20 --dry-run --out runs/fleet_20_plan.json

# 2. Launch 10 autonomous series agents (4 concurrent) against any OpenAI-compatible, Anthropic, or Gemini endpoint
export STORYTREE_API_KEY="sk-..."
python3 -m orchestrator.fleet \
  --provider openai_compat \
  --base-url https://openrouter.ai/api/v1 \
  --model anthropic/claude-sonnet-4 \
  --count 10 \
  --workers 4 \
  --episodes 8 \
  --resume

# 3. Grow an existing series vertically (Season 1 -> Season 2 via deterministic carryover)
python3 -m orchestrator.fleet \
  --next-season series/red_milestone \
  --from-season s01 \
  --to-season s02 \
  --provider openai_compat \
  --model anthropic/claude-sonnet-4

# 4. Rebuild the multi-series Explorer catalog so ALL generated series appear in docs/index.html
python3 -m engine.export_explorer --catalog --out-dir docs/data
```
