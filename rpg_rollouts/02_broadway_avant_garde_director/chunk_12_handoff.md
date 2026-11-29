# Subagent Rollout Handoff Pack — Chunk 12

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `145` → Beat `160` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-04-27T14:00:00Z` (Tuesday, Apr 27, 2027 — 02:00 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_12_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `13`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 144)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 145,
  "current_clock_iso": "2027-04-27T14:00:00Z",
  "current_day_label": "Tuesday, Apr 27, 2027 — 02:00 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_offstage_parity_vow",
      "name": "The Offstage Parity Rule",
      "status": "active",
      "targets": [
        "npc_simone",
        "pc_julian"
      ],
      "alert": "TIMER_TICKING (15.75h / 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "unguarded_chelsea_evening_total_adult_parity_before_dawn_reckoning",
      "collision_warnings": [
        "npc_simone: collides with trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact",
        "pc_julian: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_lyceum_slot_solvency_escrow_gate"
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
      "intensity_driver": "clause_four_automatic_fee_freeze_active_at_89_4pct_and_89_1pct",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_lyceum_slot_solvency_escrow_gate",
        "npc_martha: collides with trg_edinburgh_national_repertoire_crucible, trg_lyceum_slot_solvency_escrow_gate",
        "npc_tessa: collides with trg_edinburgh_national_repertoire_crucible, trg_lyceum_slot_solvency_escrow_gate",
        "npc_daniel: collides with trg_edinburgh_national_repertoire_crucible, trg_lyceum_slot_solvency_escrow_gate",
        "npc_gareth: collides with trg_five_lead_deputy_rotation_compact",
        "npc_greg: collides with trg_five_lead_deputy_rotation_compact",
        "npc_sir_malcolm: collides with trg_lyceum_slot_solvency_escrow_gate"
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_lead_deputy_rotation_compact, trg_lyceum_slot_solvency_escrow_gate",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_lead_deputy_rotation_compact",
        "npc_hannah: collides with trg_five_lead_deputy_rotation_compact",
        "npc_naomi: collides with trg_five_lead_deputy_rotation_compact",
        "npc_rafael: collides with trg_five_lead_deputy_rotation_compact",
        "npc_callum: collides with trg_five_lead_deputy_rotation_compact",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_lyceum_slot_solvency_escrow_gate",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_lyceum_slot_solvency_escrow_gate",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_lyceum_slot_solvency_escrow_gate",
        "npc_alistair: collides with trg_lyceum_slot_solvency_escrow_gate"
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
      "intensity_driver": "five_lead_rotating_deputy_sovereignty_and_72h_floor_suspension_rail",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_lyceum_slot_solvency_escrow_gate",
        "npc_simone: collides with trg_offstage_parity_vow, trg_edinburgh_national_repertoire_crucible",
        "npc_naomi: collides with trg_edinburgh_national_repertoire_crucible",
        "npc_rafael: collides with trg_edinburgh_national_repertoire_crucible",
        "npc_hannah: collides with trg_edinburgh_national_repertoire_crucible",
        "npc_callum: collides with trg_edinburgh_national_repertoire_crucible",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter"
      ]
    },
    {
      "trigger_id": "trg_lyceum_slot_solvency_escrow_gate",
      "name": "The Lyceum Slot & Anti-Exclusivity Escrow Audit",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_tessa",
        "npc_martha",
        "npc_moira",
        "npc_harriet",
        "npc_sir_malcolm",
        "npc_alistair",
        "npc_kenneth",
        "npc_daniel"
      ],
      "alert": "TIMER_TICKING (0.0h / 528.0h)",
      "condition": "Locks Edinburgh International Festival's prime Royal Lyceum Theatre evening twin-bill slot for August 2027 contingent on two synchronized milestones: (a) an interim £90,000 conflict-free Co-Op escrow tranche verified by 5:00 PM May 15 (ahead of June 15's full £240,000 cutoff and two weeks before Julian/Daniel's late-May London recoupment), and (b) Moira MacLeod's formal Festival patronage audit verifying zero unlawful sponsor-exclusivity lockouts by Alistair Finch's Hargrave West End gala; missing May 15's £90,000 shifts the Co-Op to a 180-seat fringe annex and voids National Theatre's £60,000 co-commission, while verified proof of Finch's sponsor-boycott interference voids his Caledonian patronage veto.",
      "exceptions": [
        "Certified festival venue force majeure closure",
        "Joint National Theatre and EIF emergency extension signed jointly by Moira MacLeod and Harriet Benton"
      ],
      "hard_invariants": [
        "Forbids bridging May 15 or June 15 with secret commercial loans, deferred actor wages, or unratified billionaire capital, forcing open-ledger solvency"
      ],
      "intensity_driver": "moira_patronage_audit_suspended_finch_caledonian_veto_yet_may_15_42k_shortfall_critical",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible",
        "npc_sir_malcolm: collides with trg_transatlantic_coop_guild_charter",
        "npc_alistair: collides with trg_edinburgh_national_repertoire_crucible",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "simone_apartment",
        "emotional": "deeply_settled_adult_closeness -> razor_act_one_cliffhanger_resolve",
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
        "emotional": "warm_grounded_pride -> luminous_unhurried_intimacy",
        "artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "celebrated_march_12_promise_kept_in_montreal_with_full_adult_parity",
        "knowledge_gained": "Read Martha's midnight email to her agent pitching a 6-evening solo homecoming blitz to thaw Clause Four fees",
        "physiological": "healthy -> acute_winter_vocal_fatigue"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "galvanized_all_in_authorship -> incandescent_earned_triumph",
        "knowledge_gained": "Realized Alistair Finch already wrote off Philippa Shaw and is betting wholly on Royal Court's £380K insolvency cutoff",
        "cognitive_beliefs": "Realized Dramatists Guild approval protects registered stage pauses and timing beats, not merely spoken lines",
        "social_relational": "begun_co_equal_next_play_collaboration_with_julian"
      }
    },
    "npc_claire": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "lighting_booth",
        "age": 31,
        "role": "stage_manager_witness",
        "emotional": "fierce_vindicated_respect -> deep_settled_command",
        "knowledge_gained": "Scheduled four final Equity standby callbacks for Tuesday 10 AM including Chicago stage veteran Naomi Delgado",
        "social_relational": "signed_permanent_resident_broadway_psm_contract"
      }
    },
    "npc_rafael": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "green_room",
        "age": 29,
        "role": "co_star_rival",
        "emotional": "galvanized_unshakeable_solidarity -> easy_veteran_command",
        "social_relational": "negotiated_original_diagonal_blocking_directly_with_naomi",
        "knowledge_gained": "Learned Julian intends to stake his own Broadway director royalties under Greg Okafor's witness to stop Martha's flash codes and protect Simone's Montreal flight",
        "psychological_defense": "refuses_guilt_trip",
        "cognitive_beliefs": "False belief shattered: Greg Okafor was in Brooklyn last night, meaning Martha met a private lawyer at Sardi's, not Equity"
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
        "alert_level": "season_3_act_1_cliffhanger_18_days_to_may_15_gate",
        "external_stance": "alistair_finch_pitched_150k_hargrave_centenary_preview_targeting_royal_lyceum_august_slot",
        "resources": "48k_verified_vs_90k_may_15_lyceum_gate_42k_short_with_18_days_left_and_september_recoupment_lockup_demanded"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "clipped_chastened_realism -> fierce_clear_eyed_grit",
        "social_relational": "co_founded_permanent_transatlantic_coop_guild_charter_with_tessa_and_both_unions",
        "cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright",
        "knowledge_gained": "Judge Halpern lifted Lindholm's bad-faith freeze with legal fees, releasing £110K to repay Hannah and Chelsea bridge patrons cleanly"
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
        "location": "exiting_broadway_to_chicago_permanently",
        "age": 49,
        "role": "visiting_director_consultant",
        "emotional": "poised_predatory_curiosity -> dry_respectful_concession",
        "social_relational": "conceded_defeat_cleanly_and_withdrew_from_st_mark",
        "cognitive_beliefs": "Realized Julian and Daniel built an airtight legal wall protecting Act Two pauses"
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
        "emotional": "serene_unsentimental_peer_peace -> crisp_watchful_stewardship",
        "knowledge_gained": "Rejected Lindholm's resignation-for-solvency trap outright after spotting Finch's supervisory takeover clause",
        "social_relational": "reached_hard_won_unsentimental_artistic_peace_with_julian_without_erasing_2023",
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
        "emotional": "earned_vigilant_partnership -> sharp_generous_deputy_command",
        "social_relational": "elected_week_one_rotating_lead_deputy_with_locked_4_4_co_lead_parity",
        "knowledge_gained": "Learned St. Mark dipped to 89.4% and Martha's bridge investors want a solo-star Simone homecoming blitz"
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
        "emotional": "exhausted_combative_frustration -> galvanized_sovereign_ownership",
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
        "emotional": "guarded_institutional_scrutiny -> crisp_allied_urgency",
        "knowledge_gained": "Received Daniel's modular deck blueprint and stamped Five-Lead Deputy Compact; confirmed Moira MacLeod flies to London next Friday"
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
        "location": "chelsea_bookshop_cafe",
        "emotional": "icy_solicitor_precision -> firm_principled_restraint",
        "knowledge_gained": "Learned two UK trusts including Caledonian Arts Trust cited Hargrave October exclusivity to withdraw £85K from Edinburgh",
        "cognitive_beliefs": "False belief shattered: learned Finch may be using Hargrave estate exclusivity to block UK trusts from funding Edinburgh",
        "social_relational": "delivered_signed_hargrave_estate_clarification_letter_without_breaching_october_license"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Julian silenced his phone and shut his notebook without being asked",
        "St. Mark closed 91.8% cleanly across four nights each for herself and Naomi"
      ],
      "falsely_believes": [
        "Tomorrow morning's 10:00 AM Co-Op link will mostly deliver good news from Moira MacLeod's patronage audit"
      ],
      "hides": [
        "Deep quiet joy feeling wholly unguarded beside Julian in late April dusk"
      ],
      "must_not_know": [
        "That Royal Court's two dissenting Finance trustees just filed a statutory recoupment lock-up demand extending Julian's and Daniel's repayment to September"
      ],
      "nested_tom": [
        "Simone believes whatever Finch throws tomorrow, they meet it far stronger for taking tonight cleanly"
      ]
    },
    "npc_daniel": {
      "knows": [
        "Winter Quarters opens March 5 on bare wooden boards with his Guild rights intact",
        "His £40,000 advance and Julian's £35,000 savings remain locked until spring box-office recoupment"
      ],
      "falsely_believes": [
        "Owen Pritchard's Sunday Times front page will be an unvarnished triumphal piece praising Julian"
      ],
      "hides": [
        "Quiet awe realizing he never once regretted betting his play on this room"
      ],
      "must_not_know": [
        "That Owen Pritchard is still printing Beat 90's Entry 02-B and Beat 43's confession verbatim inside the Sunday lead"
      ],
      "nested_tom": [
        "Daniel believes Tessa's bare-boards cut actually fits Winter Quarters' stark inheritance drama better than period paneling"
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
        "Playing Simone's warm stillness at night and Naomi's frostier diagonal in afternoon put-ins takes serious mental discipline",
        "Naomi respects direct craft bluntness with zero sugarcoating"
      ],
      "falsely_believes": [
        "He has plenty of weeks to separate both rhythms cleanly before late March"
      ],
      "hides": [
        "Real physical fatigue creeping into his knees from eight shows plus afternoon put-ins"
      ],
      "must_not_know": [
        "That Simone's Montreal camera tests are about to shift ten days earlier"
      ],
      "nested_tom": [
        "Rafael believes Martha is one bad snowstorm away from panicking over her 92% line"
      ]
    },
    "npc_martha": {
      "knows": [
        "Her producer fees and Julian's director fees are officially frozen to zero until St. Mark hits 90.0% for two straight weeks",
        "Kenneth Hargrave visited Royal Court Friday and was rattled by Finch's Caledonian exclusivity"
      ],
      "falsely_believes": [
        "Simone will quietly accept taking six evening performances a week once she sees St. Mark's 89.1% ledger"
      ],
      "hides": [
        "A quiet impulse to email Simone's agent privately later this week if advance sales stay flat"
      ],
      "must_not_know": [
        "That Alistair Finch is about to pitch Edinburgh's patronage chair £150,000 directly for the Royal Lyceum slot"
      ],
      "nested_tom": [
        "Martha believes Julian's calm countersignature hides genuine anxiety over living on zero fees until late May"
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
        "Julian surrendered the brass lighter permanently and his actors breathed clean through the double pen-click",
        "His Broadway transfer angle at St. Mark is over"
      ],
      "falsely_believes": [
        "Julian might still get bruised badly by whoever Lindholm flew in from London"
      ],
      "hides": [
        "Genuine parting respect for a younger director who actually outgrew his own cage"
      ],
      "must_not_know": [
        "That Lindholm's London guest is Hannah Doyle"
      ],
      "nested_tom": [
        "Halvorsen believes Julian's real test begins now that the myth is gone"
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
        "Kenneth Hargrave paid for his own Row Four return and had zero idea Finch used his uncle's name against Edinburgh trusts"
      ],
      "falsely_believes": [
        "St. Mark will clear ninety percent cleanly Sunday so Clause Four stays un-triggered"
      ],
      "hides": [
        "Quiet pleasure watching Callum's sideways chair rattle Alistair Finch's own autumn flagship executor"
      ],
      "must_not_know": [
        "That St. Mark's Saturday gross is already slipping toward 89.1%"
      ],
      "nested_tom": [
        "Hannah believes Kenneth Hargrave is a principled former solicitor who will pull Finch's addendum first thing Monday"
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
        "Julian refused to favor Simone from Row Four even when Simone snapped at her",
        "Simone accepted Naomi's six-inch upstage pivot peer to peer with zero lingering frost"
      ],
      "falsely_believes": [
        "Tomorrow's Wednesday matinee will pass without any press ambush from London"
      ],
      "hides": [
        "Rare, bright exhilaration realizing she and Simone just elevated the play beyond what either built alone"
      ],
      "must_not_know": [
        "That Alistair Finch's London trade story on St. Mark's Clause Four freeze hits online tomorrow afternoon"
      ],
      "nested_tom": [
        "Naomi believes Julian's refusal to play referee today sealed trust across the entire Broadway cast"
      ]
    },
    "npc_tessa": {
      "knows": [
        "St. Mark closed Week 22 at 91.8% under the 4/4 co-lead split",
        "Moira MacLeod confirmed Kenneth Hargrave's letter opens the patronage audit Monday at 9:00 AM"
      ],
      "falsely_believes": [
        "Monday's patronage audit will give Royal Court a clean, uncontested run to raise the remaining £42,000 before May 15"
      ],
      "hides": [
        "Fierce quiet joy hearing Naomi hand the deputy gavel straight to Hannah Doyle across the Atlantic"
      ],
      "must_not_know": [
        "That Royal Court's two dissenting Finance Committee trustees are drafting an emergency creditor-lockup motion right now after afternoon tea with Finch's City intermediary"
      ],
      "nested_tom": [
        "Tessa believes Alistair Finch is finally on his heels for the first time since March"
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
        "Julian absorbed his angry pushback without pulling rank, and turning the chair sideways into half-shadow unlocked Act Two completely"
      ],
      "falsely_believes": [
        "That harsh lighting moment was just a lucky accidental fix rather than the whole visual signature that will stun critics on March 5"
      ],
      "hides": [
        "Fierce quiet respect realizing he can lose his temper honestly in Julian's room and come out stronger"
      ],
      "must_not_know": [
        "That Alistair Finch's The Harbour Lease is already drawing £145 corporate sellouts down the road at Duke of York's"
      ],
      "nested_tom": [
        "Callum believes Hannah Doyle now completely trusts Julian's hands-off Row Four discipline"
      ]
    },
    "npc_sir_malcolm": {
      "knows": [
        "Royal Court is legally bound to May 15's £90,000 Lyceum interim gate with £48,000 currently verified",
        "Julian's £35K and Daniel's £40K recoupment cannot legally release until late May"
      ],
      "falsely_believes": [
        "His two dissenting Finance Committee trustees from January's 7-2 vote have fully accepted the Co-Op Charter"
      ],
      "hides": [
        "Quiet unease knowing forty-two thousand pounds in twenty-two days leaves zero margin for boardroom friction"
      ],
      "must_not_know": [
        "That Alistair Finch is about to hand those exact two Finance trustees a statutory pretext to demand a September lock-up on Julian's and Daniel's recoupment"
      ],
      "nested_tom": [
        "Sir Malcolm believes Moira's patronage audit could reopen Caledonian Arts Trust grants just in time"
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
        "National Theatre's £60,000 co-commission lapses automatically at 5:00 PM May 15 if the Co-Op misses £90,000 and loses the Royal Lyceum",
        "Royal Court's Finance Committee is demanding a September lock-up on Julian's and Daniel's recoupment"
      ],
      "falsely_believes": [
        "Julian and Daniel will reluctantly hesitate over extending their personal illiquidity to September"
      ],
      "hides": [
        "Quiet awe watching an entire transatlantic ensemble hold zero panic under an 18-day £42,000 clock"
      ],
      "must_not_know": [
        "Whether St. Mark clears Week 23 above 90.0% this Sunday to thaw Clause Four"
      ],
      "nested_tom": [
        "Harriet believes Alistair Finch finally overplayed his hand by crossing Kenneth Hargrave and triggering Moira's patronage audit"
      ]
    },
    "npc_moira": {
      "knows": [
        "Kenneth Hargrave's estate clarification letter officially suspended Caledonian Arts Trust's August exclusion clause yesterday",
        "The Co-Op stands at £48,000 verified against May 15's £90,000 Royal Lyceum cutoff with 18 days remaining"
      ],
      "falsely_believes": [
        "Caledonian Arts Trust's board will take at least two weeks to reconvene before reconsidering any Edinburgh grant"
      ],
      "hides": [
        "Fierce quiet respect watching Julian refuse billionaire rescue even while staring at a September lock-up on his own savings"
      ],
      "must_not_know": [
        "What bold public open-stage Scottish showcase Hannah, Simone, Naomi, Rafael, and Callum will propose in Chunk 12 to unlock Caledonian and regional trusts inside 18 days"
      ],
      "nested_tom": [
        "Moira believes if this five-lead Co-Op actually clears £90,000 cleanly by May 15, Alistair Finch will lose Edinburgh permanently"
      ]
    },
    "npc_kenneth": {
      "knows": [
        "Finch inserted Clause 7(c) 'Edinburgh August Non-Competition Covenant' under Hargrave Estate letterhead without authorization",
        "Finch received his solicitor's courtesy copy at 11:00 AM and immediately pivoted coldly rather than apologizing"
      ],
      "falsely_believes": [
        "His clarification letter will settle Finch's interference cleanly without triggering a fresh charity-board war at Royal Court"
      ],
      "hides": [
        "Deep quiet relief knowing he protected his uncle's Scottish legacy cleanly within the law"
      ],
      "must_not_know": [
        "That Finch is already mobilizing Royal Court's two dissenting Finance trustees to lock up Julian's and Daniel's recoupment until September"
      ],
      "nested_tom": [
        "Kenneth believes Julian and Hannah are far steadier stewards of serious British theater than Alistair Finch will ever be"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk_index": 4,
      "beat_range": "29-40",
      "time_span": "2026-11-12T18:45:00Z -> 2026-11-14T17:10:00Z (46h 25m across 4 strategic time-skips)",
      "summary": "Before Thursday's First Preview, Claire seals Julian's retired brass lighter while Julian and Simone lock Martha into the Four-Chair Press Compact (trg_ensemble_press_parity). At 8:00 PM curtain, trg_martha_probation_leash expires cleanly even as Claire reveals Peter Halvorsen delayed his Chicago flight to brief lead investor Arthur Lindholm and tip NYT writer Nadia Osei. Simone and Rafael hold live Cue Forty-Two through a row-four phone chime, sparking a standing ovation and an unmasked night off 44th Street. Friday at Nadia's four-chair table, Julian's strategist reflex recycles Simone's private Boston vestibule truth with a knuckle-tap cue, shattering trg_offstage_parity_vow into strict formality, fueling Nadia's viral Architect of Silence profile, and cracking Friday's porch silence. Saturday, Lindholm drops a 48-hour $1.8M Myth-or-Pullback Rider (trg_lindholm_extension_rider) demoting Rafael; Julian refuses and exposes it openly as Nadia seeks a Sunday follow-up and Halvorsen claims row-six comps."
    },
    {
      "chunk_index": 5,
      "beat_range": "41-52",
      "time_span": "2026-11-14T19:15:00Z -> 2026-11-17T18:45:00Z (71h 30m across 5 strategic time-skips)",
      "summary": "Before Saturday evening curtain, Rafael repairs onstage trust with Simone while Julian honors her strict offstage boundary and delivers legal drafts. Sunday morning, Julian deeds his retired brass lighter permanently into Actors' Equity custody and signs the Equal-Billing & Zero-Relic Covenant (trg_billing_parity_lock) before Greg Okafor. At noon, Nadia Osei replays Friday's knuckle-tap waveform; Julian publicly confesses his vanity on record, restoring Four-Chair Press Parity while Rafael exposes Lindholm's $150K bribe and Halvorsen's secret row-six comps. At Sunday's sold-out matinee, Simone and Rafael breathe clean through Halvorsen's double pen-click on Cue Forty-Two, voiding Lindholm's rider under Paragraph 7 as Halvorsen exits and Lindholm yanks $2.2M West End funding while seating Robert Gallagher beside Hannah Doyle. Monday, Julian unplugs the god-mic (trg_critics_freeze_silence_oath), earns Simone's free return to Offstage Parity, faces Hannah unadorned at noon, and enters Tuesday Critics' Preview hands-off."
    },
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 139,
      "timestamp": "2027-04-23T14:00:00Z",
      "scene_title": "Moira MacLeod Inspects the Bare Boards",
      "player_input": "Forty-one hours later on Friday afternoon, April 23, at 3:00 PM BST back on Royal Court's quiet raw wooden boards in Sloane Square after flying overnight from Simone's radiant ninety-one-point-four percent Thursday return curtain in New York, I stand beside Hannah Doyle, Callum Reid, Daniel, Tessa Byrne, and Gareth Price as Edinburgh International Festival drama head Moira MacLeod walks the stripped thirteen-thousand-pound timber floor in person alongside National Theatre producer Harriet Benton, inspecting Callum's sideways wooden chair and the fresh chalk line marking Naomi Delgado and Simone's six-inch upstage pivot. When Moira admires the austere stagecraft openly yet breaks hard Scottish truth across the boards that Alistair Finch's one-hundred-fifty-thousand-pound Hargrave counter-bid plus Wednesday's StageWire leak forced her patronage chairman to threaten bumping our twin-bill out of the Royal Lyceum into a one-hundred-eighty-seat fringe annex unless we prove interim solvency BEFORE June fifteenth, I meet both women's steady gazes across the raw timber without blinking: \"I will not ask you to ignore your chairman's arithmetic, Moira, and I am not going to pretend bumping us into a one-hundred-eighty-seat annex leaves this twin-bill alive, because Harriet's sixty-thousand-pound National Theatre co-commission dies the second we lose the Royal Lyceum. Look down at that chalked six-inch pivot beneath your boots: Naomi Delgado and Simone built that mark themselves Tuesday while I sat silent in Row Four, and Simone just closed Thursday night on Forty-Fourth Street at ninety-one-point-four percent right behind Naomi's ninety-point-six. Walk upstairs into Sir Malcolm's boardroom with us at five-twenty right now, Moira and Harriet, put Martha Rosen on the transatlantic wire, and let us write an audited May fifteenth interim solvency gate AND a formal patronage audit into Alistair Finch's unauthorized Caledonian boycotts.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - AFTERNOON\n\n3:00 PM BST. One harsh overhead work-lamp cuts across Tessa's stripped bare boards, Callum's sideways wooden chair, and Daniel's chalked twin-bill arc. Moira MacLeod crouches once to touch the six-inch pivot line beside Harriet Benton, Hannah Doyle, Callum, Daniel, Tessa, Gareth, and Julian.\n\nMOIRA\nGod, Daniel, it really is just bare timber, one chair, and forty pounds of chalk. No wonder Alistair Finch lost twenty percent of his West End bookings. Now hear the ugly half before we go upstairs, Julian: my patronage chairman waved Wednesday's StageWire leak right beside Finch's one-hundred-fifty-thousand-pound Hargrave preview offer yesterday morning. Unless you prove verified interim solvency well before June fifteenth, my board bumps your twin-bill out of the Royal Lyceum into a one-hundred-eighty-seat fringe annex.\n\nHarriet Benton speaks evenly from beside the probate table, tapping Daniel's modular deck drawings.\n\nHARRIET\nAnd I have to be brutally straight with all of you: the National Theatre's sixty-thousand-pound co-commission is tied legally to the Royal Lyceum's six-hundred-fifty-seat capacity. Drop to a fringe annex, and South Bank's funding lapses automatically.\n\nHANNAH\nHold on, Moira. Tell your chairman that Finch is not offering you clean money; he locked eighty-five thousand pounds of Caledonian Arts Trust grants out of Edinburgh using Martin Hargrave's name without Kenneth Hargrave's ink.\n\nCALLUM\nAnd notice how nobody in Mayfair mentions we have been sold one hundred percent solid on these exact bare boards for seven straight weeks.\n\nJULIAN\nI will not ask you to ignore your chairman's arithmetic, Moira, and I am not going to pretend bumping us into a one-hundred-eighty-seat annex leaves this twin-bill alive, because Harriet's sixty-thousand-pound National Theatre co-commission dies the second we lose the Royal Lyceum. Look down at that chalked six-inch pivot beneath your boots: Naomi Delgado and Simone built that mark themselves Tuesday while I sat silent in Row Four, and Simone just closed Thursday night on Forty-Fourth Street at ninety-one-point-four percent right behind Naomi's ninety-point-six. Walk upstairs into Sir Malcolm's boardroom with us at five-twenty right now, Moira and Harriet, put Martha Rosen on the transatlantic wire, and let us write an audited May fifteenth interim solvency gate AND a formal patronage audit into Alistair Finch's unauthorized Caledonian boycotts.\n\nMoira MacLeod straightens slowly off the chalk mark, studying Julian and Hannah with sharp Scottish respect.\n\nMOIRA\nAn audited May fifteenth interim escrow gate in black ink paired with a formal patronage-exclusivity audit if Kenneth Hargrave actually puts something on letterhead? Now that is a fight I can carry back to my chairman Monday morning. Five-twenty upstairs, Tessa. Bring every real penny on your books, and zero fairy tales."
    },
    {
      "beat_id": 140,
      "timestamp": "2027-04-23T16:20:00Z",
      "scene_title": "The May Fifteenth Gate",
      "player_input": "Two hours and twenty minutes later at 5:20 PM BST around Sir Malcolm Aldridge's oak boardroom table with Moira MacLeod, Harriet Benton, Tessa Byrne, Daniel, and Gareth Price beside Martha Rosen live on screen from New York, refusing both secret commercial debt and surrendering the Royal Lyceum to a fringe annex, I lay down our exact reciprocal May Fifteenth Lyceum Slot and Anti-Exclusivity Escrow Audit in black ink so every hard tooth cuts both ways: \"Write both halves side by side on your Festival letterhead, Moira, and let Sir Malcolm, Harriet, Martha, and Gareth countersign right here at five-twenty. First, to lock the Royal Lyceum evening slot and keep Harriet's sixty-thousand-pound National Theatre co-commission intact ahead of June fifteenth's full two hundred forty thousand, our Co-Op clears an audited interim tranche of ninety thousand conflict-free pounds into Equity-witnessed escrow by five PM on May fifteenth, with zero secret commercial loans, zero deferred actor wages, and zero unratified billionaire capital; miss ninety thousand by one pound, and we accept automatic reassignment out of the Lyceum without appeal. Second, in exchange for accepting a checkpoint two weeks before our own Chelsea recoupment clears, Edinburgh International Festival opens a formal patronage-exclusivity audit the moment we deliver verified written proof that Alistair Finch imposed unauthorized August sponsor boycotts under the Hargrave Estate name, voiding any Caledonian patronage veto against our slot. Fair steel on both sides, Moira?\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - LATE AFTERNOON\n\n5:20 PM BST. Crisp evening sun crosses the oak table. Moira MacLeod, Harriet Benton, Sir Malcolm Aldridge, Tessa, Daniel, Gareth Price, and Julian sit facing Martha Rosen live on the boardroom monitor.\n\nJULIAN\nWrite both halves side by side on your Festival letterhead, Moira, and let Sir Malcolm, Harriet, Martha, and Gareth countersign right here at five-twenty. First, to lock the Royal Lyceum evening slot and keep Harriet's sixty-thousand-pound National Theatre co-commission intact ahead of June fifteenth's full two hundred forty thousand, our Co-Op clears an audited interim tranche of ninety thousand conflict-free pounds into Equity-witnessed escrow by five PM on May fifteenth, with zero secret commercial loans, zero deferred actor wages, and zero unratified billionaire capital; miss ninety thousand by one pound, and we accept automatic reassignment out of the Lyceum without appeal. Second, in exchange for accepting a checkpoint two weeks before our own Chelsea recoupment clears, Edinburgh International Festival opens a formal patronage-exclusivity audit the moment we deliver verified written proof that Alistair Finch imposed unauthorized August sponsor boycotts under the Hargrave Estate name, voiding any Caledonian patronage veto against our slot. Fair steel on both sides, Moira?\n\nMoira MacLeod studies Julian across the oak for two cool beats, then uncorks her fountain pen and signs cleanly beside Sir Malcolm.\n\nMOIRA\nNinety thousand verified by May fifteenth, zero secret debt, and a binding Festival patronage audit if you deliver written proof on Alistair Finch's donor clauses. Exceptions strictly certified venue force majeure or joint emergency extension signed by Harriet and myself. Signed at five-twenty-six PM.\n\nHARRIET\nNational Theatre countersigns. Clear ninety thousand by May fifteenth and our sixty thousand stays bolted straight onto the Royal Lyceum.\n\nMARTHA (ON SCREEN)\nGreat. Ronald Weiss capped Broadway's escrow at forty-five thousand pounds, Tessa has three thousand in immediate Chelsea patron deposits, which means we are sitting at forty-eight thousand against ninety thousand with twenty-two days left and zero recoupment cash until late May. Thank God we like impossible arithmetic.\n\nSIR MALCOLM\nLogged honestly, Martha: forty-eight thousand verified, forty-two thousand to raise cleanly in daylight before May fifteenth.\n\nThe oak boardroom door cracks open softly as Moira gathers her satchel for King's Cross. Hannah Doyle leans cleanly inside holding her lit phone.\n\nHANNAH\nHope you got that patronage-audit clause in ink, Julian. Kenneth Hargrave just texted: Chelsea bookshop cafe, Sunday twelve-thirty sharp, bring Julian and leave Gareth on notice so nothing happens behind closed doors."
    },
    {
      "beat_id": 141,
      "timestamp": "2027-04-25T11:30:00Z",
      "scene_title": "Kenneth Hargrave's Uncomfortable Receipt",
      "player_input": "Two days later on Sunday at 12:30 PM BST in the sunlit window bay of a quiet Chelsea bookshop cafe three blocks off Sloane Square, with Equity UK deputy Gareth Price notified openly on our daily log so zero backroom whispers touch this table, I sit beside Hannah Doyle opposite Hargrave Literary Estate executor Kenneth Hargrave as he lays a photocopied Caledonian Arts Trust donor addendum beside his teapot highlighting an unauthorized Clause Seven-C Edinburgh August Non-Competition Covenant printed under his uncle's estate name without his signature. When Kenneth sets a second cream-bond letter signed in fountain ink beside it while warning plainly that he will still honor his executed October West End commercial license with Alistair Finch rather than turn into a courtroom crusader, I do not ask him for one millimeter beyond the truth he brought into daylight: \"We would never ask you to break an executed October contract, Kenneth, because the whole reason this company survived winter is honoring what sits in black ink. Look at what you actually just gave us in plain daylight: a formal, signed clarification on Hargrave Literary Estate letterhead confirming your estate never authorized Alistair Finch's Clause Seven-C August sponsor exclusion against Edinburgh. Under the audit gate Moira MacLeod countersigned Friday afternoon, putting that exact letter onto Edinburgh International Festival's desk tonight triggers an official patronage-interference review Monday morning and strips Finch of his Caledonian boycott shield. Thank you for checking your own paperwork instead of taking a Mayfair dinner pitch on faith.\"",
      "clean_script": "INT. CHELSEA BOOKSHOP CAFE - DAY\n\n12:30 PM BST. Crisp Sunday light falls across narrow wooden tables and stacked paperbacks. Kenneth Hargrave slides a highlighted Caledonian Arts Trust schedule beside a cream-bond Hargrave Estate letter across from Julian and Hannah Doyle.\n\nKENNETH\nRead Clause Seven-C, Julian and Hannah: 'Edinburgh August Non-Competition Covenant,' tucked into Caledonian Arts Trust's donor addendum under Hargrave Literary Estate stationery without my initials or my solicitor's review. Let me be wholly unsentimental before either of you mistakes me for a savior: Alistair Finch holds a valid, executed West End license for October, and as a former solicitor I honor signed commercial contracts. I am not pulling October from his theatre.\n\nHannah lifts the cream-bond estate letter by one corner, reading Kenneth's crisp fountain ink aloud with dry approval.\n\nHANNAH\n'The Hargrave Literary Estate has authorized zero August festival funding exclusions, and any sponsor covenant restricting Edinburgh International Festival grants under the Estate's name is void.' Clean, surgical, and zero melodrama. Gareth Price logged this meeting in open daylight at noon, Kenneth, so nobody can whisper about backroom plots.\n\nJULIAN\nWe would never ask you to break an executed October contract, Kenneth, because the whole reason this company survived winter is honoring what sits in black ink. Look at what you actually just gave us in plain daylight: a formal, signed clarification on Hargrave Literary Estate letterhead confirming your estate never authorized Alistair Finch's Clause Seven-C August sponsor exclusion against Edinburgh. Under the audit gate Moira MacLeod countersigned Friday afternoon, putting that exact letter onto Edinburgh International Festival's desk tonight triggers an official patronage-interference review Monday morning and strips Finch of his Caledonian boycott shield. Thank you for checking your own paperwork instead of taking a Mayfair dinner pitch on faith.\n\nKenneth pours himself a calm half-cup of Earl Grey, meeting Julian's eyes with quiet British irony.\n\nKENNETH\nMy solicitor sent Alistair a courtesy copy at eleven AM so there is zero ambush in Mayfair either. Fair warning, Julian: Alistair Finch did not sound contrite on the telephone ten minutes ago; he sounded like a man already moving pieces onto a different chessboard. Send that letter straight to Edinburgh tonight, and watch your London boardroom tomorrow morning.\n\nHANNAH\nA courtesy copy hit Mayfair at eleven? Good. Let Alistair sweat over Sunday lunch while Moira MacLeod opens his patronage file Monday at nine."
    },
    {
      "beat_id": 142,
      "timestamp": "2027-04-25T21:30:00Z",
      "scene_title": "Four Nights Each, Ninety-One Point Eight",
      "player_input": "Ten hours later on Sunday night, April 25, at 10:30 PM BST in Royal Court's quiet downstairs stalls after scanning Kenneth Hargrave's signed estate letter straight to Moira MacLeod's Edinburgh desk, I sit beside Tessa Byrne, Daniel, Hannah Doyle, Callum Reid, and Gareth Price as Claire's transatlantic speaker opens from St. Mark's buzzing lobby in Manhattan where Greg Okafor, Martha Rosen, Simone, Naomi Delgado, and Rafael just closed Broadway's first full four-and-four co-lead alternating week at ninety-one-point-eight percent audited capacity with zero discount codes and zero marquee demotions. Even as both rooms cheer breaking the two-week sub-ninety slide cleanly, I keep my eye flat on the exact hard calendar ahead before boarding tomorrow morning's flight back to New York: \"Ninety-one-point-eight percent across four shows for Naomi and four nights for Simone, zero solo-star stunts, zero forty-percent flash codes, and our six-inch pivot holding every seat in the house. Greg, log Week One back above ninety-point-zero cleanly, and thank you to every actor on that floor for proving our Five-Lead Compact works in real box-office weather. Now hear Martha's math straight without sugarcoating it: Clause Four stays frozen until St. Mark holds ninety percent a second straight week next Sunday, so my fees and Martha's stay at zero all week, and Moira MacLeod's ninety-thousand-pound May fifteenth Lyceum gate sits twenty days away with forty-two thousand pounds still unverified. Tessa, send Kenneth's letter straight to Sir Malcolm tonight, and Simone, keep the Grove Street kettle warm; I land at JFK tomorrow afternoon for our dark day before Tuesday's full Co-Op board link.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STALLS - NIGHT\n\n10:30 PM BST. One warm stage lamp glows over empty Chelsea seats. Julian sits beside Tessa, Daniel, Hannah, Callum, and Gareth around a speakerphone connecting St. Mark's lobby in New York.\n\nGREG (V.O.)\nCertified Week Twenty-Two audited close at St. Mark: ninety-one-point-eight percent paid capacity across four performances by Naomi Delgado and four evenings by Simone Baptiste, zero discounting, zero contract rollbacks. First qualifying week above Clause Four's ninety-point-zero threshold logged at five-thirty-one New York time.\n\nRAFAEL (V.O.)\nBoth rhythms, zero wasted breath, and ninety-one-point-eight on the scoreboard! Tell Alistair Finch's trade blog to chew on that over breakfast, Callum!\n\nNAOMI (V.O.)\nAnd Week One Rotating Deputy passes cleanly to Hannah Doyle in Chelsea tomorrow morning. Your gavel, Hannah.\n\nHANNAH\nAccepted cleanly, Naomi. Ninety-one-point-eight under four-and-four parity is the loudest answer you could have handed South Bank.\n\nMARTHA (V.O.)\nBefore anybody pops corks in Chelsea, read Clause Four's fine print: we need TWO consecutive weeks above ninety percent to unfreeze producer and director fees. Julian and I stay at zero cash all week, Weiss's forty-five-thousand-pound cap still sits on our ledger, and we are still forty-two thousand pounds shy of Moira's May fifteenth Lyceum cutoff!\n\nJULIAN\nNinety-one-point-eight percent across four shows for Naomi and four nights for Simone, zero solo-star stunts, zero forty-percent flash codes, and our six-inch pivot holding every seat in the house. Greg, log Week One back above ninety-point-zero cleanly, and thank you to every actor on that floor for proving our Five-Lead Compact works in real box-office weather. Now hear Martha's math straight without sugarcoating it: Clause Four stays frozen until St. Mark holds ninety percent a second straight week next Sunday, so my fees and Martha's stay at zero all week, and Moira MacLeod's ninety-thousand-pound May fifteenth Lyceum gate sits twenty days away with forty-two thousand pounds still unverified. Tessa, send Kenneth's letter straight to Sir Malcolm tonight, and Simone, keep the Grove Street kettle warm; I land at JFK tomorrow afternoon for our dark day before Tuesday's full Co-Op board link.\n\nSIMONE (V.O.)\nKettle stays warm, Julian, and leave May fifteenth in your coat pocket tomorrow night. Goodnight, London.\n\nTESSA\nMoira just texted confirmation: Kenneth Hargrave's letter landed in Edinburgh, and her patronage audit opens Monday nine AM sharp. Fly safe, Julian."
    },
    {
      "beat_id": 143,
      "timestamp": "2027-04-26T22:15:00Z",
      "scene_title": "Quiet Before the May Clock",
      "player_input": "Twenty-five hours later on Monday evening, April 26, at 6:15 PM EDT back inside Simone's warm West Village walk-up on Broadway's dark day after landing from Heathrow, I drop my worn canvas duffel beside the radiator and set both my phone and Hannah's corner-signed notebook completely silent inside the hallway coat pocket without bringing a single London balance sheet into the kitchen. Stepping up beside Simone at the sunlit window where late April amber light slants across the brick, I honor our Offstage Parity Rule cleanly before tomorrow morning's full transatlantic Co-Op link wakes both cities up: \"Phone silenced in the hall coat, notebook shut, and zero May fifteenth arithmetic allowed past that deadbolt until ten AM tomorrow. I flew straight off Heathrow to catch one honest dark-day evening with you in the same zip code, Simone, because watching you and Naomi turn four-and-four parity into ninety-one-point-eight percent without a single shortcut reminded me what this whole year is actually for. Tell me to pour two glasses of cold water and stop talking, and stay right here with me while the light fades.\"",
      "clean_script": "INT. SIMONE'S GROVE STREET WALK-UP - EARLY EVENING\n\n6:15 PM EDT. Warm golden dusk slants across brick walls and worn floorboards. Julian drops his travel bag beside the radiator, leaving phone and stitched notebook sealed in his hall coat as Simone turns from the open window in a soft cream linen shirt.\n\nJULIAN\nPhone silenced in the hall coat, notebook shut, and zero May fifteenth arithmetic allowed past that deadbolt until ten AM tomorrow. I flew straight off Heathrow to catch one honest dark-day evening with you in the same zip code, Simone, because watching you and Naomi turn four-and-four parity into ninety-one-point-eight percent without a single shortcut reminded me what this whole year is actually for. Tell me to pour two glasses of cold water and stop talking, and stay right here with me while the light fades.\n\nSimone smiles slowly, stepping easily out of the golden window light into his reach, resting both warm hands flat against the linen over his chest.\n\nSIMONE\nPour water later, Julian. Four shows for Naomi, four nights for me, zero apologies on either side, and Rafael did not drop a single beat all week. And look at you actually putting your phone inside the hallway coat before I even had to raise two fingers. Whatever Alistair Finch throws at Sir Malcolm tomorrow morning can wait sixteen hours.\n\nShe slides her warm fingers up along the nape of his neck and tilts her face smoothly to his. His mouth finds hers slow and deep in the quiet dusk, lips parting warm beneath unhurried pressure as his palms settle steady along the curve of her waist.\n\nSIMONE\nStay right there. Let me feel your breath warm on my neck instead of across five time zones.\n\nHis lips trace slowly along her jawline down to the soft heated hollow beneath her ear and across her smooth collarbone as her fingers curl lightly into his open collar, quiet laughter and warm breath mingling close while amber light deepens toward twilight.\n\nSIMONE\nZero director armor, zero clocks ticking in the dark, just you and me until Tuesday wakes up. Come inside with me, Julian.\n\nWarm hands slide softly beneath the hem of her cream linen shirt, skin meeting warm skin without rush as she kisses him unhurriedly once more at the bedroom doorway and eases the wooden door quietly shut.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 144,
      "timestamp": "2027-04-27T14:00:00Z",
      "scene_title": "Eighteen Days, Forty-Two Thousand Short",
      "player_input": "Fading in fifteen hours and forty-five minutes past the fade-to-black on Tuesday morning, April 27, at 10:00 AM EDT inside St. Mark's sunlit mezzanine lounge alongside Simone, Naomi Delgado, Rafael, Martha Rosen, and Greg Okafor linked live on split screen to Tessa Byrne, Hannah Doyle, Callum Reid, Daniel, Gareth Price, and Sir Malcolm Aldridge in London plus Moira MacLeod in Edinburgh and Harriet Benton at South Bank, I absorb both halves of the razor-edge verdict that just landed overnight: Moira's formal Festival patronage audit just suspended Alistair Finch's Caledonian exclusivity veto off Kenneth Hargrave's letter, YET Finch counter-struck Royal Court's flank within hours by mobilizing Sir Malcolm's two dissenting January Finance trustees to demand an irrevocable September recoupment lock-up on Daniel's forty thousand and my thirty-five thousand before Royal Court signs a single Edinburgh indemnity, while two corporate bridge patrons pulled out leaving us stuck at forty-eight thousand pounds verified against May fifteenth's ninety-thousand-pound Lyceum gate with eighteen days left and National Theatre's sixty thousand lapsing automatically at five PM May fifteenth if we miss. Keeping my voice dead level across all four cities without blinking at the personal cost staring back at me, I lay the Act One choice squarely onto the open Co-Op table: \"Read the whole board across all four rooms: Kenneth Hargrave warned us Sunday that Alistair Finch was switching chessboards. We broke Finch's Caledonian boycott in Edinburgh, and he answered straight at our throats: eighteen days to May fifteenth, forty-two thousand short of the Royal Lyceum gate, Harriet's sixty thousand lapsing at five PM sharp, my Broadway fees frozen at zero until Sunday clears ninety percent, and two Finance trustees demanding Daniel and I lock seventy-five thousand pounds of recoupment until September. Zero billionaire rescue, zero touched payroll, zero secret lock-ups. Tell me straight across London, Edinburgh, and Forty-Fourth Street: how do five sovereign leads clear forty-two thousand clean pounds in eighteen days?\"",
      "clean_script": "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING\n\nFADE IN.\n\n10:00 AM EDT. Sharp morning glare fills St. Mark's mezzanine. Julian, Simone, Naomi Delgado, Rafael, Martha, and Greg Okafor face a four-way video grid linking Royal Court (Tessa, Hannah, Callum, Daniel, Gareth, Sir Malcolm), Moira MacLeod in Edinburgh, and Harriet Benton at South Bank.\n\nMOIRA (ON SCREEN)\nFirst, the strike you earned: Kenneth Hargrave's signed estate letter triggered our formal Festival patronage audit at nine AM yesterday. Caledonian Arts Trust's August exclusion clause is suspended pending review, voiding Alistair Finch's patronage veto over the Royal Lyceum.\n\nSir Malcolm leans grimly into Royal Court's camera, tapping a stamped four-page statutory notice.\n\nSIR MALCOLM (ON SCREEN)\nAnd within six hours Alistair Finch hit our charity flank. Those exact two Finance trustees who dissented in January's seven-to-two vote just filed a statutory creditor-protection demand: Royal Court may not sign Edinburgh's touring indemnity unless Julian and Daniel sign an irrevocable lock-up deferring their seventy-five-thousand-pound recoupment from late May to September. Worse, two corporate patrons withdrew overnight, leaving verified escrow stuck at forty-eight thousand pounds against May fifteenth's ninety-thousand-pound cutoff.\n\nHARRIET (ON SCREEN)\nEighteen days, Julian. If ninety thousand conflict-free pounds do not clear Barclays by five PM May fifteenth, the Lyceum flips to a fringe annex and National Theatre's sixty-thousand-pound co-commission lapses automatically.\n\nMARTHA\nAnd remember Clause Four: until St. Mark clears ninety percent a second straight week this Sunday, Julian draws zero Broadway fees while his London savings get locked until September!\n\nJULIAN\nRead the whole board across all four rooms: Kenneth Hargrave warned us Sunday that Alistair Finch was switching chessboards. We broke Finch's Caledonian boycott in Edinburgh, and he answered straight at our throats: eighteen days to May fifteenth, forty-two thousand short of the Royal Lyceum gate, Harriet's sixty thousand lapsing at five PM sharp, my Broadway fees frozen at zero until Sunday clears ninety percent, and two Finance trustees demanding Daniel and I lock seventy-five thousand pounds of recoupment until September. Zero billionaire rescue, zero touched payroll, zero secret lock-ups. Tell me straight across London, Edinburgh, and Forty-Fourth Street: how do five sovereign leads clear forty-two thousand clean pounds in eighteen days?\n\nHannah Doyle leans forward sharply in London beside Callum and Daniel, her blue eyes electric.\n\nHANNAH (ON SCREEN)\nWeek Two Deputy speaking, Julian. Caledonian's exclusion clause just got suspended, which means Scottish trusts are legally free to look at live work again, and all five of us still have eighteen days and two sold-out houses to answer Finch in broad daylight.\n\nSimone rests one calm hand flat on the walnut table beside Naomi Delgado, meeting Julian's steady gaze across the sunlit room.\n\nSIMONE\nEighteen days, forty-two thousand pounds, and zero billionaire shortcuts. First we bury Clause Four's freeze at St. Mark this Sunday, and then we take Scotland on our own boards.\n\nFADE OUT."
    }
  ]
}
```

