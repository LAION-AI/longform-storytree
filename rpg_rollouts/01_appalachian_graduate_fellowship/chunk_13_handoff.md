# Subagent Rollout Handoff Pack — Chunk 13

- **Scenario:** `appalachian_graduate_fellowship` — *The Alder Ridge Seminar*
- **Beat Window:** Beat `161` → Beat `176` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-02-04T08:10:00Z` (Thursday, Feb 04, 2027 — 08:10 AM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_13_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `14`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 160)

```json
{
  "scenario_id": "appalachian_graduate_fellowship",
  "next_beat_id": 161,
  "current_clock_iso": "2027-02-04T08:10:00Z",
  "current_day_label": "Thursday, Feb 04, 2027 — 08:10 AM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_consortium_sunlight_covenant",
      "name": "The Consortium Sunlight Covenant",
      "status": "active",
      "targets": [
        "npc_claire_hargrove"
      ],
      "alert": "TIMER_TICKING (22.58h / 720.0h)",
      "condition": "Whenever philanthropic trustees or interstate university boards pitch the $900k Beacon Hill Civic Innovation Fund to New England campuses or municipal agencies carrying a Model Stability Confidentiality Annex hiding raw click-step dropout denominators, Claire Hargrove's post-Meridian public-audit vigilance compels her to publish every donor-board overlap and raw vendor exit denominator onto the Massachusetts public ledger before any university signs.",
      "exceptions": [
        "Suspended if an active federal grand-jury seal bars premature release of subpoenaed philanthropic donor records",
        "Does not breach Delaware Chancery confidentiality governing closed Meridian investor liquidation"
      ],
      "hard_invariants": [
        "Claire Hargrove strictly honors Konrad Lindner's October 2028 Bern censure with zero Boston utility consulting or fees",
        "Cannot be dissolved until the Northeast Interstate Consortium either strips its page-three confidentiality annex publicly or withdraws the offer"
      ],
      "intensity_driver": "schedule_c4_entered_into_us_senate_sworn_record"
    },
    {
      "trigger_id": "trg_geneva_open_benchmark_rule",
      "name": "The Geneva Open Baseline Standard",
      "status": "active",
      "targets": [
        "npc_sabine_hofstetter"
      ],
      "alert": "TIMER_TICKING (22.58h / 2160.0h)",
      "condition": "Whenever European ministry vendors or Washington commercial witnesses argue during the 2027 Behavioral Governance Inquiry that public-benefit opt-out friction should remain proprietary under trade-secret IP claims, Dr. Sabine Hofstetter's constitutional-law rigor compels her to test every ministry portal live against an open zero-friction public baseline derived strictly from published open-access audits such as Dorchester 79.4% and Stowe.",
      "exceptions": [
        "Suspended strictly for formal EU national-security encryption annexes unrelated to citizen opt-out interfaces",
        "Strictly barred from hiring, paying, funding, or shortening Konrad Lindner's Swiss censure before October 2028"
      ],
      "hard_invariants": [
        "Dr. Sabine Hofstetter retains full austere European judicial independence with zero deference to American or Swiss private networks",
        "Cannot be dissolved until the Geneva-Brussels 2027 Behavioral Governance Inquiry enters its formal public open-interface charter"
      ],
      "intensity_driver": "antwerp_notarized_docket_entered_into_us_senate_record"
    },
    {
      "trigger_id": "trg_senate_preemption_record_test",
      "name": "The Section 408 Empirical Threshold",
      "status": "suppressed",
      "targets": [
        "npc_owen_gallagher"
      ],
      "alert": "TIMER_TICKING (21.75h / 48.0h)",
      "condition": "Whenever commercial utility trade witnesses or Adaptive Civic Systems invoke Section 408 Federal Civic-Interface Preemption to strip state audit boards like Massachusetts's Open Civic Utility Audit Board of oversight while claiming national interoperability reduces winter arrears, Owen Gallagher's hard-nosed Hill evidentiary pride compels him to enter every unsealed open-court municipal docket (Rotterdam and Antwerp 60-day housing-court filings), Massachusetts's 5:01 PM sub-vendor prospectus, and Dorchester's verified 79.5% zero-deferred-fee baseline directly into the formal Senate Commerce markup record and force a live sworn comparison under penalty of 18 U.S.C. 1001 before any committee vote proceeds.",
      "exceptions": [
        "Suspended if Senate Commerce or Appropriations leadership invokes formal Committee Rule VII executive-session classification or merges Section 408 into a must-pass omnibus energy appropriation outside subcommittee markup",
        "Strictly barred from granting Konrad Lindner any paid witness status, floor counsel access, or Swiss censure relief prior to October 2028"
      ],
      "hard_invariants": [
        "Owen Gallagher remains an unsentimental Washington Majority Counsel loyal to bipartisan statutory durability, never becoming a partisan activist",
        "Cannot be dissolved until Section 408 either clears/fails formal Senate Commerce markup or is stripped/amended publicly with a state-audit transparency carve-out"
      ],
      "intensity_driver": "suspended_by_scope_exception_1_must_pass_winter_energy_omnibus_bypass"
    }
  ],
  "entities_folded_state": {
    "pc_konrad": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "union_station_dc",
        "emotional": "grounded_unhurried_devotion -> braced_midpoint_resolve",
        "cover_intact": true,
        "knowledge_gained": "feb_10_senate_cloture_48m_liheap_hostage_feb_12_brussels_council_and_six_governor_parity_path"
      }
    },
    "npc_miriam": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "dirksen_room_253",
        "age": 25,
        "role": "anthropology_phd_fellow",
        "emotional": "deeply_present_sensual_warmth -> luminous_unshakeable_clarity",
        "trust_in_konrad": "wholly_free_mutual_adult_belonging_with_zero_active_triggers",
        "cognitive_beliefs": "confirms_attraction_is_authentic_chosen_meaning_not_engineered_appetite",
        "knowledge_gained": "consortium_900k_offer_contains_page_3_model_stability_annex_masking_raw_dropout_denominators",
        "physiological": "warm_steady_breath_against_konrad_in_lamplight",
        "clothing_appearance": "konrads_dark_wool_sweater_with_rolled_sleeves_over_field_slacks",
        "social_relational": "reclaimed_beat_1_90_10_thesis_on_us_senate_sworn_record_trigger_free"
      }
    },
    "npc_nora": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "montpelier_reading_room",
        "age": 24,
        "role": "doctor_of_economics_open_denominator_auditor",
        "emotional": "humbled_razor_econometric_drive -> exhausted_electric_certainty",
        "secret_interest": "behavioral_persuasion",
        "cognitive_beliefs": "commits_to_auditing_hidden_cost_of_lindqvist_econometrica_offer",
        "psychological_defense": "dropped_performative_wager_bravado",
        "knowledge_gained": "rotterdam_three_wave_rollout_dates_isolate_day_45_arrears_under_gdpr",
        "social_relational": "awarded_rule_9_doctorate_with_unanimous_distinction_without_belmont_nda"
      }
    },
    "npc_tobias": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "boston_south_station",
        "age": 26,
        "role": "law_fellow_confidant",
        "emotional": "careful_judicial_clerk_poise -> warm_grounded_solidarity",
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
        "lighting": "bright_saturday_january_frost_glare_across_pine_table",
        "atmosphere": "clear_rested_morning_reckoning_before_ostrowski_confrontation",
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
        "lighting": "flat_thursday_afternoon_winter_overcast_over_oak_desks",
        "atmosphere": "sharp_72_hour_data_impasse_over_dutch_gdpr_anonymization",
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
        "location": "dirksen_marble_corridor",
        "age": 41,
        "role": "meridian_civic_labs_managing_partner_and_general_counsel",
        "emotional": "braced_high_alert_urgency -> stark_blindsided_all_is_lost_chill",
        "knowledge_gained": "section_914_winter_energy_omnibus_holds_48m_ma_liheap_heating_grants_hostage_ahead_of_feb_10_cloture",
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
        "location": "ma_audit_board_office",
        "age": 34,
        "role": "meridian_civic_labs_senior_quantitative_auditor",
        "emotional": "sharp_exhausted_triumph -> steady_surgical_readiness",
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
        "lighting": "warm_evening_cafe_lamps_against_january_snowfall",
        "atmosphere": "sharp_internal_friction_over_vermeer_83_percent_claim",
        "access_security": "public_cambridge_cafe_two_blocks_from_sarah_alvarez_office"
      }
    },
    "loc_bpl_civic_annex": {
      "entity_type": "location",
      "state": {
        "lighting": "pale_january_afternoon_sun_across_green_bankers_lamps",
        "atmosphere": "transatlantic_regulatory_friction_between_geneva_washington_and_boston",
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
        "emotional": "decisive_demanding_impartiality -> sober_governor_freeze_pressure",
        "knowledge_gained": "ma_governor_froze_three_audit_board_expansions_pending_48m_liheap_cloture"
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
        "location": "union_station_dc",
        "age": 53,
        "role": "swiss_eu_digital_governance_rapporteur",
        "emotional": "flint_transatlantic_siege_resolve -> icy_transatlantic_alliance_focus",
        "knowledge_gained": "antwerp_itemized_heating_surcharges_jump_12_4_percent_at_day_45_while_base_rent_stays_flat"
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
        "emotional": "urgent_combative_focus -> sober_costed_dignity",
        "knowledge_gained": "rotterdam_three_wave_11_8_percent_day_45_proof_and_brussels_ecological_fallacy_memo",
        "cognitive_beliefs": "refuses_to_let_six_universities_repeat_basel_2021_blind_endorsement_without_raw_attrition_logs"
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
        "location": "union_station_dc",
        "age": 44,
        "role": "us_senate_commerce_subcommittee_senior_majority_counsel",
        "emotional": "cold_stung_hill_fury -> razor_floor_fight_command",
        "knowledge_gained": "six_day_bipartisan_floor_amendment_strike_and_six_governor_liheap_parity_path"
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
        "location": "dirksen_room_253",
        "age": 48,
        "role": "adaptive_civic_systems_managing_director_brussels",
        "emotional": "granite_cornered_defense -> austere_unrepentant_concession",
        "cognitive_beliefs": "accepts_five_day_counterfactual_benchmark_confident_adaptive_beats_dorchester",
        "social_relational": "admitted_11_4_percent_day_45_fee_revenue_under_18_usc_1001_shattering_ip_shield"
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
        "lighting": "flat_fluorescent_office_glare_over_gray_state_steel_desks",
        "atmosphere": "scrappy_public_salary_war_room_facing_federal_preemption",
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
        "emotional": "cold_fiduciary_resolve -> austere_bruised_integrity",
        "knowledge_gained": "rotterdam_three_wave_14_day_shift_contradicts_january_1_rent_index_excuse",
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
        "lighting": "warm_bedside_amber_lamp_against_rainy_washington_brick",
        "atmosphere": "deep_unhurried_sensual_closeness_on_eve_of_sworn_senate_testimony",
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
        "location": "dirksen_room_253",
        "age": 58,
        "role": "us_senate_commerce_subcommittee_chair",
        "emotional": "impassive_senatorial_gravitas -> sharp_displeased_scrutiny"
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
    }
  },
  "fog_of_war_knowledge": {
    "npc_miriam": {
      "knows": [
        "She remains 100% trigger-free",
        "MA Governor froze three Audit Board expansions over $48M LIHEAP",
        "6 days remain to Wed Feb 10 Senate Cloture and 8 days to Fri Feb 12 Brussels Ministerial Council",
        "12 Amherst doctoral fellows remain unfunded after Sunday's 5-1 vote"
      ],
      "falsely_believes": [
        "All six New England governors will align quickly once they read Vermeer's sworn 11.4% admission"
      ],
      "hides": [
        "Fierce steady grit stepping into Season 3 Act III wholly unarmored beside Konrad"
      ],
      "must_not_know": [
        "Which two New England governors K Street and Adaptive Civic Systems are already lobbying quietly ahead of Saturday's governors' summit in Chunk 13"
      ],
      "nested_tom": [
        "Miriam believes Gallagher and Hofstetter just welded Washington and Brussels into one winnable six-day fight"
      ]
    },
    "npc_prof_gert": {
      "knows": [
        "Two utility-trade counsels met Pritchard's director and an Appropriations clerk for 45 minutes at 11:48 PM"
      ],
      "falsely_believes": [
        "Warning Claire before 9:30 AM gives Gallagher time to block any appropriations detour"
      ],
      "hides": [
        "Quiet pride that his Montpelier terminal still out-reads K Street"
      ],
      "must_not_know": [
        "That Appropriations leadership already locked the Section 914 omnibus draft before sunrise"
      ],
      "nested_tom": [
        "Gert believes Claire caught the exact implications immediately"
      ]
    },
    "npc_nora": {
      "knows": [
        "Antwerp's open court column proves +12.4% Day-45 deferred heating fees",
        "Suffolk's stay lifts Tuesday at 5:00 PM"
      ],
      "falsely_believes": [
        "Thomas Vermeer will blink and strip line twelve tomorrow rather than burn six universities"
      ],
      "hides": [
        "Pure intellectual exhilaration seeing Belgium's statutory column finish Rotterdam's proof"
      ],
      "must_not_know": [
        "That Vermeer will coldly withdraw $900k at 12:00 PM tomorrow"
      ],
      "nested_tom": [
        "Nora believes Halstead now has zero excuse left to protect Adaptive"
      ]
    },
    "npc_tobias": {
      "knows": [
        "Consortium struck line twelve 5-1 and Adaptive pulled $900k",
        "Prof. Gert is monitoring federal K Street lobbying filings from Montpelier"
      ],
      "falsely_believes": [
        "Winning Wednesday's subcommittee hearing will wrap Massachusetts's regulatory threat cleanly"
      ],
      "hides": [
        "Warm quiet pride seeing Konrad buy his own coach ticket without complaint"
      ],
      "must_not_know": [
        "What exact Section 914 omnibus play K Street is preparing in Washington"
      ],
      "nested_tom": [
        "Tobias believes Judge Morales would approve of how strictly he respected his clerk boundary today"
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
        "Commissioner Calloway confirmed the Governor's freeze on three board expansions",
        "Only a 60-vote Floor Amendment Strike or 6-governor LIHEAP Parity Certification defeats Section 914 before Feb 10"
      ],
      "falsely_believes": [
        "Winning Massachusetts's Governor back first guarantees Connecticut and New Hampshire follow cleanly"
      ],
      "hides": [
        "Sober determination refusing to let two hundred thousand families become K Street's lever"
      ],
      "must_not_know": [
        "What fresh counter-proposal Thomas Vermeer is offering Connecticut's utility commission in Chunk 13"
      ],
      "nested_tom": [
        "Claire believes Ostrowski and Halstead's six university presidents give her real bipartisan cover in statehouses"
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
        "Suffolk stay expires automatically Tue Feb 2 at 5:00 PM",
        "She will publish Beacon Hill's sub-vendor dropout tables at 5:01 PM"
      ],
      "falsely_believes": [
        "The sub-vendor tables only confirm Rotterdam's Day-45 mechanics"
      ],
      "hides": [
        "Nerves riding into Washington D.C. for the first time since whistleblowing"
      ],
      "must_not_know": [
        "That Beacon Hill's unsealed U.S. prospectus contains an explicit 11.4% Deferred Reconciliation Fee Revenue projection"
      ],
      "nested_tom": [
        "Rachel believes Claire's calm hides deep dread about losing the Audit Board"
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
        "The Hague and Brussels Trade Directorate tabled a Feb 12 Ministerial Council motion to strip her inquiry's procurement veto",
        "Washington's Section 914 hit simultaneously"
      ],
      "falsely_believes": [
        "European ministries moved independently of K Street's omnibus timing"
      ],
      "hides": [
        "Cold steel resolve refusing to fold before February twelfth"
      ],
      "must_not_know": [
        "Whether six New England governors can form a joint open-benchmark bloc in time for Feb 12"
      ],
      "nested_tom": [
        "Hofstetter believes linking Washington's Feb 10 floor fight with Brussels's Feb 12 treaty standard is their sole survival path"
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
        "Section 408 is tabled in subcommittee",
        "His staff text just alerted him that Senate Appropriations inserted Section 914 into the Winter Energy Omnibus"
      ],
      "falsely_believes": [
        "He can still catch Claire before lunch and figure out a floor amendment before next week"
      ],
      "hides": [
        "White-hot fury at Appropriations leadership rolling his subcommittee chair"
      ],
      "must_not_know": [
        "That Brussels Trade Directorate is simultaneously moving against Sabine Hofstetter's inquiry"
      ],
      "nested_tom": [
        "Gallagher believes Thomas Vermeer knew about Section 914 the entire time he sat at that witness table"
      ]
    },
    "npc_thomas_vermeer": {
      "knows": [
        "Lying under 18 U.S.C. 1001 is a federal crime",
        "Schedule C-four sits printed directly in front of Chairman Pritchard"
      ],
      "falsely_believes": [
        "Admitting the fee line honestly while defending winter smoothing keeps his European technocratic reputation intact"
      ],
      "hides": [
        "Cold shock hearing how cleanly Antwerp and Massachusetts matched decimals"
      ],
      "must_not_know": [
        "How fast Brussels Trade Directorate will react to today's C-SPAN feed"
      ],
      "nested_tom": [
        "Vermeer believes K Street's Appropriations fallback is already locked regardless of Room 253"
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
        "Schedule C-four projects 11.4% U.S. deferred fee revenue",
        "Antwerp's open court records confirm +12.4% Day-45 heating surcharges",
        "Dorchester holds 79.5% with zero deferred fees"
      ],
      "falsely_believes": [
        "Tabling Section 408 here ends his personal involvement cleanly"
      ],
      "hides": [
        "Genuine irritation at Vermeer omitting Schedule C-four during Monday's courtesy visit"
      ],
      "must_not_know": [
        "How fiercely Appropriations leadership intends to push Section 914 before noon"
      ],
      "nested_tom": [
        "Pritchard believes Gallagher handed him the exact record needed to kill Section 408 safely"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 155,
      "timestamp": "2027-02-02T22:20:00Z",
      "scene_title": "Behind the Gallery Rail",
      "player_input": "Advancing five hours and five minutes to 10:20 PM Tuesday inside our quiet second-floor Capitol Hill rowhouse guestroom as steady winter rain brushes the brick sill eleven hours before Miriam takes the United States Senate witness oath, I lay Beat Sixteen's creased white index card cleanly beside her bound Stowe-and-Dorchester witness folder and my intact October 2028 Bern censure slip under the warm bedside lamp. Telling her simply that sitting silent behind tomorrow's public gallery rail while she speaks completely in her own unscripted voice is the proudest seat I have ever held, I turn off the hall light and gather her smoothly against me when she sets her folder aside and reaches for my collar.",
      "clean_script": "INT. CAPITOL HILL ROWHOUSE GUESTROOM - NIGHT\n\nRain whispers along brick sills. Amber light warms Beat Sixteen's card as Miriam draws Konrad close by his collar.\n\nMIRIAM\nEleven hours from now I swear in before a United States Senate subcommittee, Konrad, and you sit silently behind that wooden gallery rail keeping every millimeter of your Bern order spotless while Thomas Vermeer tries to explain eleven-point-four percent. Do you have any idea how rare it is to stand beside a man who never once needs to step in front of my microphone to feel tall?\nStop standing three inches back looking composed and come straight into my reach. Let me slip this soft wool sweater cleanly over your head so I can feel the warmth of your chest beneath my palms.\n\nShe kisses him slowly as his palms warm her waist beneath cotton.\n\nMIRIAM\nMmm... slower like that, Konrad, letting your mouth stay warm across mine before you trace down along my jaw and the quiet line of my throat. Feel how steady my heartbeat runs beneath your fingertips? No rehearsal notes left in my head, no Senate room waiting inside these walls, only winter rain on Capitol brick and your breath warm beside my neck.\nYes... kiss right along my collarbone again, slow and unhurried while my fingers weave cleanly into the hair at your nape. Ease the cotton off my shoulder and pull me down beside you onto the warm quilt.\n\nWool folds over the chair in warm lamplight beside rainy glass.\n\nMIRIAM\nStay right here over me, palms warming smoothly down my waist and ribs while your lips return soft and deep to mine. Feel how clean and steady this room stays when neither of us is hiding a card or guarding an exit? Four months ago we began across two black cups wondering whether anyone in a warm room truly chooses freely. Look at us tonight in Washington with Beat Sixteen's card resting face-up beside a Senate binder and zero hidden leverage anywhere between us. Tomorrow morning we walk into Dirksen Room Two-Fifty-Three side by side. Tonight just hold me close against you, kiss me slowly, and let the whole city wait until dawn."
    },
    {
      "beat_id": 156,
      "timestamp": "2027-02-03T07:45:00Z",
      "scene_title": "The Committee Morning",
      "player_input": "Cutting cleanly across a nine-hour-and-twenty-five-minute overnight fade-to-black into pale frost-washed Wednesday morning at 7:45 AM, February third inside our Capitol Hill rowhouse kitchen, I press hot Briggs dark Sumatran coffee from our travel bag beside Beat Sixteen's white card and my intact October 2028 Bern censure slip as Miriam checks her witness collar and Claire Hargrove, Rachel Solis, and Dr. Nora Lindholm arrive with stamped exhibit packets. Setting the kitchen phone squarely on speaker the instant Prof. Gert calls from Montpelier's public archive with an eleven-forty-eight PM lobbying alert, I listen closely as a much quieter shadow falls over today's nine-thirty Senate hearing.",
      "clean_script": "FADE TO BLACK.\n\nINT. CAPITOL HILL ROWHOUSE KITCHEN - MORNING\n\nCrisp February sun breaks across wet brick yards. Steam rises from dark Sumatran mugs beside stamped Senate exhibit folders as Prof. Gert's dry Vermont voice rings out sharp over the kitchen speakerphone.\n\nPROF. GERT (OVER SPEAKER)\nGood morning, Washington, and drink that Briggs dark Sumatran fast because Ruth kept my kettle hot until midnight for a reason. At eleven-forty-eight last night, six hours after Claire's Audit Board published Adaptive's eleven-point-four-percent fee prospectus, two senior utility-trade counsels filed a mandatory Capitol Hill lobbying contact log. They did NOT meet with Owen Gallagher, and they did NOT file a single written rebuttal for Dirksen Room Two-Fifty-Three.\nThey logged a forty-five-minute late-night session with Senator Kenneth Pritchard's legislative director AND a senior energy clerk from the Senate Appropriations Committee! Why does a utility trade lobby stop fighting a Commerce subcommittee markup and walk down the hall to Senate Appropriations at midnight, Claire?\n\nCLAIRE HARGROVE\nBecause they read Schedule C-four at five-zero-one yesterday and realized Thomas Vermeer cannot defend eleven-point-four-percent deferred fees under federal oath! Wait, Arthur, remember Owen Gallagher's exact side remark on the Dirksen steps yesterday: 'unless leadership pulls this bill via an appropriations bypass.' If K Street is building an appropriations fallback behind Room Two-Fifty-Three, we have to destroy Section Four-Oh-Eight so thoroughly on public television at nine-thirty that no senator wants their fingerprints on a stealth copy!\n\nNORA\nThank you for burning midnight oil in Montpelier snow, Prof. Gert; tell Ruth we owe her a whole crate of Vermont apples when we get back north. Rachel and I double-checked every single Antwerp and Dorchester footnote at six-thirty. If K Street plans an end-run, let us make Thomas Vermeer admit that eleven-point-four-percent revenue line under penalty of perjury first.\n\nRACHEL SOLIS\nAgreed. Dr. Sabine Hofstetter just texted from the Swiss Embassy that she is already seated in Dirksen's diplomatic observer row with Antwerp's wax-stamped original, and Owen Gallagher cleared our exhibit tabs with the Senate clerk ten minutes ago.\n\nMIRIAM\nEight-fifteen leaves us thirty minutes to clear Dirksen security cleanly, everyone. Keep your October 2028 slip right in your coat pocket, Konrad, take your silent seat behind the public gallery rail, and watch what happens when ninety-ten meets federal oath. Thank you, Arthur; we will call you right after the gavel."
    },
    {
      "beat_id": 157,
      "timestamp": "2027-02-03T09:35:00Z",
      "scene_title": "Under Federal Oath",
      "player_input": "Advancing one hour and fifty minutes to 9:35 AM Wednesday, February third inside the packed oak-paneled Senate Commerce Hearing Room 253 in the Dirksen Building as television cameras pan across the dais, I sit completely silent and unpaid behind the public wooden gallery rail with my coat folded over my lap and my intact October 2028 Bern censure order resting inside my breast pocket while Dr. Sabine Hofstetter observes from the diplomatic row. Watching Subcommittee Chair Senator Kenneth Pritchard swear in Thomas Vermeer beside Claire Hargrove, Dr. Nora Lindholm, and Miriam Hale under federal oath, I keep my face wholly still as Owen Gallagher drops Massachusetts's five-oh-one Schedule C-four and Antwerp's notarized court ledger directly onto Vermeer's lectern.",
      "clean_script": "INT. DIRKSEN SENATE COMMERCE HEARING ROOM 253 - MORNING\n\nBright television lights gleam over dark walnut paneling and brass microphones. Senator Kenneth Pritchard, fifty-eight, trim steel-rimmed glasses sharp above a navy suit, raps the gavel once while Konrad sits silent behind the rear wooden gallery rail.\n\nTHOMAS VERMEER\nMr. Chairman, thank you for convening this hearing on Section Four-Oh-Eight Federal Civic-Interface Preemption. Our European winter telemetry in Rotterdam achieved eighty-three-point-one percent heating protection by giving stressed renters a forty-eight-hour reflective pause before losing winter coverage. Yet just three days ago, state-level activism out of Massachusetts drove nine hundred thousand dollars of philanthropic research funding straight out of six New England universities. Uniform federal interoperability standards prevent state boards from sabotaging proven winter safety tools.\n\nSENATOR KENNETH PRITCHARD\nAppreciate the opening, Mr. Vermeer, and remember every witness at that mahogany table sits under eighteen U.S.C. one-thousand-one federal oath today. Majority Counsel Owen Gallagher, enter your three certified exhibits and put your question cleanly.\n\nOWEN GALLAGHER\nMr. Vermeer, entered onto the permanent Senate record without objection are Exhibit One, Massachusetts Open Civic Utility Audit Board's five-zero-one PM publication of Beacon Hill's unsealed U.S. pilot prospectus, Schedule C-four; Exhibit Two, Dr. Sabine Hofstetter's notarized Antwerp Municipal Civil Court sixty-day arrears return wholly outside EU Article Fourteen; and Exhibit Three, Dr. Nora Lindholm's Rotterdam three-wave difference-in-differences ledger.\nYou sat in Chairman Pritchard's office Monday morning praising elderly winter protection and never once mentioned two numbers printed right in front of you. First, Antwerp's public court clerks show base rent arrears flat at two-point-one percent while itemized deferred heating surcharges jumped twelve-point-four percent on Day Forty-Five. Second, line fourteen of your own American pilot prospectus models eleven-point-four percent gross 'Deferred Reconciliation Fee Revenue' collected from Day-Forty-Five non-responder rollovers! Under penalty of perjury, Mr. Vermeer: did Adaptive Civic Systems price Day-Forty-Five deferred fees directly into your American licensing return?\n\nEvery camera lens pivots straight onto Thomas Vermeer as his falsifiability undertaking locks squarely under federal oath.\n\nCLAIRE HARGROVE\nAnd note for the Chairman before Mr. Vermeer answers: Massachusetts's Open Audit Board is NOT an activist group chasing nine hundred thousand dollars off campus. We run Dorchester's sixty-thousand-household winter heating charter at seventy-nine-point-five percent unforced retention with zero deferred fee buckets, zero mid-February surprise bills, and every verification checksum published open-access by Dr. Rachel Solis.\n\nSENATOR KENNETH PRITCHARD\nAnswer Counsel Gallagher's question yes or no first, Mr. Vermeer, and then we hear directly from Dr. Lindholm and Ms. Hale before this chair touches a single markup line."
    },
    {
      "beat_id": 158,
      "timestamp": "2027-02-03T10:25:00Z",
      "scene_title": "The Remaining Ten Percent Under Oath",
      "player_input": "Advancing fifty minutes to 10:25 AM inside Dirksen Room 253 as live cameras hold tight on the witness table and Dr. Sabine Hofstetter takes crisp notes in the diplomatic row, I remain completely silent and motionless behind the wooden public gallery rail honoring Bern's October 2028 wall to the millimeter. Watching Thomas Vermeer choose literal sworn candor over perjury on Schedule C-four before Dr. Nora Lindholm lays Rotterdam beside Dorchester and wholly unconditioned Miriam Hale steps cleanly into her Senate microphone to reclaim Beat One's ninety-ten thesis directly across the mahogany table, I watch Senator Kenneth Pritchard drop the gavel tabling Section Four-Oh-Eight in subcommittee.",
      "clean_script": "INT. DIRKSEN SENATE COMMERCE HEARING ROOM 253 - LATE MORNING\n\nHush holds across the bright walnut chamber. Thomas Vermeer adjusts his brass microphone with cool, bruised technocratic poise, meeting Senator Kenneth Pritchard straight on.\n\nTHOMAS VERMEER\nYes, Chairman Pritchard, under federal oath: Schedule C-four did model eleven-point-four percent gross U.S. revenue from Day-Forty-Five deferred reconciliation tiers, because commercial municipal infrastructure requires sustainable financing. I make zero false confession here, however: our engineers genuinely designed the forty-eight-hour pause to stop panicked January shutoffs, not to copy Martin Lindqvist's Zurich fraud. If this committee rejects proprietary stability tiers openly, so be it.\n\nNORA\nThank you for plain arithmetic under oath, Mr. Vermeer. Look at the two winter ledgers sitting side by side in Chairman Pritchard's binder: Adaptive Civic Systems' forty-eight-hour pause delivers eighty-three-point-one percent on Day Thirty ONLY by dumping twelve-point-four percent excess deferred heating surcharges onto Antwerp households on Day Forty-Five and pricing eleven-point-four percent fee revenue in America. Right beside it sits Massachusetts's open Dorchester charter, audited by Dr. Rachel Solis with zero trade-secret seals: seventy-nine-point-five percent unforced winter retention across sixty thousand urban apartments, zero deferred fee buckets, zero mid-February surprise bills.\n\nMiriam leans calmly toward her brass microphone, voice steady, warm, and wholly unscripted across the packed chamber.\n\nMIRIAM\nChairman Pritchard, twice this winter Mr. Vermeer quoted my June 2026 Vermont fieldwork arguing that because ninety percent of stressed human choice bends to social gravity and fatigue, private vendors ought to add hidden friction to protect citizens from themselves. I answered that exact argument before the American Anthropological Review Council in October, and I will put it onto the United States Senate record today.\nNinety percent is gravity, Mr. Chairman, yet the remaining ten percent is where democratic consent actually lives: when an ordinary renter sees the exit door clearly in plain language and still decides where to put their feet. Rural Stowe held seventy-nine percent honestly. Urban Dorchester held seventy-nine-point-five percent honestly. You do not need to hide an eleven-point-four-percent fee behind a forty-eight-hour delay to keep families warm in winter; you only need to treat citizens like consenting adults rather than balance-sheet inventory.\n\nPritchard removes his glasses, eyes Schedule C-four, and raps the gavel.\n\nSENATOR KENNETH PRITCHARD\nThis chair is not asking the United States Senate to preempt Massachusetts's open utility audit board so an overseas vendor can collect eleven-point-four percent deferred fees in the dark. Section Four-Oh-Eight Federal Preemption is formally TABLED in subcommittee, effective immediately, with all three open exhibits entered into permanent Senate print. Hearing adjourned!\n\nPress murmur rises. By the staff door, Owen Gallagher freezes over a flashing phone.\n\nOWEN GALLAGHER\nDo not celebrate yet, Claire, Nora, Miriam. Meet me in the marble corridor after recess; Appropriations leadership just filed something."
    },
    {
      "beat_id": 159,
      "timestamp": "2027-02-03T13:15:00Z",
      "scene_title": "The Omnibus Rider",
      "player_input": "Advancing two hours and fifty minutes to 1:15 PM inside the echoing pale marble corridor outside Dirksen Senate Hearing Room 253 as early afternoon sleet darkens the tall Capitol windows, I stand quietly two paces back beside Miriam honoring my October 2028 Bern compliance wall completely while Owen Gallagher strides down the marble tiles carrying a freshly printed excerpt of the Federal Winter Energy Reliability Omnibus Bill directly toward Claire Hargrove, Rachel Solis, Dr. Nora Lindholm, and Dr. Sabine Hofstetter. Absorbing every word of both Washington's stealth Appropriations bypass and Brussels's diplomatic counter-strike without flinching or offering cheap comfort, I witness Season Three's true midpoint price lock across both continents.",
      "clean_script": "INT. DIRKSEN SENATE MARBLE CORRIDOR - AFTERNOON\n\nCold sleet streaks high arched windows across echoing white marble. Owen Gallagher slaps a stapled legislative excerpt cleanly onto the marble bench beside Claire Hargrove as Dr. Sabine Hofstetter holds up her glowing red-headered Geneva tablet.\n\nOWEN GALLAGHER\nProf. Gert's eleven-forty-eight PM lobbying alert was dead on target, Claire, and I am furious I did not see it before nine-thirty. Because Thomas Vermeer knew Schedule C-four would bury Section Four-Oh-Eight in open subcommittee, K Street did not bother fighting us in Room Two-Fifty-Three. At twelve-thirty sharp, Senate Appropriations leadership folded a rewritten Section Nine-Fourteen 'National Winter Grid Interoperability Standard' straight into the must-pass Federal Winter Energy Reliability Omnibus heading for a Senate floor cloture vote in six days, Wednesday, February tenth, with ZERO subcommittee hearings!\nMy subcommittee evidentiary authority just hit Exception One cleanly: Appropriations pulled the jurisdiction straight out from under Chairman Pritchard's gavel. Now read paragraph four before you even breathe, Claire. Section Nine-Fourteen politely lets Massachusetts keep its Open Audit Board on paper, EXCEPT any state whose audit standard conflicts with a 'Federally Certified Stability Buffer' forfeits one hundred percent of its federal LIHEAP winter heating matching grants! Forty-eight million dollars in Dorchester and statewide heating assistance held hostage against your board!\n\nCLAIRE HARGROVE\nForty-eight million dollars in low-income heating assistance! If I refuse to stand down, Massachusetts loses winter heating funds for two hundred thousand households; if I certify Vermeer's stability buffer, our Audit Board becomes a rubber stamp for eleven-point-four-percent deferred fees! No Massachusetts governor on earth can gamble forty-eight million dollars in February!\n\nDR. SABINE HOFSTETTER\nAnd add the European half of this synchronized strike before you despair alone, Ms. Hargrove. Ten minutes after C-SPAN broadcast Antwerp's court ledger, The Hague and Brussels Trade Directorate tabled an emergency motion for the February twelfth Brussels Ministerial Council, eight days from today, to strip my 2027 Behavioral Governance Inquiry of binding procurement veto power unless Geneva ratifies a formal transatlantic open-benchmark charter beforehand.\n\nRACHEL SOLIS\nWait a second: we beat them in Amherst and lost nine hundred thousand dollars for twelve students. We beat them under federal oath in Room Two-Fifty-Three, and two hours later they hold forty-eight million dollars of Dorchester's heat hostage in an omnibus bill AND try to gut Geneva in eight days?!\n\nOWEN GALLAGHER\nWelcome to real institutional power, Dr. Solis; when you beat clean technocrats in open daylight, they do not cry, they change the legislative room. Meet me at Union Station tomorrow morning at eight-ten before your train north. There is exactly ONE procedural seam left to strip Section Nine-Fourteen on the Senate floor before Wednesday cloture, and it is going to take six New England governors plus every ounce of proof you have."
    },
    {
      "beat_id": 160,
      "timestamp": "2027-02-04T08:10:00Z",
      "scene_title": "The Forty-Eight-Million-Dollar Hostage",
      "player_input": "Advancing eighteen hours and fifty-five minutes to frost-bright Thursday morning at 8:10 AM, February fourth beneath the vaulted limestone arches of Washington Union Station beside Gate Twelve for the northbound Acela, I set my self-paid coach stub cleanly beside Beat Sixteen's creased white index card, my intact October 2028 Bern censure order, and our stapled four-page copy of Omnibus Section Nine-Fourteen while Claire Hargrove, Rachel Solis, Dr. Nora Lindholm, Miriam, Dr. Sabine Hofstetter, and Owen Gallagher gather over hot paper coffees. Listening steadily without crossing one millimeter of my Swiss compliance rail as Commissioner Diane Calloway and Provost Carolyne Ostrowski report the real overnight fallout from Boston and Amherst, I watch Owen Gallagher lay down our single razor-thin path across the next six days.",
      "clean_script": "INT. WASHINGTON UNION STATION CONCOURSE - MORNING\n\nPale February sun cuts across high gold-leaf arches and polished marble. Steam lifts from paper coffee cups beside Beat Sixteen's creased white card, Konrad's self-paid coach stub, and stapled Section 914 as Claire Hargrove holds Commissioner Calloway's line beside Provost Ostrowski's Amherst bridge.\n\nCOMMISSIONER DIANE CALLOWAY (OVER SPEAKER)\nGood morning, Washington, and I will not sugarcoat Beacon Hill's overnight order, Claire. Following Appropriations' Section Nine-Fourteen filing yesterday afternoon, the Governor's office just froze all three pending New England Open Audit Board expansions until Massachusetts knows whether forty-eight million dollars in federal LIHEAP winter heating grants are safe. Dorchester's current seventy-nine-point-five percent tariff stays running cleanly, yet nobody on State Street is signing a single new charter until February tenth's Senate floor vote clears.\n\nDEAN CAROLYNE OSTROWSKI (OVER SPEAKER)\nAnd from Amherst, Claire and Dr. Lindholm: President Halstead and I stand one hundred percent behind Sunday's five-to-one vote, yet twelve junior doctoral fellows across three public-policy departments still face a nine-hundred-thousand-dollar February bridge gap while Washington holds states hostage. Tell Senator Pritchard's counsel we will put six university presidents' signatures behind open public benchmarks if Congress strips Section Nine-Fourteen.\n\nOWEN GALLAGHER\nThen hear the ONE procedural seam left before Wednesday, February tenth Senate floor cloture, everyone, six days flat. Because Appropriations buried Section Nine-Fourteen inside a must-pass winter energy omnibus, my subcommittee cannot touch it. What CAN kill Section Nine-Fourteen on the Senate floor is a bipartisan Floor Amendment Strike backed by sixty votes, OR an ironclad Federal-State LIHEAP Parity Certification signed jointly by all six New England governors proving zero-friction open tariffs keep families warm without a single hidden Day-Forty-Five fee.\n\nDR. SABINE HOFSTETTER\nAnd tie that six-governor parity certification directly to my February twelfth Brussels Ministerial Council, eight days from today! If six American state governors certify Dorchester's open zero-friction benchmark alongside Antwerp's statutory court proof before Wednesday cloture, The Hague's trade bloc loses the votes to strip my 2027 inquiry veto on Friday. I fly back to Geneva tonight; win Boston and six statehouses before Tuesday noon.\n\nCLAIRE HARGROVE\nSix days until Senate cloture, forty-eight million dollars in winter heat on the line, three frozen state expansions, and twelve unfunded Amherst fellows. Grab your binders, Rachel and Nora; we ride north to build a six-governor coalition before Sunday night.\n\nGate Twelve chimes green. Miriam rests her warm fingers lightly beside Beat Sixteen's creased white card and Konrad's intact October 2028 Bern slip, meeting his gaze squarely in bright station sunlight.\n\nMIRIAM\nWe won Amherst five to one, we won Dirksen Room Two-Fifty-Three under federal oath, and real power answered with a forty-eight-million-dollar winter hostage and an eight-day clock across two continents. Twenty months still honest on Bern, zero shortcuts packed in our bags, and six days to save the board. Board the train, Konrad. The real half of Season Three starts right now."
    }
  ]
}
```

---

## 3. Season 3 Act II Settled Ledger & Act III Launchpad (Entering Beat 161)

- **Cumulative Status:** **160 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-02-04T08:10:00Z`, 112 days across **Season 1 [Beats 1-64]** + **Season 2 [Beats 65-128]** + **Season 3 Act I [Beats 129-144]** + **Season 3 Act II [Beats 145-160]**).
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon):**
  1. **Konrad Lindner (`pc_konrad`):** Two-year Swiss federal censure intact through **October 2028** (~20 months remaining); permanent Alder Ridge campus ban & `obj_konrad_appeal_waiver` respected completely (off-campus Pleasant Street, Amherst Inn, Amherst Town Hall gallery; self-paid Amtrak coach stubs; 6-foot Dirksen courtyard wall; silent unpaid public Senate gallery rail).
  2. **Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)**. Placed Beat 1's 90/10 thesis + Stowe 79% / Dorchester 79.5% directly into the U.S. Congressional Record under oath (Beat 158).
  3. **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement **permanently forfeited**; anchored Montpelier's public archive pulling Rotterdam's Procurement Gazette (Beat 145) and catching K Street's 11:48 PM Senate Appropriations LDA filing (Beat 156).
  4. **Claire Hargrove (`npc_claire_hargrove`, age 41) & Rachel Solis (`npc_rachel_solis`, age 34):** Claire's Meridian equity stays wiped out in Delaware Chancery; published Beacon Hill's unsealed Schedule C-four (`11.4%` U.S. Deferred Reconciliation Fee Revenue) at 5:01 PM Tuesday after Suffolk's stay expired; Massachusetts's Governor just froze three pending Open Audit Board expansions due to Section 914's **$48M LIHEAP** hostage (Dorchester's existing 79.5% tariff continues running cleanly).
  5. **Dr. Nora Lindholm (`npc_nora`, age 24):** Rule 9 doctorate with unanimous distinction; co-proved Rotterdam's three staggered waves (+11.8% Day 45-52) and Antwerp's itemized heating surcharges (+12.4% vs 2.1% rent) under U.S. Senate oath.
  6. **Tobias Marsh (`npc_tobias`, age 26):** Clerking at Burlington Vermont Appellate Court under Judge Morales with strict judicial-clerk neutrality firewall (zero advocacy).
  7. **Amherst Consortium 5-1 Fiscal Price:** Provost Carolyne Ostrowski (56) and President Richard Halstead (62) struck Adaptive's Interoperability Annex 5-1 publicly, causing Adaptive/Beacon Hill to withdraw all **$900,000** at Sunday noon and leaving **12 New England doctoral fellowships genuinely unfunded** going into February.
