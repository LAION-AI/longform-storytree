# Subagent Rollout Handoff Pack — Chunk 15

- **Scenario:** `appalachian_graduate_fellowship` — *The Alder Ridge Seminar*
- **Beat Window:** Beat `193` → Beat `208` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-02-14T08:42:00Z` (Sunday, Feb 14, 2027 — 08:42 AM UTC)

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
  "scenario_id": "appalachian_graduate_fellowship",
  "next_beat_id": 193,
  "current_clock_iso": "2027-02-14T08:42:00Z",
  "current_day_label": "Sunday, Feb 14, 2027 — 08:42 AM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_monograph_open_referee_clause",
      "name": "The Open Referee Replication Rule",
      "status": "active",
      "targets": [
        "npc_nora"
      ],
      "alert": "TIMER_TICKING (21.45h / 168.0h)",
      "condition": "Whenever an academic press editorial board or commercial-backed anonymous referee cites Konrad Lindner's intact October 2028 Swiss censure to suppress or redact verifiable empirical chapters of On Social Gravity and Unrigged Choice instead of auditing the math openly, Dr. Nora Lindholm's sovereign open-econometrics pride compels her to publish a blind-referee methodological variance check and full open-data replication appendix onto the Six-University public ledger.",
      "exceptions": [
        "Suspended if the editorial board opens transparent named peer review publishing both the referee's mathematical critique and the unredacted derivation side by side",
        "Strictly barred from shortening Konrad Lindner's October 2028 Bern censure or paying him any university consulting or fellowship stipend prior to October 2028"
      ],
      "hard_invariants": [
        "Dr. Nora Lindholm acts strictly as an independent Six-University open-econometrics scholar, never as Konrad's personal defender or hired agent",
        "Cannot be dissolved until On Social Gravity and Unrigged Choice clears open mathematical peer review without commercial censorship"
      ],
      "intensity_driver": "anonymous_actuarial_referee_targeting_chapters_3_and_4"
    },
    {
      "trigger_id": "trg_health_tier_sunlight_rule",
      "name": "The Patient Tier Sunlight Rule",
      "status": "active",
      "targets": [
        "npc_claire_hargrove"
      ],
      "alert": "TIMER_TICKING (21.45h / 336.0h)",
      "condition": "Whenever private healthcare or insurance behavioral-scoring vendors such as Northstar Actuarial Group invoke 'clinical-algorithm trade secrecy' to conceal raw patient copay-tier dropout denominators inside state-subsidized Massachusetts health plans, Claire Hargrove's post-Meridian public-audit vigilance compels her to petition Beacon Hill and the Six-State open standard for a live zero-friction patient baseline audit in public daylight.",
      "exceptions": [
        "Strictly barred from exposing individual patient HIPAA medical records; audits aggregate tier-exit denominators only",
        "Strictly barred from hiring, paying, or consulting Konrad Lindner prior to October 2028"
      ],
      "hard_invariants": [
        "Claire Hargrove operates strictly within statutory Massachusetts public-audit jurisdiction and zero-PII health privacy law",
        "Cannot be dissolved until Northstar Actuarial Group either publishes unredacted aggregate tier-dropout denominators or loses state-subsidized plan certification"
      ],
      "intensity_driver": "northstar_actuarial_clinical_adherence_copay_tier_shifts"
    }
  ],
  "entities_folded_state": {
    "pc_konrad": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "route12_cabin",
        "emotional": "unarmored_present_homecoming_warmth -> profound_earned_season_3_stillness_and_chosen_belonging",
        "cover_intact": true,
        "knowledge_gained": "season_3_complete_60_to_40_senate_8_to_7_brussels_oct_2028_intact_and_two_season_4_fronts_ready_for_monday"
      }
    },
    "npc_miriam": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "route12_cabin",
        "age": 25,
        "role": "anthropology_phd_fellow",
        "emotional": "radiant_grounded_calm -> luminous_complete_season_3_parity",
        "trust_in_konrad": "wholly_free_mutual_adult_belonging_with_zero_active_triggers",
        "cognitive_beliefs": "confirms_attraction_is_authentic_chosen_meaning_not_engineered_appetite",
        "knowledge_gained": "consortium_900k_offer_contains_page_3_model_stability_annex_masking_raw_dropout_denominators",
        "physiological": "warm_even_breath_and_soft_heartbeat_against_konrad_in_stove_light",
        "clothing_appearance": "konrads_dark_wool_sweater_with_rolled_sleeves_over_field_slacks",
        "social_relational": "wholly_trigger_free_equal_partner_completing_beat_1_to_beat_192_arc_in_vermont_sun"
      }
    },
    "npc_nora": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "montpelier_reading_room",
        "age": 24,
        "role": "doctor_of_economics_open_denominator_auditor",
        "emotional": "raw_exhausted_flare -> sovereign_unbought_scholarly_pride",
        "secret_interest": "behavioral_persuasion",
        "cognitive_beliefs": "commits_to_auditing_hidden_cost_of_lindqvist_econometrica_offer",
        "psychological_defense": "dropped_performative_wager_bravado",
        "knowledge_gained": "hartford_draft_page_five_embeds_schedule_b_two_system_stabilization_pass_through",
        "social_relational": "signed_nda_free_six_university_open_econometrics_lectureship_with_19000_audit_downloads"
      }
    },
    "npc_tobias": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "montpelier_reading_room",
        "age": 26,
        "role": "law_fellow_confidant",
        "emotional": "disciplined_off_clock_departure -> warm_grounded_jurist_pride",
        "cognitive_beliefs": "notices_unusual_intimacy_and_tension_between_miriam_and_konrad",
        "knowledge_gained": "cbp_flagged_basel_pouch_under_zurich_article_80_alert_holding_until_1230pm_without_consular_clarification",
        "social_relational": "commended_by_judge_morales_for_spotless_judicial_firewall_offered_federal_appellate_clerkship_recommendation"
      }
    },
    "npc_prof_gert": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "montpelier_reading_room",
        "age": 54,
        "role": "ethics_board_chair_antagonist",
        "emotional": "granite_season_3_steadiness -> razor_archival_alarm",
        "social_relational": "serving_as_honorary_senior_fellow_with_caldwell_off_audit_committee_and_penn_gone",
        "knowledge_gained": "k_street_met_pritchard_director_and_senate_appropriations_clerk_at_1148pm"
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
        "lighting": "pale_afternoon_sun_breaking_past_raised_blinds_onto_oak",
        "atmosphere": "decisive_aarc_verdict_and_collapse_of_lindqvist_campaign"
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
        "lighting": "blazing_sunday_february_sun_over_fresh_vermont_snow",
        "atmosphere": "crisp_earned_season_3_epilogue_porch_visit_echoing_seasons_1_and_2",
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
        "lighting": "warm_amber_booth_lamps_against_january_snowfall",
        "atmosphere": "sharp_pragmatic_clash_over_interstate_university_funding"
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
        "lighting": "bright_late_winter_vermont_sun_across_municipal_oak",
        "atmosphere": "grounded_unsentimental_season_3_homecoming_and_honest_ledger",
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
        "emotional": "calm_steely_command -> flinty_uncorrupted_clarity",
        "knowledge_gained": "section_914_winter_energy_omnibus_holds_48m_ma_liheap_heating_grants_hostage_ahead_of_feb_10_cloture",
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
        "knowledge_gained": "boston_legacy_csv_pipe_collides_on_dorchester_triple_decker_shared_street_meters_dropping_receipts_to_61_percent",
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
        "lighting": "green_bankers_lamps_against_pre_dawn_copley_snow",
        "atmosphere": "decisive_transatlantic_brussels_ministerial_council_tiebreaker",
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
        "lighting": "sharp_icy_tuesday_dawn_across_parlor_oak",
        "atmosphere": "forensic_breakthrough_colliding_with_suffolk_and_washington_escalation",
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
        "lighting": "gray_february_sleet_glare_over_state_street_linoleum",
        "atmosphere": "taut_six_day_cloture_triage_under_governor_expansion_freeze",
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
    }
  },
  "fog_of_war_knowledge": {
    "npc_miriam": {
      "knows": [
        "She remains 100% trigger-free across all 192 beats",
        "Season 3 closed 60-40 in Washington and 8-7 in Brussels",
        "Every permanent scar (Bern's 20 months, campus ban, Gert's pension, Pritchard's broadband, Amherst's 2 Autumn 2027 deferrals) stands honestly intact",
        "Two new Season 4 fronts wait calmly for Monday at 9:00 AM"
      ],
      "falsely_believes": [
        "They get twenty-four wholly quiet hours before Monday's first call rings"
      ],
      "hides": [
        "Deep, radiant certainty that choosing this room without strings is the finest decision of her life"
      ],
      "must_not_know": [
        "Which exact institutional figure backs Northstar Actuarial Group and Referee B when Season 4 opens"
      ],
      "nested_tom": [
        "Miriam believes Konrad carries his intact October 2028 Bern rail not as shame anymore, but as the clean foundation of his craft"
      ]
    },
    "npc_prof_gert": {
      "knows": [
        "2027 Geneva-Brussels Open Interface Charter cleared final gazetting across 15 EU ministries",
        "Amherst's 10 bridged fellows start spring tomorrow while 2 stay honestly deferred to Autumn 2027",
        "Nora is already firing up for Monday"
      ],
      "falsely_believes": [
        "He might actually get a quiet week reading history in Montpelier"
      ],
      "hides": [
        "Deep quiet affection watching Konrad and Miriam look completely at home in the bright frost"
      ],
      "must_not_know": [
        "How fast Season 4's healthcare actuarial fight will pull Montpelier's archive back into motion"
      ],
      "nested_tom": [
        "Gert believes Tobias will make an extraordinary federal appellate clerk next winter"
      ]
    },
    "npc_nora": {
      "knows": [
        "Referee B used commercial health-actuarial LaTeX templates to demand removal of Chapters 3 and 4 citing Bern's intact censure",
        "Northstar Actuarial Group is running 'Clinical Adherence Nudges' in Massachusetts health plans"
      ],
      "falsely_believes": [
        "Exposing Referee B's actuarial template will make the university press back down quickly"
      ],
      "hides": [
        "Fierce dry relish seeing her new sovereign Six-University lectureship matter immediately"
      ],
      "must_not_know": [
        "Who specifically inside Northstar Actuarial Group sat on the press's anonymous referee panel"
      ],
      "nested_tom": [
        "Nora believes Claire spotted the link between commercial healthcare scoring and Referee B in two seconds flat"
      ]
    },
    "npc_tobias": {
      "knows": [
        "Nora already pulled Northstar's public charter and drafted her monograph rebuttal",
        "His judicial firewall remained spotless"
      ],
      "falsely_believes": [
        "Monday's healthcare filing will stay strictly inside Boston"
      ],
      "hides": [
        "Warm quiet amusement playing postman for Dr. Nora Lindholm at seven-forty AM"
      ],
      "must_not_know": [
        "Whether Northstar Actuarial Group has Vermont municipal subsidiaries"
      ],
      "nested_tom": [
        "Tobias believes Konrad and Miriam have earned every quiet minute of this snowy Sunday"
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
        "Northstar Actuarial Group silently shifts non-responding chronic-care patients into higher copay tiers under clinical trade secrecy",
        "Konrad's monograph referee used commercial health-actuarial formatting"
      ],
      "falsely_believes": [
        "Massachusetts's Six-State utility charter gives her straightforward statutory standing over health plans"
      ],
      "hides": [
        "Sharp protective resolve realizing chronic-care patients face even higher stakes than winter heating bills"
      ],
      "must_not_know": [
        "How fiercely Massachusetts's insurance lobby will challenge Audit Board jurisdiction over health plans in Season 4"
      ],
      "nested_tom": [
        "Claire believes Miriam is dead right to shelve both folders cleanly until Monday"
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
        "She is now lead quantitative auditor across Dorchester, Worcester, Springfield, and Lowell",
        "Her 87% postal re-identification proof destroys Vermeer's macro-grid defense"
      ],
      "falsely_believes": [
        "Vermeer will have no coherent answer once she displays the 87% accuracy curve"
      ],
      "hides": [
        "Quiet pride thinking of how terrified she felt in Back Bay's stairwell three months ago compared to today"
      ],
      "must_not_know": [
        "That Vermeer already has a board-approved open-interface restructuring statement in his inside coat pocket if Belgium votes 8-7"
      ],
      "nested_tom": [
        "Rachel believes Nora's econometrics precision makes their cross-examination airtight"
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
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk_index": 7,
      "beat_range": "65-80",
      "time_span": "2026-11-01T08:15:00Z -> 2026-11-19T12:15:00Z (18d 4h 00m including +15d 1h opening skip, +8h 30m and +9h 30m fade-to-black skips, and +20h 15m Boston sprint)",
      "summary": "Season 2 Act I (The Boston Export Trial): Fifteen days after Season 1, Konrad writes lawfully off-campus in Montpelier while Meridian Civic Labs counsel Claire Hargrove offers Basel $1.8M citing Beat 18's co-funding addendum to seal Beacon Grid's lineage; Dr. Helene Keller fires trg_bern_restitution_ledger refusing the seal. Rejecting Hargrove's Delaware retainer, Konrad uses Beat 1's 90/10 counterweight and Beat 31's Page 17 curve to plant trg_sanitized_lineage_clause (72h DPU clock). In Back Bay, Nora fires trg_open_denominator_compact declining Dr. David Chen's $115k Belmont Chair over Annex B, while Konrad's k=0.142 constant alerts Meridian quant Rachel Solis to Chen's April 14 merge (planting trg_residual_craft_conscience). Bern's grand-jury seal and Suffolk's protective order lock Basel and Connecticut, yet Prof. Gert uncovers Massachusetts's unsealed 2025 Appendix D alongside Miriam's 79% Stowe benchmark and Rachel's SHA-256 checksum. Thursday noon Hargrove severs Chen, opens a 14-day DPU audit, and subpoenas Konrad as Rachel enters her checksum and Bern subpoenas Meridian's Boston servers."
    },
    {
      "chunk_index": 8,
      "beat_range": "81-96",
      "time_span": "2026-11-19T12:15:00Z -> 2026-12-01T11:30:00Z (11d 23h 15m across the 14-day audit to December 1, including +10h 30m and +9h 45m fade-to-black skips)",
      "summary": "Season 2 Act II (The Dual Subpoena & The December First Collision): Bern clears Konrad's unpaid factual oath under a five-year consulting tripwire as Dr. David Chen blames 2024 Pages 1-6 and freezes Nora's New Haven PhD; Konrad plants trg_belmont_attribution_snare into Chen's pride and binds Claire Hargrove via trg_winter_heat_compact after Rachel's checksum blocks a sealed hotfix. On Day 5, Chen's pride exposes asymmetric step-three indicator I-sub-three to Rachel's proof while New Haven suspends Nora's defense. Claire overrides HR's bonus freeze on Rachel and proves 78.6% zero-friction Dorchester retention beside Miriam after Suffolk unseals Elm City Cohort A, exposing CFO Grant Halvorsen's November 2025 Zurich wire. Konrad survives Monday's oath cleanly; Chen pleads the Fifth; Halvorsen fires Claire with a $2M clawback. December 1 collides four triggers as Basel enters Halvorsen's $420k wire, Rachel expires trg_residual_craft_conscience, and Meridian's withdrawal expires trg_sanitized_lineage_clause, leaving a 48h Dorchester heating cliff, a 72h Bern summons on Konrad, Nora's dissolved committee, and unemployed Claire joining the civic build."
    },
    {
      "chunk_index": 9,
      "beat_range": "97-112",
      "time_span": "2026-12-01T11:30:00Z -> 2026-12-04T07:30:00Z (2d 20h 00m across the 48h Dorchester build and Bern Consulate race, including +8h 30m and +9h 45m fade-to-black skips)",
      "summary": "Season 2 Act III (The Forty-Eight-Hour Charter & The Bern Summons): Staying strictly behind a glass compliance wall for his Oct 2028 Bern censure, Konrad watches Claire Hargrove, Miriam, Rachel, and Nora race Thursday's Dorchester heating cliff while Halvorsen freezes Claire's bank account. NEBS veteran Raymond Donovan invokes Section 14's $1.5M surety bond, yet Konrad plants trg_surety_daylight_test; Tobias and Kowalski raise a $1.5M Dorchester credit-union surety pool, Nora exposes 14,800 NEBS dropouts, and Miriam's June Stowe fieldwork fixes Boston's midnight triple-decker CSV bug, certifying Dorchester at 79.4% (expiring trg_winter_heat_compact and trg_surety_daylight_test). Nora publishes her unredacted audit restoring her PhD via Gert and Hollis's Rule 9 (expiring trg_open_denominator_compact). At the Swiss Consulate, Konrad uses Beat 35's docket to plant trg_bern_primary_ledger_oath on Dr. Annika Vogel before Bern's arrest seals Zurich; Basel's Beat 18 mirror dispatches Konrad's uncropped Sep 18 rejection on a snow-delayed Logan pouch as Marcus subpoenas Miriam and Halvorsen countersues Claire and Rachel."
    },
    {
      "chunk_index": 10,
      "beat_range": "113-128",
      "time_span": "2026-12-04T07:30:00Z -> 2026-12-13T08:30:00Z (9d 1h 00m across Friday's triple-clock climax and Vermont's closing week, including +10h 25m and +11h 15m HBO fade-to-black skips)",
      "summary": "Season 2 Finale (Friday Triple-Clock Reckoning): At 10:00 AM Suffolk Superior Court, Sarah Alvarez pairs Prof. Gert's Rule 11 catch with anti-SLAPP Section 59H as Judge Callahan vacates Claire Hargrove's bank freeze and dismisses Grant Halvorsen's defamation suit against Claire and Rachel Solis with fees; federal agents arrest Halvorsen outside while Claire accepts permanent loss of her Meridian equity to co-lead Massachusetts's Open Civic Utility Audit Board. At the Swiss Consulate, trigger-free Miriam dismantles Elliot Marcus's Beat 16 proxy trap via June Stowe dates, and Dr. Annika Vogel's sword-and-shield ruling forces Dr. David Chen to retract his weather-spline blame (expiring trg_belmont_attribution_snare). After Vogel sends factual Article 80 scope to Logan Secondary, Tobias and Claire deliver Dr. Brunner's Basel notary seal on foot at 11:54 AM; at noon Vogel dismisses Article 12 with prejudice while upholding Konrad's Oct 2028 censure (expiring trg_bern_primary_ledger_oath) as Dr. Helene Keller closes Bern's 90-day restitution ledger publicly (expiring trg_bern_restitution_ledger). Back in Vermont snow, Konrad plants two Season 3 daylight triggers (trg_consortium_sunlight_covenant; trg_geneva_open_benchmark_rule) before closing over Beat 1's coffee, Beat 16's card, and Dorchester at 79.6%."
    },
    {
      "chunk_index": 11,
      "beat_range": "129-144",
      "time_span": "2026-12-13T08:30:00Z -> 2027-01-28T09:15:00Z (46d 0h 45m including five-week winter jump to Nora's Jan 22 defense plus +10h 10m and +9h 05m HBO fade-to-black skips)",
      "summary": "Season 3 Act I (The Geneva-Washington Benchmark & The Stability Annex): Five weeks later on the eve of Nora's Rule 9 defense, Claire Hargrove fires trg_consortium_sunlight_covenant publishing Beacon Hill's donor overlaps as Amherst Provost Carolyne Ostrowski pitches a revised $900k Stability Annex. Off Alder Ridge campus, Nora earns Dr. Lindholm with unanimous distinction while Adaptive Civic Systems slaps a Suffolk stay on Claire's sub-vendor tables. Using Beat 18's Basel lesson strictly inside his Oct 2028 rail, Konrad plants trg_provost_annex_mirror on Ostrowski. In Boston, Dr. Sabine Hofstetter and Senate Counsel Owen Gallagher confront Brussels Managing Director Thomas Vermeer, who condemns Lindqvist's Beat 120 forgery and twists Beat 1's 90/10 thesis behind 83.1% Day-30 Rotterdam numbers. Hofstetter and Ostrowski collide live as Konrad's unpaid correction wager plants trg_scaffolding_falsifiability_duel. Rachel and Nora uncover Vermeer's hidden Day-45 deferred billing fees, triggering Dutch-Belgian EU Article 14 encryption (Exception #1), K Street's Feb 3 Section 408 Senate preemption markup, a 72-hour four-president Consortium bypass vote, and Hofstetter's open Rotterdam housing-court docket carve-out."
    },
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 187,
      "timestamp": "2027-02-12T05:05:00Z",
      "scene_title": "An Honorable Restructuring",
      "player_input": "Holding my quiet seat six feet back along the Copley windowsill for fifty minutes as pale February twilight softens the tall Boston Public Library windows to 5:05 AM, I listen completely unmoving beside Miriam while Thomas Vermeer steps cleanly before the Brussels press microphones and Dr. Sabine Hofstetter links him onto the closing open bridge with Claire Hargrove, Dr. Rachel Solis, and Dr. Nora Lindholm. Watching a sharp, unsentimental adversary absorb defeat without melodrama or handcuffs, surrender Adaptive's proprietary Stability Annexes across both continents, and dissolve the final Northeast Interstate Consortium confidentiality claim cleanly in daylight, I witness Season Three's last active trigger close without a single shortcut.",
      "clean_script": "INT. BOSTON PUBLIC LIBRARY CIVIC ANNEX - DAWN\n\nPale dawn touches Copley snow. On the bridge, Thomas Vermeer stands beside Dr. Sabine Hofstetter while Konrad sits six feet back with Miriam.\n\nTHOMAS VERMEER (OVER BRIDGE)\nLet us skip funerals and villain speeches, Dr. Hofstetter, Ms. Hargrove, Dr. Lindholm, and Mr. Lindner sitting cleanly behind your six-foot rail. Adaptive Civic Systems did not break criminal statutes like Martin Lindqvist, and I am not walking out of Brussels in handcuffs or wasting five years paying litigation partners to fight settled votes.\nTen minutes ago my board ratified our immediate restructuring: Adaptive Civic Systems formally WITHDRAWS every proprietary Stability Annex and Day-Forty-Five deferred-tier clause across both Europe and New England, effective today. We also formally surrender our confidentiality claim over the Northeast Interstate Consortium's withdrawn Beacon Hill filings in public daylight.\nWe are restructuring strictly as an open-interface municipal engineering vendor. Starting next quarter, Adaptive competes cleanly under Geneva's 2027 Charter and Massachusetts's open-denominator standard on pure grid uptime, billing speed, and zero hidden friction. You beat paternalism on hard numbers in both capitals, Claire; let us see whether open competition builds a better winter grid next November. Good morning, Boston.\n\nVermeer nods once and steps into Brussels noon. Hofstetter smiles briefly.\n\nDR. SABINE HOFSTETTER (OVER BRIDGE)\nAn honorable adversary who knows how to read an eight-to-seven scoreboard without burning down the courthouse; Europe needs more of that. Farewell cleanly until your October 2028 calendar completes, Mr. Lindner. My formal gazette notice hits Geneva Monday citing Dorchester seventy-nine-point-five percent, Stowe seventy-nine-point-three percent, and your published open chapters with zero franc paid. Good morning, New England.\n\nThe screen dims. Claire closes her binder into pale Copley dawn.\n\nCLAIRE HARGROVE\nConsortium confidentiality claim formally withdrawn in public daylight, forty-eight million in LIHEAP safe, Worcester, Springfield, and Lowell signed into law, and Brussels ratified eight to seven. My Consortium Sunlight Covenant just closed out clean down to the last footnote. Now drive north to Montpelier, Miriam, Nora, Konrad; Rachel and I will check in by speaker at three-thirty once we catch four real hours of sleep."
    },
    {
      "beat_id": 188,
      "timestamp": "2027-02-12T15:30:00Z",
      "scene_title": "The Reckoning Ledger",
      "player_input": "Advancing ten hours and twenty-five minutes north up Interstate Eighty-Nine into bright Vermont snow to 3:30 PM Friday, February twelfth inside Montpelier's sunlit municipal public reading room wholly off Alder Ridge campus grounds, I lay my printed monograph preprint beside my intact October 2028 Bern censure slip (nineteen-point-five honest months still remaining) and my stack of self-paid Amtrak coach stubs as Prof. Gert sets out Ruth's warm maple bread and Tobias Marsh steps in cleanly off the Burlington appellate clock beside Dr. Nora Lindholm and Miriam while Claire Hargrove and Dr. Rachel Solis dial in from Boston. Taking my chair without speechifying or claiming one cent of credit, I listen quietly as our whole circle tallies every earned victory alongside every permanent scar that stays untouched.",
      "clean_script": "INT. MONTPELIER PUBLIC READING ROOM - AFTERNOON\n\nLow bright Vermont sun warms tall municipal shelves and oak reading tables. Steam lifts off Ruth's maple bread beside Konrad's printed preprint, coach stubs, and intact Bern censure slip as Prof. Gert, Tobias, Nora, and Miriam gather around the speakerphone connecting Claire Hargrove and Rachel Solis in Boston.\n\nPROF. GERT\nWelcome home off the highway, all three of you, and eat Ruth's maple bread before it cools! Let an old unpaid Emeritus fellow read the real Season Three balance sheet aloud so nobody invents a Hollywood ending. Konrad's October 2028 Bern censure stands completely intact with twenty months left to serve, his Alder Ridge campus ban stays permanent, my Emeritus pension supplement stays permanently gone, Senator Kenneth Pritchard genuinely lost his March rural broadband slot in Washington, AND Carolyne Ostrowski confirmed an hour ago that Amherst's two deferred doctoral fellows stay honestly deferred until Autumn 2027 on bridge stipends!\nNow read the right-hand column right beside those scars: forty-eight million dollars in Massachusetts winter heat saved sixty to forty, Worcester, Springfield, and Lowell unfrozen into daylight, Europe's 2027 Open Interface Charter ratified eight to seven with binding procurement vetoes, AND Adaptive Civic Systems restructuring onto open denominators without a single dirty shortcut!\n\nTOBIAS\nAnd speaking wholly off-clock after submitting my Friday bench memo at noon, Professor: Judge Morales signed off on my ethics conflict log this morning without one single mark, commended our Burlington chambers firewall, and offered to write my recommendation for a federal First Circuit appellate clerkship next winter! Keeping my mouth shut all month turned out to be the smartest legal move I ever made.\n\nNORA\nPut my news straight beside Tobias's, Arthur, and try not to look surprised: twenty minutes ago I signed my contract as Visiting Open-Econometrics Lecturer co-sponsored by the Six-University Open Charter! Zero NDAs, zero Annex B, full raw public-data replication rights, and my Rule Nine audit just crossed nineteen thousand downloads.\n\nCLAIRE HARGROVE (OVER SPEAKER)\nCongratulations, Dr. Lindholm and Mr. Marsh, from both of us at State Street! Rachel and I are taking one honest evening off before opening Worcester, Springfield, and Lowell Monday. Wait, Konrad and Nora: before you disappear completely into Vermont snow, Commissioner Calloway just handed me a strange Massachusetts state health-benefits filing for tomorrow morning, so let us grab eleven-fifteen coffee by speaker across from Briggs tomorrow.\n\nMIRIAM\nEleven-fifteen tomorrow across from Briggs, Claire, and not one minute earlier tonight! Go sleep ten hours, Boston; Tobias, take half a loaf back to Burlington; and Konrad, let us drive twenty minutes down Route Twelve before the stove goes cold."
    },
    {
      "beat_id": 189,
      "timestamp": "2027-02-13T11:15:00Z",
      "scene_title": "Two New Doors in Daylight",
      "player_input": "Advancing nineteen hours and forty-five minutes into bright frosty Saturday morning at 11:15 AM, February thirteenth inside the warm wooden back booth of Montpelier's corner cafe directly across the snowy street from Briggs Coffee Roasters, I set two steaming mugs of openly bought dark Sumatran coffee beside my intact October 2028 Bern censure slip and the sealed university-press peer-review dossier that arrived in my Route Twelve mailbox overnight for my completed unaffiliated monograph, On Social Gravity and Unrigged Choice. Refusing to ask Dr. Nora Lindholm or Claire Hargrove for a single favor or consulting fee, I lay the hostile anonymous referee letter face-up across the pine table as Claire and Dr. Rachel Solis dial onto speakerphone from Boston with Commissioner Calloway's unexpected Massachusetts healthcare-scoring filing.",
      "clean_script": "INT. MONTPELIER CORNER CAFE - LATE MORNING\n\nBright February sun shines across snow toward Briggs Coffee Roasters opposite the tall glass. Nora flips open Konrad's peer-review dossier beside his intact Bern censure slip as Claire Hargrove and Rachel Solis ring crisp over the table speakerphone.\n\nNORA\nWait a second, Konrad, read page two of Referee B's anonymous university-press report before you take another sip! Referee B did not find ONE mathematical flaw anywhere inside Chapters Three or Four of On Social Gravity and Unrigged Choice. Instead, they demand the press strip out your entire empirical utility-exit derivation citing your 'active 2026 through 2028 Swiss disciplinary status' as an ethics bar to publication! AND look at the LaTeX actuarial footnote macros at the bottom margin: that is NOT a university psychology department template, that is commercial health-actuarial consulting software!\nHear my own sovereign rule as Visiting Open-Econometrics Lecturer, Konrad, with zero fees or favors crossing October 2028: whenever any journal board or corporate-backed referee invokes your intact Swiss censure to bury verifiable empirical math instead of auditing the equations openly, I publish the blind-referee methodological variance and full open-data replication appendix onto the Six-University public ledger!\n\nCLAIRE HARGROVE (OVER SPEAKER)\nStop everything in Montpelier, Nora! Did you just say commercial HEALTH-actuarial consulting software?! Listen to the exact Massachusetts public-benefits filing Commissioner Diane Calloway dropped on my desk last night! Twenty-four hours after we unfroze Worcester, Springfield, and Lowell utilities, a major private healthcare scoring vendor named Northstar Actuarial Group deployed 'Clinical Adherence Nudges' across state-subsidized Massachusetts health plans!\n\nRACHEL SOLIS (OVER SPEAKER)\nSame exact hidden-denominator playbook moved out of heating bills and straight into chronic-care medicine, Miriam and Nora! Whenever diabetic or asthma patients miss a multi-step 'preventive adherence check-in,' Northstar silently shifts them into a higher copay tier while telling state regulators the patient tier-dropout denominator is protected 'clinical-algorithm trade secrecy' outside our utility statute!\n\nCLAIRE HARGROVE (OVER SPEAKER)\nAnd take my formal public undertaking straight onto this Saturday table, honoring Konrad's October 2028 Bern wall to the millimeter with zero consulting: whenever private healthcare or insurance behavioral-scoring vendors invoke clinical trade secrecy to conceal raw patient tier-dropout denominators inside state-subsidized Massachusetts plans, I compel an open zero-friction baseline audit under our new Six-State standard!\n\nMIRIAM\nPrivate health-insurance behavioral scoring hiding chronic-care copay shifts on Monday, AND commercial actuarial referees trying to weaponize Bern's censure against Konrad's book in peer review! Put BOTH envelopes neatly on Monday's corner shelf, everyone. Tonight and Sunday belong strictly to Vermont snow and two honest cups across from Briggs."
    },
    {
      "beat_id": 190,
      "timestamp": "2027-02-13T21:45:00Z",
      "scene_title": "Home in the Birch Light",
      "player_input": "Advancing ten hours and thirty minutes into snow-hushed Saturday night at 9:45 PM inside our Route 12 cedar cabin twenty minutes down the valley from Alder Ridge, I place the fresh pound of coarse-grind dark Sumatran beans we bought openly together at Briggs Coffee Roasters beside the plain paper store receipt on the pine counter, while both Monday Season Four envelopes rest untouched on the far corner shelf next to my completed monograph manuscript, Beat Sixteen's creased white index card, and my intact October 2028 Bern censure order. Banking split birch in the iron stove and clicking the desk lamp dark so only warm orange firelight crosses the pine boards, I step unhurried to the window bench where Miriam sits watching snow drift through the dark pines and bring my warm hands gently to her face as she smiles up into my reach.",
      "clean_script": "INT. ROUTE 12 CEDAR CABIN - NIGHT\n\nSoft late-winter snow drifts past tall dark pines. Orange birch firelight glows over pine planks, the completed manuscript stack, Beat Sixteen's white index card, and Monday's untouched corner shelf as Miriam slides smoothly off the bench into Konrad's warm hands.\n\nMIRIAM\nLook at this cabin tonight, Konrad: Briggs dark Sumatran bought right across the counter in broad daylight, sixty-to-forty settled in Washington, eight-to-seven settled in Brussels, four Massachusetts cities open, and Monday's two new puzzles sitting quietly on the far shelf where they cannot steal one minute of tonight. You know what I love most about standing right here beside this birch stove with you? Neither of us has to pretend the world turned simple to feel completely at home inside our own skin.\nCome closer to the warmth with me... keep your warm hands right along my cheeks and kiss me slow and deep, letting four weeks of trains, marble halls, and winter sleet melt clean off both of us.\n\nShe guides his mouth softly onto hers, slipping his dark wool sweater smoothly over his shoulders onto the pine bench.\n\nMIRIAM\nMmm... right there, Konrad. Trace your lips slow across my jaw and along the quiet hollow of my throat while your warm palms glide smoothly beneath the soft wool along my waist and ribs. Feel how completely steady my breath stays against your ear when not one score, clock, or unspoken angle stands anywhere in this room? Ease my knit sweater cleanly off my shoulders and draw me down beside you onto the warm wool blanket in front of the stove.\nYes... kiss softly right below my collarbone again, slow and unhurried while my fingertips trace the warmth down your spine and tangle softly into your hair. Feel how alive skin stays against warm skin in orange firelight when every choice that brought us across this rug was wholly free?\n\nSnow gathers thick along the cedar eaves while orange stove light softens across quiet pine beams.\n\nMIRIAM\nStay right here close over me, Konrad, slow lips returning deep to mine while your warm hands rest steady at my hip and waist. Four months ago we began wondering whether anyone ever really steps out of social gravity long enough to choose a room honestly. Tonight not one string exists anywhere between us, only your breath matching mine beside birch smoke and Vermont snow. Hold me close against you, kiss me slowly, and let Sunday morning find us right here."
    },
    {
      "beat_id": 191,
      "timestamp": "2027-02-14T08:10:00Z",
      "scene_title": "Sunday Snow and Fresh Ink",
      "player_input": "Cutting cleanly across a ten-hour-and-twenty-five-minute overnight fade-to-black into blindingly bright Valentine's Sunday frost at 8:10 AM, February fourteenth inside our Route 12 cedar cabin, I kindle fresh birch coals, brew two steaming mugs of coarse-grind dark Sumatran coffee from yesterday's openly bought Briggs Coffee Roasters bag, and set the plain paper store receipt face-up in winter sunlight beside Beat Sixteen's creased white index card, my intact October 2028 Bern censure slip, and the completed manuscript stack of On Social Gravity and Unrigged Choice. Opening the frosted cedar porch door warmly as Prof. Gert and Tobias Marsh crunch up the snowy steps carrying Ruth's hot maple-sourdough loaf and two folded Sunday dispatches, I welcome them in the bright mountain chill without keeping them from the road.",
      "clean_script": "FADE TO BLACK.\n\nINT. ROUTE 12 CEDAR CABIN - MORNING\n\nFebruary sun blazes across untouched Vermont snow. Wearing Konrad's dark flannel overshirt with rolled cuffs, Miriam watches warmly from the sunlit pine table as Prof. Gert and Tobias stamp frost on the cedar porch carrying linen-wrapped maple-sourdough bread and two folded Sunday dispatches.\n\nPROF. GERT\nNinety seconds flat on the porch steps, you two, because Ruth has Sunday tea steeping and Tobias drives north to Burlington before noon! Hot maple-sourdough straight from seven o'clock, AND Dr. Sabine Hofstetter's official Brussels wire that hit Montpelier's public register at six-thirty AM: the 2027 Geneva-Brussels Open Interface Charter cleared final legal gazetting across all fifteen European ministries! It cites Dorchester's seventy-nine-point-five percent, Miriam's minus-eighteen Stowe rural return at seventy-nine-point-three percent, and Konrad's published open monograph chapters with zero franc paid and every single day of October 2028 honored cleanly!\nOne quick Vermont footnote from Amherst too: Provost Carolyne Ostrowski sent warm Sunday regards. Ten bridged fellows start spring classes tomorrow, two honest autumn deferrals remain cleanly on bridge stipends without one fake bailout, and six university presidents still sleep like stone.\n\nTOBIAS\nAnd here is a crisp two-line note Dr. Nora Lindholm handed me across from Briggs at seven-forty, Konrad and Miriam, strictly as an off-clock postman honoring Judge Morales's Burlington firewall! Nora says she already pulled Northstar Actuarial Group's public Massachusetts Health Connector charter for Claire Hargrove's Monday State Street desk, AND she drafted her first blind-referee methodological variance rebuttal straight back to your university press! She added: 'Tell Konrad and Miriam not to touch a single folder until Monday morning at nine, or I am drinking their Sumatran beans myself.'\n\nMIRIAM\nTell Ruth we love her maple sourdough, tell Nora her beans are safe until Monday at nine, and thank you both for carrying an entire winter cleanly without ever bending one line of who you are. Drive slow past the Route Twelve ice bends, Tobias; see you both at Montpelier's reading room next week!\n\nPROF. GERT\nKeep your Briggs coffee hot, Konrad, finish your clean dissertation proofs, Miriam, and leave Monday's actuarial wolves outside in the frost until tomorrow morning. Happy Sunday, both of you!"
    },
    {
      "beat_id": 192,
      "timestamp": "2027-02-14T08:42:00Z",
      "scene_title": "Where You Put Your Feet",
      "player_input": "Advancing thirty-two quiet minutes to 8:42 AM Sunday, February fourteenth as Prof. Gert and Tobias's footsteps vanish down the snowy pine lane, I latch the cedar door softly against the late-winter Vermont frost and slice two warm pieces of Ruth's maple-sourdough loaf beside the two steaming mugs of coarse-grind dark Sumatran coffee from Briggs Coffee Roasters. Setting the plain paper store receipt squarely face-up in blinding winter sunlight right beside Beat Sixteen's creased white index card, my intact October 2028 Bern censure slip (twenty honest months still left to serve), the completed manuscript of On Social Gravity and Unrigged Choice, and Europe's fresh gazette notice while Monday's two Season Four envelopes wait untouched on the far corner shelf, I sit down across the sunlit pine table from wholly unconditioned Miriam and lift my dark Sumatran mug quietly toward hers.",
      "clean_script": "INT. ROUTE 12 CEDAR CABIN - MORNING\n\nBoots fade down snowy pine. Bright sun warms two dark Sumatran mugs, the face-up Briggs receipt, warm sourdough, Beat Sixteen's card, Konrad's Bern slip, the finished monograph, Europe's gazette, and Monday's untouched shelf as Miriam meets his eyes.\n\nMIRIAM\nLook at every real thing sitting face-up on this pine table in bright February frost, Konrad. Briggs dark Sumatran poured right in plain daylight with the store receipt turned up. Twenty real months still untouched on your Bern censure, your Alder Ridge campus ban honored to the foot, Arthur's pension still honestly gone, Senator Pritchard's broadband bill pushed to next year, two Amherst fellows honestly deferred to autumn, and not one magic rescue anywhere on the board.\nAnd right beside every honest scar, look at what held without a single rigged cue: forty-eight million dollars in Massachusetts winter heat saved sixty to forty on the United States Senate floor, four New England cities open to daylight, fifteen European ministries adopting open denominators eight to seven, Thomas Vermeer competing cleanly under open law, Tobias earning a federal clerkship recommendation without crossing one ethical line, Nora standing unbought across six universities, and our completed manuscript waiting for print.\n\nShe clinks her steaming mug gently against his beside Beat Sixteen's card.\n\nMIRIAM\nFour months ago across a rainy seminar table, you brought two black cups behind my back wondering whether ninety percent of every room simply bends to social gravity before anyone notices. Across a Vermont hill, a Boston courthouse, a Swiss consulate, the United States Senate, and Brussels, we proved the remaining ten percent carries two continents whenever you refuse to hide the denominator or tie a single string to anyone's wrist.\nMonday morning brings two brand-new fights on the corner shelf: commercial actuarial referees hiding behind your Swiss stamp and private health-scoring tiers hiding behind clinical secrecy. We can answer both of them tomorrow at nine cleanly on our own two feet. Today belongs to hot maple sourdough, clear Vermont frost all the way over the ridge, and two honest cups.\nNinety percent is still gravity, Konrad. Good thing we proved where to put our feet. Drink your coffee before it cools. Still choosing the room.\n\nCUT TO BLACK."
    }
  ]
}
```

