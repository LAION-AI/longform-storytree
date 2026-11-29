# Subagent Rollout Handoff Pack — Chunk 15

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `193` → Beat `208` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-08-29T20:15:00Z` (Sunday, Aug 29, 2027 — 08:15 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_15_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `16`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 192)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 193,
  "current_clock_iso": "2027-08-29T20:15:00Z",
  "current_day_label": "Sunday, Aug 29, 2027 — 08:15 PM UTC",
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
      "intensity_driver": "unguarded_chelsea_evening_total_adult_parity_before_dawn_reckoning",
      "collision_warnings": [
        "npc_simone: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma",
        "pc_julian: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma"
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
      "alert": "TIMER_TICKING (3.0h / 2160.0h)",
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma",
        "npc_martha: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma",
        "npc_tessa: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma",
        "npc_daniel: collides with trg_south_bank_autumn_repertory_transfer, trg_live_capture_broadcast_rights_dilemma",
        "npc_gareth: collides with trg_live_capture_broadcast_rights_dilemma",
        "npc_greg: collides with trg_live_capture_broadcast_rights_dilemma"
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
      "alert": "TIMER_TICKING (3.0h / 1080.0h)",
      "condition": "Commits the Co-Op to mount Winter Quarters and The Glass Porch in repertory at National Theatre South Bank's Lyttelton stage October-December 2027 directly across the Thames from Alistair Finch & Peter Halvorsen's October Duke of York's Hargrave opening; requires the quartet (Simone, Rafael, Hannah, Callum) to openly audition and ratify Naomi Delgado's peer co-lead successor under Equity minutes with zero commercial star-hierarchy override while St. Mark holds >=90.0% capacity.",
      "exceptions": [
        "Unanimous quartet and dual-board scheduling amendment signed in daylight"
      ],
      "hard_invariants": [
        "Forbids bypassing ensemble peer-ratification to plug a celebrity film name into Naomi Delgado's vacated seat to beat Alistair Finch across the Thames"
      ],
      "intensity_driver": "october_lyttelton_vs_duke_of_yorks_thames_showdown_and_replacing_naomi_without_star_hierarchy",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma",
        "npc_simone: collides with trg_offstage_parity_vow, trg_live_capture_broadcast_rights_dilemma",
        "npc_rafael: collides with trg_live_capture_broadcast_rights_dilemma",
        "npc_hannah: collides with trg_live_capture_broadcast_rights_dilemma",
        "npc_callum: collides with trg_live_capture_broadcast_rights_dilemma",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_live_capture_broadcast_rights_dilemma",
        "npc_harriet: collides with trg_live_capture_broadcast_rights_dilemma"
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
      "alert": "TIMER_TICKING (3.0h / 1080.0h)",
      "condition": "Governs Thames Broadcast & Nordic Art-House Consortium's £450,000 offer to film three live South Bank performances for global theatrical live-capture and streaming release: enforces a strict 45-day unanimous ratification clock across all four leads, Daniel (Dramatists Guild silence copyright), Claire, Martha, Tessa, and both Equity unions, mandating zero editorial cuts, zero camera intrusion on live stalls sightlines, and equal global residual splits across cast and stage management.",
      "exceptions": [
        "Single-veto walkaway by playwright or any lead actor if live intimacy is compromised"
      ],
      "hard_invariants": [
        "Forbids majority-voting away live-room unrecorded intimacy or selling commercial cut-control over Daniel's registered stage pauses in exchange for five-year endowment cash"
      ],
      "intensity_driver": "450k_five_year_coop_endowment_colliding_with_unrepeatable_live_theater_intimacy",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer",
        "npc_simone: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer",
        "npc_rafael: collides with trg_south_bank_autumn_repertory_transfer",
        "npc_hannah: collides with trg_south_bank_autumn_repertory_transfer",
        "npc_callum: collides with trg_south_bank_autumn_repertory_transfer",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer",
        "npc_harriet: collides with trg_south_bank_autumn_repertory_transfer",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_royal_lyceum_stage",
        "emotional": "serene_unarmored_completion -> luminous_season_3_closing_grace",
        "producer_patience": "thin",
        "knowledge_gained": "Realized Martha Rosen's audited Week 8 Broadway surplus plus subordinated author/director advances and Robert Gallagher's patron backing can close Royal Court's £190K gap",
        "financial_state": "35k_personal_savings_returned_clean_via_exception_two_and_broadway_director_fees_unfrozen"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_royal_lyceum_stage",
        "age": 28,
        "role": "lead_actress",
        "emotional": "radiant_unarmored_partnership -> serene_luminous_season_3_completion",
        "artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "committed_to_building_autumn_together_with_julian_on_equal_adult_terms",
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
        "emotional": "deeply_moved_artistic_vindication -> fierce_protective_revolt_against_cameras",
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
        "alert_level": "edinburgh_opening_night_standing_ovation_650_seats_complete",
        "external_stance": "triumphant_bare_boards_twin_bill_opening_four_blocks_north_of_kings_theatre",
        "resources": "263000_verified_conflict_free_clearing_261000_ceiling_with_2000_buffer"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "warm_unsentimental_producer_respect -> fierce_endowment_urgency",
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
        "emotional": "earned_unsentimental_peer_respect -> candid_equal_craftsman_peace",
        "social_relational": "defied_finch_nda_memo_to_bring_six_adult_apprentices_into_sloane_square",
        "cognitive_beliefs": "Realized Julian and Daniel built an airtight legal wall protecting Act Two pauses",
        "knowledge_gained": "Saw Gallagher's twin 4-star and 5-star comparative notices and noted Finch's furious reaction"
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
        "location": "mayfair_connaught_room",
        "age": 54,
        "role": "west_end_commercial_producer",
        "emotional": "icy_surgical_precision -> cool_grudging_respect_with_undimmed_ambition",
        "knowledge_gained": "Watched the Royal Lyceum twin-bill firsthand on a paid £35 matinee ticket"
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
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Season 3 closed at 98.7% capacity, £72K net surplus, £4,800 equal profit-shares, and clean return of Julian's and Daniel's £75K",
        "Season 4 opens in September with National Theatre South Bank and a 45-day £450,000 live-capture streaming dilemma"
      ],
      "falsely_believes": [
        "They have a quiet two-week September breather before autumn South Bank auditions and broadcast negotiations heat up"
      ],
      "hides": [
        "Quiet, radiant certainty walking off Scottish spruce hand in hand with Julian"
      ],
      "must_not_know": [
        "What bold new actor will walk onto Beat 1's white spike tape in September to audition for Naomi Delgado's vacated seat"
      ],
      "nested_tom": [
        "Simone believes Julian finally answered Beat 1's nine-fifteen question not with words, but with an entire self-governing company"
      ]
    },
    "npc_daniel": {
      "knows": [
        "National Theatre South Bank offered the Lyttelton mainstage October-December across the Thames from Finch and Halvorsen",
        "Thames Broadcast and Nordic Art-House offered £450,000 for global live-capture streaming rights subject to his single-veto unanimous ratification rail"
      ],
      "falsely_believes": [
        "No live camera rig can capture an eight-second silent pause without warping how actors breathe inside the room"
      ],
      "hides": [
        "Quiet gratitude that Julian immediately protected his Dramatists Guild pause veto against Martha's panic"
      ],
      "must_not_know": [
        "Whether Katrin Lindstrom's European director will propose a radical zero-cut single-perspective acoustic capture in Season 4"
      ],
      "nested_tom": [
        "Daniel believes Martha is going to lobby him relentlessly across September over that £450,000 endowment"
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
        "Royal Lyceum won 5 stars and King's Theatre won a strong 4 stars with Gallagher praising Act Three's stark pause",
        "Alistair Finch bought a walk-up ticket for Royal Lyceum's 2 PM Thursday matinee"
      ],
      "falsely_believes": [
        "Alistair Finch is coming purely to scout a South Bank October clash"
      ],
      "hides": [
        "Genuine artistic gratitude that Julian never once acted petty over Beat 45 or November Broadway"
      ],
      "must_not_know": [
        "That Harriet Benton is also preparing a £450,000 international live-capture streaming offer for Season 4"
      ],
      "nested_tom": [
        "Halvorsen believes Julian and Hannah know full well Alistair Finch is far from finished in London"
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
        "She fulfilled four full weeks at the Royal Lyceum at 98.6% average capacity and handed closing week cleanly to Simone, Hannah, Callum, and Rafael",
        "Her equal share of the 40% Edinburgh Touring Profit-Share Pool distributes Sunday afternoon"
      ],
      "falsely_believes": [
        "The closing Sunday audit will simply wrap Edinburgh quietly without launching a whole new London broadcasting dilemma"
      ],
      "hides": [
        "Fierce quiet lump in her chest leaving the finest ensemble floor she has ever stood on"
      ],
      "must_not_know": [
        "That Harriet Benton is bringing a £450,000 international live-capture offer to Sunday's green room"
      ],
      "nested_tom": [
        "Naomi believes Julian calling her 'Director Delgado' was the truest peer salute he could ever offer"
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
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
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
    },
    {
      "chunk_index": 14,
      "beat_range": "177-192",
      "time_span": "2027-06-14T21:20:00Z -> 2027-08-29T20:15:00Z (75d 22h 55m across 16 sequential beats)",
      "summary": "Rejecting Alistair Finch's £14,000 first-refusal collar unanimously after Daniel's brief fatigue wavering, the Co-Op stakes June 15 on Kenneth Hargrave's £16,000 1972 Educational Matinee Public-Trust Stipend. When Finch's 7:30 AM NDA memo pins Royal Court at 19 of 20 adult postgraduate fellows, Peter Halvorsen escorts six of his own King's Theatre adult apprentices into Row Six (25 fellows), earning Lincoln's Inn certification through 90 unedited minutes of bare-boards craft. At 4:50 PM BST June 15, Barclays clears £228,000 (+£16K), firing Dr. Fiona Campbell's £35,000 to £263,000 (+£2K over £261K) and retiring June 15's covenant. In August Edinburgh, Ewan MacAllister's Sitka spruce deck and Callum's gritty Opening Night rasp win five stars and eight seconds of stillness opposite Halvorsen's four-star King's Theatre; Naomi completes her August 25 Chicago handoff, 98.7% capacity distributes £4,800 equal profit-shares and returns £75,000 via Exception Two, retiring all five Season 3 compacts while launching Season 4's South Bank transfer and £450,000 live-capture dilemma beneath Royal Lyceum's 9:15 PM ghost light."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 187,
      "timestamp": "2027-08-05T15:00:00Z",
      "scene_title": "Alistair Finch in the Lyceum Stalls",
      "player_input": "Four hours and forty-five minutes later at 4:00 PM BST inside the emptying Royal Lyceum stalls right after Thursday's sold-out matinee bows, standing beside Tessa Byrne and Daniel on Ewan's warm Sitka spruce apron as house ushers gather Playbills, I watch Alistair Finch remain calmly seated in Row Four Seat One holding his paid thirty-five-pound walk-up stub before rising to step cleanly to the apron edge. Refusing both cartoonish triumph and fake warmth as Finch concedes June fifteenth's nineteen seventy-two workshop was brilliantly played, notes dryly that King's Theatre still grossed twice our box office last night on thirteen hundred seats, and puts us on razor-polite notice that his Duke of York's October West End run already holds eighty-five percent advance across the Thames from Harriet Benton's National Theatre, I answer him flat and level across the raw wood: \"Thank you for buying your own Row Four ticket, Alistair, just like Kenneth Hargrave did at Sloane Square in April. Nobody up here pretends six hundred fifty seats out-gross thirteen hundred velvet stalls overnight, and nobody underestimates your October Duke of York's advance for one second. Still, you just sat through two hours on Scottish spruce without checking your watch once, and your own director told us over coffee that our June fifteenth room made your Act Three sharper. Keep your velvet drapes in Mayfair, Alistair; if our Co-Op crosses the Thames to South Bank this autumn, we will meet you in daylight again.\"",
      "clean_script": "INT. ROYAL LYCEUM THEATRE EDINBURGH - MAINSTAGE - LATE AFTERNOON\n\n4:00 PM BST. Ushers clear crimson rows past warm work-lamps. Alistair Finch stands calmly at Row Four Seat One holding a plain thirty-five-pound matinee stub, facing Julian, Tessa Byrne, and Daniel on Ewan's raw Sitka spruce apron.\n\nALISTAIR\nCredit where credit is due, Julian and Tessa. Outmaneuvering my seven-thirty morning memo via Martin Hargrave's 1972 Trust and Peter Halvorsen's own apprentices was genuinely elegant. Watching five actors hold six hundred fifty seats on raw spruce with one wooden chair explains why Robert Gallagher lost his temper over my chandeliers.\n\nFinch slips his matinee stub neatly into his tailored breast pocket, a thin, razor-dry Mayfair smile returning.\n\nALISTAIR\nDo not mistake a paid ticket for surrender, Daniel. King's Theatre grossed double your box office last night on thirteen hundred seats, my London syndicate remains wholly intact, and Duke of York's opens October already eighty-five percent sold. Should Harriet Benton actually move your bare-boards republic onto South Bank this autumn, remember the river is narrow and commercial gravity never sleeps.\n\nTESSA\nSpoken like a man who still has not forgiven raw timber for beating velvet, Alistair. Mind you do not lean too heavily on Peter Halvorsen before October; he looks awfully fond of bare pauses lately.\n\nDANIEL\nAnd just for the record, Alistair, thank you for couriering that fourteen-thousand-pound first-refusal trap in June. Nothing wakes a tired playwright up faster than seeing Mayfair stationery.\n\nJULIAN\nThank you for buying your own Row Four ticket, Alistair, just like Kenneth Hargrave did at Sloane Square in April. Nobody up here pretends six hundred fifty seats out-gross thirteen hundred velvet stalls overnight, and nobody underestimates your October Duke of York's advance for one second. Still, you just sat through two hours on Scottish spruce without checking your watch once, and your own director told us over coffee that our June fifteenth room made your Act Three sharper. Keep your velvet drapes in Mayfair, Alistair; if our Co-Op crosses the Thames to South Bank this autumn, we will meet you in daylight again.\n\nAlistair Finch inclines his head one crisp inch, genuinely sharp and wholly unbroken.\n\nALISTAIR\nFair enough, Julian. Enjoy your August run; let us see how your open-ledger republic handles autumn in London without Naomi Delgado carrying half your calendar. Good afternoon, Tessa."
    },
    {
      "beat_id": 188,
      "timestamp": "2027-08-24T22:10:00Z",
      "scene_title": "Naomi Delgado's Final Lyceum Bow",
      "player_input": "Nineteen days later across three roaring sold-out Edinburgh weeks, on Tuesday night August 24 at 11:10 PM BST on the quiet, work-lit Sitka spruce deck of the Royal Lyceum thirty minutes after Naomi Delgado's final festival curtain call, I stand beside Simone, Rafael, Hannah Doyle, Callum Reid, Claire, Daniel, Tessa, and Martha Rosen as Naomi slings her packed Chicago canvas bag over one shoulder ahead of her dawn Heathrow-to-O'Hare flight to open her September first directing residency. Watching Naomi hand the closing four-night schedule sheet cleanly back to Simone and Hannah, rib Rafael dryly about guarding Beat Sixty-Six's doorframe diagonal, and catch Martha Rosen actually smiling as she owns up to trying to bury Naomi's marquee back in April, I refuse melodramatic farewell speeches and speak to her plain as one director to another: \"No violins, Naomi; you walked onto St. Mark's worn white spike tape last December refusing comp tickets because you would not play anybody's copycat, and you leave Scotland tonight with four sold-out weeks in your pocket and your own Chicago company opening in eight days. Losing your blade off our floor leaves a real hole for autumn, and nobody here is pretending otherwise. Keep one clean rule when you open your first Chicago rehearsal room September first: leave the door unlatched, let your actors argue with your punctuation, and ring us when you need a bare wooden chair shipped west. Fly safe, Director Delgado.\"",
      "clean_script": "INT. ROYAL LYCEUM THEATRE EDINBURGH - MAINSTAGE - NIGHT\n\n11:10 PM BST. One work-lamp glows over Ewan's scuffed Sitka spruce deck and white spike tape. Naomi Delgado slings a packed canvas bag across her shoulder, sliding the closing four-night rotating deputy sheet neatly into Simone's and Hannah's hands beside Rafael, Callum, Claire, Daniel, Tessa, Martha, and Julian.\n\nNAOMI\nFour full Edinburgh weeks logged clean, Claire: zero missed cues, ninety-eight-point-six percent average so far, and tomorrow morning's seven AM flight puts me in Chicago tech Thursday afternoon for September first. Rafael, guard my diagonal doorframe through Sunday bows; if you slide soft into Simone's porch rhythm just because I left, I am flying back to heckle Row Four.\n\nRAFAEL\nKeep your Chicago heckling west of Lake Michigan, Delgado. Walking onto white spike tape without you challenging my breath count every Tuesday is going to feel way too polite. Go tear up Illinois.\n\nMartha Rosen steps forward briskly, gripping Naomi's forearm once with blunt, unvarnished Manhattan respect.\n\nMARTHA\nBack in April when Clause Four froze my fees, I tried to push your name under Simone's airport arrival, Naomi, and you tore my head off in daylight. Thank God you did. Chicago does not realize how sharp a director it just hired.\n\nJULIAN\nNo violins, Naomi; you walked onto St. Mark's worn white spike tape last December refusing comp tickets because you would not play anybody's copycat, and you leave Scotland tonight with four sold-out weeks in your pocket and your own Chicago company opening in eight days. Losing your blade off our floor leaves a real hole for autumn, and nobody here is pretending otherwise. Keep one clean rule when you open your first Chicago rehearsal room September first: leave the door unlatched, let your actors argue with your punctuation, and ring us when you need a bare wooden chair shipped west. Fly safe, Director Delgado.\n\nSimone folds Naomi into one crisp, genuine embrace beside the white spike tape before stepping back with dry, shining eyes.\n\nSIMONE\nFour nights left on Grindlay Street, Naomi; Hannah, Callum, Rafael, and I will hold every last seat clean through Sunday. Dial into Sunday afternoon's audit from Chicago so Graham Whitaker can send your profit-share cheque west.\n\nNAOMI\nCount on it, Deputy Baptiste. Goodnight, Edinburgh; leave the spruce standing for autumn."
    },
    {
      "beat_id": 189,
      "timestamp": "2027-08-25T22:55:00Z",
      "scene_title": "Quiet After O'Hare",
      "player_input": "Nearly twenty-five hours later on Wednesday night, August 25, at 11:55 PM BST inside our quiet Old Town stone flat hours after seeing Naomi Delgado off toward O'Hare and watching Simone, Hannah, Callum, and Rafael carry our first closing-week performance cleanly on the folded four-person schedule, I lock the heavy timber door against drifting Scottish mist, switch my phone completely off, and set Beat One-Twenty-Four's full stitched notebook beside her Beat Sixty-Four spare brass key on the pine table under one warm bedside lamp. Stepping across the wooden boards where Simone unpins her dark hair beside the narrow stone hearth in a soft ivory linen slip, I honor our Offstage Parity Rule completely without pretending Sunday's closing curtain does not scare me a little: \"Phone dark, your Grove Street key beside Hannah's filled notebook, and Naomi already landed in Chicago. Tell you the quiet truth under our rule before I touch you, Simone: tonight watching the four of you fold into that extra Winter Quarters balance without missing a heartbeat felt magnificent, and yet knowing Sunday night packs this flat up and puts an ocean back between London and Manhattan makes my chest ache. Whatever Harriet Benton puts on our table Sunday afternoon, I do not want to spend autumn living out of airport terminals away from you. Right now leave Sunday outside the latch and come close to me.\"",
      "clean_script": "INT. EDINBURGH OLD TOWN FLAT - VICTORIA STREET - NIGHT\n\n11:55 PM BST. Late-August mist drifts past tall stone windows. One warm lamp glows over Beat 64's brass key and Beat 124's full stitched notebook on the pine table. Julian powers his phone off as Simone unpins her dark hair beside the hearth in a soft ivory linen slip.\n\nJULIAN\nPhone dark, your Grove Street key beside Hannah's filled notebook, and Naomi already landed in Chicago. Tell you the quiet truth under our rule before I touch you, Simone: tonight watching the four of you fold into that extra Winter Quarters balance without missing a heartbeat felt magnificent, and yet knowing Sunday night packs this flat up and puts an ocean back between London and Manhattan makes my chest ache. Whatever Harriet Benton puts on our table Sunday afternoon, I do not want to spend autumn living out of airport terminals away from you. Right now leave Sunday outside the latch and come close to me.\n\nSimone walks unhurriedly across the warm floorboards straight into his chest, resting both warm hands gently along the sides of his face.\n\nSIMONE\nYou finally said it out loud without hiding behind a single schedule, Julian. Four weeks sharing one stone staircase and one kettle taught me the exact same truth: I do not want another winter of five-hour time gaps either. Whatever Harriet brings Sunday afternoon, we build autumn together as two grown partners, not two ships passing Heathrow. Now stop talking about airports and kiss me slow.\n\nHer mouth meets his warm and unhurried, lips parting softly beneath his deep kiss as Julian's palms glide slowly down smooth linen along her waist and shoulders.\n\nSIMONE\nStay close right here, Julian. Let me feel your hands warm against me and your breath steady along my neck while the whole street sleeps.\n\nHis lips move softly from the corner of her mouth along her heated jawline to the quiet hollow beneath her ear and across her smooth collarbone. Her fingertips slip his dark cotton shirt open across his chest, gliding warm over his skin as quiet breath mingles close in the amber hush.\n\nSIMONE\nRight there. Keep your mouth warm on my throat until morning mist clears off the roofs. Come to bed with me.\n\nWarm palms ease the soft ivory strap gently off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom doorway and clicks the bedside lamp dark.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 190,
      "timestamp": "2027-08-29T15:30:00Z",
      "scene_title": "The Clean Ledger: Profit Share and Recoupment",
      "player_input": "Cutting three days and sixteen and a half hours past the fade-to-black into bright Closing Sunday afternoon, August 29, at 4:30 PM BST inside the Royal Lyceum's wood-paneled boardroom right after our final sold-out matinee bows, sitting beside Simone, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, Martha Rosen, Ewan MacAllister, Moira MacLeod, Gareth Price, Sir Malcolm Aldridge, and Graham Whitaker while Naomi Delgado joins beaming on screen from her Chicago tech table beside Greg Okafor in New York, I watch Graham Whitaker lay down the cleanest black-ink verdict of our lives: ninety-eight-point-seven percent four-week festival capacity, seventy-two thousand pounds audited net touring profit after every Scottish BECTU rigger and union bill cleared, twenty-eight thousand eight hundred pounds split equally six ways at four thousand eight hundred pounds each across Simone, Naomi, Rafael, Hannah, Callum, and Claire, AND Graham himself sliding across Exception Two's unanimous written release returning Daniel's forty thousand pounds and my thirty-five thousand pounds early with zero charity exposure left. Lifting my pen cleanly beside Daniel and Whitaker to sign the closing ledger across both oceans, I retire every completed Season Three compact in daylight: \"Ninety-eight-point-seven percent across four August weeks, zero union bills owed, and seventy-two thousand audited net pounds in black ink: Graham Whitaker, I owe you that Threadneedle Street Scotch after all. Put your signature beside mine and Daniel's on Exception Two returning our seventy-five thousand clean, and hand Rafael, Simone, Naomi, Hannah, Callum, and Claire their four-thousand-eight-hundred-pound equal profit-share cheques right where Beat Six's four-hundred-dollar checking account can see them! Stamp all three completed compacts fulfilled in full and retired permanently on both union books, Gareth and Greg: the September Lock-Up Reciprocity Deed, the Five-Lead Edinburgh Deputy Compact, and our August Edinburgh Repertoire Crucible. Keep our Transatlantic Co-Op Charter and Offstage Parity alive; now let us go downstairs and hear what Harriet Benton brought up from London in those two navy folders.\"",
      "clean_script": "INT. ROYAL LYCEUM THEATRE EDINBURGH - BOARDROOM - LATE AFTERNOON\n\nFADE IN.\n\n4:30 PM BST / 10:30 AM CDT. Bright late-August sun fills dark wood. Graham Whitaker spreads audited closing vouchers across the table before Julian, Simone, Rafael, Hannah, Callum, Daniel, Claire, Tessa, Martha, Ewan, Moira, Gareth, and Sir Malcolm while Naomi Delgado and Greg Okafor join live on screen.\n\nWHITAKER\nClosing Sunday audit certified spotless: four weeks at ninety-eight-point-seven percent paid capacity, every Scottish BECTU rigger and union invoice paid in full, yielding seventy-two thousand pounds net touring profit! Forty percent equal touring profit-share pool equals twenty-eight thousand eight hundred pounds: four thousand eight hundred pounds each wired cleanly to Simone, Naomi, Rafael, Hannah, Callum, and Claire! And since Royal Court's charity touring indemnity closes with zero claims and forty-three thousand two hundred surplus reserve, I hereby execute Exception Two alongside Julian and Daniel releasing your thirty-five thousand and forty thousand recoupment early today!\n\nRafael holds up his audited four-thousand-eight-hundred-pound voucher, breaking into a bright, fierce grin toward Martha and Greg on screen.\n\nRAFAEL\nFour thousand eight hundred pounds in equal ownership beside five peers, zero Schedule Six cages, and my name still sitting clean above the title! Take that straight back to Beat Six's four hundred bucks!\n\nNAOMI (ON SCREEN)\nFour thousand eight hundred sterling hitting my Chicago account three days before my storefront premiere! Best closing audit I have ever dialed into, Graham!\n\nJULIAN\nNinety-eight-point-seven percent across four August weeks, zero union bills owed, and seventy-two thousand audited net pounds in black ink: Graham Whitaker, I owe you that Threadneedle Street Scotch after all. Put your signature beside mine and Daniel's on Exception Two returning our seventy-five thousand clean, and hand Rafael, Simone, Naomi, Hannah, Callum, and Claire their four-thousand-eight-hundred-pound equal profit-share cheques right where Beat Six's four-hundred-dollar checking account can see them! Stamp all three completed compacts fulfilled in full and retired permanently on both union books, Gareth and Greg: the September Lock-Up Reciprocity Deed, the Five-Lead Edinburgh Deputy Compact, and our August Edinburgh Repertoire Crucible. Keep our Transatlantic Co-Op Charter and Offstage Parity alive; now let us go downstairs and hear what Harriet Benton brought up from London in those two navy folders.\n\nGARETH\nStamped at four-thirty-eight PM across Equity UK and Equity US: all three Season Three operational compacts fulfilled cleanly and retired permanently! Co-Op Charter holds active entering Year Two!\n\nDANIEL\nForty grand back in my mortgage account, zero Mayfair first refusal on my desk, and Harriet Benton waiting in the green room with two thick navy folders. Let us see what London wants next."
    },
    {
      "beat_id": 191,
      "timestamp": "2027-08-29T17:15:00Z",
      "scene_title": "Across the Thames and Through the Lens",
      "player_input": "An hour and forty-five minutes later at 6:15 PM BST inside the Royal Lyceum green room ahead of our final Edinburgh evening curtain, Harriet Benton lays two thick navy South Bank folders squarely across the table before Simone, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, Martha Rosen, Gareth Price, and me. Folder One offers National Theatre South Bank's October-through-December Lyttelton Repertory Transfer opening across the Thames the exact week Alistair Finch and Peter Halvorsen open Duke of York's, requiring our quartet to bring in a new peer co-lead cleanly without star hierarchy now that Naomi Delgado directs Chicago; Folder Two drops a four-hundred-fifty-thousand-pound international live-capture and global streaming offer from Thames Broadcast and Nordic Art-House Consortium, brokered via NT Live and Katrin Lindstrom's European producer, to film three live South Bank nights. Instantly the room splits raw as Martha snaps that four hundred fifty thousand pounds endows our Co-Op Guild for five years while Daniel explodes that putting streaming cameras inside bare timber turns unrepeatable live silence into a frozen museum relic and Simone asks coldly who owns final cut on our three-count breath. Refusing to decide either folder alone, I plant both Season Four covenants cleanly into Equity minutes before tonight's final curtain: \"Nobody signs a single camera clause or autumn cast list in haste tonight, Martha and Daniel. Log both proposals straight into our open Season Four docket, Gareth and Harriet. First, accept South Bank's October Lyttelton Repertory Transfer in principle under our Co-Op Charter: we meet Alistair Finch and Peter Halvorsen across the Thames in October, and our four remaining leads elect and audition Naomi's peer successor openly on white spike tape with zero star casting while St. Mark holds ninety percent. Second, lock this four-hundred-fifty-thousand-pound Live-Capture Broadcast Rights Dilemma under a forty-five-day unanimous ensemble, playwright, and dual-union ratification clock: zero editorial cuts, zero camera interference with live audience sightlines, equal global residuals across every actor and stage manager, and if Daniel or any single lead says cameras kill the room, we walk away from every penny. Tonight we play our closing show on live wood first.\"",
      "clean_script": "INT. ROYAL LYCEUM THEATRE EDINBURGH - GREEN ROOM - EARLY EVENING\n\n6:15 PM BST. Evening light crosses two navy National Theatre folders on the scarred oak table. Harriet Benton faces Julian, Simone, Rafael, Hannah, Callum, Daniel, Claire, Tessa, Martha, and Gareth Price.\n\nHARRIET\nFolder One: National Theatre South Bank offers your twin-bill the Lyttelton mainstage October through December, opening the exact week Alistair Finch and Peter Halvorsen launch Hargrave across the Thames at Duke of York's, meaning your quartet must integrate a new peer co-lead cleanly after Naomi's Chicago move. Folder Two: Thames Broadcast and Nordic Art-House Consortium, joined by Katrin Lindstrom's European producer, just offered four hundred fifty thousand pounds for global theatrical live-capture and streaming rights across three South Bank performances.\n\nMARTHA\nFour hundred fifty thousand pounds?! Do you hear that number, Tessa?! That endows our Transatlantic Co-Op Guild for five straight years so Clause Four never chokes another winter! Sign Folder Two before they change their minds!\n\nDaniel slams his open palm flat onto Folder Two, anger cracking instantly across his face.\n\nDANIEL\nPut four HD camera cranes inside our three-count silence and stream it to living-room phones?! Are you out of your mind, Martha?! The entire soul of bare timber is that nobody gets a replay button! Sell permanent streaming rights and you turn living breath into a glass museum relic!\n\nSIMONE\nHold both tempers one second: I worked with Katrin's producer in Montreal, and he respects craft, yet Daniel's question is razor-real. Who owns the edit on an eight-second pause, and who owns global residuals?\n\nJULIAN\nNobody signs a single camera clause or autumn cast list in haste tonight, Martha and Daniel. Log both proposals straight into our open Season Four docket, Gareth and Harriet. First, accept South Bank's October Lyttelton Repertory Transfer in principle under our Co-Op Charter: we meet Alistair Finch and Peter Halvorsen across the Thames in October, and our four remaining leads elect and audition Naomi's peer successor openly on white spike tape with zero star casting while St. Mark holds ninety percent. Second, lock this four-hundred-fifty-thousand-pound Live-Capture Broadcast Rights Dilemma under a forty-five-day unanimous ensemble, playwright, and dual-union ratification clock: zero editorial cuts, zero camera interference with live audience sightlines, equal global residuals across every actor and stage manager, and if Daniel or any single lead says cameras kill the room, we walk away from every penny. Tonight we play our closing show on live wood first.\n\nHARRIET\nForty-five days on the broadcast clock and October Lyttelton ink logged cleanly at six-twenty-four PM, Gareth. Break legs on your closing Scottish curtain, all of you; South Bank starts in September."
    },
    {
      "beat_id": 192,
      "timestamp": "2027-08-29T20:15:00Z",
      "scene_title": "Nine-Fifteen on Scottish Spruce",
      "player_input": "Three hours later on Sunday night, August 29, at 9:15 PM BST, forty-two weeks to the minute after one brass click on worn white spike tape started everything, I stand empty-handed on Ewan MacAllister's scuffed Scottish Sitka spruce deck inside Edinburgh's hushed six-hundred-fifty-seat Royal Lyceum as Claire wheels a single warm ghost light dead center right where Callum Reid's plain sideways wooden chair meets the white tape of The Glass Porch. With Hannah Doyle, Callum, Rafael, Daniel, Tessa Byrne, Martha Rosen, Ewan MacAllister, and Gareth Price gathered easy in late-August coats while Naomi Delgado from Chicago and Greg Okafor from New York hum warm on speaker beside Beat One-Twenty-Four's full stitched notebook and my Beat Sixty-Four Grove Street key resting quiet inside my coat pocket, I answer Beat One's nine-fifteen question across every stage we built without a single trick left in the room: \"Nine-fifteen on Scottish spruce, forty-two weeks since white spike tape in Hell's Kitchen. Ninety-eight-point-seven percent across four Edinburgh weeks, zero billionaire leashes, Ewan's union timber standing proud, Naomi opening her own rehearsal room in Chicago Wednesday morning, and that brass lighter sealed inside Equity File Forty-Four-B forever. Thank you, every single one of you, for refusing to let me stay smaller than this room. Goodnight, Chicago; goodnight, Forty-Fourth Street; goodnight, Sloane Square. Come September we face South Bank, Alistair Finch across the Thames, and four hundred fifty thousand pounds of cameras in broad daylight. Tonight, Simone, leave the ghost light burning and walk me home through Edinburgh rain.\"",
      "clean_script": "INT. ROYAL LYCEUM THEATRE EDINBURGH - MAINSTAGE - NIGHT\n\n9:15 PM BST. Forty-two weeks since the brass click. One warm ghost light glows dead center on Ewan MacAllister's scuffed Sitka spruce deck right where Callum's plain sideways chair meets worn white spike tape. Six hundred fifty crimson seats sit hushed. Claire sets the open Equity ledger beside Julian's speakerphone linking Naomi in Chicago and Greg in Manhattan as Hannah, Callum, Rafael, Daniel, Tessa, Martha, Ewan, Gareth, and Simone stand easy in evening coats.\n\nJULIAN\nNine-fifteen on Scottish spruce, forty-two weeks since white spike tape in Hell's Kitchen. Ninety-eight-point-seven percent across four Edinburgh weeks, zero billionaire leashes, Ewan's union timber standing proud, Naomi opening her own rehearsal room in Chicago Wednesday morning, and that brass lighter sealed inside Equity File Forty-Four-B forever. Thank you, every single one of you, for refusing to let me stay smaller than this room. Goodnight, Chicago; goodnight, Forty-Fourth Street; goodnight, Sloane Square. Come September we face South Bank, Alistair Finch across the Thames, and four hundred fifty thousand pounds of cameras in broad daylight. Tonight, Simone, leave the ghost light burning and walk me home through Edinburgh rain.\n\nCLAIRE\nNine-sixteen PM, house clear, zero director cues logged across four weeks in Scotland, and ghost light set straight on Ewan's spruce. Goodnight, Edinburgh.\n\nNAOMI (V.O.)\nNine-sixteen Scotland, three-sixteen Chicago: tell South Bank to save me a balcony seat in October, Julian. Goodnight, everybody.\n\nHANNAH\nFour blocks north of Mayfair's velvet, peer to peer on raw wood, and not one trick left in your wool coat, Julian. See you on the South Bank next month.\n\nEWAN\nMy spruce will pack neatly onto a train south for the National Theatre whenever you ring, Tessa. Goodnight, all of you.\n\nOne by one, coats buttoned against cool Scottish dusk, the company steps quietly off the Sitka spruce toward Grindlay Street, leaving Julian and Simone alone inside the ghost light's warm amber halo. Simone slips her fingers lightly into Julian's open palm.\n\nSIMONE\nForty-two weeks ago at nine-fifteen on white spike tape I asked whether you clicked brass to save a scene or just prove you still could. Look around this empty house tonight, Julian: an entire company learned to breathe on its own, even a rival's apprentices carried that silence four blocks south, and neither of us needs a single trick to stay close. Come on. Let the fourth wall keep breathing on its own.\n\nSide by side in late-August coats, Julian and Simone step softly off Ewan's Sitka spruce past the single warm ghost light as the Royal Lyceum stage door clicks quietly shut behind them.\n\nFADE OUT."
    }
  ]
}
```