---

## 3. Season 3 Act II Launchpad Brief (Chunk 12: Beats 145-160 — *The Eighteen-Day Gate & Road to June Fifteenth*)

### Season 3 Act I Settled Ledger (Beats 129-144 — Closed & Irreversible)
1. **Clause Four Fired Live & Permanent Financial Bite:** Three weeks after Beat 128, post-Easter Broadway softness dropped St. Mark to **89.4%** (Beat 129) and **89.1%** (Beat 132), firing Clause Four of `trg_transatlantic_coop_guild_charter` live—freezing 100% of Julian's director fees and Martha's producer fees to zero while cast payroll ran untouched and Julian's £35,000 Season 2 savings remained locked in London recoupment. Even after St. Mark rebounded to **90.6%** (Naomi Wednesday matinee, Beat 138), **91.4%** (Simone Thursday return, Beat 139), and **91.8%** audited Week 22 close under the locked 4/4 split (Beat 142), Clause Four strictly requires **two consecutive weeks >=90.0%**, keeping Julian's and Martha's fees frozen until Sunday's Week 23 close.
2. **Ensemble Sovereignty & New Trigger #1 (`trg_five_lead_deputy_rotation_compact`):** On Beat 1's worn white spike tape (Beat 133), Hannah Doyle checked Julian's scheduling reflex via his Beat 124 corner-signed notebook as all five leads ratified an equal 4/4 Broadway co-lead split between Simone and Naomi Delgado plus rotating weekly Lead Actor Deputies (Naomi Week 1 -> Hannah Week 2 in Beat 142), binding Julian to a **72-hour Edinburgh rehearsal-floor suspension** for private tie-breaking or billing favoritism. When Martha secretly emailed Simone's agent Saturday night pitching six prime evenings (Beat 135-136), Simone killed it at Grove Street dawn; Tuesday on Beat 1's tape (Beat 137), Julian stayed silent in Row Four through genuine Simone/Naomi pacing friction until both leads invented a shared **six-inch upstage pivot** cutting Edinburgh deck rigging costs.
3. **Fresh Adult Cast, Patronage War & New Trigger #2 (`trg_lyceum_slot_solvency_escrow_gate`):** National Theatre Repertoire Producer **Harriet Benton (42)** tied NT's **£60,000** technical co-commission strictly to Edinburgh's 650-seat Royal Lyceum Theatre while Edinburgh Festival Drama Head **Moira MacLeod (48)** warned that Alistair Finch's **£150,000 Hargrave Centenary Preview counter-bid** and StageWire leak (which also spooked Broadway investor Ronald Weiss into capping St. Mark's Edinburgh escrow at **£45,000** when Julian refused a dishonest off-book indemnity, Beat 138) threatened demotion to a 180-seat fringe annex (Beats 130, 134, 139). In Beat 140, Julian co-drafted `trg_lyceum_slot_solvency_escrow_gate`: **£90,000 verified conflict-free escrow by 5:00 PM May 15** paired with a formal Festival patronage audit. Former solicitor **Kenneth Hargrave (57)** (Hargrave Literary Estate executor) attended *Winter Quarters* incognito in Row Four (Beat 131), discovered Finch's unauthorized Clause 7(c) *Edinburgh August Non-Competition Covenant* in Caledonian Arts Trust's schedule, honored his executed October West End license cleanly, and handed Julian and Hannah a signed **Hargrave Estate Clarification Letter** (Beat 141).
4. **Act I Cliffhanger (Beat 144 — Tuesday, April 27, 2027):** Moira MacLeod's patronage audit just **suspended Finch's Caledonian Arts Trust exclusivity veto**, reopening Scottish trusts—YET Finch counter-struck within hours via Royal Court's **two dissenting Beat 115 Finance trustees**, demanding Julian (£35K) and Daniel (£40K) sign an **irrevocable September recoupment lock-up** before Royal Court signs Edinburgh's touring indemnity, while two corporate withdrawals stalled verified Co-Op escrow at **£48,000 vs £90,000 due May 15 (£42,000 short, 18 days left)** with National Theatre's **£60,000** co-commission lapsing automatically at 5:00 PM May 15 if the Lyceum slips!

