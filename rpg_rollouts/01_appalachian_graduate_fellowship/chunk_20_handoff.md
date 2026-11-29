# Subagent Rollout Handoff Pack  -  Chunk 20

- **Scenario:** `appalachian_graduate_fellowship`  -  *The Alder Ridge Seminar*
- **Beat Window:** Beat `273` → Beat `288` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-05-14T16:15:00Z` (Friday, May 14, 2027  -  04:15 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning - never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_20_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `21`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 272)

```json
{
  "scenario_id": "appalachian_graduate_fellowship",
  "next_beat_id": 273,
  "current_clock_iso": "2027-05-14T16:15:00Z",
  "current_day_label": "Friday, May 14, 2027  -  04:15 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_zurich_2028_archive_daylight_rule",
      "name": "The 2028 Archive Daylight Rule",
      "status": "active",
      "targets": [
        "npc_nora"
      ],
      "alert": "TIMER_TICKING (0.0h / 336.0h)",
      "condition": "Whenever Zurich's restructured Behavioral Economics Chair or European institutional sponsors dangle early commutation of Konrad Lindner's remaining October 2028 Swiss censure or quiet academic honors in exchange for permanently sealing Zurich's remaining 2024 behavioral-export client archives, Dr. Nora Lindholm's sovereign Six-University open-econometrics pride compels her to publish a cross-border public provenance and client-lineage replication audit onto the Six-University ledger rather than letting any 2024 archive close in the dark.",
      "exceptions": [
        "Suspended if Bern's 2028 Censure-Review Commission opens the complete unredacted 2024 behavioral-export client archive into public European scholarly review without trading commutation favors",
        "Strictly barred from shortening Konrad Lindner's intact October 2028 Bern censure or paying him any university consulting or fellowship fee prior to October 2028"
      ],
      "hard_invariants": [
        "Dr. Nora Lindholm acts strictly as an independent Six-University open-econometrics scholar, never as Konrad's personal agent",
        "Cannot be dissolved until Bern's 2028 Censure-Review Commission resolves Zurich's 2024 archive closure petition in full public daylight"
      ],
      "intensity_driver": "zurich_early_commutation_offer_conditioned_on_sealing_2024_export_client_rosters"
    },
    {
      "trigger_id": "trg_national_open_actuarial_compact",
      "name": "The National Open Actuarial Compact",
      "status": "active",
      "targets": [
        "npc_claire_hargrove"
      ],
      "alert": "TIMER_TICKING (0.0h / 336.0h)",
      "condition": "Whenever multi-state commercial actuarial or private-equity healthcare-scoring coalitions push federal or four-state trade-secret preemption statutes to overturn Massachusetts's Chapter 176J Section 6(b) and Rutledge zero-PII open-denominator standard, Claire Hargrove's post-Meridian public-audit vigilance compels her to anchor a public-daylight Multi-State Empirical Verification Compact backed by Massachusetts's audited health and utility benchmarks.",
      "exceptions": [
        "Strictly barred from exposing individual patient HIPAA medical records; audits zero-PII aggregate denominators only",
        "Strictly barred from hiring, paying, or consulting Konrad Lindner prior to October 2028"
      ],
      "hard_invariants": [
        "Claire Hargrove operates strictly within lawful public-audit and interstate regulatory testimony channels under zero-PII privacy law",
        "Cannot be dissolved until the Federal and Four-State Algorithmic Trade-Secret Preemption push is defeated or bound to mandatory zero-PII aggregate denominator daylight"
      ],
      "intensity_driver": "federal_and_four_state_algorithmic_trade_secret_preemption_act_vs_naic_working_group"
    },
    {
      "trigger_id": "trg_bern_third_party_harm_threshold",
      "name": "The Third-Party Harm Threshold",
      "status": "active",
      "targets": [
        "npc_claudia_steiner"
      ],
      "alert": "TIMER_TICKING (28.75h / 528.0h)",
      "condition": "Whenever an independent Six-University or public European audit verifies live 2027 downstream consumer harm traceable to any 2024 Zurich behavioral-export client outside Martin Lindqvist's indicted Boston/New Haven pair, Dr. Claudia Steiner's federal statutory duty compels her to lift Swiss Article 47 client-roster secrecy for that specific export lineage rather than signing Zurich's Sealed 2024 Archive Closure.",
      "exceptions": [
        "Strictly protects unharmed 2024 commercial clients that demonstrably retired Zurich behavioral-friction modules prior to 2026, preserving innocent departmental funding",
        "Strictly barred from shortening Konrad Lindner's intact October 2028 Bern censure by a single day or granting him any Swiss fee or institutional favor"
      ],
      "hard_invariants": [
        "Dr. Claudia Steiner acts strictly on verifiable Swiss federal statutory provenance without political bargaining or early commutation",
        "Cannot be dissolved until Bern's 2028 Commission resolves Helvetia-Rhein's 2024 export lineage in open public proceedings"
      ],
      "intensity_driver": "helvetia_rhein_live_2027_k_0_138_vs_zurich_18_student_grant_clawback"
    },
    {
      "trigger_id": "trg_naic_model_transparency_floor",
      "name": "The NAIC Model Transparency Floor",
      "status": "active",
      "targets": [
        "npc_harold_bellamy"
      ],
      "alert": "TIMER_TICKING (0.0h / 480.0h)",
      "condition": "Whenever national commercial preemption advocates invoke selective excerpts of published actuarial or multi-comorbidity research to strip state insurance commissioners of zero-PII aggregate denominator review, Commissioner Harold Bellamy's twenty-five-year state-regulatory pride compels him to anchor a bipartisan NAIC Model Zero-PII Aggregate Transparency Floor across the Six-State Working Group (PA, MA, CT, MN, VT, CO) proving state sunlight lowers ER costs rather than spiking small-group premiums.",
      "exceptions": [
        "Strictly barred from exposing individual patient HIPAA medical records; audits zero-PII aggregate denominators only",
        "Suspended if the Six-State empirical pool fails to disprove NHAA's claimed 9-12% small-group premium shock in daylight before May 19",
        "Strictly barred from hiring, paying, or consulting Konrad Lindner prior to October 2028"
      ],
      "hard_invariants": [
        "Commissioner Harold Bellamy acts strictly to preserve sovereign state insurance rate-review authority under Rutledge v. PCMA",
        "Cannot be dissolved until the Federal and Four-State Algorithmic Trade-Secret Preemption push is answered on empirical six-state record"
      ],
      "intensity_driver": "nhaa_may_19_congressional_hearing_and_pa_senate_preemption_bill"
    }
  ],
  "entities_folded_state": {
    "pc_konrad": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "route12_cabin",
        "emotional": "deeply_present_unarmored_tenderness -> austere_radiant_off_campus_pride",
        "cover_intact": true,
        "knowledge_gained": "twin_season_4_finale_cliffs_locked_130pm_moakley_cms_letter_plus_2pm_to_5pm_neup_12pp_counter_appendix_plus_6pm_novak_and_mar31_baystate_clocks"
      }
    },
    "npc_miriam": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "route12_cabin",
        "age": 25,
        "role": "doctor_of_anthropology_civic_ethnographer",
        "emotional": "luminous_sovereign_scholarly_triumph -> radiant_grounded_season_5_act_1_curtain_poise",
        "trust_in_konrad": "wholly_free_mutual_adult_belonging_with_zero_active_triggers",
        "cognitive_beliefs": "verifies_konrad_loves_her_deeply_without_steering_or_hiding_behind_martyr_stoicism",
        "knowledge_gained": "earned_doctorate_in_anthropology_with_highest_distinction_unanimously_on_may_14_2027",
        "physiological": "warm_even_breath_and_unhurried_pulse_against_konrad_in_may_night_air",
        "clothing_appearance": "tailored_navy_linen_blazer_over_cream_blouse_carrying_stowe_satchel",
        "social_relational": "wholly_trigger_free_equal_partner_completing_beat_1_to_beat_192_arc_in_vermont_sun"
      }
    },
    "npc_nora": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "montpelier_reading_room",
        "age": 24,
        "role": "doctor_of_economics_open_denominator_auditor",
        "emotional": "cold_razor_focus -> bristling_territorial_anger",
        "secret_interest": "behavioral_persuasion",
        "cognitive_beliefs": "commits_to_auditing_hidden_cost_of_lindqvist_econometrica_offer",
        "psychological_defense": "dropped_performative_wager_bravado",
        "knowledge_gained": "zurich_counsel_served_swiss_academic_defamation_preservation_notice_against_six_university_server",
        "social_relational": "signed_nda_free_six_university_open_econometrics_lectureship_with_19000_audit_downloads"
      }
    },
    "npc_tobias": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "montpelier_reading_room",
        "age": 26,
        "role": "law_fellow_confidant",
        "emotional": "disciplined_quiet_relief -> warm_unhurried_homecoming_pride",
        "cognitive_beliefs": "notices_unusual_intimacy_and_tension_between_miriam_and_konrad",
        "knowledge_gained": "cbp_flagged_basel_pouch_under_zurich_article_80_alert_holding_until_1230pm_without_consular_clarification",
        "social_relational": "lawful_ordinary_friendship_resumed_under_judge_morales_post_dismissal_clearance_strictly_zero_legal_advice"
      }
    },
    "npc_prof_gert": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "montpelier_reading_room",
        "age": 54,
        "role": "ethics_board_chair_antagonist",
        "emotional": "dry_archival_satisfaction -> warm_granite_eve_of_trial_pride",
        "social_relational": "serving_as_honorary_senior_fellow_with_caldwell_off_audit_committee_and_penn_gone",
        "knowledge_gained": "northstar_amended_cms_1332_supplement_hard_codes_ferrara_page_22_symmetric_shift_worker_elasticity"
      }
    },
    "obj_field_journal": {
      "entity_type": "object",
      "state": {
        "spatial_location": "route12_cabin_pine_table_clasped_shut",
        "owner": "npc_miriam",
        "entries_count": 20,
        "physical_condition": "brass_clasp_closed_cleanly_ending_october_15_experiment"
      }
    },
    "obj_index_card": {
      "entity_type": "object",
      "state": {
        "spatial_location": "route12_cabin_sunlit_pine_table_between_two_dark_sumatran_mugs_and_brussels_gazette",
        "physical_condition": "creased_white_card_reading_no_parlor_tricks_no_scores_kept_still_choosing_the_room_resting_beside_face_up_briggs_receipt_and_oct_2028_bern_slip"
      }
    },
    "obj_zurich_dossier": {
      "entity_type": "object",
      "state": {
        "spatial_location": "prof_gert_digital_docket_0607_utc",
        "owner": "npc_prof_gert",
        "functional_or_digital_state": "brunner_retirement_confirmed_plus_hostile_zurich_chair_disciplinary_addendum"
      }
    },
    "obj_archive_keycard": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_lent_unreturned",
        "spatial_location": "under_cork_coaster_spotted_by_gert",
        "functional_or_digital_state": "it_swipe_audit_requested_by_gert_at_2155"
      }
    },
    "loc_grad_lounge": {
      "entity_type": "location",
      "state": {
        "atmosphere": "brutal_advisor_ultimatum_and_trigger_collision_over_noras_career",
        "lighting": "dim_single_brass_lamp_against_sleeting_tuesday_night"
      }
    },
    "loc_slate_balcony": {
      "entity_type": "location",
      "state": {
        "lighting": "dim_amber_window_spill_in_thick_fog",
        "atmosphere": "hushed_exposed_intimacy"
      }
    },
    "obj_archive_printout": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_secured_inside_shirt_pocket",
        "spatial_location": "tobias_breast_pocket_balcony",
        "functional_or_digital_state": "contains_gert_2019_reprimand_and_konrad_mystery_sponsor_letter"
      }
    },
    "loc_miriam_study": {
      "entity_type": "location",
      "state": {
        "lighting": "crisp_frost_bright_wednesday_dawn_through_skylight",
        "atmosphere": "lucid_unhurried_morning_after_calm_before_bern_cutoff"
      }
    },
    "obj_printer_waste_sheets": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_shared_on_foyer_bench",
        "spatial_location": "north_hall_foyer_radiator_bench",
        "functional_or_digital_state": "links_miriam_bibliography_to_m_lindqvist_zurich_behavioral_advisory"
      }
    },
    "loc_admin_portico": {
      "entity_type": "location",
      "state": {
        "lighting": "brisk_cloudy_thursday_midday_over_wet_granite",
        "atmosphere": "raw_recess_reckoning_over_witness_camera_trap_and_bar_exit"
      }
    },
    "loc_ethics_chamber": {
      "entity_type": "location",
      "state": {
        "lighting": "dazzling_may_14_sunlight_pouring_across_oak_and_open_casements",
        "atmosphere": "rigorous_triumphant_stowe_dissertation_defense_wholly_on_miriams_own_legs"
      }
    },
    "loc_ridge_overlook": {
      "entity_type": "location",
      "state": {
        "lighting": "crisp_bright_october_sun_after_rain",
        "atmosphere": "clear_open_chosen_closeness_above_the_valley"
      }
    },
    "loc_admin_hallway": {
      "entity_type": "location",
      "state": {
        "lighting": "flat_silver_sleet_glare_across_wet_marble",
        "atmosphere": "icy_pre_vote_ambush_at_shuttered_clerks_window"
      }
    },
    "obj_conflict_brief": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_handed_to_konrad_and_miriam",
        "spatial_location": "admin_hallway_outside_parlor",
        "functional_or_digital_state": "completed_lindqvist_appendix_c_and_econometrica_trail"
      }
    },
    "loc_faculty_parlor": {
      "entity_type": "location",
      "state": {
        "lighting": "silver_overcast_thursday_afternoon_over_walnut_table",
        "atmosphere": "solemn_irreversible_sacrifice_over_unredacted_journal_pages"
      }
    },
    "npc_helene_keller": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "basel_live_consulate_audio_bridge",
        "age": 58,
        "role": "basel_foundation_director_trustee",
        "emotional": "austere_fulfilled_peace -> gracious_completed_farewell",
        "psychological_defense": "forced_to_distinguish_basel_craft_from_zurich_coercion",
        "knowledge_gained": "bern_seal_lifted_december_1_releasing_nov_14_2025_420k_halvorsen_zurich_wire",
        "social_relational": "closed_bern_90_day_restitution_ledger_publicly_with_basel_craft_restored"
      }
    },
    "obj_basel_co_funding_addendum": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_helene_keller_placed_on_parlor_table",
        "spatial_location": "faculty_parlor_walnut_table",
        "functional_or_digital_state": "proves_basel_and_zurich_co_funded_brunner_2021_2024"
      }
    },
    "obj_basel_chair_offer": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_helene_keller_offered_to_konrad_and_miriam",
        "spatial_location": "faculty_parlor_walnut_table",
        "functional_or_digital_state": "three_year_basel_chair_conditioned_on_withdrawing_appendix_c_brief"
      }
    },
    "loc_seminar_library": {
      "entity_type": "location",
      "state": {
        "lighting": "pale_wednesday_morning_sun_across_oak_table",
        "atmosphere": "urgent_pre_noon_open_ground_war_council"
      }
    },
    "obj_counsel_directive": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_prof_gert_laid_on_library_table",
        "spatial_location": "seminar_library_central_table",
        "functional_or_digital_state": "official_dean_and_counsel_seal_on_fellow_filed_briefs"
      }
    },
    "loc_commons_terrace": {
      "entity_type": "location",
      "state": {
        "lighting": "bright_frost_melting_sunday_morning_sun",
        "atmosphere": "taut_pre_meeting_economist_reckoning"
      }
    },
    "npc_martin_lindqvist": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ethics_chamber",
        "age": 49,
        "role": "zurich_behavioral_advisory_architect_antagonist",
        "emotional": "stunned_blindsided_collapse -> icy_ruined_retreat",
        "knowledge_gained": "retired_dr_heinrich_brunner_is_testifying_live_beside_helene_keller_on_line_two",
        "social_relational": "discredited_before_aarc_facing_monday_bern_deposition_and_export_freeze"
      }
    },
    "obj_zurich_copyright_hold": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_martin_lindqvist_filed_with_walter_penn",
        "spatial_location": "commons_terrace_cedar_table",
        "functional_or_digital_state": "swiss_copyright_hold_over_brunner_2024_methodology_freezing_miriam_grant"
      }
    },
    "obj_brunner_release_affidavit": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_helene_keller_entered_into_gert_minutes",
        "spatial_location": "ethics_chamber_prof_gert_blotter",
        "functional_or_digital_state": "signed_january_2025_brunner_ethical_release_plus_basel_resignation_appendix"
      }
    },
    "obj_article_iv_brief": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_carrying_to_clerk_night_slot",
        "spatial_location": "miriam_attic_desk",
        "functional_or_digital_state": "completed_article_iv_rebuttal_proving_zero_supervisory_authority"
      }
    },
    "obj_basel_legal_hold": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_helene_keller_displayed_on_tablet",
        "spatial_location": "admin_hallway_outside_ethics_chamber",
        "functional_or_digital_state": "formal_basel_treasurer_legal_hold_locking_2021_2024_brunner_records_and_draft_severance"
      }
    },
    "obj_2024_zurich_hash": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "pc_konrad_unlocked_openly_for_miriam_tobias_and_nora",
        "spatial_location": "seminar_library_central_table",
        "functional_or_digital_state": "cryptographically_timestamped_24_page_2024_brunner_binder_showing_konrad_pages_1_to_6_and_lindqvist_page_17"
      }
    },
    "obj_basel_severance_draft": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_helene_keller_halted_unsigned_under_page_17_sheet",
        "spatial_location": "faculty_parlor_walnut_table",
        "functional_or_digital_state": "unsigned_treasurer_severance_suspended_pending_bern_page_17_counter_audit"
      }
    },
    "obj_zurich_hash_discrepancy": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_nora_handed_printed_audit_log_to_konrad",
        "spatial_location": "grad_lounge_coffee_table",
        "functional_or_digital_state": "proves_zurich_altered_bern_vault_manifest_timestamp_by_11_minutes_while_dropping_page_17"
      }
    },
    "obj_bern_sworn_filing": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "pc_konrad_signed_sworn_submission_transmitted_to_bern",
        "spatial_location": "seminar_library_central_table",
        "functional_or_digital_state": "sworn_hash_and_11_minute_discrepancy_logged_for_dr_lukas_meier_exposing_both_page_17_and_pages_1_to_6"
      }
    },
    "npc_walter_penn": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "admin_hallway",
        "age": 57,
        "role": "university_legal_counsel",
        "emotional": "rigid_composure -> glacial_career_ruin",
        "knowledge_gained": "margaret_hollis_already_certified_it_conduit_headers_onto_trustee_packets_at_1015am",
        "social_relational": "stripped_of_seminar_oversight_and_referred_to_board_governance_committee"
      }
    },
    "obj_suspension_order": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_walter_penn_logged_badge_and_key_surrendered",
        "spatial_location": "admin_hallway_clerks_return_tray",
        "functional_or_digital_state": "executed_at_1155_konrad_campus_access_and_cottage_residency_revoked"
      }
    },
    "obj_receivership_notice": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_walter_penn_served_to_npc_prof_gert",
        "spatial_location": "ethics_chamber_prof_gert_blotter",
        "functional_or_digital_state": "emergency_charter_section_9_placing_entire_alder_ridge_seminar_under_72h_trustee_receivership_until_saturday_noon"
      }
    },
    "obj_basel_aarc_attestation": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_helene_keller_handed_to_npc_prof_gert_and_npc_miriam",
        "spatial_location": "admin_portico_top_granite_step",
        "functional_or_digital_state": "signed_basel_board_attestation_pledging_sworn_aarc_testimony_clearing_miriam_stowe_data"
      }
    },
    "obj_section_9_petition": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_drafting_for_prof_gert_signature",
        "spatial_location": "seminar_library_central_table",
        "functional_or_digital_state": "formatted_section_9_subsection_4_open_peer_audit_petition"
      }
    },
    "obj_montpelier_receipt": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_walter_penn_displayed_inside_compliance_envelope",
        "spatial_location": "admin_hallway_oak_counter",
        "functional_or_digital_state": "october_15_briggs_coffee_roasters_receipt_and_clerk_statement_for_dark_sumatran_coarse_grind"
      }
    },
    "obj_journal_demand": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_walter_penn_served_to_npc_miriam_and_npc_prof_gert",
        "spatial_location": "admin_hallway_oak_counter",
        "functional_or_digital_state": "section_9_production_demand_for_miriam_october_15_to_20_field_journal_pages"
      }
    },
    "loc_route12_cabin": {
      "entity_type": "location",
      "state": {
        "lighting": "golden_friday_may_14_afternoon_sun_over_green_ridge",
        "atmosphere": "radiant_doctorate_celebration_launching_season_5_act_2_three_clocks",
        "access_security": "private_off_campus_rental_outside_university_jurisdiction"
      }
    },
    "obj_vermont_bar_advisory": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_placed_on_cabin_pine_table",
        "spatial_location": "route12_cabin_pine_table",
        "functional_or_digital_state": "vermont_bar_ethics_counsel_preliminary_conflict_advisory_barring_student_representation_of_censured_foreign_fellow"
      }
    },
    "npc_hannah_okafor": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ethics_chamber",
        "age": 52,
        "role": "outside_compliance_examiner",
        "emotional": "icy_unsparing_judgment -> austere_completed_finality",
        "knowledge_gained": "penn_moved_bylaw_14_revocation_vote_to_1130am_saturday_and_lindqvist_boarded_overnight_flight_to_burlington"
      }
    },
    "obj_conduit_audit_log": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "faculty_senate_chair_margaret_hollis_and_bern_public_docket",
        "spatial_location": "faculty_senate_register_and_bern_electronic_docket",
        "functional_or_digital_state": "certified_by_margaret_hollis_at_1015am_and_transmitted_to_dr_lukas_meier_docket"
      }
    },
    "obj_gert_leave_order": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_walter_penn_served_to_npc_prof_gert",
        "spatial_location": "ethics_chamber_prof_gert_blotter",
        "functional_or_digital_state": "three_trustee_emergency_order_stripping_gert_of_ethics_chair_at_5pm_citing_sealed_2019_reprimand"
      }
    },
    "obj_bylaw_14_petition": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "clerk_archived_defeated_4_to_5",
        "spatial_location": "ethics_chamber_chairwoman_hollis_blotter",
        "functional_or_digital_state": "defeated_on_roll_call_4_to_5_with_caldwell_recused_dr_okafor_mandate_preserved"
      }
    },
    "obj_konrad_appeal_waiver": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "pc_konrad_signed_irrevocably_on_cabin_table",
        "spatial_location": "route12_cabin_pine_table",
        "functional_or_digital_state": "signed_irrevocable_permanent_waiver_of_any_alder_ridge_suspension_appeal"
      }
    },
    "obj_2019_unsealed_transcript": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "entered_into_official_trustee_record_before_margaret_hollis",
        "spatial_location": "ethics_chamber_chairwoman_hollis_blotter",
        "functional_or_digital_state": "formally_unsealed_on_record_triggering_gert_pension_forfeiture_and_caldwell_recusal_review"
      }
    },
    "npc_arthur_caldwell": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ethics_chamber",
        "age": 66,
        "role": "senior_trustee_bylaw_14_signatory_four",
        "emotional": "blindsided_patrician_rage -> cornered_defensive_fury",
        "knowledge_gained": "gert_forfeited_emeritus_pension_to_unseal_2019_nephew_consent_forgery_transcript"
      }
    },
    "npc_margaret_hollis": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "montpelier_civic_hall",
        "age": 64,
        "role": "trustee_and_faculty_senate_chair",
        "emotional": "icy_unyielding_enforcement -> austere_genuine_academic_pride",
        "knowledge_gained": "verified_caldwell_nephew_2019_forgery_and_penn_opened_door_via_exhibit_9"
      }
    },
    "obj_okafor_final_report": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_hannah_okafor_signed_and_entered_on_permanent_record",
        "spatial_location": "ethics_chamber_dr_okafor_blotter",
        "functional_or_digital_state": "terminates_section_9_receivership_refers_penn_to_governance_upholds_konrad_permanent_ban_and_clears_tobias_bar"
      }
    },
    "npc_arthur_delaney": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ethics_chamber",
        "age": 61,
        "role": "aarc_panel_chair",
        "emotional": "rigid_jurisdictional_resolve -> cold_procedural_momentum"
      }
    },
    "npc_heinrich_brunner": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "basel_live_aarc_audio_bridge",
        "age": 69,
        "role": "retired_zurich_principal_investigator",
        "emotional": "thunderous_moral_authority -> grave_unsparing_completeness",
        "knowledge_gained": "konrad_affirmed_zero_credit_and_accepted_bern_censure_without_excuse"
      }
    },
    "obj_aarc_clearance_order": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_miriam_and_aarc_national_ethics_archive",
        "spatial_location": "ethics_chamber_dr_delaney_blotter",
        "functional_or_digital_state": "zurich_referral_dismissed_with_prejudice_miriam_stowe_grant_reinstated_in_full_with_open_methodology_commendation"
      }
    },
    "loc_montpelier_cafe": {
      "entity_type": "location",
      "state": {
        "lighting": "warm_mid_may_afternoon_gold_opposite_briggs",
        "atmosphere": "unarmored_adult_honesty_over_two_cities_with_zero_steering"
      }
    },
    "obj_new_haven_nda_offer": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_nora_laid_open_on_montpelier_cafe_table",
        "spatial_location": "montpelier_cafe_corner_table",
        "functional_or_digital_state": "new_haven_spring_postdoc_conditioned_on_proprietary_methods_nda_covering_boston_utility_credit_pilots"
      }
    },
    "obj_konrad_monograph_notebook": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "pc_konrad_open_on_route12_pine_table",
        "spatial_location": "route12_cabin_sunlit_pine_table_beside_index_card_and_oct_2028_censure_order",
        "functional_or_digital_state": "four_chapters_completed_in_clean_fountain_ink_on_social_gravity_and_unrigged_choice"
      }
    },
    "loc_montpelier_reading_room": {
      "entity_type": "location",
      "state": {
        "lighting": "warm_mid_may_afternoon_sun_through_green_maples",
        "atmosphere": "seventy_two_hours_before_stowe_defense_amid_transatlantic_compression",
        "access_security": "municipal_public_archive_wholly_outside_alder_ridge_campus"
      }
    },
    "obj_elm_city_foia_binder": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_nora_laid_open_on_montpelier_reading_table",
        "spatial_location": "montpelier_reading_room_oak_table",
        "functional_or_digital_state": "140_page_connecticut_foia_return_with_all_opt_out_refusal_columns_blacked_out_under_meridian_trade_secret"
      }
    },
    "npc_claire_hargrove": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "providence_summit_annex",
        "age": 41,
        "role": "meridian_civic_labs_managing_partner_and_general_counsel",
        "emotional": "clear_strategic_command -> razor_48_hour_countdown_urgency",
        "knowledge_gained": "baystate_19_2m_er_loss_and_34m_northstar_stop_loss_corridor_plus_rutledge_precedent",
        "cognitive_beliefs": "accepts_72h_lineage_duel_while_first_doubting_david_chen_april_scrub_memo",
        "social_relational": "refuses_improper_state_bailout_of_amherst_trustee_preserving_audit_board_integrity"
      }
    },
    "obj_meridian_preservation_notice": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_served_across_montpelier_cafe_table",
        "spatial_location": "montpelier_cafe_back_booth_table",
        "functional_or_digital_state": "formal_massachusetts_trade_secret_and_defamation_preservation_notice_warning_against_pre_dpu_publication"
      }
    },
    "obj_belmont_chair_terms": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_nora_laid_open_on_cabin_pine_table",
        "spatial_location": "route12_cabin_pine_table",
        "functional_or_digital_state": "three_year_endowed_cambridge_new_haven_chair_115k_stipend_with_annex_b_meridian_denominator_nda"
      }
    },
    "obj_stowe_records_inquiry": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "alder_ridge_interim_ethics_chair_forwarded_to_npc_miriam",
        "spatial_location": "miriam_phone_screen_route12_cabin",
        "functional_or_digital_state": "lawful_meridian_third_party_public_grant_inquiry_probing_miriam_stowe_methodology_before_thursday_dpu"
      }
    },
    "loc_boston_glass_atrium": {
      "entity_type": "location",
      "state": {
        "lighting": "silver_boston_rainlight_across_glass_and_limestone_atrium",
        "atmosphere": "polished_ivy_policy_prestige_charged_with_mentor_reckoning",
        "access_security": "public_ground_mezzanine_below_badge_gated_meridian_offices"
      }
    },
    "npc_david_chen": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "swiss_consulate_foyer",
        "age": 47,
        "role": "new_haven_econometrics_professor_and_meridian_advisory_chair",
        "emotional": "stung_exposed_volatility -> hollow_spent_capitulation",
        "knowledge_gained": "halvorsen_was_just_arrested_outside_suffolk_superior_court",
        "social_relational": "formally_retracted_pages_1_to_6_blame_on_swiss_record_to_salvage_federal_plea_credit"
      }
    },
    "npc_rachel_solis": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ma_audit_board_office",
        "age": 34,
        "role": "meridian_civic_labs_senior_quantitative_auditor",
        "emotional": "sharp_amused_determination -> quiet_grounded_civic_pride",
        "knowledge_gained": "merrimack_q4_adult_er_jumped_13_1_percent_and_section_4_3_tail_correlation_bounded_at_0_84_percent",
        "social_relational": "countersigned_as_lead_auditor_over_expanded_four_city_massachusetts_open_utility_board"
      }
    },
    "obj_meridian_white_paper": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_rachel_solis_open_on_atrium_marble_table",
        "spatial_location": "boston_glass_atrium_cafe_table",
        "functional_or_digital_state": "sanitized_meridian_methodology_summary_contradicted_by_hidden_k_0_142_residual_constant"
      }
    },
    "loc_boston_dpu_corridor": {
      "entity_type": "location",
      "state": {
        "lighting": "crisp_post_noon_winter_sun_across_granite_tiles",
        "atmosphere": "brisk_legal_triage_immediately_after_dual_subpoena_launch"
      }
    },
    "obj_suffolk_protective_order": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_claire_hargrove_served_copy_to_npc_tobias_and_npc_nora",
        "spatial_location": "boston_dpu_corridor_granite_bench",
        "functional_or_digital_state": "expired_day_10_extension_denied_by_judge_callahan_unsealing_all_40_elm_city_opt_out_columns"
      }
    },
    "obj_ma_2025_grant_appendix_d": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_prof_gert_certified_printout_at_montpelier_reading_room",
        "spatial_location": "montpelier_reading_room_oak_table",
        "functional_or_digital_state": "unsealed_2025_massachusetts_state_grant_appendix_d_page_41_explicitly_listing_zurich_legacy_opt_out_module_v2_4"
      }
    },
    "obj_rachel_sha256_checksum": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_rachel_solis_and_whistleblower_counsel_sarah_alvarez_sealed_envelope",
        "spatial_location": "cambridge_whistleblower_law_office_safe",
        "functional_or_digital_state": "zero_pii_sha256_timestamped_checksum_proving_live_2026_k_0_142_cliff_in_beacon_grid"
      }
    },
    "loc_boston_dpu_hearing_room": {
      "entity_type": "location",
      "state": {
        "lighting": "bright_cold_thursday_noon_light_over_packed_hearing_chamber",
        "atmosphere": "taut_transatlantic_regulatory_cliffhanger_launching_boston_export_trial",
        "access_security": "open_massachusetts_public_evidentiary_hearing_floor"
      }
    },
    "obj_dpu_konrad_subpoena": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "dpu_bailiff_handing_administrative_subpoena_to_pc_konrad_behind_rail",
        "spatial_location": "boston_dpu_hearing_room_public_rail",
        "functional_or_digital_state": "executed_under_massachusetts_oath_strictly_unpaid_within_bern_four_point_compliance_rails"
      }
    },
    "npc_sarah_alvarez": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "suffolk_superior_court",
        "age": 44,
        "role": "cambridge_chapter_149_whistleblower_counsel",
        "emotional": "razor_pleased_litigation_focus -> surgical_courtroom_command",
        "knowledge_gained": "filed_emergency_suffolk_motion_to_vacate_halvorsen_freeze_citing_material_omission_of_bern_indictment"
      }
    },
    "loc_alvarez_cambridge_office": {
      "entity_type": "location",
      "state": {
        "lighting": "crisp_wednesday_morning_snowlight_over_brass_lamps",
        "atmosphere": "raw_proud_friction_turning_into_lawful_two_front_breakthrough",
        "access_security": "privileged_cambridge_whistleblower_counsel_suite"
      }
    },
    "npc_daniel_kowalski": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "swiss_consulate_foyer",
        "age": 51,
        "role": "massachusetts_public_utility_litigator",
        "emotional": "calm_methodical_regulatory_precision -> sharp_trial_readiness",
        "knowledge_gained": "cbp_terminal_e_supervisor_code_and_marcus_beat_16_rebuttal_angle"
      }
    },
    "obj_chen_defense_memorandum": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_david_chen_served_public_copy_to_nora_and_konrad",
        "spatial_location": "boston_glass_atrium_marble_table",
        "functional_or_digital_state": "dpu_defense_filing_claiming_k_0_142_is_benign_winter_spline_from_konrad_2024_pages_plus_new_haven_phd_hold"
      }
    },
    "obj_bond_insurer_default_notice": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_claire_hargrove_entered_into_dpu_prehearing_conference",
        "spatial_location": "boston_dpu_prehearing_oak_table",
        "functional_or_digital_state": "municipal_bond_insurer_december_2_default_warning_threatening_60000_dorchester_heating_rebates"
      }
    },
    "obj_new_haven_stowe_challenge": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "chen_new_haven_chair_filed_public_aarc_extract_for_monday_dpu_session",
        "spatial_location": "boston_dpu_electronic_docket_saturday_morning",
        "functional_or_digital_state": "supplemental_challenge_citing_beat_1_2_alder_ridge_journal_pages_to_discredit_miriam_stowe_79_percent_benchmark"
      }
    },
    "loc_harvard_square_cafe": {
      "entity_type": "location",
      "state": {
        "lighting": "warm_evening_cafe_lamps_against_january_snowfall",
        "atmosphere": "sharp_internal_friction_over_vermeer_83_percent_claim",
        "access_security": "public_cambridge_cafe_two_blocks_from_sarah_alvarez_office"
      }
    },
    "loc_bpl_civic_annex": {
      "entity_type": "location",
      "state": {
        "lighting": "green_bankers_lamps_against_rainy_april_copley_glass",
        "atmosphere": "sharp_national_insurance_collision_over_cropped_neup_dissent",
        "access_security": "public_boston_library_civic_data_seminar_room"
      }
    },
    "obj_open_sandbox_report": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_daniel_kowalski_certified_for_dpu_public_docket",
        "spatial_location": "bpl_civic_annex_oak_table",
        "functional_or_digital_state": "open_zero_nda_simulation_k_0_000_plus_stowe_bilingual_exit_achieving_78_6_percent_dorchester_retention"
      }
    },
    "loc_cambridge_guesthouse": {
      "entity_type": "location",
      "state": {
        "lighting": "warm_amber_bedside_lamp_against_april_rain_on_dormer_glass",
        "atmosphere": "unhurried_equal_adult_closeness_before_twin_thursday_hearings",
        "access_security": "private_cambridge_guesthouse_off_mass_ave"
      }
    },
    "obj_bern_unpaid_clearance": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_delivered_stamped_bern_compliance_clearance_to_pc_konrad",
        "spatial_location": "cambridge_guesthouse_parlor_table",
        "functional_or_digital_state": "bern_rejected_lindqvist_protest_authorizing_unpaid_factual_oath_under_five_year_consulting_tripwire"
      }
    },
    "npc_grant_halvorsen": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "federal_mla_custody_boston",
        "age": 55,
        "role": "meridian_civic_labs_cfo_and_co_founder",
        "emotional": "cornered_vindictive_spite -> glacial_stunned_collapse",
        "knowledge_gained": "alvarez_filed_bern_criminal_indictment_under_rule_11_and_anti_slapp_59h",
        "social_relational": "taken_into_federal_custody_under_bern_mutual_legal_assistance_fraud_warrant"
      }
    },
    "obj_chen_fifth_proffer_notice": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "federal_counsel_elliot_marcus_filed_with_dpu_clerk",
        "spatial_location": "boston_dpu_corridor_clerk_window",
        "functional_or_digital_state": "formal_fifth_amendment_invocation_halting_chen_massachusetts_testimony_during_bern_federal_proffer"
      }
    },
    "obj_meridian_withdrawal_filing": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "meridian_outside_counsel_filed_formal_withdrawal_on_dpu_docket",
        "spatial_location": "boston_dpu_clerk_docket_box",
        "functional_or_digital_state": "meridian_withdrew_massachusetts_certification_triggering_48h_december_3_noon_dorchester_heating_bond_default"
      }
    },
    "obj_bern_material_witness_summons": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "federal_mla_courier_served_compulsory_swiss_summons_to_pc_konrad",
        "spatial_location": "boston_dpu_corridor_pc_konrad_hand",
        "functional_or_digital_state": "72h_bern_material_witness_and_censure_review_summons_after_chen_proffer_blamed_pages_1_to_6_as_unlicensed_kernel"
      }
    },
    "loc_kowalski_war_room": {
      "entity_type": "location",
      "state": {
        "lighting": "pale_december_boston_glare_across_oak_tariff_binders",
        "atmosphere": "taut_48_hour_civic_build_split_by_strict_bern_glass_firewall",
        "access_security": "private_boston_public_utility_law_conference_suite"
      }
    },
    "obj_exhibit_zurich_nine_notice": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "bern_consulate_docket_served_to_daniel_kowalski",
        "spatial_location": "kowalski_outer_foyer_desk",
        "functional_or_digital_state": "lindqvist_supplemental_exhibit_citing_september_18_2024_konrad_email_excerpt_praising_confirmation_pause"
      }
    },
    "obj_nebs_surety_objection": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_carrying_stamped_state_house_copy",
        "spatial_location": "bpl_civic_annex_oak_table",
        "functional_or_digital_state": "nebs_section_14_statutory_objection_demanding_1_5m_municipal_surety_bond_before_thursday_noon"
      }
    },
    "loc_state_house_rotunda_cafe": {
      "entity_type": "location",
      "state": {
        "lighting": "warm_amber_booth_lamps_against_snowy_beacon_hill_night",
        "atmosphere": "high_stakes_municipal_tariff_showdown_across_wooden_booth",
        "access_security": "public_beacon_street_cafe_opposite_massachusetts_state_house"
      }
    },
    "npc_diane_calloway": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "boston_dpu_hearing_room",
        "age": 53,
        "role": "massachusetts_dpu_emergency_winter_reliability_chair",
        "emotional": "sober_governor_freeze_pressure -> crisp_unfrozen_civic_command",
        "knowledge_gained": "ma_governor_signed_formal_unfreeze_order_for_worcester_springfield_and_lowell_audit_expansions"
      }
    },
    "npc_raymond_donovan": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "boston_dpu_hearing_room",
        "age": 59,
        "role": "nebs_managing_director_and_former_ma_municipal_finance_deputy",
        "emotional": "stung_veteran_pride_accepting_daylight_duel -> gruff_honorable_veteran_concession",
        "knowledge_gained": "konrad_challenged_him_to_lay_nebs_2023_2025_dorchester_ledgers_on_wednesday_2pm_record",
        "social_relational": "withdrew_nebs_competing_dorchester_bid_with_grudging_craft_respect"
      }
    },
    "obj_claire_bank_freeze_order": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "suffolk_ex_parte_clerk_order_served_on_claire_bank",
        "spatial_location": "suffolk_superior_electronic_docket_0630_est",
        "functional_or_digital_state": "vacated_by_judge_callahan_at_1010am_with_rule_11_sanctions_referral"
      }
    },
    "obj_dorchester_surety_pool": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_daniel_kowalski_and_dorchester_credit_union_consortium",
        "spatial_location": "alvarez_cambridge_office_conference_desk",
        "functional_or_digital_state": "signed_1_5m_massachusetts_section_14_surety_commitment_backed_by_dorchester_credit_unions_and_municipal_weatherization_reserve"
      }
    },
    "loc_swiss_consulate_cambridge": {
      "entity_type": "location",
      "state": {
        "lighting": "stark_friday_midmorning_snowlight_over_pale_birch_table",
        "atmosphere": "razor_austere_final_hour_before_article_12_noon_cutoff",
        "access_security": "accredited_swiss_consular_inquiry_room_cambridge"
      }
    },
    "npc_annika_vogel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "swiss_consulate_cambridge",
        "age": 46,
        "role": "bern_senior_deputy_federal_prosecutor",
        "emotional": "electric_prosecutorial_vindication -> austere_respectful_finality",
        "knowledge_gained": "received_intact_notarized_basel_pouch_bs_4491_z_at_1154am"
      }
    },
    "obj_vogel_provenance_order": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_annika_vogel_stamped_42_hour_consular_provenance_order",
        "spatial_location": "swiss_consulate_cambridge_birch_table",
        "functional_or_digital_state": "final_written_ruling_entered_dismissing_article_12_with_prejudice_referring_zurich_counsel_and_upholding_oct_2028_censure"
      }
    },
    "obj_dorchester_open_charter": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "commissioner_diane_calloway_certified_massachusetts_public_tariff",
        "spatial_location": "boston_dpu_hearing_room_commissioner_bench",
        "functional_or_digital_state": "certified_zero_friction_dorchester_open_winter_heating_charter_79_4_percent_backed_by_1_5m_credit_union_surety"
      }
    },
    "obj_nora_public_replication_audit": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_nora_published_open_access_replication_archive",
        "spatial_location": "public_econometrics_repository_and_dpu_docket",
        "functional_or_digital_state": "published_full_unredacted_public_interest_opt_out_replication_audit_covering_elm_city_beacon_grid_nebs_and_dorchester_79_4"
      }
    },
    "obj_uncropped_sep_18_email": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_and_npc_claire_hargrove_delivered_sealed_to_dr_annika_vogel",
        "spatial_location": "swiss_consulate_cambridge_birch_table",
        "functional_or_digital_state": "physically_delivered_at_1154am_with_intact_swiss_federal_notary_wax_seal_bs_4491_z"
      }
    },
    "obj_miriam_rebuttal_subpoena": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "elliot_marcus_served_hostile_consular_subpoena_on_npc_miriam",
        "spatial_location": "alvarez_cambridge_office_conference_desk",
        "functional_or_digital_state": "compulsory_friday_11am_swiss_consulate_rebuttal_subpoena_calling_miriam_hale_regarding_konrad_october_vermont_methods"
      }
    },
    "obj_halvorsen_defamation_countersuit": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "halvorsen_counsel_filed_suffolk_superior_court_overnight",
        "spatial_location": "cambridge_guesthouse_parlor_table",
        "functional_or_digital_state": "dismissed_with_prejudice_under_massachusetts_anti_slapp_section_59h_with_mandatory_fees"
      }
    },
    "loc_suffolk_superior_court": {
      "entity_type": "location",
      "state": {
        "lighting": "pale_december_blizzard_glare_across_oak_courtroom_rail",
        "atmosphere": "charged_friday_morning_anti_slapp_and_rule_11_showdown",
        "access_security": "open_massachusetts_superior_court_session_four"
      }
    },
    "loc_suffolk_courthouse_steps": {
      "entity_type": "location",
      "state": {
        "lighting": "silver_blizzard_glare_across_pemberton_square_granite",
        "atmosphere": "stark_quiet_federal_reckoning_colliding_with_logan_customs_crisis",
        "access_security": "public_boston_courthouse_portico"
      }
    },
    "loc_swiss_consulate_foyer": {
      "entity_type": "location",
      "state": {
        "lighting": "stark_white_december_snow_glare_across_birch_and_steel",
        "atmosphere": "icy_pre_hearing_hallway_friction_eighteen_minutes_before_vogel",
        "access_security": "swiss_consulate_general_security_turnstile_cambridge"
      }
    },
    "loc_kendall_square_plaza": {
      "entity_type": "location",
      "state": {
        "lighting": "crisp_post_storm_december_sun_across_shoveled_brick_plaza",
        "atmosphere": "unsentimental_scarred_earned_camaraderie_after_triple_clock_reckoning",
        "access_security": "open_public_kendall_square_bakery_terrace"
      }
    },
    "obj_geneva_governance_inquiry": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_prof_gert_placed_unopened_on_cabin_pine_mantel",
        "spatial_location": "route12_cabin_pine_mantel",
        "functional_or_digital_state": "geneva_brussels_2027_digital_governance_inquiry_requesting_konrad_unaffiliated_published_monograph_strictly_honoring_oct_2028_censure"
      }
    },
    "obj_consortium_fellowship_offer": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_miriam_laid_open_on_cabin_pine_table",
        "spatial_location": "route12_cabin_pine_table",
        "functional_or_digital_state": "900k_northeast_interstate_consortium_offer_to_miriam_and_nora_containing_page_3_model_stability_confidentiality_annex"
      }
    },
    "npc_sabine_hofstetter": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "brussels_swiss_mission",
        "age": 53,
        "role": "swiss_eu_digital_governance_rapporteur",
        "emotional": "razor_seven_to_seven_knife_edge -> austere_charged_anticipation",
        "knowledge_gained": "minister_luc_de_vries_read_section_7_and_scheduled_live_friday_10am_cet_right_of_reply_bridge"
      }
    },
    "obj_revised_stability_annex": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_nora_laid_on_montpelier_oak_table",
        "spatial_location": "montpelier_reading_room_oak_table",
        "functional_or_digital_state": "ostrowski_revised_consortium_cover_note_narrowing_review_to_14_days_while_preserving_telemetry_ban"
      }
    },
    "npc_carolyne_ostrowski": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "amherst_town_hall",
        "age": 56,
        "role": "northeast_interstate_consortium_chair_and_provost",
        "emotional": "bruised_fiduciary_grit -> sober_unsparing_honesty",
        "knowledge_gained": "painful_faculty_reserve_cuts_bridge_six_fellows_leaving_six_still_unfunded",
        "cognitive_beliefs": "refuses_to_let_six_universities_repeat_basel_2021_blind_endorsement_without_raw_attrition_logs",
        "social_relational": "confirms_2_amherst_fellows_stay_honestly_deferred_to_autumn_2027_with_zero_magical_bailout"
      }
    },
    "loc_montpelier_civic_hall": {
      "entity_type": "location",
      "state": {
        "lighting": "crisp_friday_afternoon_winter_sun_across_public_auditorium",
        "atmosphere": "earned_doctoral_triumph_interrupted_by_boston_stay_notice",
        "access_security": "open_municipal_civic_hall_wholly_outside_alder_ridge_campus"
      }
    },
    "obj_adaptive_stay_notice": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_claire_hargrove_carrying_stamped_suffolk_stay",
        "spatial_location": "montpelier_civic_hall_vestibule",
        "functional_or_digital_state": "suffolk_administrative_stay_temporarily_blocking_beacon_hill_sub_vendor_tables"
      }
    },
    "npc_owen_gallagher": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "washington_senate_office",
        "age": 44,
        "role": "us_senate_commerce_subcommittee_senior_majority_counsel",
        "emotional": "grim_nine_votes_short_urgency -> electric_five_votes_short_siege",
        "knowledge_gained": "six_governors_flipped_senate_count_to_55_while_appropriations_locked_floor_amendment_tree"
      }
    },
    "loc_copley_policy_atrium": {
      "entity_type": "location",
      "state": {
        "lighting": "slate_january_dusk_across_cold_granite_anteroom",
        "atmosphere": "all_is_lost_transatlantic_lock_as_article_14_and_section_408_land_together",
        "access_security": "open_copley_square_civic_policy_atrium"
      }
    },
    "npc_thomas_vermeer": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "brussels_ministerial_council_corridor",
        "age": 48,
        "role": "adaptive_civic_systems_managing_director_brussels",
        "emotional": "austere_unrepentant_concession -> unsentimental_dignified_realism",
        "cognitive_beliefs": "accepts_five_day_counterfactual_benchmark_confident_adaptive_beats_dorchester",
        "social_relational": "formally_withdrew_stability_annexes_across_eu_and_new_england_restructuring_adaptive_as_open_interface_engineering_vendor"
      }
    },
    "loc_boston_public_hearing_hall": {
      "entity_type": "location",
      "state": {
        "lighting": "stark_wednesday_noon_sunlight_across_projection_screen",
        "atmosphere": "triple_trigger_collision_over_day_45_deferred_billing_horizon",
        "access_security": "open_geneva_washington_joint_roundtable_floor"
      }
    },
    "obj_day45_residual_audit": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_rachel_solis_and_npc_nora_verified_overnight",
        "spatial_location": "cambridge_guesthouse_parlor_table",
        "functional_or_digital_state": "proves_adaptive_48h_pause_reroutes_non_responders_into_day_45_deferred_repayment_fees_after_day_30_report"
      }
    },
    "loc_ma_audit_board_office": {
      "entity_type": "location",
      "state": {
        "lighting": "bright_may_first_sun_across_state_street_linoleum",
        "atmosphere": "may_1_certification_milestone_colliding_with_dual_counterstrikes",
        "access_security": "public_massachusetts_state_audit_suite_konrad_outside_glass_threshold"
      }
    },
    "obj_eu_article_14_cable": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_sabine_hofstetter_received_formal_hague_cable",
        "spatial_location": "copley_anteroom_hofstetter_tablet",
        "functional_or_digital_state": "eu_article_14_sovereign_encryption_order_blocking_rotterdam_day_31_60_backend_server"
      }
    },
    "obj_section_408_markup": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_owen_gallagher_serving_formal_feb_3_senate_notice",
        "spatial_location": "copley_anteroom_gallagher_binder",
        "functional_or_digital_state": "formally_tabled_in_senate_commerce_subcommittee_after_vermeer_sworn_11_4_percent_admission"
      }
    },
    "obj_interoperability_addendum": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "four_consortium_presidents_circulated_72h_electronic_ballot",
        "spatial_location": "amherst_consortium_electronic_ballot_portal",
        "functional_or_digital_state": "rejected_5_to_1_in_amherst_public_roll_call_triggering_immediate_900k_beacon_hill_withdrawal"
      }
    },
    "obj_rotterdam_housing_dockets": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_nora_and_npc_prof_gert_pulled_from_public_dutch_court_index",
        "spatial_location": "montpelier_reading_room_oak_table",
        "functional_or_digital_state": "open_60_day_rotterdam_housing_court_arrears_files_anonymized_to_4_digit_postal_districts_under_gdpr"
      }
    },
    "obj_staggered_wave_proof": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_nora_and_npc_rachel_solis_printed_open_regression_dossier",
        "spatial_location": "montpelier_reading_room_oak_table",
        "functional_or_digital_state": "proves_11_8_percent_day_45_to_52_housing_court_arrears_spike_shifting_exact_14_days_across_rotterdam_waves_a_b_c"
      }
    },
    "loc_amherst_coffeehouse": {
      "entity_type": "location",
      "state": {
        "lighting": "silver_january_sleet_light_over_maple_booths",
        "atmosphere": "blunt_fiscal_collision_between_university_budgets_and_open_denominators",
        "access_security": "public_municipal_amherst_coffeehouse_wholly_off_university_campus"
      }
    },
    "npc_richard_halstead": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "amherst_town_hall",
        "age": 62,
        "role": "northeast_consortium_bypass_university_president",
        "emotional": "austere_bruised_integrity -> combative_fiduciary_solidarity",
        "knowledge_gained": "brussels_weaponized_amherst_unfunded_fellows_ahead_of_feb_12_council",
        "cognitive_beliefs": "refuses_to_expose_university_federal_nsf_audits_to_a_2021_basel_style_co_funding_scandal",
        "social_relational": "led_5_to_1_roll_call_striking_interoperability_annex_losing_900k_underwriting"
      }
    },
    "loc_amherst_inn_veranda": {
      "entity_type": "location",
      "state": {
        "lighting": "warm_amber_wall_sconces_against_freezing_amherst_rain",
        "atmosphere": "taut_fiduciary_reckoning_after_brussels_evasive_six_pm_letter",
        "access_security": "public_town_inn_lounge_outside_university_jurisdiction"
      }
    },
    "loc_amherst_guesthouse": {
      "entity_type": "location",
      "state": {
        "lighting": "low_amber_bedside_lamp_against_snowy_clapboard_window",
        "atmosphere": "unhurried_unarmored_sensual_closeness_before_weekend_reckoning",
        "access_security": "private_off_campus_amherst_guesthouse_room"
      }
    },
    "obj_antwerp_itemized_docket": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_sabine_hofstetter_transmitted_certified_public_belgian_court_extract_to_nora",
        "spatial_location": "amherst_guesthouse_parlor_table",
        "functional_or_digital_state": "antwerp_open_60_day_housing_court_ledger_itemizing_deferred_heating_surcharges_separately_from_base_rent"
      }
    },
    "loc_amherst_town_hall": {
      "entity_type": "location",
      "state": {
        "lighting": "stark_sunday_morning_winter_sun_across_municipal_assembly_floor",
        "atmosphere": "irreversible_5_to_1_consortium_reckoning_and_900k_underwriting_withdrawal",
        "access_security": "open_municipal_town_hall_gallery_outside_university_campus"
      }
    },
    "loc_boston_south_station": {
      "entity_type": "location",
      "state": {
        "lighting": "pale_late_january_dusk_under_vaulted_station_lamps",
        "atmosphere": "braced_departure_southward_as_k_street_weaponizes_amherst_pullout",
        "access_security": "public_amtrak_concourse_gate_nine"
      }
    },
    "loc_capitol_hill_coffeehouse": {
      "entity_type": "location",
      "state": {
        "lighting": "slate_february_rain_against_warm_capitol_hill_pendant_lamps",
        "atmosphere": "unsentimental_washington_vote_counting_ahead_of_section_408_markup",
        "access_security": "public_capitol_hill_coffeehouse_outside_senate_offices"
      }
    },
    "loc_dirksen_courtyard": {
      "entity_type": "location",
      "state": {
        "lighting": "silver_dusk_capitol_floodlights_over_wet_granite_courtyard",
        "atmosphere": "explosive_5_01pm_unsealing_locking_senate_counsel_onto_sworn_comparison",
        "access_security": "open_public_senate_courtyard_konrad_six_feet_back"
      }
    },
    "obj_adaptive_us_prospectus": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_claire_hargrove_and_npc_rachel_solis_published_live_on_massachusetts_audit_portal_at_1701_est",
        "spatial_location": "dirksen_courtyard_granite_parapet",
        "functional_or_digital_state": "unsealed_beacon_hill_sub_vendor_prospectus_modeling_11_4_percent_us_deferred_reconciliation_fee_revenue_from_day_45_rollovers"
      }
    },
    "loc_capitol_hill_rowhouse": {
      "entity_type": "location",
      "state": {
        "lighting": "frost_bright_thursday_morning_sun_across_kitchen_oak",
        "atmosphere": "lucid_morning_after_focus_locking_final_brussels_tiebreaker_bridge",
        "access_security": "private_capitol_hill_guestroom"
      }
    },
    "obj_lda_midnight_filing": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_prof_gert_flagged_on_public_senate_lda_portal_at_0710_est",
        "spatial_location": "montpelier_reading_room_and_washington_kitchen_speaker",
        "functional_or_digital_state": "1148pm_k_street_lobbying_disclosure_logging_private_meeting_with_pritchard_legislative_director_and_senate_appropriations_clerk"
      }
    },
    "loc_dirksen_room_253": {
      "entity_type": "location",
      "state": {
        "lighting": "bright_c_span_overhead_lights_across_walnut_senate_dais",
        "atmosphere": "quadruple_trigger_collision_under_federal_senate_oath",
        "access_security": "open_us_senate_subcommittee_hearing_konrad_behind_gallery_rail"
      }
    },
    "npc_kenneth_pritchard": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "dirksen_atrium",
        "age": 58,
        "role": "us_senate_commerce_subcommittee_chair",
        "emotional": "flinty_regular_order_command -> austere_scarred_institutional_peace",
        "social_relational": "accepted_real_spring_broadband_delay_to_defend_commerce_jurisdiction_and_pass_s_amdt_412_60_to_40"
      }
    },
    "loc_dirksen_marble_corridor": {
      "entity_type": "location",
      "state": {
        "lighting": "slate_february_sleet_glare_across_white_senate_marble",
        "atmosphere": "devastating_season_3_midpoint_reversal_across_washington_and_brussels",
        "access_security": "public_dirksen_senate_corridor_konrad_standing_outside_counsel_circle"
      }
    },
    "obj_omnibus_section_914": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_owen_gallagher_handed_printed_appropriations_excerpt_to_claire",
        "spatial_location": "dirksen_marble_corridor_bench",
        "functional_or_digital_state": "stealth_section_914_inserted_into_must_pass_winter_energy_omnibus_cloture_feb_10_conditioning_48m_ma_liheap_heating_grants_on_federal_stability_compliance"
      }
    },
    "obj_brussels_veto_motion": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_sabine_hofstetter_displayed_on_diplomatic_tablet",
        "spatial_location": "dirksen_marble_corridor",
        "functional_or_digital_state": "feb_12_brussels_ministerial_council_motion_stripping_hofstetter_2027_inquiry_of_binding_procurement_veto"
      }
    },
    "loc_union_station_dc": {
      "entity_type": "location",
      "state": {
        "lighting": "bright_thursday_morning_sunbeams_across_vaulted_union_station_limestone",
        "atmosphere": "taut_irreversible_season_3_midpoint_cliffhanger_heading_into_six_day_floor_sprint",
        "access_security": "open_public_washington_union_station_gate_twelve"
      }
    },
    "obj_vermeer_hartford_compromise": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_thomas_vermeer_filed_with_ct_dpu_commissioner_ellen_mcgrath",
        "spatial_location": "hartford_dpu_public_filing_portal",
        "functional_or_digital_state": "six_page_transparent_48h_pause_compromise_offering_zero_direct_consumer_late_fees_to_split_ct_and_nh_from_six_governor_bloc"
      }
    },
    "loc_hartford_library_annex": {
      "entity_type": "location",
      "state": {
        "lighting": "fluorescent_library_lamps_over_sleet_darkened_glass",
        "atmosphere": "sharp_interstate_friction_over_vermeer_hartford_compromise",
        "access_security": "open_municipal_hartford_public_library_off_statehouse_grounds"
      }
    },
    "npc_ellen_mcgrath": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "hartford_library_annex",
        "age": 51,
        "role": "connecticut_public_utilities_regulatory_commissioner",
        "emotional": "icy_stung_ratepayer_resolve -> decisive_public_ratepayer_command",
        "knowledge_gained": "schedule_b2_shifts_11_1_percent_surcharge_onto_general_hartford_winter_rate_base",
        "cognitive_beliefs": "refuses_to_sign_hidden_rate_hike_without_saturday_daylight_docket_verification",
        "social_relational": "rejected_adaptive_hartford_pilot_publicly_committing_ct_governor_to_sunday_providence_summit"
      }
    },
    "loc_hartford_inn_guestroom": {
      "entity_type": "location",
      "state": {
        "lighting": "low_amber_bedside_lamp_against_snowy_hartford_brick",
        "atmosphere": "unguarded_unhurried_sensual_closeness_before_hartford_audit",
        "access_security": "private_hartford_inn_room_off_statehouse_grounds"
      }
    },
    "obj_schedule_b2_audit": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_rachel_solis_and_npc_nora_placed_before_ellen_mcgrath",
        "spatial_location": "hartford_library_annex_oak_table",
        "functional_or_digital_state": "proves_vermeer_zero_late_fee_waiver_shifts_11_1_percent_stabilization_pass_through_onto_general_hartford_municipal_winter_rate_base"
      }
    },
    "loc_concord_coffeehouse": {
      "entity_type": "location",
      "state": {
        "lighting": "silver_february_snowlight_through_main_street_glass",
        "atmosphere": "crisp_new_hampshire_fiscal_skepticism_meeting_federal_omnibus_fine_print",
        "access_security": "public_concord_coffeehouse_opposite_nh_state_house"
      }
    },
    "npc_gordon_bates": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "providence_summit_annex",
        "age": 55,
        "role": "new_hampshire_governor_chief_of_staff",
        "emotional": "wary_granite_calculation -> resolute_federalist_ownership",
        "knowledge_gained": "section_914_paragraph_6c_iso_reciprocity_cuts_nh_liheap_flexibility_15_percent_without_federal_buffer",
        "social_relational": "drafted_concord_state_sovereignty_clause_uniting_six_governor_bloc"
      }
    },
    "obj_section_914_para_6c": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_prof_gert_read_from_public_congressional_archive_onto_concord_table",
        "spatial_location": "concord_coffeehouse_oak_table",
        "functional_or_digital_state": "exposes_hidden_iso_new_england_reciprocity_clause_docking_non_compliant_states_15_percent_liheap_flexibility"
      }
    },
    "loc_hartford_hearing_annex": {
      "entity_type": "location",
      "state": {
        "lighting": "bright_saturday_snowlight_across_packed_ratepayer_annex",
        "atmosphere": "live_double_trigger_collision_over_schedule_b2_rate_base_surcharge",
        "access_security": "open_public_connecticut_municipal_ratepayer_docket"
      }
    },
    "obj_nh_carveout_email": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_gordon_bates_sent_to_npc_claire_hargrove",
        "spatial_location": "ma_audit_board_steel_desk_monitor",
        "functional_or_digital_state": "concord_suspends_sunday_providence_signature_citing_appropriations_bilateral_nh_iso_exemption_offer"
      }
    },
    "loc_providence_summit_annex": {
      "entity_type": "location",
      "state": {
        "lighting": "bright_sunday_winter_sun_across_providence_granite_arches",
        "atmosphere": "taut_interstate_federalism_test_at_six_governor_summit",
        "access_security": "open_regional_public_gallery_konrad_behind_rail"
      }
    },
    "obj_six_governor_parity_cert": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "six_new_england_governors_transmitted_to_us_senate_clerk_and_geneva",
        "spatial_location": "providence_summit_oak_table_and_senate_electronic_docket",
        "functional_or_digital_state": "signed_unanimously_by_ma_vt_ct_nh_me_ri_with_concord_state_sovereignty_clause_and_dorchester_79_5_benchmark"
      }
    },
    "obj_six_university_charter": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "six_new_england_university_presidents_published_openly",
        "spatial_location": "amherst_consortium_and_washington_brussels_dockets",
        "functional_or_digital_state": "six_universities_certify_open_benchmarks_bridging_10_of_12_fellows_while_2_remain_genuinely_deferred_to_autumn_2027"
      }
    },
    "loc_dirksen_atrium": {
      "entity_type": "location",
      "state": {
        "lighting": "bright_monday_winter_sun_across_dirksen_marble_atrium",
        "atmosphere": "high_tension_senate_regular_order_showdown_48h_before_cloture",
        "access_security": "open_public_senate_atrium_konrad_six_feet_back_by_rail"
      }
    },
    "obj_s_amdt_412_filing": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "us_senate_clerk_certified_passed_60_to_40_striking_section_914",
        "spatial_location": "us_senate_chamber_clerk_desk",
        "functional_or_digital_state": "cloture_invoked_and_s_amdt_412_adopted_60_to_40_permanently_striking_section_914_and_preserving_48m_ma_liheap_grants"
      }
    },
    "obj_stowe_coldsnap_parity_audit": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_rachel_solis_and_npc_prof_gert_published_open_access_with_sha256",
        "spatial_location": "capitol_hill_kitchen_oak_and_ma_audit_portal",
        "functional_or_digital_state": "certified_stowe_january_2027_minus_18f_rural_79_3_percent_retention_paired_with_dorchester_urban_79_5_percent_zero_deferred_fees"
      }
    },
    "obj_rule_22_cloture_order": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "senate_appropriations_leadership_filed_on_floor_calendar",
        "spatial_location": "dirksen_marble_corridor_pritchard_hand",
        "functional_or_digital_state": "rule_22_cloture_acceleration_locking_final_s_amdt_412_roll_call_for_wednesday_feb_10_1000am_sharp_with_zero_second_window"
      }
    },
    "loc_dirksen_caucus_124": {
      "entity_type": "location",
      "state": {
        "lighting": "stark_wednesday_morning_glare_across_walnut_caucus_table",
        "atmosphere": "high_pressure_open_caucus_for_decisive_senate_vote_60",
        "access_security": "open_bipartisan_caucus_room_konrad_strictly_outside_glass_threshold"
      }
    },
    "npc_paula_sorenson": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "dirksen_caucus_124",
        "age": 61,
        "role": "us_senator_minnesota_senior_appropriations_member_vote_60",
        "emotional": "austere_convinced_vigilance -> unshakeable_midwestern_pride",
        "knowledge_gained": "appropriations_chair_harlan_just_filed_surprise_section_914b_safe_harbor_substitute",
        "cognitive_beliefs": "verifies_stowe_minus_18f_rural_arrears_drop_outperforms_hidden_vendor_pass_throughs",
        "social_relational": "cast_decisive_60th_senate_vote_striking_section_914_for_open_rural_and_urban_utility_audits"
      }
    },
    "obj_section_914b_substitute": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "appropriations_chair_gerald_harlan_filed_at_senate_desk",
        "spatial_location": "us_senate_floor_parliamentarian_desk",
        "functional_or_digital_state": "surprise_second_degree_floor_substitute_delaying_liheap_penalties_to_2029_where_vendors_waive_direct_consumer_late_fees_threatening_western_cosponsors"
      }
    },
    "loc_us_senate_chamber": {
      "entity_type": "location",
      "state": {
        "lighting": "bright_c_span_chamber_lights_over_mahogany_senate_desks",
        "atmosphere": "live_floor_collision_over_second_degree_substitute_before_rule_22_cloture",
        "access_security": "open_public_senate_gallery_konrad_silent_behind_spectator_rail"
      }
    },
    "npc_gerald_harlan": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "us_senate_chamber",
        "age": 67,
        "role": "us_senate_appropriations_committee_chairman",
        "emotional": "commanding_senate_baron_assurance -> stung_exposed_irritation",
        "knowledge_gained": "pritchard_entered_hartford_schedule_b2_and_vermeer_sworn_11_4_percent_transcript_onto_congressional_record"
      }
    },
    "loc_capitol_rotunda_alcove": {
      "entity_type": "location",
      "state": {
        "lighting": "bright_late_morning_sunbeams_across_capitol_limestone",
        "atmosphere": "unsentimental_washington_farewell_pivoting_toward_brussels_tiebreaker",
        "access_security": "open_capitol_alcove_konrad_six_feet_back_by_column"
      }
    },
    "obj_brussels_zero_royalty_pitch": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_thomas_vermeer_submitted_to_belgian_trade_minister_luc_de_vries",
        "spatial_location": "belgian_federal_trade_ministry_brussels",
        "functional_or_digital_state": "zero_royalty_belgian_domestic_license_offer_trading_antwerp_ghent_free_software_for_stripping_hofstetter_binding_procurement_veto_friday"
      }
    },
    "obj_belgian_api_telemetry_proof": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_rachel_solis_and_npc_nora_verified_for_brussels_council",
        "spatial_location": "capitol_hill_coffeehouse_oak_table",
        "functional_or_digital_state": "proves_vermeer_zero_royalty_belgian_license_locks_municipal_auditors_out_of_day_45_credit_scoring_apis_via_section_7_proprietary_telemetry_gate"
      }
    },
    "obj_three_city_audit_expansions": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_diane_calloway_and_npc_claire_hargrove_executed_publicly",
        "spatial_location": "ma_audit_board_steel_desk",
        "functional_or_digital_state": "worcester_springfield_and_lowell_open_civic_utility_audit_charters_formally_unfrozen_and_countersigned_into_law"
      }
    },
    "npc_luc_de_vries": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "brussels_ministerial_council_chamber",
        "age": 54,
        "role": "belgian_federal_trade_minister_council_tiebreaker",
        "emotional": "measured_flemish_caution -> decisive_sovereign_clarity",
        "knowledge_gained": "section_7_zero_royalty_license_re_identifies_belgian_household_arrears_at_87_percent_for_commercial_credit_scoring"
      }
    },
    "obj_eu_open_interface_charter": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "brussels_ministerial_council_adopted_8_to_7_into_eu_public_law",
        "spatial_location": "brussels_ministerial_council_and_geneva_register",
        "functional_or_digital_state": "2027_geneva_brussels_open_interface_charter_adopted_8_to_7_preserving_hofstetter_binding_procurement_veto_across_eu_ministries"
      }
    },
    "obj_adaptive_restructuring_filing": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_thomas_vermeer_filed_publicly_with_brussels_and_ma_audit_board",
        "spatial_location": "brussels_register_and_ma_public_portal",
        "functional_or_digital_state": "adaptive_permanently_withdraws_stability_annexes_and_consortium_confidentiality_restructuring_as_open_interface_municipal_vendor"
      }
    },
    "obj_monograph_referee_dossier": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "pc_konrad_laid_face_up_on_montpelier_cafe_table",
        "spatial_location": "montpelier_cafe_back_booth_table",
        "functional_or_digital_state": "anonymous_university_press_referee_report_citing_konrad_intact_oct_2028_censure_to_demand_removal_of_chapters_3_and_4_empirical_utility_derivations"
      }
    },
    "obj_northstar_health_filing": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_claire_hargrove_and_npc_rachel_solis_logged_on_ma_audit_docket",
        "spatial_location": "ma_audit_board_steel_desk",
        "functional_or_digital_state": "state_subsidized_massachusetts_health_plan_complaint_showing_northstar_actuarial_group_shifting_non_responding_chronic_care_patients_into_higher_copay_tiers_under_clinical_trade_secrecy"
      }
    },
    "obj_brussels_gazette_dispatch": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_prof_gert_handed_onto_route12_porch",
        "spatial_location": "route12_cabin_pine_table",
        "functional_or_digital_state": "official_geneva_brussels_2027_open_interface_charter_gazette_notice_citing_dorchester_79_5_and_stowe_79_3_while_honoring_oct_2028_zero_fee_boundary"
      }
    },
    "obj_press_excision_ultimatum": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "new_england_university_press_editor_evelyn_park_sent_to_pc_konrad",
        "spatial_location": "montpelier_reading_room_oak_table",
        "functional_or_digital_state": "fourteen_day_editorial_ultimatum_requiring_deletion_of_chapters_3_and_4_citing_oct_2028_bern_censure_or_manuscript_withdrawal"
      }
    },
    "obj_alpha_m_notation_match": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_nora_matched_side_by_side_on_montpelier_cafe_table",
        "spatial_location": "montpelier_cafe_back_booth_table",
        "functional_or_digital_state": "referee_b_critique_of_unpublished_chapter_4_page_118_uses_nonstandard_symbol_alpha_m_matching_julian_ferrara_2025_northstar_actuarial_paper"
      }
    },
    "loc_neup_cambridge": {
      "entity_type": "location",
      "state": {
        "lighting": "cool_march_morning_light_over_cambridge_brick_and_mahogany",
        "atmosphere": "taut_editorial_clash_over_double_blind_peer_review_and_bern_censure",
        "access_security": "private_university_press_editorial_suite"
      }
    },
    "npc_evelyn_park": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "harvard_bookshop_cafe",
        "age": 52,
        "role": "senior_acquisitions_editor_new_england_university_press",
        "emotional": "razor_6_to_6_deadlock_focus -> austere_fulfilled_editorial_pride",
        "knowledge_gained": "neup_editorial_board_deadlocked_6_to_6_with_chair_kowalczyk_holding_deciding_7th_vote",
        "cognitive_beliefs": "suspects_undisclosed_commercial_coordination_behind_referee_b_and_medical_policy_board_emails",
        "social_relational": "bylaw_7_conflict_mandate_fulfilled_by_7_to_6_board_decree"
      }
    },
    "loc_ma_doi_conference": {
      "entity_type": "location",
      "state": {
        "lighting": "flat_overcast_boston_rainlight_over_state_laminate_tables",
        "atmosphere": "blunt_statutory_smackdown_and_actuarial_solvency_clash",
        "access_security": "open_regulatory_conference_konrad_strictly_behind_public_observer_bench"
      }
    },
    "npc_martha_delgado": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ma_doi_hearing_room",
        "age": 56,
        "role": "chief_rate_and_market_conduct_examiner_ma_division_of_insurance",
        "emotional": "flinty_electric_resolve -> seasoned_calm_victory_vigilance",
        "knowledge_gained": "governors_budget_counsel_froze_merrimack_pool_expansion_for_48_hours_pending_takahashi_erisa_review",
        "cognitive_beliefs": "confirms_northstar_6_8_percent_tier_variance_exceeds_section_6b_threshold_and_requires_aggregate_migration_audit"
      }
    },
    "npc_julian_ferrara": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ma_doi_hearing_room",
        "age": 46,
        "role": "chief_actuary_and_cofounder_northstar_actuarial_group_fsa",
        "emotional": "austere_unarmed_scholarly_respect -> dry_unsentimental_pragmatic_candor",
        "knowledge_gained": "konrad_signed_section_4_4_qualification_and_offered_full_published_appendix_space_for_ferrara_signed_dissent",
        "cognitive_beliefs": "genuinely_believes_non_response_tier_cross_subsidies_prevent_a_14_percent_public_premium_collapse",
        "social_relational": "announces_northstar_5_to_2_board_pivot_to_lawful_open_denominator_compliance_and_federal_dismissal_with_prejudice"
      }
    },
    "obj_northstar_solvency_forecast": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_julian_ferrara_placed_on_doi_conference_table",
        "spatial_location": "ma_doi_conference_table",
        "functional_or_digital_state": "certified_northstar_actuarial_memo_projecting_62m_annual_health_connector_er_savings_and_warning_of_14_percent_premium_hike_if_adherence_tiers_are_blocked"
      }
    },
    "loc_harvard_bookshop_cafe": {
      "entity_type": "location",
      "state": {
        "lighting": "crisp_thursday_morning_sun_over_recorded_pre_board_inquiry",
        "atmosphere": "austere_scholarly_crucible_deciding_neup_seventh_vote",
        "access_security": "public_cambridge_bookshop_cafe_strictly_off_record"
      }
    },
    "obj_six_univ_variance_preprint": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_nora_published_onto_six_university_open_ledger",
        "spatial_location": "cambridge_guesthouse_parlor_table_and_public_ledger",
        "functional_or_digital_state": "published_6am_zero_confidential_quote_replication_appendix_flagging_alpha_m_commercial_health_actuarial_macro"
      }
    },
    "obj_northstar_doi_harassment_letter": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "northstar_outside_counsel_copied_to_martha_delgado_and_claire_hargrove",
        "spatial_location": "ma_audit_board_steel_desk",
        "functional_or_digital_state": "formal_letter_to_doi_accusing_claire_audit_board_and_nora_preprint_of_coordinated_harassment_with_censured_author"
      }
    },
    "obj_health_connector_29m_table": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_rachel_solis_compiled_from_public_ma_health_connector_filings",
        "spatial_location": "ma_audit_board_steel_desk",
        "functional_or_digital_state": "zero_pii_public_aggregate_audit_proving_ferrara_62m_claim_uses_2024_salaried_employer_cohort_while_subsidized_copay_collections_jumped_29_4m_in_six_months"
      }
    },
    "obj_ch176j_section_6b_citation": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_prof_gert_transmitted_verbatim_from_montpelier_public_archive",
        "spatial_location": "bpl_civic_annex_oak_table",
        "functional_or_digital_state": "ma_general_laws_ch_176j_section_6b_mandating_aggregate_zero_pii_tier_migration_denominator_filing_whenever_out_of_pocket_variance_exceeds_2_5_percent"
      }
    },
    "loc_ma_doi_hearing_room": {
      "entity_type": "location",
      "state": {
        "lighting": "bright_thursday_march_glare_across_doi_oak_bench",
        "atmosphere": "crisp_statutory_pivot_activating_chapter_176j_section_6b",
        "access_security": "open_division_of_insurance_hearing_konrad_strictly_behind_public_rail"
      }
    },
    "loc_back_bay_coffeehouse": {
      "entity_type": "location",
      "state": {
        "lighting": "flat_late_afternoon_back_bay_light_over_walnut_booths",
        "atmosphere": "brutally_honest_utilitarian_clash_over_health_pool_cross_subsidies",
        "access_security": "public_coffeehouse_konrad_two_chairs_back_honoring_oct_2028"
      }
    },
    "obj_northstar_board_conflict_and_threat": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_evelyn_park_assembled_under_bylaw_7_and_served_by_northstar_counsel",
        "spatial_location": "neup_cambridge_editorial_desk",
        "functional_or_digital_state": "proves_two_medical_policy_editors_sit_on_northstar_paid_advisory_council_chaired_by_ferrara_plus_northstar_prelitigation_demand_for_monday_5pm_manuscript_rejection"
      }
    },
    "obj_shift_work_refill_audit": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_rachel_solis_and_npc_nora_compiled_from_public_ma_labor_and_health_connector_tables",
        "spatial_location": "cambridge_guesthouse_parlor_oak_table",
        "functional_or_digital_state": "zero_pii_public_proof_that_evening_shift_adults_25_to_64_bumped_to_65_copays_dropped_refills_22_percent_raising_q4_er_visits_while_worcester_lowell_voluntary_reminders_held_81_2_percent"
      }
    },
    "obj_doi_page_118_transcript": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "ma_doi_certified_stenographer_and_npc_claire_hargrove",
        "spatial_location": "ma_doi_hearing_room_verbatim_record",
        "functional_or_digital_state": "certified_state_transcript_recording_ferrara_citing_unpublished_chapter_4_page_118_proving_double_blind_confidentiality_breach"
      }
    },
    "obj_march_19_board_vote_notice": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_evelyn_park_entered_into_neup_board_docket",
        "spatial_location": "neup_cambridge_mahogany_table",
        "functional_or_digital_state": "northstar_monday_5pm_ultimatum_rejected_two_northstar_editors_resigned_full_editorial_board_open_review_vote_locked_for_friday_march_19"
      }
    },
    "obj_northstar_erisa_injunction_and_rate_warning": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "northstar_actuarial_group_and_three_ma_hospital_networks_filed_suffolk_bls",
        "spatial_location": "suffolk_business_litigation_session_and_beacon_hill_wire",
        "functional_or_digital_state": "emergency_federal_erisa_preemption_injunction_freezing_delgado_section_6b_audit_until_tuesday_march_16_plus_joint_3_hospital_11_8_percent_midyear_rate_hike_warning"
      }
    },
    "loc_ma_audit_board": {
      "entity_type": "location",
      "state": {
        "lighting": "late_thursday_march_sunlight_across_state_street_steel_desks",
        "atmosphere": "stabilization_pool_breakthrough_and_cms_1332_revelation"
      }
    },
    "obj_northstar_erisa_injunction": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "northstar_actuarial_counsel_served_onto_npc_martha_delgado",
        "spatial_location": "ma_audit_board_steel_desk",
        "functional_or_digital_state": "suffolk_bls_emergency_erisa_preemption_motion_set_tuesday_march_16_930am_bundled_with_three_hospital_11_8_percent_rate_notice"
      }
    },
    "obj_kowalczyk_deferral_memo": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_bernard_kowalczyk_circulated_to_neup_board_shared_by_npc_evelyn_park",
        "spatial_location": "harvard_bookshop_cafe_oak_table",
        "functional_or_digital_state": "four_page_chair_memorandum_proposing_12_month_publication_deferral_pending_oct_2028_bern_censure_expiration"
      }
    },
    "loc_cambridge_guesthouse_parlor": {
      "entity_type": "location",
      "state": {
        "lighting": "warm_amber_evening_lamp_against_dark_march_panes",
        "atmosphere": "still_unvarnished_eve_of_march_29_reckoning"
      }
    },
    "obj_baystate_stop_loss_filing": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_prof_gert_pulled_from_public_mha_and_cms_archives",
        "spatial_location": "cambridge_guesthouse_parlor_oak_table",
        "functional_or_digital_state": "proves_baystate_lost_19_2m_in_uncompensated_er_care_and_carries_34m_stop_loss_credit_corridor_underwritten_by_northstar_parent"
      }
    },
    "loc_springfield_public_library": {
      "entity_type": "location",
      "state": {
        "lighting": "pale_sunday_march_sun_over_springfield_oak_tables",
        "atmosphere": "blunt_safety_net_hospital_confrontation_on_neutral_municipal_ground"
      }
    },
    "npc_victor_castellano": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "springfield_public_library",
        "age": 59,
        "role": "baystate_regional_health_network_ceo",
        "emotional": "urgent_cornered_stewardship -> fierce_vindicated_resolve",
        "knowledge_gained": "ma_ch176j_stabilization_pool_signed_and_second_hospital_network_quietly_reaching_out",
        "social_relational": "broke_ranks_with_northstar_three_hospital_cartel_joining_delgado_open_docket"
      }
    },
    "loc_worcester_municipal_annex": {
      "entity_type": "location",
      "state": {
        "lighting": "crisp_monday_morning_sun_across_worcester_municipal_oak",
        "atmosphere": "taut_pre_erisa_hospital_cartel_showdown"
      }
    },
    "loc_cambridge_public_library": {
      "entity_type": "location",
      "state": {
        "lighting": "silver_april_rainlight_across_cambridge_oak",
        "atmosphere": "raw_non_cartoonish_transatlantic_clash_over_zurich_2024_rosters"
      }
    },
    "obj_suffolk_bls_opposition_brief": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_claire_hargrove_and_ma_doi_counsel",
        "spatial_location": "cambridge_public_library_oak_table",
        "functional_or_digital_state": "completed_erisa_opposition_brief_pairing_rutledge_v_pcma_section_6b_and_baystate_er_affidavit"
      }
    },
    "loc_suffolk_bls_courtroom": {
      "entity_type": "location",
      "state": {
        "lighting": "crisp_tuesday_morning_sun_across_suffolk_bls_walnut",
        "atmosphere": "high_stakes_erisa_preemption_and_hospital_cartel_showdown"
      }
    },
    "npc_raymond_cho": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "suffolk_bls_courtroom",
        "age": 58,
        "role": "suffolk_superior_court_bls_judge",
        "emotional": "austere_judicial_skepticism -> razor_statutory_command"
      }
    },
    "obj_cho_bls_erisa_denial": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_raymond_cho_entered_onto_suffolk_bls_record",
        "spatial_location": "suffolk_bls_courtroom_clerk_desk",
        "functional_or_digital_state": "denies_northstar_erisa_injunction_under_rutledge_v_pcma_upholds_delgado_may_1_freeze_and_stalls_remaining_two_hospital_rate_filing"
      }
    },
    "obj_federal_erisa_removal_and_cms_1332": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "northstar_federal_counsel_served_onto_npc_martha_delgado",
        "spatial_location": "pemberton_square_marble_corridor",
        "functional_or_digital_state": "emergency_us_district_court_boston_erisa_section_514_removal_hearing_monday_march_29_plus_cms_federal_1332_innovation_waiver_petition"
      }
    },
    "obj_baystate_14day_credit_review": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "northstar_holdings_served_onto_npc_victor_castellano",
        "spatial_location": "springfield_baystate_ceo_desk_read_live_over_speaker",
        "functional_or_digital_state": "formal_14_day_stop_loss_credit_review_notice_threatening_baystate_34m_reinsurance_corridor_by_march_31"
      }
    },
    "npc_bernard_kowalczyk": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "harvard_bookshop_cafe",
        "age": 64,
        "role": "neup_editorial_board_chair_medical_ethics_historian",
        "emotional": "austere_principled_resolve -> sharp_electrified_scholarly_gravity",
        "social_relational": "abandoned_12_month_deferral_to_champion_open_named_peer_review_forum",
        "knowledge_gained": "ferrara_waived_anonymity_and_filed_40_page_signed_mathematical_rebuttal_for_march_29_forum"
      }
    },
    "obj_ch176j_reinsurance_stabilization_pool": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_martha_delgado_and_governors_budget_counsel_transmitted_to_npc_victor_castellano",
        "spatial_location": "ma_audit_board_steel_desk",
        "functional_or_digital_state": "counter_signed_chapter_176j_state_reinsurance_stabilization_pool_covering_baystate_34m_safety_net_corridor_with_zero_vendor_kickbacks"
      }
    },
    "obj_cms_1332_appendix_c_catch": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_prof_gert_extracted_from_public_federal_register",
        "spatial_location": "montpelier_reading_room_transmitted_to_ma_doi",
        "functional_or_digital_state": "proves_northstar_federal_cms_1332_waiver_recycled_disproved_2024_salaried_cohort_omitting_baystate_er_surge"
      }
    },
    "loc_neup_assembly_chamber": {
      "entity_type": "location",
      "state": {
        "lighting": "crisp_friday_march_sunlight_across_neup_mahogany_horseshoe",
        "atmosphere": "contested_full_editorial_board_open_review_showdown"
      }
    },
    "npc_patricia_brennan": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "neup_assembly_chamber",
        "age": 61,
        "role": "neup_editorial_board_law_and_bioethics_skeptic",
        "emotional": "sharp_institutional_rebuke -> unsparing_scholarly_test_of_konrad",
        "knowledge_gained": "ferrara_five_state_sample_truncated_61000_shift_workers_while_konrad_section_4_3_bound_replicated_at_0_838_percent"
      }
    },
    "obj_neup_7_to_6_open_forum_mandate": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_bernard_kowalczyk_and_npc_evelyn_park_entered_into_neup_record",
        "spatial_location": "neup_assembly_chamber_chair_blotter",
        "functional_or_digital_state": "passed_7_to_6_mandating_unredacted_publication_of_chapters_3_and_4_via_10_day_open_named_peer_review_forum_closing_march_29"
      }
    },
    "obj_ferrara_named_rebuttal_40pp": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_julian_ferrara_served_to_neup_editorial_board",
        "spatial_location": "neup_assembly_chamber_chair_blotter",
        "functional_or_digital_state": "audited_showing_synthetic_page_22_symmetry_flaw_paired_with_genuine_page_31_edge_case_critique_of_chapter_4_3"
      }
    },
    "obj_cms_deficiency_notice": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "cms_federal_waiver_desk_served_onto_northstar_and_massachusetts_ag",
        "spatial_location": "federal_register_and_state_street_docket",
        "functional_or_digital_state": "72_hour_completeness_deficiency_notice_requiring_northstar_to_cure_recycled_2024_salaried_baseline_by_tuesday_march_23"
      }
    },
    "npc_samuel_osei": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "neup_reading_annex",
        "age": 57,
        "role": "mit_independent_open_forum_lead_verifier",
        "emotional": "sharpened_empirical_engagement -> austere_provisional_approval",
        "social_relational": "seated_by_kowalczyk_to_adjudicate_neup_10_day_open_forum_strictly_on_math",
        "knowledge_gained": "section_4_3_empirical_tail_covariance_bounded_cleanly_at_0_84_percent"
      }
    },
    "loc_cambridge_guesthouse_room": {
      "entity_type": "location",
      "state": {
        "lighting": "golden_amber_lamp_against_clear_march_starlight",
        "atmosphere": "deep_celebratory_consensual_adult_closeness_after_stowe_submission_and_osei_verdict"
      }
    },
    "obj_merrimack_hardship_demand": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "northstar_holdings_delivered_to_npc_gregory_novak",
        "spatial_location": "merrimack_valley_executive_office_lowell",
        "functional_or_digital_state": "threatens_28m_stop_loss_corridor_unless_novak_signs_federal_erisa_hardship_affidavit_by_thursday"
      }
    },
    "loc_lowell_public_library": {
      "entity_type": "location",
      "state": {
        "lighting": "late_tuesday_dusk_rain_under_warm_library_pendants",
        "atmosphere": "irreversible_second_hospital_crucible_over_28m_stop_loss_line",
        "access_security": "municipal_public_library_wholly_outside_alder_ridge_and_statehouse_press"
      }
    },
    "npc_gregory_novak": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "lowell_public_library",
        "age": 56,
        "role": "merrimack_valley_health_network_ceo",
        "emotional": "raw_cornered_fiduciary_fury -> grim_steady_trial_resolve",
        "social_relational": "second_massachusetts_hospital_ceo_squeezed_by_28m_northstar_holdings_stop_loss_line",
        "knowledge_gained": "merrimack_valley_q4_adult_er_admissions_jumped_13_1_percent_under_northstar_65_dollar_copay_tier"
      }
    },
    "obj_northstar_amended_cms_and_pool_erisa_motion": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "steven_alcott_and_npc_julian_ferrara_filed_in_us_district_court_and_cms",
        "spatial_location": "ma_audit_board_steel_desk",
        "functional_or_digital_state": "amended_cms_1332_supplement_plus_supplemental_erisa_motion_challenging_ch176j_stabilization_pool_triggering_48h_beacon_hill_expansion_hold"
      }
    },
    "obj_section_4_3_bounded_erratum": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "pc_konrad_signed_unpaid_author_erratum_submitted_to_npc_samuel_osei",
        "spatial_location": "neup_assembly_chamber_verifier_blotter",
        "functional_or_digital_state": "replaces_zero_correlation_idealization_with_0_84_percent_empirical_tail_bound_verified_across_ma_25_to_64_pools"
      }
    },
    "npc_catherine_walsh": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ma_audit_board",
        "age": 48,
        "role": "massachusetts_assistant_attorney_general_federal_health_litigation",
        "emotional": "focused_urgency -> razor_litigator_clarity",
        "social_relational": "leading_commonwealth_federal_erisa_defense_before_judge_takahashi",
        "knowledge_gained": "alcott_cms_hold_letter_is_non_binding_regional_staff_inquiry_triggered_by_northstar_own_equation_4"
      }
    },
    "obj_commonwealth_metro_erisa_affidavit": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "steven_alcott_filed_in_us_district_court_boston",
        "spatial_location": "ma_audit_board_steel_desk",
        "functional_or_digital_state": "third_hospital_sworn_erisa_affidavit_backed_by_9m_holdings_guarantee_challenging_ch176j_pool_as_unlawful_benefit_coercion"
      }
    },
    "obj_miriam_stowe_submission_receipt": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_miriam_stamped_alder_ridge_registrar_receipt_9am_march_26",
        "spatial_location": "miriam_leather_satchel_neup_reading_annex",
        "functional_or_digital_state": "final_bound_stowe_dissertation_submitted_cleanly_while_konrad_honored_permanent_campus_ban"
      }
    },
    "obj_osei_truncation_audit": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_samuel_osei_entered_onto_recorded_neup_open_forum_minutes",
        "spatial_location": "neup_reading_annex_verifier_blotter",
        "functional_or_digital_state": "certifies_section_4_3_0_838_percent_bound_and_exposes_61000_adult_two_quarter_truncation_bias_in_ferrara_five_state_sample"
      }
    },
    "obj_neutral_access_ch176j_rule": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_martha_delgado_and_governors_budget_counsel_signed_friday_evening",
        "spatial_location": "cambridge_guesthouse_parlor_oak_table",
        "functional_or_digital_state": "vendor_neutral_ch176j_stabilization_rule_shielding_both_baystate_34m_and_merrimack_28m_on_objective_er_loss_thresholds"
      }
    },
    "obj_northstar_motion_to_strike_and_novak_6pm_clock": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "steven_alcott_and_northstar_holdings_served_saturday_730am",
        "spatial_location": "us_district_court_pacer_and_merrimack_valley_cfo_inbox",
        "functional_or_digital_state": "emergency_motion_to_strike_osei_audit_plus_holdings_accelerating_merrimack_28m_stop_loss_review_to_monday_march_29_6pm"
      }
    },
    "loc_boston_public_library_annex": {
      "entity_type": "location",
      "state": {
        "lighting": "bright_sunday_afternoon_march_sun_across_green_bankers_lamps",
        "atmosphere": "high_voltage_eve_of_monday_twin_front_war_council"
      }
    },
    "loc_moakley_federal_courtroom": {
      "entity_type": "location",
      "state": {
        "lighting": "blinding_march_29_boston_harbor_sunlight_across_federal_oak",
        "atmosphere": "razor_high_iq_federal_erisa_opening_salvo",
        "access_security": "public_us_district_court_gallery_strictly_outside_tobias_first_circuit_firewall"
      }
    },
    "npc_robert_takahashi": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "moakley_federal_courtroom",
        "age": 62,
        "role": "us_district_judge_district_of_massachusetts",
        "emotional": "iron_415pm_standing_recess_ultimatum -> decisive_appeal_proof_bench_finality",
        "knowledge_gained": "alcott_cms_letter_is_non_binding_and_ferrara_staked_untruncated_reconciliation_on_osei_2pm_neup_audit"
      }
    },
    "npc_steven_alcott": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "moakley_federal_courtroom",
        "age": 53,
        "role": "northstar_federal_erisa_appellate_counsel",
        "emotional": "crisp_appellate_aggression -> taut_pressed_defense"
      }
    },
    "loc_moakley_federal_corridor": {
      "entity_type": "location",
      "state": {
        "lighting": "blinding_march_29_noon_sun_off_boston_harbor_glass",
        "atmosphere": "razor_sharp_season_4_finale_five_hour_gauntlet_cliffhanger"
      }
    },
    "obj_emergency_cms_passthrough_letter": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "steven_alcott_and_npc_julian_ferrara_lodging_ahead_of_130pm_reconvene",
        "spatial_location": "moakley_federal_courthouse_clerks_desk",
        "functional_or_digital_state": "emergency_washington_cms_subsidy_pass_through_hold_threat_seeking_to_stall_takahashi_past_6pm_novak_credit_axe"
      }
    },
    "obj_ferrara_final_12pp_counter_appendix": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_julian_ferrara_couriered_to_npc_samuel_osei_at_neup_cambridge",
        "spatial_location": "neup_assembly_chamber_verifier_blotter",
        "functional_or_digital_state": "pages_1_to_8_falsified_on_raw_untruncated_five_state_data_13_8_percent_er_surge_while_pages_9_to_11_multi_comorbidity_74_6_percent_replicated_valid"
      }
    },
    "loc_neup_anteroom": {
      "entity_type": "location",
      "state": {
        "lighting": "bright_monday_march_glare_across_cambridge_oak",
        "atmosphere": "taut_cross_river_coordination_before_twin_130pm_and_2pm_clocks"
      }
    },
    "loc_moakley_courtroom_12": {
      "entity_type": "location",
      "state": {
        "lighting": "late_afternoon_harbor_gold_across_federal_bench",
        "atmosphere": "decisive_same_day_federal_bench_denial_ahead_of_6pm_clock"
      }
    },
    "obj_cms_pass_through_hold_letter": {
      "entity_type": "object",
      "state": {
        "functional_or_digital_state": "exposed_on_federal_record_as_non_binding_acting_regional_staff_inquiry_triggered_solely_by_northstar_own_equation_4"
      }
    },
    "obj_konrad_section_4_4_qualification": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "pc_konrad_signed_and_entered_onto_neup_permanent_ledger",
        "spatial_location": "neup_assembly_chamber_mahogany_blotter",
        "functional_or_digital_state": "signed_section_4_4_multi_comorbidity_74_6_percent_bandwidth_qualification_paired_with_0_838_section_4_3_erratum_and_open_consent_to_print_ferrara_signed_dissent"
      }
    },
    "obj_osei_mit_untruncated_certificate": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_samuel_osei_signed_and_transmitted_to_neup_and_public_docket",
        "spatial_location": "neup_assembly_chamber_and_public_archive",
        "functional_or_digital_state": "binding_mit_verification_certifying_page_22_falsified_13_8_percent_untruncated_er_surge_while_clearing_chapters_3_and_4_with_signed_0_838_and_74_6_errata_plus_ferrara_dissent"
      }
    },
    "obj_takahashi_bench_order": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "us_district_court_boston_docket_entered_424pm",
        "spatial_location": "moakley_courtroom_12_clerk_register",
        "functional_or_digital_state": "denies_erisa_injunction_under_rutledge_denies_stay_pending_appeal_upholds_neutral_access_176j_pool_and_refers_cms_appendix_c_to_hhs"
      }
    },
    "obj_neup_print_lock_galley": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "neup_cambridge_and_pc_konrad_author_proof_copy",
        "spatial_location": "neup_assembly_chamber_mahogany_table",
        "functional_or_digital_state": "locked_unredacted_open_review_print_containing_chapters_1_to_4_signed_0_838_and_74_6_errata_osei_certificate_and_ferrara_published_dissent_with_100_percent_pre_oct_2028_royalties_escrowed"
      }
    },
    "grp_northstar_actuarial": {
      "entity_type": "group_or_faction",
      "state": {
        "external_stance": "withdrawing_ma_subsidized_non_response_surcharge_filing_open_section_6b_denominators_and_dismissing_federal_erisa_suit_with_prejudice_while_retaining_lawful_commercial_contracts"
      }
    },
    "obj_ma_176j_final_reconciliation": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "ma_division_of_insurance_public_docket_certified_mar_31",
        "spatial_location": "causeway_street_doi_hearing_room_register",
        "functional_or_digital_state": "certified_may_1_rate_review_with_northstar_subsidized_surcharge_withdrawn_open_zero_pii_denominators_filed_and_baystate_plus_merrimack_shielded"
      }
    },
    "obj_federal_dismissal_with_prejudice": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "ma_attorney_general_and_us_district_court_boston_permanent_record",
        "spatial_location": "ma_audit_board_steel_desk",
        "functional_or_digital_state": "stamped_stipulation_of_dismissal_with_prejudice_permanently_barring_first_circuit_appeal_and_clearing_judicial_conflict_horizon"
      }
    },
    "obj_neup_published_monograph": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "first_printed_hardcover_copy_on_montpelier_oak_table",
        "functional_or_digital_state": "published_unredacted_printing_both_konrad_errata_and_ferrara_6_page_dissent_with_100pct_pre_oct_2028_royalties_escrowed"
      }
    },
    "npc_simone_deschamps": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "geneva_university_seminar_office",
        "age": 52,
        "role": "basel_geneva_civic_anthropology_chair_convenor",
        "emotional": "warm_candid_european_collegiality"
      }
    },
    "npc_christoph_baumann": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "cambridge_public_library",
        "age": 54,
        "role": "restructured_zurich_behavioral_economics_chair",
        "emotional": "grave_academic_restraint -> sharp_stung_fiduciary_anger"
      }
    },
    "npc_meredith_osullivan": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "bpl_civic_annex",
        "age": 49,
        "role": "nhaa_general_counsel_preemption_strategist",
        "emotional": "razor_tactical_confidence -> cold_calculating_escalation",
        "knowledge_gained": "ferrara_filed_public_doi_objection_and_bellamy_committed_six_states_to_naic_model_floor"
      }
    },
    "npc_harold_bellamy": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "bpl_civic_annex",
        "age": 57,
        "role": "pennsylvania_insurance_commissioner_naic_working_group_chair",
        "emotional": "pragmatic_respect -> guarded_regulatory_alarm"
      }
    },
    "obj_helvetia_rhein_provenance_audit": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_nora_and_prof_gert_verified_six_university_open_packet",
        "spatial_location": "cambridge_guesthouse_parlor_oak_table",
        "functional_or_digital_state": "isolates_six_clean_2024_zurich_clients_while_identifying_client_seven_helvetia_rhein_consumer_credit_running_k_0_138_live_in_april_2027"
      }
    },
    "npc_claudia_steiner": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "bern_2028_censure_commission_chamber_video_bridge",
        "age": 59,
        "role": "bern_2028_censure_review_commission_chair",
        "emotional": "glacial_statutory_impartiality -> sharp_federal_accountability"
      }
    },
    "obj_ferrara_doi_objection_letter": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "entered_onto_naic_six_state_working_group_public_docket",
        "spatial_location": "bpl_civic_annex_oak_table",
        "functional_or_digital_state": "ferrara_public_objection_refuting_nhaa_cropped_citation_of_his_neup_6_page_dissent"
      }
    },
    "obj_bafin_public_dispute_audit": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "entered_onto_bern_commission_docket_2028_09",
        "spatial_location": "montpelier_reading_room_oak_table",
        "functional_or_digital_state": "wholly_public_german_bafin_2026_2027_aggregate_installment_dispute_tables_confirming_helvetia_rhein_13_8pct_cliff_outside_swiss_banking_secrecy"
      }
    },
    "npc_beatrice_oconnor": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "alder_ridge_second_floor_seminar_room",
        "age": 58,
        "role": "alder_ridge_anthropology_defense_chair",
        "emotional": "crisply_formal_warmth -> profound_academic_pride"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_miriam": {
      "knows": [
        "Her doctorate is signed and sealed with unanimous highest distinction",
        "Her Tuesday May 18 noon fellowship choice sits dead center between Harrisburg Monday and Congress/Bern Wednesday-Thursday",
        "Konrad puts zero weight on her pen"
      ],
      "falsely_believes": [
        "She will know cleanly by Monday evening which city feels truest"
      ],
      "hides": [
        "Bright exhilaration knowing whichever door she chooses Tuesday, she walks through it wholly free"
      ],
      "must_not_know": [
        "What exact offer or concession Dr. Christoph Baumann's Zurich rectorate will bring to Bern May 21"
      ],
      "nested_tom": [
        "Miriam knows Konrad is ready to honor whichever city she signs without a trace of resentment"
      ]
    },
    "npc_prof_gert": {
      "knows": [
        "Every permanent scar remains honored without fairy tales",
        "Tobias is lawfully back on Sunday porch errands with Judge Morales's written clearance",
        "Both Season 5 horizons wait for Monday"
      ],
      "falsely_believes": [
        "He has earned a quiet spring semester teaching off-campus seminars"
      ],
      "hides": [
        "Deep, radiant grandfatherly pride in all four of them"
      ],
      "must_not_know": [
        "How vital Montpelier's public archive will become once more in Season 5's Bern 2028 finale"
      ],
      "nested_tom": [
        "Gert knows Konrad and Miriam will walk into Season 5 cleaner and steadier than anyone on Alder Ridge ever imagined"
      ]
    },
    "npc_nora": {
      "knows": [
        "Zurich's outside counsel served a Swiss preservation notice on her Six-University Provost",
        "Prof. Gert found Germany's public BaFin aggregate installment-dispute bulletins"
      ],
      "falsely_believes": [
        "Claire wants to subordinate European open econometrics to Boston PR"
      ],
      "hides": [
        "Real stress seeing a formal Swiss legal notice hit her brand-new Six-University Provost's desk"
      ],
      "must_not_know": [
        "That Helvetia-Rhein is about to invoke German-Swiss Banking Secrecy in Frankfurt and Zurich"
      ],
      "nested_tom": [
        "Nora knows Miriam cut cleanly through both egos without taking sides"
      ]
    },
    "npc_tobias": {
      "knows": [
        "Judge Morales cleared ordinary social friendship in writing after Northstar's federal dismissal with prejudice permanently barred any First Circuit appeal",
        "Miriam defends Stowe May 14 and holds two NDA-free fellowships",
        "Konrad and Nora locked unredacted NEUP print with Ferrara's signed dissent"
      ],
      "falsely_believes": [
        "Today's 2:30 PM coffee across from Briggs will just be an easy celebratory catch-up"
      ],
      "hides": [
        "Genuine deep warmth finally sitting beside his four closest friends again without a single ethical cloud"
      ],
      "must_not_know": [
        "What Bern's 2028 Censure-Review Commission wrote inside Konrad's unopened Swiss dispatch"
      ],
      "nested_tom": [
        "Tobias knows Konrad would never once ask Miriam to shrink her Basel/Geneva invitation for his calendar"
      ]
    },
    "npc_helene_keller": {
      "knows": [
        "Bern's 90-day restitution audit stands formally closed in public daylight and Basel's independent integrity is restored"
      ],
      "falsely_believes": [
        "Her transatlantic collaboration with this cohort is now finished until 2028"
      ],
      "hides": [
        "Deep quiet gratitude beside Dr. Brunner that Basel chose daylight over backroom settlements"
      ],
      "must_not_know": [
        "That Dr. Sabine Hofstetter in Geneva is about to dial Basel next Tuesday"
      ],
      "nested_tom": [
        "Keller believes retired Dr. Brunner has never sounded happier than hearing Paragraph Three read aloud in Cambridge"
      ]
    },
    "npc_martin_lindqvist": {
      "knows": [
        "AARC dismissed his referral with prejudice, reinstated Miriam's grant, and archived Brunner's export-freeze testimony alongside Nora's Boston relay headers"
      ],
      "falsely_believes": [
        "His Zurich counsel can still contain Bern's export freeze to a civil fine on Monday"
      ],
      "hides": [
        "Hollow cold fury walking down the granite steps alone in freezing sleet"
      ],
      "must_not_know": [
        "That Dr. Lukas Meier is already preparing to suspend his Zurich advisory license at 9:00 AM CET Sunday"
      ],
      "nested_tom": [
        "Lindqvist believes Walter Penn will already be drafting a blame-shifting memo before Lindqvist reaches Burlington Airport"
      ]
    },
    "npc_walter_penn": {
      "knows": [
        "Bylaw 14 failed 4-5 and Okafor formally referred him to the Board Governance Committee",
        "His oversight over Alder Ridge is permanently revoked"
      ],
      "falsely_believes": [
        "He can negotiate a quiet severance before the Governance Committee votes next week"
      ],
      "hides": [
        "Cold bitterness realizing Martin Lindqvist's 2:40 AM Boston email just cost him a twenty-year career"
      ],
      "must_not_know": [
        "That Margaret Hollis already intends to accept his early-retirement resignation by Tuesday afternoon"
      ],
      "nested_tom": [
        "Penn believes Arthur Caldwell blames him entirely for unsealing 2019"
      ]
    },
    "npc_hannah_okafor": {
      "knows": [
        "Bylaw 14 failed 4-5 with Caldwell recused",
        "Section 9 receivership is permanently terminated and Walter Penn is referred to Governance",
        "Her impartial mandate is formally completed on the record"
      ],
      "falsely_believes": [
        "Her remaining role at noon is merely that of a quiet observer"
      ],
      "hides": [
        "Deep rare satisfaction leaving an institution cleaner than she found it"
      ],
      "must_not_know": [
        "That Dr. Brunner is about to reveal Lindqvist's American commercial Page 17 derivatives live at noon"
      ],
      "nested_tom": [
        "Okafor believes Walter Penn knows his tenure as university counsel ended five minutes ago"
      ]
    },
    "npc_arthur_caldwell": {
      "knows": [
        "His nephew's 2019 forged consent sheets are now entered permanently onto the open trustee record",
        "Margaret Hollis mandatorily recused him from Bylaw 14"
      ],
      "falsely_believes": [
        "Walter Penn can still salvage his seat on the Audit Committee after today"
      ],
      "hides": [
        "Cold mortification seeing eight fellow trustees stare at his hands"
      ],
      "must_not_know": [
        "That his fellow trustees are already privately deciding he must resign from the Audit Committee by next week"
      ],
      "nested_tom": [
        "Caldwell believes Walter Penn knowingly walked him into Exhibit Nine without warning him"
      ]
    },
    "npc_arthur_delaney": {
      "knows": [
        "Line Two is holding from Switzerland and Miriam is stepping into the witness chair"
      ],
      "falsely_believes": [
        "Miriam cannot explain away an undisclosed October 15 conditioning cue documented in her own ink"
      ],
      "hides": [
        "Genuine curiosity over why Dr. Hannah Okafor chose to remain seated quietly by the console"
      ],
      "must_not_know": [
        "That Beat 18's primary co-funding addendum already sits inside Basel's live transmission packet"
      ],
      "nested_tom": [
        "Delaney believes Lindqvist's Zurich credentials are still unassailable inside American anthropology"
      ]
    },
    "npc_heinrich_brunner": {
      "knows": [
        "Konrad's uncropped paragraph three explicitly rejected Lindqvist's two-step pause as coercive and logged Zurich's 11-minute outgoing clock drift",
        "His notarized Basel pouch flies overnight to Boston tonight"
      ],
      "falsely_believes": [
        "Konrad may still feel bitter about paying two full years of Bern censure despite being innocent of Page 17"
      ],
      "hides": [
        "Deep quiet fatherly pride hearing Konrad neither beg nor ask to shorten October 2028 by one single day"
      ],
      "must_not_know": [
        "That Elliot Marcus just subpoenaed Miriam Hale to testify live at 11:00 AM tomorrow"
      ],
      "nested_tom": [
        "Brunner believes Dr. Annika Vogel will recognize the unmistakable integrity of a man who flagged Zurich's clock drift in September 2024"
      ]
    },
    "npc_claire_hargrove": {
      "knows": [
        "May 1 zero-surcharge Health Connector rates launched cleanly across 380,000 adults",
        "O'Sullivan's NY consultancy claimed a 6.4% MA small-group reserve deficit",
        "TX and IL trade councils challenged Bellamy's NAIC Working Group charter"
      ],
      "falsely_believes": [
        "Nora's Helvetia-Rhein upload might look like reckless activist spillover before Boston rebuts the 6.4% report"
      ],
      "hides": [
        "Bone-deep exhaustion carrying both utility expansion and a national preemption fight on a state salary"
      ],
      "must_not_know": [
        "Yet that the 6.4% deficit comes solely from one private-equity hospital group's out-of-network billing spike"
      ],
      "nested_tom": [
        "Claire realizes Miriam's rebuke was fair: Nora is using official German BaFin records, not reckless blog posts"
      ]
    },
    "npc_david_chen": {
      "knows": [
        "He formally retracted his weather-spline blame of Konrad's Pages 1-6 on Bern's record to keep his 2:00 PM federal plea alive"
      ],
      "falsely_believes": [
        "Everyone in the room will mock him as he exits"
      ],
      "hides": [
        "Empty exhausted relief realizing the lie he carried since April 14 is finally over"
      ],
      "must_not_know": [
        "Whether Tobias and Claire reach the Consulate before noon"
      ],
      "nested_tom": [
        "Chen believes Nora's quiet downward gaze hurts more than anger ever could"
      ]
    },
    "npc_rachel_solis": {
      "knows": [
        "Merrimack Valley Q4 adult hypertension/diabetes ER admissions surged 13.1%",
        "Konrad's Section 4.3 young-adult tail covariance bounds cleanly at 0.84%"
      ],
      "falsely_believes": [
        "Tuesday's CMS 72-hour notice forces Northstar onto pure defense"
      ],
      "hides": [
        "Fatigue from two consecutive overnight variance runs"
      ],
      "must_not_know": [
        "That Ferrara is building a truncated five-state pooled covariance file to challenge Osei"
      ],
      "nested_tom": [
        "Rachel knows Gregory Novak will check every Lawrence and Lowell ZIP row before believing a word"
      ]
    },
    "npc_sarah_alvarez": {
      "knows": [
        "Rule 11 sanctions and Section 59H fees landed squarely on Halvorsen and Pendelton"
      ],
      "falsely_believes": [
        "Claire will want ten quiet minutes to catch her breath after court"
      ],
      "hides": [
        "Pure trial-lawyer relish watching Judge Callahan dress down a private-equity bully in open court"
      ],
      "must_not_know": [
        "That Tobias is about to hit an Article 80 customs snag at Logan Terminal E"
      ],
      "nested_tom": [
        "Alvarez believes Prof. Gert deserves a bottle of scotch for spotting that omitted Bern docket line"
      ]
    },
    "npc_daniel_kowalski": {
      "knows": [
        "Bern's arrest of Lindqvist's Zurich deputy triggered an Article 80 seal suspending Vogel's Zurich server lookup under Exception #1",
        "Tobias just spotted the exact jurisdictional carve-out: Basel's independent incoming archive sits outside Zurich's arrest warrant"
      ],
      "falsely_believes": [
        "Elliot Marcus has gone quiet now that Chen resigned and Meridian withdrew"
      ],
      "hides": [
        "Tight cold dread seeing how cleanly a lawful Swiss arrest warrant could accidentally destroy an innocent witness's defense"
      ],
      "must_not_know": [
        "That Elliot Marcus just got a Friday 11:00 AM hostile consular rebuttal subpoena issued against Miriam Hale personally"
      ],
      "nested_tom": [
        "Kowalski believes Dr. Helene Keller and retired Dr. Brunner are Konrad's last clean bridge before noon tomorrow"
      ]
    },
    "npc_grant_halvorsen": {
      "knows": [
        "Judge Callahan just crushed his attachment and defamation suit with mandatory fees and a Rule 11 Bar Overseers referral"
      ],
      "falsely_believes": [
        "He can still catch a midday shuttle back to New York before federal prosecutors act on Bern's December 1 wire filing"
      ],
      "hides": [
        "Cold dread realizing his Boston litigation shield just disintegrated in ten minutes"
      ],
      "must_not_know": [
        "That federal agents are already standing at the Suffolk exterior portico"
      ],
      "nested_tom": [
        "Halvorsen believes Claire will fold once Delaware strips her vested shares"
      ]
    },
    "npc_raymond_donovan": {
      "knows": [
        "Rachel Solis and Miriam Hale cleared 60,000 Dorchester accounts live at 79.4% with zero triple-decker drops",
        "NEBS withdrew its competing bid cleanly",
        "Grant Halvorsen's Boston firm is preparing a retaliatory defamation countersuit naming Claire and Rachel ahead of Friday 10:00 AM"
      ],
      "falsely_believes": [
        "His role in Boston's winter tariff drama is completely finished now that he conceded gracefully"
      ],
      "hides": [
        "Genuine gruff admiration for a crew that solved Boston's 2009 triple-decker CSV bug in one snowy night"
      ],
      "must_not_know": [
        "Whether Halvorsen's defamation countersuit will collapse under Massachusetts anti-SLAPP law in Chunk 10"
      ],
      "nested_tom": [
        "Donovan believes Claire Hargrove just proved she belongs back in public service rather than private equity"
      ]
    },
    "npc_diane_calloway": {
      "knows": [
        "79.4% unforced zero-friction retention cleared Boston's real 2009 billing pipe with $1.5M local surety",
        "NEBS withdrew gracefully without litigation delay"
      ],
      "falsely_believes": [
        "The coalition gets a quiet afternoon to celebrate saving Dorchester"
      ],
      "hides": [
        "Rare deep pride signing a public-interest utility charter that actually works on hard numbers"
      ],
      "must_not_know": [
        "That Bern's Swiss Consulate showdown tomorrow morning still threatens Konrad's entire European future"
      ],
      "nested_tom": [
        "Calloway believes Donovan's graceful exit saved Massachusetts weeks of ugly tariff appeals"
      ]
    },
    "npc_annika_vogel": {
      "knows": [
        "Basel's 14:00:02 CET primary SHA-256 hash proved Konrad rejected Lindqvist's pause in Paragraph Three and flagged Zurich's 11-minute relay drift",
        "Article 12 is dismissed with prejudice and Konrad's October 2028 two-year censure stands intact"
      ],
      "falsely_believes": [
        "Konrad will spend the next twenty-two months quietly out of international regulatory sight"
      ],
      "hides": [
        "Rare genuine respect for a censured scholar who kept his word to the millimeter"
      ],
      "must_not_know": [
        "That Brussels and Geneva digital-governance rapporteurs are already reading her December 4 ruling and Konrad's monograph outline"
      ],
      "nested_tom": [
        "Vogel believes Dr. Lukas Meier will enjoy prosecuting Martin Lindqvist's counsel for cropping a federal exhibit"
      ]
    },
    "npc_sabine_hofstetter": {
      "knows": [
        "The 2027 Geneva-Brussels Open Interface Charter passed 8-7 with binding procurement veto intact",
        "Her trigger mandate is cleanly fulfilled",
        "Vermeer just stepped to the press microphone"
      ],
      "falsely_believes": [
        "Vermeer is about to announce a formal European Court of Justice challenge"
      ],
      "hides": [
        "Deep rare relief after three exhausting weeks across two continents"
      ],
      "must_not_know": [
        "That Vermeer is about to concede cleanly and withdraw Adaptive's Stability Annexes on both continents"
      ],
      "nested_tom": [
        "Hofstetter believes Boston's pre-dawn crew earned a permanent place in European public-governance history"
      ]
    },
    "npc_carolyne_ostrowski": {
      "knows": [
        "Halstead moved the final verification to open Amherst Town Hall at 11:30 AM Sunday",
        "Halstead is willing to flip publicly if Vermeer fails to prove rent caused the offset"
      ],
      "falsely_believes": [
        "Winning Sunday's 5-1 vote solves the Consortium crisis cleanly"
      ],
      "hides": [
        "Profound relief mixed with real dread over losing twelve doctoral lines if Adaptive walks"
      ],
      "must_not_know": [
        "That K Street will weaponize Adaptive's $900k withdrawal on Capitol Hill Monday"
      ],
      "nested_tom": [
        "Ostrowski believes Halstead respects her far more tonight than he did at two-forty"
      ]
    },
    "npc_owen_gallagher": {
      "knows": [
        "Harlan's Section 914-B is shaking two Western conservative co-sponsors",
        "Hartford's Schedule B-Two docket exposes the exact pass-through loophole inside Harlan's text"
      ],
      "falsely_believes": [
        "Exposing Section 914-B cleanly might even push their vote count past 60"
      ],
      "hides": [
        "Razor-sharp adrenaline realizing Claire's Saturday Hartford win just saved Wednesday's Senate floor"
      ],
      "must_not_know": [
        "Whether Sorenson will actually vote Aye until her name is called at 10:00 AM"
      ],
      "nested_tom": [
        "Gallagher believes Harlan underestimated how fast Massachusetts's Audit Board reads statutory riders"
      ]
    },
    "npc_thomas_vermeer": {
      "knows": [
        "Adaptive formally surrendered all proprietary Stability Annexes and Consortium confidentiality claims",
        "His company survives cleanly as an open-interface municipal engineering vendor"
      ],
      "falsely_believes": [
        "Next November Adaptive's engineering uptime will quietly beat open public benchmarks on speed alone"
      ],
      "hides": [
        "Genuine sharp admiration for the four people across the ocean who beat him without a single smear"
      ],
      "must_not_know": [
        "What private healthcare actuarial firm in Massachusetts is about to repeat his old secrecy mistake next week"
      ],
      "nested_tom": [
        "Vermeer believes Claire Hargrove respects a clean concession far more than an apology"
      ]
    },
    "npc_richard_halstead": {
      "knows": [
        "Antwerp's open court docket proved +12.4% Day-45 heating surcharges",
        "He logged K Street's calls publicly and led a 5-1 strike vote",
        "Beacon Hill withdrew all $900k at noon"
      ],
      "falsely_believes": [
        "His board's fight with Adaptive Civic Systems is finished once they bridge those twelve students internally"
      ],
      "hides": [
        "Heavy sober ache facing Monday's budget meeting without $900k"
      ],
      "must_not_know": [
        "That K Street is already putting Amherst's $900k pullout into Senator Pritchard's briefing packet"
      ],
      "nested_tom": [
        "Halstead believes Carolyne Ostrowski proved herself the finest provost in New England today"
      ]
    },
    "npc_kenneth_pritchard": {
      "knows": [
        "S. Amdt. 412 passed 60-40",
        "Harlan genuinely shelved his spring rural broadband bill until 2028"
      ],
      "falsely_believes": [
        "His day's work ends once the roll call closes"
      ],
      "hides": [
        "Quiet deep satisfaction knowing his Commerce gavel meant something today"
      ],
      "must_not_know": [
        "What zero-royalty Belgian license Thomas Vermeer is pitching in Brussels right now"
      ],
      "nested_tom": [
        "Pritchard believes Paula Sorenson just earned the quiet respect of half the Senate floor"
      ]
    },
    "npc_ellen_mcgrath": {
      "knows": [
        "Connecticut formally signed the Six-Governor Parity Certification",
        "Hartford's docket is closed cleanly with Schedule B-Two rejected"
      ],
      "falsely_believes": [
        "Her direct role in this winter's fight is finished now that Washington holds six state seals"
      ],
      "hides": [
        "Genuine gruff pride standing shoulder to shoulder with Claire Hargrove and Gordon Bates"
      ],
      "must_not_know": [
        "What Appropriations leadership just did to the amendment tree in Washington (heard on speaker now)"
      ],
      "nested_tom": [
        "McGrath believes Gordon Bates's Concord Clause gives Midwest conservatives perfect cover on the Senate floor"
      ]
    },
    "npc_gordon_bates": {
      "knows": [
        "Appropriations renewed its bilateral NH carve-out at 8:00 AM",
        "Claire explicitly surrendered interstate board control over NH in public",
        "Section One now stands in Concord's sovereign federalism ink"
      ],
      "falsely_believes": [
        "Six unanimous governors will make Senate Appropriations back down cleanly without a floor war"
      ],
      "hides": [
        "Genuine satisfaction out-drafting both Washington lobbyists and Beacon Hill bureaucrats in one paragraph"
      ],
      "must_not_know": [
        "That Appropriations leadership is already preparing to lock the Senate floor amendment tree tonight"
      ],
      "nested_tom": [
        "Bates believes Claire Hargrove proved herself an honest statehouse partner today rather than a crusader"
      ]
    },
    "npc_paula_sorenson": {
      "knows": [
        "Stowe's -18F rural arrears dropped 4 points below private vendors",
        "Harlan filed Section 914-B hiding Schedule B-Two's rate-base pass-through behind a direct late-fee waiver"
      ],
      "falsely_believes": [
        "Harlan might pull Section 914-B quietly once Pritchard calls out the loophole"
      ],
      "hides": [
        "Cold irritation watching her own Appropriations chair slip Vermeer's Connecticut surcharge onto the U.S. Senate floor"
      ],
      "must_not_know": [
        "That Brussels's 7-7 vote on Friday is riding directly on her floor roll call"
      ],
      "nested_tom": [
        "Sorenson believes Pritchard and Gallagher now hold the exact statutory ammunition needed to hold their Western co-sponsors"
      ]
    },
    "npc_gerald_harlan": {
      "knows": [
        "Pritchard just read Vermeer's sworn 11.4% Room 253 transcript and Hartford's 11.1% Schedule B-Two pass-through onto the Congressional Record",
        "Both Western co-sponsors just backed away from Section 914-B"
      ],
      "falsely_believes": [
        "His 7:15 AM $14M weatherization warning still holds Paula Sorenson at 59-41"
      ],
      "hides": [
        "Furious pride knowing Pritchard just humiliated an Appropriations floor substitute on live C-SPAN"
      ],
      "must_not_know": [
        "That Sorenson already verified Stowe's 4-point rural arrears drop at 8:35 AM"
      ],
      "nested_tom": [
        "Harlan believes Pritchard will pay heavily for this in March when his broadband bill hits Appropriations"
      ]
    },
    "npc_luc_de_vries": {
      "knows": [
        "Section 7 re-identifies Antwerp arrears blocks at 87% credit-scoring accuracy",
        "Washington struck Section 914 60-40",
        "Antwerp's court docket proved +12.4% Day-45 heating surcharges"
      ],
      "falsely_believes": [
        "Adaptive Civic Systems will now litigate the 2027 Open Interface Charter in European commercial courts for years"
      ],
      "hides": [
        "Quiet Flemish pride refusing to sell Antwerp's municipal audit sovereignty for four million euros"
      ],
      "must_not_know": [
        "That Thomas Vermeer is about to announce an open-interface restructuring right outside the chamber"
      ],
      "nested_tom": [
        "De Vries believes Dr. Hofstetter's binding veto just protected every European municipality from hidden behavioral rent"
      ]
    },
    "npc_evelyn_park": {
      "knows": [
        "Her Bylaw 7 conflict trigger is cleanly fulfilled and retired on the 7-to-6 decree",
        "Julian Ferrara just transformed the 10-day Open Named Peer-Review Forum into the most watched academic-actuarial debate of 2027"
      ],
      "falsely_believes": [
        "Her hardest ten days are already behind her now that the board voted"
      ],
      "hides": [
        "Deep satisfaction watching Patricia Brennan nod with genuine institutional respect"
      ],
      "must_not_know": [
        "How aggressively Ferrara's federal ERISA and CMS counsel will cite his NEUP rebuttal inside U.S. District Court on March 29"
      ],
      "nested_tom": [
        "Park knows Konrad's zero-royalty escrow protected NEUP's reputation completely"
      ]
    },
    "npc_martha_delgado": {
      "knows": [
        "Baystate's $34M and Merrimack Valley's $28M corridors are both lawfully shielded",
        "Northstar withdrew the subsidized $65 surcharge and filed unredacted zero-PII Section 6(b) tables",
        "Northstar lawfully continues voluntary adherence tools and Commonwealth Metro's $9M commercial track under open reporting"
      ],
      "falsely_believes": [
        "Her hardest Massachusetts rate battle of 2027 is now finished"
      ],
      "hides": [
        "Deep, quiet career pride knowing twenty-four years of statutory rigor just held firm"
      ],
      "must_not_know": [
        "That four national commercial coalitions outside Massachusetts are about to push federal preemption to overturn Section 6(b) nationwide"
      ],
      "nested_tom": [
        "Delgado knows Claire Hargrove earned every ounce of respect after surrendering utility turf cleanly three weeks ago"
      ]
    },
    "npc_julian_ferrara": {
      "knows": [
        "Northstar's board voted 5-2 to drop the subsidized $65 surcharge, file open Section 6(b) denominators, and dismiss the federal ERISA case with prejudice",
        "Northstar lawfully retains Commonwealth Metro's $9M commercial contract",
        "National commercial coalitions outside Massachusetts are drafting federal multi-state preemption bills"
      ],
      "falsely_believes": [
        "Konrad and Nora will take months to notice what national actuarial coalitions are preparing outside New England"
      ],
      "hides": [
        "Genuine dry respect for Konrad refusing to gloat and giving his multi-comorbidity math real print space"
      ],
      "must_not_know": [
        "What Bern's 2028 Censure-Review Commission is mailing Konrad from Switzerland this week"
      ],
      "nested_tom": [
        "Ferrara knows telling Miriam directly that zero First Circuit appeal will ever file is the cleanest parting nod he can give an honorable opponent"
      ]
    },
    "npc_victor_castellano": {
      "knows": [
        "Baystate's 1,200 Springfield and Worcester nurses are 100% safe past March 31",
        "Gregory Novak's 900 Merrimack nurses are safe",
        "Northstar's 11.8% hospital rate-hike cartel is broken permanently"
      ],
      "falsely_believes": [
        "Baystate can now return quietly to routine clinical operations without national interference"
      ],
      "hides": [
        "Profound relief calling his Springfield CFO with the stamped March 31 seal"
      ],
      "must_not_know": [
        "What national hospital-chain preemption fight awaits in Season 5"
      ],
      "nested_tom": [
        "Castellano feels lasting gratitude toward Konrad's single unpaid Worcester sentence behind the rail"
      ]
    },
    "npc_raymond_cho": {
      "knows": [
        "Rutledge v. PCMA protects state cost/rate transparency rules unless they dictate ERISA plan benefit structures",
        "Section 6(b) targets zero-PII aggregate migration denominators above 2.5% variance (Northstar hit 6.8%)",
        "Baystate just withdrew from the 3-hospital 11.8% notice and swore Ferrara offered a $6M stop-loss rebate yesterday"
      ],
      "falsely_believes": [
        "Denying the state-court injunction will settle the immediate jurisdictional motion cleanly"
      ],
      "hides": [
        "Cold judicial disdain for Northstar attempting to manufacture federal preemption through a hybrid stop-loss wrapper"
      ],
      "must_not_know": [
        "That Northstar's federal litigators already have an emergency U.S. District Court Removal packet waiting in the hallway"
      ],
      "nested_tom": [
        "Cho sees clearly that Martha Delgado's DOI filing stayed cleanly inside Chapter 176J without touching HIPAA PII"
      ]
    },
    "npc_bernard_kowalczyk": {
      "knows": [
        "Print lock passed cleanly with Patricia Brennan concurring",
        "Both Konrad's errata and Ferrara's signed dissent print side by side",
        "Konrad's intact Oct 2028 Bern censure and 100% pre-Oct-2028 royalty escrow stand untouched"
      ],
      "falsely_believes": [
        "Ferrara is heading straight back to Boston to fight federal appeal rather than pivoting toward Massachusetts compliance"
      ],
      "hides": [
        "Deep thirty-year career fulfillment knowing NEUP just set a national publishing benchmark"
      ],
      "must_not_know": [
        "What Bern's 2028 Censure-Review Commission is about to mail Konrad later this week"
      ],
      "nested_tom": [
        "Kowalczyk knows Evelyn Park and Patricia Brennan will remember this five-o'clock gavel for the rest of their careers"
      ]
    },
    "npc_patricia_brennan": {
      "knows": [
        "Konrad signed the 74.6% multi-comorbidity qualification without hesitation",
        "Konrad invited Ferrara's signed dissent straight into the published appendix",
        "Nora apologized cleanly on tape"
      ],
      "falsely_believes": [
        "Konrad's gesture is purely scholarly without realizing how cleanly it also unlocks federal court across the river"
      ],
      "hides": [
        "Profound, rare academic admiration deciding right now to change her board vote to concurring"
      ],
      "must_not_know": [
        "What Steven Alcott is about to attempt inside Moakley Courtroom Twelve at 4:15 PM"
      ],
      "nested_tom": [
        "Brennan realizes Bernard Kowalczyk was right all along about what this press could become"
      ]
    },
    "npc_samuel_osei": {
      "knows": [
        "Page 22 is formally falsified (13.8% untruncated five-state ER surge, p < 0.0001)",
        "Ferrara's pages 9-11 multi-comorbidity drop to 74.6% replicated cleanly"
      ],
      "falsely_believes": [
        "Konrad might bargain for a brief footnote rather than a full qualification plus published dissent"
      ],
      "hides": [
        "Quiet satisfaction watching Brennan enforce symmetrical rigor on both chairs"
      ],
      "must_not_know": [
        "What exact offer Konrad is about to place onto the permanent minutes"
      ],
      "nested_tom": [
        "Osei knows how Konrad answers Brennan right now decides whether this monograph becomes a partisan pamphlet or a lasting landmark"
      ]
    },
    "npc_gregory_novak": {
      "knows": [
        "Judge Takahashi denied BOTH ERISA preemption AND Alcott's stay pending appeal",
        "Neutral-Access Chapter 176J is live effective immediately",
        "He has ninety-six minutes to wire Merrimack Valley's $28M bridge signature before 6:00 PM"
      ],
      "falsely_believes": [
        "Holdings might still try one last fax challenge at 5:55 PM before conceding"
      ],
      "hides": [
        "Overwhelming, fierce relief knowing 900 Lowell and Lawrence nurses keep June payroll"
      ],
      "must_not_know": [
        "Whether Northstar's board will drop First Circuit appeal tomorrow"
      ],
      "nested_tom": [
        "Novak knows Martha Delgado and Catherine Walsh just earned his lifelong institutional trust"
      ]
    },
    "npc_catherine_walsh": {
      "knows": [
        "Dismissal with prejudice permanently ends any First Circuit appeal path",
        "Tobias Marsh can lawfully verify ethics clearance with Judge Morales tomorrow morning"
      ],
      "falsely_believes": [
        "Her own collaboration with Claire and Rachel ends cleanly today"
      ],
      "hides": [
        "Warm genuine admiration for a group that never once asked her to bend a single rule"
      ],
      "must_not_know": [
        "How fast multi-state commercial preemption will pull Massachusetts's AG office back into the fray in Season 5"
      ],
      "nested_tom": [
        "Walsh knows Tobias will appreciate receiving the clean PACER dismissal docket strictly through official public channels"
      ]
    },
    "npc_robert_takahashi": {
      "knows": [
        "Alcott's CMS hold letter is a non-binding regional staff inquiry sparked by Northstar's own Equation 4",
        "Ferrara sent a 12-page untruncated counter-appendix to MIT Prof. Samuel Osei for 2:00 PM verification"
      ],
      "falsely_believes": [
        "Two hours and fifteen minutes is ample for Osei to confirm whether untruncated data supports or falsifies Equation 4"
      ],
      "hides": [
        "Cold impatience with corporate counsel using a 6:00 PM hospital credit axe to pressure a federal docket"
      ],
      "must_not_know": [
        "What specific synthetic scalar rho = 0.64 Ferrara embedded in pages 1-8 of his sealed counter-appendix"
      ],
      "nested_tom": [
        "Takahashi knows holding until 4:15 PM makes a same-day bench denial completely airtight on any First Circuit review"
      ]
    },
    "pc_konrad": {
      "knows": [
        "Dr. Miriam Hale passed unanimously with highest distinction wholly on her own legs",
        "PA Senate sits 2 votes from preemption Monday May 17",
        "Commonwealth Metro's CFO leads O'Sullivan's Wednesday May 19 House panel",
        "Zurich holds an emergency rectorate meeting Monday ahead of Bern's May 21 hearing",
        "Miriam decides Burlington vs. Basel/Geneva Tuesday May 18 noon"
      ],
      "falsely_believes": [
        "He has already seen O'Sullivan's strongest Congressional card"
      ],
      "hides": [
        "Quiet, full-hearted happiness holding Dr. Miriam Hale on his sunny porch"
      ],
      "must_not_know": [
        "Which city Dr. Miriam Hale will sign on Tuesday May 18 noon"
      ],
      "nested_tom": [
        "Konrad knows every single friend on this porch earned their standing without a single shortcut"
      ]
    },
    "npc_christoph_baumann": {
      "knows": [
        "Steiner locked a May 21 verification clock specifically targeting Helvetia-Rhein",
        "Helvetia-Rhein's syndicate underwrites 2.4M CHF of Zurich's graduate payroll"
      ],
      "falsely_believes": [
        "Threatening a Swiss preservation notice will slow Nora past May 21 while Helvetia-Rhein invokes banking secrecy"
      ],
      "hides": [
        "Bitter disgust realizing his largest departmental donor actually kept Lindqvist's opt-out friction running"
      ],
      "must_not_know": [
        "That public German BaFin aggregate bulletins sit completely outside Swiss banking secrecy"
      ],
      "nested_tom": [
        "Baumann realizes Konrad and Nora genuinely tried to spare his innocent students and hit the single donor that still hurts Zurich worst"
      ]
    },
    "npc_meredith_osullivan": {
      "knows": [
        "Ferrara undercut her cropped citation in daylight",
        "Bellamy just aligned six states behind a zero-PII Model Floor"
      ],
      "falsely_believes": [
        "Triggering a Saturday NY actuarial attack and fast-tracking PA's state senate will break Bellamy before May 19"
      ],
      "hides": [
        "Sharp annoyance at Julian Ferrara's stubborn MIT independence"
      ],
      "must_not_know": [
        "That Rachel Solis will trace NHAA's 6.4% small-group deficit straight to a single private-equity hospital group's billing spike"
      ],
      "nested_tom": [
        "O'Sullivan expects Massachusetts's May 1 launch headline to get drowned out by her Saturday reserve-deficit press blast"
      ]
    },
    "npc_harold_bellamy": {
      "knows": [
        "Rachel Solis debunked NHAA's 6.4% NY deficit",
        "PA Senate Commerce locked May 17 floor vote",
        "O'Sullivan put Commonwealth Metro Health's CFO onto Congress's May 19 witness list"
      ],
      "falsely_believes": [
        "Commonwealth Metro's CFO might sway moderate Congressional Democrats against Massachusetts's Section 6(b)"
      ],
      "hides": [
        "Sharp gratitude for Miriam instantly spotting the exact Rutledge vendor-neutrality counter"
      ],
      "must_not_know": [
        "What exact zero-PII numbers Baystate and Merrimack Valley are ready to put beside Commonwealth Metro on May 19"
      ],
      "nested_tom": [
        "Bellamy knows beating O'Sullivan in Harrisburg Monday is essential to holding all six states into Wednesday's House hearing"
      ]
    },
    "npc_claudia_steiner": {
      "knows": [
        "Public German BaFin bulletins confirm Helvetia-Rhein's 13.8% opt-out abandonment outside Swiss banking secrecy",
        "Helvetia-Rhein just froze 2.4M CHF of Zurich graduate payroll in retaliation"
      ],
      "falsely_believes": [
        "Baumann will still stand defensively beside Helvetia-Rhein on May 21"
      ],
      "hides": [
        "Cold prosecutorial fury that a commercial credit syndicate just used eighteen Swiss graduate students as financial hostages to intimidate a federal commission"
      ],
      "must_not_know": [
        "Whether Baumann himself will break with Helvetia-Rhein once he realizes who actually held his students hostage"
      ],
      "nested_tom": [
        "Steiner knows Helvetia-Rhein's 2.4M CHF freeze just made May 21's hearing far more explosive inside Swiss academic politics"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk_index": 12,
      "beat_range": "145-160",
      "time_span": "2027-01-28T09:15:00Z -> 2027-02-04T08:10:00Z (6d 22h 55m including +10h 15m and +9h 25m HBO fade-to-black skips across Montpelier, Amherst, Boston, and Washington D.C.)",
      "summary": "Season 3 Act II (The Seventy-Two-Hour Ballot & Section 408 Washington): When Dutch GDPR rules anonymize Rotterdam's open 60-day housing-court dockets, Dr. Sabine Hofstetter points Dr. Nora Lindholm and Dr. Rachel Solis to Rotterdam's three staggered rollout waves, proving an 11.8% Day 45-52 arrears jump. Off campus in Amherst honoring his Oct 2028 Bern rail, Konrad cites Beat 18's Basel freeze to plant trg_consortium_fiduciary_ledger_rule on President Richard Halstead. Hofstetter's notarized Antwerp court ledger separates +12.4% Day-45 heating surcharges from flat 2.1% rent, flipping the Consortium 5-1 even as Adaptive withdraws $900,000 at Sunday noon. In Washington, Suffolk's stay expires Tuesday at 5:00 PM freeing Claire to publish Schedule C-four's 11.4% U.S. fee projection, planting trg_senate_preemption_record_test on Owen Gallagher. Under federal oath, Vermeer concedes the 11.4% line and trigger-free Miriam reclaims Beat 1's 90/10 thesis, tabling Section 408 before Senate Appropriations slips Section 914 into the Feb 10 Winter Energy Omnibus holding $48M Massachusetts LIHEAP funds hostage while Brussels moves to strip Hofstetter's veto on Feb 12."
    },
    {
      "chunk_index": 13,
      "beat_range": "161-176",
      "time_span": "2027-02-04T08:10:00Z -> 2027-02-09T22:15:00Z (5d 14h 05m including +10h 05m and +9h 35m HBO fade-to-black skips across Boston, Hartford, Concord, Montpelier, Providence, and Washington D.C.)",
      "summary": "Season 3 Act III (Section 914 Cloture & The Six-Governor Sprint): Returning north on self-paid rail inside his Oct 2028 Bern wall, Konrad watches Thomas Vermeer try to split Connecticut and New Hampshire with a zero-direct-late-fee pilot. Rachel Solis and Dr. Nora Lindholm uncover Schedule B-Two's hidden 11.1% municipal rate-base pass-through; Konrad invokes Elm City Cohort A to plant trg_hartford_parity_audit_clause on Ellen McGrath, colliding live with Claire Hargrove's trg_consortium_sunlight_covenant to reject Adaptive's Hartford pilot. Prof. Gert exposes Section 914 Paragraph 6(c)'s ISO reciprocity penalty in Concord, and trigger-free Miriam hands Gordon Bates the Concord Clause, uniting all six New England governors (expiring Hartford's rule) as Amherst bridges 10 of 12 fellows with 2 deferred to Autumn 2027. Re-igniting Owen Gallagher's trigger and planting trg_senate_floor_jurisdiction_oath on Chairman Pritchard invokes Rule XVI (S. Amdt. 412). Stowe's -18F rural 79.3% ledger flips Senator #59 before Rule XXII locks Wed Feb 10 10:00 AM cloture (59-41, 8:00 AM Vote #60 caucus) with Brussels tied 7-7 ahead of Fri Feb 12."
    },
    {
      "chunk_index": 14,
      "beat_range": "177-192",
      "time_span": "2027-02-09T22:15:00Z -> 2027-02-14T08:42:00Z (4d 10h 27m across Washington D.C., Boston, Brussels, Montpelier, and Route 12 Vermont, including +9h 45m and +10h 25m HBO fade-to-black skips)",
      "summary": "Season 3 Finale (Senator Sixty & The Brussels Tiebreaker): Behind Dirksen's doorway honoring his intact Oct 2028 Bern rail, Konrad watches trigger-free Miriam answer Minnesota Senator Paula Sorenson with Stowe's -18F 79.3% return and 4-point rural arrears drop. When Appropriations Chair Gerald Harlan drops substitute Section 914-B hiding Hartford's rate-base surcharge, Owen Gallagher and Chairman Kenneth Pritchard enter Vermeer's sworn 11.4% Room 253 transcript and Schedule B-Two onto the floor record; Sorenson casts Vote #60 (60-40), striking Section 914, saving $48M MA LIHEAP, unfreezing Worcester, Springfield, and Lowell, and expiring both Washington triggers at the cost of Pritchard's March broadband bill. Claire blocks an Amherst trustee bailout keeping 2 fellows deferred to Autumn 2027. After Rachel and Nora prove Vermeer's Belgian license harvests 87%-accurate credit risk, Minister Luc De Vries breaks Brussels 8-7 adopting the 2027 Open Interface Charter (expiring Hofstetter's rule); Vermeer restructures openly (expiring Claire's covenant). Tobias earns a First Circuit recommendation, Nora signs an NDA-free lectureship, and two Season 4 triggers launch before closing over Briggs coffee and Beat 16's card."
    },
    {
      "chunk_index": 15,
      "beat_range": "193-208",
      "time_span": "2027-02-14T08:42:00Z -> 2027-03-12T13:10:00Z (26d 4h 28m including +22d 33m three-week jump to March 8 and +9h 20m / +9h 45m HBO fade-to-black skips across Montpelier, Cambridge, and Boston)",
      "summary": "Season 4 Act I (Referee B & Northstar Actuarial): Three weeks post-Brussels honoring Konrad's intact Oct 2028 Bern censure (19 months left), campus ban, Gert's forfeited pension, Amherst's 2 deferred fellows, and trigger-free Miriam, Cambridge press editor Dr. Evelyn Park issues a 14-day ultimatum to cut Chapters 3-4 as Nora matches Referee B's alpha_m macro to Northstar Chief Actuary Julian Ferrara. At Boston DOI, Chief Examiner Martha Delgado ejects Claire's Utility Board under Chapter 176J while Ferrara cites $62M ER savings and 14% premium hikes. Konrad's unpaid Bylaw 7 question plants trg_blind_referee_conflict_mirror on Park, colliding with Nora's preprint as Park uncovers two Northstar-paid editors amid a lawsuit threat. Surrendering utility turf via Gert's Section 6(b) and Rachel's $29.4M copay jump plants trg_actuarial_solvency_denominator_oath on Delgado. Overnight zero-PII tables prove -22% shift-worker refills vs. Worcester/Lowell's 81.2% baseline; Ferrara slips unpublished Page 118 on certified tape, locking Park's March 19 board vote as Northstar hits Delgado with a March 16 Federal ERISA injunction and 11.8% hospital rate-hike threat."
    },
    {
      "chunk_index": 16,
      "beat_range": "209-224",
      "time_span": "2027-03-12T13:10:00Z -> 2027-03-19T17:15:00Z (7d 4h 5m across Boston, Cambridge, Springfield, and Worcester with two earned consensual adult intimacy beats paired with crisp HBO fade-to-black cuts)",
      "summary": "Season 4 Act II (Federal ERISA & The Open-Review Vote): Honoring Konrad's intact Oct 2028 Bern censure (19 months left, zero royalties accepted before Oct 2028), campus ban, Gert's forfeited pension, Amherst's 2 deferred fellows, Tobias's spotless First Circuit firewall, and trigger-free Miriam, Rachel exposes Northstar's hybrid Employer-Bridge Stop-Loss Reinsurance Wrapper while Prof. Gert uncovers Baystate CEO Victor Castellano's $19.2M ER loss and $34M Northstar Holdings stop-loss corridor alongside a 14.6% Q4 shift-worker ER surge. Rejecting Ferrara's $6M Worcester rebate, Castellano locks trg_hospital_stop_loss_daylight_oath and breaks the 3-hospital 11.8% cartel before Judge Raymond Cho, who denies Northstar's ERISA stay under Rutledge v. PCMA. Ferrara immediately escalates into U.S. District Court (March 29) and CMS 1332 (locking Tobias onto absolute zero contact) while Holdings hits Baystate with a 14-day review; Delgado answers with Massachusetts's signed Chapter 176J Stabilization Pool as Gert catches Northstar recycling its disproved 2024 salaried cohort inside CMS Appendix C. In Cambridge, Konrad flips deciding Chair Prof. Bernard Kowalczyk off a 12-month deferral into trg_editorial_board_open_forum_standard, winning NEUP's March 19 board vote 7-to-6 (explicitly retiring trg_blind_referee_conflict_mirror) right as Ferrara waives anonymity and serves a 40-page signed actuarial rebuttal locking twin Monday, March 29 Act III clocks."
    },
    {
      "chunk_index": 17,
      "beat_range": "225-240",
      "time_span": "2027-03-19T17:15:00Z -> 2027-03-29T12:15:00Z (9d 19h across Cambridge, Boston, Lowell, and Moakley Federal Courthouse with two earned consensual adult intimacy beats paired with crisp HBO fade-to-black cuts)",
      "summary": "Season 4 Act III (The Symmetry Proof & The Second Hospital): Across the intense ten-day countdown to Monday March 29, honoring Konrad's intact Oct 2028 Bern censure (~18.5 months left, 100% pre-Oct-2028 royalties escrowed), permanent Alder Ridge campus ban, Gert's forfeited pension, Amherst's 2 deferred fellows, Tobias Marsh's 100% absolute zero-contact First Circuit firewall under Judge Morales, and trigger-free Miriam (who submits her final bound Stowe dissertation cleanly on Friday March 26), Nora and Rachel expose both page 22's synthetic shift-worker symmetry flaw and a genuine page-31 edge case in Konrad's Chapter 4.3. Konrad concedes Equation 12 cleanly before MIT Lead Verifier Prof. Samuel Osei and skeptic Prof. Patricia Brennan, then submits a signed 0.84% Bounded Covariance Erratum independently replicated at MIT (0.838%). After CMS serves a 72-hour Appendix C deficiency notice, Ferrara and federal litigator Steven Alcott file an Amended CMS Supplement (which Gert catches still hard-coding page 22 in Equation 4) and attack Chapter 176J's Stabilization Pool under ERISA. Merrimack Valley CEO Gregory Novak (13.1% Q4 adult ER surge, $28M Holdings line) refuses Northstar's affidavit, planting trg_second_hospital_stabilization_oath, even as Boston's third hospital signs for $9M. Claire, Delgado, and Assistant AG Catherine Walsh disarm Alcott's Rutledge coercion trap with a signed Neutral-Access Chapter 176J Rule, while Osei catches Ferrara deleting 61,000 two-quarter non-responding shift workers in column 19, turning Patricia Brennan decisively and planting trg_open_forum_empirical_falsification_bar. Holdings accelerates Novak's $28M axe to Monday 6:00 PM; at Monday 9:45 AM in Moakley Courtroom 12, Judge Robert Takahashi denies Alcott's Motion to Strike and sets a 1:30 PM untruncated proof ultimatum, launching Beat 240's razor-sharp five-hour Season 4 Finale runway as Alcott lodges an emergency CMS pass-through hold letter AND Ferrara couriers a sealed 12-page Final Untruncated Counter-Appendix to NEUP."
    },
    {
      "chunk_index": 18,
      "beat_range": "241-256",
      "time_span": "2027-03-29T12:15:00Z -> 2027-04-04T08:45:00Z (5d 20h 30m across Cambridge NEUP, Moakley Federal Courthouse, Boston DOI, State Street, Montpelier, and Route 12 Vermont, including two earned consensual adult intimacy beats paired with crisp HBO fade-to-black cuts)",
      "summary": "Season 4 Finale (Both Sides of the Page): Splitting across the Charles River on Monday March 29, Prof. Gert exposes Alcott's Washington CMS hold letter as a non-binding regional staff inquiry triggered by Northstar's own truncated Equation 4, allowing Assistant AG Catherine Walsh and Chief Examiner Martha Delgado to block a 72-hour advisement stall before Judge Robert Takahashi, who locks a 4:15 PM standing recess tied to MIT Prof. Samuel Osei's 2:00 PM NEUP audit. After Prof. Patricia Brennan enforces strict academic separation inside NEUP, Osei unseals Julian Ferrara's 12-page Final Untruncated Counter-Appendix restoring all 61,000 shift workers. Nora and Osei falsify pages 1-8's borrowed dental scalar (rho = 0.64) on raw five-state data (Wald p < 0.0001, 13.8% shift-worker ER surge), yet Osei validates pages 9-11's raw multi-comorbidity finding (74.6% voluntary adherence). When Nora brushes it off, Brennan tests Konrad directly; Konrad concedes cleanly, signs a Section 4.4 Multi-Comorbidity Bandwidth Qualification, and invites Ferrara's signed six-page dissent into the published book. Armed with Osei's 3:52 PM MIT certificate, Judge Takahashi denies Northstar's ERISA injunction and 48-hour stay from the bench under Rutledge and refers CMS Appendix C to HHS. At 4:59 PM NEUP locks historic unredacted print with Brennan concurring and 100% pre-Oct-2028 royalties escrowed (expiring Osei's, Kowalczyk's, and Nora's triggers). Merrimack Valley locks its $28M stabilization bridge at 5:52 PM past Holdings' 6:00 PM axe (expiring Novak's oath). After a 5-2 Northstar board vote announced face-to-face by Ferrara, Baystate clears its March 31 $34M cliff safely (expiring Castellano's oath), Northstar withdraws its subsidized $65 surcharge and files unredacted zero-PII Section 6(b) tables while lawfully keeping Commonwealth Metro's $9M commercial track (expiring Delgado's oath), and Moakley stamps Dismissal with Prejudice as Claire publishes the final baseline ledger (expiring Claire's rule, retiring all 7 Season 4 triggers). Cleared by Judge Morales post-dismissal, Tobias rejoins Vermont's table as trigger-free Miriam receives her May 14 Stowe defense date plus independent Burlington and Basel/Geneva fellowship offers; Konrad rejects Zurich's early-commutation archive-sealing bribe on the spot, planting two crisp Season 5 (Final Season) hooks (trg_zurich_2028_archive_daylight_rule on Nora; trg_national_open_actuarial_compact on Claire) before Beat 256's sunlit Route 12 curtain."
    },
    {
      "chunk_index": 19,
      "beat_range": "257-272",
      "time_span": "2027-04-04T08:45:00Z -> 2027-05-14T16:15:00Z (40d 7h 30m across Montpelier, Cambridge, Boston Public Library, Swiss Consulate Kendall Square, State Street, Route 12 Vermont, and Alder Ridge public webcast, including two earned consensual adult intimacy beats paired with crisp HBO fade-to-black cuts)",
      "summary": "Season 5 (Final Season) Act I (The Archive, the Compact, and the Ridge): Twenty-two days after Beat 256, NEUP ships first clothbound copies of On Social Gravity and Unrigged Choice printing both Konrad's errata and Julian Ferrara's signed 6-page dissent (100% pre-Oct-2028 royalties escrowed, ~17 honest months left on Bern). Two non-cartoonish Season 5 adversaries strike simultaneously: Zurich restructured Chair Dr. Christoph Baumann (54) invokes Swiss Commercial Secrecy Article 47 before Bern Chair Dr. Claudia Steiner (59) to seal 7 unindicted 2024 commercial client rosters and protect 18 innocent Zurich PhD researchers' stipends, while NHAA General Counsel Meredith O'Sullivan (49) files the Federal and Four-State Algorithmic Trade-Secret Preemption Act (Congress + NY, IL, PA, TX) waving pink-tabbed copies of Konrad's own hardcover cropped to Ferrara's MIT-validated 74.6% multi-comorbidity table before NAIC Chair Commissioner Harold Bellamy (PA). Nora and Prof. Gert match Basel's open Beat 120 hashes to clear 6 scrubbed Zurich clients while exposing client #7, Helvetia-Rhein Consumer Credit (running k = 0.138 live in April 2027), and Konrad invokes Annika Vogel's Beat 120 provenance rule to plant trg_bern_third_party_harm_threshold on Steiner (May 21 cutoff, keeping Oct 2028 intact) as Baumann reveals Helvetia-Rhein funds 2.4M CHF of Zurich payroll. Simultaneously, Julian Ferrara files a blunt Massachusetts DOI public objection blasting NHAA for cropping his 13.8%-ER confirmation; paired with Massachusetts's clean May 1 zero-surcharge rate launch (380,000 adults) and Konrad's unpaid six-foot windowsill observation, this plants trg_naic_model_transparency_floor on Bellamy uniting six states (PA, MA, CT, MN, VT, CO) ahead of May 19 Congress. When Helvetia-Rhein invokes banking secrecy and NHAA drops a fabricated 6.4% NY reserve-deficit brief (debunked by Rachel Solis), Nora and Gert pierce banking secrecy via wholly public German BaFin 2026-2027 aggregate bulletins (13.8% cliff), prompting Steiner to summon Bern's May 21 Open Archive Provenance Hearing as Helvetia-Rhein freezes 2.4M CHF of Zurich payroll; meanwhile PA fast-tracks preemption to Mon May 17 (2 votes margin) and O'Sullivan puts Commonwealth Metro Health's CFO (lawful $9M Northstar partner) into slot one for Wed May 19 Congress. Throughout, wholly trigger-free Miriam weighs Burlington vs. Prof. Simone Deschamps's NDA-free Basel/Geneva chair (May 18 noon deadline, 13-month Atlantic distance) with Konrad refusing to steer her while owning the real human ache. On Friday, May 14, Konrad honors his permanent Alder Ridge campus ban cleanly from Route 12 via public webcast as Tobias drives Miriam up the hill; synthesizing Stowe (79.3%), Dorchester (79.6%), Worcester/Lowell (81.2%), and Ferrara's 74.6% complexity variance before O'Connor, Hollis, Gert, and Deschamps, she earns Doctor Miriam Hale unanimously with highest distinction, closing Act I over Ruth's maple cake as May 17, 18, 19, and 21 converge."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 267,
      "timestamp": "2027-05-12T15:10:00Z",
      "scene_title": "The Unweighted Scale",
      "player_input": "Advancing twenty-two hours and forty minutes into warm Wednesday afternoon sunlight at 3:10 PM, May twelfth inside the wooden back booth of Montpelier's corner cafe directly across from Briggs Coffee Roasters, I set two steaming mugs of openly bought dark Sumatran coffee with the store receipt face-up beside Beat Sixteen's creased white index card as wholly trigger-free Miriam lays both NDA-free Tuesday May eighteenth contracts, Burlington's Rural Civic Ethnography Fellowship and Basel-Geneva's European Civic-Anthropology chair, side by side across the pine boards. When Miriam presses straight past stoic polish and asks bluntly what thirteen months across an ocean while I serve out my remaining seventeen months of Bern censure would actually cost me, I drop every trace of European armor without angling for either city: telling her plainly that missing her across an ocean for thirteen months would ache every quiet night down Route Twelve, AND watching her shrink her own scholarship to keep me company would ache worse, so the pen stays one hundred percent in her hand.",
      "clean_script": "INT. MONTPELIER CORNER CAFE - AFTERNOON\n\nMay sunlight slants warm across Briggs Coffee Roasters opposite the window. Both NDA-free fellowship contracts rest beside two dark Sumatran mugs, the face-up receipt, and Beat Sixteen's creased white index card as Miriam studies Konrad's unguarded face across pine.\n\nMIRIAM\nThere it is. Thank you for finally stopping the noble European marble routine and saying out loud that thirteen months across the Atlantic would genuinely hurt every quiet night down Route Twelve! Do you have any idea how much harder this choice would have been if you had sat across this coffee cup pretending you were a cool stoic monk who never noticed an empty chair?\nAnd notice what else you just did without a single parlor string anywhere near this table: you told me the real cost to your chest AND still told me shrinking my own work to cushion your Bern calendar would hurt worse! Seven months ago you brought this exact dark Sumatran roast behind my back to test whether ninety percent of a room bends before anyone notices. Today you are holding the hardest human ache we have ever faced wide open in plain daylight and still refusing to put half a gram on my scale!\n\nShe slides her fingertips gently across the pine until her knuckles touch the back of his open hand beside Beat Sixteen's card.\n\nMIRIAM\nNow let me hand you my real truth right back before Friday morning climbs that hill, because neither of us hides behind polite abstractions here. Part of me looks at Burlington's Rural Civic Ethnography Fellowship and feels my whole chest exhale: Vermont, Maine, and New Hampshire rural co-ops, building straight off Stowe's minus-eighteen proof, thirty-five minutes from our cedar stove while you finish your final seventeen honest months on Bern cleanly.\nAnd another real part of me looks at Simone Deschamps's Basel and Geneva chair and feels electric awake: fifteen European ministries actually writing post-charter citizen consent law starting September first, putting Stowe's seventy-nine-point-three percent straight into continental practice! Yes, thirteen months apart until October 2028 would sting like hell, even with summer visits and honest letters!\n\nMiriam draws both cream contracts cleanly back into her leather satchel without checking a single watch, smiling warmly across the steaming dark roast.\n\nMIRIAM\nI am NOT signing either sheet before Friday's committee hears every syllable of my Stowe dissertation, Konrad. Friday belongs strictly to earning Dr. Miriam Hale on that exact hill without one shadow left from October. Then once the smoke clears, I read both cities again with completely clear eyes and put my pen down by Tuesday, May eighteenth at noon. Walk me down to the reading room tomorrow morning at eleven-thirty to see what Nora pulled out of BaFin; tonight we just cook supper down Route Twelve like two ordinary people in May."
    },
    {
      "beat_id": 268,
      "timestamp": "2027-05-13T11:30:00Z",
      "scene_title": "The Day Before Defense",
      "player_input": "Advancing twenty hours and twenty minutes into crisp Thursday morning light at 11:30 AM, May thirteenth inside Montpelier's sunlit municipal public reading room twenty-three hours before Miriam's Friday Stowe Defense, I sit quietly two chairs back beside my intact October 2028 Bern censure slip (seventeen honest months still untouched, zero early commutation sought) and NEUP's clothbound hardcover while Prof. Gert and Dr. Nora Lindholm open the recorded municipal conference bridge to Bern Chair Dr. Claudia Steiner and Dr. Christoph Baumann on line one, followed immediately by Claire Hargrove, Dr. Rachel Solis, and Pennsylvania Commissioner Harold Bellamy on line two. Watching all four Season Five conditional triggers fire in live daylight as German BaFin proof cracks Helvetia-Rhein's banking-secrecy wall AND Meredith O'Sullivan springs her sharpest Season Four callback onto Congress's May nineteenth witness list, I stay steady behind my rail.",
      "clean_script": "INT. MONTPELIER PUBLIC READING ROOM - LATE MORNING\n\nBright May sun warms tall municipal shelves. Konrad sits cleanly two chairs back beside his intact Bern slip as Nora lays Germany's public BaFin bulletin beside the humming speakerphone linking Bern Chair Dr. Claudia Steiner, Dr. Christoph Baumann, Claire Hargrove, Rachel Solis, and Commissioner Harold Bellamy.\n\nNORA\nZero private bank accounts touched, Madam Chair, zero Swiss banking secrecy breached, and zero defamation! Filed onto Bern Docket 2028-09 ten minutes ago: Germany's wholly PUBLIC Federal Financial Supervisory Authority, BaFin, 2026-through-2027 aggregate consumer installment-dispute bulletins! Cross-matched across Helvetia-Rhein Consumer Credit's exact regional footprint, working adults abandoning three-click payment-deferral opt-outs hit THIRTEEN-POINT-EIGHT PERCENT, k equals zero-point-one-three-eight, p below zero-point-zero-zero-one!\n\nDR. CLAUDIA STEINER (OVER SPEAKER)\nVerified on Bern's federal registry right now, Dr. Lindholm! Public German BaFin consumer-dispute bulletins sit one hundred percent OUTSIDE Swiss Banking Secrecy! Under my Third-Party Harm Threshold, Article Forty-Seven stays intact for Zurich's six scrubbed clients, AND I hereby summon Dr. Christoph Baumann and Helvetia-Rhein's compliance director to a formal BERN OPEN ARCHIVE PROVENANCE HEARING next THURSDAY, MAY TWENTY-FIRST at fourteen-hundred CET to show cause why Helvetia-Rhein's 2024 export dossier should not unseal in full! Mr. Lindner's October 2028 censure stays completely untouched!\n\nDR. CHRISTOPH BAUMANN (OVER SPEAKER)\nThen hear the exact cost hitting Zurich's rectorate right this minute, Madam Chair and Dr. Lindholm! Ten minutes after BaFin's citation posted onto your docket, Helvetia-Rhein's syndicate froze TWO-POINT-FOUR MILLION SWISS FRANCS in departmental graduate payroll pending May twenty-first! My eighteen doctoral fellows just learned their autumn stipends hang on Thursday's gavel! Good day!\n\nLine one clicks sharp. Line two chimes immediately with Claire Hargrove and Harold Bellamy's taut voices.\n\nCLAIRE HARGROVE (OVER SPEAKER)\nBravo on BaFin, Nora, and brace for Washington's counter-strike right on top of Harrisburg! Rachel's rebuttal just exposed O'Sullivan's six-point-four-percent New York deficit as one private-equity hospital billing outlier, yet Harrisburg's Senate Commerce Chair STILL locked NHAA's Four-State Preemption floor vote for MONDAY, MAY SEVENTEENTH!\n\nCOMMISSIONER HAROLD BELLAMY (OVER SPEAKER)\nWorse still, Claire and Miriam, read the surprise lead witness Meredith O'Sullivan just entered for WEDNESDAY, MAY NINETEENTH before House Energy and Commerce! She did NOT call Julian Ferrara! She called the Chief Financial Officer of COMMONWEALTH METRO HEALTH, the exact Boston hospital network that lawfully kept its nine-million-dollar Northstar contract in March, to swear before Congress that Massachusetts's Chapter One-Seventy-Six-J rules cripple commercial flexibility! I am holding all six NAIC states steady for Monday's Harrisburg floor fight, yet Wednesday in Washington just turned into a street fight!\n\nMIRIAM\nCommonwealth Metro lawfully kept its nine-million-dollar commercial contract under Judge Takahashi's vendor-neutral rule, Harold, which means their CFO can testify freely AND cannot claim Massachusetts forced them out! Lock Monday and Thursday cleanly, everyone; right now I have twenty-three hours until Alder Ridge, and tonight belongs strictly to Stowe!"
    },
    {
      "beat_id": 269,
      "timestamp": "2027-05-13T21:40:00Z",
      "scene_title": "Eve of the Ridge",
      "player_input": "Advancing ten hours and ten minutes into a clear, lilac-scented Thursday night at 9:40 PM inside our Route 12 cedar cabin twelve hours before Miriam climbs Alder Ridge for her Friday, May fourteenth Stowe Dissertation Defense, I power both phones completely dark and lay NEUP's clothbound hardcover beside Beat Sixteen's creased white index card, my intact October 2028 Bern censure slip (seventeen honest months still untouched), and Miriam's bound Stowe dissertation on the far pine table. Offering zero defense advice, zero hints on Burlington versus Basel, and zero regret over honoring my permanent Alder Ridge campus ban from this porch tomorrow morning, I step unhurried to the hearth bench where wholly trigger-free Miriam watches May starlight over the Green Mountains and bring my warm palms gently to her cheeks as she smiles up.",
      "clean_script": "INT. ROUTE 12 CEDAR CABIN - NIGHT\n\nClear May starlight silvers pine boughs outside open casements. Low lamp glow warms Miriam's bound Stowe dissertation, Beat Sixteen's creased white card, NEUP's hardcover, and Konrad's intact Bern slip as Miriam slips smoothly into his arms.\n\nMIRIAM\nSeven full months from a rainy library table to tomorrow morning on that exact ridge, Konrad, and look how quiet this cabin sits tonight: zero coaching notes, zero hints about Burlington or Basel, zero bitter words about staying down Route Twelve while Tobias drives me up the hill. You have no idea how much peace it gives me knowing every single sentence I speak tomorrow morning belongs one hundred percent to my own voice, and knowing you will be sitting right here on our porch listening over the public webcast without bending a single rule.\nNow stop guarding tomorrow's clock completely and come close to me in this warm spring air. Let me slide this dark cotton shirt smoothly off your shoulders so my palms can rest warm right against your chest.\n\nShe lifts gently to kiss his lips slow and deep as his warm hands settle along her waist.\n\nMIRIAM\nMmm... kiss me slow like that again, Konrad, letting your mouth stay warm across mine before tracing gently along the line of my jaw and down the quiet curve of my neck. Feel how light and steady my breath stays right beneath your fingertips when not one committee, Senate bill, or Bern docket sits inside these pine walls? Slide both warm hands smoothly beneath the soft linen along my waist and ribs and draw me flush against you.\nYes... right there along the warm hollow below my collarbone, slow and unhurried while my fingers weave softly into the hair at your nape. Ease the soft linen cleanly off my shoulder and pull me down beside you onto the warm quilt.\n\nFolded linen rests across the cedar bench as soft lamp light settles over skin and May night air.\n\nMIRIAM\nStay right here close over me, warm palms resting steady down my spine and hip while your mouth returns soft and deep to mine without hurrying a single breath of this May night. Not one parlor trick left anywhere in our lives, not one score kept, and nothing inside this cabin except two free adults choosing the exact same room. Tomorrow morning we pour Briggs dark Sumatran in bright sunlight and I climb that hill cleanly. Tonight hold me close against you, kiss me slowly, and let the Green Mountains keep watch until dawn."
    },
    {
      "beat_id": 270,
      "timestamp": "2027-05-14T09:15:00Z",
      "scene_title": "Honoring the Boundary",
      "player_input": "Cutting cleanly across an eleven-hour-and-thirty-five-minute overnight fade-to-black into blindingly clear Friday morning sunlight at 9:15 AM, May fourteenth inside our Route 12 cedar cabin, I pour two steaming mugs of openly bought coarse-grind dark Sumatran coffee from Briggs Coffee Roasters and lay the plain paper store receipt face-up beside Beat Sixteen's creased white index card and my intact October 2028 Bern censure slip (seventeen honest months still untouched) as Miriam slides her bound Stowe dissertation and June 2026 dairy-coop ledger cleanly into her leather satchel. Walking outside with her onto the sunlit pine gravel when Tobias Marsh's car crunches up the lane strictly off-clock to drive her up Alder Ridge, I stop squarely at the edge of the Route 12 gravel without asking for a one-day campus pass, kiss her cleanly in bright May sunlight, and confirm I will be right here on this porch tuning into Alder Ridge's lawful public webcast at ten-thirty sharp.",
      "clean_script": "FADE TO BLACK.\n\nEXT. ROUTE 12 CEDAR CABIN PORCH AND GRAVEL LANE - MORNING\n\nBlazing May sun warms green pines. Steam lifts from two Briggs dark Sumatran mugs beside the face-up receipt as Miriam buckles her satchel and Tobias Marsh steps out of his sedan on the gravel drive.\n\nTOBIAS\nNine-fifteen sharp, zero legal briefs inside my trunk, and Ruth just threatened Prof. Gert with a wooden spoon if he touches the celebration maple cake before four o'clock! Chairwoman Margaret Hollis, Prof. Beatrice O'Connor, Arthur, and visiting examiner Simone Deschamps are already setting up the second-floor seminar room, and Dr. Nora Lindholm saved two front seats by the north window!\nAlso checked the open public webcast link from Montpelier five minutes ago, Konrad: crystal-clear camera on the oak podium, zero campus trespass, wholly public civic stream starting at ten-thirty sharp!\n\nMiriam pauses beside the open passenger door, setting her hand lightly on Konrad's shoulder in the bright mountain air, her dark eyes clear and wholly unafraid.\n\nMIRIAM\nLook at you stopping dead clean at the edge of the Route Twelve gravel without once asking Arthur or Margaret Hollis for a sneaky one-day visitor badge! Seven months ago you surrendered your keycard at noon so Stowe would stay spotless, and today you are still honoring every foot of that line so nobody on Alder Ridge can ever whisper a shadow over my degree.\nKeep the Briggs pot warm and sit right on those sunlit cedar steps at ten-thirty with your coffee, Konrad! Simone Deschamps is NOT going to throw me softballs from Geneva, and I would not respect her if she did! When Tobias brings me back down this pine lane at four-fifteen carrying Ruth's maple cake, we pour two more cups and look straight at Monday's three clocks together!\n\nTOBIAS\nClimb aboard, soon-to-be Dr. Hale! Do not leave the porch until noon, Konrad, because you are about to hear the finest thesis defense Vermont has seen in twenty years!\n\nTobias's sedan eases smoothly back down the sunlit pines toward Route 100. On the quiet cedar table inside, Konrad's laptop screen glows open onto Alder Ridge's public doctoral-defense webcast portal counting down to 10:30 AM."
    },
    {
      "beat_id": 271,
      "timestamp": "2027-05-14T11:50:00Z",
      "scene_title": "Doctor Miriam Hale",
      "player_input": "Advancing two hours and thirty-five minutes to 11:50 AM Friday, May fourteenth while sitting completely silent on my sunlit Route 12 cedar porch beside a cooling mug of Briggs dark Sumatran coffee and Beat Sixteen's creased white index card, honoring my permanent Alder Ridge campus ban to the inch with zero microphone and zero campus presence, I watch Alder Ridge's open public doctoral-defense webcast reach its closing round inside the exact sunlit second-floor seminar room where our story began seven months ago. Watching with unmoving pride as visiting Geneva-Basel external examiner Prof. Simone Deschamps presses Miriam hard on whether rural Stowe truly scales across fragmented European welfare states and complex multi-comorbidity households, I listen as wholly trigger-free Miriam answers entirely on her own scholarly legs and Anthropology Chair Prof. Beatrice O'Connor calls the final roll.",
      "clean_script": "INT. ALDER RIDGE SECOND-FLOOR SEMINAR ROOM - LATE MORNING\n\nDazzling May sun floods the oak chamber. Miriam stands squared at the lectern opposite Chair Prof. Beatrice O'Connor, fifty-eight, Margaret Hollis, Prof. Gert, and Geneva examiner Prof. Simone Deschamps as Nora and Tobias watch from the packed gallery while Konrad watches silently off-campus over the public webcast.\n\nPROF. SIMONE DESCHAMPS\nOne final hard question before the committee deliberates, Ms. Hale, because I do not hand out easy passes to scholars I admire! Stowe's seventy-nine-point-three-percent voluntary retention at minus eighteen degrees is magnificent rural ethnography, yet rural Vermont dairy co-ops share tight neighborhood trust. Cross an ocean into fragmented multi-lingual European welfare cities, OR turn to page two-sixty-four of New England University Press's brand-new monograph showing voluntary adherence dropping to seventy-four-point-six percent among working adults juggling complex multi-comorbidity regimens! Where does plain-paper autonomy hit its real empirical ceiling?!\n\nMiriam rests both open hands flat on her bound Stowe manuscript, smiling dryly across the sunlit oak with utter, unscripted scholarly command.\n\nMIRIAM\nThank you for refusing softballs, Professor Deschamps, because that exact ceiling is the whole point of Chapter Five! First, plain-paper transparent exits did NOT stop at rural Stowe's seventy-nine-point-three percent: when sixty thousand urban, multi-lingual Boston renters in Dorchester saw a one-click bilingual door with zero hidden friction, voluntary retention hit SEVENTY-NINE-POINT-SIX PERCENT, and Worcester and Lowell adult refill pools hit EIGHTY-ONE-POINT-TWO PERCENT!\nSecond, I concede Mr. Julian Ferrara's seventy-four-point-six-percent multi-comorbidity finding completely without flinching! Complex dual-condition patients DO need active human outreach, bilingual clinic navigation, and paid shift-work support rather than passive mailers. What my dissertation proves is that ninety percent of every system still runs on gravity and fatigue, AND hiding punitive friction behind opaque denominators NEVER cures complexity; it drives shift workers into emergency rooms at thirteen-point-eight percent while hiding the bill! Real civic design meets the hard seventy-four-point-six-percent margin with daylight support, NEVER with covert traps!\n\nSilence hangs bright for two seconds before Prof. Simone Deschamps lowers her pencil with an unmistakable, beaming European nod beside Prof. Gert and Margaret Hollis.\n\nPROF. BEATRICE O'CONNOR\nZero further questions from this chair, and zero need for a closed hallway recess when four examiners already hold matching pens! Margaret Hollis, Arthur Gert, Simone Deschamps, record your ballots aloud onto Alder Ridge's permanent roll!\n\nPROF. SIMONE DESCHAMPS\nPass with highest distinction, unreservedly! That answer on multi-comorbidity daylight belongs in every ministry in Europe!\n\nPROF. GERT\nPass with highest distinction! Seven months ago an anthropologist told this hilltop what the remaining ten percent was for, and today she just proved it in stone!\n\nPROF. BEATRICE O'CONNOR\nUnanimous across all four chairs, with Chairwoman Margaret Hollis concurring! By authority of the Alder Ridge Seminar faculty, congratulations, DOCTOR MIRIAM HALE! Applause breaks warm across the packed room as Nora and Tobias leap to their feet while down Route Twelve on a sunlit cedar porch, the open public webcast carries every cheer cleanly across the hollow."
    },
    {
      "beat_id": 272,
      "timestamp": "2027-05-14T16:15:00Z",
      "scene_title": "Three Clocks in May",
      "player_input": "Advancing four hours and twenty-five minutes into golden Friday afternoon sunlight at 4:15 PM, May fourteenth on my Route 12 cedar cabin porch, I set five steaming mugs of openly bought Briggs dark Sumatran coffee with the plain store receipt face-up beside NEUP's clothbound hardcover, Beat Sixteen's creased white index card, and my intact October 2028 Bern censure slip (seventeen honest months still untouched, zero early commutation sought, permanent Alder Ridge campus ban honored to the foot). Meeting newly minted Dr. Miriam Hale straight at the cedar steps as Tobias Marsh, Prof. Gert carrying Ruth's warm maple cake, and Dr. Nora Lindholm pile out into the sunlit pines, I wrap my arms cleanly around Miriam in unhurried pride before we slice the cake and tap the porch speakerphone for Claire Hargrove, Dr. Rachel Solis, and Commissioner Harold Bellamy as Season Five's three May clocks lock down ahead of Chunk Twenty.",
      "clean_script": "EXT. ROUTE 12 CEDAR CABIN PORCH - LATE AFTERNOON\n\nGolden May sun floods pine planks. Newly minted Dr. Miriam Hale steps straight into Konrad's arms beside five Briggs dark Sumatran mugs, the face-up receipt, NEUP's hardcover, Beat Sixteen's card, and his intact Bern slip while Gert slices Ruth's maple cake beside Tobias and Nora as Claire, Rachel, and Harold Bellamy ring warm on speaker.\n\nPROF. GERT\nSlice thick, everyone! Ruth's maple cake for DOCTOR MIRIAM HALE, unanimous with highest distinction, and not one fairy-tale shortcut anywhere on our ledger: my Emeritus pension stays permanently gone, Konrad's Bern censure stays untouched at seventeen honest months, his Alder Ridge ban stayed spotless to the inch today, Amherst's two fellows remain honestly bridged to autumn, AND Tobias stayed one hundred percent off legal cases while playing finest chauffeur in Vermont!\n\nTOBIAS\nWait until you hear the applause on that webcast replay, Konrad: Simone Deschamps looked ready to carry Miriam straight onto a Swissair flight! Now let Boston say congratulations before Monday steals the whole calendar!\n\nCLAIRE HARGROVE (OVER SPEAKER)\nMassive congratulations, Doctor Miriam Hale, from all four Massachusetts Open Utility cities and three hundred eighty thousand zero-surcharge Health Connector adults! Now forgive me for putting Clock One straight beside your maple cake: Commissioner Harold Bellamy just got Harrisburg's Friday whip count, and Monday May seventeenth's Pennsylvania Senate preemption floor vote sits RAZOR-TIGHT, two votes from passing! Meanwhile Meredith O'Sullivan just locked Commonwealth Metro Health's CFO into slot one for Wednesday May nineteenth before House Energy and Commerce!\n\nCOMMISSIONER HAROLD BELLAMY (OVER SPEAKER)\nCongratulations, Doctor Hale, truly earned! Monday morning in Harrisburg I defend our Six-State Model Transparency Floor against my own Senate Commerce Chair, and Wednesday in Washington Claire, Martha Delgado, Rachel, and I put Baystate and Merrimack Valley's real numbers beside Commonwealth Metro's CFO! Hold the line cleanly from Vermont, Mr. Lindner; zero consulting across October 2028!\n\nNORA\nAnd Clock Two hits right behind Washington on THURSDAY, MAY TWENTY-FIRST in Bern! Dr. Claudia Steiner's clerk just reconfirmed our open-archive provenance docket on Helvetia-Rhein's BaFin thirteen-point-eight-percent curve, AND Christoph Baumann's Zurich rectorate called an emergency Monday trustee meeting over Helvetia-Rhein's frozen two-point-four million Swiss francs! One way or another, Zurich decides next week whether donors own its archive!\n\nThe speaker clicks warm and quiet. Dr. Miriam Hale pulls both NDA-free fellowship folders, Burlington and Basel-Geneva, cleanly onto the sunlit pine beside Beat Sixteen's creased white card, lifting her dark Sumatran mug gently to Konrad's.\n\nMIRIAM\nMonday Harrisburg, Wednesday Congress, Thursday Bern, and sitting squarely in the middle on TUESDAY, MAY EIGHTEENTH AT NOON sits Clock Three: my own unsteered pen choosing between Burlington and Basel-Geneva! Seven months from two secret coffees in a rainy library to Doctor Miriam Hale sitting in bright May sun with zero strings anywhere on this porch. Eat Ruth's maple cake while it is warm, everyone. Next week, two continents settle the final ledger!"
    }
  ]
}
```

---

## 3. Season 5 (FINAL SEASON) Act I Complete Ledger & Act II Launchpad (Entering Beat 273)

- **Cumulative Status:** **272 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-05-14T16:15:00Z`, 211 days across Seasons 1-4 + Season 5 Act I complete!).
- **Season 5 Act I Milestones (Beats 257-272):**
  1. **Dr. Miriam Hale (Age 25, 100% Trigger-Free: `active_miriam_triggers: []`):** On **Friday, May 14, 2027** (Beat 271), defended her Stowe dissertation completely on her own scholarly legs before Chair **Prof. Beatrice O'Connor**, **Margaret Hollis**, **Prof. Gert**, and visiting Geneva/Basel examiner **Prof. Simone Deschamps** (answering Deschamps's sharpest scalability & multi-comorbidity test by synthesizing Stowe `79.3%`, Dorchester `79.6%`, Worcester/Lowell `81.2%`, and Ferrara's `74.6%` complexity caveat!) to earn **Doctor Miriam Hale unanimously with highest distinction** while Konrad faithfully honored his permanent Alder Ridge campus ban off-campus via public webcast (Beats 270-271). Holds both NDA-free postdoctoral contracts (**Burlington Rural Civic Ethnography Fellowship** vs. **Basel/Geneva European Civic-Anthropology Seminar chair**, 9-month European residency / 13 months across the Atlantic before Oct 2028) for her autonomous **Tuesday, May 18 noon** choice!
  2. **Zurich 2024 Archive & Bern Docket 2028-09 (`trg_zurich_2028_archive_daylight_rule` + `trg_bern_third_party_harm_threshold`):** Bern Chair **Dr. Claudia Steiner** formally rejected Zurich's early-commutation trade (keeping Konrad's Oct 2028 censure 100% intact with ~17 honest months left!). Nora and Prof. Gert cleared 6 of Zurich's 7 unindicted 2024 commercial clients cleanly (sparing innocent contracts) while exposing client #7, **Helvetia-Rhein Consumer Credit**, still running `k = 0.138` live in April 2027. After Helvetia-Rhein invoked German-Swiss Banking Secrecy, Nora and Gert pierced it lawfully via wholly public **German BaFin 2026-2027 aggregate installment-dispute bulletins** (`13.8%` cliff, `p < 0.001`). Steiner summoned **Dr. Christoph Baumann** and Helvetia-Rhein to an emergency **Thursday, May 21 Bern Open Archive Provenance Hearing** right as Helvetia-Rhein retaliated by freezing **2.4M CHF** of Zurich's restructured graduate payroll (threatening 18 innocent Zurich PhDs; emergency Zurich rectorate session Monday May 17!).
  3. **NAIC Six-State Compact & Preemption Fight (`trg_national_open_actuarial_compact` + `trg_naic_model_transparency_floor`):** Massachusetts's May 1 zero-surcharge Health Connector rates launched cleanly across `380,000` working adults (Baystate `$34M` & Merrimack `$28M` safe, Commonwealth Metro lawfully keeping `$9M` Northstar track under open reporting, four-city Utility Board holding `79.6%`). When NHAA General Counsel **Meredith O'Sullivan** cropped Julian Ferrara's printed NEUP 6-page dissent (`74.6%`) to threaten `9-12%` small-group hikes, **Julian Ferrara** himself filed a blunt public DOI objection blasting NHAA for hiding his `13.8%`-ER confirmation! Konrad's unpaid six-foot windowsill observation planted `trg_naic_model_transparency_floor` on PA Insurance Commissioner **Harold Bellamy**, uniting six states (`PA, MA, CT, MN, VT, CO`). Rachel Solis debunked NHAA's fabricated `6.4%` NY reserve-deficit report, yet PA's Senate Commerce Chair fast-tracked preemption onto **Monday, May 17** (2 votes from passing!) and O'Sullivan placed **Commonwealth Metro Health's CFO** into slot one for **Wednesday, May 19 House Energy & Commerce**!
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon in Chunks 20-22):**
  - **Konrad Lindner (`pc_konrad`):** Oct 2028 Bern censure 100% intact (~17 honest months left), permanent Alder Ridge campus ban honored to the foot, 100% pre-Oct-2028 NEUP royalties escrowed, strictly unpaid author rail.
  - **Dr. Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)** ALWAYS!
  - **Prof. Gert (`npc_prof_gert`):** Emeritus pension permanently forfeited.
  - **Amherst 2 Deferred Fellows:** Remain honestly bridged to Autumn 2027.
  - **Tobias Marsh (`npc_tobias`):** Cleanly cleared by Judge Morales for ordinary non-legal friendship (zero legal advice!).
  - **Commonwealth Metro Health:** Lawfully kept its `$9M` Northstar commercial contract under open reporting.
  - **Zero HIPAA PII, consenting adults only (25+), zero em-dashes/en-dashes, zero rolling lexicon tics.**
- **Active Triggers Entering Chunk 20 (4 Tightly Plotted Season 5 Triggers, ZERO on Miriam!):**
  1. `trg_zurich_2028_archive_daylight_rule` (`active`, target: `npc_nora`)
  2. `trg_national_open_actuarial_compact` (`active`, target: `npc_claire_hargrove`)
  3. `trg_bern_third_party_harm_threshold` (`active`, target: `npc_claudia_steiner`)
  4. `trg_naic_model_transparency_floor` (`active`, target: `npc_harold_bellamy`)
