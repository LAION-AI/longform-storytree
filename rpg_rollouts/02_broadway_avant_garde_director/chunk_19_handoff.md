# Subagent Rollout Handoff Pack — Chunk 19

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `257` → Beat `272` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-11-15T21:15:00Z` (Monday, Nov 15, 2027 — 09:15 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_19_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `20`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 256)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 257,
  "current_clock_iso": "2027-11-15T21:15:00Z",
  "current_day_label": "Monday, Nov 15, 2027 — 09:15 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_offstage_parity_vow",
      "name": "The Offstage Parity Rule",
      "status": "active",
      "targets": [
        "npc_simone",
        "pc_julian"
      ],
      "alert": "TIMER_TICKING (0.0h / 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "eve_of_oct_28_southwark_unarmored_adult_parity",
      "collision_warnings": [
        "npc_simone: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible",
        "pc_julian: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible"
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
      "alert": "TIMER_TICKING (3.67h / 2160.0h)",
      "condition": "Binds St. Mark (Broadway) and Royal Court (London) for 12 months under a joint open-ledger Co-Op Guild model co-witnessed by Equity US (Greg Okafor) and Equity UK (Gareth Price): open-book profit sharing across cast, playwrights, and stage management; zero commercial billionaire buyouts without unanimous Ensemble & Guild Council ratification; and automatic suspension of producer and director front-end fees whenever either house falls below 90.0% capacity for two consecutive weeks.",
      "exceptions": [
        "Certified force majeure theater closures",
        "Unanimous emergency liquidity bridge ratified jointly by Equity US, Equity UK, Dramatists Guild, and both boards"
      ],
      "hard_invariants": [
        "Forbids shifting commercial box-office risk onto actors' payroll or open rehearsal minutes while making independent survival brutally accountable to real ticket demand"
      ],
      "intensity_driver": "week_42_91_6pct_clause_four_fee_freeze_officially_thawed_mon_oct_25",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible",
        "npc_martha: collides with trg_broadway_clean_glass_homecoming_pact",
        "npc_tessa: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_daniel: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible",
        "npc_gareth: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible",
        "npc_greg: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible"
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
      "alert": "TIMER_TICKING (3.67h / 240.0h)",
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible",
        "npc_imogen: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible",
        "npc_simone: collides with trg_offstage_parity_vow, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible",
        "npc_rafael: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible",
        "npc_hannah: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible",
        "npc_callum: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible",
        "npc_claire: collides with trg_coop_founder_succession_crucible",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_coop_founder_succession_crucible",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible"
      ]
    },
    {
      "trigger_id": "trg_broadway_clean_glass_homecoming_pact",
      "name": "The Spring 2028 St. Mark Homecoming & Broadway Clean-Glass Union Reckoning",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_martha",
        "npc_greg",
        "npc_gareth",
        "npc_priya",
        "npc_simone",
        "npc_imogen",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_daniel",
        "npc_alistair"
      ],
      "alert": "TIMER_TICKING (3.67h / 2160.0h)",
      "condition": "Governs the Co-Op's Spring 2028 Broadway Homecoming twin-bill on West 44th Street opposite Alistair Finch's West 45th Street Hargrave transfer: requires defending Equity US Clean-Glass perpetual streaming residuals and equal five-lead Tony billing against Broadway League & US commercial streaming syndicates with zero flat buyouts or star-hierarchy concessions.",
      "exceptions": [
        "Unanimous five-lead, playwright, and dual-union statutory amendment signed in daylight"
      ],
      "hard_invariants": [
        "Forbids trading Broadway perpetual residuals or demoting any of the five equal leads for Tony nomination eligibility or commercial capitalization"
      ],
      "intensity_driver": "broadway_league_warning_and_finch_45th_street_spring_2028_collision",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_coop_founder_succession_crucible",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_coop_founder_succession_crucible"
      ]
    },
    {
      "trigger_id": "trg_coop_founder_succession_crucible",
      "name": "The 2028 Ensemble Succession & New-Work Founder-Exit Crucible",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_hannah",
        "npc_tessa",
        "npc_daniel",
        "npc_imogen",
        "npc_rafael",
        "npc_callum",
        "npc_nadia_patel",
        "npc_naomi",
        "npc_claire",
        "npc_gareth",
        "npc_greg"
      ],
      "alert": "TIMER_TICKING (3.67h / 1440.0h)",
      "condition": "Commits Julian Kaczmarek to step back from the director's chair on Daniel's culminating third play (The Open House) in 2028 so the ensemble openly auditions and elects an independent peer director (with Nadia Patel and Naomi Delgado's Chicago lens in the open pool) under Equity minutes; forbids Julian from covertly steering casting, blocking, or tempo from Row Four.",
      "exceptions": [
        "Formal written peer invitation logged in open Equity minutes by the elected director"
      ],
      "hard_invariants": [
        "Proves the Transatlantic Co-Op Guild outlives its founder rather than remaining dependent on Julian Kaczmarek's personal command"
      ],
      "intensity_driver": "daniel_twenty_yellow_pages_open_house_founder_exit_covenant_planted",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact",
        "npc_claire: collides with trg_five_seat_repertory_equal_cast_pact",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_lyttelton_stage",
        "emotional": "luminous_season_4_settlement_clarity -> serene_season_4_finale_grace",
        "producer_patience": "thin",
        "knowledge_gained": "Realized Martha Rosen's audited Week 8 Broadway surplus plus subordinated author/director advances and Robert Gallagher's patron backing can close Royal Court's £190K gap",
        "financial_state": "35k_savings_returned_and_broadway_director_fees_thawed_clean_week_42_91_6pct"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_southwark_flat",
        "age": 28,
        "role": "lead_actress",
        "emotional": "luminous_unhurried_intimacy -> serene_unarmored_belonging",
        "artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "deepened_post_strand_parity_and_shared_future",
        "knowledge_gained": "Heard Thames Broadcast's halfway residual concession and framed the lens directly against Beat 12 and Beat 90's Entry 02-B",
        "physiological": "healthy -> acute_winter_vocal_fatigue",
        "cognitive_beliefs": "Realized a physically locked wide 35mm single-perspective frame preserves whole-room honesty without stealing an actor's face"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_lyttelton_stage",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "quiet_earned_hardware_trust -> profound_unarmored_artistic_peace",
        "knowledge_gained": "Witnessed ten unbroken seconds inside one unmoving wide 35mm frame across 450 cinemas and capped his red veto pen voluntarily",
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
        "alert_level": "cavendish_rule_52_stay_and_finch_witness_notice_filed_ahead_of_nov_12",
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
        "emotional": "incandescent_principled_revulsion -> razor_anti_mayfair_fury",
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
        "location": "loc_rcj_court_71",
        "age": 54,
        "role": "west_end_commercial_producer",
        "emotional": "surgical_disclosure_command -> shrewd_transatlantic_anticipation",
        "knowledge_gained": "Optioned a West 45th Street Broadway house for Hargrave in Spring 2028 after 3-0 UK judgment doubled his European Clean-Glass print value",
        "social_relational": "rejected_thames_160k_exit_and_joined_equity_chancery_labor_exemption_defense"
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
        "physiological": "healthy -> mild_lower_back_spasm_medically_cleared_zero_lifting"
      }
    },
    "npc_sir_malcolm": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 67,
        "role": "royal_court_board_chair",
        "location": "loc_nt_river_room",
        "emotional": "profound_unsentimental_respect -> razor_statutory_command",
        "knowledge_gained": "Prepared sworn Schedule B charity affidavit countering Cavendish's UK Subsidy Control appeal",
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
        "emotional": "bruised_composed_steel -> galvanized_pragmatic_resolve",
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
        "physical_condition": "double_wool_baffles_15_8db_and_dual_brass_pins_certified_for_nov_11",
        "atmosphere": "electric_450_cinema_clean_glass_capture_curtain -> luminous_season_4_closing_stillness",
        "lighting": "work_lights -> single_warm_ghost_light_season_4_curtain"
      }
    },
    "npc_clive": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 46,
        "role": "live_broadcast_film_director",
        "location": "loc_lyttelton_stage",
        "emotional": "unshakeable_craft_sovereignty -> humble_solidarity_with_daniel"
      }
    },
    "npc_priya": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 38,
        "role": "equity_uk_broadcast_negotiator",
        "location": "loc_rcj_court_71",
        "emotional": "electric_pre_appellate_command -> historic_appellate_triumph",
        "knowledge_gained": "Finch's sworn 2-paragraph statement gutted Cavendish's Rule 52 stay ahead of Friday"
      }
    },
    "npc_imogen": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 33,
        "role": "fifth_equal_coop_lead",
        "location": "loc_lyttelton_stage",
        "emotional": "grounded_peer_deputy_command -> incandescent_working_class_leadership",
        "social_relational": "cemented_deep_peer_respect_with_priya_daniel_and_ensemble_refusing_residual_buyout",
        "knowledge_gained": "Learned about Clive Henshaw's £450K global live-capture bid and claimed her equal fifth actor vote immediately"
      }
    },
    "npc_nadia_patel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_lyttelton_stage",
        "emotional": "fierce_unshakeable_ensemble_authority -> effortless_west_end_command",
        "knowledge_gained": "Received Alistair Finch's formal triple-salary West End Director offer contingent on clearing Saturday's zero-residual US camera load-in",
        "social_relational": "refused_finch_triple_salary_director_bribe_and_led_13_to_1_covent_garden_equity_ballot"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "All five Season 4 operational clocks retired spotless",
        "Both Season 5 hooks (Broadway Clean-Glass Homecoming and Founder Succession) are signed in ink",
        "She and Julian walk home across Southwark Bridge completely unarmored"
      ],
      "falsely_believes": [
        "December's extension will give them six calm weeks before Broadway's 2028 storm breaks"
      ],
      "hides": [
        "Radiant, quiet joy knowing how far they walked since Beat 1's 9:15 PM brass click"
      ],
      "must_not_know": [
        "What immediate Spring 2028 move the Broadway League and Alistair Finch will open Season 5 with in Beat 257"
      ],
      "nested_tom": [
        "Simone believes Julian's peaceful stillness under the ghost light proves he is truly ready for Season 5's empty director's chair"
      ]
    },
    "npc_daniel": {
      "knows": [
        "All five Season 4 clocks retired spotless",
        "His twenty yellow pages of The Open House are launched under the 2028 Founder Succession Crucible"
      ],
      "falsely_believes": [
        "He has until January to finish Act One of The Open House cleanly"
      ],
      "hides": [
        "Deep, unsentimental gratitude for a year that turned two adversaries into lifelong peers"
      ],
      "must_not_know": [
        "Which peer director the ensemble will elect in Season 5 to challenge his final play's pauses"
      ],
      "nested_tom": [
        "Daniel believes Julian stepping off the spruce beside Simone tonight closes the finest year any of them have ever lived"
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
        "£160K cleared Barclays free of appellate stay",
        "St. Mark closed Week 45 at 92.3% burying Nov 15's closing docket permanently",
        "She and Greg are holding the Broadway League's Spring 2028 Clean-Glass warning to present in five minutes"
      ],
      "falsely_believes": [
        "Julian has not yet heard Alistair Finch optioned West 45th Street for Spring 2028"
      ],
      "hides": [
        "Fierce adrenaline preparing to unveil the Spring 2028 Broadway Homecoming clash next"
      ],
      "must_not_know": [
        "That Tessa, Hannah, and Simone are also about to put a 2028 Founder Succession Crucible on Julian's lap"
      ],
      "nested_tom": [
        "Martha believes Julian already spotted the tense look on her face across the Manhattan monitor"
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
        "He and Nadia hold paid Row Four seats tomorrow night",
        "Alistair bought a paid aisle seat in Row Nine",
        "Finch's two-paragraph affidavit protected his own £110K while helping South Bank"
      ],
      "falsely_believes": [
        "Alistair's only remaining plan for 2028 is touring Europe"
      ],
      "hides": [
        "Warm genuine pride standing on Lyttelton's apron beside Nadia Patel"
      ],
      "must_not_know": [
        "That Alistair is quietly optioning a West 45th Street Broadway house for Spring 2028"
      ],
      "nested_tom": [
        "Halvorsen believes Nadia Patel is ready to direct her own mainstage production next year"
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
        "Alistair Finch refused to use Clive's email as an exit hatch because he wants Oct 28 intact",
        "Clive signed his unvarnished affidavit honestly"
      ],
      "falsely_believes": [
        "National Theatre's upper management stands solidly behind Monday's joint defense"
      ],
      "hides": [
        "Grudging, unsentimental respect for Finch's cold nerve under legal fire"
      ],
      "must_not_know": [
        "That Thames Broadcast will email National Theatre tomorrow evening offering to unfreeze £90K of youth grants in exchange for a Monday 'non-alignment' filing"
      ],
      "nested_tom": [
        "Hannah believes Finch only stayed because his commercial math leaves him no better door"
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
        "Chicago's Music Box Theatre is 100% sold out (700 seats) on Southport Avenue for the 1:20 PM CST live feed",
        "She texted Claire's booth from Row Seven before house lights dimmed"
      ],
      "falsely_believes": [
        "Her evening after Music Box is simply returning to her Chicago rehearsal hall"
      ],
      "hides": [
        "Fierce, bright tears held cleanly back watching white spike tape light up a 1929 Chicago movie palace"
      ],
      "must_not_know": [
        "That Martha, Greg, and Tessa are preparing a Spring 2028 Broadway homecoming and succession conversation Monday"
      ],
      "nested_tom": [
        "Naomi believes Imogen Adeyemi is about to blow the roof off Lakeview without copying a single breath of hers"
      ]
    },
    "npc_tessa": {
      "knows": [
        "Julian accepted stepping back from the director's chair on Daniel's third play in open union ink",
        "St. Mark returns to Broadway Spring 2028 opposite Alistair Finch on West 45th Street"
      ],
      "falsely_believes": [
        "Julian will find stepping back from directing easier now that he mastered hands-off tech"
      ],
      "hides": [
        "Deep, fierce admiration knowing almost no director alive signs their own succession in daylight"
      ],
      "must_not_know": [
        "How hard watching another director take Daniel's final play will test Julian's deepest reflexes in Season 5"
      ],
      "nested_tom": [
        "Tessa believes Nadia Patel's name will leap immediately to the top of the ensemble's 2028 shortlist"
      ]
    },
    "npc_alistair": {
      "knows": [
        "3-0 appellate judgment doubled his European Oct 28 Hargrave cinema valuation",
        "He signed a Spring 2028 West 45th Street Broadway option for Hargrave and informed Julian coolly on the Strand"
      ],
      "falsely_believes": [
        "Broadway commercial streaming syndicates will block Clean-Glass residuals in New York even after London's 3-0 ruling"
      ],
      "hides": [
        "Genuine sporting relish for a West 44th vs. West 45th Street Spring 2028 Broadway clash"
      ],
      "must_not_know": [
        "That Daniel is already finishing a brand-new culminating third play for the Co-Op's 2028 Broadway season"
      ],
      "nested_tom": [
        "Alistair believes dropping his 45th Street option on the Strand steps keeps his rivalry with Julian razor-sharp"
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
        "Equity physio cleared him strictly with zero heavy lifting",
        "Ewan is fitting wool felt glide pads under his sideways chair legs",
        "Hannah and Imogen will share the chair turn cleanly during 2 PM sound check"
      ],
      "falsely_believes": [
        "Sharing the chair turn might look clumsy on Clive's wide 35mm lens"
      ],
      "hides": [
        "Sharp embarrassment tweaking his back on the morning of 450 cinemas"
      ],
      "must_not_know": [
        "That sharing the chair turn silently will actually deepen Act Two's visual intimacy on the wide frame"
      ],
      "nested_tom": [
        "Callum believes Julian refusing to step in from Southwark shows complete trust in the five of them"
      ]
    },
    "npc_sir_malcolm": {
      "knows": [
        "Finch's £110K cleared Barclays privately at 9 AM",
        "Cavendish's Nov 12 brief targets NT public subsidy under Subsidy Control law",
        "Schedule B of Beat 126's Charter explicitly barred cross-subsidy between UK charity funds and St. Mark"
      ],
      "falsely_believes": [
        "Filing his Schedule B affidavit Wednesday will deter Cavendish from seeking an emergency stay before Friday"
      ],
      "hides": [
        "Quiet vindication that his March insistence on rigid charity accounting just saved both theatres"
      ],
      "must_not_know": [
        "That Cavendish will still file a Rule 52 emergency stay on Sunday night naming Alistair Finch as a witness"
      ],
      "nested_tom": [
        "Sir Malcolm believes Harriet's Finance Chair will recognize his City solicitor rigor immediately"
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
        "£54,000 is verified of £90,000 after all four craft matinees",
        "Manchester HOME hit 98% sold",
        "Finch's sworn statement blunted Cavendish's Rule 52 stay"
      ],
      "falsely_believes": [
        "Tomorrow morning's uplink check will be smooth sailing"
      ],
      "hides": [
        "Quiet awe realizing twelve state schools are within one night of full funding"
      ],
      "must_not_know": [
        "That a North Sea storm will knock out the northern UK satellite dish overnight"
      ],
      "nested_tom": [
        "Harriet believes Alistair buying Row Nine shows genuine sporting respect underneath his Mayfair armor"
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
        "His Schedule Nine streaming prohibition held firm as the linchpin preventing Finch from taking Thames Broadcast's exit"
      ],
      "falsely_believes": [
        "Once Monday's injunction fails, Thames Broadcast will drop litigation permanently"
      ],
      "hides": [
        "Dry Lincoln's Inn satisfaction watching a bully's own contract discipline him cleanly"
      ],
      "must_not_know": [
        "That Thames Broadcast will appeal to the Court of Appeal after Monday's ruling"
      ],
      "nested_tom": [
        "Kenneth believes Alistair is genuinely impressed by Priya Subramanian's legal precision"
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
        "Lyttelton's bare concrete return vent is causing the 17.6 dB resonance",
        "Tessa authorized union BECTU overtime for double Scottish wool duct baffles Monday morning"
      ],
      "falsely_believes": [
        "Getting beneath 16 dB Tuesday solves every technical hurdle before Nov 11"
      ],
      "hides": [
        "Fierce Clydeside pride proving wool felt beats 1970s London concrete"
      ],
      "must_not_know": [
        "That a North Sea storm will knock out Clive's northern satellite dish on Nov 11 morning"
      ],
      "nested_tom": [
        "Ewan believes Clive snapped solely from 450-cinema nerves, not disrespect for brass"
      ]
    },
    "npc_clive": {
      "knows": [
        "15.8 dB and dual brass pins are sealed on Gareth's Chancery audit",
        "Daniel verified the wide viewfinder and accepted the taped tally LED"
      ],
      "falsely_believes": [
        "Satellite uplink check Thursday morning will be routine"
      ],
      "hides": [
        "Quiet pride standing cleanly beside Ewan and Daniel"
      ],
      "must_not_know": [
        "That a North Sea storm will knock out his primary northern Ku-band dish at dawn Thursday"
      ],
      "nested_tom": [
        "Clive believes Daniel will keep his veto pen capped Thursday night if the feed holds clean"
      ]
    },
    "npc_priya": {
      "knows": [
        "Clean-Glass perpetual residuals are now 3-0 binding UK appellate precedent",
        "Rule 52 stay is refused so £160K clears Barclays Monday",
        "Thames Broadcast's £90K youth grant remains legally cancelled"
      ],
      "falsely_believes": [
        "Her transatlantic work with Greg Okafor is finished once Monday's Barclays receipts clear"
      ],
      "hides": [
        "Fierce career-defining joy knowing working actors across Britain will cite today's judgment for thirty years"
      ],
      "must_not_know": [
        "That the Broadway League is already preparing to challenge Clean-Glass in New York next spring"
      ],
      "nested_tom": [
        "Priya believes Owen Pritchard and Nadia Osei's dispatches will shake Broadway producers by Monday breakfast"
      ]
    },
    "npc_imogen": {
      "knows": [
        "£92,500 verified at Barclays funded 13 state schools with £2,500 surplus off honest £12 regional cinema seats and £15 craft matinees",
        "NT Finance Chair signed December's extension permanently"
      ],
      "falsely_believes": [
        "All big institutional fights are over until Christmas"
      ],
      "hides": [
        "Fierce northern joy calling her Salford mum the second this meeting adjourns"
      ],
      "must_not_know": [
        "That the Broadway League is already preparing to challenge five-lead equal Tony billing in Spring 2028"
      ],
      "nested_tom": [
        "Imogen believes Harriet's Finance Chair finally respects working-class regional ticket math"
      ]
    },
    "npc_nadia_patel": {
      "knows": [
        "Cavendish tried to cut commercial West End actors out of Clean-Glass residuals during recess",
        "Julian backed Covent Garden's 14 actors without blinking even with £160K on the line"
      ],
      "falsely_believes": [
        "Her work with the Co-Op ends once December closes at South Bank"
      ],
      "hides": [
        "Deep, fierce loyalty watching South Bank refuse to trade her cast away in a corridor"
      ],
      "must_not_know": [
        "That Julian and the Co-Op are about to name her as a prime candidate for the 2028 ensemble-elected director succession"
      ],
      "nested_tom": [
        "Nadia believes Cavendish underestimated how solid the cross-Thames bond actually is"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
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
    },
    {
      "chunk_index": 17,
      "beat_range": "225-240",
      "time_span": "2027-10-14T20:55:00Z -> 2027-10-29T16:15:00Z (14d 19h 20m across 16 sequential beats)",
      "summary": "Opening Night Oct 14 stays unrecorded on Ewan's Sitka spruce ramp (9 seconds of stillness, 93.9% -> 94.6% -> 95.1% off 5-star reviews clearing NT Finance's 94.0% floor) before Priya unseals Thames Broadcast's Chancery antitrust writ. Alistair Finch tears up Thames Broadcast's £160K private exit memo to defend his Oct 28 European cinema crown under oath and joins Julian volunteering Clive's subpoenaed Sept 29 email into six-day chronology. On Oct 18 Mr. Justice Henderson upholds Equity's TULRCA/Albany labor immunity and protects Barclays' £90K, retiring trg_live_capture_broadcast_rights_dilemma into trg_chancery_ringfence_capture_audit (separating Oct 28 £110K and Nov 11 £160K), while Thames Broadcast permanently cancels NT's £90K youth grants, prompting Imogen and Kenneth's trg_south_bank_youth_endowment_pledge. St. Mark clears 91.2% and 91.6% thawing Clause Four; Clive, Ewan (brass base dowel), and Nadia kill Finch's motorized pan-head hands-off at 16.1 dB; and Oct 28's 412-cinema broadcast clears £110K and £38K of £90K youth funds as Cavendish serves a Nov 12 Court of Appeal brief isolating Lyttelton's Nov 11 capture and Nov 15's double deadline."
    },
    {
      "chunk_index": 18,
      "beat_range": "241-256",
      "time_span": "2027-11-01T10:30:00Z -> 2027-11-15T21:15:00Z (14d 10h 45m across 16 sequential beats)",
      "summary": "Sir Malcolm's Beat 126 Schedule B wall defeats Martin Cavendish KC's UK Subsidy Control attack while Beat 242 honors Beat 1's exact one-year anniversary (Nov 4, 9:15:45 PM) closing Daniel's 21 unrecorded nights at 96.0% and shifting Nov 11's curtain to 7:20 PM GMT. Refusing a 0.5 dB concrete waiver, Ewan's doubled wool baffles lock 15.8 dB with both brass pins sealed and Clive black-taping the red tally LED, while Craft Matinees #3-#4 lift NT Youth Access to £54,000 and Alistair Finch's literal two-paragraph Oct 11 affidavit guts Cavendish's Rule 52 stay. Overcoming a Nov 11 North Sea gale via Ewan's uncompressed dark fiber and Callum's back spasm via felt chair pads, all five leads hold 10 unbroken seconds across 450 cinemas (Manchester HOME 98%, Chicago Music Box 100% with Naomi Delgado); Daniel caps his veto pen retiring trg_chancery_ringfence_capture_audit (£160K Gate Two passed). On Nov 12 Lady Justice Ashworth dismisses Cavendish 3-0 codifying Clean-Glass residuals permanently under TULRCA (retiring trg_cross_thames_clean_glass_union_front) while leaving Thames Broadcast's £90K grant cancelled and Finch optioning West 45th Street for 2028. On Nov 15 Barclays clears £160K (St. Mark 92.3%, burying closing docket) and £38,500 UK regional cinema receipts (£92,500 total, +£2,500 surplus for 13 schools), retiring all three remaining Season 4 clocks, planting Season 5's Broadway Homecoming & Founder Succession hooks before Beat 256's 9:15 PM ghost-light curtain."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 251,
      "timestamp": "2027-11-12T10:15:00Z",
      "scene_title": "The Strand: Court of Appeal, Courtroom 71",
      "player_input": "Twelve hours and seventeen minutes later on Friday morning, November 12, at ten-fifteen AM GMT inside the high oak paneling of Courtroom Seventy-One at the Royal Courts of Justice on the Strand, I sit motionless in the respondents' bench beside Priya Subramanian, Gareth Price, Sir Malcolm Aldridge, Kenneth Hargrave, Harriet Benton, Daniel, Imogen Adeyemi, Clive Henshaw, and Nadia Patel while Owen Pritchard and Nadia Osei fill the press row and Harriet's Finance Chair watches from the public gallery. Before Lady Justice Ashworth and two fellow appellate judges, Martin Cavendish KC attacks South Bank's public National Theatre subsidy and our regional youth-cinema receipts as an unlawful state-backed commercial tie outside union immunity, until Priya systematically dismantles every plank using Sir Malcolm's March Schedule B bank segregation, Alistair Finch's sworn October eleventh statement, and Gareth's certified fifteen-point-eight-decibel Gate Two audit from last night. When the panel retires until two-forty-five PM and Cavendish catches Priya and me beside the corridor doors floating a sleek settlement carve-out, dropping his Rule Fifty-Two stay immediately so our one hundred sixty thousand clears Monday IF Equity UK agrees to limit Clean-Glass perpetual residuals solely to subsidized charities rather than commercial West End houses, I look straight at Nadia Patel and Priya and refuse the bait flat: \"Nice try splitting subsidized London off from commercial Shaftesbury Avenue in a hallway, Mr. Cavendish. Nadia Patel and fourteen Covent Garden actors stood up thirteen to one for perpetual residuals because actors' livelihoods do not shrink when they walk north across Waterloo Bridge. We already proved zero pounds of state subsidy touched St. Mark under Schedule B, Alistair's own sworn statement buried your October eleventh conspiracy theory, and four hundred fifty cinemas proved brass-pinned wide glass works last night at fifteen-point-eight decibels. Keep your corridor carve-out; we wait right here for Lady Justice Ashworth's two-forty-five ruling on the open record.\"",
      "clean_script": "INT. ROYAL COURTS OF JUSTICE, STRAND - COURTROOM 71 - MORNING\n\n10:15 AM GMT / 5:15 AM EST. Neo-Gothic oak towers above three Court of Appeal judges led by LADY JUSTICE ASHWORTH (64, crisp spectacles). Martin Cavendish KC addresses the bench before Priya, Gareth, Sir Malcolm, Kenneth, Harriet, Daniel, Imogen, Clive, Nadia Patel, and Julian.\n\nCAVENDISH\nMy Lady, Mr. Justice Henderson erred in extending TULRCA labor immunity to a publicly subsidized National Theatre channeling UK cinema proceeds into lost sponsorship while propping up a private Broadway venue! That is state-subsidized commercial tying, not collective bargaining, and warrants an immediate Rule Fifty-Two stay over Nordic's one hundred sixty thousand!\n\nPriya rises crisp at counsel's desk, lifting three tabbed exhibits calmly toward the bench.\n\nPRIYA\nMy Lady, three sworn primary records answer every syllable. Tab One: Sir Malcolm Aldridge's Schedule B charity audit proves zero public National Theatre or Royal Court pounds ever crossed into New York. Tab Two: Mr. Alistair Finch's own sworn witness statement confirms zero youth-grant discussion occurred on October eleventh, proving Imogen Adeyemi's regional endowment arose eight days later purely because the Appellant cancelled ninety thousand pounds of school grants on October eighteenth! Tab Three: last night's certified fifteen-point-eight-decibel Gate Two audit across four hundred fifty screens proves wholly independent Equity UK collective residual standards protected squarely under TULRCA and Albany!\n\nLADY JUSTICE ASHWORTH\nRemarkably thorough chronology, Miss Subramanian. The Court will rise to confer and deliver judgment at two-forty-five sharp.\n\nOutside the heavy oak doors in the echoing Gothic corridor, Cavendish slows smoothly beside Priya, Nadia Patel, and Julian.\n\nCAVENDISH\nA pragmatic word before two-forty-five, Miss Subramanian and Mr. Kaczmarek. Drop commercial West End venues from your perpetual Clean-Glass precedent so TULRCA binds subsidized houses only, and my client withdraws its Rule Fifty-Two stay right now so your one hundred sixty thousand clears Monday morning guaranteed.\n\nNADIA PATEL\nSell out Covent Garden's fourteen actors in a courthouse hallway so South Bank clears Monday?! Not on your life, Mr. Cavendish!\n\nJULIAN\nNice try splitting subsidized London off from commercial Shaftesbury Avenue in a hallway, Mr. Cavendish. Nadia Patel and fourteen Covent Garden actors stood up thirteen to one for perpetual residuals because actors' livelihoods do not shrink when they walk north across Waterloo Bridge. We already proved zero pounds of state subsidy touched St. Mark under Schedule B, Alistair's own sworn statement buried your October eleventh conspiracy theory, and four hundred fifty cinemas proved brass-pinned wide glass works last night at fifteen-point-eight decibels. Keep your corridor carve-out; we wait right here for Lady Justice Ashworth's two-forty-five ruling on the open record.\n\nPRIYA\nZero carve-outs, Martin. See you back at two-forty-five for judgment."
    },
    {
      "beat_id": 252,
      "timestamp": "2027-11-12T14:45:00Z",
      "scene_title": "Precedent on the Strand",
      "player_input": "Four hours and thirty minutes later at two-forty-five PM GMT inside Courtroom Seventy-One as Lady Justice Ashworth delivers a unanimous three-to-zero Court of Appeal judgment dismissing Thames Broadcast's appeal with costs, refusing Cavendish's Rule Fifty-Two stay on Barclays' one hundred sixty thousand pounds, and permanently codifying Equity UK's Clean-Glass perpetual residuals under UK TULRCA labor immunity across BOTH subsidized and commercial theatres, I listen just as carefully to the hard closing paragraph she refuses to soften: private corporate sponsors remain legally free to terminate voluntary patronage, leaving Thames Broadcast's ninety-thousand-pound National Theatre youth grant permanently cancelled. Stepping out onto the rain-washed Strand steps beside Priya Subramanian, Gareth Price, Harriet Benton, Daniel, Imogen Adeyemi, Sir Malcolm Aldridge, Kenneth Hargrave, and Nadia Patel while Owen Pritchard and Nadia Osei record Priya's historic quote, I watch Alistair Finch pause beside an idling black cab wholly unreformed, noting dryly that our appellate win just doubled his European Clean-Glass box office AND dropping a cool quiet hint that he just optioned a West Forty-Fifth Street Broadway house for Hargrave next spring. Answering both the victory and Mayfair's next move evenly under grey Fleet Street light, I seal the law: \"Three to zero on the open record, Priya and Gareth: Equity UK's Clean-Glass perpetual residuals and Ewan's brass-pinned fixed glass now stand as binding British appellate law across both sides of the river, so retire our Cross-Thames Union Front fulfilled and codified permanently. Nobody forgets the scar Lady Justice Ashworth left standing either: Thames Broadcast's ninety-thousand-pound youth grant stays gone forever, which means Monday at four-forty PM our own regional cinema receipts finish paying for twelve schools in full. And fair warning received loud and clear, Alistair: enjoy your doubled European grosses, and if you bring Hargrave to West Forty-Fifth Street next spring, remember St. Mark sits one block south with the doors wide open.\"",
      "clean_script": "INT. ROYAL COURTS OF JUSTICE, STRAND - COURTROOM 71 & STEPS - AFTERNOON\n\n2:45 PM GMT / 9:45 AM EST. Courtroom 71 stands dead still as Lady Justice Ashworth reads the unanimous 3-0 Court of Appeal judgment before Julian, Priya, Gareth, Harriet, Daniel, Imogen, Sir Malcolm, Kenneth, Nadia Patel, Owen Pritchard, and Nadia Osei.\n\nLADY JUSTICE ASHWORTH\nBy unanimous three-to-zero judgment, Thames Broadcast Holdings' appeal is DISMISSED with costs, and the Rule Fifty-Two stay on Barclays' one-hundred-sixty-thousand wire is REFUSED! Schedule B proves zero unlawful state cross-subsidy, Mr. Finch's sworn statement refutes October eleventh tying, and Equity UK's Clean-Glass perpetual equal-pool residuals stand permanently protected under TULRCA and Albany across subsidized AND commercial theatres alike! One plain caveat: private corporate donors remain free to end voluntary grants, leaving Thames Broadcast's ninety-thousand-pound youth cancellation legally undisturbed. Court is adjourned.\n\nMoments later on the wet Strand steps, Owen Pritchard and Nadia Osei lift recorders toward Priya and Gareth as Harriet's Finance Chair offers Harriet one rare, crisp nod before turning toward the Strand.\n\nPRIYA\nBinding three-to-zero UK appellate precedent, Owen and Nadia! Every stage actor and stage manager in Britain just won perpetual streaming residuals in permanent law, subsidized and West End alike!\n\nHARRIET\nAnd Monday at four-forty PM Barclays clears both Nordic's one hundred sixty thousand AND our thirty-eight thousand five hundred regional cinema share to bury Thames Broadcast's cancelled youth grant cleanly!\n\nAt the curb beside a waiting black cab, Alistair Finch adjusts his dark wool scarf, cool, wholly unreformed, and faintly amused.\n\nALISTAIR\nSplendid advocacy, Miss Subramanian; your three-to-zero judgment just doubled the European cinema value of my October twenty-eighth Hargrave print overnight! Do not imagine we are suddenly club mates, Julian. Purely as a sporting courtesy across the Strand: I just signed a Spring twenty-twenty-eight option on a West Forty-Fifth Street house in Manhattan for Hargrave. New York next spring should be awfully lively.\n\nJULIAN\nThree to zero on the open record, Priya and Gareth: Equity UK's Clean-Glass perpetual residuals and Ewan's brass-pinned fixed glass now stand as binding British appellate law across both sides of the river, so retire our Cross-Thames Union Front fulfilled and codified permanently. Nobody forgets the scar Lady Justice Ashworth left standing either: Thames Broadcast's ninety-thousand-pound youth grant stays gone forever, which means Monday at four-forty PM our own regional cinema receipts finish paying for twelve schools in full. And fair warning received loud and clear, Alistair: enjoy your doubled European grosses, and if you bring Hargrave to West Forty-Fifth Street next spring, remember St. Mark sits one block south with the doors wide open."
    },
    {
      "beat_id": 253,
      "timestamp": "2027-11-12T22:30:00Z",
      "scene_title": "After the Strand: Unarmored Quiet",
      "player_input": "Seven hours and forty-five minutes later on Friday night, November 12, at ten-thirty PM GMT inside our quiet brick flat near Borough Market after Lyttelton closed its celebratory post-judgment performance to eight hundred ninety cheering Londoners, I switch both our phones completely dark beside Beat Sixty-Four's Grove Street brass key and our plain London latch key on the narrow oak table under one low amber lamp. Crossing warm floorboards toward the shuttered hearth where Simone waits in a deep burgundy silk slip dress with her dark hair unpinned over one shoulder, I let four seasons of siege armor fall completely off under our Offstage Parity Rule before stepping into her reach: \"Both phones dark beside our two keys, Simone, and zero Strand headlines or Monday bank wires crossing this latch tonight. Take the deepest truth this whole year gave me before I touch you: three to zero in the Court of Appeal felt electric for five minutes, and then I walked back across Waterloo Bridge realizing I do not want to spend my life winning rooms anymore. I want to build a company that never trembles when I walk out the door, and I want ordinary quiet mornings beside you when neither of us has a fire left to fight. Come out of that lamplight and stay close to me all night.\"",
      "clean_script": "INT. SOUTHWARK BRICK FLAT - LONDON - NIGHT\n\n10:30 PM GMT / 5:30 PM EST. Rain clears to quiet silver stars above Borough rooftops. One amber lamp warms Beat 64's Grove Street brass key, their London latch key, and two dark phones. Simone turns from the hearth in a deep burgundy silk slip dress.\n\nJULIAN\nBoth phones dark beside our two keys, Simone, and zero Strand headlines or Monday bank wires crossing this latch tonight. Take the deepest truth this whole year gave me before I touch you: three to zero in the Court of Appeal felt electric for five minutes, and then I walked back across Waterloo Bridge realizing I do not want to spend my life winning rooms anymore. I want to build a company that never trembles when I walk out the door, and I want ordinary quiet mornings beside you when neither of us has a fire left to fight. Come out of that lamplight and stay close to me all night.\n\nSimone smiles slow and luminous, crossing worn floorboards straight into his warmth as both palms lift gently along his cheeks.\n\nSIMONE\nListen to what you just said out loud, Julian: a company that never trembles when its founder walks out the door, and ordinary mornings with zero fires to fight. Do not be surprised Monday evening if Tessa, Hannah, and I hold you to those exact words. Right now, though, Monday is seventy hours away and nobody in London or New York owns a single breath of this room. Kiss me slow.\n\nHer lips part warm beneath his deep, unhurried kiss as Julian's palms glide gently down smooth burgundy silk along her waist and lower back, drawing her flush against his chest in the quiet amber glow.\n\nSIMONE\nStay slow right here, Julian. Let me feel your mouth warm along my neck and your hands steady on me while the river sleeps. Zero hurry tonight.\n\nHis lips trace softly from the corner of her mouth along her heated jawline to the quiet pulse below her ear and across her smooth collarbone. Her fingertips slip open the buttons of his dark linen shirt, gliding warm over his chest as unhurried breath mingles close in the amber hush.\n\nSIMONE\nRight there. Keep your mouth warm along my throat and stay right inside this quiet with me until morning wakes up. Come inside with me now.\n\nWarm palms ease the slender burgundy strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom arch and clicks the amber lamp dark.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 254,
      "timestamp": "2027-11-15T16:40:00Z",
      "scene_title": "Ninety-Two Thousand Five Hundred: Both Clocks Buried",
      "player_input": "Cutting nearly three days past the fade-to-black into crisp Monday late afternoon, November 15, at four-forty PM GMT inside National Theatre's River Boardroom, twenty minutes ahead of our immovable five o'clock double deadline, I stand beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, Harriet Benton, Ewan MacAllister, Clive Henshaw, Priya Subramanian, Kenneth Hargrave, Sir Malcolm Aldridge, Gareth Price, and Harriet's Finance Chair facing Martha Rosen and Greg Okafor live from St. Mark alongside Naomi Delgado beaming from Chicago. Watching Barclays stamp BOTH wires cleared in black ink free of appellate stay, Nordic's one hundred sixty thousand pounds AND thirty-eight thousand five hundred pounds in November eleventh UK regional cinema producer shares lifting our Youth Access Fund from fifty-four thousand straight to ninety-two thousand five hundred pounds with zero residual or Broadway payroll cuts, while Greg certifies St. Mark Week Forty-Five at ninety-two-point-three percent so Martha formally shreds Broadway's closing docket and Harriet's Finance Chair signs December's South Bank extension, I retire every Season Four clock in broad daylight: \"Count every single pound in daylight with twenty minutes to spare before five o'clock: fourteen thousand from Matinees One and Two, twenty-four thousand from Covent Garden's regional screens, sixteen thousand from Matinees Three and Four under Kenneth's hall waiver, and thirty-eight thousand five hundred cleared today from November eleventh's ninety-seven-percent northern houses equals ninety-two thousand five hundred verified pounds! Two thousand five hundred clear above Thames Broadcast's permanently cancelled ninety-thousand-pound grant, funding a thirteenth state school with zero buyouts and zero payroll cuts. Nordic's one hundred sixty thousand cleared free of stay beside St. Mark's ninety-two-point-three percent Week Forty-Five close: stamp all three remaining Season Four clocks fulfilled in full and retired permanently on both Equity ledgers, Gareth and Greg: the Youth Access Endowment Compact, the St. Mark Winter Bridge Compact, and our South Bank Autumn Repertory Transfer! Pour plain tea, everybody; December is locked on both sides of the Atlantic, and I can see from Martha's face and Daniel's yellow folder that twenty-twenty-eight is already knocking on this door.\"",
      "clean_script": "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - LATE AFTERNOON\n\nFADE IN.\n\n4:40 PM GMT / 11:40 AM EST / 10:40 AM CST. Twenty minutes to 5:00 PM cutoff. Barclays' live clearing screen flashes green across the oak before the full London company, Harriet's Finance Chair, Martha, Greg, and Naomi on screen.\n\nHARRIET\nFour-forty-one PM verified Barclays settlement! Nordic's one hundred sixty thousand pounds cleared free of appellate stay! AND thirty-eight thousand five hundred pounds from November eleventh's ninety-seven-percent UK regional cinemas cleared with zero cuts to Equity residuals! Added to fifty-four thousand already banked, our Youth Access Fund hits ninety-two thousand five hundred pounds, two thousand five hundred ABOVE Thames Broadcast's permanently cancelled ninety thousand!\n\nHarriet's Finance Chair sets his fountain pen cleanly onto December's contract with one rare, austere nod toward Imogen and Kenneth.\n\nHARRIET\nOur Finance Chair just countersigned in permanent ink: National Theatre Lyttelton's December twenty-twenty-seven Repertory Extension is officially LOCKED, and the extra two thousand five hundred funds a thirteenth state school!\n\nOn Manhattan video, Greg Okafor stamps St. Mark's sheet while Martha Rosen tears her printed Nov 15 closing notice cleanly down the middle.\n\nMARTHA (ON SCREEN)\nWeek Forty-Five at St. Mark closed ninety-two-point-three percent with zero discounts! With Barclays' one hundred sixty thousand cleared free of stay, I hereby withdraw St. Mark Broadway's November fifteenth closing docket FOREVER!\n\nNAOMI (ON SCREEN)\nNinety-two thousand five hundred from ordinary regional seats and forty Broadway jobs saved! Best Monday morning I have ever watched from Chicago!\n\nIMOGEN\nWait till my mum hears twelve-pound Manchester seats just funded thirteen schools without taking one penny from Mayfair!\n\nJULIAN\nCount every single pound in daylight with twenty minutes to spare before five o'clock: fourteen thousand from Matinees One and Two, twenty-four thousand from Covent Garden's regional screens, sixteen thousand from Matinees Three and Four under Kenneth's hall waiver, and thirty-eight thousand five hundred cleared today from November eleventh's ninety-seven-percent northern houses equals ninety-two thousand five hundred verified pounds! Two thousand five hundred clear above Thames Broadcast's permanently cancelled ninety-thousand-pound grant, funding a thirteenth state school with zero buyouts and zero payroll cuts. Nordic's one hundred sixty thousand cleared free of stay beside St. Mark's ninety-two-point-three percent Week Forty-Five close: stamp all three remaining Season Four clocks fulfilled in full and retired permanently on both Equity ledgers, Gareth and Greg: the Youth Access Endowment Compact, the St. Mark Winter Bridge Compact, and our South Bank Autumn Repertory Transfer! Pour plain tea, everybody; December is locked on both sides of the Atlantic, and I can see from Martha's face and Daniel's yellow folder that twenty-twenty-eight is already knocking on this door.\n\nGARETH\nFour-forty-six PM! All five Season Four operational clocks cleanly fulfilled and retired! Only our three permanent core anchors remain active on the ledger!"
    },
    {
      "beat_id": 255,
      "timestamp": "2027-11-15T17:35:00Z",
      "scene_title": "Spring Across the Atlantic and The Empty Chair",
      "player_input": "Fifty-five minutes later at five-thirty-five PM GMT as winter dusk settles over Waterloo Bridge and steam rises from plain ceramic mugs across the River Boardroom oak, two undeniable twenty-twenty-eight crucibles land straight onto the table out of Season Four's exact consequences. First, Martha Rosen and Greg Okafor unveil St. Mark's Spring twenty-twenty-eight Broadway Homecoming bringing our complete five-lead twin-bill back to West Forty-Fourth Street right opposite Alistair Finch's newly optioned West Forty-Fifth Street Hargrave transfer, ONLY for Greg to read aloud a frigid Friday warning from the Broadway League and American commercial streaming syndicates declaring UK TULRCA immunity stops at the Atlantic and threatening to block BOTH Broadway Clean-Glass perpetual residuals AND our five-lead equal Tony billing! Second, Daniel lays twenty fresh yellow pages of a culminating third play titled The Open House beside Beat One-Twenty-Four's corner-signed notebook, and Tessa Byrne, Hannah Doyle, and Simone look me dead in the eye with the hardest founder's truth of all: if this Co-Op Guild truly outlives one man, I cannot direct our twenty-twenty-eight trilogy capstone myself; I must step back from the director's chair so the ensemble openly elects its own peer director, with Nadia Patel and Naomi Delgado's Chicago lens inside the open process, while I fight Broadway's Clean-Glass reckoning without pulling one covert string from Row Four. Feeling both blades cut clean through any illusion of coasting after London, I pick up Gareth's pen and plant both Season Five covenants straight into both unions' books: \"So much for quiet victory laps, everybody. Read both twenty-twenty-eight realities straight into Equity US and Equity UK ink right now, Greg and Gareth. First, plant our Spring Twenty-Twenty-Eight Broadway Clean-Glass Homecoming Pact: we bring all five equal leads home to West Forty-Fourth Street opposite Alistair Finch on Forty-Fifth Street, zero flat streaming buyouts, zero surrendering equal five-lead Tony billing, and we meet the Broadway League head-on under open American union books. Second, Simone warned me Friday night you would hold me to my own words, so plant our Twenty-Twenty-Eight Founder Succession Crucible right beside Daniel's twenty yellow pages of The Open House: I formally step back from the director's chair on the trilogy capstone so our ensemble elects its own peer director in broad daylight, zero covert notes from Row Four, proving once and for all that this room outlives its founder. Meet me downstairs on Ewan's spruce at nine-fifteen sharp to close London's chapter clean.\"",
      "clean_script": "INT. NATIONAL THEATRE SOUTH BANK - RIVER BOARDROOM - EARLY EVENING\n\n5:35 PM GMT / 12:35 PM EST / 11:35 AM CST. Dusk settles over Waterloo Bridge. Martha and Greg hold a crisp Broadway League notice on screen while Daniel sets twenty fresh yellow pages titled 'THE OPEN HOUSE' beside Beat 124's stitched notebook.\n\nMARTHA (ON SCREEN)\nCelebrate December in London, everybody, then look at Spring twenty-twenty-eight: St. Mark is bringing all five equal leads and both plays home to West Forty-Fourth Street for the Tony window, directly across the block from Alistair Finch's West Forty-Fifth Street Hargrave transfer!\n\nGREG (ON SCREEN)\nAnd read the warning the Broadway League and US commercial streaming syndicates served my office Friday afternoon after your three-to-zero London ruling: UK TULRCA immunity stops at the Atlantic! They vow to block Broadway Clean-Glass perpetual residuals AND challenge our non-hierarchical five-lead equal Tony billing as 'unprecedented'!\n\nDaniel lays his twenty crisp yellow pages cleanly over the oak grain, smiling dryly.\n\nDANIEL\nAnd to make Spring twenty-twenty-eight even less comfortable, Julian: twenty opening pages of The Open House, the third and final play completing our trilogy.\n\nTessa Byrne glances once at Hannah Doyle and Simone before meeting Julian's eyes dead level.\n\nTESSA\nWhich brings us to the hardest truth on this table, Julian. If this Co-Op Guild is truly permanent rather than Julian Kaczmarek's reformed empire, you cannot direct Daniel's trilogy capstone yourself.\n\nHANNAH\nStep out of the director's chair cleanly for twenty-twenty-eight, Julian. Let the ensemble openly elect a peer director from our own craft lineage, with Nadia Patel and Naomi's Chicago advice in the open room, while you stand strictly off the directing floor.\n\nSIMONE\nFriday night you said you wanted a company that never trembles when its founder walks out the door. Put that promise into union ink right now, Julian.\n\nJULIAN\nSo much for quiet victory laps, everybody. Read both twenty-twenty-eight realities straight into Equity US and Equity UK ink right now, Greg and Gareth. First, plant our Spring Twenty-Twenty-Eight Broadway Clean-Glass Homecoming Pact: we bring all five equal leads home to West Forty-Fourth Street opposite Alistair Finch on Forty-Fifth Street, zero flat streaming buyouts, zero surrendering equal five-lead Tony billing, and we meet the Broadway League head-on under open American union books. Second, Simone warned me Friday night you would hold me to my own words, so plant our Twenty-Twenty-Eight Founder Succession Crucible right beside Daniel's twenty yellow pages of The Open House: I formally step back from the director's chair on the trilogy capstone so our ensemble elects its own peer director in broad daylight, zero covert notes from Row Four, proving once and for all that this room outlives its founder. Meet me downstairs on Ewan's spruce at nine-fifteen sharp to close London's chapter clean.\n\nNAOMI (ON SCREEN)\nStepping out of the director's chair on Daniel's trilogy finale while fighting the Broadway League on Forty-Fourth Street? Oh, count Chicago in, Julian! See you downstairs at nine-fifteen!"
    },
    {
      "beat_id": 256,
      "timestamp": "2027-11-15T21:15:00Z",
      "scene_title": "Nine-Fifteen on the South Bank",
      "player_input": "Three hours and forty minutes later on Monday night, November 15, at nine-fifteen PM GMT on National Theatre South Bank's quiet Sitka spruce deck, fifty-three weeks and eleven days after one brass click on worn white spike tape started everything, I stand empty-handed as Claire wheels a single warm ghost light dead center right where Beat One's worn white spike tape meets Callum Reid's felt-padded sideways chair, Ewan MacAllister's flush eighty-six-second knee ramp, and Ewan's twin gleaming brass lock pins resting silent atop Gareth Price's unlocked Equity ledger. With Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum, Daniel, Tessa Byrne, Harriet Benton, Ewan, Clive Henshaw, Priya Subramanian, and Gareth gathered easy in November coats while Martha Rosen and Greg Okafor at St. Mark and Naomi Delgado from her Chicago storefront hum warm on speaker beside Beat Sixty-Four's Grove Street key, our Southwark latch key, and Beat One-Twenty-Four's corner-signed notebook quiet in my coat pocket, I answer Beat One's nine-fifteen question across one full year and four cities cleanly: \"Nine-fifteen on the South Bank, four-fifteen on West Forty-Fourth Street, three-fifteen in Chicago, and one warm ghost light burning over Scottish spruce nobody owns behind closed doors. Fifty-three weeks ago on white spike tape at nine-fifteen, Simone asked whether I clicked tarnished brass to save a scene or just prove I still could. That brass lighter stays sealed inside Equity File Forty-Four-B forever, while Ewan's twin brass pins right here locked a wide lens still across four hundred fifty cinemas, three appellate judges wrote perpetual residuals into British law, and twelve-pound northern seats funded thirteen state schools without one billionaire cheque. Goodnight, Chicago; goodnight, Sloane Square; goodnight, West Forty-Fourth Street. Come Spring twenty-twenty-eight we bring all five equals home to Broadway, meet Alistair Finch and the Broadway League in daylight, and let this room outlive its founder on an open chair. Tonight, Simone, leave the ghost light burning and walk me home across Southwark Bridge.\"",
      "clean_script": "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - NIGHT\n\n9:15 PM GMT / 4:15 PM EST / 3:15 PM CST. One warm ghost light glows dead center on Ewan MacAllister's Sitka spruce deck beside Beat 1's worn white spike tape, Callum's felt-padded sideways chair, the flush 86-second spruce ramp, and Ewan's twin brass lock pins resting silent atop Gareth's unlocked Equity ledger. Speakerphone links St. Mark and Chicago.\n\nJULIAN\nNine-fifteen on the South Bank, four-fifteen on West Forty-Fourth Street, three-fifteen in Chicago, and one warm ghost light burning over Scottish spruce nobody owns behind closed doors. Fifty-three weeks ago on white spike tape at nine-fifteen, Simone asked whether I clicked tarnished brass to save a scene or just prove I still could. That brass lighter stays sealed inside Equity File Forty-Four-B forever, while Ewan's twin brass pins right here locked a wide lens still across four hundred fifty cinemas, three appellate judges wrote perpetual residuals into British law, and twelve-pound northern seats funded thirteen state schools without one billionaire cheque. Goodnight, Chicago; goodnight, Sloane Square; goodnight, West Forty-Fourth Street. Come Spring twenty-twenty-eight we bring all five equals home to Broadway, meet Alistair Finch and the Broadway League in daylight, and let this room outlive its founder on an open chair. Tonight, Simone, leave the ghost light burning and walk me home across Southwark Bridge.\n\nCLAIRE\nNine-sixteen PM! House clear, all five Season Four clocks retired spotless, zero brass tricks on my stage, and ghost light set clean on Scottish spruce. Goodnight, South Bank.\n\nNAOMI (V.O.)\nThree-sixteen in Chicago: tell West Forty-Fourth Street Lake Michigan sends its love for Spring twenty-twenty-eight. Goodnight, everybody.\n\nIMOGEN\nThirteen state schools funded, ninety-eight percent at Manchester HOME, and five equal leads heading for Broadway! Goodnight, London!\n\nDANIEL\nNo red pen needed tonight, Julian. See you all in December, and then we open The Open House.\n\nOne by one in November coats, the company steps softly off Ewan's spruce toward the river doors, leaving Julian and Simone alone inside the ghost light's amber circle. Simone slips her warm fingers cleanly into Julian's open palm.\n\nSIMONE\nFifty-three weeks since white spike tape, Julian. Two brass pins retired beside an open union book, three judges on the Strand, and an empty director's chair waiting for twenty-twenty-eight. Come on home across the river. Let the fourth wall keep breathing on its own.\n\nSide by side in November coats, Julian and Simone step off the unpainted Scottish spruce past the single warm ghost light as Lyttelton's steel stage door clicks quietly shut behind them.\n\nFADE OUT."
    }
  ]
}
```

