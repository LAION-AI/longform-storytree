# Subagent Rollout Handoff Pack — Chunk 17

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `225` → Beat `240` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-10-14T17:15:00Z` (Thursday, Oct 14, 2027 — 05:15 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_17_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `18`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 224)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 225,
  "current_clock_iso": "2027-10-14T17:15:00Z",
  "current_day_label": "Thursday, Oct 14, 2027 — 05:15 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_offstage_parity_vow",
      "name": "The Offstage Parity Rule",
      "status": "active",
      "targets": [
        "npc_simone",
        "pc_julian"
      ],
      "alert": "TIMER_DUE (44.0h >= 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "unguarded_chelsea_evening_total_adult_parity_before_dawn_reckoning",
      "collision_warnings": [
        "npc_simone: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "pc_julian: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge"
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
      "intensity_driver": "week_40_89_8pct_clause_four_automatic_fee_freeze_active_entering_winter",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "npc_martha: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_broadway_clause_four_winter_bridge",
        "npc_tessa: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge",
        "npc_daniel: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "npc_gareth: collides with trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "npc_greg: collides with trg_live_capture_broadcast_rights_dilemma, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge"
      ]
    },
    {
      "trigger_id": "trg_south_bank_autumn_repertory_transfer",
      "name": "The National Theatre South Bank Autumn Repertory Transfer",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_daniel",
        "npc_tessa",
        "npc_martha",
        "npc_harriet",
        "npc_alistair",
        "npc_halvorsen"
      ],
      "alert": "TIMER_TICKING (0.0h / 1080.0h)",
      "condition": "Commits the Co-Op to mount Winter Quarters and The Glass Porch in repertory at National Theatre South Bank's Lyttelton stage October-December 2027 directly across the Thames from Alistair Finch & Peter Halvorsen's October Duke of York's Hargrave opening; requires the quartet (Simone, Rafael, Hannah, Callum) to openly audition and ratify Naomi Delgado's peer co-lead successor under Equity minutes with zero commercial star-hierarchy override while St. Mark holds >=90.0% capacity.",
      "exceptions": [
        "Unanimous quartet and dual-board scheduling amendment signed in daylight"
      ],
      "hard_invariants": [
        "Forbids bypassing ensemble peer-ratification to plug a celebrity film name into Naomi Delgado's vacated seat to beat Alistair Finch across the Thames"
      ],
      "intensity_driver": "opening_night_oct_14_lyttelton_93_8pct_vs_94_0pct_mandate_opposite_duke_of_yorks_95_2pct",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "npc_simone: collides with trg_offstage_parity_vow, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "npc_rafael: collides with trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact",
        "npc_hannah: collides with trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact",
        "npc_callum: collides with trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_broadway_clause_four_winter_bridge",
        "npc_harriet: collides with trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge",
        "npc_alistair: collides with trg_cross_thames_clean_glass_union_front",
        "npc_halvorsen: collides with trg_cross_thames_clean_glass_union_front"
      ]
    },
    {
      "trigger_id": "trg_live_capture_broadcast_rights_dilemma",
      "name": "The Four-Hundred-Fifty-Thousand Live-Capture & Streaming Rights Dilemma",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_daniel",
        "npc_claire",
        "npc_martha",
        "npc_tessa",
        "npc_harriet",
        "npc_gareth",
        "npc_greg"
      ],
      "alert": "TIMER_TICKING (0.0h / 1080.0h)",
      "condition": "Governs Thames Broadcast & Nordic Art-House Consortium's £450,000 offer to film three live South Bank performances for global theatrical live-capture and streaming release: enforces a strict 45-day unanimous ratification clock across all four leads, Daniel (Dramatists Guild silence copyright), Claire, Martha, Tessa, and both Equity unions, mandating zero editorial cuts, zero camera intrusion on live stalls sightlines, and equal global residual splits across cast and stage management.",
      "exceptions": [
        "Single-veto walkaway by playwright or any lead actor if live intimacy is compromised"
      ],
      "hard_invariants": [
        "Forbids majority-voting away live-room unrecorded intimacy or selling commercial cut-control over Daniel's registered stage pauses in exchange for five-year endowment cash"
      ],
      "intensity_driver": "nordic_280k_clean_glass_vs_thames_450k_flat_buyout_28h_to_tue_5pm",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "npc_simone: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "npc_rafael: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact",
        "npc_hannah: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact",
        "npc_callum: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "npc_claire: collides with trg_five_seat_repertory_equal_cast_pact",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_broadway_clause_four_winter_bridge",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge",
        "npc_harriet: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge"
      ]
    },
    {
      "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
      "name": "The Five-Seat South Bank Rotating Repertory & Peer-Ratification Compact",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_imogen",
        "npc_simone",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_claire",
        "npc_tessa",
        "npc_harriet",
        "npc_gareth"
      ],
      "alert": "TIMER_TICKING (0.0h / 240.0h)",
      "condition": "Ratifies Imogen Adeyemi as full equal fifth co-lead matching Beat 190's 40% equal profit-share parity with zero probation tier; enforces a 10-day director-free peer integration window (Sep 23 - Oct 3) on Ewan's Sitka spruce; and grants Imogen an immediate equal fifth actor vote and single-veto right on trg_live_capture_broadcast_rights_dilemma.",
      "exceptions": [
        "Certified Equity UK medical substitution",
        "Joint transatlantic emergency bridge if St. Mark dips below 90.5%"
      ],
      "hard_invariants": [
        "Forbids treating Naomi's successor as a junior understudy, revoking her equal broadcast residual vote, or overriding peer casting with a celebrity TV name"
      ],
      "intensity_driver": "day_10_peer_integration_completed_cleanly_equal_vote_active",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "npc_imogen: collides with trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "npc_simone: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "npc_rafael: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma",
        "npc_hannah: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma",
        "npc_callum: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma",
        "npc_claire: collides with trg_live_capture_broadcast_rights_dilemma",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_broadway_clause_four_winter_bridge",
        "npc_harriet: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_broadway_clause_four_winter_bridge",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge"
      ]
    },
    {
      "trigger_id": "trg_cross_thames_clean_glass_union_front",
      "name": "The Cross-Thames Clean-Glass Perpetual Residual Front",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_halvorsen",
        "npc_nadia_patel",
        "npc_priya",
        "npc_gareth",
        "npc_greg",
        "npc_daniel",
        "npc_simone",
        "npc_imogen",
        "npc_clive",
        "npc_ewan",
        "npc_alistair"
      ],
      "alert": "TIMER_TICKING (0.0h / 216.0h)",
      "condition": "Unites National Theatre South Bank and Duke of York's Covent Garden under Equity UK/US Clean-Glass standards: zero flat buyouts, physical brass focus-lock pins machined by Ewan MacAllister under <=18.0 dB wool baffles, Daniel's three-week unrecorded Opening Night live-first rule, full perpetual equal-pool residuals, and an automatic two-house Equity broadcast equipment refusal if Alistair Finch or Thames Broadcast attempts unauthorized filming.",
      "exceptions": [
        "Unanimous open-minutes written amendment across both companies, Dramatists Guild, and Equity UK/US",
        "Certified theatre structural emergency"
      ],
      "hard_invariants": [
        "Forbids trading perpetual global streaming residuals or Opening Night live unrecorded intimacy for emergency commercial bridge cash"
      ],
      "intensity_driver": "thames_broadcast_high_court_antitrust_writ_served_73_minutes_before_oct_14_curtain",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge",
        "npc_halvorsen: collides with trg_south_bank_autumn_repertory_transfer",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_broadway_clause_four_winter_bridge",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_broadway_clause_four_winter_bridge",
        "npc_simone: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge",
        "npc_clive: collides with trg_broadway_clause_four_winter_bridge",
        "npc_alistair: collides with trg_south_bank_autumn_repertory_transfer"
      ]
    },
    {
      "trigger_id": "trg_broadway_clause_four_winter_bridge",
      "name": "The St. Mark Winter Solvency & Resident Bridge Compact",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_martha",
        "npc_greg",
        "npc_gareth",
        "npc_tessa",
        "npc_harriet",
        "npc_daniel",
        "npc_simone",
        "npc_imogen",
        "npc_clive"
      ],
      "alert": "TIMER_TICKING (0.0h / 720.0h)",
      "condition": "Governs St. Mark Broadway's 30-day winter survival past Martha's Nov 15 closing notice after Week 39 (89.7%) and Week 40 (89.8%) fired Clause Four's automatic zero-fee freeze: bars fee waivers, flash discounts, and billionaire buyouts; keeps St. Mark open strictly contingent on (1) Lyttelton clearing NT Finance's 94.0% Opening-Week floor, (2) a verified Clean-Glass execution deposit clearing Barclays before Oct 14 without violating Daniel's three-week unrecorded live-first rule, and (3) St. Mark holding >=88.5% floor while rebuilding two consecutive >=90.0% weeks to thaw Clause Four.",
      "exceptions": [
        "Certified municipal transit or venue force majeure",
        "Unanimous Ensemble, Playwright, and Dual-Union solvency amendment"
      ],
      "hard_invariants": [
        "Forbids waiving Julian's or Martha's Clause Four fee freeze, cutting resident Broadway wages, or trading perpetual streaming residuals for winter bridge cash"
      ],
      "intensity_driver": "90k_nordic_deposit_cleared_barclays_condition_two_satisfied_clause_four_still_frozen",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_cross_thames_clean_glass_union_front",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact",
        "npc_harriet: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_cross_thames_clean_glass_union_front",
        "npc_simone: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front",
        "npc_clive: collides with trg_cross_thames_clean_glass_union_front"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_lyttelton_stage",
        "emotional": "serene_hands_off_pre_curtain_trust -> razor_season_4_act_2_cliffhanger_command",
        "producer_patience": "thin",
        "knowledge_gained": "Realized Martha Rosen's audited Week 8 Broadway surplus plus subordinated author/director advances and Robert Gallagher's patron backing can close Royal Court's £190K gap",
        "financial_state": "35k_personal_savings_returned_clean_but_broadway_director_fees_refrozen_to_zero_under_clause_four_week_40"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_southwark_flat",
        "age": 28,
        "role": "lead_actress",
        "emotional": "lucid_morning_steadiness -> radiant_unarmored_closeness",
        "artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "shared_pre_opening_adult_parity_under_southwark_roof",
        "knowledge_gained": "Heard Thames Broadcast's halfway residual concession and framed the lens directly against Beat 12 and Beat 90's Entry 02-B",
        "physiological": "healthy -> acute_winter_vocal_fatigue",
        "cognitive_beliefs": "Realized a physically locked wide 35mm single-perspective frame preserves whole-room honesty without stealing an actor's face"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "incandescent_caught_red_handed_vindication -> austere_costed_compromise",
        "knowledge_gained": "Caught Clive Henshaw subtly nudging Lens Two's focus ring 2mm tighter onto Simone's eyes during the 8-second silence",
        "cognitive_beliefs": "Committed to lifting his single veto only if Opening Night Oct 14 stays strictly unrecorded for three live weeks",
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
        "location": "loc_lyttelton_stage",
        "age": 29,
        "role": "co_star_rival",
        "emotional": "bristling_physical_friction -> sharp_defensive_pride_flare",
        "social_relational": "assumed_week_eight_rotating_lead_deputy_gavel_from_hannah_doyle",
        "knowledge_gained": "Exposed Schedule Six live in daylight directly to Peter Halvorsen and Equity counsel",
        "psychological_defense": "refuses_guilt_trip",
        "cognitive_beliefs": "False belief shattered: Alistair Finch buried a Beat 39-style unilateral billing-reorder clause and 9-month exclusivity blackout inside Schedule Six of the Duke of York's contract",
        "physiological": "right_knee_strain_warning_from_76_second_pivot -> medically_cleared_with_mandatory_no_pivot_86s_protocol"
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
        "alert_level": "st_mark_week_41_rebounding_90_4pct_barclays_90k_cleared_ahead_of_oct_14_curtain",
        "external_stance": "triumphant_bare_boards_twin_bill_opening_four_blocks_north_of_kings_theatre",
        "resources": "nordic_standalone_210k_zero_advance_vs_dual_house_360k_with_90k_immediate_barclays_deposit"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "razor_blunt_cross_thames_hostility -> stark_winter_closing_ultimatum",
        "social_relational": "co_founded_permanent_transatlantic_coop_guild_charter_with_tessa_and_both_unions",
        "cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright",
        "knowledge_gained": "Week 40 closed at 89.8% firing Clause Four's automatic fee freeze"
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
        "location": "loc_lyttelton_stage",
        "age": 49,
        "role": "kings_theatre_hargrave_director",
        "emotional": "razor_cold_betrayed_resolve -> fierce_historic_trans_thames_solidarity",
        "social_relational": "defied_finch_nda_memo_to_bring_six_adult_apprentices_into_sloane_square",
        "cognitive_beliefs": "Realized Julian and Daniel built an airtight legal wall protecting Act Two pauses",
        "knowledge_gained": "Walked directly onto Lyttelton's stage at 4:48 PM with his unsigned Duke of York's broadcast addendum proposing a joint cross-Thames Clean-Glass residual front"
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
        "emotional": "cool_wary_guard -> incandescent_principled_revulsion",
        "knowledge_gained": "Rejected Lindholm's resignation-for-solvency trap outright after spotting Finch's supervisory takeover clause",
        "social_relational": "assumed_week_seven_rotating_lead_deputy_gavel_from_naomi_delgado",
        "cognitive_beliefs": "False belief shattered: zero trace of Julian's 2023 conditioning exists onstage; Simone and Rafael hold genuine sovereign flow",
        "location": "loc_lyttelton_stage"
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
        "emotional": "sharp_territorial_heat -> luminous_earned_sovereign_farewell",
        "social_relational": "completed_august_25_edinburgh_to_chicago_handoff_cleanly_as_incoming_chicago_director",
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
        "location": "loc_duke_of_yorks_stalls",
        "age": 54,
        "role": "west_end_commercial_producer",
        "emotional": "glacial_institutional_counterstrike -> razor_pragmatic_commercial_pivot",
        "knowledge_gained": "Formally suspended Peter Halvorsen at 9:00 AM and delivered Thames Broadcast's £90K South Bank sponsorship freeze",
        "social_relational": "dropped_180k_breach_claim_and_reinstated_halvorsen_to_join_nordic_dual_house_clean_glass"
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
        "emotional": "defensive_ensemble_friction -> galvanized_unsentimental_peer_respect",
        "knowledge_gained": "Heard Exhibit A File 44-B and Julian's 2023 Donmar disclosure read aloud verbatim on Day One under trg_royal_court_open_minutes",
        "social_relational": "dropped_skepticism_after_watching_julian_countersign_his_own_logged_slip",
        "physiological": "healthy -> mild_summer_fever_and_raw_vocal_rasp_medically_cleared"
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
        "location": "loc_waterloo_bridge_walk",
        "emotional": "electrified_watchful_patience -> razor_front_page_launch",
        "knowledge_gained": "Recorded the Cross-Thames Clean-Glass Front, 11-of-14 Covent Garden petition, and Finch's £180K breach ultimatum on the record"
      }
    },
    "npc_harriet": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 42,
        "role": "national_theatre_repertoire_producer",
        "location": "royal_court_boardroom",
        "emotional": "poised_institutional_alertness -> stark_career_jeopardy",
        "knowledge_gained": "Thames Broadcast froze £90,000 in National Theatre winter education grants and her finance chair summoned her for Friday 4:00 PM"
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
        "location": "loc_nt_river_room",
        "emotional": "dry_lincolns_inn_precision -> watchful_diplomatic_steel",
        "knowledge_gained": "Delivered Alistair Finch's 4:00 PM Duke of York's Clean-Glass settlement summons",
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
        "emotional": "brusque_fiduciary_friction -> dry_vindicated_respect",
        "knowledge_gained": "Admitted on the record that Alistair Finch's City solicitors delivered an unsolicited Monday creditor-risk memo to his chambers"
      }
    },
    "npc_fiona": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 56,
        "role": "caledonian_arts_trust_chair",
        "location": "royal_court_downstairs",
        "emotional": "crisp_statutory_partnership -> deeply_satisfied_scottish_respect",
        "knowledge_gained": "Released Caledonian's £35,000 Second Tranche lifting Barclays to £263,000 ahead of cutoff"
      }
    },
    "npc_ewan": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 54,
        "role": "scottish_union_master_carpenter",
        "location": "edinburgh_clydebank_workshop",
        "emotional": "bristling_craft_authority -> radiant_clydeside_triumph"
      }
    },
    "loc_royal_lyceum_stage": {
      "entity_type": "loc_rehearsal_stage",
      "state": {
        "physical_condition": "clydebank_sitka_spruce_modular_deck_installed_and_city_council_certified",
        "atmosphere": "electric_five_lead_physical_convergence_in_edinburgh"
      }
    },
    "loc_lyttelton_stage": {
      "entity_type": "location",
      "state": {
        "physical_condition": "ewan_sitka_spruce_deck_with_flush_knee_ramp_and_15_4db_baffles_final_dress_locked",
        "atmosphere": "electric_86_second_amber_nine_stillness"
      }
    },
    "npc_clive": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 46,
        "role": "live_broadcast_film_director",
        "location": "loc_nt_river_room",
        "emotional": "defensive_caught_off_guard_pride -> humbled_radical_craft_commitment"
      }
    },
    "npc_priya": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 38,
        "role": "equity_uk_broadcast_negotiator",
        "location": "loc_nt_river_room",
        "emotional": "razor_forensic_command",
        "knowledge_gained": "Exposed Paragraph 11 algorithmic clip-slicing and Schedule Four £1,500 flat residual buyout live before the Co-Op"
      }
    },
    "npc_imogen": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 33,
        "role": "fifth_equal_coop_lead",
        "location": "loc_lyttelton_stage",
        "emotional": "unbreakable_labor_solidarity_with_priya -> grounded_peer_deputy_command",
        "social_relational": "cemented_deep_peer_respect_with_priya_daniel_and_ensemble_refusing_residual_buyout",
        "knowledge_gained": "Learned about Clive Henshaw's £450K global live-capture bid and claimed her equal fifth actor vote immediately"
      }
    },
    "npc_nadia_patel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_lyttelton_stage",
        "emotional": "acute_career_temptation_crucible -> fierce_unshakeable_ensemble_authority",
        "knowledge_gained": "Received Alistair Finch's formal triple-salary West End Director offer contingent on clearing Saturday's zero-residual US camera load-in",
        "social_relational": "refused_finch_triple_salary_director_bribe_and_led_13_to_1_covent_garden_equity_ballot"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "The dual-house Clean-Glass Accord signed formally earlier today with Halvorsen reinstated at Duke of York's",
        "Julian admitted straight that signing beside Finch at zero Broadway fees stung his pride yet felt far cleaner than chasing ego control"
      ],
      "falsely_believes": [
        "Wednesday morning brings only clean Barclays confirmation and a smooth final technical dress"
      ],
      "hides": [
        "Deep quiet awe realizing how completely Julian has shed his Season 1 Svengali armor"
      ],
      "must_not_know": [
        "That Rafael's right knee is about to stiffen sharply at Wednesday morning's Equity UK physio session, AND Lyttelton's advance sits at 93.4%, six-tenths short of Harriet's 94.0% floor"
      ],
      "nested_tom": [
        "Simone believes tomorrow's final dress will let all five leads walk into Opening Night Thursday completely unified"
      ]
    },
    "npc_daniel": {
      "knows": [
        "His three-week unrecorded Opening Night rule directly contributed to Martha lacking immediate cash tonight as Clause Four fired at 89.8%",
        "Tomorrow at 11:15 AM Clive Henshaw delivers Copenhagen's deposit decision"
      ],
      "falsely_believes": [
        "Keeping Alistair Finch completely outside Nordic Art-House's Clean-Glass contract is already settled"
      ],
      "hides": [
        "Heavy knot in his stomach realizing forty Broadway workers' November jobs now depend on Clive's morning envelope"
      ],
      "must_not_know": [
        "That Copenhagen will force a direct Monday 4:00 PM summit inside Alistair Finch's own velvet stalls at Duke of York's"
      ],
      "nested_tom": [
        "Daniel believes Martha hates his three-week rule tonight yet still respects that he never asked for a secret waiver"
      ]
    },
    "npc_claire": {
      "knows": [
        "Equity UK physio cleared Rafael for tomorrow's Opening Night strictly under a level 86-second zero-lateral-pivot rule",
        "Ewan MacAllister is planing a flush Sitka spruce wedge ramp for 3:30 PM final dress"
      ],
      "falsely_believes": [
        "Rafael will calm down once he sees Ewan's spruce ramp leveled flush onstage"
      ],
      "hides": [
        "Quiet admiration that Rafael reported his swelling honestly at 8:00 AM instead of concealing it"
      ],
      "must_not_know": [
        "That Rafael is going to snap sharp at her and Simone during 3:30 PM final dress before Imogen cuts through his pride"
      ],
      "nested_tom": [
        "Claire believes Julian handing 3:30 PM final dress cleanly to Imogen and Ewan shows complete faith in the ensemble"
      ]
    },
    "npc_rafael": {
      "knows": [
        "Ewan's flush spruce ramp and Imogen's 86-second reset eliminated his right-knee twist while deepening Amber Nine's stillness",
        "St. Mark rebounded to 90.4% in Week 41"
      ],
      "falsely_believes": [
        "Tomorrow evening's only remaining battle is stepping onstage at 7:30 PM to win Robert Gallagher's review and Harriet's 94.0% floor"
      ],
      "hides": [
        "Warm relief knowing his mother from Newark will watch him walk clean across Ewan's spruce without limping"
      ],
      "must_not_know": [
        "That Thames Broadcast's corporate parent is filing an emergency High Court antitrust motion that Priya Subramanian will carry through the stage door seventy-five minutes before curtain tomorrow"
      ],
      "nested_tom": [
        "Rafael believes Imogen Adeyemi earned the whole company's lifelong loyalty over the past twenty-two days"
      ]
    },
    "npc_martha": {
      "knows": [
        "St. Mark closed Week 40 at 89.8%, automatically freezing both her producer fees and Julian's director fees under Clause Four",
        "St. Mark stays open past November 15 strictly if Lyttelton clears 94.0%, Nordic wires clean execution deposit this week, and Broadway holds >=88.5%"
      ],
      "falsely_believes": [
        "Nordic Art-House can wire a clean deposit tomorrow morning solely off South Bank's dry Saturday hardware check"
      ],
      "hides": [
        "Deep quiet ache realizing she just lashed out at Daniel in front of the entire ensemble out of sheer winter terror"
      ],
      "must_not_know": [
        "That Copenhagen's underwriters will demand a dual-house European deal including Alistair Finch's Duke of York's before advancing £90,000 this week"
      ],
      "nested_tom": [
        "Martha believes Julian took the zero-fee hit without blinking purely to show Greg Okafor and both casts that Clause Four is never negotiable"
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
        "Duke of York's opens in seventy-five minutes at 95.2% with Kenneth Hargrave in Row Four and fourteen actors under Equity UK perpetual residuals",
        "Lyttelton opens simultaneously at 93.8% across Waterloo Bridge with zero cameras inside"
      ],
      "falsely_believes": [
        "The legal battle over streaming residuals is completely settled for the autumn"
      ],
      "hides": [
        "Profound quiet joy standing backstage beside Associate Director Nadia Patel on Opening Night"
      ],
      "must_not_know": [
        "That Priya Subramanian just carried Thames Broadcast's emergency High Court antitrust writ onto Lyttelton's spruce minutes after his call ended"
      ],
      "nested_tom": [
        "Halvorsen believes tonight's reviews from Robert Gallagher will pit two genuinely great, uncompromised London productions against each other at last"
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
        "She cast the decisive unanimous vote ratifying the £360K two-house Clean-Glass Accord with an explicit non-amnesty rider against Alistair Finch",
        "Imogen Adeyemi stood toe to toe against her on the spruce without blinking once"
      ],
      "falsely_believes": [
        "Ratifying the two-house Nordic accord ends Thames Broadcast's legal reach over South Bank permanently"
      ],
      "hides": [
        "Grudging, fierce respect for Imogen Adeyemi having the nerve to bark back at her in front of the whole company"
      ],
      "must_not_know": [
        "That Thames Broadcast's corporate parent is about to draft an emergency High Court antitrust claim to drop on Opening Night"
      ],
      "nested_tom": [
        "Hannah believes Julian truly meant it when he handed her the single-veto pen without trying to twist her arm"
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
        "Imogen Adeyemi won the fifth seat unanimously on full equal terms and already jolted Callum awake",
        "St. Mark closed Week 38 at 90.2% with zero flash discounts ahead of Tuesday's Blind-Lens Test"
      ],
      "falsely_believes": [
        "Clive Henshaw's Tuesday acoustic test will run smoothly on the technical side and come down purely to artistic taste"
      ],
      "hides": [
        "Warm quiet nostalgia hearing Claire's white spike tape mentioned across an ocean while running her own sold-out Chicago house"
      ],
      "must_not_know": [
        "That Lyttelton's balcony HVAC hums at 21 dB and Clive will accidentally rack-focus 2mm onto Simone's eyes during Tuesday's silence"
      ],
      "nested_tom": [
        "Naomi believes Simone and Julian look far steadier sharing one flat in Borough than they ever did racing between Heathrow gates"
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
        "He locked equal top-tier European cinema billing and an October 28 first-mover shoot two weeks ahead of Lyttelton",
        "His £180K breach claim against Halvorsen is withdrawn and Priya's perpetual residuals govern Covent Garden"
      ],
      "falsely_believes": [
        "Thames Broadcast's managing director will grumble over port at the Garrick yet stay out of the High Court"
      ],
      "hides": [
        "Dry, unmistakable relish knowing he just turned a brutal labor defeat into profitable October 28 European cinema dominance"
      ],
      "must_not_know": [
        "That Thames Broadcast's corporate parent will drag BOTH Nordic's £360K deal AND Julian's Co-Op into High Court seventy-five minutes before Thursday's curtain"
      ],
      "nested_tom": [
        "Alistair believes Julian Kaczmarek finally recognizes that commercial steel does not vanish just because a union wins a clause"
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
        "Imogen Adeyemi refuses to copy Naomi Delgado and stands her ground without blinking"
      ],
      "falsely_believes": [
        "Ten days of reworking the seam with a brand-new rhythm might weaken their Oct 14 opening against Duke of York's"
      ],
      "hides": [
        "Grudging admiration watching Imogen push straight back at him without a trace of audition sycophancy"
      ],
      "must_not_know": [
        "That Imogen's faster attack is about to unlock his sharpest Act Two beat since Chelsea"
      ],
      "nested_tom": [
        "Callum believes Rafael is already secretly voting yes on Imogen after laughing onstage"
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
        "Both Lyttelton and Halvorsen signed a joint Clean-Glass Residual Front backed by Ewan's brass focus-lock pins and 11 of 14 Covent Garden actors",
        "Finch served Halvorsen a 60-minute £180K breach demand at 5:04 PM"
      ],
      "falsely_believes": [
        "National Theatre South Bank's general corporate sponsors are wholly insulated from Thames Broadcast's anger"
      ],
      "hides": [
        "Rare journalist exhilaration knowing this piece will dominate London cultural politics all week"
      ],
      "must_not_know": [
        "That Thames Broadcast's managing director is already preparing to yank £90,000 from National Theatre's winter education fund tomorrow"
      ],
      "nested_tom": [
        "Owen believes Alistair Finch will show up on South Bank himself before Wednesday dusk once this front page hits"
      ]
    },
    "npc_harriet": {
      "knows": [
        "Nordic Art-House's £90,000 cleared Barclays at 8:12 AM, answering Thames Broadcast's £90K freeze pound for pound",
        "Lyttelton advance stands at 93.4% vs. 94.0% required while Duke of York's hit 94.8%"
      ],
      "falsely_believes": [
        "Thames Broadcast has run out of weapons now that Barclays cleared £90,000"
      ],
      "hides": [
        "Tight, fierce anticipation knowing six-tenths of a percent now rests squarely on tomorrow night's live notices from Robert Gallagher and Owen Pritchard"
      ],
      "must_not_know": [
        "That Thames Broadcast's corporate parent is filing an emergency High Court antitrust motion timed for Thursday Opening Night"
      ],
      "nested_tom": [
        "Harriet believes her finance chair was genuinely stunned when Barclays cleared £90,000 before nine AM"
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
        "Alistair Finch signed a zero-residual US stream and suspended Peter Halvorsen without notifying the Hargrave Literary Estate",
        "His Lincoln's Inn clerk is auditing Schedule Nine of the executed October license right now"
      ],
      "falsely_believes": [
        "Finch probably secured some hidden subsidiary streaming rider inside Schedule Nine"
      ],
      "hides": [
        "Quiet, incandescent anger at seeing his uncle's name dragged through another commercial bullying fight"
      ],
      "must_not_know": [
        "That his clerk is about to confirm tonight that Schedule Nine expressly bars global digital streaming without executor ink"
      ],
      "nested_tom": [
        "Kenneth believes Julian respected him enough not to beg him to break a contract back in April, so if he finds lawful teeth in Schedule Nine this time, he will use them cleanly"
      ]
    },
    "npc_whitaker": {
      "knows": [
        "Barclays verified £228,000 + £35,000 = £263,000 conflict-free ahead of June 15 5:00 PM BST",
        "Julian's £35K and Daniel's £40K remain subordinated until Edinburgh closes solvent"
      ],
      "falsely_believes": [
        "Keeping £75,000 locked through September 15 will still be necessary even if August Edinburgh sells strong"
      ],
      "hides": [
        "Rare, genuine admiration for an arts company that never once asked him to smudge a single charity statute"
      ],
      "must_not_know": [
        "That Edinburgh's 98.7% four-week sellout will generate £72,000 net surplus allowing him to execute Exception #2 early on August 29"
      ],
      "nested_tom": [
        "Whitaker believes Sir Malcolm now views this Co-Op as Royal Court's cleanest fiscal precedent in twenty years"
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
        "His kiln-dried Sitka spruce deck and six BECTU riggers passed Edinburgh City Council's rigging inspection with zero defects",
        "Wool felt beneath the downstage joist will warm the Victorian horseshoe echo immediately"
      ],
      "falsely_believes": [
        "All five leads will breeze smoothly through Tuesday's final dress with zero health surprises"
      ],
      "hides": [
        "Quiet fatherly pride hearing both London and New York actors argue passionately over the sound of his timber"
      ],
      "must_not_know": [
        "That Callum Reid will wake up Wednesday Opening Morning with a rough summer fever and vocal rasp"
      ],
      "nested_tom": [
        "Ewan believes Simone Baptiste runs a technical floor with twice the crisp calm of most London directors"
      ]
    },
    "npc_clive": {
      "knows": [
        "Copenhagen will wire £90,000 immediate execution deposit by Wednesday solely on the £360K dual-house Clean-Glass package",
        "Finch invited Julian, Priya, Kenneth, Halvorsen, and Nadia Patel to Duke of York's at 4:00 PM"
      ],
      "falsely_believes": [
        "Finch will insist on adding a second moving close-up lens at Duke of York's"
      ],
      "hides": [
        "Quiet awe that his single wide brass-pinned 35mm concept might actually capture BOTH major London autumn plays"
      ],
      "must_not_know": [
        "That Finch will accept Ewan's brass pins cleanly and demand October 28 first-mover cinema capture instead"
      ],
      "nested_tom": [
        "Clive believes Martha Rosen is going to kiss the telephone if £90,000 clears Barclays by Wednesday"
      ]
    },
    "npc_priya": {
      "knows": [
        "Thames Broadcast's corporate parent served an emergency London High Court antitrust motion at 5:45 PM threatening Nordic's £360K deal and Barclays' £90K bridge",
        "Julian sealed the writ inside Gareth's ledger until 10:15 PM post-curtain so Opening Night stays unpolluted"
      ],
      "falsely_believes": [
        "Alistair Finch might quietly welcome Thames Broadcast's High Court motion to escape his residual deal"
      ],
      "hides": [
        "Fierce solicitor's fire realizing that under UK trade-union statutory immunity, Thames Broadcast's antitrust claim over collective performer residuals has a glaring fatal flaw if BOTH houses stand together Monday"
      ],
      "must_not_know": [
        "Whether Alistair Finch will stand beside Equity UK to protect his own £140K Oct 28 Nordic capture or try to cut a separate exit before Monday morning"
      ],
      "nested_tom": [
        "Priya believes Julian sealing the writ until 10:15 PM gave the five leads the exact clean air they need to win Row Four tonight"
      ]
    },
    "npc_imogen": {
      "knows": [
        "Her blunt pushback helped swing Hannah Doyle toward ratifying perpetual Equity UK residuals across both banks of the Thames",
        "Manchester families will see both plays in regional cinemas at twelve pounds"
      ],
      "falsely_believes": [
        "Monday's 82-second spruce turnaround reset will keep Rafael's right knee pain-free straight into Opening Night"
      ],
      "hides": [
        "Electric quiet joy knowing she stood her ground against Hannah Doyle and earned even sharper respect"
      ],
      "must_not_know": [
        "That Rafael's right knee is about to stiffen sharply in Wednesday morning physio, requiring her to step up again at final dress"
      ],
      "nested_tom": [
        "Imogen believes Hannah's explicit non-amnesty rider kept the company's soul clean while saving real livelihoods"
      ]
    },
    "npc_nadia_patel": {
      "knows": [
        "Duke of York's cast voted 13 to 1 to refuse Saturday's zero-residual camera equipment while continuing live stage rehearsals",
        "Kenneth Hargrave's Schedule Nine streaming bar legally prevents Finch from running any non-theatrical global digital stream without executor ink"
      ],
      "falsely_believes": [
        "Losing his US streaming contract will force Alistair Finch to reinstate Peter Halvorsen automatically by Saturday morning"
      ],
      "hides": [
        "Quiet, trembling relief knowing her parents' dignity and her fourteen actors both survived intact"
      ],
      "must_not_know": [
        "That Finch will hold Halvorsen suspended through the weekend to leverage a high-stakes Monday commercial settlement inside Duke of York's stalls"
      ],
      "nested_tom": [
        "Nadia believes Julian's refusal to lecture her yesterday morning is the exact reason she felt free enough to walk into that green room honestly"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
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
    },
    {
      "chunk_index": 14,
      "beat_range": "177-192",
      "time_span": "2027-06-14T21:20:00Z -> 2027-08-29T20:15:00Z (75d 22h 55m across 16 sequential beats)",
      "summary": "Rejecting Alistair Finch's £14,000 first-refusal collar unanimously after Daniel's brief fatigue wavering, the Co-Op stakes June 15 on Kenneth Hargrave's £16,000 1972 Educational Matinee Public-Trust Stipend. When Finch's 7:30 AM NDA memo pins Royal Court at 19 of 20 adult postgraduate fellows, Peter Halvorsen escorts six of his own King's Theatre adult apprentices into Row Six (25 fellows), earning Lincoln's Inn certification through 90 unedited minutes of bare-boards craft. At 4:50 PM BST June 15, Barclays clears £228,000 (+£16K), firing Dr. Fiona Campbell's £35,000 to £263,000 (+£2K over £261K) and retiring June 15's covenant. In August Edinburgh, Ewan MacAllister's Sitka spruce deck and Callum's gritty Opening Night rasp win five stars and eight seconds of stillness opposite Halvorsen's four-star King's Theatre; Naomi completes her August 25 Chicago handoff, 98.7% capacity distributes £4,800 equal profit-shares and returns £75,000 via Exception Two, retiring all five Season 3 compacts while launching Season 4's South Bank transfer and £450,000 live-capture dilemma beneath Royal Lyceum's 9:15 PM ghost light."
    },
    {
      "chunk_index": 15,
      "beat_range": "193-208",
      "time_span": "2027-09-20T13:00:00Z -> 2027-10-05T15:45:00Z (15d 2h 45m across 16 sequential beats)",
      "summary": "Three weeks after Edinburgh, Ewan MacAllister's Sitka spruce rolls onto National Theatre South Bank's Lyttelton stage for October 14's twin-bill clash across Waterloo Bridge with Alistair Finch and Peter Halvorsen's 89%-sold Duke of York's Hargrave while Naomi Delgado extends her Chicago storefront residency permanently. On Beat 1's white spike tape, Manchester/RSC veteran Imogen Adeyemi rejects Naomi imitation, kills a BBC star fallback, signs trg_five_seat_repertory_equal_cast_pact on equal terms, and backs £12 regional cinema access before siding fiercely with Equity negotiator Priya Subramanian against Thames Broadcast's flat residual buyouts. During Clive Henshaw's 15.4 dB wool-baffled Blind-Lens Test, Imogen and Callum unlock Act Two while Clive's 2mm Lens Two pull triggers Daniel's Beat 90 callback yet reveals wide Lens One honesty, inspiring Ewan's brass focus-lock pins. As St. Mark hits an 89.7% Clause Four Strike and Clive splits Nordic Art-House loose for £280,000 Clean-Glass, Halvorsen walks alone onto Lyttelton ten minutes before 5 PM carrying his unsigned Finch streaming rider."
    },
    {
      "chunk_index": 16,
      "beat_range": "209-224",
      "time_span": "2027-10-05T15:51:00Z -> 2027-10-14T17:15:00Z (9d 1h 24m across 16 sequential beats)",
      "summary": "At 5:00 PM Tue Oct 5 on Lyttelton's spruce deck, the Co-Op rejects Thames Broadcast's £450K buyout (Martha logging a fiduciary protest abstention), retires trg_blind_lens_acoustic_test_protocol into permanent brass-pinned hardware law, and signs trg_cross_thames_clean_glass_union_front beside Peter Halvorsen under Daniel's three-week unrecorded Opening Night rule. Alistair Finch suspends Halvorsen under a £180K breach claim, freezes £90K of unrelated National Theatre grants via Thames Broadcast, and dangles a triple-salary West End Director contract before Beat 180 Associate Director Nadia Patel, who exposes it to Covent Garden's cast for a 13-to-1 Equity refusal paired with Kenneth Hargrave's Schedule Nine streaming veto. When St. Mark hits 89.8% firing Clause Four (trg_broadway_clause_four_winter_bridge), Finch settles in Duke of York's velvet stalls for £360K dual-house Nordic Clean-Glass (claiming equal billing and Oct 28 first-mover screens), clearing £90K at Barclays as Ewan's spruce ramp locks 86-second dress and Thames Broadcast drops a High Court antitrust writ 73 minutes before Oct 14 twin curtains."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 219,
      "timestamp": "2027-10-11T15:00:00Z",
      "scene_title": "Four O'Clock in the Velvet Stalls",
      "player_input": "Four hours and forty-five minutes later on Monday afternoon, October 11, at four o'clock inside the gilded crimson stalls of Covent Garden's Duke of York's Theatre, I step down the velvet aisle beside Priya Subramanian, Kenneth Hargrave, Peter Halvorsen, and Nadia Patel where Alistair Finch waits wholly alone in Row Four beside two clean contract folders. Listening without a flicker of triumph as Finch cleanly drops his one-hundred-eighty-thousand-pound breach claim, reinstates Peter Halvorsen beside Nadia Patel effective five o'clock today, accepts Ewan MacAllister's brass focus-lock pins and Priya's perpetual Equity UK residuals to unlock Nordic Art-House's three-hundred-sixty-thousand-pound dual-house package and our ninety-thousand-pound Wednesday deposit, AND then slides his sharp commercial price across the velvet armrests, equal top-tier London co-billing on Nordic's European poster plus Duke of York's capturing on October twenty-eighth two full weeks ahead of Lyttelton's November eleventh shoot, I answer him dead level across Row Four: \"You lost your zero-residual US stream, Alistair, and still turned defeat into first-mover cinema access across four hundred screens two weeks ahead of us while keeping your Mayfair logo dead level with the National Theatre. Credit where earned: that is razor-sharp producing. Put three iron proofs inside your ink right now so I carry honest paper back across Waterloo Bridge: Peter's breach claim burned permanently, Nadia Patel's Associate Director credit and full perpetual Equity UK residuals locked for all fourteen Covent Garden actors alongside Ewan's brass pins, and zero interference with Daniel's three unrecorded live weeks on Scottish spruce. I do not sign alone, Alistair; our entire Co-Op votes on your exact text at six-fifteen tonight.\"",
      "clean_script": "INT. DUKE OF YORK'S THEATRE, COVENT GARDEN - VELVET STALLS - AFTERNOON\n\n4:00 PM BST. Gilded proscenium boxes glow dimly above crimson velvet Row Four. Alistair Finch waits calmly beside two ivory contract folders as Julian, Priya Subramanian, Kenneth Hargrave, Peter Halvorsen, and Nadia Patel step down the aisle.\n\nALISTAIR\nWelcome to St. Martin's Lane, Julian. Let us behave like professionals rather than pamphlets. Kenneth's Schedule Nine bar and Miss Patel's remarkably disciplined thirteen-to-one ballot buried my American commercial stream permanently. Therefore: my one-hundred-eighty-thousand-pound breach notice against Peter Halvorsen withdraws irrevocably at five o'clock today, Peter resumes full rehearsal command beside Nadia Patel tonight, and Duke of York's joins Nordic Art-House's three-hundred-sixty-thousand-pound Clean-Glass package under Ewan's brass focus-lock pins and Priya's full perpetual Equity UK residuals.\n\nHALVORSEN\nWait for the second page, Priya. Alistair never concedes three points without pricing the fourth.\n\nAlistair smiles thinly, tapping two highlighted paragraphs on his ivory folder with zero warmth and total brilliance.\n\nALISTAIR\nNaturally, Peter. You need my signature to unlock Nordic's ninety-thousand-pound Wednesday deposit for Harriet's board and Martha's Broadway house. Here is my exact commercial price: first, Duke of York's holds strict equal top-tier London billing beside National Theatre South Bank on Nordic's European cinema release, zero moralizing press slogans. Second, while South Bank honors Daniel's three-week unrecorded oath until November eleventh, Duke of York's captures Hargrave under brass-pinned Clean-Glass on October twenty-eighth, hitting four hundred UK and European cinemas two full weeks FIRST! Can your open republic stomach sharing a poster with Mayfair while I reach Manchester screens before you?\n\nNADIA PATEL\nOctober twenty-eighth gives our fourteen actors two clean weeks of live performances AND puts perpetual Equity UK residuals in every single contract, Peter. And Kenneth's Schedule Nine consent covers honest theatrical cinema cleanly.\n\nKENNETH\nConfirmed, provided Priya Subramanian signs off on every residual decimal and Ewan MacAllister inspects Covent Garden's lens pin personally.\n\nPRIYA\nZero flat buyouts, zero algorithmic clip-slicing, perpetual equal-pool residuals on BOTH banks of the Thames. Alistair, you just helped unionize British live-capture cinema.\n\nJULIAN\nYou lost your zero-residual US stream, Alistair, and still turned defeat into first-mover cinema access across four hundred screens two weeks ahead of us while keeping your Mayfair logo dead level with the National Theatre. Credit where earned: that is razor-sharp producing. Put three iron proofs inside your ink right now so I carry honest paper back across Waterloo Bridge: Peter's breach claim burned permanently, Nadia Patel's Associate Director credit and full perpetual Equity UK residuals locked for all fourteen Covent Garden actors alongside Ewan's brass pins, and zero interference with Daniel's three unrecorded live weeks on Scottish spruce. I do not sign alone, Alistair; our entire Co-Op votes on your exact text at six-fifteen tonight.\n\nALISTAIR\nInitialed and ready for six-fifteen, Julian. Do send my warm regards to Hannah Doyle when she sees my name beside hers on the poster."
    },
    {
      "beat_id": 220,
      "timestamp": "2027-10-11T17:15:00Z",
      "scene_title": "Sharing the Poster with Mayfair",
      "player_input": "Two hours and fifteen minutes later at six-fifteen PM back on Ewan MacAllister's Sitka spruce deck with Martha Rosen and Greg Okafor connected live from St. Mark, I lay Alistair Finch's initialed ivory pages flat beside Ewan's machined brass pins without softening a single sting: two hundred twenty thousand for South Bank plus one hundred forty thousand for Covent Garden, ninety thousand immediate Wednesday Barclays deposit saving Harriet's board and Broadway's winter bridge, Halvorsen reinstated beside Nadia Patel, full perpetual Equity residuals across both houses, AND Alistair claiming equal top-tier poster billing plus October twenty-eighth first-mover capture two weeks ahead of our November eleventh night. When Hannah Doyle explodes across the spruce refusing to share a poster with the man who cropped her Donmar memo and Imogen Adeyemi fires straight back defending Nadia's fourteen actors and twelve-pound Manchester tickets, I keep my voice level and hand Hannah her full single-veto pen without guilt: \"Nobody in this room tells Hannah Doyle to forget Philippa Shaw or her cropped Donmar memo, and Alistair specifically sent her his barbed regards knowing it would cut deep. Pick up your single-veto pen right now if sharing a poster with Mayfair breaks your spine, Hannah, and I will back your no vote without flinching. Just look at the exact weight sitting on the other pan of the scale before you decide: ninety thousand cleared Wednesday saving forty Broadway workers past November fifteenth, Harriet keeping her National Theatre desk, Daniel keeping three unrecorded live weeks starting Thursday, AND fourteen Covent Garden actors locking perpetual residuals forever under Ewan's brass pins. Give Gareth your honest vote, Hannah; zero pressure, zero amnesty for Mayfair.\"",
      "clean_script": "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - EARLY EVENING\n\n6:15 PM BST / 1:15 PM EDT. Alistair Finch's initialed ivory contract sits beside Ewan's gleaming brass focus-lock pins on pale spruce. Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, Tessa, Harriet, Clive, Priya, and Gareth face Martha and Greg on screen.\n\nHANNAH\nEqual top-tier billing beside National Theatre South Bank AND he hits four hundred cinemas two weeks ahead of us on October twenty-eighth?! Nine months ago Alistair Finch chopped paragraph four off my 2023 Donmar withdrawal and paid Philippa Shaw forty-five thousand pounds to bury us! Now you want my signature putting his Mayfair crest right beside Winter Quarters?!\n\nIMOGEN\nHold on, Hannah! I know what Finch did in Chelsea, and I am not buying him a pint either! Yet Nadia Patel and fourteen Covent Garden actors just forced Mayfair into perpetual Equity UK residuals, working families in Manchester get BOTH plays at twelve pounds, and Martha's forty Broadway crew keep their November paycheques! Are we protecting British actors or nursing a grudge over a poster font?!\n\nDANIEL\nImogen is right, Hannah, and believe me it tastes like copper saying so. Alistair hitting screens on October twenty-eighth stings my pride, yet my three unrecorded live weeks on Scottish spruce stay untouched AND Martha gets ninety thousand clean pounds Wednesday.\n\nMARTHA (ON SCREEN)\nNinety thousand cleared Wednesday satisfies Condition Two of our Winter Bridge Compact cleanly, Gareth! Vote yes and St. Mark fights on past November fifteenth!\n\nRAFAEL\nYou do not burn down a historic two-house union treaty because your rival survives beside you, Hannah. My vote is yes, Simone is yes, Callum is yes.\n\nJULIAN\nNobody in this room tells Hannah Doyle to forget Philippa Shaw or her cropped Donmar memo, and Alistair specifically sent her his barbed regards knowing it would cut deep. Pick up your single-veto pen right now if sharing a poster with Mayfair breaks your spine, Hannah, and I will back your no vote without flinching. Just look at the exact weight sitting on the other pan of the scale before you decide: ninety thousand cleared Wednesday saving forty Broadway workers past November fifteenth, Harriet keeping her National Theatre desk, Daniel keeping three unrecorded live weeks starting Thursday, AND fourteen Covent Garden actors locking perpetual residuals forever under Ewan's brass pins. Give Gareth your honest vote, Hannah; zero pressure, zero amnesty for Mayfair.\n\nHannah stares down at Ewan's brass pin beside Alistair's sharp initials for three motionless seconds. Then she lifts Gareth's black pen and writes hard across the signature block.\n\nHANNAH\nPut my exact rider in open Equity UK minutes, Gareth: I vote YES solely for Nadia Patel's fourteen actors, Broadway's forty union workers, and twelve-pound regional seats, NEVER as amnesty for Alistair Finch. Send Clive to Copenhagen; let us beat his velvet live on Thursday night."
    },
    {
      "beat_id": 221,
      "timestamp": "2027-10-12T21:15:00Z",
      "scene_title": "Forty-Eight Hours Before the River",
      "player_input": "Twenty-eight hours later on Tuesday night, October 12, at ten-fifteen PM inside our quiet Southwark flat after Priya Subramanian, Clive Henshaw, Kenneth Hargrave, Peter Halvorsen, Nadia Patel, Alistair Finch, and our entire Co-Op completed formal two-house Clean-Glass ink ahead of tomorrow's Barclays clearing, I switch both our phones completely dark beside Beat Sixty-Four's Grove Street brass key and our plain London latch key on the narrow oak table. Crossing worn floorboards toward the shuttered brick window where Simone waits in a soft cream silk slip dress with her dark hair pinned loosely off her neck, I leave Mayfair outside the latch and give her the unadorned truth under our Offstage Parity Rule: \"Both phones dark, two keys side by side, and zero High Street posters allowed across this threshold tonight. Take one honest line before I touch you, Simone: signing beside Alistair Finch's sharp initials while my own Broadway fees sit frozen at zero and watching him take October twenty-eighth first-mover cinemas stung my old pride harder than I expected today. Yet standing here knowing forty Broadway workers and fourteen Covent Garden actors kept their futures without one buyout feels cleaner than every clever victory I ever chased. Forty-eight hours until Opening Night starts at sunrise; right now turn away from that glass and hold me.\"",
      "clean_script": "INT. SOUTHWARK BRICK FLAT - LONDON - NIGHT\n\n10:15 PM BST. Cool Thames air drifts past shuttered brick panes. One warm reading lamp glows over Beat 64's Grove Street key, their plain London latch key, and two dark phones. Simone turns from the window in a soft cream silk slip dress.\n\nJULIAN\nBoth phones dark, two keys side by side, and zero High Street posters allowed across this threshold tonight. Take one honest line before I touch you, Simone: signing beside Alistair Finch's sharp initials while my own Broadway fees sit frozen at zero and watching him take October twenty-eighth first-mover cinemas stung my old pride harder than I expected today. Yet standing here knowing forty Broadway workers and fourteen Covent Garden actors kept their futures without one buyout feels cleaner than every clever victory I ever chased. Forty-eight hours until Opening Night starts at sunrise; right now turn away from that glass and hold me.\n\nSimone smiles slow and unguarded, stepping straight into his reach as both warm hands slide lightly up behind his neck.\n\nSIMONE\nYou walked into Alistair Finch's velvet stalls yesterday, refused to humiliate him just to feed your vanity, and brought fourteen Covent Garden actors home under Equity ink. That sting you felt today is just your old armor finishing its last breath, Julian. Leave October twenty-eighth and Thursday curtain out on the cobblestones. Kiss me slow.\n\nHer lips part warm beneath his deep, unhurried kiss as Julian's palms glide gently down smooth cream silk along her waist and lower back, drawing her flush against his chest in the quiet amber glow.\n\nSIMONE\nStay slow right here. Let me feel your mouth warm along my neck and your hands steady on me while the river sleeps.\n\nHis lips trace softly from the corner of her mouth along her heated jawline to the quiet pulse below her ear and across her smooth collarbone. Her fingertips slip open his dark cotton collar, gliding warm across his chest as unhurried breath mingles close in the dim room.\n\nSIMONE\nRight there, Julian. No Broadway ledgers, no cameras, just warm skin and quiet breath until morning wakes up. Come inside with me.\n\nWarm palms ease the slender cream strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom arch and clicks the amber lamp dark.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 222,
      "timestamp": "2027-10-13T07:30:00Z",
      "scene_title": "Morning Before Curtain: Forty-Five Days Closed",
      "player_input": "Cutting ten hours and fifteen minutes past the fade-to-black into bright Wednesday morning, October 13, at eight-thirty AM inside our Southwark kitchen, Day Forty-Five of our original live-capture clock, I power my phone back on beside two steaming mugs and both brass house keys straight into three rapid-fire dispatches. First, Priya Subramanian and Clive Henshaw confirm Nordic Art-House's ninety-thousand-pound Clean-Glass execution deposit stamped cleared at Barclays at eight-twelve AM, saving Harriet's board deadline and Martha's Broadway winter bridge while Ewan's brass pins cleared dual-house inspection across both banks; second, Harriet texts Lyttelton's Opening Week advance sits at ninety-three-point-four percent, six-tenths short of her mandatory ninety-four-percent floor opposite Duke of York's ninety-four-point-eight; third, Claire breaks in on speaker reporting Equity UK physio just cleared Rafael Vega's swollen right knee for tomorrow night ONLY IF we slow Act Two's crossover to a level eighty-six seconds with zero lateral twist. Setting the coffee pot down beside Simone without flinching, I answer Claire clean: \"Ninety thousand cleared at Barclays on Day Forty-Five saves forty Broadway workers without breaking one residual line, Priya and Clive, so thank you both. Now hear me straight on Rafael, Claire: thank him for seeing our Equity physio honestly at eight AM instead of hiding a limp until Opening Night. Zero pushing through pain and zero directorial fixes from me: put Ewan MacAllister on stage right at three-thirty with kiln-dried spruce offcuts to level that seam, hand Imogen Adeyemi and the five leads full floor command to rebuild an eighty-six-second level crossover in final dress, and tell Harriet ninety-three-point-four means tomorrow night's craft has to earn every last tenth on its own legs.\"",
      "clean_script": "INT. SOUTHWARK BRICK FLAT - KITCHEN - MORNING\n\nFADE IN.\n\n8:30 AM BST / 3:30 AM EDT. Crisp October sun strikes two steaming coffee mugs and both brass house keys on the oak counter. Simone reads Priya's Barclays alert in her slate cardigan as Claire cuts in sharp on speaker.\n\nSIMONE\nDay Forty-Five morning miracle first, Julian: Priya and Clive just sent Barclays' eight-twelve AM stamp, ninety thousand pounds Clean-Glass execution deposit CLEARED in full, AND Ewan's brass pins passed dual-house inspection at Lyttelton and Duke of York's! Condition Two of Martha's Broadway winter bridge is officially locked!\n\nSIMONE\nNow read Harriet's text right beneath it before you exhale: Lyttelton Opening Week advance sits at ninety-three-point-four percent, six-tenths below South Bank Finance's ninety-four-point-zero floor, while Duke of York's jumped to ninety-four-point-eight off Halvorsen's return headlines.\n\nCLAIRE (V.O.)\nAnd add one urgent stage-management alert before ten AM call, you two: Rafael logged his swollen right knee honestly at eight o'clock Equity UK physio! Good news, zero torn cartilage, medically cleared for Opening Night tomorrow; hard condition, we MUST eliminate every lateral right-knee pivot and stretch Act Two's spruce transition from eighty-two seconds out to eighty-six seconds dead level, or he risks locking the joint live in front of Robert Gallagher!\n\nCLAIRE (V.O.)\nFair warning, Julian: Rafael is already furious downstairs swearing nobody is going to baby his knee twenty-eight hours before curtain.\n\nJULIAN\nNinety thousand cleared at Barclays on Day Forty-Five saves forty Broadway workers without breaking one residual line, Priya and Clive, so thank you both. Now hear me straight on Rafael, Claire: thank him for seeing our Equity physio honestly at eight AM instead of hiding a limp until Opening Night. Zero pushing through pain and zero directorial fixes from me: put Ewan MacAllister on stage right at three-thirty with kiln-dried spruce offcuts to level that seam, hand Imogen Adeyemi and the five leads full floor command to rebuild an eighty-six-second level crossover in final dress, and tell Harriet ninety-three-point-four means tomorrow night's craft has to earn every last tenth on its own legs.\n\nCLAIRE (V.O.)\nCopy that! Ewan is already pulling Sitka spruce wedge stock off the Leith pallet, and Imogen said she will handle Rafael's pride herself at three-thirty. See you both at Lyttelton.\n\nSimone slips her dark wool coat off the hall peg, tossing Julian his scarf with a dry, fearless grin.\n\nSIMONE\nNinety thousand cleared, six-tenths shy of ninety-four, and eighty-six seconds to save Rafael's knee. Come on; let us go watch Imogen Adeyemi put stubbornness in its place."
    },
    {
      "beat_id": 223,
      "timestamp": "2027-10-13T14:30:00Z",
      "scene_title": "Eighty-Six Seconds on Scottish Spruce",
      "player_input": "Seven hours later on Wednesday afternoon, October 13, at three-thirty PM inside Lyttelton's work-lit auditorium twenty-eight hours before Opening Night curtain, I stay completely quiet in Row Four with Beat One-Twenty-Four's stitched notebook closed flat across my knee while Ewan MacAllister locks a freshly beveled Sitka spruce wedge ramp dead flush into the stage-right seam. When Rafael snaps sharply at Claire and Simone refusing to let anyone baby his taped right knee with his mother flying in from New Jersey and Robert Gallagher sitting in Row Four tomorrow night, Imogen Adeyemi steps square onto Beat One's white spike tape and stops him cold with blunt Manchester candor, pulling all five leads straight into a dead-level eighty-six-second Amber Nine crossfade whose extra four seconds hang heavier than anything we ran in Edinburgh. Only after Claire calls final dress locked and Martha Rosen rings in from Manhattan reporting Week Forty-One Broadway advance just climbed back to ninety-point-four percent do I speak plainly from Row Four: \"Zero notes from Row Four, Claire; stamp final dress locked at eighty-six seconds on Ewan's flush spruce ramp. Listen to what just happened when nobody lied about a sore knee: Imogen checked Rafael's pride peer to peer, Ewan planed real timber flush in four hours, and those four slower seconds inside Amber Nine turned a turnaround into a funeral bell. And hear Martha's Manhattan receipt clean: Week Forty-One just climbed back to ninety-point-four percent off Nadia Osei's Cross-Thames dispatch and our resident cast refusing to blink. Everybody go eat a hot meal and sleep nine hours; tomorrow at six-fifteen we gather on this exact spruce seventy-five minutes before both sides of the river open.\"",
      "clean_script": "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - AFTERNOON\n\n3:30 PM BST / 10:30 AM EDT. Ewan bolts a beveled Sitka spruce wedge ramp flush into stage right as Claire cues work-lamps. Julian sits silent in Row Four beside Beat 124's closed notebook. Taped knee tight, Rafael snaps sharply across the deck.\n\nRAFAEL\nStop treating me like crystal, Claire and Simone! My mother lands from Newark tonight and Robert Gallagher sits twelve feet away tomorrow! I do not need a wooden ramp and four extra charity seconds so everybody in Row Four thinks the Broadway lead went soft!\n\nImogen Adeyemi steps cleanly onto Beat 1's white spike tape three feet from Rafael, hands on her hips, utterly unintimidated.\n\nIMOGEN\nOh, pack it in, Rafael! Nobody thinks you went soft, you idiot! If you blow your meniscus proving you are twenty-two in front of Robert Gallagher tomorrow night, who carries November beside us?! Walk across Ewan's flush spruce ramp once, let Amber Nine stretch four seconds slower, and feel what happens to Callum's chair before you bark at Claire again!\n\nRafael stares hard at Imogen for two beat-still seconds, then lets out one short, sheepish laugh and walks dead level across Ewan's felt-damped spruce ramp without a single knee twist.\n\nCLAIRE (OVER HEADSET)\nEighty-six seconds flat! Zero lateral twist, zero footstep slap, and my God, Daniel, those four extra amber seconds stretched the whole auditorium dead silent! Final dress locked at three-forty-eight PM!\n\nDANIEL\nKeep eighty-six seconds forever, Claire; nobody touches a beat before Opening Night!\n\nClaire patches St. Mark's mezzanine speaker live over the quiet house; Martha Rosen's sharp voice breaks through with genuine heat.\n\nMARTHA (V.O.)\nTen-fifty AM Manhattan update, everybody! Nadia Osei's follow-up piece on your Cross-Thames Clean-Glass Front plus our resident Broadway cast holding open post-show Q&As just pushed St. Mark Week Forty-One advance back UP to ninety-point-four percent! Four-tenths above Clause Four's thaw line, and Barclays' ninety thousand cleared!\n\nJULIAN\nZero notes from Row Four, Claire; stamp final dress locked at eighty-six seconds on Ewan's flush spruce ramp. Listen to what just happened when nobody lied about a sore knee: Imogen checked Rafael's pride peer to peer, Ewan planed real timber flush in four hours, and those four slower seconds inside Amber Nine turned a turnaround into a funeral bell. And hear Martha's Manhattan receipt clean: Week Forty-One just climbed back to ninety-point-four percent off Nadia Osei's Cross-Thames dispatch and our resident cast refusing to blink. Everybody go eat a hot meal and sleep nine hours; tomorrow at six-fifteen we gather on this exact spruce seventy-five minutes before both sides of the river open.\n\nRAFAEL\nFair hit, Imogen; owe you a pint after bows tomorrow. And thanks for the timber, Ewan. See you all on Opening Night."
    },
    {
      "beat_id": 224,
      "timestamp": "2027-10-14T17:15:00Z",
      "scene_title": "Seventy-Five Minutes to Both Curtains",
      "player_input": "Twenty-six hours and forty-five minutes later on Thursday Opening Night, October 14, at six-fifteen PM, seventy-five minutes before twin seven-thirty curtains rise across Waterloo Bridge, I stand empty-handed on Ewan MacAllister's Sitka spruce deck beside Beat One's white spike tape, Callum's sideways chair, and Ewan's flush knee ramp as Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, Harriet Benton, Ewan, and Gareth Price gather with Martha Rosen and Greg Okafor on Manhattan speaker and Peter Halvorsen calling briefly beside Nadia Patel from Duke of York's ninety-five-point-two-percent backstage. Zero cameras sit inside Lyttelton tonight under Daniel's three-week unrecorded rule, Harriet reports Opening Week advance at ninety-three-point-eight percent two-tenths shy of her ninety-four-percent mandate with Robert Gallagher, Owen Pritchard, and Nadia Osei taking Row Four, and St. Mark holds ninety-point-five with my fees still frozen at zero. Then at six-twenty-two PM the heavy steel stage door slams open and Priya Subramanian strides onto Scottish spruce holding a freshly served London High Court emergency antitrust motion from Thames Broadcast's corporate parent threatening to freeze Nordic's entire three-hundred-sixty-thousand-pound Clean-Glass deal AND claw back Barclays' ninety-thousand-pound Broadway winter bridge unless both houses dissolve our Cross-Thames Residual Front by Monday morning! Looking across Priya's stamped court writ straight into all five actors' clear eyes with seventy-three minutes to curtain, I lock the room rock-still: \"Fold that High Court writ cleanly into Gareth's ledger until ten-fifteen PM, Priya, because not one syllable of corporate antitrust intimidation touches this spruce deck seventy-three minutes before curtain! Look at our exact Opening Night board across two oceans and both banks of the Thames: zero cameras in this room tonight, Ewan's brass pins locked safe in Equity steel, Imogen's mother and Rafael's mother walking into the stalls, ninety-three-point-eight percent chasing ninety-four on pure live craft, St. Mark fighting back at ninety-point-five while my fees stay honestly at zero, and Peter Halvorsen opening across Waterloo Bridge with fourteen Covent Garden actors holding perpetual residuals. Claire, clear the stage for half-hour call; Simone, Imogen, Rafael, Hannah, and Callum, go own eighty-six seconds of unrecorded air, and at ten-fifteen we answer the High Court together.\"",
      "clean_script": "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - EVENING\n\n6:15 PM BST / 1:15 PM EDT. Seventy-five minutes to twin Opening Night curtains. Warm work-lights wash Ewan's Sitka spruce, white spike tape, Callum's sideways chair, and Ewan's flush knee ramp. Zero cameras sit anywhere in the dark house; Ewan's two brass pins rest locked inside Gareth's steel Equity case.\n\nHARRIET\nSix-sixteen PM final pre-curtain tally, everybody: Lyttelton Opening Week advance just hit ninety-three-point-eight percent, two-tenths short of Finance's ninety-four-point-zero mandate, with Robert Gallagher, Owen Pritchard, Nadia Osei, Imogen's mother, and Rafael's mother arriving in the stalls right now!\n\nMARTHA (V.O.)\nAnd St. Mark Week Forty-One holds steady at ninety-point-five percent entering tonight, Julian, zero discounts, fees honestly frozen until two straight weeks clear! Break legs across the ocean!\n\nOn Claire's second speaker line from across Waterloo Bridge, Peter Halvorsen's dry voice rings warm beside Nadia Patel.\n\nHALVORSEN (V.O.)\nSix-eighteen PM from St. Martin's Lane, ninety-five-point-two percent sold, Alistair immaculate in the lobby, Kenneth Hargrave sitting in Row Four, and fourteen actors holding perpetual Equity ink! Break legs on your spruce, Julian and Daniel!\n\nNADIA PATEL (V.O.)\nZero brass lighters, zero flat buyouts! See you across the river after bows!\n\nAt 6:22 PM the heavy upstage steel door bangs wide. Priya Subramanian strides onto pale spruce holding a thick blue-backed London High Court motion stamped 5:45 PM.\n\nPRIYA\nHold half-hour one second, everybody! At five-forty-five PM Thames Broadcast's corporate parent served an emergency London High Court antitrust and tortious-interference motion naming Equity UK, Clive Henshaw, Nordic Art-House, AND your Transatlantic Co-Op as co-defendants! They are demanding an emergency injunction freezing Nordic's entire three-hundred-sixty-thousand-pound Clean-Glass deal AND blocking Barclays' ninety-thousand-pound Broadway winter bridge unless BOTH houses dissolve our Cross-Thames Residual Front before Monday morning!\n\nElectric hush clamps across all 890 empty velvet seats. Simone steps calmly beside Imogen, Rafael, Hannah, and Callum on Beat 1's white spike tape.\n\nJULIAN\nFold that High Court writ cleanly into Gareth's ledger until ten-fifteen PM, Priya, because not one syllable of corporate antitrust intimidation touches this spruce deck seventy-three minutes before curtain! Look at our exact Opening Night board across two oceans and both banks of the Thames: zero cameras in this room tonight, Ewan's brass pins locked safe in Equity steel, Imogen's mother and Rafael's mother walking into the stalls, ninety-three-point-eight percent chasing ninety-four on pure live craft, St. Mark fighting back at ninety-point-five while my fees stay honestly at zero, and Peter Halvorsen opening across Waterloo Bridge with fourteen Covent Garden actors holding perpetual residuals. Claire, clear the stage for half-hour call; Simone, Imogen, Rafael, Hannah, and Callum, go own eighty-six seconds of unrecorded air, and at ten-fifteen we answer the High Court together.\n\nCLAIRE (OVER HEADSET)\nSix-twenty-four PM! High Court writ locked off the deck! Places for Opening Night half-hour call, company; zero cameras, live wood!\n\nFADE OUT."
    }
  ]
}
```

