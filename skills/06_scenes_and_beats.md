# Skill 06 — Scenes & Concrete Beats (`L6`)

**When to load**: Stage 6 only (after `events.json` passes with 0 errors).
**Companion reference**: `reference/craft_sheet.md` (§4–§6).
**Outputs**: `<series_dir>/sNN/scenes.json`.

---

## 1. No Extra Episode Layer — Direct Episode Ownership on Every Scene

Every scene in `scenes.json` declares:
- **`episode_id`** (`"ep-01"` .. `"ep-N"`): **EXACTLY ONE** parent episode. (Validator Rule `G28` checks `scene.episode_id in primary_event.episodes`!)
- **`episode_scene_index`**: 1-based contiguous scene index within that episode (`1, 2, 3...`).
- **`discourse_index`**: 1-based contiguous global index across the entire season (order the audience sees it).
- **`primary_event`**: **EXACTLY ONE** parent event (`G6`) + `events[]` (must contain `primary_event`).
- **`primary_plot`**: MUST match `events[primary_event].primary_plot` (`G7.tree` — primary edges form a strict tree!).
- **`branch`**: `"canonical" | "flashback" | "dream" | "hypothetical" | "alternate"` (MMB-48 `F46` isolation — non-canonical scenes may NEVER emit Layer-W canonical mutations without explicit canon framing!).
- **`focalization`**: `"camera_objective" | "third_limited" | "third_omniscient" | "first_person"` (MMB-48 `F43`).

---

## 2. Scaffolded One-Scene-at-a-Time Protocol (Eliminates Budget Dilution!)

From `storytree` `docs/05` §1 (single-call batching: 0/4 pass, 0 specimen lines; scaffolded: 4/4 pass, 0 violations, 7 specimen lines):