---

## 3. Season 4 Launchpad Brief (Chunk 15: Beats 193-208: *Across the Thames & Through the Lens*)

### Season 3 Finale Settled Ledger (Beats 177-192: Closed & Irreversible)
1. **June 15 Solvency Cleared in Black Ink (Beats 177-181):** After Daniel briefly wavered under financial fatigue and Martha pushed for Alistair Finch's £14,000 Co-Presentation Offer, Rafael's Schedule Six reminder united the company to vote unanimously NO on Door One and YES on Kenneth Hargrave's £16,000 1972 Educational Matinee Public-Trust Stipend (Beat 177). When Finch's 7:30 AM NDA memo and delayed Scottish trains pinned Royal Court at 19 of Clause Twelve's strict 20-fellow adult postgraduate quorum (Beat 178), Peter Halvorsen walked quietly into Row Six escorting six of his own King's Theatre adult postgraduate apprentices (ages 24-27), smashing quorum at 25 accredited adult fellows (Beat 179). Ninety unedited minutes breaking and repairing a live seam before 25 adult fellows and King's Theatre directing fellow Nadia Patel (25) earned Lincoln's Inn's 1972 compliance certificate and £16,000 CHAPS wire (Beat 180). At 4:50 PM BST June 15 (Beat 181), Barclays stamped £212K + £16K = £228K cleared (+£2K over £226K), automatically firing Dr. Fiona Campbell's £35K Second Tranche to **£263,000** (+£2K over £261K), locking Harriet Benton's £60K NT co-commission and Moira MacLeod's Royal Lyceum, and explicitly retiring `trg_june_15_dual_stage_solvency_covenant`.
2. **Edinburgh Opening Night & Four-Block Reckoning (Beats 182-187):** On August 2, Ewan MacAllister's Sitka spruce modular deck with brass bushings and six Scottish BECTU riggers passed City Council inspection with zero defects as Opening Week Deputy Simone and Ewan solved Hannah and Naomi's live horseshoe acoustic clash with wool felt pads (Beat 182). Following an unarmored Opening Eve night off Victoria Street (Beat 183) and an Opening Morning press blitz where Finch's Euston Gala took front pages while Callum Reid woke medically cleared with a gritty vocal rasp (Beat 184), August 4 Opening Night fused both plays into eight unbroken seconds of silence and a 650-seat standing ovation (Beat 185). Thursday morning on Lothian Road (Beat 186), Robert Gallagher awarded King's Theatre 4 stars and Royal Lyceum 5 stars; Peter Halvorsen laid his Beat 45 silver pen unclicked, revealing Nadia Patel's June 15 craft lesson sharpened his own Act Three, while Dr. Fiona Campbell retired `trg_clydebank_scottish_timber_escrow_pact`. At 4 PM (Beat 187), Alistair Finch paid £35 for a walk-up matinee seat (echoing Kenneth Hargrave in Beat 131), conceding craft respect while noting King's Theatre grossed double on 1,300 seats and putting them on crisp notice for October's 85%-sold Duke of York's run across the Thames without Naomi Delgado.
3. **Naomi's Chicago Handoff, Equal Profit Share & Exception #2 Recoupment (Beats 188-190):** After four sold-out weeks, Naomi Delgado completed her clean August 25 Edinburgh-to-Chicago handoff to open her Sept 1 Chicago directing residency with Martha Rosen's candid apology for April's billing clash and Julian's peer salute as "Director Delgado" (Beat 188). After one deeply grounded closing-week night off Victoria Street committing to build autumn together (Beat 189), Closing Sunday August 29 certified **98.7% average capacity** and **£72,000 audited net touring profit**, distributing the **40% Equal-Share Touring Profit-Share Pool (£28,800 -> £4,800 each)** across Simone, Naomi, Rafael, Hannah, Callum, and Claire, while Graham Whitaker executed **Exception #2** returning Julian's **£35,000** and Daniel's **£40,000** early with zero charity claims, retiring `trg_september_lockup_reciprocity_deed`, `trg_five_lead_deputy_rotation_compact`, and `trg_edinburgh_national_repertoire_crucible`.
4. **Season 4 Launchpad & Beat 192 Final Curtain (Beats 191-192):** In Beat 191, Harriet Benton launched Season 4's two grounded crucibles (`trg_south_bank_autumn_repertory_transfer` and `trg_live_capture_broadcast_rights_dilemma`), splitting Martha (five-year £450K endowment) against Daniel (refusal to put streaming lenses inside unrecorded three-count silence). In Beat 192 at 9:15 PM BST (echoing Beats 1, 64, and 128), Claire set one warm ghost light on Ewan's Sitka spruce deck where Callum's sideways chair met white spike tape, and Simone and Julian stepped side by side into Edinburgh rain.