---

## 3. Season 4 Act III Launchpad Brief (Chunk 17: Beats 225-240: *Twin Curtains Across the Thames & The High Court Reckoning*)

### Season 4 Act II Settled Ledger (Beats 209-224: Closed & Irreversible)
1. **Five O'Clock Roll Call & Cross-Thames Clean-Glass Front (Beats 209-212):** At 5:00 PM BST Tue Oct 5, the Co-Op unanimously rejected Thames Broadcast's £450K flat buyout (Martha Rosen logging a blunt fiduciary protest abstention without breaking Equity solidarity), formally retired `trg_blind_lens_acoustic_test_protocol` (converting 15.4 dB wool baffles and Ewan MacAllister's machined brass focus-lock pins into permanent hardware law), and planted **`trg_cross_thames_clean_glass_union_front`** with Daniel's iron condition: ZERO cameras on October 14 Opening Night and three full unrecorded live weeks on Scottish spruce before ONE November 11 brass-pinned capture night. Alistair Finch retaliated within four minutes by serving Peter Halvorsen a 60-minute £180K breach demand, suspending Halvorsen Wednesday morning, and coordinating Thames Broadcast's £90,000 freeze on National Theatre's unrelated winter youth-education grants (putting Harriet Benton's desk in Friday board jeopardy).
2. **Nadia Patel's 13-to-1 Equity Ballot & Schedule Nine Strike (Beats 211, 214-215):** When Finch dangled a triple-salary full West End Director contract for Duke of York's Oct 14 straight in front of 25-year-old Associate Director **Nadia Patel** (Beat 180) contingent on Saturday's US camera load-in, Julian honored Simone's counsel and Beat 161's Rafael Vega standard by refusing to lecture or coerce her. Nadia laid Finch's private offer face-up before all fourteen Covent Garden actors Friday morning, winning a **13-to-1 Equity UK broadcast-equipment refusal** while keeping live rehearsals running, as **Kenneth Hargrave** invoked Schedule Nine of Martin Hargrave's October license barring unauthorized global digital streaming, killing Finch's zero-residual US stream permanently.
3. **Midpoint Clause Four Firing (89.8%) & The Velvet Stalls Settlement (Beats 216-222):** Friday's Atlantic coastal squalls dragged St. Mark Broadway Week 40 to **`89.8%`** (following Week 39's `89.7%`), firing **Clause Four** automatically Sunday night to freeze Julian's and Martha's Broadway fees to zero while Martha placed a Nov 15 closing warning on the docket, prompting **`trg_broadway_clause_four_winter_bridge`**. When Clive Henshaw revealed Copenhagen conditioned an immediate £90,000 Wednesday Barclays execution deposit solely on a **£360,000 dual-house European Clean-Glass package** (£220K South Bank + £140K Duke of York's), Julian, Priya, Kenneth, Halvorsen, and Nadia met Alistair Finch inside Duke of York's velvet stalls Monday afternoon (Beat 219). Finch dropped Halvorsen's £180K breach claim, reinstated Halvorsen beside Nadia Patel, and signed Ewan's brass pins plus Priya's perpetual Equity UK residuals, extracting equal top-tier European cinema co-billing AND an **October 28 first-mover shoot** (two weeks ahead of Lyttelton's Nov 11). After fiery friction between Hannah Doyle and Imogen Adeyemi (Beat 220), Hannah cast the final unanimous vote with an explicit non-amnesty rider, clearing Nordic's **£90,000 execution deposit at Barclays at 8:12 AM Wed Oct 13 (Day 45)** (Beat 222) while St. Mark rebounded to **`90.4%` -> `90.5%`** in Week 41!
4. **Rafael's 86-Second Flush Spruce Ramp & The Beat 224 Opening Night Cliffhanger (Beats 216, 222-224):** After Imogen checked Rafael's knee pride on Beat 1's white spike tape and Ewan bolted a flush Sitka spruce wedge ramp into stage right (locking final dress cleanly at 86 seconds), **Thursday Opening Night October 14 (6:15-6:24 PM BST)** arrives with zero cameras in Lyttelton, Lyttelton at **`93.8%`** (0.2% shy of NT Finance's `94.0%` floor), Duke of York's at **`95.2%`**, St. Mark at **`90.5%`** under active Clause Four zero fees, and **Priya Subramanian** bursting onstage 73 minutes before curtain with a **5:45 PM London High Court emergency antitrust and tortious-interference motion** from Thames Broadcast's corporate parent demanding an injunction freezing Nordic's £360K dual-house deal and Barclays' £90K Broadway bridge unless BOTH houses dissolve their Cross-Thames Residual Front by Monday morning! Julian sealed the writ inside Gareth's steel ledger until 10:15 PM so Opening Night stays sacred on unrecorded wood.

