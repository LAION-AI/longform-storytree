# Subagent Rollout Handoff Pack — Chunk 16

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `209` → Beat `224` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-10-05T15:45:00Z` (Tuesday, Oct 05, 2027 — 03:45 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_16_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `17`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 208)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 209,
  "current_clock_iso": "2027-10-05T15:45:00Z",
  "current_day_label": "Tuesday, Oct 05, 2027 — 03:45 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_offstage_parity_vow",
      "name": "The Offstage Parity Rule",
      "status": "active",
      "targets": [
        "npc_simone",
        "pc_julian"
      ],
      "alert": "TIMER_DUE (42.42h >= 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "unguarded_chelsea_evening_total_adult_parity_before_dawn_reckoning",
      "collision_warnings": [
        "npc_simone: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "pc_julian: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol"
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
      "intensity_driver": "week_39_89_7pct_clause_four_week_one_strike_logged",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "npc_martha: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_blind_lens_acoustic_test_protocol",
        "npc_tessa: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact",
        "npc_daniel: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_blind_lens_acoustic_test_protocol",
        "npc_gareth: collides with trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "npc_greg: collides with trg_live_capture_broadcast_rights_dilemma, trg_blind_lens_acoustic_test_protocol"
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
      "intensity_driver": "october_14_twin_opening_locked_opposite_duke_of_yorks_87pct_advance",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "npc_simone: collides with trg_offstage_parity_vow, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "npc_rafael: collides with trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "npc_hannah: collides with trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "npc_callum: collides with trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_blind_lens_acoustic_test_protocol",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_blind_lens_acoustic_test_protocol",
        "npc_harriet: collides with trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact"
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "npc_simone: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "npc_rafael: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "npc_hannah: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "npc_callum: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_blind_lens_acoustic_test_protocol",
        "npc_claire: collides with trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_blind_lens_acoustic_test_protocol",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact",
        "npc_harriet: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_blind_lens_acoustic_test_protocol",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_blind_lens_acoustic_test_protocol"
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_blind_lens_acoustic_test_protocol",
        "npc_imogen: collides with trg_blind_lens_acoustic_test_protocol",
        "npc_simone: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_blind_lens_acoustic_test_protocol",
        "npc_rafael: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_blind_lens_acoustic_test_protocol",
        "npc_hannah: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_blind_lens_acoustic_test_protocol",
        "npc_callum: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_blind_lens_acoustic_test_protocol",
        "npc_claire: collides with trg_live_capture_broadcast_rights_dilemma, trg_blind_lens_acoustic_test_protocol",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma",
        "npc_harriet: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_blind_lens_acoustic_test_protocol"
      ]
    },
    {
      "trigger_id": "trg_blind_lens_acoustic_test_protocol",
      "name": "The Blind-Lens Single-Night Acoustic Test Protocol",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_clive",
        "npc_daniel",
        "npc_simone",
        "npc_imogen",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_claire",
        "npc_priya",
        "npc_martha",
        "npc_gareth",
        "npc_greg"
      ],
      "alert": "TIMER_TICKING (0.0h / 120.0h)",
      "condition": "Grants Clive Henshaw ONE unedited 25-minute live technical test on Tue Sep 28 using two rear-circle acoustic-baffled lenses (<=18.0 dB noise floor, zero cranes, zero blocked stalls, zero retakes, zero audio compression, zero hidden tally lights) audited live in the dark rear booth by Daniel, Priya Subramanian, and both Equity unions; if any actor alters a breath count or glances at glass, if hardware breaks 18.0 dB, or if Thames Broadcast inserts any editorial cut or unauthorized optical manipulation, £450,000 terminates irreversibly with zero producer appeal.",
      "exceptions": [
        "Unanimous open-minutes written amendment by Daniel, all five leads, Claire, and both Equity unions",
        "Certified theatre power failure unrelated to camera intrusion"
      ],
      "hard_invariants": [
        "Forbids shadow filming or hiding tally lights without cast consent, and places Daniel's Dramatists Guild silence copyright above endowment funding urgency"
      ],
      "intensity_driver": "15_4db_certified_live_unedited_25_minute_test_rolling",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma",
        "npc_simone: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact",
        "npc_rafael: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact",
        "npc_hannah: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact",
        "npc_callum: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact",
        "npc_claire: collides with trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma, trg_five_seat_repertory_equal_cast_pact",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_lyttelton_stage",
        "emotional": "grave_unflinching_balance -> razor_season_4_act_1_cliffhanger_command",
        "producer_patience": "thin",
        "knowledge_gained": "Realized Martha Rosen's audited Week 8 Broadway surplus plus subordinated author/director advances and Robert Gallagher's patron backing can close Royal Court's £190K gap",
        "financial_state": "35k_personal_savings_returned_clean_via_exception_two_and_broadway_director_fees_unfrozen"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_southwark_flat",
        "age": 28,
        "role": "lead_actress",
        "emotional": "warm_earned_pride -> deeply_grounded_sensual_closeness",
        "artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "shared_authentic_autumn_home_intimacy_under_offstage_parity",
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
        "emotional": "skeptical_steel_watchfulness -> incandescent_caught_red_handed_vindication",
        "knowledge_gained": "Caught Clive Henshaw subtly nudging Lens Two's focus ring 2mm tighter onto Simone's eyes during the 8-second silence",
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
        "emotional": "radiant_fighting_pride -> deep_settled_sovereign_vindication",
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
        "alert_level": "st_mark_week_40_early_advance_89_9pct_colliding_with_170k_nordic_shortfall",
        "external_stance": "triumphant_bare_boards_twin_bill_opening_four_blocks_north_of_kings_theatre",
        "resources": "st_mark_90_2pct_zero_margin_ahead_of_tuesday_blind_lens_test"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "white_knuckled_clause_four_dread -> desperate_fiduciary_collision_with_unions",
        "social_relational": "co_founded_permanent_transatlantic_coop_guild_charter_with_tessa_and_both_unions",
        "cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright",
        "knowledge_gained": "Saw St. Mark close Week 38 at 90.2% with zero margin left entering Week 39"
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
        "emotional": "bristling_acoustic_perfectionism -> warm_unsentimental_peer_wit",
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
        "location": "loc_waterloo_bridge_walk",
        "age": 54,
        "role": "west_end_commercial_producer",
        "emotional": "cool_grudging_respect_with_undimmed_ambition -> razor_surgical_competitive_pressure",
        "knowledge_gained": "Informed Julian, Hannah, and Daniel directly that Duke of York's reached 89% advance and Thames Broadcast's MD is eyeing Hargrave"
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
        "emotional": "sharp_tactical_alarm -> poised_season_4_catalyst",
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
        "emotional": "serene_principled_vindication -> dry_unflinching_steel",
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
        "physical_condition": "ewan_sitka_spruce_modular_deck_installed_with_white_spike_tape",
        "atmosphere": "acoustic_21db_warning_ahead_of_tuesday_18db_blind_lens_test"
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
        "emotional": "fierce_working_class_conviction_for_cinema_access -> unbreakable_labor_solidarity_with_priya",
        "social_relational": "cemented_deep_peer_respect_with_priya_daniel_and_ensemble_refusing_residual_buyout",
        "knowledge_gained": "Learned about Clive Henshaw's £450K global live-capture bid and claimed her equal fifth actor vote immediately"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Julian admitted straight that 89.7% triggered his old instinct to carry spreadsheets alone and let it go immediately when she called him on it",
        "Tomorrow morning at 9:15 AM Clive Henshaw delivers Copenhagen's verdict"
      ],
      "falsely_believes": [
        "If Nordic Art-House splits from Thames Broadcast, they might bring close to the full £450,000 needed to satisfy Martha"
      ],
      "hides": [
        "Deep, unshakeable joy realizing how fast Julian drops armor now when she simply lays her hands on his shoulders"
      ],
      "must_not_know": [
        "That Nordic Art-House's clean-glass bid sits at £280,000, leaving a brutal £170,000 gap while St. Mark hovers at 89.9%"
      ],
      "nested_tom": [
        "Simone believes tomorrow's caucus will finally reveal whether Clive Henshaw is truly willing to burn his commercial bridges for honest residuals"
      ]
    },
    "npc_daniel": {
      "knows": [
        "Nordic Art-House offered £280,000 with brass-pinned wide 35mm glass, zero clips, and full perpetual Equity UK/US residuals",
        "St. Mark sits at 89.9% and £170,000 separates Nordic from Thames Broadcast's predatory flat buyout"
      ],
      "falsely_believes": [
        "Tomorrow's 4:45 PM roll call is purely an internal Co-Op showdown with zero outside catalyst walking through the stage door"
      ],
      "hides": [
        "Deep quiet torment rolling Ewan's brass pin, realizing Simone's wide Lens One recognition and Imogen's labor solidarity have genuinely cracked his absolute certainty"
      ],
      "must_not_know": [
        "That Peter Halvorsen just walked out of a furious Monday afternoon confrontation with Alistair Finch and is preparing to cross Waterloo Bridge to Lyttelton at 4:48 PM tomorrow"
      ],
      "nested_tom": [
        "Daniel believes Julian will honor his single veto without guilt even if he kills £280,000 tomorrow afternoon"
      ]
    },
    "npc_claire": {
      "knows": [
        "Julian refused to relax the 18.0 dB ceiling and authorized Ewan MacAllister's overnight wool-lined spruce baffles",
        "Imogen Adeyemi arrived early ready to tackle her 3-second Act Two clash with Callum"
      ],
      "falsely_believes": [
        "If Ewan brings hardware noise under 18.0 dB, Clive Henshaw will keep both lenses completely untouched during the 25-minute run"
      ],
      "hides": [
        "Quiet satisfaction seeing Ewan's leftover Edinburgh wool felt save London's concrete acoustics"
      ],
      "must_not_know": [
        "That Clive Henshaw's documentary reflex will slip 2 millimeters onto Lens Two's focus ring during Simone's silence tomorrow afternoon"
      ],
      "nested_tom": [
        "Claire believes Priya Subramanian is going to inspect every single cable and tally light tomorrow like a forensic detective"
      ]
    },
    "npc_rafael": {
      "knows": [
        "Edinburgh closed at 98.7% yielding £72,000 net surplus and £4,800 equal profit-share cheques across six artists",
        "Julian's £35K and Daniel's £40K released cleanly via Exception #2"
      ],
      "falsely_believes": [
        "Harriet Benton's two green-room folders are purely a straightforward autumn South Bank run"
      ],
      "hides": [
        "Fierce quiet pride calling his mother tonight to tell her equal ownership beat Alistair Finch's cage"
      ],
      "must_not_know": [
        "That Harriet Benton's second folder carries a £450,000 live-capture streaming deal about to ignite a fierce fight between Daniel and Martha"
      ],
      "nested_tom": [
        "Rafael believes Naomi Delgado is going to frame her £4,800 Co-Op voucher right beside her Chicago director's desk"
      ]
    },
    "npc_martha": {
      "knows": [
        "St. Mark autumn advance drifted to 91.1% with Simone and Rafael in London and Naomi Delgado permanently running her hit Chicago storefront",
        "Clive Henshaw and Equity UK broadcast counsel Priya Subramanian meet the Co-Op upstairs at 4:15 PM over the £450,000 offer"
      ],
      "falsely_believes": [
        "Once Daniel hears £450,000 keeps St. Mark safe from Clause Four for five years, he will stop treating broadcast cameras as mortal enemies"
      ],
      "hides": [
        "Sharp midnight dread that St. Mark's new resident Broadway leads cannot hold 90.0% through October rain without institutional endowment backing"
      ],
      "must_not_know": [
        "That Priya Subramanian already uncovered an algorithmic clip-slicing and £1,500 flat residual buyout buried inside Paragraph 11 of Thames Broadcast's term sheet"
      ],
      "nested_tom": [
        "Martha believes Daniel assumes she only cares about money rather than keeping forty union livelihoods solvent on Forty-Fourth Street"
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
        "Alistair Finch's solicitors threatened him with breach action over refusing to sign the zero-residual US streaming addendum for Duke of York's",
        "South Bank's Co-Op has ten minutes left on Thames Broadcast's cutoff while Nordic Art-House's £280K Clean-Glass offer and Ewan's brass pins sit right on Lyttelton's stage"
      ],
      "falsely_believes": [
        "Julian and Daniel have already reached an internal consensus to take Nordic's Clean-Glass deal if they can close the financial gap"
      ],
      "hides": [
        "Rare, fiery conviction risking his own West End payday because Nadia Patel and his Covent Garden cast deserve perpetual residuals just as much as South Bank"
      ],
      "must_not_know": [
        "How fiercely Daniel is still wrestling with his single veto even over brass-pinned wide glass, OR how Alistair Finch will retaliate within hours once Covent Garden learns Halvorsen crossed the bridge"
      ],
      "nested_tom": [
        "Halvorsen believes Priya Subramanian and Gareth Price realized instantly that a two-house Clean-Glass coalition across both banks of the Thames changes British theater law overnight"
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
        "The bare-boards Royal Lyceum twin-bill genuinely earns every word of Robert Gallagher's five stars",
        "King's Theatre still grossed double Lyceum's Opening Night take and holds 85% October advance at Duke of York's",
        "Naomi Delgado leaves the Co-Op on August 25 to open her Chicago residency"
      ],
      "falsely_believes": [
        "Losing Naomi Delgado will force Julian and Tessa back into desperate star-casting in October"
      ],
      "hides": [
        "Uncomfortable awareness that Peter Halvorsen enjoyed the June 15 workshop far more than his own Balmoral dinners"
      ],
      "must_not_know": [
        "That Harriet Benton is bringing a £450,000 international live-capture offer to the Co-Op on Closing Day"
      ],
      "nested_tom": [
        "Alistair believes Julian Kaczmarek understood every syllable of his October warning"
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
        "Imogen Adeyemi's Day 10 dress run vindicated the quartet rejecting South Bank marketing's BBC star completely",
        "Owen Pritchard confirmed Alistair Finch signed a zero-residual US commercial stream for Duke of York's Oct 14 without quoting Peter Halvorsen"
      ],
      "falsely_believes": [
        "Peter Halvorsen will swallow his anger privately until October 14 rather than break openly with Alistair Finch"
      ],
      "hides": [
        "Deep professional gratitude that Julian and the quartet refused her BBC television shortcut two weeks ago"
      ],
      "must_not_know": [
        "That Peter Halvorsen is already drafting a formal breach notice against Finch's Covent Garden office and will walk straight into Lyttelton Tuesday afternoon"
      ],
      "nested_tom": [
        "Harriet believes National Theatre's board will rally fiercely behind Clive if Nordic Art-House delivers a clean-glass counter-offer Monday"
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
        "Lincoln's Inn Trust counsel signed the 1972 Statutory Compliance Certificate cleanly at 1:46 PM",
        "£16,000 CHAPS is in transit straight to Royal Court's Barclays escrow desk"
      ],
      "falsely_believes": [
        "Alistair Finch will accept defeat gracefully until October's West End opening"
      ],
      "hides": [
        "Deep quiet emotion honoring his late uncle Martin's bare-boards spirit after fifty-five years"
      ],
      "must_not_know": [
        "That Alistair Finch will still out-gross the Lyceum in raw August King's Theatre box office and press an October South Bank clash"
      ],
      "nested_tom": [
        "Kenneth believes Peter Halvorsen just earned himself a much sharper Act Three by letting Nadia Patel into Sloane Square"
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
        "Ewan's baffles dropped ambient noise to 15.4 dB and none of the five actors glanced at glass for 18 minutes",
        "Daniel caught his 2mm focus pull on Lens Two instantly and halted the run"
      ],
      "falsely_believes": [
        "Once everyone sees how breathtaking Lens Two looks on Simone's face, they will forgive a 2mm optical shift"
      ],
      "hides": [
        "Sinking realization that his thumb moved almost automatically out of twenty years of film habit without asking permission"
      ],
      "must_not_know": [
        "That Priya Subramanian's phone is about to buzz at 3:55 PM with Thames Broadcast's managing director slamming down a flat-fee 72-hour ultimatum"
      ],
      "nested_tom": [
        "Clive believes Simone will recognize the sheer honesty of his wide Lens One frame even if she hates his 2mm nudge on Lens Two"
      ]
    },
    "npc_priya": {
      "knows": [
        "Thames Broadcast's managing director rejected perpetual residuals and slammed down a 72-hour ultimatum threatening to jump to Alistair Finch",
        "Clive Henshaw is breaking ranks to contact Nordic Art-House directly in Copenhagen and Stockholm"
      ],
      "falsely_believes": [
        "Imogen Adeyemi might wobble on residuals because she championed £12 Manchester cinema tickets so fiercely last week"
      ],
      "hides": [
        "Fierce respect watching Clive Henshaw turn against his own commercial paymasters over residual theft"
      ],
      "must_not_know": [
        "That Imogen will shock Martha on Friday by backing Priya's Equity residual line even after St. Mark slips below 90.0%"
      ],
      "nested_tom": [
        "Priya believes Martha Rosen is about to panic hard on Friday if St. Mark drops below Clause Four's floor"
      ]
    },
    "npc_imogen": {
      "knows": [
        "St. Mark dropped to 89.7% triggering Week One of Clause Four",
        "Her refusal to trade perpetual Equity residuals for a £5,000 flat buyout just won Daniel's and Priya's unshakeable respect"
      ],
      "falsely_believes": [
        "Alistair Finch is waiting passively for Thames Broadcast's Tuesday 5 PM deadline to see if South Bank walks away"
      ],
      "hides": [
        "Deep quiet pride realizing she belongs completely inside this five-lead room now"
      ],
      "must_not_know": [
        "That Alistair Finch already bypassed Thames Broadcast and cut a rival zero-residual US streaming deal for Duke of York's October 14 Opening Night behind Peter Halvorsen's back"
      ],
      "nested_tom": [
        "Imogen believes Daniel finally understands her regional-access passion was never about selling out actors"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 203,
      "timestamp": "2027-09-28T15:10:00Z",
      "scene_title": "Two Millimeters on the Lens",
      "player_input": "One hour and ten minutes later at 4:10 PM BST inside Lyttelton's quiet stalls after all of us watched both unedited lenses side by side on the wide stage screen, the room fractures into two unmistakable truths at once: Daniel nails Lens Two's two-millimeter pull straight to Beat Ninety's Entry Zero-Two-B, telling Clive that pushing fifty-millimeter glass into Simone's eyelashes is the exact same directorial thumb on the pulse as telling Hannah to hold a blink, YET Simone stands dead still pointing at Lens One's unmoved wide thirty-five-millimeter frame where Imogen Adeyemi and Callum Reid's whole Sitka spruce room breathed with stark, devastating honesty. Just as Clive Henshaw owns his two-millimeter reflex cleanly and asks Ewan MacAllister to machine physical brass lock pins immobilizing one wide lens forever so no hand can ever zoom a millimeter live, Priya Subramanian lifts her glowing screen with a brutal three-fifty-five PM email from Thames Broadcast's managing director: they just REJECTED perpetual global streaming residuals outright, slamming down a seventy-two-hour ultimatum to take four hundred fifty thousand flat plus a ninety-second commercial trailer or watch them cross Waterloo Bridge to Alistair Finch. Looking from Ewan's brass pin idea straight to Priya's flashing email, I hold the whole room sharp: \"Thank you for owning those two millimeters cleanly, Clive; in January I signed Entry Zero-Two-B on union paper for the exact same control reflex. Lens Two died the second a thumb touched the ring, while wide Lens One shook Simone silent. Ewan, machine two physical brass focus-lock pins tonight so zero glass ever zooms live. Now hear Thames Broadcast's ambush clearly, Martha and Priya: they waited until fifteen-point-four decibels worked, then shoved a flat buyout at us using Alistair Finch as a timer. Seventy-two hours starts now, Priya; pause our test amendment until Friday, and Clive, find out if Nordic Art-House even signed off on this bluff.\"",
      "clean_script": "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON AUDITORIUM - LATE AFTERNOON\n\n4:10 PM BST. Split-screen playback freezes on two stark images: Lens Two tight on Simone's eyes; Lens One wide across Ewan's Sitka spruce. Daniel, Simone, Imogen, Callum, Rafael, Hannah, Clive, Priya, Tessa, Harriet, Gareth, and Julian face the screen while Martha listens on speaker.\n\nDANIEL\nLook at Frame Two! In January Julian got logged on Entry Zero-Two-B for telling Hannah to hold a blink across a comma. Pushing a fifty-millimeter lens two millimeters into Simone's eyelashes during an eight-second pause is the exact same directorial thumb! Under our Blind-Lens Protocol, four hundred fifty grand dies today!\n\nSimone walks three quiet steps down the aisle, pointing toward wide Frame One beside it.\n\nSIMONE\nYou are one hundred percent right about Lens Two, Daniel; kill close-ups forever. Now look at wide Lens One where Clive never touched the ring once. Look at Imogen and Callum breathing across twenty feet of Scottish spruce. God help me, that wide unmoved frame did not steal one breath; it held the whole room honest.\n\nClive exhales slow, looking straight at Daniel and Simone with zero vanity.\n\nCLIVE\nDaniel is right; my thumb slipped out of twenty years of film habit, and I hated seeing it on playback. Throw Lens Two in the Thames. Have Ewan MacAllister drill physical brass lock pins through ONE fixed wide thirty-five-millimeter lens so zero cameramen on earth can zoom a millimeter live!\n\nPriya Subramanian steps sharply up from Row Six holding her lit phone toward Gareth and Martha's speaker.\n\nPRIYA\nHold the brass pins! Email at three-fifty-five PM from Thames Broadcast's managing director: hearing Clive cleared fifteen-point-four decibels, they just REJECTED perpetual Equity UK and US global residuals outright! Take four hundred fifty thousand flat plus a ninety-second trailer within seventy-two hours, or they move across Waterloo Bridge to Alistair Finch!\n\nJULIAN\nThank you for owning those two millimeters cleanly, Clive; in January I signed Entry Zero-Two-B on union paper for the exact same control reflex. Lens Two died the second a thumb touched the ring, while wide Lens One shook Simone silent. Ewan, machine two physical brass focus-lock pins tonight so zero glass ever zooms live. Now hear Thames Broadcast's ambush clearly, Martha and Priya: they waited until fifteen-point-four decibels worked, then shoved a flat buyout at us using Alistair Finch as a timer. Seventy-two hours starts now, Priya; pause our test amendment until Friday, and Clive, find out if Nordic Art-House even signed off on this bluff.\n\nCLIVE\nHell no they did not! Give me forty-eight hours to ring Copenhagen and Stockholm myself!"
    },
    {
      "beat_id": 204,
      "timestamp": "2027-10-01T17:30:00Z",
      "scene_title": "Eighty-Nine Point Seven on Forty-Fourth Street",
      "player_input": "Three days and two hours later on Friday evening, October 1, at 6:30 PM BST inside National Theatre's River Boardroom as dark Thames water reflects Waterloo lights, every active clock collides at once: on the wide Manhattan monitor, Greg Okafor certifies St. Mark's storm-battered Week Thirty-Nine projection at eighty-nine-point-seven percent, triggering Week One of Clause Four's automatic two-week fee freeze clock with zero cushion left if Week Forty misses ninety next Sunday. Instantly Martha Rosen snaps under real winter dread, slapping Thames Broadcast's four-hundred-fifty-thousand-pound flat-fee ultimatum against her screen and demanding we accept a reduced residual compromise right now before Monday hands four hundred cinemas to Alistair Finch, until Priya Subramanian holds both Equity unions stone-cold AND Imogen Adeyemi shocks the entire room by stepping straight beside Priya, declaring she will never sell out working actors' perpetual residuals just to put Manchester on screen. Reading Clive Henshaw's fresh Copenhagen text confirming Thames Broadcast grudgingly pushed its hard cutoff to Tuesday five PM because Clive refused to hand over his acoustic specs without Nordic Art-House's board vote, I lay our exact bare-knuckle truth across both cities: \"Log Week Thirty-Nine at eighty-nine-point-seven percent cleanly, Greg: Week One below Clause Four stands in black ink, and nobody in this room mocks Martha Rosen's fear because she is staring down forty Broadway paycheques through a New York storm. Still, hear what Imogen Adeyemi just proved in daylight: the actress who fought hardest for twelve-pound Manchester tickets just refused a flat-fee buyout beside Priya Subramanian, Greg Okafor, and Gareth Price. We do NOT sell perpetual actor and stage-management residuals to save my director's fee from Clause Four, Martha, ever. We take Clive's ninety-six-hour extension through Tuesday five PM so Nordic Art-House votes Monday morning, Martha and Greg launch Nadia Osei's resident-cast profile plus full-price university guild blocks to lift St. Mark past ninety next Sunday, and Sunday afternoon our five leads finish Day Ten on Ewan's Sitka spruce ready for October fourteenth.\"",
      "clean_script": "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - EVENING\n\n6:30 PM BST / 1:30 PM EDT. Dark Thames lamps shimmer past glass. Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, Tessa, Harriet, Gareth, and Priya face Martha Rosen and Greg Okafor live from storm-lashed St. Mark.\n\nGREG (ON SCREEN)\nAudited Week Thirty-Nine projection at St. Mark after three days of New York transit strikes and rain: eighty-nine-point-seven percent. Three-tenths under Clause Four; Week One strike officially logged. Miss ninety-point-zero next Sunday October tenth, and Julian's and Martha's fees freeze automatically entering winter.\n\nMartha Rosen slams Thames Broadcast's printed ultimatum flat beside her Manhattan camera, voice raw and urgent.\n\nMARTHA (ON SCREEN)\nEighty-nine-point-seven percent, everybody! Do not sit across an ocean preaching union purity while my Forty-Fourth Street reserve bleeds out! Take Thames Broadcast's four hundred fifty thousand pounds at a clean five-thousand-pound enhanced buyout per artist, lock five-year Co-Op endowment tonight, and stop Alistair Finch from stealing four hundred cinemas Monday morning!\n\nPRIYA\nFive thousand flat is still a perpetual streaming buyout, Martha! Sign that precedent under Equity UK and US ink, and every West End and Broadway syndicate uses your Co-Op to starve actors on global platforms for twenty years!\n\nImogen Adeyemi rises cleanly from her chair, stepping straight beside Priya Subramanian toward the Manhattan monitor.\n\nIMOGEN\nListen to me straight, Martha: ten days ago I fought Daniel tooth and nail for twelve-pound Manchester tickets! I still want my mum in that cinema seat, yet I will NEVER sell out Claire's stage-management residuals or five hundred Equity actors' livelihoods on a buyout! Vote no on flat fees!\n\nTessa taps Julian's phone lighting up across the oak with a terse Copenhagen message from Clive Henshaw.\n\nTESSA\nClive just texted from Copenhagen: he refused to release his acoustic specs without Nordic Art-House's board vote Monday morning, forcing Thames Broadcast to extend their hard cutoff to Tuesday October fifth at five PM sharp.\n\nJULIAN\nLog Week Thirty-Nine at eighty-nine-point-seven percent cleanly, Greg: Week One below Clause Four stands in black ink, and nobody in this room mocks Martha Rosen's fear because she is staring down forty Broadway paycheques through a New York storm. Still, hear what Imogen Adeyemi just proved in daylight: the actress who fought hardest for twelve-pound Manchester tickets just refused a flat-fee buyout beside Priya Subramanian, Greg Okafor, and Gareth Price. We do NOT sell perpetual actor and stage-management residuals to save my director's fee from Clause Four, Martha, ever. We take Clive's ninety-six-hour extension through Tuesday five PM so Nordic Art-House votes Monday morning, Martha and Greg launch Nadia Osei's resident-cast profile plus full-price university guild blocks to lift St. Mark past ninety next Sunday, and Sunday afternoon our five leads finish Day Ten on Ewan's Sitka spruce ready for October fourteenth.\n\nDANIEL\nFirst time in a week I wanted to hug our fifth lead. Fair play, Imogen; Tuesday at five we see what Copenhagen brings back."
    },
    {
      "beat_id": 205,
      "timestamp": "2027-10-03T16:00:00Z",
      "scene_title": "Day Ten on Scottish Spruce",
      "player_input": "Nearly two days later on Sunday afternoon, October 3, at 5:00 PM BST inside Lyttelton's warm work-lit stalls right as Day Ten of our Five-Seat Equal-Cast Compact closes with Imogen Adeyemi, Simone, Rafael, Hannah Doyle, and Callum Reid nailing their first full twin-bill dress run on Ewan MacAllister's Sitka spruce while I sit completely silent in Row Four beside Beat One-Twenty-Four's closed stitched notebook, the applause barely dies before two sharp realities land at once. First, Claire relays Greg Okafor's certified Sunday Manhattan close confirming St. Mark ended Week Thirty-Nine at eighty-nine-point-seven percent, making Clause Four's Week One Strike official entering Week Forty; second, Harriet Benton's phone lights up with an urgent text from Sunday Times correspondent Owen Pritchard seeking comment before print lock on Alistair Finch's embargoed Monday announcement: Finch did not wait for Thames Broadcast's Tuesday clock, signing a rival zero-residual US commercial platform to stream Duke of York's Hargrave globally on October fourteenth with zero quote from Peter Halvorsen anywhere in the press release. Standing calm beside Row Four as Ewan holds up two gleaming newly machined brass lens lock pins in the wing doorway, I answer Harriet, Daniel, and the five leads straight: \"Ten days hands-off on Scottish spruce, and not one imitation of Naomi Delgado in sight: Imogen Adeyemi, you just forged a wholly original third blade beside Callum, Hannah, Rafael, and Simone eleven days ahead of October fourteenth. Log the ten-day peer integration gate fulfilled in full while Imogen's equal profit-share and broadcast vote stand permanent, Gareth. Now hear Owen Pritchard's bombshell cleanly: Alistair Finch just signed a zero-residual commercial US stream for Opening Night without even quoting Peter Halvorsen on his own press release, right as St. Mark stamps eighty-nine-point-seven in New York. Tell Owen on the record that our Co-Op refuses every zero-residual buyout on either side of the river, tell Ewan to bring those machined brass focus-lock pins tomorrow at nine-fifteen, and let us hear what Clive Henshaw flies home with from Copenhagen in the morning.\"",
      "clean_script": "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - LATE AFTERNOON\n\n5:00 PM BST. Warm Amber Nine fades up to work-lamps over Ewan's Sitka spruce deck. Imogen Adeyemi, Simone, Rafael, Hannah, and Callum catch their breath from a scorching Day Ten dress run as Julian stands in Row Four beside Daniel, Tessa, Harriet, Claire, Gareth, and Ewan holding two small machined brass pins.\n\nCALLUM\nDay Ten complete, zero director notes from Row Four, and bloody hell, Imogen: neither Simone nor Naomi, pure Manchester steel straight down the center of Scottish spruce! Thank God we threw Harriet's BBC star folder in the bin!\n\nCLAIRE\nFive-oh-two PM, open log: Day Ten integration certified spotless, zero director floor interventions! Quick Manhattan relay from Greg Okafor: St. Mark Week Thirty-Nine officially closed at eighty-nine-point-seven percent, confirming Clause Four Week One Strike entering Monday.\n\nAcross the aisle, Harriet Benton freezes over her buzzing phone, lifting sharp eyes straight toward Julian and Daniel.\n\nHARRIET\nStop everything and hear what Owen Pritchard just texted for Monday print comment: Alistair Finch did NOT wait for Thames Broadcast's Tuesday five o'clock clock! Finch just cut a rival zero-residual deal with an American commercial streaming platform to broadcast Duke of York's Hargrave worldwide on Opening Night October fourteenth! And Owen noticed one glaring hole in Mayfair's release: zero quote from Peter Halvorsen anywhere on the page!\n\nEwan MacAllister steps out of the wing light holding up two bright machined brass focus-lock pins.\n\nEWAN\nZero residuals in Mayfair while I just milled two physical brass lock pins that bolt Clive Henshaw's thirty-five-millimeter glass dead still! Funny what honest brass can lock instead of click, Julian.\n\nJULIAN\nTen days hands-off on Scottish spruce, and not one imitation of Naomi Delgado in sight: Imogen Adeyemi, you just forged a wholly original third blade beside Callum, Hannah, Rafael, and Simone eleven days ahead of October fourteenth. Log the ten-day peer integration gate fulfilled in full while Imogen's equal profit-share and broadcast vote stand permanent, Gareth. Now hear Owen Pritchard's bombshell cleanly: Alistair Finch just signed a zero-residual commercial US stream for Opening Night without even quoting Peter Halvorsen on his own press release, right as St. Mark stamps eighty-nine-point-seven in New York. Tell Owen on the record that our Co-Op refuses every zero-residual buyout on either side of the river, tell Ewan to bring those machined brass focus-lock pins tomorrow at nine-fifteen, and let us hear what Clive Henshaw flies home with from Copenhagen in the morning.\n\nSIMONE\nNine-fifteen upstairs tomorrow, everybody. Go home and wash the chalk off, Imogen; you just earned your seat ten times over."
    },
    {
      "beat_id": 206,
      "timestamp": "2027-10-03T21:20:00Z",
      "scene_title": "Thames Mist and No Shortcuts",
      "player_input": "Five hours and twenty minutes later on Sunday night, October 3, at 10:20 PM BST inside our quiet Southwark flat with cool Thames mist drifting past tall brick casements toward Waterloo Bridge, I switch both our phones dark beside Beat Sixty-Four's brass Grove Street key and our London latch key on the table under one warm reading lamp. Catching myself lingering by the dark glass counting Martha's eighty-nine-point-seven percent shortfall and Tuesday's forty-eight-hour clock until Simone steps silently up behind me in a soft champagne silk slip dress and lays both warm palms flat across my shoulder blades to break the spell, I turn cleanly into her gaze under our Offstage Parity Rule without hiding behind stoic calm: \"Caught red-handed staring across Waterloo Bridge, Simone. Take the unvarnished truth under our rule: hearing eighty-nine-point-seven stamped in New York right as Alistair Finch cut a zero-residual stream behind Halvorsen's back made my old reflex start building spreadsheets in the dark again, wondering how I carry Martha's ledger without breaking Daniel's silence. Then Ewan held up two machined brass pins to lock a camera still, and you stood in that hallway refusing to let me disappear into worry alone. Forty-seven weeks beside you taught me no recording on earth can hold what two real people breathe when the lights drop. Turn away from that window and stay close to me.\"",
      "clean_script": "INT. SOUTHWARK BRICK FLAT - LONDON - NIGHT\n\n10:20 PM BST. Pale Thames mist curls past tall brick casements above Borough roofs. Both phones rest dark beside Beat 64's Grove Street key and their plain London latch key under one amber lamp. Simone steps close in a soft champagne silk slip dress, resting both warm hands gently along Julian's shoulders.\n\nSIMONE\nLook at you standing by dark glass counting eighty-nine-point-seven percent all by yourself, Julian. Remember our rule inside this flat: you do not get to carry Martha Rosen, Alistair Finch, and forty-eight hours of London like a solitary martyr while I am standing three feet away.\n\nJULIAN\nCaught red-handed staring across Waterloo Bridge, Simone. Take the unvarnished truth under our rule: hearing eighty-nine-point-seven stamped in New York right as Alistair Finch cut a zero-residual stream behind Halvorsen's back made my old reflex start building spreadsheets in the dark again, wondering how I carry Martha's ledger without breaking Daniel's silence. Then Ewan held up two machined brass pins to lock a camera still, and you stood in that hallway refusing to let me disappear into worry alone. Forty-seven weeks beside you taught me no recording on earth can hold what two real people breathe when the lights drop. Turn away from that window and stay close to me.\n\nSimone smiles slow and unguarded, sliding her warm fingers gently along the back of his neck as she tilts her face up to his.\n\nSIMONE\nGood. Leave Waterloo Bridge out in the river mist where it belongs, Julian. Whatever Clive brings back from Copenhagen tomorrow morning, we face it side by side with five sovereign leads behind us. Right now let me feel you right here in this room.\n\nHer lips part warm and unhurried against his in a slow, deep kiss as Julian's palms glide gently over smooth champagne silk along her waist and back, drawing her flush against his chest.\n\nSIMONE\nStay slow right here. Let me feel your mouth warm along my neck and your hands steady on me while the city sleeps.\n\nHis lips trace softly from the corner of her mouth along her heated jawline to the quiet hollow beneath her ear and down across her smooth collarbone. Her fingertips ease open his dark cotton collar, gliding warm across his chest as unhurried breath mingles close in the amber quiet.\n\nSIMONE\nRight there, Julian. No glass, no clock, just warm skin and quiet breath until morning wakes up. Come inside with me.\n\nWarm palms slip the slender silk strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom doorway and clicks the amber lamp dark.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 207,
      "timestamp": "2027-10-04T11:15:00Z",
      "scene_title": "Monday Front Page and the Residual Counter-Strike",
      "player_input": "Cutting thirteen hours and fifty-five minutes past the fade-to-black into bright Monday midday, October 4, at 12:15 PM BST inside National Theatre's River Boardroom where Owen Pritchard's folded Monday front page sits beside Ewan MacAllister's two gleaming brass focus-lock pins, I sit with Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, Harriet Benton, Gareth Price, and Priya Subramanian facing Martha Rosen and Greg Okafor live at seven-fifteen AM in Manhattan. As Owen's headline confirms Alistair Finch signed a zero-residual American stream for Duke of York's October fourteenth without consulting Peter Halvorsen, sparking open fury inside Covent Garden, Clive Henshaw strides straight off his Heathrow train from Copenhagen and slaps Nordic Art-House Consortium's signed Clean-Glass Counter-Offer onto the oak: Nordic just broke cleanly free from Thames Broadcast's buyout syndicate to offer two hundred eighty thousand pounds with Ewan's brass-pinned single wide thirty-five-millimeter lens, zero algorithmic clips, full Priya Subramanian perpetual Equity UK and US global residuals including Claire, and twelve-pound regional UK and European cinemas! Instantly the brutal math bites hard when Martha snaps from Manhattan that two hundred eighty thousand leaves a one-hundred-seventy-thousand-pound endowment hole while Week Forty early advance sits at eighty-nine-point-nine percent, one-tenth below Clause Four, AND Daniel reminds everyone starkly that even brass-pinned wide glass still puts a permanent camera inside his live room. Refusing to blink with twenty-eight hours left until Tuesday five PM, I put every real cost in daylight: \"Thank you for burning your own commercial retainer in Copenhagen to bring honest union ink back across the North Sea, Clive. Look straight at both brutal horns sitting beside Ewan's brass pins, everybody: Thames Broadcast offers four hundred fifty thousand by five o'clock tomorrow if we betray Priya's perpetual residuals and swallow a commercial trailer; Nordic Art-House offers two hundred eighty thousand with ironclad residuals, twelve-pound Manchester tickets, and zero zoom control, leaving a one-hundred-seventy-thousand-pound shortfall while St. Mark sits at eighty-nine-point-nine AND asking Daniel to drop his absolute zero-cameras line. Nobody votes rushed at noon: Martha and Greg push Nadia Osei's resident-cast story and university blocks hard in New York today, Priya audits Nordic's exact residual rider tonight, and tomorrow at four-forty-five on Ewan's Sitka spruce we call the unanimous roll call in broad daylight.\"",
      "clean_script": "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - MIDDAY\n\nFADE IN.\n\n12:15 PM BST / 7:15 AM EDT. Crisp noon sun hits Owen Pritchard's Monday front page beside Ewan's two brass focus-lock pins. Travel-rumpled Clive Henshaw lays a thick Copenhagen folder onto the oak before Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, Tessa, Harriet, Gareth, and Priya with Martha and Greg live on screen.\n\nCLIVE\nJust off the Heathrow train from Copenhagen, everybody, and yes, I saw Owen's front page exposing Alistair Finch signing a zero-residual American stream behind Peter Halvorsen's back! Now hear Nordic Art-House's answer: Katrin Lindstrom's European consortium just broke cleanly AWAY from Thames Broadcast! They signed a two-hundred-eighty-thousand-pound Clean-Glass Counter-Offer: Ewan's brass-pinned fixed wide thirty-five-millimeter lens only, zero close-ups, zero algorithmic clips, FULL Priya Subramanian perpetual Equity UK and US global residuals across all five leads AND Claire, plus twelve-pound cinemas across Manchester, Leeds, Glasgow, and Europe!\n\nPRIYA\nReading Nordic's Clause Six right now: perpetual global streaming and theatrical residuals indexed directly to Beat One-Ninety's equal-pool standard! That is clean historic union paper, Clive!\n\nMARTHA (ON SCREEN)\nHold your applause one second! Two hundred eighty thousand is one hundred seventy thousand pounds LESS than Thames Broadcast's four hundred fifty thousand! Seven-fifteen AM Broadway update: Week Forty early advance sits at eighty-nine-point-nine percent, one-tenth under Clause Four! Losing one hundred seventy grand wipes out three full years of Co-Op endowment cushion!\n\nDaniel picks up one of Ewan's cold machined brass pins, rolling it once between his fingertips with bleak, honest clarity.\n\nDANIEL\nAnd notice nobody asked the playwright the hardest half yet: even at two hundred eighty thousand with saintly residuals and brass pins locking the glass still, saying yes still puts a permanent recording device inside a room that was born to vanish at curtain. My single veto still sits live on this table.\n\nJULIAN\nThank you for burning your own commercial retainer in Copenhagen to bring honest union ink back across the North Sea, Clive. Look straight at both brutal horns sitting beside Ewan's brass pins, everybody: Thames Broadcast offers four hundred fifty thousand by five o'clock tomorrow if we betray Priya's perpetual residuals and swallow a commercial trailer; Nordic Art-House offers two hundred eighty thousand with ironclad residuals, twelve-pound Manchester tickets, and zero zoom control, leaving a one-hundred-seventy-thousand-pound shortfall while St. Mark sits at eighty-nine-point-nine AND asking Daniel to drop his absolute zero-cameras line. Nobody votes rushed at noon: Martha and Greg push Nadia Osei's resident-cast story and university blocks hard in New York today, Priya audits Nordic's exact residual rider tonight, and tomorrow at four-forty-five on Ewan's Sitka spruce we call the unanimous roll call in broad daylight.\n\nIMOGEN\nFour-forty-five tomorrow on Scottish spruce, fifteen minutes before Thames Broadcast's clock dies. Sleep hard, Daniel; nobody here is rushing your pen."
    },
    {
      "beat_id": 208,
      "timestamp": "2027-10-05T15:45:00Z",
      "scene_title": "Fifteen Minutes to Five Across the River",
      "player_input": "Twenty-eight hours and thirty minutes later on Tuesday afternoon, October 5, at 4:45 PM BST, fifteen minutes before Thames Broadcast's immovable five o'clock cutoff and nine days ahead of October fourteenth's twin Thames openings, I stand on Ewan MacAllister's Sitka spruce deck beside Beat One's white spike tape, Callum's sideways chair, and Ewan's two bright brass focus-lock pins as the entire Co-Op reaches razor deadlock: Martha Rosen reports from St. Mark's screen that Week Forty still hovers at eighty-nine-point-nine percent, one-tenth under Clause Four, warning that rejecting four hundred fifty thousand leaves a one-hundred-seventy-thousand-pound endowment chasm; Priya Subramanian and Imogen Adeyemi hold Nordic Art-House's two-hundred-eighty-thousand-pound Clean-Glass residual rider ironclad beside Clive Henshaw; and Daniel stands silent with his single-veto pen hovering directly above Ewan's brass focus-lock pin. Then at four-forty-eight PM the heavy Lyttelton stage door swings quietly open, and Peter Halvorsen walks alone down the side aisle carrying his unsigned Duke of York's commercial streaming addendum beside his unclicked Beat Forty-Five silver pen, announcing straight into Gareth Price's open Equity minutes that Alistair Finch's zero-residual American broadcast just breached his Covent Garden directing contract, and asking plainly whether our Clean-Glass Perpetual Residual Standard is open to BOTH companies across the Thames before October fourteenth! Looking across Ewan's brass pins at Daniel's poised pen, Martha's flashing clock, Priya's red union ink, and Peter Halvorsen standing ten feet from our white spike tape with ten minutes left until five o'clock, I hold the entire river dead still: \"Ten minutes to five o'clock, everybody, and nobody moves a pen until we hear every word Peter Halvorsen just carried across Waterloo Bridge. Forty-seven weeks ago one tarnished brass lighter clicked on white spike tape to force a room to obey; today Ewan's machined brass pins sit right here to lock a camera blind so five actors and a playwright stay sovereign. Look at the whole board at four-fifty PM: St. Mark hovers at eighty-nine-point-nine percent, Thames Broadcast's flat buyout expires in six hundred seconds, Nordic Art-House's two-hundred-eighty-thousand-pound Clean-Glass ink waits on Daniel's single veto, and now Covent Garden's own director just walked into our open Equity minutes asking to stand beside Priya Subramanian against zero-residual streaming across BOTH sides of the Thames. Gareth and Greg, keep the ledger wide open; Daniel, Peter, Martha, and Simone, ten minutes left before five o'clock changes London and Broadway forever.\"",
      "clean_script": "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - LATE AFTERNOON\n\n4:45 PM BST / 11:45 AM EDT. Autumn sunset slants dim through upper loading glass onto Ewan's Sitka spruce, white spike tape, Callum's sideways chair, and two gleaming brass focus-lock pins. Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, Tessa, Harriet, Clive, Priya, and Gareth face Martha and Greg on screen.\n\nMARTHA (ON SCREEN)\nFifteen minutes to five o'clock London time, everybody: St. Mark Week Forty midweek advance just hit eighty-nine-point-nine percent, one-tenth under Clause Four! Thames Broadcast's four hundred fifty thousand dies at five sharp; Nordic's two hundred eighty thousand leaves a one-hundred-seventy-thousand-pound chasm!\n\nPRIYA\nAnd Thames Broadcast's flat buyout still breaks Equity UK and US streaming residuals permanently! Nordic's Clean-Glass rider is certified spotless, Clive!\n\nDaniel holds his red pen suspended motionless one inch above Ewan's bright brass focus-lock pin.\n\nDANIEL\nFour-forty-eight PM. Say yes to brass-pinned glass and I surrender an unrecorded room forever; say no and Martha faces winter alone while Alistair Finch owns every screen on earth.\n\nA heavy steel latch clicks softly upstage. The Lyttelton stage door swings open. PETER HALVORSEN walks quietly down the side aisle wholly alone, holding an unsigned commercial broadcast addendum beside his unclicked Beat 45 silver pen.\n\nHALVORSEN\nForgive the unannounced visit, Julian, Gareth, and Priya; Alistair does not know I crossed Waterloo Bridge. This morning Alistair's solicitors told me to sign this zero-residual American streaming rider for Duke of York's October fourteenth or face breach action. I left my unsigned paper right here in broad daylight. Plain question before your five o'clock clock strikes: is your Equity Clean-Glass Perpetual Residual Standard closed to South Bank alone, or can two rival houses across the Thames force both syndicates to pay honest union glass together before October fourteenth?\n\nDead electric silence rings across pale Sitka spruce. Priya Subramanian blinks once sharply; Simone's dark eyes lock straight onto Julian.\n\nJULIAN\nTen minutes to five o'clock, everybody, and nobody moves a pen until we hear every word Peter Halvorsen just carried across Waterloo Bridge. Forty-seven weeks ago one tarnished brass lighter clicked on white spike tape to force a room to obey; today Ewan's machined brass pins sit right here to lock a camera blind so five actors and a playwright stay sovereign. Look at the whole board at four-fifty PM: St. Mark hovers at eighty-nine-point-nine percent, Thames Broadcast's flat buyout expires in six hundred seconds, Nordic Art-House's two-hundred-eighty-thousand-pound Clean-Glass ink waits on Daniel's single veto, and now Covent Garden's own director just walked into our open Equity minutes asking to stand beside Priya Subramanian against zero-residual streaming across BOTH sides of the Thames. Gareth and Greg, keep the ledger wide open; Daniel, Peter, Martha, and Simone, ten minutes left before five o'clock changes London and Broadway forever.\n\nFADE OUT."
    }
  ]
}
```

