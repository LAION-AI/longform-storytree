# Skill 03 — Meta Layer & Drama Structure Plan (`L2` / `L2b`)

**When to load**: Stage 2 only (after `expose.json` passes validation, BEFORE `plots.json` and `entities.json`).
**Companion reference**: `reference/dramaturgy_cheatsheet.md`.
**Outputs**: `<series_dir>/sNN/meta.json` and `<series_dir>/sNN/drama_structure.json` (`version: "plan-1.0"`).

---

## 1. Why BOTH Layers Exist (and Why They Are Separate)

Adopted directly from `LAION-AI/storytree` (`distill/meta_layer.py` + `docs/20-drama-structure-layer.md`):
- **`meta.json`** answers **WHAT the season is about**: big human questions, the central dilemma (two mutually exclusive, genuinely costed horns), external conflicts, internal conflicts, relationship arcs, binding constraints (crucibles), and Story Mind perspectives (`THEY / I / YOU / WE / society`).
- **`drama_structure.json`** answers **HOW the season and its episodes are built**: macro-structure lens, structural anchors (with causality tests), act/pod segmentation, escalation patterns, per-episode structural rhythm & cliffhanger architecture, 5-axis endings, and Hero's Journey (only where applicable).

Keeping them separate prevents thematic philosophy from muddying structural pacing, lets each pass stay focused (no budget dilution), and enables clean **plan-vs-observed structural drift checks** after the season is written!

---

## 2. Critical Anti-Leak Rule for Forward Planning (`plan-1.0`)

From `storytree` `docs/20` §8a.2:
> **In forward generation, NO events (`ev-`) or scenes (`sc-`) exist yet!**
> Therefore:
> - `drama_structure.json` MUST set `"version": "plan-1.0"`.
> - **ZERO `ev-NNN` or `sc-NNN` strings may appear ANYWHERE in `meta.json` or `drama_structure.json` — not in structured fields AND not in free-text rationales.** (Our validator enforces this mechanically with Rule `G32`!)
> - Instead, ground claims in `expose.json` synopsis keys (`s01`, `ep01_s03`) and episode IDs (`ep-01`..`ep-N`), and express anchors using `intended_change` and `intended_episode_window`.

---

## 3. Building `meta.json` (5 Focused Passes)

Execute as 5 focused passes (or 5 concise sub-tasks) and assemble into one `meta.json`:

1. **`themes` (`big_questions` + `central_dilemma`)**:
   - 2–5 big questions welded to *this* season's particulars (must fail the Transplant Test!).
   - 1 `central_dilemma`: `horn_a` vs `horn_b` — BOTH horns must be defensible by an intelligent, humane person AND carry a concrete, demonstrated loss. A strawman dilemma fails immediately.
2. **`external_conflicts`** (3–8 durable collisions):
   - Name `parties`, concrete `stakes`, `crucible` (why they cannot walk away), `scope` (`series | season | multi_episode | episode`), and `how_it_develops` across episodes.
3. **`internal_conflicts`** (2–8 focal characters):
   - Name `character`, exact `torn_between` (2 incompatible values/goals), and `what_it_costs`.
4. **`relationship_arcs`** (3–8 bonds):
   - `pair` (2 characters), `arc` (`grows | deteriorates | changes_direction | repairs | ruptures`), `initial_contract`, `fault_line`, `what_changes`, `turning_points_count` (1–5), `episode_span`.
5. **`perspectives`** (Story Mind on the central dilemma — 3–5 entries, omit inapplicable ones):
   - `throughline`: `objective_story` (`THEY`), `main_character` (`I`), `impact_character` (`YOU`), `relationship` (`WE`), `society`.
   - Each MUST hold a **distinct stance ON `central_dilemma`**, never restate the dilemma.