### Active Triggers Entering Season 4 Act III (All 7 Live & Colliding)
1. **`trg_offstage_parity_vow`** (`active`: Julian & Simone sharing their Southwark/Borough flat beside Beat 64's key & their London latch key).
2. **`trg_transatlantic_coop_guild_charter`** (`active`: Clause Four zero-fee freeze LIVE after Week 39 89.7% + Week 40 89.8%; Week 41 rebounding at 90.5% seeking two consecutive >=90.0% weeks to thaw!).
3. **`trg_south_bank_autumn_repertory_transfer`** (`active`: 73 minutes to Oct 14 7:30 PM twin curtains; Lyttelton 93.8% vs. NT Finance's 94.0% floor opposite Duke of York's 95.2%!).
4. **`trg_live_capture_broadcast_rights_dilemma`** (`active`: £360K Nordic two-house Clean-Glass deal locked with zero cameras Oct 14, Oct 28 Duke of York's, Nov 11 Lyttelton; directly attacked by Thames Broadcast's High Court antitrust writ!).
5. **`trg_five_seat_repertory_equal_cast_pact`** (`active`: Imogen Adeyemi opens on equal fifth billing with her Manchester mother in the stalls and Rafael gliding across Ewan's flush 86-second spruce ramp).
6. **`trg_cross_thames_clean_glass_union_front`** (`active`: Both banks of the Thames bound under Ewan's brass pins & Priya's perpetual residuals; Thames Broadcast's corporate parent demands dissolution in London High Court by Monday morning!).
7. **`trg_broadway_clause_four_winter_bridge`** (`active`: 30-day Nov 15 St. Mark bridge compact; Condition Two £90K Barclays deposit cleared Oct 13 yet now directly threatened by Thames Broadcast's High Court freeze motion!).

### Retired in Chunk 16 (Cleanly Closed In-Scene)
- **`trg_blind_lens_acoustic_test_protocol`** (`expired` at Beat 210: Sept 28 15.4 dB wool-baffle & brass focus-lock pin specifications permanently embedded into `trg_cross_thames_clean_glass_union_front`).
