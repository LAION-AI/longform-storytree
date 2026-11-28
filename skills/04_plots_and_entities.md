# Skill 04 — Multi-Scope Plots (`L3`) & Patchable W/M/N Entities (`L4`)

**When to load**: Stage 3 (Plots) and Stage 4 (Entities).
**Companion reference**: `reference/craft_sheet.md` (§1–§2, §6) and `reference/anti_cliche_naming_and_tropes.md` (**mandatory anti-promptonym check `G34`**).
**Outputs**: `<series_dir>/sNN/plots.json` and `<series_dir>/sNN/entities.json`.

> **Why Plots BEFORE Entities in forward generation?** (From `storytree` `schemas.py`): A cast invented before its plots is a cast of people with nothing to do. Plots forward-declare the entities they require; Entities then fulfill EVERY demanded entity and declare the exact `state_variables` and `mind` slots later layers may patch.

---

## PART A — Multi-Scope Plots (`sNN/plots.json`)

### 1. Plot Scopes for TV Seasons & Novel Series
Every plot declares its `scope`:
- `series_arc`: spans multiple seasons (may end in `deferred_to_next_season` at Season 1's finale).
- `season_arc`: spans most/all of this season and settles in this season's finale.
- `multi_episode_arc`: a 2–5 episode pod/arc spanning consecutive episodes.
- `episode_a` / `episode_b` / `episode_c`: single-episode storylines (must still have ≥2 events and active resistance!).

### 2. Authoring Rules (Generate ONE Major Plot per Call)
- **No floating motifs**: Every plot MUST have a concrete `goal`, active `resistance` (entities or competing plots that act on their own initiative!), concrete `stakes`, causal `spine` (`st1, st2, ...`), and `outcome`.
- **Causality (`P1`)**: Every non-initial spine step cites `because: ["pl-XX:stN"]` (intra-plot or cross-plot). Delete any step — if the rest still works, it's sequential filler, not a causal spine.
- **Cover the Exposé**: Every sentence key in `expose.season_synopsis` and `expose.episode_exposes[*].episode_synopsis` should be claimed by at least one plot's `covers_synopsis`.
- **Screen-time shares**: For season-level plots, `screen_time_share` across primary plots should sum cleanly to `1.0` (validator warns on arithmetic drift!).

### Exact Shape (`sNN/plots.json`)
```json
{
  "season_id": "s01",
  "plots": [
    {
      "plot_id": "pl-01",
      "scope": "season_arc",
      "episode_span": ["ep-01", "ep-02"],
      "type": "investigation",
      "title": "The Two-Signature Ledger",
      "agent": ["ch-01"],
      "resistance": ["ch-03", "ch-02"],
      "goal": "Prove the harbor charter will was forged before the Day 14 audit locks the pension trust.",
      "stakes": "320 dock families lose their pensions and Mira is framed as the negligent archivist.",
      "outcome": "partial_success",
      "spine": {
        "st1": {
          "step": 1,
          "function": "disturbance",
          "intent": "Mira secures the ledger in the blue crate, unaware Ada will move it to keep it from Sol.",
          "because": []
        },
        "st2": {
          "step": 2,
          "function": "information_reversal",
          "intent": "Mira discovers the empty crate and confronts Ada, fracturing their alliance.",
          "because": ["pl-01:st1", "pl-02:st1"]
        }
      },
      "resolution_step": "st2",
      "thematic_function": "Tests whether truth-telling survives when it endangers the person who mentored you.",
      "screen_time_share": 0.55,
      "interference": [
        {"with": "pl-02", "kind": "Mira's investigation threatens Theo, forcing Ada to conceal evidence from Mira."}
      ],
      "covers_synopsis": ["s01", "s02", "ep01_s01"]
    }
  ]
}
```

---

## PART B — Entities Layer as Patchable `W / M / N` State at `t0` (`sNN/entities.json`)

### 1. Anti-Under-Declaration Step (Fixes `storytree`'s #1 Top-Down Failure!)
Before authoring dossiers, compile a **complete Entity Demand Roster** from `series_root`, `season_root`, `expose`, `meta`, and `plots`:
- `ch-XX`: every speaking/acting character or creature
- `lo-XX`: every distinct physical location where scenes occur (NEVER collapse 15 places into 1!)
- `ob-XX`: every physical object whose location, custody, ownership, or condition changes (e.g., ledgers, keys, phones, letters, weapons)
- `gr-XX`: every faction, institution, committee, or social group
- `cn-XX`: every world rule, institutional protocol, secret pact, or local codeword convention (directly supports MMB-48 `F31`, `F33`, `F41`!)

### 2. Multi-Season Carryover (`s02+`)
For Season 2+, run FIRST:
```bash
python3 -m engine carryover --series <dir> --from-season s01 --out <dir>/s02/entities_t0_seed.json
```
Then add newly introduced entities and apply explicit, timestamped inter-season skip deltas. Never overwrite prior history silently!

### 3. Seven Hard Entity Rules (Generate ONE Entity Dossier per Call!)
1. **Strict `t0` Discipline (`G23`)**: Describe the entity **BEFORE Episode 1 starts**. Zero spoilers or ending outcomes inside `profile` (forward arc goes ONLY in `arc`).
2. **NO Arrays in Patchable Subtrees (`G12`)**: JSON Pointer addresses arrays by index, and index shifts silently break patches. Inside `profile`, `relationships`, `state`, and `mind`, use **ID-keyed objects** (`{"b01": {...}}`, `{"bel-01": {...}}`), NEVER lists of objects! (Allowed declarative arrays: `aliases`, `tags`, `domain`, `range`, `plots`, `nested_path`.)
3. **Sentence-Addressable Backstory (`G13`)**: Every prose block in `profile` is decomposed one self-contained claim per key (`b01, b02, ...`, ≤180 chars each), with at least two causal chains: `wound → belief → habit → present behaviour`. Include at least one **wrong belief** that will cost the character!
4. **Distinct `speech_signature` (`G25`)**: Required for every speaking character (`sentence_shape`, `vocabulary_domain`, `verbal_tic`, `never_says`, `under_stress`). Must pass the attribution-removed voice-swap test.
5. **Asymmetric `relationships`**: Keyed by the *other* entity's ID. Include `kind`, `valence` (`-100..100`), `visibility` (`public | private | secret`), `what_they_want_from_them`, `what_they_think_other_thinks`, `never_say_to_them`, and `notes`.
6. **Two Off-Cliché Interests**: At least two concrete interests the plot never uses — at least one making a scene harder.
7. **Full MMB-48 `W / M / N` Initialization**:
   - `state_variables` + matching `state` (**Layer W**): world facts (`location`, `role`, `status`, `custody`, `ownership`, `access_permission`, `condition`, `alive`, etc.). Every `state[k]` MUST equal `state_variables[k].init` (`G17`).
   - `mind` (**Layer M**, required for all `character`/`creature` entities):
     - `known_names_and_aliases`: `{entity_id: {"knows_name": bool, "known_as": str, "knows_real_identity": bool, "learned_at": str}}` (powers F01, F02!)
     - `beliefs`: `{belief_id: {"holder": eid, "nested_path": [eid, ...], "proposition": str, "value": any, "epistemic_status": "true_belief|false_belief|unknown|contested|uncertain", "confidence": "high|medium|low|unknown", "origin_event": str, "source_agent": str, "acquisition_time": str, "branch_id": "canonical"}}` (powers F12–F18, F25!)
     - `goals`: `{goal_id: {"proposition": str, "priority": int, "status": "active|paused|completed|abandoned", "effective_time": str, "source": "self|in_world_event|admin_edit"}}` (powers F19–F21, F44!)
     - `commitments`: `{comm_id: {"promisor": eid, "promisee": eid, "content": str, "due": str, "status": "active|fulfilled|breached|released"}}` (powers F24!)
     - `private_thresholds`: `{trig_id: {"predicate": str, "counter": int, "threshold": int, "scope": str, "intended_action": str}}` (powers F22!)
     - `affect`: `{target_or_axis: {"emotion": str, "intensity": "low|moderate|high", "since": str}}` (powers F35–F36!)
     - `memories`: `{mem_id: {"episode": str, "accurate": bool, "source": "firsthand|testimony|dream", "confidence": "high|medium|low"}}` (powers F26, F46!)
     - `known_codewords`: `{code_id: {"phrase": str, "meaning": str, "learned_at": str}}` (powers F31!)
   - `control` (**Layer N** at document root of `entities.json`): `canon_version`, `active_branch`, `admin_edits: {}`.

### Exact Shape (`sNN/entities.json`)
```json
{
  "season_id": "s01",
  "control": {
    "canon_version": 1,
    "active_branch": "canonical",
    "admin_edits": {}
  },
  "entities": {
    "ch-01": {
      "entity_id": "ch-01",
      "type": "character",
      "canonical_name": "Mira Vale",
      "aliases": ["The Archivist"],
      "salience": "major",
      "plots": ["pl-01"],
      "profile": {
        "demographics": {"age": "39", "role": "Chief Archivist, Marrowbridge Port"},
        "internal_conflict": "Expose the forged harbor will vs. shield her mentor Ada whose signature is on the transfer.",
        "ruling_passion": "No public record altered on her watch.",
        "off_cliche_interests": {
          "i01": {"text": "Restores broken mechanical barometers on Sunday mornings."},
          "i02": {"text": "Refuses to take elevators after a 2016 ferry-lift stall, making her late to upper-floor hearings."}
        },
        "speech_signature": {
          "sentence_shape": "Short declarative clauses; cuts adjectives; asks verification questions.",
          "vocabulary_domain": "Bookkeeping, ink, dates, signatures, maritime tonnage.",
          "verbal_tic": "Repeats the exact date someone got wrong before answering.",
          "never_says": "Never uses therapeutic words like 'boundaries' or 'healing'.",
          "under_stress": "Gets quieter, switches to formal titles, cites ledger page numbers."
        },
        "backstory": {
          "b01": {"text": "Her father lost his dock pension in 2004 when a paper manifest vanished during a port strike.", "when": "2004", "tags": ["wound"]},
          "b02": {"text": "She believes an uncorrupted paper trail is the only shelter small people have against powerful men.", "when": "standing", "tags": ["belief"]}
        }
      },
      "relationships": {
        "ch-02": {
          "kind": "mentor_colleague",
          "valence": 75,
          "visibility": "public",
          "what_they_want": "Backup during the Day 14 audit.",
          "what_they_think_other_thinks": "Believes Ada views her as fiercely loyal and incorruptible.",
          "never_say_to_them": "She suspects Ada stayed silent in 2004.",
          "notes": {"r01": {"text": "Ada trained Mira for six years in the basement archive."}}
        }
      },
      "state_variables": {
        "location": {"kind": "enum", "description": "Current physical location ID", "dimension": "spatial", "domain": ["lo-01", "lo-02", "lo-03"], "init": "lo-01"},
        "trust_in_ada": {"kind": "scalar", "description": "Operational trust in Ada Bell", "dimension": "social", "range": [0, 100], "init": 80},
        "alive": {"kind": "bool", "description": "Actor lifecycle status", "dimension": "physiological", "init": true}
      },
      "state": {
        "location": "lo-01",
        "trust_in_ada": 80,
        "alive": true
      },
      "mind": {
        "known_names_and_aliases": {
          "ch-02": {"knows_name": true, "known_as": "Ada Bell", "knows_real_identity": true, "learned_at": "t0"}
        },
        "beliefs": {
          "bel-01": {
            "holder": "ch-01",
            "nested_path": ["ch-01"],
            "proposition": "ob-01.location",
            "value": "desk_archive",
            "epistemic_status": "true_belief",
            "confidence": "high",
            "origin_event": "t0",
            "source_agent": "self",
            "acquisition_time": "t0",
            "branch_id": "canonical"
          }
        },
        "goals": {
          "g-01": {"proposition": "Preserve the harbor ledger intact for the Day 14 audit", "priority": 1, "status": "active", "effective_time": "t0", "source": "self"}
        },
        "commitments": {},
        "private_thresholds": {},
        "affect": {
          "ch-02": {"emotion": "protective_respect", "intensity": "high", "since": "t0"}
        },
        "memories": {},
        "known_codewords": {}
      },
      "arc": {
        "start_state": "Believes faithful record-keeping protects allies and institutions alike.",
        "end_state": "Realizes preserving the truth requires breaking faith with her mentor."
      }
    }
  }
}
```

---

## 4. Mandatory Gates

```bash
python3 -m engine validate --series <series_dir> --season s01 --stage plots
python3 -m engine validate --series <series_dir> --season s01 --stage entities
```
Zero errors required before Stage 5!