---

## 3. Season 4 Act II Launchpad Brief (Chunk 16: Beats 209-224: *The Cross-Thames Clean-Glass Front & October Fourteenth*)

### Season 4 Act I Settled Ledger (Beats 193-208: Closed & Irreversible)
1. **South Bank Load-In & Permanent Naomi Continuity (Beats 193, 195-196, 199, 205):** Three weeks after Edinburgh, Ewan MacAllister installed his Sitka spruce deck with machined brass bushings onto National Theatre South Bank's Lyttelton stage beside Beat 1's white spike tape (Beat 193). Naomi Delgado remains permanently in Chicago where her Sept 1 storefront directing premiere extended three sold-out weeks (brief grounded video check-in in Beat 199 beside her framed £4,800 Beat 190 voucher). On white spike tape (Beat 195), 33-year-old Manchester/RSC veteran **Imogen Adeyemi** refused to imitate Naomi's Chicago tempo, sparked sharp territorial friction with Callum Reid, won unanimous 4-0 quartet ratification killing South Bank marketing's BBC TV star fallback, and signed `trg_five_seat_repertory_equal_cast_pact` (Beat 196: full equal fifth co-lead status, 40% equal pool parity, 10-day director-free peer integration completed triumphantly on Day 10 in Beat 205, plus immediate equal fifth broadcast vote).
2. **Clive Henshaw, Priya Subramanian & The Blind-Lens Test (Beats 194, 198, 201-203, 205):** British live-capture director **Clive Henshaw (46)** disarmed Daniel's crane caricature with two fixed rear-circle lenses while Equity UK broadcast negotiator **Priya Subramanian (38)** exposed Thames Broadcast's Paragraph 11 15-second algorithmic clip-slicing and Schedule Four's £1,500 flat buyout (Beat 194). Linking Beat 12's Vermont pilot refusal and Beat 90's Entry 02-B blink cue straight to Clive's 50mm glass, Simone and Julian planted `trg_blind_lens_acoustic_test_protocol` (Beat 198: one unedited 25-minute test strictly <=18.0 dB). Ewan MacAllister's wool-lined Sitka spruce baffles dropped Lyttelton's 21.0 dB cooling vents to **15.4 dB** (Beats 201-202); for 18 scorching minutes all five leads forgot glass existed as Imogen and Callum broke Act Two wide open, yet Clive's instinctive 2mm focus pull on Lens Two onto Simone's silence triggered Daniel's stop. Playback (Beat 203) vindicated Daniel on Lens Two while astonishing Simone on unmoved wide Lens One, prompting Clive to ask Ewan to machine **two physical brass focus-lock pins** (unveiled in Beat 205) immobilizing one wide 35mm lens forever.
3. **Clause Four Strike, Nordic Split & The Beat 208 Cliffhanger (Beats 197, 203-205, 207-208):** Without its original marquee leads, St. Mark slipped from 91.1% -> 90.4% -> 90.2% Week 38 -> **89.7% certified Week 39** (firing Clause Four Week One Strike!) with Week 40 hovering at **89.9%** (0.1% below Clause Four!). After Imogen shocked Martha by siding fiercely with Priya against flat-fee buyouts (Beat 204), Clive flew to Copenhagen and broke Katrin Lindstrom's **Nordic Art-House Consortium** free from Thames Broadcast with a **£280,000 Clean-Glass Counter-Offer** (brass-pinned fixed wide 35mm lens, zero clips, full Priya perpetual Equity UK/US global residuals across all five leads + Claire, £12 Manchester/Leeds/European cinemas, leaving a **£170,000 shortfall** below Thames Broadcast's £450K flat buyout while Daniel's single-veto pen stays live!). Across Waterloo Bridge, after flexing Duke of York's 89% advance (Beat 197, where Beat 180's Nadia Patel is now Halvorsen's paid Associate Director), Alistair Finch signed a rival zero-residual US commercial stream for Duke of York's Oct 14 without consulting Peter Halvorsen (Beats 205, 207). At **4:48 PM BST Tuesday Oct 5 (Beat 208)**, 10 minutes before Thames Broadcast's 5:00 PM cutoff, **Peter Halvorsen** walked alone onto Lyttelton's Sitka spruce carrying his unsigned Covent Garden streaming addendum and unclicked Beat 45 silver pen, asking whether the Co-Op's Clean-Glass Perpetual Residual Standard is open to **both** rival houses across the Thames before October 14!