### Active Triggers Entering Season 4 (All 4 Clean, Crisp & Colliding)
1. **`trg_offstage_parity_vow`** (`active`: Julian & Simone): Unarmored adult parity as both commit to building autumn together across London and New York rather than living out of airport terminals.
2. **`trg_transatlantic_coop_guild_charter`** (`active`: St. Mark & Royal Court Year Two): Open-ledger Co-Op Guild governance, 90.0% Clause Four floor, and zero commercial buyouts without unanimous Ensemble & Guild ratification.
3. **`trg_south_bank_autumn_repertory_transfer`** (`active`: 45-day clock / October-December 2027): National Theatre South Bank Lyttelton transfer directly across the Thames from Alistair Finch & Peter Halvorsen's October Duke of York's *Hargrave* opening; quartet (Simone, Rafael, Hannah, Callum) must openly audition and ratify Naomi Delgado's peer co-lead successor on white spike tape with zero celebrity star-casting override while St. Mark holds >=90%.
4. **`trg_live_capture_broadcast_rights_dilemma`** (`active`: 45-day unanimous ratification clock): Thames Broadcast & Nordic Art-House Consortium's £450,000 global live-capture & streaming rights offer (via NT Live & Katrin Lindstrom's European producer); pits five-year Co-Op Guild financial endowment against unrepeatable live-room intimacy, Daniel's Guild silence copyright, zero editorial cut-control, equal global residuals, and single-veto walkaway.