---

## 3. Season 3 Complete Ledger & Season 4 Launchpad (Entering Beat 193)

- **Cumulative Status:** **192 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-02-14T08:42:00Z`, 122 days across **Season 1 [Beats 1-64]** + **Season 2 [Beats 65-128]** + **Season 3 [Beats 129-192]**).
- **Season 3 Settled Verdicts (Zero Cheap Resets):**
  1. **U.S. Senate Floor Cloture (60-40):** Senator Paula Sorenson (MN) cast the decisive 60th Aye after Miriam's Stowe -18F 79.3% return (4-point rural arrears drop) and Pritchard & Gallagher's sworn Room 253 / Hartford Schedule B-Two rebuttal crushed Appropriations Chair Gerald Harlan's Section 914-B substitute. Section 914 is permanently stricken; Massachusetts's **$48M LIHEAP** heating grants are saved; **Worcester, Springfield, and Lowell** Audit Board expansions are unfrozen and signed into law.
  2. **Brussels Ministerial Council (8-7):** After Rachel Solis and Dr. Nora Lindholm proved Section 7 of Thomas Vermeer's zero-royalty Belgian license re-identified household arrears at 87% commercial credit-scoring accuracy, Belgian Federal Trade Minister Luc De Vries cast the deciding 8th vote adopting the **2027 Geneva-Brussels Open Interface Charter** with binding procurement vetoes intact.
  3. **Thomas Vermeer & Adaptive Civic Systems:** Unsentimental, dignified concession (zero cartoon jail!) — Adaptive withdrew all Stability Annexes and Consortium confidentiality claims across Europe and New England and restructured cleanly as an open-interface municipal engineering vendor.
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon):**
  1. **Konrad Lindner (`pc_konrad`):** October 2028 Swiss federal censure intact (~20 months remaining); permanent Alder Ridge campus ban & `obj_konrad_appeal_waiver` respected completely; zero fees/waivers taken.
  2. **Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)** across all 192 beats; wholly equal unconditioned partner.
  3. **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement **permanently forfeited**; anchored Montpelier's open archive and delivered Europe's official gazette on Sunday snow.
  4. **Tobias Marsh (`npc_tobias`, age 26):** Spotless Burlington appellate clerkship neutrality under Judge Morales earned a **First Circuit federal appellate clerkship recommendation** for next winter.
  5. **Dr. Nora Lindholm (`npc_nora`, age 24):** Sovereign NDA-free **Six-University Visiting Open-Econometrics Lecturer** (>19,000 audit downloads).
  6. **Amherst 12-Fellowship Real Scars:** Claire explicitly blocked a friendly trustee's backdoor utility-contract bailout; **10 fellows bridged** and **2 real doctoral fellows remain honestly deferred to Autumn 2027** on bridge stipends.
  7. **Chairman Kenneth Pritchard (`npc_kenneth_pritchard`, age 58):** Spring rural broadband appropriation genuinely bumped off Appropriations' March calendar until 2028 in retaliation for S. Amdt. 412.
- **Trigger Closure & Two Grounded Season 4 Triggers (ZERO on Miriam!):**
  - *All 4 Season 3 Triggers Cleanly Expired:* `trg_senate_preemption_record_test` (Beat 180), `trg_senate_floor_jurisdiction_oath` (Beat 180), `trg_geneva_open_benchmark_rule` (Beat 186), `trg_consortium_sunlight_covenant` (Beat 187).
  - *Season 4 Hook 1 — `trg_monograph_open_referee_clause` (`active`, target: `npc_nora`, 168h timer):* Commercial health-actuarial anonymous Referee B invoked Konrad's intact Oct 2028 Bern censure to strip empirical Chapters 3-4 from *On Social Gravity and Unrigged Choice*; Dr. Nora Lindholm binds herself to publish open blind-referee methodological variance and full replication appendices in daylight.
  - *Season 4 Hook 2 — `trg_health_tier_sunlight_rule` (`active`, target: `npc_claire_hargrove`, 336h timer):* **Northstar Actuarial Group** deployed "Clinical Adherence Nudges" inside state-subsidized Massachusetts health plans shifting non-responding chronic-care patients into higher copay tiers under clinical-algorithm trade secrecy; Claire Hargrove binds her expanded four-city Massachusetts Audit Board and Six-State open standard to compel aggregate zero-PII zero-friction patient baseline audits in daylight (strictly honoring Konrad's Oct 2028 Bern rail).
