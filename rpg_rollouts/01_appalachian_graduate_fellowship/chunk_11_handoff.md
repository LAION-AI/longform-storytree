# Subagent Rollout Handoff Pack — Chunk 11

- **Scenario:** `appalachian_graduate_fellowship` — *The Alder Ridge Seminar*
- **Beat Window:** Beat `129` → Beat `144` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-12-13T08:30:00Z` (Sunday, Dec 13, 2026 — 08:30 AM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_11_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `12`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 128)

```json
{
  "scenario_id": "appalachian_graduate_fellowship",
  "next_beat_id": 129,
  "current_clock_iso": "2026-12-13T08:30:00Z",
  "current_day_label": "Sunday, Dec 13, 2026 — 08:30 AM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_consortium_sunlight_covenant",
      "name": "The Consortium Sunlight Covenant",
      "status": "active",
      "targets": [
        "npc_claire_hargrove"
      ],
      "alert": "TIMER_TICKING (189.5h / 720.0h)",
      "condition": "Whenever philanthropic trustees or interstate university boards pitch the $900k Beacon Hill Civic Innovation Fund to New England campuses or municipal agencies carrying a Model Stability Confidentiality Annex hiding raw click-step dropout denominators, Claire Hargrove's post-Meridian public-audit vigilance compels her to publish every donor-board overlap and raw vendor exit denominator onto the Massachusetts public ledger before any university signs.",
      "exceptions": [
        "Suspended if an active federal grand-jury seal bars premature release of subpoenaed philanthropic donor records",
        "Does not breach Delaware Chancery confidentiality governing closed Meridian investor liquidation"
      ],
      "hard_invariants": [
        "Claire Hargrove strictly honors Konrad Lindner's October 2028 Bern censure with zero Boston utility consulting or fees",
        "Cannot be dissolved until the Northeast Interstate Consortium either strips its page-three confidentiality annex publicly or withdraws the offer"
      ],
      "intensity_driver": "january_15_2027_consortium_launch_window_open"
    },
    {
      "trigger_id": "trg_geneva_open_benchmark_rule",
      "name": "The Geneva Open Baseline Standard",
      "status": "active",
      "targets": [
        "npc_sabine_hofstetter"
      ],
      "alert": "TIMER_TICKING (113.5h / 2160.0h)",
      "condition": "Whenever European ministry vendors or Washington commercial witnesses argue during the 2027 Behavioral Governance Inquiry that public-benefit opt-out friction should remain proprietary under trade-secret IP claims, Dr. Sabine Hofstetter's constitutional-law rigor compels her to test every ministry portal live against an open zero-friction public baseline derived strictly from published open-access audits such as Dorchester 79.4% and Stowe.",
      "exceptions": [
        "Suspended strictly for formal EU national-security encryption annexes unrelated to citizen opt-out interfaces",
        "Strictly barred from hiring, paying, funding, or shortening Konrad Lindner's Swiss censure before October 2028"
      ],
      "hard_invariants": [
        "Dr. Sabine Hofstetter retains full austere European judicial independence with zero deference to American or Swiss private networks",
        "Cannot be dissolved until the Geneva-Brussels 2027 Behavioral Governance Inquiry enters its formal public open-interface charter"
      ],
      "intensity_driver": "2027_european_and_washington_behavioral_governance_inquiry_launched"
    }
  ],
  "entities_folded_state": {
    "pc_konrad": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "route12_cabin",
        "emotional": "deeply_anchored_chosen_tenderness -> quiet_luminous_season_2_fulfillment",
        "cover_intact": true,
        "knowledge_gained": "article_12_lifetime_bar_dismissed_with_prejudice_while_oct_2028_censure_remains_legally_intact"
      }
    },
    "npc_miriam": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "route12_cabin",
        "age": 25,
        "role": "anthropology_phd_fellow",
        "emotional": "deeply_settled_unhurried_desire -> luminous_serene_season_2_curtain",
        "trust_in_konrad": "wholly_free_mutual_adult_belonging_with_zero_active_triggers",
        "cognitive_beliefs": "confirms_attraction_is_authentic_chosen_meaning_not_engineered_appetite",
        "knowledge_gained": "consortium_900k_offer_contains_page_3_model_stability_annex_masking_raw_dropout_denominators",
        "physiological": "warm_close_breath_and_flushed_calm_by_winter_hearth",
        "clothing_appearance": "konrads_dark_wool_sweater_with_rolled_sleeves_over_field_slacks",
        "social_relational": "dismantled_marcus_hostile_rebuttal_on_permanent_swiss_consular_record"
      }
    },
    "npc_nora": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "swiss_consulate_foyer",
        "age": 24,
        "role": "economics_fellow_rival",
        "emotional": "luminous_unburdened_sovereignty -> sharp_protective_loyalty",
        "secret_interest": "behavioral_persuasion",
        "cognitive_beliefs": "commits_to_auditing_hidden_cost_of_lindqvist_econometrica_offer",
        "psychological_defense": "dropped_performative_wager_bravado",
        "knowledge_gained": "basel_audio_bridge_live_with_notary_registration_number_ready",
        "social_relational": "doctoral_committee_formally_reconstituted_under_rule_9_via_gert_hollis_amherst_and_basel_panel"
      }
    },
    "npc_tobias": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "kendall_square_plaza",
        "age": 26,
        "role": "law_fellow_confidant",
        "emotional": "breathless_fierce_triumph -> warm_grounded_readiness",
        "cognitive_beliefs": "notices_unusual_intimacy_and_tension_between_miriam_and_konrad",
        "knowledge_gained": "cbp_flagged_basel_pouch_under_zurich_article_80_alert_holding_until_1230pm_without_consular_clarification",
        "social_relational": "begins_burlington_appellate_clerkship_monday_december_7"
      }
    },
    "npc_prof_gert": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "montpelier_reading_room",
        "age": 54,
        "role": "ethics_board_chair_antagonist",
        "emotional": "dry_unyielding_civic_vigilance -> warm_unsentimental_pride",
        "social_relational": "serving_as_honorary_senior_fellow_with_caldwell_off_audit_committee_and_penn_gone",
        "knowledge_gained": "consortium_900k_offer_links_to_brussels_adaptive_civic_systems_ahead_of_tuesday_geneva_call"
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
        "spatial_location": "route12_cabin_pine_table_between_two_dark_sumatran_mugs",
        "physical_condition": "creased_white_card_resting_beside_face_up_montpelier_receipt_and_blank_manuscript_page"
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
        "lighting": "brilliant_sunday_dec_13_winter_sun_blazing_across_deep_vermont_snow",
        "atmosphere": "unforgettable_understated_season_2_closing_curtain_echoing_beats_1_16_and_64",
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
        "location": "ethics_chamber",
        "age": 64,
        "role": "trustee_and_faculty_senate_chair",
        "emotional": "austere_procedural_gravitas -> icy_unyielding_enforcement",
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
        "lighting": "pale_rainy_late_morning_glare_through_storefront_glass",
        "atmosphere": "taut_pre_noon_transatlantic_briefing_ahead_of_hargrove_arrival"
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
        "lighting": "bright_saturday_dec_5_snow_sunlight_across_oak_archive_tables",
        "atmosphere": "lucid_off_campus_strategy_table_launching_season_3_sunlight_guard",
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
        "location": "kendall_square_plaza",
        "age": 41,
        "role": "meridian_civic_labs_managing_partner_and_general_counsel",
        "emotional": "grounded_unsentimental_renewal -> razor_civic_watchdog_resolve",
        "knowledge_gained": "beacon_hill_civic_innovation_fund_traces_to_brussels_entity_adaptive_civic_systems",
        "cognitive_beliefs": "accepts_72h_lineage_duel_while_first_doubting_david_chen_april_scrub_memo",
        "social_relational": "accepted_publicly_salaried_co_lead_of_massachusetts_open_civic_utility_audit_board_while_honoring_meridian_equity_loss"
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
        "location": "kendall_square_plaza",
        "age": 34,
        "role": "meridian_civic_labs_senior_quantitative_auditor",
        "emotional": "steady_unburdened_relief -> luminous_quiet_craft_pride",
        "knowledge_gained": "boston_legacy_csv_pipe_collides_on_dorchester_triple_decker_shared_street_meters_dropping_receipts_to_61_percent",
        "social_relational": "appointed_lead_quantitative_auditor_for_massachusetts_open_civic_utility_audit_board"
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
        "lighting": "pale_thanksgiving_eve_snow_glare_outside_warm_cafe_lamps",
        "atmosphere": "unexpected_unguarded_truce_over_dorchester_winter_heat_and_personal_cost",
        "access_security": "public_cambridge_cafe_two_blocks_from_sarah_alvarez_office"
      }
    },
    "loc_bpl_civic_annex": {
      "entity_type": "location",
      "state": {
        "lighting": "harsh_red_terminal_warnings_against_midnight_blizzard_glass",
        "atmosphere": "all_is_lost_engineering_bottleneck_ten_hours_before_live_dpu_test",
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
        "lighting": "brilliant_cold_friday_dec_4_snow_dawn_across_parlor_oak",
        "atmosphere": "taut_irreversible_season_2_finale_eve_convergence",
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
        "emotional": "sober_fiscally_guarded_command -> decisive_demanding_impartiality",
        "knowledge_gained": "nebs_dropped_14800_manual_applicants_and_hargrove_secured_1_5m_dorchester_credit_union_surety"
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
        "location": "geneva_brussels_governance_office_over_speaker",
        "age": 53,
        "role": "swiss_eu_digital_governance_rapporteur",
        "emotional": "austere_constitutional_rigor -> razor_committed_public_inquiry",
        "knowledge_gained": "konrad_strictly_honors_oct_2028_censure_and_challenged_brussels_to_mandate_live_zero_friction_baselines"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_miriam": {
      "knows": [
        "Dorchester held 79.6% cleanly across Week One, Nora's audit hit 7,000 downloads, Tobias survived Week One clerking in Burlington, and every Season 2 trigger is cleanly closed",
        "She remains 100% trigger-free choosing Konrad and honest work cleanly in winter daylight"
      ],
      "falsely_believes": [
        "Monday's two-paragraph consortium reply will settle New England quietly before New Year's"
      ],
      "hides": [
        "Radiant serene joy clinking her dark Sumatran mug against Konrad's beside Beat 16's white card"
      ],
      "must_not_know": [
        "What exact counter-move Adaptive Civic Systems in Brussels is already drafting for Season 3 (Chunk 11)"
      ],
      "nested_tom": [
        "Miriam believes Konrad finally knows without a shadow of doubt that he belongs in this room freely"
      ]
    },
    "npc_prof_gert": {
      "knows": [
        "Dorchester's Week One report held 79.6% with zero frozen homes and Claire/Rachel are auditing three more New England tariffs"
      ],
      "falsely_believes": [
        "His own role in Boston and Europe is quietly finished now"
      ],
      "hides": [
        "Deep quiet happiness leaving warm maple-rye bread on Konrad and Miriam's porch"
      ],
      "must_not_know": [
        "How prominently Montpelier's public reading room will feature in 2027's interstate hearings"
      ],
      "nested_tom": [
        "Gert believes Konrad and Miriam are the finest proof that honest institutions outlive bad trustees"
      ]
    },
    "npc_nora": {
      "knows": [
        "Both she and Miriam received identical $900k consortium packets carrying footnote seven"
      ],
      "falsely_believes": [
        "University deans may genuinely be unaware of footnote seven's origin"
      ],
      "hides": [
        "Crisp confidence realizing she will never again feel intimidated by prestigious letterhead"
      ],
      "must_not_know": [
        "What Dr. Sabine Hofstetter is about to confirm about Adaptive Civic Systems on Tuesday"
      ],
      "nested_tom": [
        "Nora believes turning the $900k offer into a public sunlight test is ten times sharper than a quiet refusal"
      ]
    },
    "npc_tobias": {
      "knows": [
        "He completed Week One of his Burlington appellate clerkship and Nora's audit hit 7,000 downloads"
      ],
      "falsely_believes": [
        "His Boston blizzard sprint was the craziest legal errand he will ever run"
      ],
      "hides": [
        "Warm quiet admiration watching Konrad and Miriam at peace on their snowy porch"
      ],
      "must_not_know": [
        "What interstate appellate question lands on Judge Morales's docket in Season 3"
      ],
      "nested_tom": [
        "Tobias believes Nora's January 22 defense is going to pack the room to the doors"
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
        "The Beacon Hill Civic Innovation Fund is underwritten by Brussels entity Adaptive Civic Systems and former Donovan bond trustees"
      ],
      "falsely_believes": [
        "Adaptive Civic Systems is merely a brand-new European policy startup"
      ],
      "hides": [
        "Fierce watchdog relish putting her new statutory authority straight to work"
      ],
      "must_not_know": [
        "That Adaptive Civic Systems is actually Martin Lindqvist's former European partner rebranding Page 17"
      ],
      "nested_tom": [
        "Claire believes Nora and Miriam's public counter-offer will smoke out the fund's real sponsors fast"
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
        "Her SHA-256 verification protocol is now Massachusetts statutory template and Dorchester held 79.5% cleanly at noon"
      ],
      "falsely_believes": [
        "Utility vendors in New England will stop hiding opt-out friction once Massachusetts publishes her code"
      ],
      "hides": [
        "Bright quiet pride stepping out of Meridian's shadow permanently"
      ],
      "must_not_know": [
        "That European and American civic portals are already seeing rebranded Page 17 friction"
      ],
      "nested_tom": [
        "Rachel believes Claire Hargrove is the fiercest legal partner any engineer could ask for"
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
        "Adaptive Civic Systems in Brussels is Martin Lindqvist's former commercial partner rebranding Page 17 as Adaptive Retention Scaffolding",
        "Konrad honors his October 2028 Bern censure strictly with zero fees or appointments"
      ],
      "falsely_believes": [
        "Adaptive Civic Systems will quietly retreat once Brussels announces live baseline audits"
      ],
      "hides": [
        "Austere sharp admiration seeing how cleanly Dr. Vogel's December 4 ruling and Konrad's monograph align"
      ],
      "must_not_know": [
        "How aggressively Brussels ministry vendors and Washington lobbyists will fight live baseline testing in Season 3"
      ],
      "nested_tom": [
        "Hofstetter believes Konrad's published monograph will become the cornerstone citation of Europe's 2027 inquiry"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk_index": 3,
      "beat_range": "17-28",
      "time_span": "2026-10-17T11:15:00Z -> 2026-10-19T09:15:00Z (46h 00m, including +10h 05m Sat-Sun and +12h 30m Sun-Mon strategic overnight skips)",
      "summary": "In the closed 1:00 PM parlor, Dr. Helene Keller reveals Basel co-funded Dr. Brunner with Martin Lindqvist through 2024 and offers Konrad and Miriam a three-year Basel chair to drop Appendix C, threatening Konrad's resignation appendix. Konrad refuses and binds Keller's pride to an open merits test (trg_basel_glass_ledger) as Lindqvist flies to Vermont. University counsel's seal triggers the exception on Tobias's bind, yet Tobias freely invokes chair exhibits while Econometrica's lure reignites Nora's pride. After a warm unarmored Saturday night, Konrad anchors Nora's econometric rigor (trg_clean_denominator_oath), exposing Lindqvist's Swiss copyright hold. Sunday noon Keller enters Brunner's 2025 release affidavit, prompting Lindqvist's Article IV conflict motion. Nora refuses Lindqvist at real cost; Monday's board strikes Appendix C and clears Konrad, but Lindqvist triggers a 48-hour Bern freeze on Basel and exposes Konrad's 2024 raw-log co-signature before Miriam."
    },
    {
      "chunk_index": 4,
      "beat_range": "29-40",
      "time_span": "2026-10-19T09:15:00Z -> 2026-10-21T09:15:00Z (48h 00m exact Bern countdown, including +29h 10m Mon-Tue and +8h 30m Tue-Wed strategic skips)",
      "summary": "Under Bern's 48-hour freeze, Konrad confesses co-authoring pages 1-6 of Brunner's 2024 conditioning logs and holding a hashed 24-page copy showing Martin Lindqvist's page-17 opt-out tampering. Basel's treasurer locks Exception #1 on trg_basel_glass_ledger; Konrad unlocks all 24 pages, binding Tobias (trg_tainted_instrument_rule) and Helene Keller (trg_treasurer_audit_mirror) to a live Bern counter-audit while Miriam locks her door over page 4. After a 29-hour skip, Nora's advisor triggers Exception #2 on trg_clean_denominator_oath, yet Nora exposes Zurich's 11-minute deletion gap. Konrad signs sworn Bern filing risking censure, earning an unmasked Tuesday night before an 8.5-hour fade-to-black. Wednesday's tribunal unfreezes Basel and indicts Zurich, yet censures Konrad two years; Penn suspends him at noon, places the seminar under 72-hour receivership, and Lindqvist triggers an AARC inquiry into Miriam's grant."
    },
    {
      "chunk_index": 5,
      "beat_range": "41-52",
      "time_span": "2026-10-21T09:15:00Z -> 2026-10-23T23:15:00Z (62h 00m across the 72h receivership clock, including +7h 35m Wed, +13h 45m Wed-Thu, +6h 20m Thu, and +8h 45m Thu-Fri fade-to-black skips)",
      "summary": "Konrad surrenders his campus badge at noon and relocates to a Route 12 cabin while Walter Penn ambushes Miriam with Beat 1's Montpelier coffee receipt and triggers Vermont Bar Exception #2 on Tobias (trg_tainted_instrument_rule, expired aloud Beat 45). Penn's brief re-ignites Nora's trg_nora_proxy_pride, causing a stairwell camera trap before Nora dissolves her pride owning the error alongside proof of a 2:40 AM Zurich-to-Boston conduit. Konrad anchors Boston examiner Dr. Hannah Okafor (trg_open_charter_mirror) and Miriam (trg_ten_percent_witness_rule, colliding with trg_sisyphus_curiosity), sacrificing his campus appeal permanently so Miriam enters Beat 1-2 notes unredacted. Penn strips Gert's chair via Beat 8's 2019 file and merges AARC; after an unarmored cabin night, IT headers indict Penn, Gert unseals 2019 against trustee Caldwell, Keller and Dr. Brunner commit live, and Okafor warns Penn moved Bylaw 14 to 11:30 AM while Lindqvist flies in."
    },
    {
      "chunk_index": 6,
      "beat_range": "53-64",
      "time_span": "2026-10-23T23:15:00Z -> 2026-11-01T08:15:00Z (8d 9h 00m across Saturday's twin hearings and the November 1 aftermath, including +8h 30m, +10h 10m fade-to-black, +3d 9h 15m, and +3d 15h 30m skips)",
      "summary": "Season 1 Finale: Nora bypasses Walter Penn's shuttered clerk window via Chairwoman Margaret Hollis to certify IT's 2:40 AM Boston conduit log and copy Bern's docket. At 11:04 AM Prof. Gert permanently forfeits his Emeritus pension supplement to unseal his 2019 transcript exposing Trustee Arthur Caldwell's nephew, letting Tobias recuse Caldwell so Bylaw 14 fails 4-5. Dr. Hannah Okafor terminates Section 9 receivership, refers Penn to Governance, upholds Konrad's permanent campus ban and Gert's pension loss, and expires trg_open_charter_mirror aloud. At noon Miriam dismantles Martin Lindqvist's Beat 1 coffee projection using June Stowe affidavits and line eleven, expiring trg_ten_percent_witness_rule so Helene Keller certifies Basel via Beat 18 and retired Dr. Heinrich Brunner exposes Page 17's Boston/New Haven pilots; AARC reinstates Miriam's grant in full. Saturday night Konrad and Miriam retire trg_sisyphus_curiosity via spoken counter-cue before Bern suspends Lindqvist's license, Penn resigns, and trg_bern_restitution_ledger plus trg_open_denominator_compact launch Season 2 over November 1 coffee."
    },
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 123,
      "timestamp": "2026-12-04T21:50:00Z",
      "scene_title": "No Armor Left",
      "player_input": "Advancing two hours and ten minutes to 9:50 PM inside the hushed Route 12 cedar cabin as snow deepens silently across the skylight and orange birch coals warm the pine floor, I unfasten my wool sweater beside the iron stove and set Beat Sixteen's creased white index card cleanly beside my October twenty-first Bern censure order on the oak corner desk. Turning wholly unarmored to Miriam without a single clever line or lingering defense, I tell her quietly that she did not merely hold Dr. Annika Vogel's room today, she held the truest version of both of us in plain daylight, and draw her slowly against my chest when she sets her mug down and steps straight into my reach.",
      "clean_script": "INT. ROUTE 12 CEDAR CABIN - NIGHT\n\nStove coals cast warm gold across pine beams. Miriam sets her ceramic cider mug aside, slides her fingers along Konrad's open collar, and lifts her mouth warmly to his.\n\nMIRIAM\nLook at those two pieces of paper sitting side by side on your oak desk, Konrad: October twenty-first from Bern and October seventeenth from the granite ridge, and not a single subpoena or midnight clock ticking anywhere in this cabin tonight. Come closer to the stove light and let me pull this heavy wool cleanly over your shoulders.\nMmm... kiss me slow like that, right across my lips first before you brush your mouth warm along the side of my jaw and down the curve of my throat. Feel how different this feels from every tense night in Cambridge? Zero sirens outside, zero courtroom timetables waiting at seven AM, only snow on the skylight and your warm palms sliding smoothly along my waist and ribs beneath my flannel shirt.\n\nShe eases her flannel shirt loose over warm shoulders, pressing close against his chest as they sink unhurriedly onto the wool quilt beside the hearth.\n\nMIRIAM\nYes... trace your fingertips slowly across my collarbone and down the warm hollow along my spine, Konrad, taking every quiet minute we never got in Boston. I love the way your breath turns low and steady right beside my ear when you stop carrying two continents on your back and just feel skin warm against skin.\nStay right here over me, lips lingering warm across my mouth and neck while my hands move slowly down your shoulders and back. Feel how effortless it is to pull you closer when neither of us is bracing for dawn or guarding one corner of a courtroom. Do not rush a single beat of this night, Konrad. Seven weeks ago you poured dark Sumatran coffee behind my back wondering whether anyone really chooses freely inside a warm room. Look at us tonight under pine beams with every card face-up on the desk, Geneva untouched on the mantel, and zero levers left anywhere between us. Kiss me again, slow and deep, and let the whole winter wait outside the glass until morning."
    },
    {
      "beat_id": 124,
      "timestamp": "2026-12-05T08:15:00Z",
      "scene_title": "Crisp Saturday Frost",
      "player_input": "Cutting cleanly across a ten-hour-and-twenty-five-minute overnight fade-to-black into frost-bright Saturday morning at 8:15 AM, December fifth inside the sunlit Route 12 cabin, I stir the woodstove coals back to flame and carry two steaming stoneware mugs of dark Sumatran coffee to the pine table where Miriam sits wrapped in her thick cream wool cardigan sorting Friday's forwarded Montpelier mail beside Geneva's unopened diplomatic envelope. Watching her eyebrows lift sharply as she flips to page three of a glossy ivory university consortium letter, I set her mug down beside Beat Sixteen's white index card and ask softly what polite trap just crossed our threshold twenty-four hours after Boston.",
      "clean_script": "FADE TO BLACK.\n\nINT. ROUTE 12 CEDAR CABIN - MORNING\n\nBrilliant Saturday snow glare floods pine floorboards. Miriam sits wrapped in a thick wool cardigan beside two steaming dark Sumatran mugs, tapping a crisp ivory letter open on the table.\n\nMIRIAM\nGood morning, you stove-stoking menace, and thank you for the dark Sumatran. Listen to this before we even touch Dr. Sabine Hofstetter's Geneva envelope up on the mantel. Look what arrived overnight by priority courier from the newly incorporated Northeast Interstate University Consortium on Civic Metrics, linking New Haven, Cambridge, and Amherst under a brand-new philanthropic endowment called the Beacon Hill Civic Innovation Fund.\nPage one reads like a dream: they want Nora Lindholm and me to co-direct a nine-hundred-thousand-dollar open-fieldwork fellowship starting January fifteenth to replicate our Stowe and Dorchester seventy-nine-point-four percent public-choice benchmarks across six northeastern states. Zero tuition stress, full research staff, guaranteed open publication of final summary rates.\n\nMiriam turns the crisp ivory paper cleanly around so Konrad can read footnote seven on page three without touching it.\n\nMIRIAM\nNow read footnote seven on page three under the soothing title 'Model Stability Confidentiality Annex.' To preserve 'commercial partner interoperability,' participating fellows agree not to disclose raw intermediate click-step dropout denominators supplied by Consortium municipal software sponsors without thirty-day advisory board review. And guess who chairs the Beacon Hill Civic Innovation Fund's philanthropic advisory board? Two former State House finance trustees who sat on Raymond Donovan's old municipal bond committee, plus a Brussels software shell calling itself Adaptive Civic Systems!\nHonestly, Konrad, you have to laugh at the elegance of it. We beat the loud private-equity sharks in Suffolk Superior Court yesterday at ten AM, and less than twenty-four hours later the polite university philanthropists knock on the front door carrying nine hundred thousand dollars and a quiet footnote on page three.\n\nShe takes a slow, pleased sip of dark Sumatran coffee, brushing her warm foot lightly against his wool sock beneath the pine table.\n\nMIRIAM\nNora already texted that her identical ivory courier packet landed on her Montpelier porch ten minutes ago, and Prof. Gert unlocked the Montpelier reading room for eleven o'clock so we can lay Geneva's envelope right beside this glossy nine-hundred-thousand-dollar snare and put Claire Hargrove on speaker from Boston. Drink your coffee warm first, Konrad. Notice how much easier it is to read polite traps when you woke up completely free?"
    },
    {
      "beat_id": 125,
      "timestamp": "2026-12-05T11:00:00Z",
      "scene_title": "The Montpelier Table",
      "player_input": "Advancing two hours and forty-five minutes to 11:00 AM Saturday inside Montpelier's sunlit public reading room wholly off Alder Ridge campus, I sit beside Miriam, Nora, Tobias, and Prof. Gert around the wide oak table with Claire Hargrove connected live on speakerphone from Boston. Setting my unopened Geneva envelope beside Nora's identical ivory Northeast Interstate Consortium packet while noting aloud that my October 2028 Bern censure keeps me strictly out of Boston's utility board, I ask Claire simply whether Massachusetts's brand-new Open Civic Utility Audit Chair intends to let a nine-hundred-thousand-dollar university philanthropy hide raw click-step dropout denominators behind a polite page-three footnote before January fifteenth.",
      "clean_script": "INT. MONTPELIER PUBLIC READING ROOM - MORNING\n\nBright winter sun warms tall municipal shelves and oak reading tables. Nora lays her ivory consortium packet directly beside Miriam's copy as Claire Hargrove's crisp voice fills the speakerphone.\n\nCLAIRE HARGROVE (OVER SPEAKER)\nLet me laugh once before I get angry, everyone. Yesterday afternoon Commissioner Calloway handed Rachel Solis and me statutory authority over Massachusetts's new Open Civic Utility Audit Board, and this morning I pulled the Massachusetts charity registration for that glossy 'Beacon Hill Civic Innovation Fund' dangling nine hundred thousand dollars in front of Miriam and Nora. Two trustees come straight off Raymond Donovan's former bond circle, and their technical underwriter is a Brussels software entity named Adaptive Civic Systems.\nKonrad, you stay cleanly on your side of Bern's 2028 wall where you belong, because you just asked the exact question my new office was built to answer. Hear my word on this public reading-room table: if any philanthropic trustee or interstate university consortium pitches that nine-hundred-thousand-dollar fellowship to Boston's municipal board or New England campuses carrying a 'Model Stability Confidentiality Annex' hiding raw step-level dropout denominators, I will publish every donor-board overlap and raw vendor exit denominator onto the Massachusetts public ledger before a single university president lifts a pen.\n\nNORA\nGood, because Miriam and I are not signing a single annex that blacks out raw intermediate dropout rates, even if they add another zero onto nine hundred thousand dollars. Better yet, why turn it down quietly when we can tell Amherst and New Haven publicly that we accept ONLY if footnote seven dies on page one?\n\nTOBIAS\nWait a second, Nora, listen to the name Claire just read off the Massachusetts charity filing: Adaptive Civic Systems in Brussels. And whose blue diplomatic seal is sitting right beside your packet on Konrad's side of the table? Geneva-Brussels European Digital Governance Working Group! You do not think those two Brussels addresses are a coincidence, do you?\n\nPROF. GERT\nNot in a million Vermont winters, Tobias. Open that Geneva envelope right now, Konrad, and look at the Tuesday three PM public-archive call line Dr. Sabine Hofstetter offered. Dr. Helene Keller already sent word from Basel that she will introduce Hofstetter formally on the recorded municipal line Tuesday afternoon, wholly unpaid and wholly inside your October 2028 compliance rails.\n\nMIRIAM\nLook how clean this table is, Arthur: Nora defending her dissertation in daylight, Tobias clerking in Burlington Monday, Claire guarding Boston's open ledger, and Geneva dialing Montpelier Tuesday afternoon. Enjoy Sunday's snow first, everyone; Tuesday we ask Dr. Sabine Hofstetter who actually owns Adaptive Civic Systems."
    },
    {
      "beat_id": 126,
      "timestamp": "2026-12-08T15:00:00Z",
      "scene_title": "The Geneva Call",
      "player_input": "Advancing three days and four hours to 3:00 PM Tuesday, December eighth inside Montpelier's sunlit public reading room beside Miriam and Prof. Gert, I sit before the open recorded municipal speakerphone as Dr. Helene Keller formally introduces Swiss-EU Digital Governance Rapporteur Dr. Sabine Hofstetter from Geneva. Placing my October twenty-first Bern censure order flat beside my bound monograph outline before a single substantive word is spoken, I affirm clearly for the open European tape that I accept zero fee, zero appointment, and zero waiver prior to October 2028, and ask Dr. Hofstetter plainly whether Brussels and Washington intend to audit vendor slide decks in 2027 or mandate live public zero-friction baselines against Adaptive Civic Systems before another winter portal locks sixty thousand citizens out.",
      "clean_script": "INT. MONTPELIER PUBLIC READING ROOM - AFTERNOON\n\nLow December sun angles across oak tables. A small red light glows steady on the municipal public-record bridge as Dr. Helene Keller's crisp Basel voice gives way to Dr. Sabine Hofstetter's austere Swiss-German cadence.\n\nDR. HELENE KELLER (OVER SPEAKER)\nGood afternoon, Montpelier. Basel Foundation's ninety-day restitution ledger sits permanently closed on open peer review, and I am dialing strictly to introduce Dr. Sabine Hofstetter, Lead Rapporteur for the Geneva-Brussels Digital Governance Working Group, speaking jointly with Washington Senate Commerce staff observers. Farewell cleanly until October 2028, Konrad; keep writing honest pages.\n\nDR. SABINE HOFSTETTER (OVER SPEAKER)\nThank you, Helene, and thank you, Mr. Lindner, for placing your October twenty-first Bern censure order directly onto this recorded municipal tape upfront. I read Senior Deputy Prosecutor Dr. Annika Vogel's December fourth ruling word for word. Geneva and Washington honor your remaining twenty-two months strictly: zero consulting contract, zero stipend, zero institutional waiver before October 2028. We are citing strictly your published unaffiliated monograph, 'On Social Gravity and Unrigged Choice,' alongside Ms. Hale's Stowe fieldwork and Dorchester's public seventy-nine-point-four percent dataset.\nNow let me tell you why three European welfare ministries and a U.S. Senate subcommittee both called you inside seventy-two hours. Our preliminary procurement audit just traced 'Adaptive Civic Systems' in Brussels directly to Martin Lindqvist's former European commercial partner. They stripped Page Seventeen's Swiss labels off, renamed asymmetric opt-out friction 'Adaptive Retention Scaffolding,' embedded it inside three European winter benefit portals, and quietly underwrote the Beacon Hill Civic Innovation Fund's nine-hundred-thousand-dollar fellowship in New England to capture American academic validation before January fifteenth.\n\nMiriam exchanges one bright, razor-sharp glance with Prof. Gert across the oak table.\n\nDR. SABINE HOFSTETTER (OVER SPEAKER)\nYour question lands precisely where Brussels failed in 2024, Mr. Lindner: commercial vendors always win when regulators audit polished slide decks under trade-secret IP claims. Take my formal public undertaking onto this recorded archive line: throughout the 2027 Behavioral Governance Inquiry, whenever European ministry vendors or Washington commercial witnesses demand proprietary secrecy over citizen opt-out flows, I will compel live public testing of every ministry portal against an open zero-friction baseline derived strictly from published open-access audits like Dorchester seventy-nine-point-four percent and Stowe, without hiring or paying you one franc prior to October 2028.\n\nMIRIAM\nThank you, Dr. Hofstetter. Tell Brussels that Nora Lindholm and I are posting our public reply to the Northeast Interstate Consortium on Monday morning: open raw click-step denominators on page one, or they can take their nine hundred thousand dollars back to Adaptive Civic Systems. Have a good evening in Geneva.\n\nPROF. GERT\nLine closed cleanly on the public register at three-twenty-two. Two continents, zero secret retainers, and twenty-two months left to finish an honest book in Vermont snow. Go home, both of you; leave January to Monday."
    },
    {
      "beat_id": 127,
      "timestamp": "2026-12-12T21:15:00Z",
      "scene_title": "Winter Solitude, Chosen",
      "player_input": "Advancing four days and six hours to 9:15 PM Saturday, December twelfth inside our snow-quiet Route 12 cedar cabin as Chapter Four of my unaffiliated monograph rests finished in clean black fountain ink beside Miriam's completed Stowe manuscript chapter, I cap my pen slowly and turn off the brass desk lamp so only warm birch stove light crosses the pine floor. Stepping over to the window bench where Miriam sits watching fresh winter snow drift past the dark pines, I tell her quietly that for the first time in my adult life I do not need a single strategy, defense, or tomorrow's battle to feel wide awake, and bring my hands gently to her face when she leans forward smiling into my warmth.",
      "clean_script": "INT. ROUTE 12 CEDAR CABIN - NIGHT\n\nSoft snow drifts past dark pines outside the cabin glass. Warm hearth light glows across finished manuscript stacks as Miriam slips off the window bench straight into Konrad's arms.\n\nMIRIAM\nChapter Four finished in clean fountain ink, my Stowe chapter finished right beside it, and both Geneva and the Northeast Consortium waiting neatly on Monday's shelf where they belong. Look how quiet your shoulders are tonight, Konrad, with zero clocks ticking anywhere on the wall and no sirens waiting south of the river.\nCome here to me slowly... press your warm hands right along my cheeks and kiss my mouth with zero hurry, letting that soft slow warmth settle all the way down through us. I love the feel of your lips moving smoothly across my jaw and along the hollow of my throat while winter snow hushes the entire ridge outside.\n\nShe tugs his dark shirt free, palms gliding warm along his ribs onto the hearth blanket.\n\nMIRIAM\nMmm... slide my knit sweater cleanly off my shoulders and let your warm palms trace slow along my waist and hip while I pull you closer against me. Feel how steady and real your heartbeat sounds beneath my cheek, Konrad, skin warm against skin in orange stove light with not one hidden move left anywhere between us.\nKiss along my collarbone like that, slow and unhurried, letting your breath stay warm beside my neck as my fingers tangle softly through your hair. You told me just now you finally feel wide awake without needing a battle tomorrow, and I can feel every word of that truth right against my lips. Think about how much we fought off in two months just to earn one quiet snowbound Saturday beside a birch fire where neither of us checks a phone or braces for dawn. We did not need to manipulate a single soul to outlast Boston or Bern, and tonight we do not need a single word more to know why we are here. Hold me close against you, Konrad, kiss me slow and deep, and let Sunday morning find us right here in the snow."
    },
    {
      "beat_id": 128,
      "timestamp": "2026-12-13T08:30:00Z",
      "scene_title": "The Remaining Ten Percent",
      "player_input": "Cutting cleanly across an eleven-hour-and-fifteen-minute overnight fade-to-black into snow-bright Sunday morning at 8:30 AM, December thirteenth inside our Route 12 cedar cabin, I brew two steaming mugs of coarse-ground dark Sumatran coffee from Briggs Coffee Roasters and set the paper receipt face-up in plain sunlight beside Beat Sixteen's creased white index card, my intact October twenty-first Bern censure order, and the finished manuscript stack of On Social Gravity and Unrigged Choice. Opening the frosted porch door warmly as Prof. Gert and Tobias step up with hot maple-rye bread and Dorchester's first-week numbers, I watch their boots crunch back down the snowy lane, sit down across the sunlit pine table from Miriam while Geneva's and the Consortium's folders wait neatly on the far corner for Monday, and lift my dark Sumatran mug quietly to hers.",
      "clean_script": "FADE TO BLACK.\n\nINT. ROUTE 12 CEDAR CABIN - MORNING\n\nDecember sun blazes across snow. Prof. Gert and Tobias stamp frost on the porch with hot maple-rye bread.\n\nPROF. GERT\nNinety seconds flat, Ruth has the kettle whistling and Tobias is driving straight back to Burlington chambers before noon. Hot maple-rye bread from seven o'clock, still steaming through the linen. One cheerful footnote from Boston before you sit down: Commissioner Calloway just published Dorchester's full Week One winter charter report. Seventy-nine-point-six percent unforced retention, zero triple-decker drops, zero frozen apartments, and Claire Hargrove and Rachel Solis already opened clean audits on three more New England utility tariffs.\n\nTOBIAS\nFirst week clerking at the Burlington appellate court survived intact, Konrad, though Judge Morales laughed out loud when she heard I outran Storrow Drive with a Swiss notary wax seal. Oh, and Nora texted from Montpelier: her public replication audit just cleared seven thousand downloads, and she already drafted Monday's two-paragraph open reply stripping footnote seven off that nine-hundred-thousand-dollar consortium letter. Keep warm up here; see you both for Nora's defense in January!\n\nBoots fade down the snowy lane. Inside, sun warms two dark Sumatran mugs beside the receipt, Beat Sixteen's card, Bern's censure, finished pages, and Monday's folders.\n\nMIRIAM\nLook at this table in bright December frost, Konrad. Briggs dark Sumatran poured right in daylight, the receipt face-up, four honest chapters bound in fountain ink, twenty-two real months left on Bern, Gert's pension still gone, Claire living smaller and sleeping like stone, sixty thousand Dorchester apartments warm at seventy-nine-point-six percent, and not one shortcut taken anywhere on the board.\nIn October you brought two black cups behind my back wondering whether ninety percent of a room bends to social gravity before anyone notices. In Boston and Bern we proved you can break rigged choices wide open in plain daylight without ever rigging a single ally or breaking your own wall.\n\nShe clinks her steaming mug lightly against his beside Beat Sixteen's white index card.\n\nMIRIAM\nTwo continents knocking on Monday morning, two honest cups steaming right here today, and winter clear all the way over the ridge. Ninety percent is still gravity, I suppose. Good thing we know what the remaining ten percent is for. Drink your coffee before it cools, Konrad. Still choosing the room.\n\nCUT TO BLACK."
    }
  ]
}
```

---

## 3. Season 2 Finale Settled Ledger & Season 3 Launchpad (Entering Beat 129)

- **Cumulative Status:** **128 cumulative beats** (`2026-10-15T19:30:00Z` -> `2026-12-13T08:30:00Z`, 59 days across **Season 1 [Beats 1-64]** + **Season 2 [Beats 65-128]** — Season 2 Complete!).
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon in Season 3):**
  1. **Konrad Lindner (`pc_konrad`):** Article 12 lifetime European bar **dismissed with prejudice** (Beat 120), **YET** his two-year Swiss federal censure remains legally binding through **October 2028** (22 months left, explicitly reaffirmed by both Dr. Annika Vogel and Dr. Sabine Hofstetter); Alder Ridge campus ban & `obj_konrad_appeal_waiver` permanent; works lawfully off-campus in Vermont completing *On Social Gravity and Unrigged Choice* (4 chapters finished in clean ink) with zero consulting fees or institutional waivers.
  2. **Miriam Hale (`npc_miriam`, age 25):** Stowe grant reinstated in full & manuscript chapter finished; dismantled Elliot Marcus's hostile rebuttal under Swiss oath (Beat 117); **100% TRIGGER-FREE (permanently zero active triggers)**. Co-drafting Monday's public reply to the $900k Northeast Interstate Consortium demanding footnote seven die on page one.
  3. **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement **permanently forfeited** (honored without self-pity in Beats 122 & 128); thrives as zero-dollar Honorary Senior Fellow chairing Montpelier's public reading room.
  4. **Claire Hargrove (`npc_claire_hargrove`, age 41) & Rachel Solis (`npc_rachel_solis`, age 34):** Cleared with prejudice under Massachusetts anti-SLAPP Section 59H (Beat 113); Claire's six-year Meridian equity remains **permanently wiped out in Delaware Chancery** (downsizing her Back Bay lease, Beat 121); co-leading Commissioner Calloway's publicly salaried **Massachusetts Open Civic Utility Audit Board** as Dorchester holds **79.6%** across Week One and three more New England utility tariffs enter open audit.
  5. **Nora Lindholm (`npc_nora`, age 24):** Published unredacted replication audit cleared **7,000+ downloads**; Montpelier/Amherst/Basel Rule 9 doctoral defense locked for **January 22, 2027** (zero Belmont NDA stipend taken).
  6. **Tobias Marsh (`npc_tobias`, age 26):** Completed Week One of his **Burlington Vermont Appellate Clerkship** under Judge Morales after outrunning Storrow Drive in snow with Dr. Brunner's Basel notary wax seal (Beat 119).
  7. **Season 2 Antagonists Settled:** **Grant Halvorsen** arrested outside Suffolk Superior Court under Bern's federal MLA fraud warrant (Beat 114); **Dr. David Chen** formally retracted his April 14 weather-spline attribution on Bern's record before his federal criminal allocution (Beat 118); **Martin Lindqvist** indicted in Bern with Zurich defense counsel referred for criminal evidence tampering over cropped Exhibit Zurich-9 (Beat 120).
- **All Season 2 Triggers Cleanly Retired in Chunk 10:**
  - `trg_belmont_attribution_snare` (`expired` Beat 118 — Chen's formal on-record retraction)
  - `trg_bern_primary_ledger_oath` (`expired` Beat 120 — Vogel's formal written provenance ruling)
  - `trg_bern_restitution_ledger` (`expired` Beat 120 — Keller's public close of Bern's 90-day restitution audit)
- **Exact Two Crisp, Grounded Season 3 Hooks / Active Triggers Entering Chunk 11 (Beat 129+):**
  1. **`trg_consortium_sunlight_covenant` (`active`, target: `npc_claire_hargrove`, planted Beat 125, 720h clock toward Jan 15 launch):** The newly formed **Northeast Interstate University Consortium on Civic Metrics** (backed by the **Beacon Hill Civic Innovation Fund** and Brussels shell **Adaptive Civic Systems**) offered Miriam and Nora a **$900,000** open-fieldwork fellowship starting Jan 15 carrying a polite page-three **"Model Stability Confidentiality Annex"** hiding raw click-step dropout denominators. Claire's public-audit covenant compels her to publish every donor-board overlap and raw vendor exit denominator onto Massachusetts's public ledger before any university signs (strictly honoring Konrad's Oct 2028 Bern censure).
  2. **`trg_geneva_open_benchmark_rule` (`active`, target: `npc_sabine_hofstetter`, planted Beat 126, 2160h clock across 2027 inquiry):** Swiss-EU Digital Governance Rapporteur **Dr. Sabine Hofstetter** (jointly with Washington Senate Commerce staff observers) traced Brussels's **Adaptive Civic Systems** directly to Martin Lindqvist's former European commercial partner rebranding Page 17 as **"Adaptive Retention Scaffolding"** inside three European winter welfare portals AND funding New England's $900k consortium. Compels live public zero-friction baseline testing (derived strictly from published Dorchester 79.4% and Stowe audits) whenever commercial witnesses claim trade-secret IP, while strictly barring any funding, hiring, or waiver of Konrad's Oct 2028 Bern censure.