- **Season 3 Cast Updates Entering Chunk 13 (Zero Promptonyms):**
  - **President Richard Halstead (`npc_richard_halstead`, 62):** Consortium engineering-dean president who logged K Street calls publicly and led the 5-1 strike; now working with Ostrowski to bridge 12 unfunded fellows and back six-state open benchmarks.
  - **Senator Kenneth Pritchard (`npc_kenneth_pritchard`, 58):** U.S. Senate Commerce Subcommittee Chair; tabled Section 408 cleanly after Vermeer's sworn 11.4% admission, now rolled by Appropriations leadership's Section 914 Omnibus rider.
  - **Owen Gallagher (`npc_owen_gallagher`, 44):** Majority Counsel; his subcommittee test (`trg_senate_preemption_record_test`) was lawfully bypassed via Scope Exception #1 (Omnibus Bypass), now mobilizing a 60-vote bipartisan Floor Amendment Strike + Six-Governor LIHEAP Parity Certification before Wed Feb 10 cloture.
  - **Dr. Sabine Hofstetter (`npc_sabine_hofstetter`, 53):** Flying back to Geneva facing a **Fri Feb 12 Brussels Ministerial Council** motion by The Hague & Brussels Trade Directorate to strip her 2027 Inquiry's binding procurement veto unless transatlantic parity is certified first.
  - **Thomas Vermeer (`npc_thomas_vermeer`, 48):** Admitted Adaptive's 11.4% U.S. fee projection calmly under 18 U.S.C. 1001 without perjury; now pivoting off-screen to pitch a compromise "transparent pause" to split two New England statehouses away from Claire's six-governor parity coalition!