For every consequential scene, work in **5 crisp sub-steps**, then assemble the scene JSON:
1. **Frame & Craft**: Restate `episode_id`, `location`, `present[]` roster, `entry_states` (pulled directly from `python3 -m engine fold`), Mamet test (*who wants what from whom / what if they fail / why now*), value flip (`value_in` → `value_out`), and rejected alternatives (at least one `nearly_chosen` with a concrete `what_would_flip_it` fact).
2. **Per-Character Deep Psychology (ONE character at a time!)**: For each speaking character in `present[]`, trace:
   - `perception` (concrete sensory input right now)
   - `wants` vs `feels` vs `shows` vs `conceals_from` (with observable leak!)
   - `internal_conflict` (two live pulls in this scene)
   - `tom_nested` (**up to 3rd order**: what A thinks B believes, what A thinks B believes about A or C, AND explicit **`accuracy_gap`** — where A's model of B is wrong and what it will cost!)
   - `whole_life_pressure` (≥3 concrete items from the People-not-Puppets checklist, ≥1 actively altering a line, timing, omission, or attention allocation!)
   - `trajectory`: ≥2 distinct phases across the scene's beats (NEVER a flat trajectory where every phase holds the same state — validator Rule `G33` catches flat trajectories!).
3. **Concrete Beats (`beats[]`)**: Elaborate every beat concretely with:
   - `beat` (1-based int), `beat_id` (`"sc-001#b1"`), `event_id`, `type`, `dramatic_function`, `participants[]` (MUST be a subset of `scene.present` or explicit remote channel — Rule `G31`!)
   - **`sensory_access`**: `{entity_id: {"access": "full|partial|none", "modality": "...", "attention": "focused|split|saturated", "perceived_span": "...", "omitted_span": "..."}}`
   - **`action_summary`**: 25–70 words, flat third-person, zero direct quotes (`G10`), photographable/audible
   - **`dialogue_plan`**: concrete exchange tactics, subtext, obliqueness, interruptions, irony/codeword notes (what each speaker is *really* doing beneath the words)
   - **`minds_delta`**: per-character mental shift in this beat (`wants`, `feels`, `shows`, `conceals_from`, `tom_nested`, `whole_life_effect`)
   - **`changes[]`**: exact **RFC 6902 JSON Patch ops** tagged with `layer: "W" | "M" | "N"`, `entity`, `variable`, `dimension`, `before`, `after`, `magnitude` (`10|25|50|75|100`), `provenance` (`origin_event`, `source_agent`, `acquisition_time`), `plot_justification` (plot step + concrete dramaturgical goal — never `"raises tension"`!), and `op`
   - **`messages_in_flight[]`**: async messages sent, in transit, delivered, read, or accepted at this beat (`F29`)
   - **`implicit_facts_planted[]`**: subtle facts/clues/emotional tells woven casually into the beat WITHOUT being explicitly stated — these become the gold anchors for 500k–800k token Multi-Hop QA!
4. **Falsifiable `specimen_exchange`**: 6–10 lines of actual dialogue at the scene's turning point (every speaker MUST be in `scene.present`!), each line with its subtext, PLUS a cold **`voice_swap_test`** proving why swapping two speakers' lines breaks the scene.
5. **Continuity & Friction Audit**: Fill `continuity_facts` (physical supervisor record at scene exit: `present`, `conscious`, `position`, `holding`, `condition`) and `someone_behaves_badly` (where earned — remember ≥20% of scenes across the season need real friction, Rule `G24`!).

---

## 3. Exact JSON Shape (One Scene in `sNN/scenes.json`)

```json
{
  "scene_id": "sc-001",
  "episode_id": "ep-01",
  "episode_scene_index": 1,
  "discourse_index": 1,
  "primary_event": "ev-001",
  "events": ["ev-001"],
  "primary_plot": "pl-01",
  "plots": ["pl-01"],
  "branch": "canonical",
  "focalization": "camera_objective",
  "story_time_label": "Day 1, 08:06",
  "location": "lo-01",
  "pov": "ch-01",
  "narrative_mode": "scene",
  "present": ["ch-01", "ch-02"],
  "offstage_referenced": ["ch-03"],
  "mamet_test": {
    "who_wants_what_from_whom": "Mira wants Ada's counter-signature to lock the charter ledger in the basement vault.",
    "what_if_they_fail": "The ledger stays in an unlogged desk crate where Sol's auditors can seize it.",
    "why_now": "Sol moved the preliminary audit up by forty-eight hours."
  },
  "value_turn": {"value": "trust_between_allies", "charge_in": "+", "charge_out": "+/-"},
  "entry_states": {
    "ob-01": {"location": "desk_archive"},
    "ch-01": {"trust_in_ada": 80}
  },
  "beats": [
    {
      "beat": 1,
      "beat_id": "sc-001#b1",
      "event_id": "ev-001",
      "type": "action",
      "dramatic_function": "Establishes custody of the ledger and Ada's silent hesitation before Mira exits.",
      "participants": ["ch-01", "ch-02"],
      "sensory_access": {
        "ch-01": {"access": "full", "modality": "visual_auditory", "attention": "focused", "perceived_span": "Sees herself place ledger in blue crate while Ada watches", "omitted_span": "none"},
        "ch-02": {"access": "full", "modality": "visual_auditory", "attention": "focused", "perceived_span": "Watches exact placement in blue crate", "omitted_span": "none"}
      },
      "text": "Mira logs the harbor charter ledger by date, sets it inside the blue crate beside the filing counter, and presses Ada to cosign the vault transfer slip before the morning ferry docks. Ada stalls by questioning a minor freight receipt.",
      "dialogue_plan": "Mira talks in crisp ledger dates; Ada deflects with procedural nitpicking because she plans to relocate the ledger once Mira leaves.",
      "minds_delta": {
        "ch-01": {
          "wants": "Vault counter-signature now.",
          "feels": "Brittle urgency masked as procedural calm.",
          "shows": "Crisp efficiency; repeats the exact audit date.",
          "conceals_from": {"ch-02": "Her fear that Ada's name appears on the 2004 manifest."},
          "tom_nested": [
            {"order": 2, "path": ["ch-01", "ch-02"], "content": "Mira believes Ada wants the ledger protected from Sol just as she does.", "accuracy_gap": "Wrong — Ada intends to move it secretly to protect Theo, not preserve an open audit trail."}
          ],
          "whole_life_pressure": [
            "ABSENT_RELATIONSHIP: Has not answered her brother's third voicemail about their father's medical bill.",
            "ERRAND: Left her barometer bezel soaking in solvent at home.",
            "BODILY_NEED: Stiff knee from climbing four flights of stairs to avoid the archive elevator."
          ],
          "whole_life_effect": "Her stiff knee makes her send the basement clerk rather than walk down herself, creating the 5-minute window Ada exploits."
        }
      },
      "changes": [
        {
          "layer": "W",
          "entity": "ob-01",
          "variable": "location",
          "dimension": "spatial",
          "before": "desk_archive",
          "after": "blue_crate",
          "magnitude": 25,
          "provenance": {"origin_event": "ev-001", "source_agent": "ch-01", "acquisition_time": "Day 1, 08:06"},
          "plot_justification": "pl-01:st1 — sets the observable baseline location that makes Ada's unobserved relocation in ev-002 create a false belief.",
          "op": {"op": "replace", "path": "/ob-01/state/location", "value": "blue_crate"}
        }
      ],
      "messages_in_flight": [],
      "implicit_facts_planted": [
        {
          "fact_id": "imp-001",
          "content": "Mira took the four flights of stairs rather than the elevator and winces when kneeling by the crate.",
          "surface_clue": "Offhand breathlessness and handing the basement slip to the clerk instead of going down.",
          "benchmark_relevance": "Links to her 2016 ferry-lift phobia and explains why she misses Ada's cabinet transfer in Episode 1."
        }
      ]
    }
  ],
  "exit_states": {
    "ob-01": {"location": "blue_crate"},
    "ch-01": {"trust_in_ada": 80}
  },
  "specimen_exchange": {
    "lines": [
      {"speaker": "ch-01", "line": "March fourteenth, Ada. Not sixteenth. Sign the pink copy.", "subtext": "Testing whether Ada is stalling on purpose."},
      {"speaker": "ch-02", "line": "The harbor seal is smudged on line four. Sol's clerks eat smudges for breakfast.", "subtext": "Buys five minutes until Mira leaves the room."}
    ],
    "voice_swap_test": "Swapping lines breaks immediately: Mira cites exact dates and cuts modifiers; Ada uses wry institutional metaphors ('eat smudges for breakfast')."
  },
  "dramatic_function": "Establishes the ledger's starting location and Mira's misplaced trust in Ada's compliance.",
  "tension_in": 35,
  "tension_out": 52,
  "questions_opened": {"q01": "Why is Ada stalling on co-signing the vault transfer?"},
  "questions_closed": [],
  "target_words": 850,
  "continuity_facts": {
    "ch-01": {"present": true, "conscious": "awake", "position": "archive counter", "holding": [], "condition": "slight limp on left knee"},
    "ch-02": {"present": true, "conscious": "awake", "position": "behind filing desk", "holding": ["ob-02"], "condition": "uninjured"}
  },
  "someone_behaves_badly": {
    "who": "ch-02",
    "what": "Deliberately humiliates the junior clerk over a harmless ink smudge to rattle Mira and buy time."
  }
}
```

---

## 4. Mandatory Fold & Validation Gate Before Stage 7

Run after EVERY episode (and before starting prose):
```bash
python3 -m engine validate --series <series_dir> --season s01
```
**ZERO errors required** across all `G1–G38` and `M1–M12` checks — including exact RFC 6902 patch fold parity (`entry_states` and `exit_states`), bidirectional event-declaration vs. beat-realization (`G15`), non-canonical branch isolation (`M7`), and observability/latency invariants (`M2–M5`).