### Active Triggers Entering Season 4 Act II (All 6 Live & Colliding)
1. **`trg_offstage_parity_vow`** (`active`: Julian & Simone, sharing their Southwark/Borough flat beside Beat 64's key & their London key).
2. **`trg_transatlantic_coop_guild_charter`** (`active`: St. Mark on Week One Clause Four Strike at 89.7%; Week 40 hovering at 89.9% ahead of Sunday Oct 10 close!).
3. **`trg_south_bank_autumn_repertory_transfer`** (`active`: 9 days to October 14 twin Thames Openings, Lyttelton vs. Duke of York's!).
4. **`trg_live_capture_broadcast_rights_dilemma`** (`active`: 10 minutes left to 5:00 PM BST Thames Broadcast cutoff; £450K flat buyout vs. £280K Nordic Clean-Glass + £170K gap + Daniel's single veto!).
5. **`trg_five_seat_repertory_equal_cast_pact`** (`active`: Day 10 peer integration complete; Imogen Adeyemi holds permanent equal 5th co-lead billing, 40% equal pool parity, and equal broadcast vote).
6. **`trg_blind_lens_acoustic_test_protocol`** (`active`: Ewan's physical brass focus-lock pins + 15.4 dB wool-lined spruce baffles poised to anchor a cross-Thames Clean-Glass standard with Peter Halvorsen).
