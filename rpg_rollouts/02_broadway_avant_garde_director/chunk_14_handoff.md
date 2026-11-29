# Subagent Rollout Handoff Pack — Chunk 14

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `177` → Beat `192` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-06-14T21:00:00Z` (Monday, Jun 14, 2027 — 09:00 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_14_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `15`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 176)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 177,
  "current_clock_iso": "2027-06-14T21:00:00Z",
  "current_day_label": "Monday, Jun 14, 2027 — 09:00 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_offstage_parity_vow",
      "name": "The Offstage Parity Rule",
      "status": "active",
      "targets": [
        "npc_simone",
        "pc_julian"
      ],
      "alert": "TIMER_DUE (186.83h >= 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "unguarded_chelsea_evening_total_adult_parity_before_dawn_reckoning",
      "collision_warnings": [
        "npc_simone: collides with trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant",
        "pc_julian: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact"
      ]
    },
    {
      "trigger_id": "trg_transatlantic_coop_guild_charter",
      "name": "The St. Mark & Sloane Square Open-Ledger Co-Op Charter",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_martha",
        "npc_tessa",
        "npc_daniel",
        "npc_gareth",
        "npc_greg",
        "npc_sir_malcolm"
      ],
      "alert": "TIMER_TICKING (0.0h / 2160.0h)",
      "condition": "Binds St. Mark (Broadway) and Royal Court (London) for 12 months under a joint open-ledger Co-Op Guild model co-witnessed by Equity US (Greg Okafor) and Equity UK (Gareth Price): open-book profit sharing across cast, playwrights, and stage management; zero commercial billionaire buyouts without unanimous Ensemble & Guild Council ratification; and automatic suspension of producer and director front-end fees whenever either house falls below 90.0% capacity for two consecutive weeks.",
      "exceptions": [
        "Certified force majeure theater closures",
        "Unanimous emergency liquidity bridge ratified jointly by Equity US, Equity UK, Dramatists Guild, and both boards"
      ],
      "hard_invariants": [
        "Forbids shifting commercial box-office risk onto actors' payroll or open rehearsal minutes while making independent survival brutally accountable to real ticket demand"
      ],
      "intensity_driver": "week_26_92_4pct_extinguished_week_25_clause_four_refreeze_threat",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_martha: collides with trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant",
        "npc_tessa: collides with trg_edinburgh_national_repertoire_crucible, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_daniel: collides with trg_edinburgh_national_repertoire_crucible, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_gareth: collides with trg_five_lead_deputy_rotation_compact, trg_september_lockup_reciprocity_deed",
        "npc_greg: collides with trg_five_lead_deputy_rotation_compact",
        "npc_sir_malcolm: collides with trg_september_lockup_reciprocity_deed"
      ]
    },
    {
      "trigger_id": "trg_edinburgh_national_repertoire_crucible",
      "name": "The August Edinburgh & National Theatre Repertoire Crucible",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_hannah",
        "npc_naomi",
        "npc_rafael",
        "npc_callum",
        "npc_tessa",
        "npc_martha",
        "npc_daniel",
        "npc_alistair"
      ],
      "alert": "TIMER_TICKING (0.0h / 2256.0h)",
      "condition": "Commits the Broadway-London Co-Op to mount an August 2027 Edinburgh International Festival & National Theatre Twin-Bill pairing Winter Quarters (Hannah Doyle & Callum Reid) and The Glass Porch (Simone, Naomi Delgado, & Rafael) on one shared rotating stage: requires rotating actor-led rehearsal deputies under permanent open Equity minutes with zero autocratic director reversion, and enforces a hard June 15 £240,000 self-financed Co-Op touring solvency cutoff with zero billionaire rescue capital while Alistair Finch prepares his autumn Hargrave estate West End push.",
      "exceptions": [
        "Unanimous five-actor and dual-board scheduling revision signed in daylight"
      ],
      "hard_invariants": [
        "Tests whether shared ensemble authority and open-ledger Co-Op economics can scale across two overlapping repertory companies without surrendering to central autocracy or billionaire capital"
      ],
      "intensity_driver": "season_3_june_15_240k_self_financed_edinburgh_twin_bill_gate",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_lead_deputy_rotation_compact, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant",
        "npc_hannah: collides with trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_naomi: collides with trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant",
        "npc_rafael: collides with trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant",
        "npc_callum: collides with trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_june_15_dual_stage_solvency_covenant",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_alistair: collides with trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant"
      ]
    },
    {
      "trigger_id": "trg_five_lead_deputy_rotation_compact",
      "name": "The Five-Lead Rotating Deputy & Split-Bill Compact",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_naomi",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_claire",
        "npc_greg",
        "npc_gareth"
      ],
      "alert": "TIMER_TICKING (0.0h / 1512.0h)",
      "condition": "Governs St. Mark's post-Montreal 4/4 alternating co-lead split between Simone and Naomi Delgado with equal prime evenings AND Edinburgh's shared rotating stage across all five leads: each week rotates one Lead Actor Deputy (starting with Naomi Delgado) who chairs timing, diagonal, and chair adjustments under open Equity US/UK minutes; Julian is strictly barred from private back-channel coaching, breaking co-lead ties privately, or altering marquee billing to escape Clause Four, with any breach automatically suspending his Edinburgh rehearsal-floor credentials for 72 hours.",
      "exceptions": [
        "Certified medical vocal absence verified by Claire or Gareth Price",
        "Unanimous five-actor written revision logged in open Equity minutes"
      ],
      "hard_invariants": [
        "Protects Naomi Delgado's permanent above-the-title co-lead sovereignty and Hannah/Callum's Chelsea authorship so Clause Four's financial pressure never reverts the Co-Op into star-hierarchy favoritism or Svengali control"
      ],
      "intensity_driver": "72h_rehearsal_floor_suspension_fired_live_barring_julian_from_may_11_showcase",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_simone: collides with trg_offstage_parity_vow, trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant",
        "npc_naomi: collides with trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant",
        "npc_rafael: collides with trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant",
        "npc_hannah: collides with trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_callum: collides with trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_claire: collides with trg_june_15_dual_stage_solvency_covenant",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_september_lockup_reciprocity_deed"
      ]
    },
    {
      "trigger_id": "trg_september_lockup_reciprocity_deed",
      "name": "The September Lock-Up & Open-Stage Reciprocity Deed",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_daniel",
        "npc_whitaker",
        "npc_sir_malcolm",
        "npc_tessa",
        "npc_gareth",
        "npc_moira",
        "npc_alistair"
      ],
      "alert": "TIMER_TICKING (23.33h / 3312.0h)",
      "condition": "Defers Julian's £35,000 and Daniel's £40,000 Royal Court recoupment from late May until September 15, 2027 to clear Edinburgh's charity touring indemnity on three binding reciprocal terms: (1) activates strictly contingent on St. Mark clearing Week 23 >=90.0% Sunday May 2 to thaw Clause Four fees, (2) binds Royal Court to execute Edinburgh's indemnity immediately and host the audited May 11 Open-Stage Transatlantic Craft Showcase for Dr. Fiona Campbell with 100% of net proceeds wired into Barclays escrow, and (3) any trustee leaking confidential Co-Op financials outside registered board minutes automatically voids the September deferral back to late May with mandatory Charity Commission filing.",
      "exceptions": [
        "Certified Royal Court structural force majeure closure",
        "Unanimous written release signed by Julian, Daniel, and Royal Court's Audit Chair"
      ],
      "hard_invariants": [
        "Forbids any secret third-party commercial buyout of Julian's or Daniel's subordinated recoupment notes, preventing Mayfair capital from laundering their sacrifice"
      ],
      "intensity_driver": "condition_one_satisfied_75k_locked_through_september_15_edinburgh_indemnity_ironclad",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_sir_malcolm: collides with trg_transatlantic_coop_guild_charter",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_lead_deputy_rotation_compact",
        "npc_moira: collides with trg_june_15_dual_stage_solvency_covenant, trg_clydebank_scottish_timber_escrow_pact",
        "npc_alistair: collides with trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant"
      ]
    },
    {
      "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
      "name": "The June Fifteenth Dual-Stage Solvency & Anti-Poaching Covenant",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_naomi",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_claire",
        "npc_tessa",
        "npc_martha",
        "npc_daniel",
        "npc_harriet",
        "npc_moira",
        "npc_halvorsen",
        "npc_alistair"
      ],
      "alert": "TIMER_TICKING (0.0h / 720.0h)",
      "condition": "Governs the final 30-day sprint to June 15, 5:00 PM: (a) requires closing £113,500 conflict-free cash/grants (£85,500 base gap + £28,000 local Scottish timber rebuild bypassing Lothian Stage Freight) with zero secret credit lines while St. Mark holds >=90.0% weekly capacity to prevent Clause Four re-freeze and Ronald Weiss cross-default, and (b) enforces a mandatory 72-hour open-ledger disclosure pact across all five leads, stage management, and producers for ANY competing commercial offer from Alistair Finch, Peter Halvorsen, or outside theaters; concealing an outside approach forfeits National Theatre's £60,000 co-commission automatically.",
      "exceptions": [
        "Certified medical withdrawal verified by Equity US or Equity UK",
        "Unanimous five-actor and dual-board written amendment logged in open Equity minutes"
      ],
      "hard_invariants": [
        "Strictly forbids coercive non-competes or guilt-tripping any ensemble member who transparently discloses an outside offer in daylight, testing whether genuine craft and belonging can outlast commercial scale"
      ],
      "intensity_driver": "30_day_113500_wall_vs_halvorsen_triple_scale_kings_theatre_poaching_and_90_3pct_floor",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_september_lockup_reciprocity_deed, trg_clydebank_scottish_timber_escrow_pact",
        "npc_simone: collides with trg_offstage_parity_vow, trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact",
        "npc_naomi: collides with trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact",
        "npc_rafael: collides with trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact",
        "npc_hannah: collides with trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_clydebank_scottish_timber_escrow_pact",
        "npc_callum: collides with trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_clydebank_scottish_timber_escrow_pact",
        "npc_claire: collides with trg_five_lead_deputy_rotation_compact",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_september_lockup_reciprocity_deed, trg_clydebank_scottish_timber_escrow_pact",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_september_lockup_reciprocity_deed, trg_clydebank_scottish_timber_escrow_pact",
        "npc_harriet: collides with trg_clydebank_scottish_timber_escrow_pact",
        "npc_moira: collides with trg_september_lockup_reciprocity_deed, trg_clydebank_scottish_timber_escrow_pact",
        "npc_halvorsen: collides with trg_clydebank_scottish_timber_escrow_pact",
        "npc_alistair: collides with trg_edinburgh_national_repertoire_crucible, trg_september_lockup_reciprocity_deed"
      ]
    },
    {
      "trigger_id": "trg_clydebank_scottish_timber_escrow_pact",
      "name": "The Clydebank Local Timber & Four-Block Daylight Accord",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_ewan",
        "npc_fiona",
        "npc_moira",
        "npc_tessa",
        "npc_daniel",
        "npc_hannah",
        "npc_callum",
        "npc_harriet",
        "npc_halvorsen"
      ],
      "alert": "TIMER_TICKING (0.0h / 435.0h)",
      "condition": "Binds the Co-Op, Clydebank Scenic & Rigging Co-Op (Ewan MacAllister), Royal Lyceum, and Caledonian Arts Trust (Dr. Fiona Campbell): commits the Co-Op to mill Daniel's modular Sitka spruce twin-bill deck wholly inside Scotland with contracted Scottish BECTU union crew for an audited £21,000 (cutting £7,000 off Lothian Stage Freight's £28,000 penalty and revising June 15's total ceiling to £261,000), locks Dr. Fiona Campbell's £35,000 Second-Tranche grant for automatic simultaneous release ONLY when Barclays reaches £226,000 conflict-free (£261,000 total) before June 15 5:00 PM BST, and enforces a strict Four-Block Daylight Non-Sabotage rule barring any Co-Op interference with King's Theatre's technical load-in or press notices.",
      "exceptions": [
        "Verified Scottish Forestry timber supply force majeure certified by Clydebank Co-Op and Royal Lyceum technical director",
        "Unanimous written extension ratified jointly by Fiona Campbell, Moira MacLeod, and Harriet Benton"
      ],
      "hard_invariants": [
        "Forbids hidden sub-contracting to Lothian Stage Freight, non-union Scottish wage cuts, or retaliatory dirty tricks against Peter Halvorsen's King's Theatre crew"
      ],
      "intensity_driver": "212k_verified_vs_226k_gate_14k_short_holding_35k_caledonian_tranche_locked",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant",
        "npc_moira: collides with trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant",
        "npc_hannah: collides with trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant",
        "npc_callum: collides with trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant",
        "npc_harriet: collides with trg_june_15_dual_stage_solvency_covenant",
        "npc_halvorsen: collides with trg_june_15_dual_stage_solvency_covenant"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "simone_apartment",
        "emotional": "deeply_grounded_intimate_trust -> radiant_unarmored_belonging",
        "producer_patience": "thin",
        "knowledge_gained": "Realized Martha Rosen's audited Week 8 Broadway surplus plus subordinated author/director advances and Robert Gallagher's patron backing can close Royal Court's £190K gap",
        "financial_state": "wired_35k_personal_savings_locked_until_may_AND_broadway_director_fees_frozen_to_zero_under_clause_four"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "simone_apartment",
        "age": 28,
        "role": "lead_actress",
        "emotional": "warm_unguarded_ease -> deeply_unguarded_luminous_intimacy",
        "artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "shared_unhurried_grove_street_night_before_final_june_15_flight",
        "knowledge_gained": "Read Fiona Campbell's strict May 11 zero-director-intervention working-rehearsal condition and Ronald Weiss's refusal to lift his £45K cap",
        "physiological": "healthy -> acute_winter_vocal_fatigue"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "grounded_unsentimental_resolve -> raw_cornered_fury_over_14k_trap",
        "knowledge_gained": "Confronted the transatlantic Co-Op openly over his June 10 mortgage colliding with Royal Court's September lock-up demand",
        "cognitive_beliefs": "Realized Dramatists Guild approval protects registered stage pauses and timing beats, not merely spoken lines",
        "social_relational": "deepened_peer_trust_after_julian_gave_him_clean_veto_without_guilt"
      }
    },
    "npc_claire": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "lighting_booth",
        "age": 31,
        "role": "stage_manager_witness",
        "emotional": "deep_settled_command -> crisp_unsentimental_steadiness",
        "knowledge_gained": "Formally declined Halvorsen's contingent August King's Theatre offer on open Equity record",
        "social_relational": "signed_permanent_resident_broadway_psm_contract"
      }
    },
    "npc_rafael": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "green_room",
        "age": 29,
        "role": "co_star_rival",
        "emotional": "grounded_unshakeable_ownership -> radiant_fighting_pride",
        "social_relational": "assumed_week_eight_rotating_lead_deputy_gavel_from_hannah_doyle",
        "knowledge_gained": "Exposed Schedule Six live in daylight directly to Peter Halvorsen and Equity counsel",
        "psychological_defense": "refuses_guilt_trip",
        "cognitive_beliefs": "False belief shattered: Alistair Finch buried a Beat 39-style unilateral billing-reorder clause and 9-month exclusivity blackout inside Schedule Six of the Duke of York's contract"
      }
    },
    "obj_brass_lighter": {
      "entity_type": "object",
      "state": {
        "spatial_location": "actors_equity_archive_vault",
        "association": "rehearsal_anchor_cue",
        "physical_condition": "sealed_retired_forever",
        "ownership_possession": "deeded_permanently_to_actors_equity"
      }
    },
    "loc_rehearsal_stage": {
      "entity_type": "location",
      "state": {
        "atmosphere": "electric_sovereign_act_two_breakthrough_under_open_minutes",
        "lighting": "chandelier_dim_to_curtain -> warm_single_ghost_light",
        "access_security": "open_equity_observer_protocol -> live_producer_and_equity_inspection",
        "physical_condition": "stripped_permanently_to_raw_wooden_boards_and_house_work_lamps"
      }
    },
    "grp_production_equity": {
      "entity_type": "group_or_faction",
      "state": {
        "alert_level": "nineteen_hours_to_june_15_5pm_finch_14k_offer_vs_hargrave_1972_trust_stipend",
        "external_stance": "finch_offered_14k_co_presentation_trap_while_kenneth_hargrave_unveiled_16k_1972_public_trust",
        "resources": "212000_verified_after_week_28_94_6pct_4k_surplus_stranded_14k_short_of_226k_gate"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "sharp_cornered_producer_friction -> acute_cross_default_alarm",
        "social_relational": "co_founded_permanent_transatlantic_coop_guild_charter_with_tessa_and_both_unions",
        "cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright",
        "knowledge_gained": "Confirmed St. Mark Week 25 advance slipped to 89.4% putting Weiss's £45K escrow at acute Sunday risk"
      }
    },
    "npc_greg": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "green_room",
        "age": 44,
        "role": "equity_deputy",
        "emotional": "grave_unshakeable_backing -> warm_off_duty_respect",
        "knowledge_gained": "Verified Season 1 Beat 42 permanent deed of Equity File 44-B on live London Sunday Times tape",
        "social_relational": "attending_opening_night_as_honored_guest_with_wife_denise"
      }
    },
    "npc_halvorsen": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mayfair_london_and_edinburgh",
        "age": 49,
        "role": "kings_theatre_hargrave_director",
        "emotional": "candid_unsentimental_realism -> sporting_respectful_rivalry",
        "social_relational": "delivered_clean_sporting_warning_about_finchs_june_sponsor_and_municipal_pressure",
        "cognitive_beliefs": "Realized Julian and Daniel built an airtight legal wall protecting Act Two pauses",
        "knowledge_gained": "Discovered Alistair Finch inserted Schedule Six billing discretion into Rafael's long-form draft and refused to lie about it on union record"
      }
    },
    "npc_lindholm": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mayfair_connaught_room",
        "age": 62,
        "role": "lead_investor",
        "emotional": "surgical_velvet_checkmate -> frosty_strategic_concession",
        "knowledge_gained": "Conceded Royal Court's 7-2 vote and Manhattan Show-Cause Order directly to Julian while shifting battle to March commercial opening",
        "social_relational": "settled_manhattan_court_fees_and_closed_st_mark_file_permanently"
      }
    },
    "npc_nadia": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mezzanine_lounge",
        "age": 34,
        "role": "nyt_arts_reporter",
        "emotional": "sharp_verified_conviction -> energized_investigative_clarity",
        "knowledge_gained": "Learned Julian's £35K savings are locked until May and he refused Weiss's off-book personal guarantee on the record",
        "cognitive_beliefs": "False belief shattered: Julian is not running a secret Svengali trance; he admitted vanity openly and buried the lighter while Lindholm tried to buy the myth"
      }
    },
    "npc_hannah": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "crisp_watchful_approval -> taut_strategic_readiness",
        "knowledge_gained": "Rejected Lindholm's resignation-for-solvency trap outright after spotting Finch's supervisory takeover clause",
        "social_relational": "assumed_week_seven_rotating_lead_deputy_gavel_from_naomi_delgado",
        "cognitive_beliefs": "False belief shattered: zero trace of Julian's 2023 conditioning exists onstage; Simone and Rafael hold genuine sovereign flow",
        "location": "royal_court_downstairs"
      }
    },
    "npc_gallagher": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mezzanine_lounge",
        "age": 58,
        "role": "senior_theater_critic",
        "emotional": "profoundly_moved_critical_conviction -> razor_incandescent_anticipation",
        "knowledge_gained": "Compared Finch's slick commercial Duke of York's preview directly against Winter Quarters' devastating bare-boards final preview"
      }
    },
    "npc_naomi": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 31,
        "role": "st_mark_equity_standby",
        "emotional": "energized_practical_hope -> razor_focused_deputy_command",
        "social_relational": "assumed_week_six_rotating_lead_deputy_gavel_starting_second_rotation",
        "knowledge_gained": "Disclosed openly under the 72-hour pact that her Chicago artistic home offered her a fall directing-and-starring residency starting September 1",
        "cognitive_beliefs": "False belief shattered: her September 1 Chicago directing residency can coexist cleanly with four weeks of Edinburgh via an August 25 handoff"
      }
    },
    "npc_tessa": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 46,
        "role": "royal_court_artistic_director",
        "emotional": "razor_alert_focus -> electric_defiant_momentum",
        "knowledge_gained": "Learned Alistair Finch is closing an autumn West End deal with the Hargrave literary estate while selling out The Harbour Lease's March 2 gala"
      }
    },
    "npc_alistair": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mayfair_connaught_room",
        "age": 54,
        "role": "west_end_commercial_producer",
        "emotional": "dry_triumphant_poise -> sharply_stung_tactical_acceleration",
        "knowledge_gained": "Learned Kenneth Hargrave attended Winter Quarters incognito and knows about the Caledonian Trust exclusion clause"
      }
    },
    "obj_stitched_notebook": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "gifted_by_simone_to_julian",
        "spatial_location": "julian_wool_coat_pocket",
        "physical_condition": "corner_signed_by_hannah_beside_gareth_closing_minute",
        "association": "unarmed_craft_counterweight_to_vaulted_brass_lighter"
      }
    },
    "npc_gareth": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "royal_court_boardroom",
        "age": 45,
        "role": "equity_uk_deputy",
        "emotional": "disciplined_forensic_command -> electric_endgame_urgency",
        "knowledge_gained": "Presented both 50-minute endgame paths: emergency Manhattan release injunction + Charity exception vs. public Transatlantic Patron & Guild Bond"
      }
    },
    "npc_callum": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "royal_court_rehearsal_room",
        "age": 32,
        "role": "winter_quarters_co_star",
        "emotional": "galvanized_sovereign_ownership -> bristling_territorial_pride",
        "knowledge_gained": "Heard Exhibit A File 44-B and Julian's 2023 Donmar disclosure read aloud verbatim on Day One under trg_royal_court_open_minutes",
        "social_relational": "dropped_skepticism_after_watching_julian_countersign_his_own_logged_slip"
      }
    },
    "npc_sir_malcolm": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 67,
        "role": "royal_court_board_chair",
        "location": "royal_court_boardroom",
        "emotional": "austere_vindicated_stewardship -> profound_unsentimental_respect",
        "knowledge_gained": "Confirmed external auditors hold £270K vs £380K with 50 minutes until 4:45 PM cutoff",
        "cognitive_beliefs": "False belief shattered: Finance Vice-Chair Philippa Shaw deliberately leaked Entry 02-B while holding an undeclared £45K Finch retainer"
      }
    },
    "npc_philippa": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 53,
        "role": "royal_court_finance_vice_chair",
        "location": "royal_court_boardroom",
        "emotional": "silk_gloved_deflection -> defiant_unrepentant_pragmatism",
        "knowledge_gained": "Pressed Tessa and Julian to accept a quiet British replacement director before Friday 5 PM",
        "social_relational": "admitted_entry_02b_leak_and_undeclared_45k_retainer_before_board_chair"
      }
    },
    "npc_owen": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 41,
        "role": "sunday_times_arts_correspondent",
        "location": "london_bridge_pressroom",
        "emotional": "electrified_investigative_hunt -> razor_unsentimental_prosecution",
        "knowledge_gained": "Received Julian's signed 5 PM resignation contingency and Equity US/UK proof of Lindholm's Beat 59 settlement waiver"
      }
    },
    "npc_harriet": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 42,
        "role": "national_theatre_repertoire_producer",
        "location": "royal_court_boardroom",
        "emotional": "crisp_allied_urgency -> sharp_tactical_alarm",
        "knowledge_gained": "Learned Alistair Finch launched a chartered West End Critics Sleeper Train Gala pulling Edinburgh corporate matched-funders"
      }
    },
    "npc_moira": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 48,
        "role": "edinburgh_festival_head_of_drama",
        "location": "royal_court_downstairs",
        "emotional": "alert_patronage_pressure -> galvanized_unsentimental_fairness",
        "knowledge_gained": "Inspected Royal Court's stripped £13K bare boards and Naomi/Simone's chalked pivot; agreed to negotiate a binding May 15 interim Lyceum gate upstairs"
      }
    },
    "npc_kenneth": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 57,
        "role": "hargrave_literary_estate_executor",
        "location": "royal_court_downstairs",
        "emotional": "dogged_quiet_determination -> serene_principled_vindication",
        "knowledge_gained": "Delivered Lincoln's Inn certified £16,000 1972 Educational Matinee Public-Trust Stipend contingent on an open craft workshop inviting Halvorsen's apprentices",
        "cognitive_beliefs": "False belief shattered: learned Finch may be using Hargrave estate exclusivity to block UK trusts from funding Edinburgh",
        "social_relational": "delivered_signed_hargrave_estate_clarification_letter_without_breaching_october_license"
      }
    },
    "npc_whitaker": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 61,
        "role": "royal_court_finance_trustee",
        "location": "royal_court_boardroom",
        "emotional": "crisp_defensive_integrity -> brusque_fiduciary_friction",
        "knowledge_gained": "Admitted on the record that Alistair Finch's City solicitors delivered an unsolicited Monday creditor-risk memo to his chambers"
      }
    },
    "npc_fiona": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 56,
        "role": "caledonian_arts_trust_chair",
        "location": "royal_court_downstairs",
        "emotional": "startled_unsentimental_respect -> crisp_statutory_partnership",
        "knowledge_gained": "Certified Clydebank Scenic Co-Op's BECTU Scottish crew roster fulfilling Caledonian's rider"
      }
    },
    "npc_ewan": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 54,
        "role": "scottish_union_master_carpenter",
        "location": "edinburgh_clydebank_workshop",
        "emotional": "crisp_clydeside_pride -> bristling_craft_authority"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Alistair Finch's August 4 Gala froze £14,000 in Scottish corporate matches",
        "Edinburgh City Council's rigging inspection locks Ewan's £21,000 build tight so £261,000 cannot be cut further",
        "Kenneth Hargrave's clerk is searching Martin Hargrave's 1972 Edinburgh Charter archives"
      ],
      "falsely_believes": [
        "Extra small subscribers plus Week 28 Broadway surplus might still bridge the full £18,000 before Sunday"
      ],
      "hides": [
        "Cold fury at Alistair Finch's timing paired with steady calm so Julian boards Heathrow focused"
      ],
      "must_not_know": [
        "That even a blazing 94.6% Week 28 close will still leave them £14,000 short on Sunday night June 13"
      ],
      "nested_tom": [
        "Simone believes Kenneth Hargrave would never mention his uncle's 1972 archive unless he suspected something real sits inside it"
      ]
    },
    "npc_daniel": {
      "knows": [
        "St. Mark closed Week 28 at 94.6% adding £4,000 -> £212,000 verified",
        "They sit exactly £14,000 short of £226,000 with 42 hours to June 15 5 PM",
        "Touching his locked £40K or Julian's £35K voids Royal Court's charity touring indemnity instantly"
      ],
      "falsely_believes": [
        "There is zero lawful source of £14,000 left anywhere in London or Scotland before Tuesday afternoon"
      ],
      "hides": [
        "Exhausted shame over snapping at Graham Whitaker once Julian reminds him they wrote the clause themselves"
      ],
      "must_not_know": [
        "That Alistair Finch is about to courier a velvet-polite £14,000 Co-Presentation trap Monday night AND Kenneth Hargrave is about to walk through Royal Court's stage door with his uncle's 1972 Charter"
      ],
      "nested_tom": [
        "Daniel believes Alistair Finch's wholly legal Balmoral dinners just beat them by fourteen thousand pounds"
      ]
    },
    "npc_claire": {
      "knows": [
        "Naomi Delgado refused comp tickets so she could audition cold opposite Rafael without copying Simone's phrasing",
        "Simone volunteered to sit silently in Row Four during Tuesday callbacks"
      ],
      "falsely_believes": [
        "Tuesday morning callbacks will finish cleanly by noon with minimal friction"
      ],
      "hides": [
        "Dry professional curiosity about an Equity standby bold enough to turn down free balcony seats"
      ],
      "must_not_know": [
        "How sharply Rafael will bristle when Naomi breaks his ingrained porch rhythm"
      ],
      "nested_tom": [
        "Claire believes Julian will instantly respect Naomi Delgado's refusal to play a copycat"
      ]
    },
    "npc_rafael": {
      "knows": [
        "Alistair Finch's Schedule Six allows unilateral October billing demotion and imposes a 9-month exclusivity blackout",
        "Peter Halvorsen honestly cannot remove Schedule Six",
        "Martha and Tessa posted a 40% net Edinburgh Touring Profit-Share Pool equally across all five leads and stage management"
      ],
      "falsely_believes": [
        "Walking away from triple scale will still leave St. Mark comfortably above 90% this week"
      ],
      "hides": [
        "Clear, steady conviction finally crystallizing inside him as he prepares to play Wednesday night's show before emailing at midnight"
      ],
      "must_not_know": [
        "That Week 25 Broadway advance is already dipping to 89.4% behind the curtain"
      ],
      "nested_tom": [
        "Rafael believes Halvorsen actually respected him more for catching Schedule Six than for flattering his directing credits"
      ]
    },
    "npc_martha": {
      "knows": [
        "St. Mark closed Week 26 at 92.4%, extinguishing Clause Four's re-freeze and clearing Week 1 of Ronald Weiss's 14-day cure",
        "Audited surplus of £3,500 lifts verified Co-Op escrow to £158,000 (£68,000 cash left to £226K)"
      ],
      "falsely_believes": [
        "Once Royal Lyceum early tickets open Monday, the remaining £68,000 will clear easily ahead of June 15"
      ],
      "hides": [
        "Immense personal relief keeping both her fees unfrozen and Weiss's £45K intact through May"
      ],
      "must_not_know": [
        "That Alistair Finch's August 4 West End Critics Sleeper Train Gala announcement will spook two Scottish matched-funders right before June 15"
      ],
      "nested_tom": [
        "Martha believes Rafael's incandescent Week 26 performances proved Julian's no-cage gamble paid back tenfold"
      ]
    },
    "npc_greg": {
      "knows": [
        "Every clause of the January Bridge Cure Compact was honored cleanly without discounting or non-competes"
      ],
      "falsely_believes": [
        "His cross-Atlantic coordination with Gareth Price is finished for the winter"
      ],
      "hides": [
        "Deep professional satisfaction watching both Equity unions shut down a billionaire's freeze together"
      ],
      "must_not_know": [
        "That Martha and Tessa will soon invite both unions to co-sign a permanent Transatlantic Co-Op Charter"
      ],
      "nested_tom": [
        "Greg believes Julian proved he can lead without ever needing a private trick again"
      ]
    },
    "npc_halvorsen": {
      "knows": [
        "Julian signed a Four-Block Non-Sabotage rule with Fiona Campbell and brought Hannah Doyle as open witness",
        "He warned Julian honestly about Alistair Finch's August 4 press gala and Edinburgh sponsor/municipal squeeze"
      ],
      "falsely_believes": [
        "Julian and Tessa might still find enough Scottish corporate money to absorb Finch's municipal bond"
      ],
      "hides": [
        "Genuine artistic excitement at the prospect of competing head-to-head four blocks apart on Lothian Road"
      ],
      "must_not_know": [
        "That Kenneth Hargrave's solicitor is quietly searching Martin Hargrave's 1972 Edinburgh charter for an unexercised educational trust clause"
      ],
      "nested_tom": [
        "Halvorsen believes Julian will never use a dirty trick even when Alistair Finch corners him on June 14"
      ]
    },
    "npc_lindholm": {
      "knows": [
        "Owen Pritchard locked a Sunday Times front page exposing Zurich's bad-faith freeze and Finch's cropped memo",
        "Manhattan court will release Martha's £110,000 plus legal fees Monday morning"
      ],
      "falsely_believes": [
        "Royal Court's stripped bare-boards austerity will look cramped and underfunded next to The Harbour Lease on March 5"
      ],
      "hides": [
        "Genuine cold respect that Julian paid £35,000 of his own money instead of folding"
      ],
      "must_not_know": [
        "That Tessa, Martha, Daniel, and Julian will soon convert this survival pact into a permanent transatlantic co-op guild model"
      ],
      "nested_tom": [
        "Lindholm believes Alistair Finch's commercial West End momentum will still prove big capital outlasts small independent houses"
      ]
    },
    "npc_nadia": {
      "knows": [
        "Julian's £35,000 personal savings remain locked in Royal Court recoupment until late May",
        "Julian refused Ronald Weiss's off-book personal guarantee on the record",
        "Naomi Delgado and Rafael lifted Wednesday matinee to 90.6% with zero discounts"
      ],
      "falsely_believes": [
        "Publishing a sharp counter-dispatch tomorrow will calm Edinburgh's patronage committee automatically"
      ],
      "hides": [
        "Genuine admiration realizing Julian's integrity actually holds even when he is broke"
      ],
      "must_not_know": [
        "That Edinburgh's patronage chair is already demanding an interim May 15 solvency gate before June 15"
      ],
      "nested_tom": [
        "Nadia believes Owen Pritchard is already digging into who fed StageWire the Clause Four draft"
      ]
    },
    "npc_hannah": {
      "knows": [
        "Naomi's Aug 25 bridge works cleanly with two extra Winter Quarters matinees in Edinburgh closing week",
        "Julian kept his stitched notebook shut without crossing onto the boards"
      ],
      "falsely_believes": [
        "Rafael is mostly venting nerves and already leans toward staying"
      ],
      "hides": [
        "Dry amusement catching Julian's hand before it could touch her corner-signed notebook"
      ],
      "must_not_know": [
        "That St. Mark's midweek advance is already softening toward 89% under Halvorsen's publicity blitz"
      ],
      "nested_tom": [
        "Hannah believes Peter Halvorsen agreeing to appear live on Wednesday's Equity call means Halvorsen genuinely believes his offer is clean"
      ]
    },
    "npc_gallagher": {
      "knows": [
        "The Harbour Lease is commercially slick and tourist-proof at £145 yet emotionally sealed",
        "Hannah and Callum's sideways-chair bare-boards silence stopped 400 Chelsea patrons cold tonight"
      ],
      "falsely_believes": [
        "Julian is already financially flush again after Martha's January Manhattan court win"
      ],
      "hides": [
        "Quiet excitement knowing his March 6 review is going to shake both sides of the Atlantic"
      ],
      "must_not_know": [
        "That National Theatre's repertoire director is already quietly exploring an August Edinburgh twin-bill invitation"
      ],
      "nested_tom": [
        "Gallagher believes Martha and Tessa must turn this winter coalition into a permanent transatlantic structure"
      ]
    },
    "npc_naomi": {
      "knows": [
        "St. Mark closed Week 25 at 89.6% triggering Ronald Weiss's 14-day 91.0% Cross-Default cure compact",
        "Nadia Osei and Owen Pritchard's joint story on Rafael's daylight refusal and her Aug 25 bridge just dropped online",
        "She holds the Week 6 Deputy gavel while Julian flies to Scotland"
      ],
      "falsely_believes": [
        "Hitting 91.0% this Sunday will quiet Ronald Weiss completely right away"
      ],
      "hides": [
        "Electric competitive thrill carrying the Week 6 gavel into a high-stakes Broadway rally"
      ],
      "must_not_know": [
        "That Peter Halvorsen is already flying north to Edinburgh for a daylight face-off with Julian on Lothian Road"
      ],
      "nested_tom": [
        "Naomi believes Julian trusting her, Simone, and Rafael alone on Forty-Fourth Street while flying to Scotland proves his confidence is real"
      ]
    },
    "npc_tessa": {
      "knows": [
        "Ronald Weiss's Cross-Default clawback is permanently buried after Week 27 closed at 93.8%",
        "Barclays verified funds stand at £208,000, leaving £18,000 to reach £226,000 and unlock Fiona's £35,000"
      ],
      "falsely_believes": [
        "Two tentative Scottish matched-funders (£14,000) plus Week 28 Broadway surplus (£4,000) will close £18,000 cleanly by next Sunday"
      ],
      "hides": [
        "Immense quiet joy believing Edinburgh's funding wall is finally about to break"
      ],
      "must_not_know": [
        "That Monday morning brings both Edinburgh City Council's £14,000 non-Lothian rigging bond AND those two Scottish matched-funders freezing their wires over Finch's gala"
      ],
      "nested_tom": [
        "Tessa believes Alistair Finch's sleeper train failed to dent the Co-Op's momentum"
      ]
    },
    "npc_alistair": {
      "knows": [
        "Kenneth Hargrave visited Winter Quarters incognito Friday night and heard about Caledonian Arts Trust's exclusion clause",
        "Daniel drafted a modular bare-timber twin-bill deck and all five leads signed an Equity-stamped deputy compact"
      ],
      "falsely_believes": [
        "He can smooth things over with Kenneth Hargrave before Kenneth inspects the Caledonian sponsorship addendum"
      ],
      "hides": [
        "Real alarm that Kenneth could issue a public estate clarification voiding his Scottish sponsor exclusions"
      ],
      "must_not_know": [
        "That Kenneth's Lincoln's Inn solicitor already requested the Caledonian donor schedule directly from the trust"
      ],
      "nested_tom": [
        "Alistair believes leaking St. Mark's Clause Four fee freeze to London trades next week will spook Martha's New York bridge investors fast enough to kill Edinburgh before Kenneth reacts"
      ]
    },
    "npc_gareth": {
      "knows": [
        "Greg Okafor in New York is ready to confirm Equity File 44-B live on speaker for Owen Pritchard",
        "An anonymous tip would hand Alistair Finch an easy counter-narrative"
      ],
      "falsely_believes": [
        "Giving Owen Pritchard the 6:22 PM IP log and Belgravia filing today will kill 'Same Director, Same Cage' outright"
      ],
      "hides": [
        "Dry amusement watching Hannah Doyle keep Julian brutally honest in thirty seconds flat"
      ],
      "must_not_know": [
        "That Owen Pritchard will demand formal Charity Commission proof before killing Julian's side of the story"
      ],
      "nested_tom": [
        "Gareth believes joint US-UK Equity testimony on the record will impress any serious London journalist"
      ]
    },
    "npc_callum": {
      "knows": [
        "Julian respected his Week 4 Deputy authority immediately and took his 72-hour exile cleanly",
        "He now chairs tomorrow night's live showcase entirely without a director on the floor"
      ],
      "falsely_believes": [
        "Fiona Campbell only stayed because she enjoys watching London drama"
      ],
      "hides": [
        "Fierce pride mixed with sharp responsibility knowing the whole £37,500 race rides on his Week 4 gavel tomorrow"
      ],
      "must_not_know": [
        "That his refusal to flinch today just won half of Fiona Campbell's panel before Tuesday even starts"
      ],
      "nested_tom": [
        "Callum believes Hannah, Simone, Naomi, and Rafael have his back completely for tomorrow night"
      ]
    },
    "npc_sir_malcolm": {
      "knows": [
        "Both Finance and the Co-Op ratified trg_september_lockup_reciprocity_deed cleanly",
        "St. Mark sits at 93.0% cumulative entering the weekend"
      ],
      "falsely_believes": [
        "Clearing £90,000 on May 15 will end Alistair Finch's Edinburgh interference permanently"
      ],
      "hides": [
        "Quiet pride watching his fractured January board vote unite around clean charity law"
      ],
      "must_not_know": [
        "That Finch is about to book King's Theatre four blocks from the Royal Lyceum"
      ],
      "nested_tom": [
        "Sir Malcolm believes Moira MacLeod and Fiona Campbell will be deeply impressed by today's indemnity execution"
      ]
    },
    "npc_philippa": {
      "knows": [
        "She has been suspended immediately from Royal Court's Board and Finance Committee with Charity Commission notification pending",
        "Alistair Finch already abandoned her last night and Sir Malcolm still requires £380,000 by Friday 4:45 PM"
      ],
      "falsely_believes": [
        "Her solvency argument will still be vindicated when Tessa fails to raise £380,000 by tomorrow afternoon"
      ],
      "hides": [
        "Bitter sting realizing Alistair Finch never even warned her Owen Pritchard had the Curzon Street IP"
      ],
      "must_not_know": [
        "That Julian and Tessa are already calling Martha Rosen in New York at 1:15 PM"
      ],
      "nested_tom": [
        "Philippa believes Sir Malcolm secretly agrees with her solvency math even while suspending her under Clause Nine"
      ]
    },
    "npc_owen": {
      "knows": [
        "Alistair Finch's Mayfair PR stringer shopped the Clause Four freeze around Fleet Street at lunch",
        "Moira MacLeod's patronage chair forwarded the StageWire link straight to Sir Malcolm Aldridge"
      ],
      "falsely_believes": [
        "Kenneth Hargrave has stayed completely out of London's Edinburgh patronage fight"
      ],
      "hides": [
        "Quiet journalist's itch to investigate Finch's Caledonian Arts Trust exclusivity clauses"
      ],
      "must_not_know": [
        "That Kenneth Hargrave's solicitor just obtained the unauthorized Caledonian sponsorship addendum"
      ],
      "nested_tom": [
        "Owen believes Finch is playing far harder for August Edinburgh than any normal October West End producer should"
      ]
    },
    "npc_harriet": {
      "knows": [
        "National Theatre's £60,000 technical co-commission locks permanently onto the Royal Lyceum once Barclays stamps £94,500 tomorrow"
      ],
      "falsely_believes": [
        "Closing the remaining £85,500 before June 15 will be straightforward once Caledonian's £35K second tranche unlocks"
      ],
      "hides": [
        "Bright relief knowing her South Bank board can no longer pull her £60,000 co-commission"
      ],
      "must_not_know": [
        "That Alistair Finch is about to add £28,000 in unplanned Scottish haulage/build costs while dropping Peter Halvorsen four blocks away"
      ],
      "nested_tom": [
        "Harriet believes Alistair Finch finally ran out of legal road in Scotland"
      ]
    },
    "npc_moira": {
      "knows": [
        "The Co-Op cleared £94,500 conflict-free ahead of May 15 5:00 PM and locked the 650-seat Royal Lyceum permanently",
        "Harriet Benton locked NT's £60,000 co-commission right beside it"
      ],
      "falsely_believes": [
        "Alistair Finch has now lost his August Edinburgh angle permanently"
      ],
      "hides": [
        "Fierce Scottish delight watching an open-ledger company beat a Mayfair commercial blockade fair and square"
      ],
      "must_not_know": [
        "That Finch's embargoed press release announcing Peter Halvorsen at King's Theatre four blocks away drops at 6:00 AM Sunday"
      ],
      "nested_tom": [
        "Moira believes Fiona Campbell's remaining £35K will lock smoothly next month once Scottish freight contracts sign"
      ]
    },
    "npc_kenneth": {
      "knows": [
        "Lincoln's Inn Trust counsel certified Clause Twelve's dormant £16,000 1972 Educational Matinee Public-Trust Stipend wholly outside Alistair Finch's October license",
        "Unlocking the £16,000 by Tuesday 3:30 PM requires an unedited bare-stage student craft workshop inviting Halvorsen's King's Theatre apprentices"
      ],
      "falsely_believes": [
        "Alistair Finch will try to block Peter Halvorsen's apprentices from attending Tuesday's workshop"
      ],
      "hides": [
        "Deep quiet joy honoring his late uncle's true 1972 bare-boards spirit strictly inside executed law"
      ],
      "must_not_know": [
        "That Peter Halvorsen himself will walk into Tuesday's workshop beside his apprentices out of sheer artistic curiosity"
      ],
      "nested_tom": [
        "Kenneth believes Julian and all five leads will reject Finch's £14,000 velvet offer unanimously tonight"
      ]
    },
    "npc_whitaker": {
      "knows": [
        "EIF authorized £24,000 advance escrow off 48% 72-hour Royal Lyceum sales, clearing Barclays by Friday",
        "Tessa and Robert Gallagher are opening a £2,500-capped Transatlantic Repertory Subscriber drive audited by his desk"
      ],
      "falsely_believes": [
        "Scottish corporate matched-funders will still cover the last £14,000 once subscribers and Broadway surplus clear"
      ],
      "hides": [
        "Quiet professional admiration that Julian backed his brusque accounting discipline instantly on camera"
      ],
      "must_not_know": [
        "That Edinburgh City Council is preparing a £14,000 municipal rigging and timber-inspection bond on Clydebank's delivery route"
      ],
      "nested_tom": [
        "Whitaker believes Julian Kaczmarek actually understands fiduciary caution far better than most arts directors"
      ]
    },
    "npc_fiona": {
      "knows": [
        "Ewan MacAllister's Clydebank Co-Op meets her Scottish technical crew rider cleanly at £21,000",
        "Caledonian's £35,000 Second Tranche is bound for automatic release ONLY when Barclays clears £226,000 before June 15 5:00 PM BST",
        "Julian accepted the Four-Block Non-Sabotage Clause without hesitation"
      ],
      "falsely_believes": [
        "Clearing £71,500 over eighteen days with Royal Lyceum box office opening next week looks firmly within reach"
      ],
      "hides": [
        "Genuine Scottish satisfaction watching this Co-Op fight cleaner than Mayfair at every turn"
      ],
      "must_not_know": [
        "That Alistair Finch's June 4 King's Theatre gala push and a municipal rigging bond will strip £14,000 off their final margin on June 14"
      ],
      "nested_tom": [
        "Fiona believes Julian meeting Peter Halvorsen openly with Hannah Doyle two tables over proves zero backroom vanity remains"
      ]
    },
    "npc_ewan": {
      "knows": [
        "Alistair Finch locked Lothian Stage Freight exclusively for King's Theatre",
        "His Clydebank Scenic Co-Op can mill Daniel's Sitka spruce modular deck with brass bushings and six BECTU riggers for £21,000 flat",
        "Dr. Fiona Campbell inspects the signed estimate Friday 2 PM at the Royal Lyceum"
      ],
      "falsely_believes": [
        "Once Fiona Campbell approves his union crew, June 15's cash will close smoothly without municipal roadblocks"
      ],
      "hides": [
        "Quiet pleasure putting six Scottish riggers onto a festival mainstage that actually respects raw timber"
      ],
      "must_not_know": [
        "That Edinburgh City Council is going to slap a £14,000 municipal rigging and timber-inspection bond on non-Lothian delivery routes in June"
      ],
      "nested_tom": [
        "Ewan believes Daniel and Julian actually listen to working craftsmen rather than Mayfair glossy brochures"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk_index": 6,
      "beat_range": "53-64",
      "time_span": "2026-11-17T19:52:00Z -> 2026-11-22T21:15:00Z (121h 23m across 5 strategic time-skips)",
      "summary": "At Tuesday's sold-out Critics' Preview, Julian holds hands-off discipline at the back rail under trg_critics_freeze_silence_oath as Arthur Lindholm tries to turn Hannah Doyle against him beside senior critic Robert Gallagher. Hannah refuses both Lindholm's smear script and cheap absolution for 2023 London. When Dimmer Four hums and Simone catches a winter rasp before Act Two, Julian refuses Martha's plea to intervene; Claire re-patches Circuit Seven independently and Simone and Rafael turn Cue Forty-Two into seven seconds of stunned silence. Gallagher publishes a landmark rave, yet Lindholm keeps $2.2M in London permanently pulled, forcing Martha to halve her royalty for a lean 92%-floor domestic bridge. After Opening Night bows retire every preview trigger, Julian and Simone heal Grove Street, block Martha's non-compete, launch Season 2's Royal Court charter (trg_london_open_door_compact), and close Opening Week at 9:15 PM with Simone placing her Grove Street spare key in Julian's empty palm."
    },
    {
      "chunk_index": 7,
      "beat_range": "65-80",
      "time_span": "2026-12-06T19:40:00Z -> 2026-12-16T17:15:00Z (9d 21h 35m across 16 sequential beats)",
      "summary": "Two weeks after Opening Week, December sleet squeezes St. Mark toward Martha's 92.0% bridge floor (93.4% to 92.3%) while Arthur Lindholm's West End partner Alistair Finch books the Duke of York's for The Harbour Lease. At Tuesday Equity callbacks on Beat 1's worn white spike tape, Chicago veteran Naomi Delgado refuses to imitate Simone, jolts Rafael awake, and signs trg_standby_sovereignty_clause before forging a frostier diagonal doorframe block. Julian rejects Finch's $300K freight-elevator bribe openly, attaches Equity File 44-B and an unvarnished 2023 Donmar memo to ratify Royal Court's trg_royal_court_open_minutes with Tessa Byrne and Hannah Doyle, honors Simone's Grove Street parity despite early-March Montreal acceleration, and exposes Lindholm's 9:01 AM Zurich audit leak to Nadia Osei. During a 90.9% nor'easter matinee, Naomi debuts early to a 475-seat ovation before an incognito Tessa Byrne; when Finch's Clause 14 filing blocks The Glass Porch in London, Daniel's Winter Quarters pages trigger Hannah Doyle's solo Monday empty-stage ultimatum."
    },
    {
      "chunk_index": 8,
      "beat_range": "81-96",
      "time_span": "2026-12-16T17:22:00Z -> 2027-01-12T16:40:00Z (26d 23h 18m across 16 sequential beats)",
      "summary": "Julian answers Hannah Doyle cleanly without lawyer shields as Nadia Osei's Thursday Times expose of Alistair Finch's $300K freight-elevator bribe costs Finch two Mayfair trustees while Naomi Delgado conquers Beat 1's white spike tape under zero embargo. After Grove Street's unmasked farewell and Simone's blank stitched notebook gift, Julian flies solo to Sloane Square, refuses Hannah's deliberate Donmar bait, and signs trg_winter_quarters_no_ghosts_protocol under Equity UK deputy Gareth Price. Rattled by Finch's 91.8% Broadway warning, Julian slips on Simone's January Montreal test before Daniel's Beat 64 notebooks kill Finch's Clause 14 smear and Julian countersigns his Beat 90 blink slip (Entry 02-B) before Hannah and Callum Reid. When St. Mark hits a 91.4% lender Cure Notice, Julian flies 36 hours home, heals Grove Street, stakes Q1 royalties under trg_january_bridge_cure_compact, and watches Naomi hit 92.8%, only to return to London's devastating Midpoint Reversal as Lindholm buys Royal Court's £380K guarantee and a board mole leaks watermarked Entry 02-B into a 72-hour ultimatum."
    },
    {
      "chunk_index": 9,
      "beat_range": "97-112",
      "time_span": "2027-01-12T16:48:00Z -> 2027-01-15T15:55:00Z (71h 07m across 16 sequential beats)",
      "summary": "Under Sloane Square's 72-hour ultimatum, Julian ratifies trg_boardroom_watermark_audit_pact with Hannah Doyle and Gareth Price, tells snowbound Montreal Simone the unvarnished truth, and forces Board Chair Sir Malcolm Aldridge to release Jan 5's portal logs via Equity UK statutory notice. Tracing a 6:22 PM Curzon Street download, corporate duplex crop mark (Beat 19 callback), and undeclared £45,000 Belgravia retainer to Finance Vice-Chair Philippa Shaw, Julian resists an anonymous-leak reflex when Hannah pins his notebook shut and faces Sunday Times correspondent Owen Pritchard on live tape alongside Greg Okafor's File 44-B deed and Nadia Osei's Beat 43 check. Sir Malcolm suspends Philippa yet enforces a Friday 4:45 PM £380,000 escrow cutoff; Simone flies overnight from Montreal to spark trg_transatlantic_arts_escrow_counteroffer with Martha Rosen's £110K Broadway surplus and Robert Gallagher's patrons. After Act Two catches uncoerced fire and one unmasked Chelsea night, Arthur Lindholm freezes Martha's £110K wire under Paragraph 7, leaving 50 minutes outside Royal Court's boardroom as two irreversible Season 2 Finale gambits ignite."
    },
    {
      "chunk_index": 10,
      "beat_range": "113-128",
      "time_span": "2027-01-15T16:02:00Z -> 2027-03-14T21:15:00Z (58d 5h 13m across 16 sequential beats)",
      "summary": "With fifty minutes until Royal Court's 4:45 PM escrow cutoff, Julian fuses Martha's Manhattan motion with an open Co-Op Bond before Sunday Times reporter Owen Pritchard, emptying £35,000 of his own savings; when court clearing delays until Monday, Tessa permanently slashes £13,000 of scenic design to raw boards and Hannah Doyle stakes £15,000 under Equity UK escrow to clear 4:43 PM verification and win a tense 7-2 roll call rejecting Zurich permanently. Judge Halpern lifts Lindholm's bad-faith freeze Monday as Greg Okafor certifies St. Mark's 95.3% January close. Through bare-boards tech friction, Hannah and Callum invent Winter Quarters' sideways-chair staging hands-off; Naomi Delgado claims permanent Broadway co-lead billing at 94.8% advance as Simone departs for Montreal after a Grove Street dawn reckoning. Winter Quarters opens March 5 to five-star sellouts and unsentimental peer peace with Hannah, retiring all seven Season 2 operational triggers while launching Season 3's Transatlantic Co-Op Charter and Edinburgh Twin-Bill Crucible beneath twin 9:15 PM ghost lights."
    },
    {
      "chunk_index": 11,
      "beat_range": "129-144",
      "time_span": "2027-04-05T14:30:00Z -> 2027-04-27T14:00:00Z (21d 23h 30m across 16 sequential beats)",
      "summary": "Three weeks after Season 2's twin ghost lights, post-Easter softness drops St. Mark to 89.4% and 89.1%, firing Clause Four live to freeze Julian's and Martha's fees while Julian's £35,000 savings stay locked in Chelsea until May. On Beat 1's worn white spike tape, Hannah checks Julian via his corner-signed notebook as all five leads ratify trg_five_lead_deputy_rotation_compact locking a 4/4 split and rotating deputies. After Simone wraps Montreal, Grove Street homecoming parity kills Martha's midnight six-evening blitz, and Naomi and Simone forge a shared six-inch Edinburgh pivot hands-off. When Alistair Finch pulls £85,000 in Hargrave grants and bids £150,000 for Edinburgh's Royal Lyceum, Julian co-drafts trg_lyceum_slot_solvency_escrow_gate with Moira MacLeod and Harriet Benton. Kenneth Hargrave's estate letter suspends Finch's Caledonian veto as St. Mark hits 91.8%, yet Finch mobilizes Royal Court's dissenting Finance trustees into a September lock-up demand, stranding escrow £42,000 short with 18 days to May 15."
    },
    {
      "chunk_index": 12,
      "beat_range": "145-160",
      "time_span": "2027-04-27T14:45:00Z -> 2027-05-16T20:45:00Z (19d 6h 00m across 16 sequential beats)",
      "summary": "Facing an 18-day £42,000 May 15 shortfall and Royal Court's September recoupment demand, Julian gives Daniel a guilt-free exit on his June mortgage and co-drafts trg_september_lockup_reciprocity_deed with fiduciary trustee Graham Whitaker, locking £75,000 until September 15 with an anti-leak snapback to release Edinburgh's indemnity. St. Mark smashes Week 23 at 93.2%, thawing Clause Four and adding £4,500 surplus. After Rafael solves an 82-second modular deck shift with Callum, a jammed timber pin triggers Julian's off-mic slip before Caledonian Chair Dr. Fiona Campbell, firing his 72-hour floor suspension live. Watching May 11's director-free £15,500 showcase behind gallery glass wins Fiona's £26,500 First-Tranche grant, clearing £94,500 at Barclays to lock the Royal Lyceum and NT's £60K on May 15. Hours after Grove Street's celebration, Alistair Finch legally books King's Theatre four blocks away with Peter Halvorsen and locks Lothian Stage Freight, spiking June 15's 30-day wall to £113,500 as St. Mark hits 90.3%, prompting trg_june_15_dual_stage_solvency_covenant and Rafael's and Naomi's stark outside-offer disclosures."
    },
    {
      "chunk_index": 13,
      "beat_range": "161-176",
      "time_span": "2027-05-16T21:10:00Z -> 2027-06-14T21:00:00Z (28d 23h 50m across 16 sequential beats)",
      "summary": "Rejecting coercive non-competes after Beat 160's disclosures, Julian and Week 5 Deputy Simone back Claire's crisp refusal of Peter Halvorsen, engineer an August 25 Edinburgh-to-Chicago handoff on Beat 1's white spike tape for Naomi Delgado, and sit with Rafael and Equity counsel as Schedule Six exposes Alistair Finch's Beat 39-style October billing cage; backed by a 40% equal touring profit pool, Rafael declines triple scale in daylight. When Week 25 slips to 89.6%, colliding Clause Four with Ronald Weiss's £45K Cross-Default, Julian plants trg_weiss_fourteen_day_broadway_cure while Scottish master carpenter Ewan MacAllister's Sitka spruce deck trims £7K off Lothian Freight (£261K wall) and unlocks Fiona Campbell's trg_clydebank_scottish_timber_escrow_pact (£226K gate). After Halvorsen's unclicked Beat 45 silver pen warning on Lothian Road, St. Mark smashes 92.4%, 93.8% (retiring Weiss's cure), and 94.6% alongside £24K Lyceum pre-sales and £22.5K capped subscribers (£212K), yet Finch's gala freezes £14K—colliding his £14K velvet offer against Kenneth Hargrave's £16K 1972 Trust Stipend nineteen hours before June 15."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 171,
      "timestamp": "2027-06-02T15:00:00Z",
      "scene_title": "Forty-Eight Percent in Seventy-Two Hours",
      "player_input": "Nearly three days later on Wednesday morning, June 2, at 11:00 AM EDT in St. Mark's mezzanine lounge linked live to Royal Court's oak boardroom and Edinburgh's festival desk, thirteen days ahead of June fifteenth, I watch Moira MacLeod unveil seventy-two hours of Royal Lyceum public box-office returns: forty-eight percent of our August twin-bill seats sold cleanly to ordinary Scottish audiences, authorizing an audited twenty-four-thousand-pound Festival advance escrow transfer that pushes our verified ledger from one hundred fifty-eight thousand straight to one hundred eighty-two thousand. Before anyone can exhale, Graham Whitaker cuts stiffly across the applause refusing to certify a single penny until sterling settles at Barclays, AND Harriet Benton reads aloud Alistair Finch's fresh morning press blast: a chartered West End Critics Sleeper Train out of Euston for King's Theatre's August fourth Press Gala already wooing Edinburgh's corporate matched-funders. Keeping my voice crisp across all four rooms without flinching, I answer both Whitaker's rigor and Finch's glamour head-on: \"Graham is dead right not to applaud until Barclays stamps twenty-four thousand pounds cleared Friday morning; keep holding our feet to charity arithmetic, Graham, because clean books are why we are still standing. Once Moira's twenty-four thousand clears, verified funds hit one hundred eighty-two thousand, leaving forty-four thousand clean pounds to unlock Fiona Campbell's thirty-five thousand in thirteen days. Let Alistair Finch charter silver sleeper trains out of Euston for corporate sponsors, Harriet; we do not need corporate hospitality tables. Tessa and Robert Gallagher open our capped-donor Transatlantic Repertory Subscriber drive today capped strictly at two thousand five hundred pounds per person so zero donor ever buys a leash, while Simone, Naomi, and Rafael bury Ronald Weiss at St. Mark this Sunday night.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - LATE AFTERNOON\n\n4:00 PM BST / 11:00 AM EDT. Bright June light hits dark oak. Tessa, Daniel, Hannah Doyle, Callum, Gareth, Sir Malcolm, and Graham Whitaker face St. Mark (Julian, Simone, Naomi, Rafael, Martha, Greg), Moira MacLeod, and Harriet Benton live on screen.\n\nMOIRA (ON SCREEN)\nSeventy-two hours since Royal Lyceum public sales opened Monday at nine AM: forty-eight percent of your entire six-hundred-fifty-seat August twin-bill is already sold to ordinary Scottish ticket-buyers! Edinburgh International Festival hereby authorizes a verified twenty-four-thousand-pound box-office advance escrow wire straight to Royal Court's Barclays desk, lifting your ledger from one hundred fifty-eight thousand to one hundred eighty-two thousand pounds!\n\nGraham Whitaker raps his silver pen sharply twice against the oak, cutting dead across Tessa's relief.\n\nWHITAKER\nSit back down, everybody! I am a chartered accountant, not a festival cheerleader! Until Moira's twenty-four thousand settles cleared inside Barclays by Friday afternoon, charity audit logs zero pounds! Stop clapping over press releases when you still need forty-four thousand sterling in thirteen days!\n\nHarriet Benton holds up a glossy crimson press release straight into South Bank's camera, voice razor-cool.\n\nHARRIET (ON SCREEN)\nAnd read why Peter Halvorsen warned you Friday, Julian: Alistair Finch just announced a chartered West End Critics Sleeper Train out of Euston for King's Theatre's August fourth Opening Gala! He already invited two Scottish corporate matched-funders who were looking at your final twenty thousand pounds!\n\nJULIAN (ON SCREEN)\nGraham is dead right not to applaud until Barclays stamps twenty-four thousand pounds cleared Friday morning; keep holding our feet to charity arithmetic, Graham, because clean books are why we are still standing. Once Moira's twenty-four thousand clears, verified funds hit one hundred eighty-two thousand, leaving forty-four thousand clean pounds to unlock Fiona Campbell's thirty-five thousand in thirteen days. Let Alistair Finch charter silver sleeper trains out of Euston for corporate sponsors, Harriet; we do not need corporate hospitality tables. Tessa and Robert Gallagher open our capped-donor Transatlantic Repertory Subscriber drive today capped strictly at two thousand five hundred pounds per person so zero donor ever buys a leash, while Simone, Naomi, and Rafael bury Ronald Weiss at St. Mark this Sunday night.\n\nTESSA\nCapped at two thousand five hundred pounds per subscriber, audited live by Graham's desk, launching at five PM across London, Edinburgh, and Manhattan! Let Finch keep his champagne sleeper car; ordinary theatergoers just bought forty-eight percent of the Royal Lyceum in three days!\n\nHANNAH\nWeek Seven Deputy logged clean: Ewan MacAllister starts milling Scottish Sitka spruce Monday morning the second Week Twenty-Seven buries Ronald Weiss in New York!"
    },
    {
      "beat_id": 172,
      "timestamp": "2027-06-06T21:35:00Z",
      "scene_title": "Ninety-Three Point Eight: Cross-Default Buried",
      "player_input": "Four days later on Sunday evening, June 6, at 5:35 PM EDT around St. Mark's sunlit walnut table right after Broadway's roaring Sunday matinee bows, sitting beside Simone, Naomi Delgado, Rafael, Martha Rosen, Claire, and Greg Okafor linked live to Royal Court's boardroom where Tessa Byrne, Daniel, Hannah Doyle, Callum Reid, Gareth Price, Sir Malcolm, and Graham Whitaker sit beside Barclays' live clearing screen, I watch Greg stamp Week Twenty-Seven at ninety-three-point-eight percent, two straight weeks cleanly above ninety-one percent with zero discount codes, permanently extinguishing Ronald Weiss's Cross-Default clawback and retiring our Fourteen-Day Cure Compact on open union minutes! As Graham Whitaker confirms Moira's twenty-four thousand cleared Friday, Martha wires three thousand five hundred Week Twenty-Seven surplus, and Tessa unveils twenty-two thousand five hundred pounds from one hundred nineteen capped subscribers pushing our verified total to two hundred eight thousand pounds with nine days left, I salute both oceans straight: \"Ninety-two-point-four last Sunday, ninety-three-point-eight tonight, zero discounts, zero demotions: stamp the Fourteen-Day Cross-Default Cure Compact fulfilled in full and retired permanently on open union minutes, Greg and Gareth! Ronald Weiss's forty-five-thousand-pound escrow stands ironclad through August twenty-ninth! Count Graham's exact black ink: one hundred fifty-eight thousand, plus Moira's twenty-four thousand cleared Friday, plus three thousand five hundred Week Twenty-Seven surplus, plus twenty-two thousand five hundred from ordinary capped subscribers equals two hundred eight thousand pounds verified conflict-free! Eighteen thousand clean pounds left in nine days to reach two hundred twenty-six thousand and unlock Dr. Fiona Campbell's thirty-five thousand. Hannah passes Week Eight Deputy cleanly to Rafael tomorrow morning; Simone, lock the Grove Street deadbolt tonight before I catch Monday's Heathrow flight back for the final eight-day sprint.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - EARLY EVENING\n\n5:35 PM EDT. Warm June light fills the mezzanine. Greg Okafor stamps Week Twenty-Seven's 93.8% sheet beside Julian, Simone, Naomi, Rafael, Martha, and Claire as Royal Court's boardroom watches live on screen.\n\nGREG\nCertified Week Twenty-Seven close at St. Mark: ninety-three-point-eight percent across full four-and-four co-lead parity, zero discount codes! Following Week Twenty-Six at ninety-two-point-four, both consecutive weeks above ninety-one-point-zero are verified! As of five-thirty-six PM, the Fourteen-Day Cross-Default Cure Compact is fulfilled in full and retired permanently from our union docket!\n\nMARTHA\nWeiss's banking counsel just signed permanent release of his Cross-Default clawback! Plus three thousand five hundred pounds in Week Twenty-Seven Broadway surplus wires straight to Barclays tomorrow morning!\n\nOn Royal Court's screen, Graham Whitaker taps Barclays' live ledger with one rare, dry nod of approval.\n\nWHITAKER (ON SCREEN)\nBarclays certifies Moira MacLeod's twenty-four thousand pounds cleared Friday afternoon, plus twenty-two thousand five hundred pounds across one hundred nineteen capped subscribers under two thousand five hundred pounds each! Add Martha's three thousand five hundred surplus tomorrow morning and verified conflict-free funds stand at two hundred eight thousand pounds! Eighteen thousand clean pounds short of two hundred twenty-six thousand with nine days remaining.\n\nJULIAN\nNinety-two-point-four last Sunday, ninety-three-point-eight tonight, zero discounts, zero demotions: stamp the Fourteen-Day Cross-Default Cure Compact fulfilled in full and retired permanently on open union minutes, Greg and Gareth! Ronald Weiss's forty-five-thousand-pound escrow stands ironclad through August twenty-ninth! Count Graham's exact black ink: one hundred fifty-eight thousand, plus Moira's twenty-four thousand cleared Friday, plus three thousand five hundred Week Twenty-Seven surplus, plus twenty-two thousand five hundred from ordinary capped subscribers equals two hundred eight thousand pounds verified conflict-free! Eighteen thousand clean pounds left in nine days to reach two hundred twenty-six thousand and unlock Dr. Fiona Campbell's thirty-five thousand. Hannah passes Week Eight Deputy cleanly to Rafael tomorrow morning; Simone, lock the Grove Street deadbolt tonight before I catch Monday's Heathrow flight back for the final eight-day sprint.\n\nHANNAH (ON SCREEN)\nWeek Seven Deputy closed clean, Rafael! Your gavel Monday morning; Ewan MacAllister cuts Sitka spruce in Leith at eight AM sharp!\n\nRAFAEL\nGavel accepted, Hannah! One hundred nineteen strangers beat Alistair Finch's sleeper train, and ninety-three-point-eight just buried Ronald Weiss. Eighteen thousand left, everybody; we finish Week Twenty-Eight past ninety-four!\n\nSIMONE\nDeadbolt waits on Grove Street tonight, Julian. Eight days left; tonight we breathe."
    },
    {
      "beat_id": 173,
      "timestamp": "2027-06-07T02:10:00Z",
      "scene_title": "Eight Days Left Under the Amber Lamp",
      "player_input": "Four and a half hours later on Sunday night, June 6, at 10:10 PM EDT inside Simone's quiet fourth-floor Grove Street walk-up with my canvas bag packed neatly by the radiator for tomorrow's Heathrow flight back to London and Scotland, I power my phone completely off inside my coat pocket, place her Beat Sixty-Four spare brass key beside one low amber lamp on the wooden sill, and step into the warm West Village dusk where Simone waits by the open window in a soft ivory linen slip dress with her hair pinned lightly off her neck. Leaving Ronald Weiss's retired Cross-Default and our final eighteen thousand pounds cleanly outside the deadbolt under our Offstage Parity Rule, I meet her luminous dark eyes unadorned: \"Phone dark in my coat, Beat Sixty-Four's spare key on your sill, and zero June fifteenth ledgers allowed inside this door until seven-thirty tomorrow morning. Watching you, Naomi, and Rafael bury Ronald Weiss at ninety-three-point-eight tonight without one shortcut or one non-compete cage reminded me how rare it is to stand beside people who actually chose the room freely. Eight days left across an ocean starts at dawn; right now step away from that window and let me hold you all night, Simone.\"",
      "clean_script": "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT\n\n10:10 PM EDT. Warm June breeze stirs sheer curtains above quiet brick. One amber lamp glows beside Simone's brass key on the sill and Julian's packed bag by the radiator. Simone turns from the window in a soft ivory linen slip dress.\n\nJULIAN\nPhone dark in my coat, Beat Sixty-Four's spare key on your sill, and zero June fifteenth ledgers allowed inside this door until seven-thirty tomorrow morning. Watching you, Naomi, and Rafael bury Ronald Weiss at ninety-three-point-eight tonight without one shortcut or one non-compete cage reminded me how rare it is to stand beside people who actually chose the room freely. Eight days left across an ocean starts at dawn; right now step away from that window and let me hold you all night, Simone.\n\nSimone smiles warmly, crossing the dim floorboards straight into his arms as her fingers slide lightly behind his neck.\n\nSIMONE\nNinety-three-point-eight, one hundred nineteen ordinary subscribers beating a chartered sleeper train, and you still remembered to switch your phone dark before touching my doorframe. Look at what happens when nobody owns anybody in the room, Julian: everybody stays because they want to. Right now leave Heathrow and eighteen thousand pounds on the landing until sunrise.\n\nShe lifts her mouth unhurriedly to his, lips parting warm beneath his deep, steady kiss as Julian's palms glide down the smooth linen along her back and waist.\n\nSIMONE\nStay slow right here. Let me feel your hands warm on me and your breath quiet against my skin before another plane takes you east.\n\nHis lips trace gently from the corner of her mouth along her heated jawline to the soft hollow beneath her ear and across her smooth collarbone. Her fingertips slip open his dark cotton collar, gliding warm across his chest as unhurried breath mingles close in the amber hush.\n\nSIMONE\nRight there, Julian. Keep your mouth warm on my throat and forget every clock in London until morning wakes up. Come to bed with me.\n\nWarm palms ease the soft ivory strap lightly off her shoulder, warm skin meeting heated skin without rush as she kisses him deep once more beside the wooden doorway and clicks the amber lamp dark.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 174,
      "timestamp": "2027-06-07T11:30:00Z",
      "scene_title": "Dawn Before Heathrow: Finch's Municipal Shot",
      "player_input": "Cutting nine hours and twenty minutes past the fade-to-black into crisp Monday dawn, June 7, at 7:30 AM EDT inside Simone's sunlit Grove Street kitchen beside two mugs of black coffee and my zipped Heathrow bag, I power my phone back on straight into Peter Halvorsen's prophesied blow: Tessa Byrne, Ewan MacAllister, and Kenneth Hargrave break in live on speaker reporting that Alistair Finch's August fourth West End Critics Gala just convinced both tentative Scottish corporate matched-funders to freeze their fourteen thousand pounds pending 'competitive clarity,' while Edinburgh City Council served a wholly lawful municipal rigging-inspection order on Clydebank's non-Lothian delivery route locking Ewan's twenty-one-thousand-pound timber budget tight so we cannot cut one extra penny off two hundred sixty-one thousand. Keeping my voice dead level beside Simone's clear eyes without cursing Finch or breaching our Four-Block Non-Sabotage rule, I answer all three voices straight: \"Peter Halvorsen warned us over Lothian Road coffee that Alistair never stops at freight, and credit to Finch: not one illegal statute touched, just two frozen Scottish matches totaling fourteen thousand pounds and a municipal rigging order locking our two-hundred-sixty-one-thousand ceiling solid. Hear the hard math cleanly: two hundred eight thousand verified, eighteen thousand left to hit two hundred twenty-six thousand and release Fiona Campbell's thirty-five thousand in eight days. Zero dirty tricks against King's Theatre, zero cutting Ewan's union BECTU crew by one penny. Rafael, Simone, and Naomi carry Week Twenty-Eight at St. Mark to squeeze every last dollar of audited surplus by Sunday night; I board tonight's Heathrow jet to stand beside Tessa, Graham Whitaker, and Ewan all week, and Kenneth, if your Lincoln's Inn clerk finds anything lawful inside your uncle's 1972 Edinburgh charter, ring me in Chelsea.\"",
      "clean_script": "INT. SIMONE'S GROVE STREET WALK-UP - KITCHEN - MORNING\n\nFADE IN.\n\n7:30 AM EDT. Pale June sunlight hits two steaming mugs and Julian's zipped Heathrow bag. Simone leans steady against the oak counter in a slate linen shirt as Tessa Byrne, Ewan MacAllister, and Kenneth Hargrave crackle urgent on speaker.\n\nTESSA (V.O.)\nHalvorsen's warning just hit Sloane Square, Julian! Both Scottish corporate matched-funders who promised fourteen thousand pounds by June fourteenth froze their pledges twenty minutes ago, citing 'competitive uncertainty' after dining at Alistair Finch's Balmoral table for his August fourth sleeper-train gala!\n\nEWAN (V.O.)\nAnd it gets sharper in Edinburgh, Julian: someone nudged City Council compliance over our non-Lothian freight route. They slapped a mandatory municipal rigging-inspection order onto our Clydebank deck. Totally legal, zero delay to my spruce milling, yet it locks our twenty-one-thousand-pound union build tight so you cannot shave one penny off two hundred sixty-one thousand!\n\nKENNETH (V.O.)\nI verified every signature with my clerk at eleven AM, Julian; Alistair broke zero laws this time. Still, I am not sitting idle in Chelsea. My Lincoln's Inn clerk is pulling every archive box from my uncle Martin's 1972 Edinburgh Festival Charter this week to see whether an unexercised public trust clause still survives on the books.\n\nJULIAN\nPeter Halvorsen warned us over Lothian Road coffee that Alistair never stops at freight, and credit to Finch: not one illegal statute touched, just two frozen Scottish matches totaling fourteen thousand pounds and a municipal rigging order locking our two-hundred-sixty-one-thousand ceiling solid. Hear the hard math cleanly: two hundred eight thousand verified, eighteen thousand left to hit two hundred twenty-six thousand and release Fiona Campbell's thirty-five thousand in eight days. Zero dirty tricks against King's Theatre, zero cutting Ewan's union BECTU crew by one penny. Rafael, Simone, and Naomi carry Week Twenty-Eight at St. Mark to squeeze every last dollar of audited surplus by Sunday night; I board tonight's Heathrow jet to stand beside Tessa, Graham Whitaker, and Ewan all week, and Kenneth, if your Lincoln's Inn clerk finds anything lawful inside your uncle's 1972 Edinburgh charter, ring me in Chelsea.\n\nSimone pours hot coffee neatly into Julian's travel tumbler, her voice crisp, warm, and unshakeable.\n\nSIMONE\nEight days, eighteen thousand clean pounds, and Rafael holds the Week Eight gavel on Forty-Fourth Street starting at noon. Catch tonight's plane, Julian; Broadway will hand you every extra pound we can earn by Sunday night.\n\nTESSA (V.O.)\nSee you in Sloane Square tomorrow morning, Julian. Pray Week Twenty-Eight hits ninety-four percent, because Fiona Campbell will not bend one statutory penny on June fifteenth."
    },
    {
      "beat_id": 175,
      "timestamp": "2027-06-13T21:40:00Z",
      "scene_title": "Ninety-Four Point Six and Fourteen Thousand Short",
      "player_input": "Six days later on Sunday night, June 13, at 10:40 PM BST inside Royal Court's grimly lit oak boardroom forty-two hours before Tuesday's June fifteenth five o'clock wall, sitting beside Tessa Byrne, Daniel, Hannah Doyle, Callum Reid, Gareth Price, Sir Malcolm Aldridge, Graham Whitaker, and Ewan MacAllister linked live to St. Mark's mezzanine, Edinburgh, South Bank, and Dr. Fiona Campbell, I absorb the cruelest arithmetic of the entire year: Week Eight Deputy Rafael, Simone, and Naomi just smashed Week Twenty-Eight at ninety-four-point-six percent clearing four thousand final Broadway surplus pounds to lift Barclays to two hundred twelve thousand, YET with Alistair Finch's gala keeping those two Scottish corporate matches frozen and zero remaining subscriber wells left dry, we sit exactly fourteen thousand pounds short of two hundred twenty-six thousand. When Dr. Fiona Campbell states flatly that charity statute locks her thirty-five-thousand-pound second tranche at one penny under two hundred twenty-six thousand and Daniel explodes across the oak swearing at Graham Whitaker because seventy-five thousand pounds of our own recoupment sit locked in this exact building until September fifteenth, I keep both palms flat on the table and refuse to break charity law or turn on Whitaker: \"Sit down, Daniel, and stop swearing at Graham Whitaker; you and I drafted the September fifteenth lock-up ourselves so Royal Court's charity indemnity would hold, and raiding charity reserves tonight hands Alistair Finch a Charity Commission kill-shot tomorrow morning. Hear the naked verdict cleanly across all four cities: ninety-four-point-six percent on Broadway gave us everything it owned, lifting verified conflict-free funds to two hundred twelve thousand pounds. Forty-two hours left, exactly fourteen thousand pounds short of two hundred twenty-six thousand, which keeps Dr. Fiona Campbell's thirty-five thousand locked AND drops Harriet's sixty thousand and the Royal Lyceum off the cliff at five PM Tuesday. Nobody sleeps cheap tomorrow: Tessa, open every final clean UK grant ledger at eight AM; Martha, check every last Broadway receivable; and tomorrow night at ten o'clock on Royal Court's bare boards we look at whatever real cash sits on the table.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - NIGHT\n\n10:40 PM BST / 5:40 PM EDT. Harsh desk lamps cut across Barclays' ledger reading £212,000.00 VERIFIED. Julian, Tessa, Daniel, Hannah, Callum, Gareth, Sir Malcolm, Graham Whitaker, and Ewan face St. Mark, Moira MacLeod, Harriet Benton, and Dr. Fiona Campbell live on screen.\n\nMARTHA (ON SCREEN)\nWeek Twenty-Eight certified at ninety-four-point-six percent under Deputy Rafael, zero discounts, clearing four thousand final Broadway surplus pounds straight into Barclays! That puts verified conflict-free funds at two hundred twelve thousand pounds, Tessa, and our subscriber desk hit zero new pledges all weekend!\n\nFIONA (ON SCREEN)\nTwo hundred twelve thousand verified against two hundred twenty-six thousand required under our signed Clydebank Accord. I wish I could bend charity statute for four hundred fifty good people, Julian, yet Caledonian Arts Trust cannot release thirty-five thousand pounds one single penny short of two hundred twenty-six thousand at five PM Tuesday.\n\nDaniel shoves his wooden chair back with a sharp crack, stabbing one finger straight across the oak at Graham Whitaker.\n\nDANIEL\nFourteen thousand bloody pounds?! Are you listening to this, Graham?! Seventy-five thousand pounds of my advance and Julian's savings are sitting right inside your charity vault locked until September fifteenth, and we are about to lose Edinburgh, National Theatre's sixty thousand, and six months of work over fourteen thousand pounds because Alistair Finch bought two dinners at the Balmoral?! Release fourteen thousand of our own money tomorrow morning!\n\nWHITAKER\nIf I release fourteen thousand of subordinated reserve early, Royal Court's touring indemnity voids automatically under Charity Commission law, Daniel! You wrote that exact clause yourself!\n\nJULIAN\nSit down, Daniel, and stop swearing at Graham Whitaker; you and I drafted the September fifteenth lock-up ourselves so Royal Court's charity indemnity would hold, and raiding charity reserves tonight hands Alistair Finch a Charity Commission kill-shot tomorrow morning. Hear the naked verdict cleanly across all four cities: ninety-four-point-six percent on Broadway gave us everything it owned, lifting verified conflict-free funds to two hundred twelve thousand pounds. Forty-two hours left, exactly fourteen thousand pounds short of two hundred twenty-six thousand, which keeps Dr. Fiona Campbell's thirty-five thousand locked AND drops Harriet's sixty thousand and the Royal Lyceum off the cliff at five PM Tuesday. Nobody sleeps cheap tomorrow: Tessa, open every final clean UK grant ledger at eight AM; Martha, check every last Broadway receivable; and tomorrow night at ten o'clock on Royal Court's bare boards we look at whatever real cash sits on the table.\n\nHARRIET (ON SCREEN)\nForty-two hours, Julian. If fourteen thousand clean pounds do not clear by Tuesday five PM, National Theatre's sixty thousand lapses by board mandate. I am sorry.\n\nTESSA\nEight AM sharp tomorrow, everybody. Fourteen thousand pounds between us and August."
    },
    {
      "beat_id": 176,
      "timestamp": "2027-06-14T21:00:00Z",
      "scene_title": "Nineteen Hours to Five O'Clock",
      "player_input": "Twenty-three hours later on Monday night, June 14, at 10:00 PM BST, nineteen hours before Tuesday's immovable June fifteenth five o'clock cutoff, standing on Royal Court's stripped Beat One-Fourteen raw wooden boards beneath one warm work-lamp beside Hannah Doyle, Callum Reid's sideways chair, Daniel, Gareth Price, and Ewan MacAllister while Simone, Naomi Delgado, Rafael, Martha Rosen, Claire, and Greg Okafor listen live on speaker from St. Mark's stage after every last UK and Broadway grant well came back dry at two hundred twelve thousand pounds, two irreversible doors slam onto our probate table at the exact same minute. First, Tessa Byrne sets down Alistair Finch's nine-forty-five PM couriered offer: fourteen thousand pounds wired cleanly by Tuesday noon in exchange for co-producer billing on our Royal Lyceum twin-bill and commercial first refusal on Daniel's next play. Seconds later, Kenneth Hargrave walks quietly through the unlocked stage door laying a stamped Lincoln's Inn deed beside Beat One-Twenty-Four's corner-signed notebook: sixteen thousand pounds from his uncle Martin's dormant 1972 Edinburgh Educational Matinee Public Trust, strictly contingent on all five leads and me running one live, unedited bare-stage student craft workshop before Tuesday three PM AND inviting Peter Halvorsen's King's Theatre apprentices straight into the room under open Equity minutes. Setting my hand flat beside Finch's cream envelope without touching it, I meet both oceans straight with nineteen hours left to live: \"Nineteen hours to June fifteenth five o'clock, two hundred twelve thousand verified, fourteen thousand short of unlocking Fiona Campbell's thirty-five thousand and saving Harriet's sixty thousand. Look at the two doors standing open on our raw timber tonight: Door One is Alistair Finch's velvet fourteen-thousand-pound collar, totally legal, buying co-producer billing on our Lyceum and a leash on Daniel's next play, which requires unanimous Ensemble and Guild ratification under our Charter. Door Two is Kenneth Hargrave's sixteen-thousand-pound 1972 public trust stipend, clearing us two thousand pounds to the good ONLY if all five leads across both oceans run an unedited bare-stage craft open-house before Tuesday three PM AND invite Peter Halvorsen's King's Theatre apprentices inside our rehearsal room in plain daylight before Barclays closes. Zero shortcuts, zero cages: vote in daylight across both stages right now before midnight, because tomorrow at five PM decides whether Scotland lives.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - NIGHT\n\n10:00 PM BST / 5:00 PM EDT. One warm work-lamp illuminates Tessa's stripped bare boards, Callum's sideways chair, and Beat 124's stitched notebook. Julian, Hannah, Callum, Daniel, Gareth, and Ewan face St. Mark's full company on speaker as Tessa sets down a cream Mayfair courier envelope.\n\nTESSA\nEvery last grant desk closed at six PM, everybody: we stand dead on two hundred twelve thousand pounds, fourteen thousand short with nineteen hours left. Then fifteen minutes ago Alistair Finch's City solicitor couriered this wholly legal 'Joint Edinburgh Co-Presentation Offer': fourteen thousand pounds wired cleanly by Tuesday noon in exchange for co-producer billing on our Royal Lyceum twin-bill AND first commercial refusal on Daniel's next play!\n\nThe unlocked stage door swings quietly open. Kenneth Hargrave walks calmly onto the raw timber carrying a red-ribboned Lincoln's Inn deed.\n\nKENNETH\nBefore anyone touches Alistair's stationery, Tessa and Julian, read what Lincoln's Inn Trust counsel certified at eight-thirty tonight. Clause Twelve of my uncle Martin's 1972 Edinburgh Festival Charter holds an unexercised sixteen-thousand-pound Scottish Educational Matinee Public-Trust Stipend, wholly conflict-free and outside Alistair's October commercial license. One iron statutory condition attached before Trust bankers wire at three-thirty PM Tuesday: your full five-lead ensemble and director must mount one unedited live bare-stage student craft workshop before Tuesday three PM, AND invite Peter Halvorsen's King's Theatre apprentices straight into the stalls under open Equity minutes!\n\nJULIAN\nNineteen hours to June fifteenth five o'clock, two hundred twelve thousand verified, fourteen thousand short of unlocking Fiona Campbell's thirty-five thousand and saving Harriet's sixty thousand. Look at the two doors standing open on our raw timber tonight: Door One is Alistair Finch's velvet fourteen-thousand-pound collar, totally legal, buying co-producer billing on our Lyceum and a leash on Daniel's next play, which requires unanimous Ensemble and Guild ratification under our Charter. Door Two is Kenneth Hargrave's sixteen-thousand-pound 1972 public trust stipend, clearing us two thousand pounds to the good ONLY if all five leads across both oceans run an unedited bare-stage craft open-house before Tuesday three PM AND invite Peter Halvorsen's King's Theatre apprentices inside our rehearsal room in plain daylight before Barclays closes. Zero shortcuts, zero cages: vote in daylight across both stages right now before midnight, because tomorrow at five PM decides whether Scotland lives.\n\nHANNAH\nOpen our bare boards wide to Peter Halvorsen's own apprentices tomorrow at noon and watch Alistair Finch choke on sixteen thousand pounds of Martin Hargrave's own 1972 ink? My vote is yes before you finish speaking.\n\nSIMONE (V.O.)\nFive leads, two oceans, nineteen hours to five o'clock, and zero velvet collars! Send Peter Halvorsen's apprentices our open link tonight, Julian; tomorrow morning we earn Scotland in broad daylight!\n\nFADE OUT."
    }
  ]
}
```

