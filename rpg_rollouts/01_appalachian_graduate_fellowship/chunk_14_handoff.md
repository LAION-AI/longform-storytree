# Subagent Rollout Handoff Pack — Chunk 14

- **Scenario:** `appalachian_graduate_fellowship` — *The Alder Ridge Seminar*
- **Beat Window:** Beat `177` → Beat `192` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-02-09T22:15:00Z` (Tuesday, Feb 09, 2027 — 10:15 PM UTC)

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
  "scenario_id": "appalachian_graduate_fellowship",
  "next_beat_id": 177,
  "current_clock_iso": "2027-02-09T22:15:00Z",
  "current_day_label": "Tuesday, Feb 09, 2027 — 10:15 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_consortium_sunlight_covenant",
      "name": "The Consortium Sunlight Covenant",
      "status": "active",
      "targets": [
        "npc_claire_hargrove"
      ],
      "alert": "TIMER_TICKING (6.58h / 720.0h)",
      "condition": "Whenever philanthropic trustees or interstate university boards pitch the $900k Beacon Hill Civic Innovation Fund to New England campuses or municipal agencies carrying a Model Stability Confidentiality Annex hiding raw click-step dropout denominators, Claire Hargrove's post-Meridian public-audit vigilance compels her to publish every donor-board overlap and raw vendor exit denominator onto the Massachusetts public ledger before any university signs.",
      "exceptions": [
        "Suspended if an active federal grand-jury seal bars premature release of subpoenaed philanthropic donor records",
        "Does not breach Delaware Chancery confidentiality governing closed Meridian investor liquidation"
      ],
      "hard_invariants": [
        "Claire Hargrove strictly honors Konrad Lindner's October 2028 Bern censure with zero Boston utility consulting or fees",
        "Cannot be dissolved until the Northeast Interstate Consortium either strips its page-three confidentiality annex publicly or withdraws the offer"
      ],
      "intensity_driver": "final_18h_open_audit_stand_for_vote_60_and_48m_liheap"
    },
    {
      "trigger_id": "trg_geneva_open_benchmark_rule",
      "name": "The Geneva Open Baseline Standard",
      "status": "active",
      "targets": [
        "npc_sabine_hofstetter"
      ],
      "alert": "TIMER_TICKING (6.58h / 2160.0h)",
      "condition": "Whenever European ministry vendors or Washington commercial witnesses argue during the 2027 Behavioral Governance Inquiry that public-benefit opt-out friction should remain proprietary under trade-secret IP claims, Dr. Sabine Hofstetter's constitutional-law rigor compels her to test every ministry portal live against an open zero-friction public baseline derived strictly from published open-access audits such as Dorchester 79.4% and Stowe.",
      "exceptions": [
        "Suspended strictly for formal EU national-security encryption annexes unrelated to citizen opt-out interfaces",
        "Strictly barred from hiring, paying, funding, or shortening Konrad Lindner's Swiss censure before October 2028"
      ],
      "hard_invariants": [
        "Dr. Sabine Hofstetter retains full austere European judicial independence with zero deference to American or Swiss private networks",
        "Cannot be dissolved until the Geneva-Brussels 2027 Behavioral Governance Inquiry enters its formal public open-interface charter"
      ],
      "intensity_driver": "brussels_7_to_7_belgian_tiebreaker_hinged_explicitly_on_wed_10am_senate_cloture"
    },
    {
      "trigger_id": "trg_senate_preemption_record_test",
      "name": "The Section 408 Empirical Threshold",
      "status": "active",
      "targets": [
        "npc_owen_gallagher"
      ],
      "alert": "TIMER_TICKING (6.58h / 48.0h)",
      "condition": "Whenever commercial utility trade witnesses or Adaptive Civic Systems invoke Section 408 Federal Civic-Interface Preemption to strip state audit boards like Massachusetts's Open Civic Utility Audit Board of oversight while claiming national interoperability reduces winter arrears, Owen Gallagher's hard-nosed Hill evidentiary pride compels him to enter every unsealed open-court municipal docket (Rotterdam and Antwerp 60-day housing-court filings), Massachusetts's 5:01 PM sub-vendor prospectus, and Dorchester's verified 79.5% zero-deferred-fee baseline directly into the formal Senate Commerce markup record and force a live sworn comparison under penalty of 18 U.S.C. 1001 before any committee vote proceeds.",
      "exceptions": [
        "Suspended if Senate Commerce or Appropriations leadership invokes formal Committee Rule VII executive-session classification or merges Section 408 into a must-pass omnibus energy appropriation outside subcommittee markup",
        "Strictly barred from granting Konrad Lindner any paid witness status, floor counsel access, or Swiss censure relief prior to October 2028"
      ],
      "hard_invariants": [
        "Owen Gallagher remains an unsentimental Washington Majority Counsel loyal to bipartisan statutory durability, never becoming a partisan activist",
        "Cannot be dissolved until Section 408 either clears/fails formal Senate Commerce markup or is stripped/amended publicly with a state-audit transparency carve-out"
      ],
      "intensity_driver": "colliding_with_rule_22_acceleration_onto_8am_caucus_and_10am_cloture"
    },
    {
      "trigger_id": "trg_senate_floor_jurisdiction_oath",
      "name": "The Regular-Order Floor Rule",
      "status": "active",
      "targets": [
        "npc_kenneth_pritchard"
      ],
      "alert": "TIMER_TICKING (6.58h / 48.0h)",
      "condition": "Whenever Senate Appropriations leadership or K Street whips push Section 914 through the Winter Energy Omnibus bypassing Commerce Subcommittee's sworn Room 253 record while six sovereign New England governors certify zero-friction LIHEAP parity, Senator Kenneth Pritchard's institutional Senate committee-chair pride compels him to co-sponsor Owen Gallagher's bipartisan Floor Amendment Strike with three Appropriations-skeptic Western/Midwest senators and read Thomas Vermeer's sworn 11.4% Schedule C-four admission onto the Senate floor record before cloture closes.",
      "exceptions": [
        "Suspended if Appropriations leadership formally strips Section 914 voluntarily via a Manager's Amendment before the cloture motion ripens",
        "Strictly barred from naming, compensating, or granting Konrad Lindner floor staff access or Swiss censure relief prior to October 2028"
      ],
      "hard_invariants": [
        "Senator Kenneth Pritchard remains an unsentimental, fiscally conservative institutionalist who defends committee jurisdiction and state federalism, never becoming a partisan crusader",
        "Cannot be dissolved until Section 914 is either stripped by Floor Amendment Strike or Manager's Amendment or reaches final roll-call cloture on Wednesday, February 10"
      ],
      "intensity_driver": "locked_59_bipartisan_votes_facing_wed_10am_rule_22_cloture_gavel"
    }
  ],
  "entities_folded_state": {
    "pc_konrad": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "capitol_hill_rowhouse",
        "emotional": "austere_unblinking_stillness -> braced_eve_of_finale_clarity",
        "cover_intact": true,
        "knowledge_gained": "59_locked_votes_8am_caucus_for_vote_60_10am_rule_22_cloture_and_brussels_7_7_tiebreaker"
      }
    },
    "npc_miriam": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "capitol_hill_rowhouse",
        "age": 25,
        "role": "anthropology_phd_fellow",
        "emotional": "serene_unshakeable_poise -> luminous_eve_of_finale_resolve",
        "trust_in_konrad": "wholly_free_mutual_adult_belonging_with_zero_active_triggers",
        "cognitive_beliefs": "confirms_attraction_is_authentic_chosen_meaning_not_engineered_appetite",
        "knowledge_gained": "consortium_900k_offer_contains_page_3_model_stability_annex_masking_raw_dropout_denominators",
        "physiological": "steady_warm_pulse_and_soft_even_breath_beside_konrad",
        "clothing_appearance": "konrads_dark_wool_sweater_with_rolled_sleeves_over_field_slacks",
        "social_relational": "reclaimed_beat_1_90_10_thesis_on_us_senate_sworn_record_trigger_free"
      }
    },
    "npc_nora": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ma_audit_board_office",
        "age": 24,
        "role": "doctor_of_economics_open_denominator_auditor",
        "emotional": "razor_forensic_lock -> raw_exhausted_flare",
        "secret_interest": "behavioral_persuasion",
        "cognitive_beliefs": "commits_to_auditing_hidden_cost_of_lindqvist_econometrica_offer",
        "psychological_defense": "dropped_performative_wager_bravado",
        "knowledge_gained": "hartford_draft_page_five_embeds_schedule_b_two_system_stabilization_pass_through",
        "social_relational": "awarded_rule_9_doctorate_with_unanimous_distinction_without_belmont_nda"
      }
    },
    "npc_tobias": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "montpelier_reading_room",
        "age": 26,
        "role": "law_fellow_confidant",
        "emotional": "warm_grounded_solidarity -> disciplined_off_clock_departure",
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
        "lighting": "warm_amber_reading_lamps_against_snowbound_montpelier_night",
        "atmosphere": "transatlantic_war_council_absorbing_brussels_amherst_and_senate_blows",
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
        "emotional": "disciplined_steel -> unguarded_federalist_candor",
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
        "location": "brussels_swiss_mission",
        "age": 53,
        "role": "swiss_eu_digital_governance_rapporteur",
        "emotional": "stark_eleven_to_four_siege -> razor_seven_to_seven_knife_edge",
        "knowledge_gained": "brussels_council_deadlocked_7_to_7_with_belgian_trade_minister_undecided_as_vermeer_arrives"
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
        "emotional": "sober_costed_dignity -> bruised_fiduciary_grit",
        "knowledge_gained": "painful_faculty_reserve_cuts_bridge_six_fellows_leaving_six_still_unfunded",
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
        "lighting": "warm_parlor_lamplight_against_frost_rimmed_capitol_brick",
        "atmosphere": "irreversible_eve_of_season_3_finale_cliffhanger_11h45m_to_cloture",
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
        "emotional": "sharp_displeased_scrutiny -> flinty_regular_order_command",
        "social_relational": "commits_to_invoking_senate_rule_16_and_filing_bipartisan_s_amdt_412_by_5pm"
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
        "ownership_possession": "npc_kenneth_pritchard_and_npc_owen_gallagher_filed_on_us_senate_floor",
        "spatial_location": "us_senate_floor_calendar_and_capitol_hill_coffeehouse",
        "functional_or_digital_state": "rule_16_bipartisan_floor_amendment_strike_s_amdt_412_holding_58_confirmed_votes_2_short_of_60"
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
    }
  },
  "fog_of_war_knowledge": {
    "npc_miriam": {
      "knows": [
        "She remains 100% trigger-free",
        "59 Senate votes are locked",
        "She and Claire face undecided Senator #60 at 8:00 AM sharp before 10:00 AM Rule XXII cloture",
        "Brussels's 7-7 tie depends directly on tomorrow's vote",
        "2 Amherst fellows remain genuinely deferred to Autumn 2027"
      ],
      "falsely_believes": [
        "Winning Vote #60 at 8:00 AM guarantees a clean, quiet floor roll call at 10:00 AM"
      ],
      "hides": [
        "Deep luminous calm knowing she walks into tomorrow completely free and wholly prepared"
      ],
      "must_not_know": [
        "What final last-minute floor counter-amendment Appropriations whips and Thomas Vermeer will spring during Chunk 14 (Season 3 Finale)"
      ],
      "nested_tom": [
        "Miriam believes Konrad carries his intact October 2028 Bern rail with real dignity rather than bitterness"
      ]
    },
    "npc_prof_gert": {
      "knows": [
        "Section 914 Paragraph 6(c) ties ISO New England dispatch pools straight to federal stability buffers"
      ],
      "falsely_believes": [
        "Exposing Paragraph 6(c) locks New Hampshire cleanly onto Sunday's coalition"
      ],
      "hides": [
        "Quiet dry relish that Montpelier's public terminal beat K Street twice in three days"
      ],
      "must_not_know": [
        "That The Hague just locked 11 of 15 qualified-majority votes in Brussels against Hofstetter"
      ],
      "nested_tom": [
        "Gert believes Bates's granite New Hampshire temper is worth three Boston lawyers"
      ]
    },
    "npc_nora": {
      "knows": [
        "Six Amherst fellows face Monday payroll cuts",
        "Leaking Bates's note would backfire"
      ],
      "falsely_believes": [
        "Bates might still take Appropriations' bribe anyway"
      ],
      "hides": [
        "Stinging embarrassment for losing her temper at Claire in front of Commissioner Calloway"
      ],
      "must_not_know": [
        "That three statehouses are about to offer open-data consortium grants bridging four more Amherst fellows tomorrow"
      ],
      "nested_tom": [
        "Nora believes Miriam's blank-paragraph idea is the first move Bates won't resent"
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
        "59 votes locked, 1 vote shy of 60",
        "8:00 AM open caucus decides $48M MA LIHEAP, three frozen Audit Board expansions, and Brussels's 7-7 tie"
      ],
      "falsely_believes": [
        "Passing S. Amdt. 412 at 10:00 AM immediately ends K Street's opposition in Massachusetts"
      ],
      "hides": [
        "Quiet awe at how far she has walked since Meridian Civic Labs"
      ],
      "must_not_know": [
        "What exact procedural counter-strike Appropriations leadership prepares for the 10:00 AM Senate floor in Chunk 14"
      ],
      "nested_tom": [
        "Claire believes Miriam's unbought rural Stowe honesty is the finest opening witness they could put before Vote #60"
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
        "Vermeer met Ellen McGrath and Gordon Bates in Hartford offering 0% direct Day-45 late fees"
      ],
      "falsely_believes": [
        "Vermeer might simply be taking a loss leader in CT/NH to lock in national preemption"
      ],
      "hides": [
        "Bone-deep fatigue after back-to-back trains and audits"
      ],
      "must_not_know": [
        "The exact Schedule B-Two actuarial formula until she sees the Hartford draft"
      ],
      "nested_tom": [
        "Rachel believes Nora already smells a hidden accounting shift inside Vermeer's six pages"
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
        "Belgium's Trade Minister explicitly tied Friday's 7-7 Brussels tiebreaker to tomorrow's 10:00 AM Senate cloture",
        "Washington sits at 59 votes"
      ],
      "falsely_believes": [
        "Vermeer has already played his final card in Brussels"
      ],
      "hides": [
        "Quiet granite tension waiting across an ocean on one single American senator"
      ],
      "must_not_know": [
        "What counter-offer Thomas Vermeer is preparing for Belgian industry groups ahead of Friday"
      ],
      "nested_tom": [
        "Hofstetter believes Claire and Miriam understand Europe's 2027 governance charter now rides on their 8:00 AM room"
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
        "S. Amdt. 412 holds 58 confirmed votes (2 short of 60)",
        "K Street froze 2 rural Midwest senators arguing Dorchester is urban-only",
        "Brussels stands 7-7 hinged on Wednesday's Senate floor vote"
      ],
      "falsely_believes": [
        "Verifying Stowe's minus-eighteen rural numbers will flip both Midwest senators cleanly tomorrow afternoon"
      ],
      "hides": [
        "Bone-deep nerves knowing Appropriations leadership can still pull a Rule XXII acceleration trick"
      ],
      "must_not_know": [
        "That Appropriations plans to invoke Rule XXII Cloture Acceleration tomorrow locking the final roll call to 10:00 AM Wednesday"
      ],
      "nested_tom": [
        "Gallagher believes Miriam's Stowe recall just handed Pritchard the exact rural proof K Street never saw coming"
      ]
    },
    "npc_thomas_vermeer": {
      "knows": [
        "Hartford is lost",
        "K Street offered Concord a bilateral Section 914 carve-out this morning",
        "He flies to Brussels Sunday evening to lobby Belgium's Trade Minister directly"
      ],
      "falsely_believes": [
        "Gordon Bates will take Washington's bilateral carve-out rather than join Massachusetts in Providence"
      ],
      "hides": [
        "Cold tactical focus pivoting from New England statehouses to Brussels's 7-7 swing ministry"
      ],
      "must_not_know": [
        "That Miriam is about to let Gordon Bates draft the federalism clause himself in Providence"
      ],
      "nested_tom": [
        "Vermeer believes Claire will try to pressure Concord with Boston data instead of letting Concord own the text"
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
        "S. Amdt. 412 holds 59 locked votes (1 short of 60)",
        "Appropriations invoked Rule XXII locking final roll call at 10:00 AM tomorrow",
        "Senator #60 demanded an 8:00 AM open caucus with Miriam and Claire"
      ],
      "falsely_believes": [
        "Appropriations leadership has no further floor tricks once 10:00 AM starts"
      ],
      "hides": [
        "Fierce adrenaline knowing tomorrow morning defines his Senate legacy"
      ],
      "must_not_know": [
        "What last-minute K Street procedural amendment Appropriations whips may try to dangle at Senator #60 tonight"
      ],
      "nested_tom": [
        "Pritchard believes Miriam Hale's plain rural honesty is far stronger than any staffer talking point at 8:00 AM"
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
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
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
    },
    {
      "chunk_index": 13,
      "beat_range": "161-176",
      "time_span": "2027-02-04T08:10:00Z -> 2027-02-09T22:15:00Z (5d 14h 05m including +10h 05m and +9h 35m HBO fade-to-black skips across Boston, Hartford, Concord, Montpelier, Providence, and Washington D.C.)",
      "summary": "Season 3 Act III (Section 914 Cloture & The Six-Governor Sprint): Returning north on self-paid rail inside his Oct 2028 Bern wall, Konrad watches Thomas Vermeer try to split Connecticut and New Hampshire with a zero-direct-late-fee pilot. Rachel Solis and Dr. Nora Lindholm uncover Schedule B-Two's hidden 11.1% municipal rate-base pass-through; Konrad invokes Elm City Cohort A to plant trg_hartford_parity_audit_clause on Ellen McGrath, colliding live with Claire Hargrove's trg_consortium_sunlight_covenant to reject Adaptive's Hartford pilot. Prof. Gert exposes Section 914 Paragraph 6(c)'s ISO reciprocity penalty in Concord, and trigger-free Miriam hands Gordon Bates the Concord Clause, uniting all six New England governors (expiring Hartford's rule) as Amherst bridges 10 of 12 fellows with 2 deferred to Autumn 2027. Re-igniting Owen Gallagher's trigger and planting trg_senate_floor_jurisdiction_oath on Chairman Pritchard invokes Rule XVI (S. Amdt. 412). Stowe's -18F rural 79.3% ledger flips Senator #59 before Rule XXII locks Wed Feb 10 10:00 AM cloture (59-41, 8:00 AM Vote #60 caucus) with Brussels tied 7-7 ahead of Fri Feb 12."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 171,
      "timestamp": "2027-02-08T10:15:00Z",
      "scene_title": "Rule Sixteen",
      "player_input": "Advancing nineteen hours and fifty-five minutes back south to Washington D.C. at 10:15 AM Monday, February eighth inside the sunlit marble atrium of the Dirksen Senate Office Building with forty-eight hours left before Wednesday cloture, I stand six full feet back beside the public stone rail with my self-paid Amtrak coach stub and intact October 2028 Bern censure slip clearly visible so not one syllable of floor-staff consulting crosses my lips. Watching Owen Gallagher intercept Senator Kenneth Pritchard beside Claire Hargrove, Miriam, Nora, and Rachel with all six governors' seals and Hartford's rejected Schedule B-Two ledger while Pritchard hesitates over burning twenty years of Appropriations comity and his spring broadband bill, I wait until Pritchard glances six feet over recognizing me from Room Two-Fifty-Three's gallery and speak one plain, unpaid scholar's sentence recalling our Season One public-record standard: observing that if a committee chairman lets an unvetted Appropriations rider erase his own sworn Room Two-Fifty-Three record over an eleven-point-four-percent private vendor fee, no witness on Capitol Hill will ever take a Commerce gavel seriously again.",
      "clean_script": "INT. DIRKSEN SENATE OFFICE BUILDING ATRIUM - MORNING\n\nCold February sunlight falls across pale marble columns. Senator Kenneth Pritchard halts beside the elevators gripping his leather folio as Owen Gallagher lays the Six-Governor Parity Certification directly atop Vermeer's sworn Room 253 transcript while Konrad stands six full feet back beside the public balustrade.\n\nSENATOR KENNETH PRITCHARD\nWalk fast, Owen, because Appropriations' Chairman already cornered me in the cloakroom for twenty minutes. Yes, I read all six New England governors' seals, including New Hampshire's Concord Clause, and yes, I am furious Appropriations filled the floor amendment tree without calling my desk. Now hear real Senate math: if I rise on this floor and invoke Rule Sixteen regular-order jurisdiction against my own party's Appropriations chair over a must-pass winter energy omnibus, my rural broadband bill dies in committee until 2029! Give me one reason to light twenty years of Senate comity on fire when we are still five votes short of sixty!\n\nOWEN GALLAGHER\nBecause Section Nine-Fourteen did NOT just roll Massachusetts, Senator; it rolled YOUR sworn gavel! Read Ellen McGrath's Saturday Hartford docket right beside Schedule C-four: after Thomas Vermeer swore under eighteen U.S.C. one-thousand-one in your hearing room that Adaptive priced eleven-point-four percent deferred fees, he drove straight to Connecticut and tried to hide an eleven-point-one-percent surcharge inside general winter base rates without a rate case! Six sovereign governors just broke Appropriations' bypass shield cleanly, and my evidentiary record is live again if you open the floor!\n\nCLAIRE HARGROVE\nAnd six New England university presidents just signed our open-benchmark charter publicly, Senator, even after carrying real fellowship cuts in Amherst. Nobody on State Street or in Concord is asking you to become an activist; we are asking you to let sixty senators see the sworn record your own subcommittee built!\n\nPritchard freezes half a step toward the elevator, glancing six feet across the marble to Konrad's quiet unpaid warning about what happens when an unvetted rider erases a chairman's sworn gavel. Pritchard's jaw sets cleanly into flinty institutional pride.\n\nSENATOR KENNETH PRITCHARD\nStay cleanly behind that public rail, Mr. Lindner, and keep your Swiss order intact, because nobody on K Street is touching my floor brief over a European citation. You are dead right about one thing, though: if I sit in my office letting an unvetted Appropriations rider erase my sworn Room Two-Fifty-Three gavel over an eleven-point-four-percent vendor fee, I might as well hand my subcommittee keys back tomorrow.\nOwen, pull the Parliamentarian right now and get three Western federalism co-sponsors on the line. At five o'clock today I invoke Senate Rule Sixteen regular-order jurisdiction and file bipartisan Floor Amendment Strike S-Amendment Four-Twelve stripping Section Nine-Fourteen clean out of the omnibus! Now go find me FIVE more Senate votes before Wednesday, because fifty-five still loses on the floor!"
    },
    {
      "beat_id": 172,
      "timestamp": "2027-02-08T17:30:00Z",
      "scene_title": "Fifty-Eight and Brussels Bleeding",
      "player_input": "Advancing seven hours and fifteen minutes into rainy Washington dusk at 5:30 PM Monday inside the Capitol Hill public coffeehouse two blocks from Dirksen, I take my familiar window table cleanly two tables away beside my intact October 2028 Bern censure slip and printed monograph preprint while Claire Hargrove, Miriam, Dr. Nora Lindholm, and Dr. Rachel Solis wait for Owen Gallagher straight off the Senate floor after Chairman Pritchard invoked Rule Sixteen and filed S-Amendment Four-Twelve. Listening steadily as Gallagher lays down his exact fifty-eight-vote tally right as Dr. Sabine Hofstetter dials in urgently from Brussels at eleven-thirty PM European time, I watch two synchronized counter-strikes tighten both continents down to a two-vote razor edge.",
      "clean_script": "INT. CAPITOL HILL PUBLIC COFFEEHOUSE - EARLY EVENING\n\nCold rain blurs Capitol lights past steamed glass. Owen Gallagher drops a rain-spotted whip sheet onto the oak table beside Claire Hargrove as Dr. Sabine Hofstetter's crisp voice clicks live from Brussels while Konrad sits cleanly two tables back.\n\nOWEN GALLAGHER\nChairman Pritchard invoked Senate Rule Sixteen at four-fifty-five sharp, cracked Appropriations' filled amendment tree wide open, and put bipartisan Floor Amendment Strike S-Amendment Four-Twelve straight onto the Wednesday calendar. Three Western fiscal conservatives co-sponsored off New Hampshire's Concord Clause! That moved us from fifty-five to FIFTY-EIGHT CONFIRMED VOTES, two votes short of sixty!\nBefore anyone smiles, read the ugly half hitting my phone right now: thirty minutes after Pritchard filed, K Street utility alliances launched an overnight targeted media blitz across two undecided Midwestern rural states! Their exact attack line: 'Boston's seventy-nine-point-five percent urban Dorchester charter works in dense brick apartments, NOT in minus-twenty rural Midwestern winter grids where federal stability buffers save lives!' Both undecided Midwestern senators just froze their commitments cold!\n\nDR. SABINE HOFSTETTER (OVER SPEAKER)\nAdd Brussels's exact midnight count right beside Washington's fifty-eight, everyone, because both oceans just locked onto one single hinge! Your Six-Governor Parity Certification and Amherst's Six-University Charter flipped four European ministries back into my column today, collapsing The Hague's eleven-to-four lead straight into a SEVEN-TO-SEVEN COUNCIL DEADLOCK ahead of Friday, February twelfth!\nThe sole deciding abstention on Friday is Belgium's own Federal Trade Minister, whose office sits forty minutes from Antwerp, AND Thomas Vermeer just landed at Brussels airport two hours ago to brief him in person tomorrow morning! If Washington loses S-Amendment Four-Twelve at fifty-eight votes on Wednesday, Belgium breaks the tie against me on Friday and strips Geneva's binding procurement veto permanently!\n\nNORA\nFifty-eight votes in Washington with K Street claiming open zero-friction exits fail in sub-zero rural grids, and a seven-to-seven tie in Brussels waiting on Wednesday's Senate roll call?! Wait a second, Miriam! Look at what K Street just dared us to prove in two rural Midwestern states!\n\nMIRIAM\nMinus-twenty rural winter grids? They actually forgot where Beat One's seventy-nine-percent baseline came from, Owen! Stowe, Vermont is NOT dense brick Boston apartments; it is rural mountain roads that hit MINUS EIGHTEEN DEGREES FAHRENHEIT during January's cold snap! Call Prof. Gert in Montpelier right now, Rachel: if Vermont's public municipal utility ledger verifies Stowe's January 2027 minus-eighteen retention beside Dorchester's urban seventy-nine-point-five percent, K Street's entire Midwestern rural attack dies before breakfast!\n\nOWEN GALLAGHER\nRural Vermont at minus eighteen degrees paired with urban Dorchester under one open SHA-256 checksum?! Bring me verified rural cold-snap numbers by eight o'clock tomorrow morning, Dr. Solis and Ms. Hale, and Chairman Pritchard will walk them straight onto both Midwestern senators' desks before Tuesday's afternoon whip!"
    },
    {
      "beat_id": 173,
      "timestamp": "2027-02-08T22:15:00Z",
      "scene_title": "Two Votes Short",
      "player_input": "Advancing four hours and forty-five minutes into late rainy Monday night at 10:15 PM inside our warm second-floor Capitol Hill rowhouse guestroom with thirty-six hours left before Wednesday cloture while Rachel Solis and Prof. Gert verify Stowe's January cold-snap municipal files cleanly on their side of my October 2028 Bern rail, I lay Beat Sixteen's creased white index card beside my self-paid Amtrak coach stubs and intact Swiss censure slip under the amber bedside lamp. Telling Miriam softly that watching Owen Gallagher admit her rural Vermont fieldwork was the exact key to sixty Senate votes felt like watching four months of honest craft come home at once, I turn off the hall lamp and draw her warmly into my reach as she sets her closed binder down and steps close.",
      "clean_script": "INT. CAPITOL HILL ROWHOUSE GUESTROOM - NIGHT\n\nRain brushes brick eaves. Amber light warms Beat Sixteen's card beside Konrad's coach stubs and Bern slip as Miriam draws him close by his collar.\n\nMIRIAM\nDid you see Owen Gallagher's face at five-thirty tonight, Konrad? Last Monday he told me Washington would never budge off a rural Vermont dairy co-op, and tonight he is waiting up until dawn for Stowe's minus-eighteen winter ledger to break a fifty-eight-vote Senate wall and a seven-to-seven European council. Four months ago we began across two cups of Montpelier dark roast wondering whether honest choice survives a hard winter.\nNow leave Capitol Hill outside in the rain for nine hours and come straight into the warm lamp with me. Let me slip this dark wool sweater smoothly off your shoulders so my palms can rest warm along your chest.\n\nShe kisses him slowly as his warm hands slide beneath cotton along her waist.\n\nMIRIAM\nMmm... kiss me slow like that again, Konrad, letting your mouth stay warm across mine before tracing smoothly along my jaw and down the quiet curve of my neck. Feel how unhurried my breathing runs beneath your fingertips when not one lobbyist, senator, or European docket has a key to this room? Slide your warm palms slowly along my waist and hip and draw me flush against you.\nYes... trace your lips right below my collarbone again, slow and steady while my fingers tangle softly into the hair at your nape. Ease the soft cotton cleanly off my shoulder and pull me down beside you onto the warm wool quilt.\n\nWool folds over the chair in amber lamplight beside rainy Capitol glass.\n\nMIRIAM\nStay right here close over me, warm palms resting steady down my spine while your lips return soft and deep to mine without hurrying one breath of the dark. Feel how effortless it is to belong completely to a room where neither of us is keeping score or hiding an exit? Tomorrow morning Arthur sends Stowe's minus-eighteen ledger and we walk back into Dirksen for the final cloture count. Tonight belongs strictly to the warmth between us, Konrad. Hold me close against you, kiss me slowly, and let Tuesday find us right here."
    },
    {
      "beat_id": 174,
      "timestamp": "2027-02-09T07:50:00Z",
      "scene_title": "The Rural Cold-Snap Ledger",
      "player_input": "Cutting cleanly across a nine-hour-and-thirty-five-minute overnight fade-to-black into frost-sharp Tuesday morning at 7:50 AM, February ninth inside our sunlit Capitol Hill rowhouse kitchen, I press hot Briggs dark Sumatran coffee from our Montpelier bag and lay Beat Sixteen's creased white index card beside my intact October 2028 Bern censure slip while Miriam steps down in her warm wool cardigan and Claire Hargrove, Dr. Rachel Solis, and Dr. Nora Lindholm spread two freshly verified parity sheets across the kitchen oak. Keeping my hands strictly off their Massachusetts Audit Board printouts to honor Bern's compliance wall, I tap speakerphone as Prof. Gert calls live from Montpelier's public archive with Stowe's certified January 2027 cold-snap municipal return.",
      "clean_script": "FADE TO BLACK.\n\nINT. CAPITOL HILL ROWHOUSE KITCHEN - MORNING\n\nIcy February sun hits red brick yards. Steam rises from dark Sumatran mugs beside Beat Sixteen's white index card and two freshly stamped rural-urban parity charts as Prof. Gert's dry Vermont voice rings out live over speakerphone.\n\nPROF. GERT (OVER SPEAKER)\nGood morning, Washington, and drink Beat One's dark Sumatran hot because Montpelier's public clerk just notarized the cleanest rural utility filing in New England! During January's minus-eighteen-degree Fahrenheit cold snap across Stowe's rural electric and heating co-op, Miriam Hale's plain-language zero-friction bilingual exit protocol held SEVENTY-NINE-POINT-THREE PERCENT unforced winter retention! Zero frozen rural lines, zero surprise February surcharges, zero hidden pass-throughs, and zero deferred fee buckets!\n\nRACHEL SOLIS\nLook at those two curves printed side by side under one single open SHA-256 verification hash, Claire, live on our Massachusetts public portal five minutes ago: dense urban Dorchester at seventy-nine-point-five percent, and minus-eighteen rural Stowe, Vermont at seventy-nine-point-three percent! Two-tenths of a percentage point across completely different winter geographies, zero proprietary friction, zero eleven-point-four-percent vendor rake!\n\nNORA\nWait until K Street's two rural Midwestern senators read page two right beneath the hash: not only did Stowe hold seventy-nine-point-three percent at minus eighteen degrees without a single federal stability buffer, rural billing arrears dropped four full points BELOW the three-year private-vendor average because families trusted plain paper instead of dodging surprise bills! Your June fieldwork just killed K Street's entire overnight ad buy before eight o'clock, Miriam.\n\nCLAIRE HARGROVE\nOwen Gallagher just texted from Dirksen: Chairman Kenneth Pritchard already printed twenty copies of Rachel's rural-urban parity sheet and walked straight into back-to-back closed sessions with BOTH undecided Midwestern senators ahead of today's three-forty PM floor whip! One warning from Owen before we grab our coats: Appropriations leadership is furious that Pritchard broke their amendment tree yesterday, and rumors are flying around the cloakroom about a Rule Twenty-Two procedural squeeze this afternoon.\n\nMIRIAM\nThank you, Arthur, and tell Ruth our Stowe winter co-op neighbors just answered Washington's lobbyists at minus eighteen degrees without selling one sentence of their consent. Keep your October 2028 Bern slip right in your coat pocket beside your coach stubs, Konrad; three-forty PM in Dirksen's marble corridor, we see whether rural Vermont just flipped sixty Senate votes."
    },
    {
      "beat_id": 175,
      "timestamp": "2027-02-09T15:40:00Z",
      "scene_title": "The Cloture Count",
      "player_input": "Advancing seven hours and fifty minutes to 3:40 PM Tuesday inside the echoing white marble corridor outside Dirksen Senate Room 253 as bells chime for late afternoon floor business, I stand six full feet back beside the marble pillar with my intact October 2028 Bern censure slip and self-paid Amtrak stubs visibly tucked inside my coat so zero Senate floor consulting crosses my rail. Watching Senator Kenneth Pritchard stride straight off the Capitol subway beside Owen Gallagher toward Claire Hargrove, Miriam, Dr. Nora Lindholm, and Dr. Rachel Solis while Dr. Sabine Hofstetter holds live on Claire's speakerphone from Brussels, I watch all four transatlantic rules collide onto a fifty-nine-vote knife edge.",
      "clean_script": "INT. DIRKSEN SENATE MARBLE CORRIDOR - AFTERNOON\n\nFloor quorum bells echo across white marble. Senator Kenneth Pritchard strides off the subway corridor beside Owen Gallagher holding a crisp red-stamped Senate Rule XXII floor order as Claire Hargrove holds Dr. Sabine Hofstetter live on speaker while Konrad stands six full feet back beside the marble column.\n\nSENATOR KENNETH PRITCHARD\nHere is the exact Senate floor count at three-forty PM, Claire, Dr. Solis, and Ms. Hale. Your minus-eighteen rural Stowe ledger just broke K Street's Midwestern ad buy cleanly in half: Iowa's senior senator flipped live off my sheet twenty minutes ago! S-Amendment Four-Twelve now holds FIFTY-NINE LOCKED BIPARTISAN VOTES, ONE SINGLE VOTE SHORT OF SIXTY!\nAnd here is how hard Appropriations just hit back: ten minutes ago leadership invoked Senate Rule Twenty-Two Cloture Acceleration, compressing our entire floor amendment vote onto TOMORROW MORNING, WEDNESDAY, FEBRUARY TENTH AT TEN-ZERO-ZERO AM SHARP! Fifty-nine votes loses cleanly at ten-oh-five, locks Section Nine-Fourteen into federal law with zero second chance, and triggers Massachusetts's forty-eight-million-dollar LIHEAP freeze by lunch!\n\nOWEN GALLAGHER\nEvery single sworn Room Two-Fifty-Three exhibit, Antwerp's court docket, Hartford's rejected Schedule B-Two, and Stowe's minus-eighteen parity sheet goes straight onto the Senate floor record at nine-thirty AM tomorrow! Now hear who holds Vote Number Sixty: a senior Midwestern Appropriations member who refused to commit behind closed doors! She just agreed to ONE open bipartisan caucus briefing at EIGHT-ZERO-ZERO AM sharp tomorrow morning, two hours before cloture, demanding to question Ms. Hale on rural Stowe AND Ms. Hargrove on Dorchester's seventy-nine-point-five percent open audit face-to-face!\n\nCLAIRE HARGROVE\nEight o'clock sharp tomorrow morning, Owen, with every unredacted Dorchester and Hartford ledger laid open on oak and zero hidden footnotes. And tell Beacon Hill Massachusetts's Audit Board is NOT blinking at fifty-nine votes!\n\nDR. SABINE HOFSTETTER (OVER SPEAKER)\nThen hear Brussels's final word at nine-forty PM European time right onto that exact clock, everyone! Thomas Vermeer just spent three hours inside Belgium's Federal Trade Ministry pitching Brussels to strip my 2027 Inquiry's binding procurement veto on Friday, February twelfth. Twenty minutes ago Belgium's Trade Minister told my diplomatic aide straight across the desk: our EU Council stays deadlocked SEVEN TO SEVEN! If Washington strips Section Nine-Fourteen at ten AM tomorrow, Belgium breaks the tie in favor of open governance on Friday. If Washington loses at fifty-nine votes, Belgium strips my binding veto permanently!\n\nMIRIAM\nFifty-nine locked bipartisan votes, one undecided Midwestern senator waiting at eight AM sharp tomorrow, a ten AM cloture gavel deciding forty-eight million dollars in Massachusetts heat, and a seven-to-seven Brussels council hanging on that single vote. Eighteen hours left, everyone. Let us go back to the rowhouse and get every single page ready in plain daylight."
    },
    {
      "beat_id": 176,
      "timestamp": "2027-02-09T22:15:00Z",
      "scene_title": "Fifty-Nine Votes and Forty-Eight Hours",
      "player_input": "Advancing six hours and thirty-five minutes into icy Tuesday night at 10:15 PM inside our lamp-lit Capitol Hill rowhouse parlor eleven hours and forty-five minutes before Wednesday's ten-zero-zero AM Senate Rule Twenty-Two cloture gavel, I lay Beat Sixteen's creased white index card squarely beside my intact October 2028 Bern censure slip, my stack of self-paid Amtrak coach stubs, the Six-Governor Parity Certification, Amherst's Six-University Open-Benchmark Charter, and Stowe's minus-eighteen rural cold-snap sheet while Claire Hargrove, Dr. Rachel Solis, Dr. Nora Lindholm, and wholly unconditioned Miriam gather around the parlor speakerphone. Keeping my hands completely clean behind Bern's compliance wall as Owen Gallagher checks in from Capitol Hill, Dr. Sabine Hofstetter dials from pre-dawn Brussels, and Prof. Gert checks in beside off-duty Burlington clerk Tobias from Vermont snow, I meet Miriam's steady gaze across the oak table on the eve of Season Three's finale.",
      "clean_script": "INT. CAPITOL HILL ROWHOUSE PARLOR - NIGHT\n\nFrost rims tall brick-framed windows. On parlor oak rest Beat Sixteen's creased white index card, Konrad's intact October 2028 Bern censure slip, self-paid Amtrak coach stubs, the Six-Governor Parity Certification, Amherst's Six-University Charter, and Stowe's minus-eighteen ledger beside the glowing conference speaker.\n\nOWEN GALLAGHER (OVER SPEAKER)\nTen-fifteen PM final Hill check, everyone: fifty-nine bipartisan votes remain rock-solid after K Street's evening blitz, Chairman Pritchard's floor speech entering Schedule C-four and Antwerp's ledger is locked for nine-thirty sharp, and Senator Number Sixty confirmed our eight-zero-zero AM open caucus room in Dirksen! Ten hours until caucus, eleven hours and forty-five minutes until the ten AM Rule Twenty-Two cloture gavel drops with zero second window. Sleep four clean hours, Ms. Hale and Ms. Hargrove; tomorrow morning is the whole winter.\n\nDR. SABINE HOFSTETTER (OVER SPEAKER)\nFour-fifteen AM in Brussels, Washington, and my lights stay on beside Antwerp's wax-stamped original. Belgium's Federal Trade Minister just reconfirmed our seven-to-seven council deadlock: sixty hours from right now, Friday morning in Brussels, Belgium votes to preserve Geneva's binding 2027 procurement veto IF S-Amendment Four-Twelve clears sixty votes at ten AM tomorrow. Lose by one single vote, and The Hague strips my charter permanently. Win your single morning room cleanly.\n\nPROF. GERT (OVER SPEAKER)\nMontpelier checking in beside Tobias off the Burlington clock before midnight: Ruth left fresh Stowe maple bread on your Vermont porch for whenever you ride north, Carolyne Ostrowski says Amherst's ten bridged fellows and two deferred Autumn 2027 students stand proud behind your charter, and Tobias kept Judge Morales's clerk firewall spotless all week. Not one borrowed cent, not one pension begged back, not one Bern rail crossed.\n\nCLAIRE HARGROVE\nFifty-nine locked votes, forty-eight million dollars in Massachusetts winter heat, three frozen Audit Board expansions waiting on one gavel, and Europe's 2027 governance standard tied seven to seven across an ocean. Rachel and Nora verified every decimal down to zero-point-zero-zero-one. Eight o'clock sharp tomorrow morning, everyone.\n\nThe speaker clicks dark. Rain freezes quiet along the sill. Miriam rests her warm fingers cleanly beside Beat Sixteen's creased white index card and Konrad's intact October 2028 Bern slip, meeting his eyes levelly in the warm lamp glow.\n\nMIRIAM\nLook at every real scar sitting face-up on this oak table, Konrad: twenty honest months still left on Bern, self-paid coach stubs, Arthur's forfeited pension, two real Amherst fellows deferred to autumn, fifty-nine votes locked, one undecided senator at eight AM, and sixty hours to Brussels. Not one shortcut anywhere on the board, and not one string ever tied to my wrist. Let us get four honest hours of sleep. Tomorrow morning at ten o'clock, both continents count to sixty."
    }
  ]
}
```