### Exact Shape (`sNN/meta.json`)
```json
{
  "season_id": "s01",
  "version": "plan-1.0",
  "themes": {
    "big_questions": [
      {
        "question": "Specific question only this season asks...",
        "why_central": "How the season pressures it across episodes...",
        "synopsis_refs": ["s01", "s04"]
      }
    ],
    "central_dilemma": {
      "name": "Short concrete name",
      "horn_a": "Defensible path A and its specific cost...",
      "horn_b": "Defensible path B and its specific cost...",
      "why_genuine": "Why no painless third option exists and why deferral fails...",
      "synopsis_refs": ["s02", "s06"]
    }
  },
  "external_conflicts": [
    {
      "conflict_id": "xc-01",
      "name": "Concrete collision name",
      "scope": "season",
      "parties": ["Mira Vale", "Sol Ardent"],
      "crucible": "Both are legally liable for the harbor charter audit due on Day 14.",
      "stakes": "Concrete cost of losing...",
      "how_it_develops": "Escalation path across episodes...",
      "synopsis_refs": ["s01", "s05"]
    }
  ],
  "internal_conflicts": [
    {
      "conflict_id": "ic-01",
      "character": "Mira Vale",
      "torn_between": ["Expose the forged will to save the harbor pensions", "Protect Ada whose signature sits on the early transfer"],
      "what_it_costs": "Destroying her only mentor OR becoming complicit in the fraud.",
      "synopsis_refs": ["s02", "ep01_s04"]
    }
  ],
  "relationship_arcs": [
    {
      "rel_arc_id": "ra-01",
      "pair": ["Mira Vale", "Ada Bell"],
      "arc": "deteriorates",
      "initial_contract": "Quiet mutual trust inside the Archive.",
      "fault_line": "Ada hides the ledger move to protect Theo without telling Mira.",
      "what_changes": "From unconditional ally to guarded adversary...",
      "turning_points": 3,
      "episode_span": ["ep-01", "ep-02"],
      "synopsis_refs": ["ep01_s02", "ep02_s03"]
    }
  ],
  "perspectives": [
    {
      "throughline": "objective_story",
      "label": "THEY — The Harbor Charter Audit",
      "stance_on_dilemma": "Institutional survival demands burying irregular history before bondholders panic.",
      "synopsis_refs": ["s01", "s03"]
    },
    {
      "throughline": "main_character",
      "label": "I — Mira's Record-Keeper Creed",
      "stance_on_dilemma": "An altered ledger corrodes everything built on top of it, even when the lie protects good people.",
      "synopsis_refs": ["s02"]
    },
    {
      "throughline": "impact_character",
      "label": "YOU — Ada's Protective Pragmatism",
      "stance_on_dilemma": "People outrank paper; hiding one file saves real families from Sol's retaliation.",
      "synopsis_refs": ["s02", "s04"]
    },
    {
      "throughline": "relationship",
      "label": "WE — Mira & Ada's Archive Pact",
      "stance_on_dilemma": "Can loyalty survive once one partner starts curating the other's access to truth?",
      "synopsis_refs": ["s04"]
    }
  ]
}
```

---

## 4. Building `drama_structure.json` (`version: "plan-1.0"`)

Four passes matching `storytree` (`mode` → `anchors` → `acts & episode_rhythm` → `patterns & ending`):

```json
{
  "season_id": "s01",
  "version": "plan-1.0",
  "scope": "season",
  "mode": {
    "narration_mode": "parallel",
    "primary_lens": "parallel_ensemble",
    "why_this_lens": "Why this is the least-forcing lens for this season...",
    "alternative_lenses_considered": [
      {"lens": "three_act", "why_secondary_or_rejected": "Concrete structural reason..."}
    ],
    "central_dramatic_question": "The governing season question...",
    "values_at_stake": ["truth vs. protection", "institutional loyalty vs. personal survival"],
    "clock_and_urgency": "Concrete deadline driving escalation..."
  },
  "planned_anchors": [
    {
      "anchor_id": "ds-01",
      "kind": "opening_situation",
      "secondary_kinds": ["hook"],
      "intended_episode_window": ["ep-01"],
      "intended_change": "Baseline status quo established and immediately disturbed...",
      "why_this_function": "Causality argument — what changes and what breaks if omitted..."
    }
  ],
  "acts": [
    {
      "act_id": "act-1",
      "label": "Act I — The Fault Line",
      "start_anchor": "START",
      "end_anchor": "ds-03",
      "episode_span": ["ep-01"],
      "escalation_pattern": "information_reversal",
      "governing_question": "What governs this movement..."
    }
  ],
  "episode_rhythm": {
    "ep-01": {
      "episode_lens": "five_act",
      "episode_escalation": "narrowing_options",
      "closing_anchor_kind": "cliffhanger",
      "deferred_threads": ["sa-01"]
    }
  },
  "heros_journey": {
    "applicability": "not_applicable",
    "rationale": "Ensemble institutional thriller with distributed agency; monomyth stages would distort the structure.",
    "stages": {}
  },
  "ending_plan": {
    "plot_closure": "partially_closed",
    "central_question_result": "reframed",
    "fortune_direction": "mixed",
    "character_movement": "changed_by_revelation",
    "final_gesture": "cliffhanger",
    "deferred_to_next_season": ["sa-01"]
  }
}
```

---

## 5. Mandatory Gate Before Moving to Stage 3

Run:
```bash
python3 -m engine validate --series <series_dir> --season s01 --stage meta_drama
```
Confirm: **0 errors**, **zero `ev-`/`sc-` leakage** in `plan-1.0`, every `synopsis_refs` key resolves to `expose.json`, acts are contiguous `START → ... → END`, and `episode_rhythm` covers every episode in `expose.json`.