---

## 3. Season 3 Finale Launchpad Brief (Chunk 14: Beats 177-192 — *June Fifteenth Clearing & The Four-Block Edinburgh Climax*)

### Season 3 Act III Settled Ledger (Beats 161-176 — Closed & Irreversible)
1. **Open Adult Career Honesty Without Cages (Beats 161-165):** Refusing Beat 63-style non-competes, Julian invoked Rafael's Beat 6 $400 checking truth and gave him 72 full hours with Greg Okafor. **Claire** crisply declined Halvorsen's contingent August email on Equity record (Beat 161). Week 5 Deputy **Simone** and **Naomi Delgado** built an **August 25 Edinburgh-to-Chicago handoff** right on Beat 1's white spike tape so Naomi plays 4 full Lyceum weeks AND directs Chicago September 1 (Beat 162). On Wednesday's open Equity call with **Peter Halvorsen** (Beat 163), Rafael exposed Alistair Finch's **Schedule Six** (Beat 39-style unilateral October billing reorder + 9-month exclusivity blackout); Martha & Tessa established a **40% equal-share Edinburgh Touring Profit-Share Pool** across all five leads and stage management with zero side-bribes, and Rafael declined King's Theatre cleanly at 11:52 PM in open daylight (Beat 165).
2. **Broadway 89.6% Cross-Default Collision & Complete Cure Lifecycle (`trg_weiss_fourteen_day_broadway_cure` -> `expired`, Beats 166-172):** When Halvorsen's press blitz dropped St. Mark Week 25 to **89.6%** (Beat 166), Clause Four Week 1 fired AND Ronald Weiss served a **Cross-Default Clawback Notice on £45,000** while Julian's £35K stayed locked until Sept 15. Julian planted **`trg_weiss_fourteen_day_broadway_cure`** (14 days, Weeks 26-27 `>=91.0%` zero discounts). Rotating smoothly through Week 6 Deputy Naomi, Week 7 Deputy Hannah, and Week 8 Deputy Rafael, St. Mark smashed **92.4%** (Week 26, Beat 170 -> Clause Four reset, `+£3,500`), **93.8%** (Week 27, Beat 172 -> **`trg_weiss_fourteen_day_broadway_cure` EXPIRED EXPLICITLY**, Weiss's £45K locked permanently, `+£3,500`), and **94.6%** (Week 28, Beat 175 -> `+£4,000`).
3. **Clydebank Scottish Spruce Accord & Beat 45 Silver Pen Duel (`trg_clydebank_scottish_timber_escrow_pact`, Beats 167-169):** Veteran Clydeside union master carpenter **Ewan MacAllister (54)** (Clydebank Scenic & Rigging Co-Op) milled Daniel's deck locally in Sitka spruce with brass bushings and 6 Scottish BECTU riggers for **£21,000**, cutting **£7,000** off Finch's £28K Lothian Stage Freight shock (revising June 15's total from £268K to **£261,000**) and satisfying Dr. Fiona Campbell's Scottish-crew rider. Fiona signed **`trg_clydebank_scottish_timber_escrow_pact`** locking her **£35,000** Second Tranche for simultaneous release ONLY when Barclays clears **£226,000** before June 15 5 PM BST + a strict **Four-Block Daylight Non-Sabotage** rule. On Lothian Road beside Hannah Doyle (Beat 169), Peter Halvorsen laid his Beat 45 **silver pen** flat unclicked and delivered an honest sporting warning about Finch's June gala and city-rigging squeeze.
4. **Exact Pound-for-Pound Ledger & 19-Hour Act III Cliffhanger (Beats 171-176):**
   - **Verified Funds at Beat 176:** `£154,500` (May 15 locked base) + `£3,500` (Week 26) + `£24,000` (Royal Lyceum 48% 72-hour public advance) + `£3,500` (Week 27) + `£22,500` (119 capped-donor `<=£2,500` Transatlantic Repertory Subscribers) + `£4,000` (Week 28 94.6%) = **`£212,000` verified conflict-free!**
   - **The Exact £14,000 Trap:** Alistair Finch's wholly legal August 4 Euston Sleeper Train Gala froze `£14,000` in expected Scottish corporate matches while Edinburgh City Council's rigging-inspection order locked Ewan's £21K budget solid (Beat 174), stranding Barclays **exactly £14,000 short of £226,000** (gating Fiona's `£35,000` + Harriet's `£60,000` + Royal Lyceum!) while Julian's £35K & Daniel's £40K stay legally untouchable until Sept 15 (Beat 175).
   - **Beat 176 (Mon June 14, 10:00 PM BST — 19 Hours to June 15 5:00 PM BST):** Alistair Finch's couriered **£14,000 Joint Edinburgh Co-Presentation Offer** (Lyceum co-producer billing + first refusal on Daniel's next play) collides head-on with **Kenneth Hargrave's** Lincoln's Inn certified **£16,000 1972 Edinburgh Educational Matinee Public-Trust Stipend** — strictly contingent on Julian and all five leads running **one unedited live bare-stage student craft workshop before Tuesday 3:00 PM** AND **inviting Peter Halvorsen's King's Theatre apprentices straight into the stalls under open Equity minutes** (and off-screen, Halvorsen decides to escort his apprentices into Sloane Square Row Six himself!).

### Active Triggers Entering Chunk 14 (All 7 Live & Colliding)
1. **`trg_offstage_parity_vow`** (`active` — Julian & Simone): Unarmored Grove Street parity carrying into June 15 clearing and August Edinburgh.
2. **`trg_transatlantic_coop_guild_charter`** (`active` / `firing` — St. Mark strong at 94.6%; Finch's £14K Co-Presentation Offer explicitly tests the Charter's unanimous anti-buyout clause).
3. **`trg_edinburgh_national_repertoire_crucible`** (`active` / `firing` — **19 hours** to June 15 5:00 PM BST; clearing £16K Trust Stipend -> £228K + £35K Fiona = £263K vs £261K unlocks August 4-29 Edinburgh!).
4. **`trg_five_lead_deputy_rotation_compact`** (`active` / `firing` — All five leads unite live across London/NYC for Tuesday noon's unedited student & apprentice workshop; Callum/Simone/Naomi/Hannah/Rafael rotate into August Edinburgh with Naomi's Aug 25 Chicago bridge!).
5. **`trg_september_lockup_reciprocity_deed`** (`active` — Julian's £35K & Daniel's £40K locked cleanly through September 15, 2027).
6. **`trg_june_15_dual_stage_solvency_covenant`** (`active` / `firing` — Final 19 hours of the 30-day sprint; ready to certify & retire on June 15 5:00 PM BST!).
7. **`trg_clydebank_scottish_timber_escrow_pact`** (`active` / `firing` — £212K verified vs £226K simultaneous-release trigger for Fiona's £35K; inviting Halvorsen's apprentices fulfills the Four-Block Daylight Accord in its purest form!).