---

## 3. Season 3 Act III Settled Ledger & Season 3 Finale Launchpad (Entering Beat 177)

- **Cumulative Status:** **176 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-02-09T22:15:00Z`, 117 days across **Season 1 [Beats 1-64]** + **Season 2 [Beats 65-128]** + **Season 3 Act I [Beats 129-144]** + **Season 3 Act II [Beats 145-160]** + **Season 3 Act III [Beats 161-176]**).
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon):**
  1. **Konrad Lindner (`pc_konrad`):** October 2028 Swiss federal censure intact (~20 months remaining); permanent Alder Ridge campus ban & `obj_konrad_appeal_waiver` respected completely (self-paid Amtrak/commuter coach stubs; outside State Street glass door; behind Providence gallery rail; six feet back in Dirksen Atrium & Corridor; zero consulting fees).
  2. **Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)**. Designed the Concord blank-paragraph strategy (Beat 168), recalled Stowe's -18F rural ledger (Beat 172), and walks into tomorrow's 8:00 AM open caucus opposite Senator #60 completely unconditioned.
  3. **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement **permanently forfeited**; caught Section 914 Paragraph 6(c) ISO reciprocity (Beat 165) and certified Stowe's -18F January 2027 rural heating ledger (Beat 174) from Montpelier's zero-dollar public archive.
  4. **Tobias Marsh (`npc_tobias`, age 26):** Burlington Vermont appellate clerkship neutrality firewall under Judge Morales spotless (off-clock soup delivery only, zero legal advice).
  5. **Amherst 12-Fellowship Real Fiscal Scars:** Provost Carolyne Ostrowski (56) and President Richard Halstead (62) cut faculty reserves to bridge 6 fellows (Beat 161), published the Six-University Open-Benchmark Public Charter securing state open-data grants for 4 more (Beat 170), while **2 real doctoral fellows remain genuinely deferred to Autumn 2027** on partial bridge stipends (no magic windfalls!).
  6. **Massachusetts Freeze & $48M LIHEAP:** Dorchester's 79.5% charter runs cleanly; Worcester, Springfield, and Lowell Audit Board expansions remain frozen by Beacon Hill until Section 914 is physically stripped at 10:00 AM Wednesday.
- **Four Active Triggers Entering Season 3 Finale (ZERO on Miriam!):**
  1. `trg_consortium_sunlight_covenant` (`active`, `npc_claire_hargrove`) — Backing tomorrow's 8:00 AM open caucus with unredacted Dorchester and Hartford ledgers.
  2. `trg_geneva_open_benchmark_rule` (`active`, `npc_sabine_hofstetter`) — Tied 7-7 in Brussels awaiting Washington's 10:00 AM roll call to swing Belgium's Trade Minister Friday Feb 12.
  3. `trg_senate_preemption_record_test` (`active`, `npc_owen_gallagher`) — Re-ignited out of subcommittee suppression onto the U.S. Senate floor for 9:30 AM exhibits and 10:00 AM cloture.
  4. `trg_senate_floor_jurisdiction_oath` (`active`, `npc_kenneth_pritchard`) — Invoked Senate Rule XVI filing bipartisan S. Amdt. 412 at real cost to Pritchard's spring broadband bill; locked at 59 votes facing Rule XXII Cloture Acceleration.
  *(Expired cleanly in Chunk 13: `trg_hartford_parity_audit_clause` on `npc_ellen_mcgrath` upon Connecticut signing the Six-Governor Parity Certification in Beat 170.)*
- **Converging Season 3 Finale Clocks (Chunk 14, Beats 177-192):**
  1. **Wed Feb 10, 8:00 AM EST (10h):** Open bipartisan caucus where undecided Midwestern **Senator #60** questions Miriam Hale (Stowe -18F 79.3% rural baseline) and Claire Hargrove (Dorchester 79.5% urban audit) face-to-face.
  2. **Wed Feb 10, 10:00 AM EST (11h 45m):** Final **Rule XXII Senate Floor Cloture Roll Call on S. Amdt. 412** (59 locked votes — 60 strips Section 914, saves $48M MA LIHEAP, and unfreezes three MA Audit Board expansions; 59 loses permanently!).
  3. **Fri Feb 12, Brussels Ministerial Council (60h):** **7-7 EU Council Deadlock** where Belgium's Federal Trade Minister explicitly tied his Friday tie-breaking vote (preserving vs. stripping Dr. Sabine Hofstetter's binding 2027 procurement veto) to Wednesday's 10:00 AM Washington roll call while Thomas Vermeer lobbies Brussels in person.