### Active Triggers Entering Chunk 12 (All 5 Live & Colliding)
1. **`trg_offstage_parity_vow`** (`active` — Julian & Simone): Peak healed adult parity tested cleanly across Montreal homecoming and Grove Street dark day (Beats 135-136, 143).
2. **`trg_transatlantic_coop_guild_charter`** (`active` / `firing` — Clause Four fee freeze active through Week 23 Sunday close; open-ledger invariant forbids secret loans or deferred wages).
3. **`trg_edinburgh_national_repertoire_crucible`** (`active` / `firing` — Hard **June 15 £240,000** self-financed Co-Op touring cutoff + 5-lead rotating Edinburgh twin-bill).
4. **`trg_five_lead_deputy_rotation_compact`** (`active` / `firing` — Planted Beat 133: 4/4 Broadway split, rotating weekly Lead Actor Deputies with Hannah Doyle now chairing Week 2, 72-hour floor-suspension rail against Julian).
5. **`trg_lyceum_slot_solvency_escrow_gate`** (`active` / `firing` — Planted Beat 140: **May 15 5:00 PM £90,000** conflict-free Royal Lyceum interim gate, currently £48K verified / **£42K short with 18 days left**, NT's £60K bound to Lyceum, Finch's Caledonian exclusion veto newly suspended).
