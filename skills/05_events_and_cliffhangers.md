# Skill 05 — Causal Event DAG & Multi-Episode Cliffhanger Events (`L5`)

**When to load**: Stage 5 only (after `plots.json` and `entities.json` pass with 0 errors).
**Outputs**: `<series_dir>/sNN/events.json`.

---

## 1. What an Event Is in a Long-Form Series

An **Event** is a causally bounded unit of dramatic happening in **story time** (`ev-001`, `ev-002`, ...) that changes at least one declared `W`, `M`, or `N` state variable.

### Structural Rules (Enforced by `engine/validate.py`)
1. **Exactly ONE `primary_plot`** (`G1`): Every event belongs to one owner plot (`primary_plot`), may also serve secondary plots (`plots[]`), and binds to specific spine steps (`plot_bindings: [{"plot": "pl-01", "step": "st2"}]`).
2. **One OR MULTIPLE `episodes[]` (`G27`)**:
   - Most events belong to a single episode: `"episodes": ["ep-01"]`, `"primary_episode": "ep-01"`.
   - **Multi-Episode Cliffhanger / Bridging Events** are explicitly first-class! When a confrontation, ambush, discovery, or interrogation starts at the end of `ep-01` (cutting on a cliffhanger) and concludes in the opening of `ep-02`:
     ```json
     "episodes": ["ep-01", "ep-02"],
     "primary_episode": "ep-01",
     "cliffhanger_bridge": {
       "split_after_episode": "ep-01",
       "resumes_in_episode": "ep-02",
       "withheld_outcome": "Whether Ada unlocks the cabinet or calls Sol's security before Mira breaks the latch.",
       "bridge_mode": "immediate_pickup"
     }
     ```
   - `episodes[]` MUST be non-empty, ordered, and every episode ID MUST exist in `expose.episode_exposes`.
3. **Strict Causal DAG (`G3`)**:
   - `caused_by` and `causes` MUST be symmetric (`A in B.caused_by <=> B in A.causes`).
   - Strictly acyclic, weakly connected (zero orphan events), and causes NEVER run backwards in `story_time.index`.
   - Only designated `is_root: true` events may have empty `caused_by`; only `is_sink: true` events may have empty `causes`.
4. **No Direct Speech (`G10`)**: Event `action` (60–160 words) uses flat third-person reported semantics and illocutionary force — zero quotation marks.
5. **Explicit W / M / N State Change Declarations (`G4`, `G15`, `M1`)**:
   - Every event declares `state_changes[]` (`min_items: 1`) with `layer: "W" | "M" | "N"`, exact RFC 6901 `path`, `before != after`, and anchored `magnitude` (`10 | 25 | 50 | 75 | 100`).
   - **Layer W path**: `/<entity_id>/state/<variable>` (or `/<entity_id>/relationships/<other>/valence`).
   - **Layer M path**: `/<entity_id>/mind/beliefs/<bel_id>`, `/<entity_id>/mind/goals/<g_id>`, `/<entity_id>/mind/known_names_and_aliases/<other>`, `/<entity_id>/mind/commitments/<c_id>`, etc.
   - **Layer N path**: `/control/admin_edits/<edit_id>` or `/control/canon_version`.
   - Every declared change MUST be realized by an actual RFC 6902 patch op in a beat of this event in `scenes.json` (`G15`)!
6. **Observability & Asynchronous Messages (MMB-48 Engine!)**:
   - Every event specifies `observability`: who perceives `full`, who perceives `partial` (with `perceived_fragment`), and who perceives `none` (blocked by closed door, distance, distraction, offstage absence).
   - **HARD MMB-48 RULE (`M2`)**: An event CANNOT declare a `Layer M` mind update for an agent whose observability is `none` unless it is an explicit `async_message` whose `read_at <= event.story_time` OR an authorized `control_edit` (`F44`)!
   - For delayed communications (`F29`), declare `async_messages[]` with separate `sent_at`, `deliver_at`, `read_at`, and `uptake_at` event/time markers.

---

## 2. Batching Strategy (Prevent Budget Dilution!)

Never write 60 events in a single call!
- Generate **8–15 events per call** (roughly 1–2 episodes at a time).
- Maintain a running table of current `W` and `M` values at the end of each block so `before` values in the next block match exactly.

---

## 3. Exact JSON Shape (`sNN/events.json`)

```json
{
  "season_id": "s01",
  "events": {
    "ev-001": {
      "event_id": "ev-001",
      "story_time": {
        "index": 1,
        "label": "Day 1, 08:06",
        "duration_min": 10
      },
      "branch": "canonical",
      "primary_plot": "pl-01",
      "plots": ["pl-01"],
      "plot_bindings": [{"plot": "pl-01", "step": "st1"}],
      "primary_episode": "ep-01",
      "episodes": ["ep-01"],
      "cliffhanger_bridge": null,
      "location": "lo-01",
      "participants": ["ch-01", "ch-02"],
      "observability": {
        "ch-01": {"access": "full", "modality": "visual_auditory"},
        "ch-02": {"access": "full", "modality": "visual_auditory"},
        "ch-03": {"access": "none", "reason": "At Town Hall (lo-02)"}
      },
      "summary": "<=30 words concise event summary",
      "action": "60-160 words, flat third person, zero direct quotes...",
      "state_changes": [
        {
          "layer": "W",
          "entity": "ob-01",
          "variable": "location",
          "path": "/ob-01/state/location",
          "dimension": "spatial",
          "before": "desk_archive",
          "after": "blue_crate",
          "magnitude": 25
        },
        {
          "layer": "M",
          "entity": "ch-01",
          "variable": "mind.beliefs.bel-01.value",
          "path": "/ch-01/mind/beliefs/bel-01/value",
          "dimension": "epistemic",
          "before": "desk_archive",
          "after": "blue_crate",
          "magnitude": 25
        }
      ],
      "async_messages": [],
      "caused_by": [],
      "causes": ["ev-002"],
      "causal_note": "Opens the ledger custody chain and establishes Mira's baseline belief.",
      "reversal": false,
      "plot_function": "setup_and_baseline",
      "is_root": true,
      "is_sink": false
    }
  }
}
```

---

## 4. Mandatory Gate Before Moving to Stage 6

Run:
```bash
python3 -m engine validate --series <series_dir> --season s01 --stage events
```
Confirm: **0 errors** across DAG symmetry/acyclicity/connectivity (`G3`), plot-spine coverage (`G2.bind`), episode membership (`G27`), observability-vs-mind-update consistency (`M2`), and `before != after` (`G4.noop`).