---

## 3. Season 5 (THE FINAL SEASON!) Launchpad Brief (Chunk 19: Beats 257-272: *Homecoming on Forty-Fourth Street & The Empty Director's Chair*)

### Season 4 Finale Settled Ledger (Beats 241-256: Closed & Irreversible)
1. **Schedule B & Beat 1 One-Year Anniversary (Beats 241-243, 245):** After Alistair Finch's £110,000 cleared privately Monday Nov 1, Martin Cavendish KC attacked South Bank's public subsidy under UK Subsidy Control law; Sir Malcolm Aldridge's Beat 126 Schedule B zero-cross-subsidy charity wall saved NT's legal indemnity cleanly. On **Thu Nov 4 at 9:15:45 PM GMT (Beat 242 - exact 1-year anniversary to the second of Beat 1)**, Daniel closed his 21-night unrecorded sanctuary at `96.0%`, and Julian shifted Nov 11's curtain 10 minutes earlier to `7:20 PM GMT` rather than trimming one second off Rafael's 86-second flush spruce ramp or Daniel's silence. After Lyttelton's 1970s concrete duct tested at `17.6 dB` Saturday (Beat 243), Julian refused a `0.5 dB` waiver and Ewan's doubled Scottish wool baffles sealed Lyttelton at **`15.8 dB`** Tuesday (Beat 245) with both brass focus pin and base-lock dowel stamped and Clive taping black gaffer over the pinhole red tally LED.
2. **Nov 11 Capture Triumph Across 450 Cinemas (Beats 248-250):** Overcoming a Capture Day morning North Sea gale (knocking out 42 northern UK satellite screens, patched onto uncompressed dark fiber by Ewan & Clive) and Callum's lower-back spasm (solved peer-to-peer by Hannah & Imogen gliding Callum's felt-padded sideways chair silently inside Amber Nine's 86 seconds), all five leads held **10 unbroken seconds of stillness** inside Clive's completely unmoving `15.8 dB` wide 35mm frame across 890 London seats and **450 packed cinemas** (Manchester HOME `98%` w/ Imogen's Salford mother; Glasgow Film Theatre sold out; Chicago's Music Box `100%` w/ **Naomi Delgado** watching quietly from Row Seven - permanently thriving in Chicago!). Daniel voluntarily capped his red veto pen and signed Gareth's ledger, passing **Gate Two (`£160K`) spotless** and retiring **`trg_chancery_ringfence_capture_audit`** to `expired`.
3. **Fri Nov 12 Royal Courts of Justice 3-0 Court of Appeal Precedent (Beats 244, 246, 251-252):** Julian strictly preserved Justice Henderson's Ring-Fence when Cavendish subpoenaed Alistair Finch over Oct 11 youth-fund timing; Finch filed two icily literal sworn paragraphs protecting his own cleared `£110K`, gutting Cavendish's Rule 52 stay. Rejecting Cavendish's recess carve-out that tried to abandon commercial West End actors, Priya Subramanian won a **unanimous 3-0 Court of Appeal judgment** before Lady Justice Ashworth dismissing Thames Broadcast's appeal with costs, refusing the stay on `£160K`, and permanently codifying Clean-Glass perpetual equal-pool residuals under UK TULRCA/*Albany* across BOTH subsidized and commercial houses (retiring **`trg_cross_thames_clean_glass_union_front`** into binding British law). Real industry scars remained intact: Thames Broadcast's `£90,000` youth grant stayed **permanently cancelled**, and Alistair Finch remained shrewdly unreformed - savoring doubled European cinema valuation and quietly disclosing his **Spring 2028 West 45th Street Broadway option for *Hargrave***.
4. **Mon Nov 15 Double Reckoning - Exact Verified Arithmetic (Beat 254):** At 4:40 PM GMT (20 minutes ahead of cutoff), Barclays cleared BOTH Nordic's `£160,000.00` free of stay (alongside St. Mark Week 45 closing at `92.3%` zero discounts -> Martha formally shredded St. Mark's Nov 15 closing docket, retiring **`trg_broadway_clause_four_winter_bridge`**) AND `£38,500.00` in Nov 11 UK regional cinema producer shares (`97%` northern turnout at `£12`, zero residual/payroll cuts). Exact Youth Access Fund total: `£14,000` (Matinees #1-2) + `£24,000` (Oct 28 412 cinemas) + `£16,000` (Matinees #3-4, hall fees waived by Kenneth Hargrave) + `£38,500` (Nov 11 450 cinemas) = **`£92,500.00` VERIFIED** (`+£2,500` surplus funding a **13th state school**!). NT's Finance Chair signed Lyttelton's December 2027 Repertory Extension permanently, retiring **`trg_south_bank_youth_endowment_pledge`** and **`trg_south_bank_autumn_repertory_transfer`** cleanly to `expired`.
5. **Beat 256 Curtain:** Season 4 closed at 9:15 PM GMT on Ewan's Sitka spruce beneath one warm ghost light echoing Beats 1, 64, 128, and 192, with Ewan's twin gleaming brass lock pins resting retired atop Gareth's unlocked Equity ledger.

### Active Triggers Entering Season 5 - THE FINAL SEASON (5 Active: 3 Core Anchors + 2 New Season 5 Hooks)
1. **`trg_offstage_parity_vow`** (`active`, Core Anchor #1): Julian & Simone deeply grounded in unarmored adult parity, preparing to return home to Grove Street in early 2028.
2. **`trg_transatlantic_coop_guild_charter`** (`active`, Core Anchor #2): Open-ledger Co-Op Guild Charter validated 3-0 by the UK Court of Appeal and solvent across both oceans entering Year Two.
3. **`trg_five_seat_repertory_equal_cast_pact`** (`active`, Core Anchor #3): Simone, Imogen Adeyemi, Rafael, Hannah Doyle, and Callum Reid heading home to Broadway as five equal co-leads.
4. **`trg_broadway_clean_glass_homecoming_pact`** (`active`, Season 5 Hook #1 - planted Beat 255): Spring 2028 St. Mark Broadway Homecoming on West 44th Street opposite Alistair Finch's West 45th Street *Hargrave* transfer - confronting the Broadway League & US commercial streaming syndicates who declare UK TULRCA stops at the Atlantic and vow to fight both Broadway Clean-Glass perpetual residuals AND five-lead equal Tony billing!
5. **`trg_coop_founder_succession_crucible`** (`active`, Season 5 Hook #2 - planted Beat 255): Julian formally committed to stepping back from the director's chair on Daniel's culminating third play (*The Open House*, 20 fresh yellow pages laid on the oak!) so the ensemble openly elects an independent peer director (with **Nadia Patel** and **Naomi Delgado's** Chicago lens in the open pool) under Equity minutes with zero covert Row Four control - proving once and for all that the Co-Op outlives its founder!

### All 5 Season 4 Operational Clocks Retired Cleanly to `expired` in Chunk 18
- `trg_chancery_ringfence_capture_audit` (`expired` at Beat 250)
- `trg_cross_thames_clean_glass_union_front` (`expired` at Beat 252 - codified into 3-0 UK Court of Appeal law)
- `trg_south_bank_youth_endowment_pledge` (`expired` at Beat 254 - `£92,500` verified, `+£2,500` surplus)
- `trg_broadway_clause_four_winter_bridge` (`expired` at Beat 254 - `£160K` cleared, St. Mark `92.3%`, closing docket buried)
- `trg_south_bank_autumn_repertory_transfer` (`expired` at Beat 254 - December Lyttelton extension locked)
