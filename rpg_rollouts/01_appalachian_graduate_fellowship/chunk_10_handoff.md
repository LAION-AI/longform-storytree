# Subagent Rollout Handoff Pack — Chunk 10

- **Scenario:** `appalachian_graduate_fellowship` — *The Alder Ridge Seminar*
- **Beat Window:** Beat `113` → Beat `128` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-12-04T07:30:00Z` (Friday, Dec 04, 2026 — 07:30 AM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_10_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `11`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 112)

```json
{
  "scenario_id": "appalachian_graduate_fellowship",
  "next_beat_id": 113,
  "current_clock_iso": "2026-12-04T07:30:00Z",
  "current_day_label": "Friday, Dec 04, 2026 — 07:30 AM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_bern_restitution_ledger",
      "name": "The Ninety-Day Restitution Ledger",
      "status": "active",
      "targets": [
        "npc_helene_keller"
      ],
      "alert": "TIMER_TICKING (14.83h / 2160.0h)",
      "condition": "Whenever commercial partners or European trustees pressure Dr. Helene Keller to settle Bern's 90-day restitution audit quietly behind sealed non-disclosure clauses, her newly forged public-accountability oath compels her to release primary 2021-2024 anti-coercion datasets and American export licensing trails into open international peer review.",
      "exceptions": [
        "Suspended if Bern federal prosecutor Dr. Lukas Meier issues a formal grand-jury seal barring public disclosure during active criminal indictment",
        "Does not permit Basel to sponsor, fund, or employ Konrad Lindner before his two-year Swiss censure expires in October 2028"
      ],
      "hard_invariants": [
        "Dr. Keller honors Konrad's two-year Bern censure strictly with zero financial workarounds",
        "Cannot be dissolved until Bern's 90-day restitution audit closes publicly on the open record"
      ],
      "intensity_driver": "live_collision_unlocking_basel_incoming_beat_18_archive_outside_zurich_article_80_seal"
    },
    {
      "trigger_id": "trg_belmont_attribution_snare",
      "name": "The Belmont Attribution Snare",
      "status": "suppressed",
      "targets": [
        "npc_david_chen"
      ],
      "alert": "ACTIVE_MONITOR",
      "condition": "Whenever Dr. David Chen attempts to defend his April 14 commit before an academic committee or DPU examiner by claiming k = 0.142 was merely a harmless winter-weather spline adapted from Konrad's 2024 baseline pages 1-6 rather than Martin Lindqvist's Page 17 confirmation-friction exponent, his pride as a senior New Haven econometrician compels him to place his own April 14 mathematical derivation onto the open stenographic record, exposing the asymmetric step-three opt-out discontinuity that weather noise cannot produce.",
      "exceptions": [
        "Suspended if Dr. David Chen formally invokes Fifth Amendment criminal silence under federal defense counsel advice during Bern mutual-legal-assistance or criminal proffer proceedings",
        "Does not apply to Dr. Chen's legitimate non-Meridian econometric publications or doctoral advising records predating 2025"
      ],
      "hard_invariants": [
        "Dr. Chen retains full ruthless academic and legal agency to pressure New Haven committees, cross-examine rivals, and litigate vigorously without ever collapsing into cartoon confession",
        "Cannot be dissolved until Dr. Chen either puts his full April 14 mathematical derivation on the open public record or formally retracts his weather-spline defense"
      ],
      "intensity_driver": "legally_suppressed_by_exception_1_fifth_amendment_criminal_silence_during_bern_proffer"
    },
    {
      "trigger_id": "trg_bern_primary_ledger_oath",
      "name": "The Zurich-Basel Primary Provenance Standard",
      "status": "suppressed",
      "targets": [
        "npc_annika_vogel"
      ],
      "alert": "ACTIVE_MONITOR",
      "condition": "Whenever Swiss Deputy Prosecutor Dr. Annika Vogel relies on a derivative American criminal proffer (such as David Chen's testimony) or a selective Zurich defense exhibit to expand Konrad Lindner's two-year Bern censure into a permanent European research bar, her austere Swiss federal prosecutorial rigor compels her to authenticate the contested 2024 passage against the complete, chronologically hashed Zurich-Basel primary server archive rather than accepting cropped defense excerpts or plea-bargained American paraphrases.",
      "exceptions": [
        "Suspended if an active Swiss federal court seals a specific diplomatic annex under Article 80 international mutual-legal-assistance confidentiality pending arrest warrants",
        "Does not reduce, waive, or shorten Konrad Lindner's already final October 2028 two-year Swiss censure or allow Basel to employ or fund him prior to expiration"
      ],
      "hard_invariants": [
        "Dr. Annika Vogel retains full unsparing Swiss prosecutorial autonomy to interrogate Konrad relentlessly on his 2024 Pages 1-6 and enforce every censure rail with zero sentimentality",
        "Cannot be dissolved until Bern's Consulate Censure-Review Panel enters a formal written provenance ruling on Konrad's 2024 Pages 1-6 and the September 2024 Zurich archive mail log"
      ],
      "intensity_driver": "legally_suppressed_by_exception_1_swiss_article_80_diplomatic_seal_on_zurich_server_pending_deputy_arrest"
    }
  ],
  "entities_folded_state": {
    "pc_konrad": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "cambridge_guesthouse",
        "emotional": "deeply_present_unarmored_warmth -> austere_luminous_finale_readiness",
        "cover_intact": true,
        "knowledge_gained": "zurich_pouch_flight_lx_052_delayed_40_min_to_1010am_logan_while_halvorsen_sued_claire_and_rachel_and_vogel_opens_11am"
      }
    },
    "npc_miriam": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "cambridge_guesthouse",
        "age": 25,
        "role": "anthropology_phd_fellow",
        "emotional": "razor_calm_protective_steel -> deep_unhurried_chosen_desire",
        "trust_in_konrad": "wholly_free_mutual_adult_belonging_with_zero_active_triggers",
        "cognitive_beliefs": "confirms_attraction_is_authentic_chosen_meaning_not_engineered_appetite",
        "knowledge_gained": "elliot_marcus_subpoenaed_her_as_hostile_rebuttal_witness_for_friday_11am_consulate_session",
        "physiological": "warm_flushed_calm_and_close_breath_under_amber_lamplight",
        "clothing_appearance": "konrads_dark_wool_sweater_with_rolled_sleeves_over_field_slacks"
      }
    },
    "npc_nora": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "boston_dpu_corridor",
        "age": 24,
        "role": "economics_fellow_rival",
        "emotional": "cool_quiet_triumph -> luminous_unburdened_sovereignty",
        "secret_interest": "behavioral_persuasion",
        "cognitive_beliefs": "commits_to_auditing_hidden_cost_of_lindqvist_econometrica_offer",
        "psychological_defense": "dropped_performative_wager_bravado",
        "knowledge_gained": "gert_and_hollis_secured_rule_9_external_doctoral_accreditation_path_upon_publishing_unredacted_audit",
        "social_relational": "doctoral_committee_formally_reconstituted_under_rule_9_via_gert_hollis_amherst_and_basel_panel"
      }
    },
    "npc_tobias": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "montpelier_reading_room",
        "age": 26,
        "role": "law_fellow_confidant",
        "emotional": "brisk_steadiness -> razor_sharp_season_one_recognition",
        "cognitive_beliefs": "notices_unusual_intimacy_and_tension_between_miriam_and_konrad",
        "knowledge_gained": "exhibit_zurich_nine_carries_14_11_cet_stamp_echoing_beat_35_zurich_relay_offset",
        "social_relational": "offered_burlington_appellate_clerkship_starting_after_boston_audit"
      }
    },
    "npc_prof_gert": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "montpelier_reading_room",
        "age": 54,
        "role": "ethics_board_chair_antagonist",
        "emotional": "brisk_shrewd_triumph -> dry_unyielding_civic_vigilance",
        "social_relational": "serving_as_honorary_senior_fellow_with_caldwell_off_audit_committee_and_penn_gone",
        "knowledge_gained": "secured_inter_university_rule_9_reconstitution_path_for_nora_and_flagged_claire_dawn_account_freeze"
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
        "location": "basel_foundation_study_over_speakerphone",
        "age": 58,
        "role": "basel_foundation_director_trustee",
        "emotional": "austere_bound_frustration -> austere_vindicated_command",
        "psychological_defense": "forced_to_distinguish_basel_craft_from_zurich_coercion",
        "knowledge_gained": "bern_seal_lifted_december_1_releasing_nov_14_2025_420k_halvorsen_zurich_wire",
        "social_relational": "legally_barred_from_sponsoring_konrad_for_two_years_despite_basels_survival"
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
        "lighting": "bright_snow_dusted_saturday_dawn_across_pine_table",
        "atmosphere": "lucid_morning_after_clarity_meeting_a_new_boston_provocation",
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
        "spatial_location": "route12_cabin_pine_table_beside_index_card",
        "functional_or_digital_state": "page_one_titled_on_social_gravity_and_unrigged_choice_beginning_unaffiliated_scholarship"
      }
    },
    "loc_montpelier_reading_room": {
      "entity_type": "location",
      "state": {
        "lighting": "crisp_wednesday_afternoon_sun_across_bound_dpu_packets",
        "atmosphere": "electrified_lawful_convergence_ahead_of_thursday_boston_hearing",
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
        "location": "cambridge_guesthouse",
        "age": 41,
        "role": "meridian_civic_labs_managing_partner_and_general_counsel",
        "emotional": "luminous_austere_pride -> cool_combative_finale_command",
        "knowledge_gained": "halvorsen_formally_filed_retaliatory_defamation_countersuit_naming_her_and_rachel_for_10am",
        "cognitive_beliefs": "accepts_72h_lineage_duel_while_first_doubting_david_chen_april_scrub_memo",
        "social_relational": "served_halvorsen_2m_clawback_suit_joining_48h_open_dorchester_heating_charter_sprint"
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
        "location": "boston_dpu_hearing_room",
        "age": 47,
        "role": "new_haven_econometrics_professor_and_meridian_advisory_chair",
        "emotional": "icy_formidable_academic_precision -> exposed_stung_dread",
        "knowledge_gained": "rachel_solis_just_proved_his_live_board_equation_only_triggers_on_step_three_manual_opt_out",
        "social_relational": "mobilized_new_haven_graduate_committee_replication_hold_against_nora"
      }
    },
    "npc_rachel_solis": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "bpl_civic_annex",
        "age": 34,
        "role": "meridian_civic_labs_senior_quantitative_auditor",
        "emotional": "bright_clear_pride -> raw_exhausted_midnight_frustration",
        "knowledge_gained": "boston_legacy_csv_pipe_collides_on_dorchester_triple_decker_shared_street_meters_dropping_receipts_to_61_percent",
        "social_relational": "formally_reconciled_q3_checksum_against_basel_open_dataset_on_dpu_record"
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
        "location": "alvarez_cambridge_office",
        "age": 44,
        "role": "cambridge_chapter_149_whistleblower_counsel",
        "emotional": "crisp_unflappable_trial_command -> razor_pleased_litigation_focus",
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
        "location": "alvarez_cambridge_office",
        "age": 51,
        "role": "massachusetts_public_utility_litigator",
        "emotional": "calm_methodical_regulatory_precision",
        "knowledge_gained": "reviewed_konrad_dpu_subpoena_and_swiss_unpaid_factual_witness_rules"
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
        "location": "boston_dpu_corridor",
        "age": 55,
        "role": "meridian_civic_labs_cfo_and_co_founder",
        "emotional": "smooth_ruthless_private_equity_containment",
        "knowledge_gained": "hargrove_refused_to_exclude_78_6_sandbox_and_chen_just_entered_fifth_amendment_federal_proffer"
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
        "functional_or_digital_state": "ex_parte_prejudgment_attachment_freezing_claire_hargrove_personal_checking_under_halvorsen_2m_clawback"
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
        "lighting": "stark_cold_fluorescent_and_blue_december_dusk_over_birch_table",
        "atmosphere": "austere_swiss_federal_censure_review_under_lifetime_bar_threat",
        "access_security": "accredited_swiss_consular_inquiry_room_cambridge"
      }
    },
    "npc_annika_vogel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "swiss_consulate_cambridge",
        "age": 46,
        "role": "bern_senior_deputy_federal_prosecutor",
        "emotional": "austere_unsparing_prosecutorial_stillness -> cold_impressed_prosecutorial_rigor",
        "knowledge_gained": "exhibit_zurich_nine_originates_from_same_zurich_relay_caught_in_october_eleven_minute_tampering"
      }
    },
    "obj_vogel_provenance_order": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_annika_vogel_stamped_42_hour_consular_provenance_order",
        "spatial_location": "swiss_consulate_cambridge_birch_table",
        "functional_or_digital_state": "grants_42_hours_until_friday_dec_4_noon_for_cryptographically_authenticated_brunner_primary_september_18_archive"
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
        "ownership_possession": "npc_helene_keller_and_npc_heinrich_brunner_basel_incoming_vault",
        "spatial_location": "basel_foundation_notarized_courier_dispatch",
        "functional_or_digital_state": "uncropped_three_paragraph_sep_18_2024_email_proving_konrad_quoted_lindqvist_rejected_pause_and_flagged_11_min_relay_drift"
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
        "functional_or_digital_state": "retaliatory_defamation_countersuit_naming_claire_hargrove_and_rachel_solis_heard_10am_friday"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_miriam": {
      "knows": [
        "She takes the Swiss Consulate rebuttal chair at 11:00 AM under Elliot Marcus's hostile subpoena while Tobias sprints Brunner's snow-delayed pouch from Logan",
        "Konrad holds Beat 16's creased card and his October 21 censure order with zero remaining illusions or hidden levers"
      ],
      "falsely_believes": [
        "Elliot Marcus will only question her on Beat 1-2's Montpelier coffee and journal pages"
      ],
      "hides": [
        "Radiant unshakeable love and calm courage stepping onto the threshold of Season 2's Finale beside Konrad"
      ],
      "must_not_know": [
        "What exact surprise rebuttal question David Chen whispered to Elliot Marcus overnight for Chunk 10"
      ],
      "nested_tom": [
        "Miriam believes Konrad's complete unshielded candor will outlast every corporate and academic maneuver left on the board today"
      ]
    },
    "npc_prof_gert": {
      "knows": [
        "Rule 9 inter-university graduate reciprocity preserves Nora's five doctoral years if three external economists certify her published unredacted audit",
        "Halvorsen's dawn ex-parte attachment omitted Bern's criminal fraud indictment from its sworn Suffolk affidavit"
      ],
      "falsely_believes": [
        "Claire has already seen the bank alert on her phone"
      ],
      "hides": [
        "Warm quiet pride watching Miriam and Konrad build something far bigger than Alder Ridge"
      ],
      "must_not_know": [
        "That legacy Boston CSV billing pipes contain a triple-decker sub-meter bug waiting to explode tonight"
      ],
      "nested_tom": [
        "Gert believes Sarah Alvarez will turn Halvorsen's material omission into a devastating Massachusetts sanctions counter-motion"
      ]
    },
    "npc_nora": {
      "knows": [
        "Her full unredacted public-interest replication audit is published live and her external doctoral committee is formally reconstituted under Rule 9",
        "Bern's Zurich arrest warrant just triggered an Article 80 diplomatic seal freezing Zurich's outgoing 2024 mail server"
      ],
      "falsely_believes": [
        "Basel's incoming copy can simply be emailed over to Dr. Vogel once Dr. Keller unlocks the box this afternoon"
      ],
      "hides": [
        "Overwhelming quiet joy at saving her five-year doctorate immediately pivoting into fierce loyalty for Konrad"
      ],
      "must_not_know": [
        "That Dr. Vogel requires Dr. Heinrich Brunner's physically notarized Basel courier attestation to pierce an Article 80 seal"
      ],
      "nested_tom": [
        "Nora believes Dr. Helene Keller will fight to the millimeter inside Swiss law to pull Beat 18's incoming mirror today"
      ]
    },
    "npc_tobias": {
      "knows": [
        "Zurich diplomatic Flight LX-052 carrying Dr. Brunner's notarized Basel hash is snow-delayed 40 minutes to 10:10 AM at Logan",
        "Halvorsen filed his retaliatory defamation countersuit overnight naming Claire and Rachel for 10:00 AM Suffolk"
      ],
      "falsely_believes": [
        "Once Flight LX-052 lands at 10:10 AM, Logan diplomatic customs clearance will take under fifteen minutes"
      ],
      "hides": [
        "Fierce quiet adrenaline thrilled to run the decisive Boston customs sprint for Konrad"
      ],
      "must_not_know": [
        "What last-minute customs or traffic obstacle awaits between Logan Terminal E and Kendall Square in Chunk 10"
      ],
      "nested_tom": [
        "Tobias believes Miriam will hold Dr. Vogel's courtroom steady long enough for him to burst through the Consulate doors before noon"
      ]
    },
    "npc_helene_keller": {
      "knows": [
        "Basel's incoming Beat 18 vault holds the uncropped three-paragraph September 18, 2024 original received at 14:00 CET (11 minutes ahead of Zurich's 14:11 stamp)",
        "She and Dr. Brunner notarized the primary hash and placed it on tonight's overnight Zurich-to-Boston diplomatic courier flight clearing Logan customs by 9:30 AM Friday"
      ],
      "falsely_believes": [
        "Once Brunner's notarized pouch reaches Vogel by 11:00 AM Friday, the Consulate session will be purely documentary"
      ],
      "hides": [
        "Austere fierce satisfaction watching Martin Lindqvist's eleven-minute clock trick finally boomerang cleanly from Basel's own incoming ledger"
      ],
      "must_not_know": [
        "That Boston winter squalls overnight may tighten Logan customs clearance right up against 11:00 AM in Chunk 10"
      ],
      "nested_tom": [
        "Keller believes Dr. Annika Vogel will respect Dr. Heinrich Brunner's notarized primary hash instantly once it pierces Exception #1"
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
        "Halvorsen filed an overnight retaliatory defamation countersuit naming both her and Rachel Solis ahead of 10:00 AM Suffolk",
        "Dorchester's 60,000 homes stayed warm all night at 79.4% cleanly"
      ],
      "falsely_believes": [
        "Halvorsen himself will not appear physically in Boston before federal arraignment"
      ],
      "hides": [
        "Pure electric combative clarity thrilled to crush a retaliatory countersuit under Massachusetts anti-SLAPP law beside Sarah Alvarez"
      ],
      "must_not_know": [
        "What unexpected settlement or federal plea news awaits in Suffolk Superior Court at 10:00 AM in Chunk 10"
      ],
      "nested_tom": [
        "Claire believes Rachel Solis finally knows nobody in this city is ever throwing her under a bus again"
      ]
    },
    "npc_david_chen": {
      "knows": [
        "His own whiteboard subscript I-sub-three just proved asymmetric opt-out friction on the Massachusetts stenographic record",
        "Claire Hargrove waived redirect and publicly washed her hands of him"
      ],
      "falsely_believes": [
        "Pressuring Nora's New Haven defense docket will still give him leverage inside Belmont's faculty board"
      ],
      "hides": [
        "Ice-cold panic realizing he needs a Boston federal criminal defense attorney tonight before Bern unseals on December 1"
      ],
      "must_not_know": [
        "That Judge Callahan is about to lift the Suffolk protective order in four days, revealing Meridian's February 2026 Cohort A friction predating April 14"
      ],
      "nested_tom": [
        "Chen believes Konrad engineered that exact whiteboard trap without speaking a single syllable in the room"
      ]
    },
    "npc_rachel_solis": {
      "knows": [
        "Boston's 2009 CSV street-address key caused Dorchester triple-decker collisions cratering receipts to 61%",
        "Pairing column nine's eight-digit meter serial with floor unit code eliminates duplicate-key drops cleanly"
      ],
      "falsely_believes": [
        "Once she clears tomorrow's 9:00 AM test, Grant Halvorsen's legal retaliation against her is finally over"
      ],
      "hides": [
        "Deep exhausted gratitude watching Miriam's rural Vermont fieldwork unlock an urban Boston database bug in thirty seconds"
      ],
      "must_not_know": [
        "That Halvorsen's attorneys are drafting a retaliatory defamation counterclaim naming her alongside Claire for Friday morning"
      ],
      "nested_tom": [
        "Rachel believes Konrad stayed six feet away not out of detachment, but so nobody could ever taint her clean code or break his Swiss rail"
      ]
    },
    "npc_sarah_alvarez": {
      "knows": [
        "Halvorsen's lawyers omitted Bern's active fraud indictment from their sworn Suffolk attachment affidavit",
        "Suffolk Superior Court set the vacation hearing for 10:00 AM Friday"
      ],
      "falsely_believes": [
        "Halvorsen's counsel will quietly withdraw the attachment rather than face Rule 11 sanctions Friday"
      ],
      "hides": [
        "Dry enjoyment watching Claire bristle at free coffee and immediately pivot back to fighting form"
      ],
      "must_not_know": [
        "That Halvorsen's lawyers are preparing a retaliatory defamation counterclaim naming both Rachel Solis and Claire for Friday morning"
      ],
      "nested_tom": [
        "Alvarez believes Claire respects blunt unsentimental counsel far more than gentle reassurance"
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
        "Claire refused his 5:00 PM ultimatum and is stripped of counsel authority at 5:01 PM",
        "David Chen just entered a Fifth Amendment federal proffer"
      ],
      "falsely_believes": [
        "Withdrawing Meridian from Massachusetts certification tomorrow will cap his personal exposure to a civil corporate fine while punishing Boston regulators"
      ],
      "hides": [
        "Cold panic knowing Basel's November 2025 wire ledger names his exact bank signature at 9:00 AM tomorrow"
      ],
      "must_not_know": [
        "That Bern's grand jury is already preparing a direct transatlantic criminal fraud indictment naming him personally alongside Martin Lindqvist tomorrow morning"
      ],
      "nested_tom": [
        "Halvorsen believes Claire will be too financially crippled by a $2M equity clawback to stay in the fight past Tuesday"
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
        "Bern Docket 2026-4418 confirms Zurich's mail manifest had an 11-minute tampering offset in October",
        "She gave Konrad strictly 42 hours until Friday Dec 4 at 12:00 PM for an authenticated uncropped primary copy from Dr. Brunner's archive",
        "Elliot Marcus reserved the right to request rebuttal witness subpoenas for Friday"
      ],
      "falsely_believes": [
        "Zurich's outgoing server archive will remain accessible for routine verification tomorrow"
      ],
      "hides": [
        "Cool grudging respect realizing Konrad neither begged nor bluffed, and pointed her straight at an authentic Swiss docket defect"
      ],
      "must_not_know": [
        "That Dr. Lukas Meier is about to sign an overnight Zurich arrest warrant placing an Article 80 diplomatic seal over Zurich's outgoing server tomorrow morning"
      ],
      "nested_tom": [
        "Vogel believes Konrad's October 2028 censure genuinely changed how he approaches truth under oath"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk_index": 2,
      "beat_range": "9-16",
      "time_span": "2026-10-16T21:52:00Z -> 2026-10-17T11:15:00Z (13h 23m, including +7h 47m strategic skip past Saturday 06:00 UTC Zurich unlock)",
      "summary": "On the rain-slick balcony, Konrad discloses Dr. Helene Keller's Basel trustee override and his February Zurich resignation over a commercial behavioral-compliance contract, exposes the IT swipe audit trail on Gert's 2019 cabinet, and binds Tobias to an equal-evidence pact (trg_procedural_mercy_bind). At 9:59 PM Konrad beats Gert's lockup, springs the Dr. Brunner snare voluntarily, and anchors Gert to formal due process (trg_mirror_of_2019) while Miriam backs a 9:00 AM review and Gert reveals he already triggered the Friday IT swipe log. In Miriam's attic study, unmasked literary intimacy builds to a crisp HBO fade-to-black skipping +7h 47m past Saturday's 06:00 UTC Zurich confirmation—which verifies Brunner's retirement yet attaches a retaliatory chair addendum while Tobias receives a 5:40 AM IT badge alert. Intercepting Nora under the wet portico without parlor cues dissolves trg_velvet_mirror_cadence via direct self-recognition and uncovers Dr. Martin Lindqvist's Zurich Behavioral Advisory link to both Nora's Econometrica review and Appendix C of Miriam's grant. At the formal 9:00 AM hearing, all four fellows put sworn proof on the record: Gert suspends summary expulsion pending Monday's vote, issues written archive probation to Tobias and Nora, and reveals Dr. Helene Keller is flying in from Basel to meet Konrad and Miriam privately. On the sunlit overlook, Miriam retires trg_honest_counterweight into unconditioned partnership just as Tobias texts that Keller's sedan is climbing Route 100 six hours early for a 1:00 PM parlor session."
    },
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 107,
      "timestamp": "2026-12-02T23:20:00Z",
      "scene_title": "The Midnight Bottleneck",
      "player_input": "Advancing five hours and fifteen minutes to 11:20 PM Wednesday inside Boston Public Library's civic data annex with less than ten hours left before Commissioner Diane Calloway's nine AM live production stress test, I set down hot ginger tea and wool scarves squarely on the far back windowsill six full feet away from Rachel Solis's glowing terminals so Bern's compliance wall stays unbreakable even in an emergency. Hearing Rachel's tired, fierce frustration as Boston's legacy 2009 municipal CSV pipe drops automated receipts to sixty-one percent while Claire takes an ominous midnight call about Beacon Hill lobbyists probing the State Treasurer, I refuse to cross the line or suggest a single line of software code, simply reminding Miriam and Rachel calmly from across the room how Miriam's Vermont co-op solved shared dairy-barn households on plain paper back in June.",
      "clean_script": "INT. BOSTON PUBLIC LIBRARY CIVIC DATA ANNEX - NIGHT\n\nSnow lashes arched windows. Red error logs scroll fast across Rachel's monitor as Konrad stops six feet back.\n\nRACHEL SOLIS\nStay right back there by the sill, Konrad, I swear if Bern flags you for looking at my screen I will throw this keyboard into Copley Square myself. Here is why Raymond Donovan smiled walking out of DPU today: Boston's 2009 municipal CSV pipe stores Dorchester triple-deckers under one shared street-address key with unindexed apartment sub-meters. Every time floor two and floor three hit opt-out or confirmation inside the same hour, the legacy batch parser flags a duplicate-key collision and drops both receipts. Our clean retention just cratered to sixty-one percent, thirteen points below Calloway's nine AM floor.\n\nClaire lowers her phone by the door, voice clipped.\n\nCLAIRE HARGROVE\nMake it worse: a deputy clerk from Beacon Hill just tipped Tobias that Donovan's legislative allies are calling the State Treasurer's office trying to trigger an emergency municipal credit review before nine AM. If we miss even one percent on that live pipe test tomorrow morning, Commissioner Calloway has zero political room to hold off NEBS.\n\nMiriam halts at Konrad's mention of June farm meters, eyes bright.\n\nMIRIAM\nWait. Stop rewriting the whole parser, Rachel, and listen to me, not Konrad's Bern-barred side of the room. In Stowe in June, three generational families lived on one shared dairy-farm electric pole with one billing address and three separate kitchen meters. Instead of keying confirmations by street address, we paired the physical utility meter serial with a two-character floor unit stamp and printed it right onto the bilingual receipt card. Nora, pull the raw Dorchester meter-serial column off Boston's CSV right now.\n\nNora taps three keys swiftly, smiling as Rachel leans in.\n\nNORA\nThe eight-digit physical meter serial is sitting right there in column nine, completely untouched by the street-address collision! Pair column nine with a two-character floor unit code and zero Dorchester triple-deckers collide even at peak cold-snap load. Rachel, you have nine hours until nine AM; let us patch that composite key cleanly, update Miriam's bilingual receipt line, and run all sixty thousand households before sunrise."
    },
    {
      "beat_id": 108,
      "timestamp": "2026-12-03T09:15:00Z",
      "scene_title": "Seventy-Nine Point Four",
      "player_input": "Advancing nine hours and fifty-five minutes to 9:15 AM Thursday, December third inside the packed Massachusetts Department of Public Utilities hearing room two hours and forty-five minutes before Dorchester's noon bond default cliff, I sit completely still and silent behind the public rail beside Tobias with zero utility remarks on the tape as Commissioner Diane Calloway watches Boston's live sixty-thousand-household cold-snap stress test scroll across the chamber wall monitor. Feeling quiet unhurried pride as Rachel Solis's overnight composite meter-serial patch and Miriam's Stowe bilingual one-click exit clear every Dorchester triple-decker with zero friction and seventy-nine-point-four percent honest retention, I watch Claire Hargrove and Raymond Donovan meet the final verdict cleanly in daylight.",
      "clean_script": "INT. MASSACHUSETTS DPU HEARING ROOM - MORNING\n\nBright snow light fills the packed chamber. Live municipal telemetry hits 60,000 processed Dorchester accounts on the wall screen: zero dropped batches, k = 0.000, 79.4 percent honest retention.\n\nCOMMISSIONER DIANE CALLOWAY\nLet the permanent docket show nine-fifteen AM, December third, two hours and forty-five minutes ahead of statutory default: sixty thousand Dorchester municipal accounts processed live across Boston's 2009 billing pipe with zero triple-decker collisions, k verified at zero point zero zero zero, bilingual plain-language exit live, and seventy-nine-point-four percent unforced retention backed by one point five million dollars in Dorchester credit-union surety. By emergency authority of this Commission, I hereby certify the Dorchester Open Winter Heating Charter effective noon today.\n\nRaymond Donovan rises slowly from row one, studying the clean wall numbers before turning toward Calloway and Claire with gruff, unsparing Boston professionalism.\n\nRAYMOND DONOVAN\nNobody at NEBS ever bet against a crew that fixed Boston's 2009 triple-decker CSV collision overnight without dropping one single floor meter, Diane. Seventy-nine-point-four percent clean with zero paper maze beats my twenty-one-percent manual baseline fair and square. NEBS formally withdraws its competing Dorchester fallback bid for the record, and we will keep our Quincy call center standing by strictly as paid overflow only if your credit unions ask. Good work, Dr. Solis, Ms. Hale.\nOne quick word off the record before you celebrate, Claire: Halvorsen's Boston firm is not folding like I just did. Word on State Street ten minutes ago is they are serving a retaliatory defamation countersuit ahead of your ten AM Suffolk hearing tomorrow, naming both you and Dr. Solis.\n\nCLAIRE HARGROVE\nThank you for taking defeat like a Massachusetts professional, Raymond, and thank you for the heads-up on State Street. Sixty thousand Dorchester families keep their heat cleanly at noon today, our winter compact is fulfilled on the open record, and Sarah Alvarez will meet Grant Halvorsen's countersuit head-on at ten o'clock tomorrow morning.\n\nMIRIAM\nSeventy-nine-point-four percent, Claire, Rachel, Nora, and not one hidden friction wall anywhere in the code. Now let us get out into that corridor at noon, publish Nora's unredacted audit for Montpelier, and turn every single ounce of focus onto Konrad's Bern summons before Friday."
    },
    {
      "beat_id": 109,
      "timestamp": "2026-12-03T12:30:00Z",
      "scene_title": "Noon Without Default",
      "player_input": "Advancing three hours and fifteen minutes to 12:30 PM Thursday inside the sunlit Boston DPU granite corridor thirty minutes after Dorchester's sixty thousand winter heating rebates crossed noon without default under our certified open charter, I stand quietly beside Miriam and Tobias as Nora taps transmit on her complete unredacted public-interest opt-out replication audit and reads Montpelier's co-signed Rule Nine external doctoral accreditation letter aloud. Celebrating Nora's hard-won triumph cleanly without stealing a second of her spotlight, I turn sharp and still as Daniel Kowalski and Sarah Alvarez step off the brass elevator holding an urgent Bern consular cable.",
      "clean_script": "INT. MASSACHUSETTS DPU GRANITE CORRIDOR - AFTERNOON\n\nBright December noon sun crosses granite tiles. Nora shuts her laptop cleanly, raising her phone screen so Miriam, Rachel, Claire, and Konrad see Montpelier's stamped Rule Nine seal.\n\nNORA\nTwelve-thirty PM, sixty thousand Dorchester apartments are warm on clean code, and my full unredacted public-interest replication audit just posted live with Elm City Cohort A, Beacon Grid's step-three discontinuity, NEBS's fourteen thousand eight hundred dropouts, and Dorchester's seventy-nine-point-four percent benchmark side by side. Read this reply just stamped by Prof. Gert, Margaret Hollis, Amherst, and Basel's independent Econometrics Panel: my external doctoral accreditation committee is formally reconstituted under Rule Nine. Five years of work saved without signing one single gag clause, and my open-denominator compact stands fulfilled on the public record.\n\nMiriam wraps one brief warm arm around Nora's shoulders before the brass elevator chimes and Daniel Kowalski steps out pale and brisk beside Sarah Alvarez.\n\nDANIEL KOWALSKI\nCongratulations, Nora, truly earned. Now brace yourselves, because Bern just threw a wall straight across Konrad's twenty-three-hour clock. One hour ago in Switzerland, Federal Prosecutor Dr. Lukas Meier executed an arrest warrant against Martin Lindqvist's Zurich administrative deputy for destroying export logs. Under Swiss Article Eighty mutual-legal-assistance law, Bern's federal court immediately slapped a twenty-four-hour diplomatic seal over Zurich's entire 2024 outgoing mail server.\n\nSARAH ALVAREZ\nRead what Dr. Annika Vogel's consular clerk just emailed Daniel under that Article Eighty seal: because Zurich's outgoing mail archive is frozen pending criminal arrest processing, Vogel's primary provenance verification stands legally suspended under her own Article Eighty exception while the Friday noon deadline stays untouched. Unless an independent non-Zurich mirror of September eighteenth, 2024 authenticates before noon tomorrow, Article Twelve's permanent European bar transmits automatically.\n\nTOBIAS\nWait a second, Daniel, Sarah, stop and read the scope of Bern's warrant cleanly. Dr. Lukas Meier sealed Zurich's outgoing mail server because Lindqvist's Zurich deputy worked inside that office, NOT Basel's independent incoming archive under Beat Eighteen's co-funding ledger! Remember what Dr. Helene Keller told us on Tuesday afternoon: Dr. Heinrich Brunner's physical Basel mirror box unlocks from ninety-day audit indexing this exact afternoon at four-thirty our time. Get back to Sarah's Cambridge office and dial Basel right now before evening hits Switzerland."
    },
    {
      "beat_id": 110,
      "timestamp": "2026-12-03T16:40:00Z",
      "scene_title": "The Eleven-Minute Echo",
      "player_input": "Advancing four hours and ten minutes to 4:40 PM Thursday inside Sarah Alvarez's lamp-lit Cambridge office nineteen hours and twenty minutes before Dr. Annika Vogel's Friday noon Article Twelve deadline, I sit beside Miriam, Nora, Tobias, and Daniel Kowalski as Dr. Helene Keller opens her Basel bridge alongside retired Dr. Heinrich Brunner the instant Basel's Beat Eighteen co-funding mirror unlocks outside Zurich's Article Eighty arrest seal. Confirming aloud once more that Basel provides me zero financial support or sponsorship prior to October 2028, I listen still and intent as Dr. Brunner reads the uncropped three paragraphs of my September eighteenth, 2024 email straight off Basel's incoming hash, right before Sarah Alvarez's front clerk knocks holding a freshly stamped consular witness subpoena.",
      "clean_script": "INT. SARAH ALVAREZ CAMBRIDGE OFFICE - LATE AFTERNOON\n\nDusk snow deepens outside brass lamps. Dr. Helene Keller's crisp Basel bridge opens beside retired Dr. Heinrich Brunner's gravelly Swiss voice.\n\nDR. HELENE KELLER (OVER SPEAKER)\nFor Bern's open restitution record, reiterating strictly zero Basel funding or employment for Mr. Lindner prior to October 2028: Basel's independent Beat Eighteen incoming vault unlocked ten minutes ago outside Zurich's Article Eighty arrest warrant. Seated beside me is retired Dr. Heinrich Brunner holding the cryptographically hashed incoming original of September eighteenth, 2024, received at fourteen-hundred Central European Time, eleven full minutes before Zurich's tampered fourteen-eleven stamp.\n\nDR. HEINRICH BRUNNER (OVER SPEAKER)\nGood evening, Konrad; do not thank an old man for keeping clean records. Listen to all three paragraphs Martin Lindqvist's lawyers carved down to one. Paragraph one: 'Heinrich, attached is Martin's proposed two-step confirmation draft.' Paragraph two, inside quotation marks they erased: 'A two-step confirmation pause holds eighty-eight percent retention cleanly without raising visible complaint logs.' And paragraph three, in your own plain voice: 'I reject this pause completely as coercive opt-out friction, and note Zurich's outgoing mail relay just drifted eleven minutes fast on my send log.'\nBecause Zurich's arrest seal still legally suspends Dr. Vogel's routine server check under Article Eighty, Helene and I just notarized this incoming Basel hash before a Swiss federal notary and placed the physical diplomatic pouch onto tonight's overnight Zurich-to-Boston courier flight, clearing Logan customs by nine-thirty AM tomorrow. Only my sworn notarized primary hash can pierce Dr. Vogel's Article Eighty exception before noon.\n\nA sharp knock hits Sarah Alvarez's frosted oak door. Sarah opens it cleanly, returning pale-jawed with a blue-bordered federal-consular subpoena addressed directly to Miriam Hale.\n\nSARAH ALVAREZ\nElliot Marcus just played his dirtiest card ahead of eleven AM tomorrow. David Chen's federal lawyer issued a compulsory consular rebuttal subpoena personally naming Miriam Hale to testify under oath at eleven AM Friday about Konrad's October fifteenth behavioral parlor tests in Vermont, trying to paint a pattern of covert coercion before Dr. Brunner's overnight Basel pouch even clears Logan customs.\n\nMiriam lifts the blue-bordered subpoena calmly, setting one steady palm over Konrad's wrist on the oak table.\n\nMIRIAM\nGood. Let Elliot Marcus put me under oath at eleven o'clock tomorrow morning right in front of Dr. Annika Vogel. He thinks my October fifteenth Vermont notes are a weapon against Konrad? Wait until Dr. Vogel hears the whole unredacted truth straight from the woman who lived through both October fifteenth and seventy-nine-point-four percent in Dorchester. Take me back to the guesthouse, Konrad; tonight we rest clean and tomorrow morning we finish Season Two."
    },
    {
      "beat_id": 111,
      "timestamp": "2026-12-03T21:45:00Z",
      "scene_title": "The Eve of Bern",
      "player_input": "Advancing five hours and five minutes to 9:45 PM Thursday inside our quiet Cambridge guesthouse room as soft winter snow settles against the brick dormer fourteen hours before Friday's twin Suffolk and Swiss Consulate hearings, I set my unaffiliated monograph notebook beside Beat Sixteen's creased white index card and look straight at Miriam without letting guilty martyrdom pull me one inch back from her. Telling her softly that I will never apologize cheaply for who I was on October fifteenth yet refuse to let Elliot Marcus's blue subpoena turn our last quiet night before noon into grim penance, I reach out warmly when she sets the subpoena face-down across the cedar chest and steps straight into my arms.",
      "clean_script": "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT\n\nSnow gathers on the dormer sill. Miriam flips the blue subpoena face-down beside Konrad's monograph notebook and Beat Sixteen's card.\n\nMIRIAM\nLook at page one of your monograph notebook lying right beside that silly blue subpoena, Konrad: 'On Social Gravity and Unrigged Choice.' Sixty thousand Dorchester households stayed warm tonight at seventy-nine-point-four percent without a single hidden friction click, Nora kept her doctorate cleanly without signing a gag, and Heinrich Brunner's overnight pouch is already crossing the Atlantic while you kept every single Swiss rule unbroken.\nSo do not dare carry one ounce of grim penance over Elliot Marcus pulling my name for eleven o'clock tomorrow. I chose October fifteenth with my eyes wide open, I chose the ridge overlook with zero compacts left between us, and I am choosing right here tonight.\n\nShe slides warm hands up his sweater lapels, lifting her mouth cleanly to meet his in a slow kiss.\n\nMIRIAM\nYes... hold me right against you like that, letting your mouth linger warm across my lips before you trace slowly down my throat onto the curve of my collarbone. Slip that dark wool sweater off cleanly and press your warm palms along the hollow of my back as we sink together onto the quilt.\nMmm... feel how slow and clear your breath turns when you stop rehearsing Dr. Annika Vogel's questions in the dark? Kiss me along my jaw and neck, Konrad, slow and unhurried, my fingers warm along your shoulders while winter snow hushes every street outside Cambridge.\n\nWool and cotton fold across the cedar chest as golden lamplight warms their closeness.\n\nMIRIAM\nStay completely present with me right here, skin warm against skin, breath steady beside my ear with zero armor and zero scores kept anywhere on earth. Feel how completely we belong to this quiet room when neither of us guards a single flank. Tomorrow morning at seven-thirty we brew dark Sumatran coffee, stand beside Claire and Sarah at ten, walk into the Swiss Consulate at eleven with heads high, and watch Brunner's uncropped truth clear noon. Tonight just hold me close, kiss me slow and deep, and let the warmth belong wholly to us."
    },
    {
      "beat_id": 112,
      "timestamp": "2026-12-04T07:30:00Z",
      "scene_title": "The Final Morning",
      "player_input": "Cutting cleanly across a nine-hour-and-forty-five-minute overnight fade-to-black into bright snow-lit Friday dawn at 7:30 AM, December fourth inside the Cambridge guesthouse parlor, I pour fresh Beat One dark Sumatran coffee beside Miriam in her crisp winter wool coat and open the parlor door immediately as Tobias, Claire Hargrove, Nora, and Daniel Kowalski step in shaking fresh coastal snow off their shoulders. Absorbing all three irreversible Friday morning clocks without blinking, from Suffolk Superior Court at ten to Dr. Annika Vogel's Swiss Consulate showdown with Elliot Marcus and Miriam under subpoena at eleven and Dr. Heinrich Brunner's weather-delayed Basel diplomatic pouch racing Logan customs before noon, I pick up my October twenty-first Bern censure folder beside Beat Sixteen's creased card and tell them quietly that every permanent cost has already been paid, so today we finish in full daylight.",
      "clean_script": "FADE TO BLACK.\n\nINT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING\n\nSharp Friday snow glare crosses red brick rooftops. Tobias lays a flight-delay print and a blue Suffolk countersuit beside dark Sumatran coffee as Claire, Nora, Daniel Kowalski, Miriam, and Konrad gather cleanly around the oak parlor table.\n\nTOBIAS\nGood morning, everyone, and drink that dark Sumatran fast because Friday just compressed into one single two-hour gauntlet. Clock one, ten AM at Suffolk Superior Court: Grant Halvorsen's Boston firm filed their retaliatory defamation countersuit overnight naming both Claire Hargrove and Rachel Solis, trying to turn Sarah Alvarez's bank-freeze vacation hearing into mutual financial ruin.\nClock two, Logan Airport diplomatic customs: overnight coastal snow squalls pushed Zurich Flight LX-052 back forty minutes. Dr. Heinrich Brunner's notarized Basel diplomatic pouch carrying Konrad's uncropped September eighteenth original now touches down at ten-ten AM instead of nine-thirty, which leaves me less than fifty minutes to clear federal customs and sprint the Callahan Tunnel back to Kendall Square before Dr. Annika Vogel's noon cutoff.\n\nClaire buttons her wool coat smoothly, eyes bright with fearless former-AG steel.\n\nCLAIRE HARGROVE\nHalvorsen just gave Sarah Alvarez an open-and-shut Massachusetts anti-SLAPP fee-shifting kill at ten AM, and Rachel is riding right beside me so nobody thinks a whistleblower stands alone in Boston. Nora is already linked to Dr. Helene Keller's Basel bridge for twelve noon when Bern closes its ninety-day restitution audit cleanly.\n\nDANIEL KOWALSKI\nWhich leaves clock three at eleven AM sharp inside the Swiss Consulate General: Dr. Annika Vogel presiding, David Chen and Elliot Marcus pushing for an Article Twelve permanent European bar before Bern's federal allocution, Miriam Hale stepping onto the rebuttal witness chair under hostile subpoena, and Dr. Brunner's physical Basel hash racing Boston snow to pierce Article Eighty before twelve-zero-one.\n\nNORA\nSixty thousand Dorchester homes stayed warm all night at seventy-nine-point-four percent, my external doctoral panel stands signed in Montpelier, and Dr. Helene Keller is waiting live in Basel to close Bern's ledger at noon. Tobias, take my winter car to Logan customs; do not miss that pouch.\n\nMIRIAM\nCheck your coat pocket once, Konrad: October twenty-first censure order on the left, Beat Sixteen's creased card on the right, and zero hidden levers left anywhere in our lives. Suffolk at ten, the Swiss Consulate at eleven, Bern's final bell at noon. Open the front door and let us finish this cleanly in full daylight."
    }
  ]
}
```

---

## 3. Season 2 Act III Settled Ledger & Season 2 Finale Launchpad (Entering Beat 113)

- **Cumulative Status:** **112 cumulative beats** (`2026-10-15T19:30:00Z` -> `2026-12-04T07:30:00Z`, 50 days across Season 1 + Season 2 Acts I-III).
- **Permanent Irreversible Costs Still Honored 100% (NEVER Retcon):**
  1. **Konrad Lindner (`pc_konrad`):** Two-year Swiss federal censure legally binding through **October 2028** (untouched by `trg_bern_primary_ledger_oath` Exception #2); Alder Ridge campus ban & `obj_konrad_appeal_waiver` permanent; stayed strictly outside Boston utility coding/tariff consulting throughout the entire 48-hour Dorchester sprint (zero fees, six-foot BPL firewall). **Finale Stake:** Faces **Dr. Annika Vogel's 11:00 AM–12:00 PM Friday Swiss Consulate Censure-Review Panel** where **David Chen & Elliot Marcus** push for an **Article 12 permanent lifetime European research bar** while **Dr. Heinrich Brunner's notarized Basel incoming hash** (proving Konrad's uncropped Sep 18, 2024 rejection & 11-minute Zurich relay drift) races coastal snow delays on Zurich Flight LX-052 (touchdown 10:10 AM Logan).
  2. **Miriam Hale (`npc_miriam`):** Stowe grant reinstated in full; **ZERO active triggers on Miriam**; her June 2026 Stowe shared-farm meter ledger cracked Boston's 2009 triple-decker CSV pipe overnight to certify Dorchester at **79.4% zero-friction retention**. **Finale Stake:** Personally subpoenaed by **Elliot Marcus** (`obj_miriam_rebuttal_subpoena`) as a hostile rebuttal witness at **11:00 AM Friday** inside the Swiss Consulate regarding Konrad's October 15 Vermont parlor notes.
  3. **Prof. Gert (`npc_prof_gert`):** Emeritus pension supplement permanently forfeited; operating cleanly from his zero-dollar Honorary Senior Fellow chair in Montpelier alongside **Faculty Senate Chair Margaret Hollis**; reconstituted Nora's external doctoral panel under Rule 9 and caught Halvorsen's omitted Bern indictment in Suffolk Superior Court.
  4. **Nora Lindholm (`npc_nora`):** Exposed NEBS's **14,800 manual-enrollment dropouts** live (Beat 104), published her complete unredacted public-interest replication audit (`obj_nora_public_replication_audit`, explicitly expiring `trg_open_denominator_compact` in Beat 109), and restored her doctorate via Montpelier/Amherst/Basel Rule 9 accreditation.
  5. **Claire Hargrove (`npc_claire_hargrove`, age 41) & Rachel Solis (`npc_rachel_solis`, age 34):** Certified the **Dorchester Open Winter Heating Charter** at **79.4%** backed by a lawful **$1.5M Dorchester credit-union surety pool** (Beat 108, explicitly expiring `trg_winter_heat_compact`). **Finale Stake:** At **10:00 AM Friday inside Suffolk Superior Court**, Claire, Rachel, and **Sarah Alvarez** move to vacate Halvorsen's defective dawn bank freeze AND crush his overnight **retaliatory defamation countersuit** (`obj_halvorsen_defamation_countersuit`) under Massachusetts anti-SLAPP law.
  6. **Tobias Marsh (`npc_tobias`) & Daniel Kowalski (`npc_daniel_kowalski`):** Tobias holds his Burlington appellate clerkship offer and runs the **10:10 AM Logan Terminal E diplomatic customs sprint** through coastal snow to deliver Dr. Brunner's notarized Basel pouch to Kendall Square before 12:00 PM; Kowalski represents Konrad inside Dr. Vogel's 11:00 AM Consulate hearing.
  7. **Raymond Donovan (`npc_raymond_donovan`, age 59):** Conceded Dorchester with gruff honorable professionalism after 79.4% beat Boston's 2009 pipe live, withdrawing NEBS's competing bid cleanly (explicitly expiring `trg_surety_daylight_test` in Beat 108) and warning Claire of Halvorsen's State Street countersuit.
- **Exact Three Remaining Season 2 Conditional Triggers Entering Chunk 10 — Season 2 Finale (Beats 113-128):**
  1. **`trg_bern_restitution_ledger` (`active`, fired Beats 95, 98, 110, target: `npc_helene_keller`):** Active until Bern's 90-day restitution audit closes publicly on the open international record at **12:00 PM Friday** (strictly honoring Hard Invariant #1: zero Basel funding/sponsorship for Konrad before Oct 2028).
  2. **`trg_bern_primary_ledger_oath` (`suppressed` via Exception #1 Zurich Article 80 arrest seal Beat 109, target: `npc_annika_vogel`):** Awaits Tobias's Logan diplomatic customs sprint delivering **Dr. Heinrich Brunner's notarized Basel incoming hash** before 12:00 PM Friday to pierce Exception #1 and close Article 12!
  3. **`trg_belmont_attribution_snare` (`suppressed` via Exception #1 Fifth Amendment proffer Beat 94, target: `npc_david_chen`):** Faces final resolution during Friday's Consulate & federal criminal proffer allocution.
- **Explicitly Expired in Chunk 09:** `trg_winter_heat_compact` (Beat 108), `trg_surety_daylight_test` (Beat 108), and `trg_open_denominator_compact` (Beat 109).