- **Three Active/Suppressed Triggers Entering Chunk 13 (ZERO on Miriam!):**
  1. `trg_consortium_sunlight_covenant` (`active`, target: `npc_claire_hargrove`) — Suffolk stay expired; driving the six-governor LIHEAP parity coalition.
  2. `trg_geneva_open_benchmark_rule` (`active`, target: `npc_sabine_hofstetter`) — Reactivated via Antwerp open court records; defending Geneva's binding procurement veto before Feb 12 Brussels Ministerial Council.
  3. `trg_senate_preemption_record_test` (`suppressed`, target: `npc_owen_gallagher`) — Lawfully suppressed in subcommittee by Scope Exception #1 (Omnibus Bypass), primed to re-ignite on the U.S. Senate floor via bipartisan Floor Amendment Strike!
- **Three Converging Season 3 Act III Clocks (Chunk 13, Beats 161-176):**
  1. **6 Days (Wed Feb 10 Senate Omnibus Floor Cloture):** Assemble a **Six-Governor Federal-State LIHEAP Parity Certification** before Tuesday noon to strip Section 914 ($48M Massachusetts LIHEAP hostage) on the Senate floor while Vermeer tries to split two New England statehouses.
  2. **8 Days (Fri Feb 12 Brussels Ministerial Council):** Deliver joint transatlantic open-benchmark certification to defeat The Hague/Brussels Trade Directorate's motion stripping Dr. Sabine Hofstetter's binding 2027 inquiry veto.
  3. **Amherst 12-Fellowship Bridge & Massachusetts Freeze:** Protect six public universities' scholarly independence and unfreeze Massachusetts's three pending Open Audit Board expansions cleanly without a single corporate gag or Bern compliance breach.
