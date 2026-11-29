# Subagent Rollout Handoff Pack — Chunk 09

- **Scenario:** `appalachian_graduate_fellowship` — *The Alder Ridge Seminar*
- **Beat Window:** Beat `97` → Beat `112` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-12-01T11:30:00Z` (Tuesday, Dec 01, 2026 — 11:30 AM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_09_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `10`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 96)

```json
{
  "scenario_id": "appalachian_graduate_fellowship",
  "next_beat_id": 97,
  "current_clock_iso": "2026-12-01T11:30:00Z",
  "current_day_label": "Tuesday, Dec 01, 2026 — 11:30 AM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_bern_restitution_ledger",
      "name": "The Ninety-Day Restitution Ledger",
      "status": "active",
      "targets": [
        "npc_helene_keller"
      ],
      "alert": "TIMER_TICKING (2.42h / 2160.0h)",
      "condition": "Whenever commercial partners or European trustees pressure Dr. Helene Keller to settle Bern's 90-day restitution audit quietly behind sealed non-disclosure clauses, her newly forged public-accountability oath compels her to release primary 2021-2024 anti-coercion datasets and American export licensing trails into open international peer review.",
      "exceptions": [
        "Suspended if Bern federal prosecutor Dr. Lukas Meier issues a formal grand-jury seal barring public disclosure during active criminal indictment",
        "Does not permit Basel to sponsor, fund, or employ Konrad Lindner before his two-year Swiss censure expires in October 2028"
      ],
      "hard_invariants": [
        "Dr. Keller honors Konrad's two-year Bern censure strictly with zero financial workarounds",
        "Cannot be dissolved until Bern's 90-day restitution audit closes publicly on the open record"
      ],
      "intensity_driver": "december_first_seal_lifted_firing_live_releasing_november_14_2025_halvorsen_wire_to_open_record"
    },
    {
      "trigger_id": "trg_open_denominator_compact",
      "name": "The Open-Denominator Compact",
      "status": "active",
      "targets": [
        "npc_nora"
      ],
      "alert": "ACTIVE_MONITOR",
      "condition": "Whenever an elite journal, postdoc committee, or policy consortium offers Nora Lindholm fast-track prestige conditioned on signing a non-disclosure waiver that hides a behavioral model's commercial opt-out denominator, her sovereign econometric rigor compels her to refuse the gag and audit the missing denominator in public.",
      "exceptions": [
        "Does not compel disclosure of anonymized individual citizen privacy records protected by federal law",
        "Suspended only if an accredited public-interest court issues a temporary evidentiary protective order during active litigation"
      ],
      "hard_invariants": [
        "Nora acts strictly from her own independent econometric judgment with zero external coaching or leverage from Konrad",
        "Cannot be dissolved until Nora publishes her full unredacted public-interest opt-out replication audit"
      ],
      "intensity_driver": "december_first_collision_proving_unbroken_chain_from_nov_2025_wire_to_feb_cohort_a_to_april_chen"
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
      "trigger_id": "trg_winter_heat_compact",
      "name": "The Winter Heat Compact",
      "status": "active",
      "targets": [
        "npc_claire_hargrove"
      ],
      "alert": "ACTIVE_MONITOR",
      "condition": "Whenever Claire Hargrove attempts to protect Dorchester's 60,000 winter heating rebates by pushing a sealed remediation hotfix that hides Meridian's historical opt-out denominator or substitutes a quieter secondary friction delay, her former Assistant Attorney General civic conscience and pride in proving honest defaults work compels her to test Beacon Grid's zero-friction code side-by-side against Miriam Hale's open 79-percent transparent-exit benchmark on the public DPU record rather than letting a hidden patch or predatory billing vendor bury the baseline.",
      "exceptions": [
        "Suspended during a declared Massachusetts Governor's emergency winter utility blackout requiring immediate temporary heat-continuation waivers",
        "Does not compel Meridian Civic Labs to waive attorney-client privilege over criminal defense strategy responding to Bern's mutual-legal-assistance subpoena"
      ],
      "hard_invariants": [
        "Claire Hargrove retains full combative legal autonomy to defend Meridian's institutional interests and cross-examine Konrad Lindner relentlessly under Massachusetts oath",
        "Cannot be dissolved until Dorchester's winter heating rebates are secured under a publicly audited zero-friction opt-out charter or Meridian formally withdraws from Massachusetts certification"
      ],
      "intensity_driver": "sovereign_public_resignation_certifying_78_6_open_exit_charter_for_dorchester"
    }
  ],
  "entities_folded_state": {
    "pc_konrad": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "boston_dpu_hearing_room",
        "emotional": "still_austere_gravitas -> braced_midpoint_clarity",
        "cover_intact": true,
        "knowledge_gained": "meridian_withdrew_triggering_48h_dorchester_cliff_bern_served_72h_censure_summons_nora_committee_dissolved_and_claire_joined_open_charter_sprint"
      }
    },
    "npc_miriam": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "cambridge_guesthouse",
        "age": 25,
        "role": "anthropology_phd_fellow",
        "emotional": "bright_grounded_pride -> deep_tender_unhurried_desire",
        "trust_in_konrad": "wholly_free_mutual_adult_belonging_with_zero_active_triggers",
        "cognitive_beliefs": "confirms_attraction_is_authentic_chosen_meaning_not_engineered_appetite",
        "knowledge_gained": "chen_new_haven_chair_pulled_beat_1_2_journal_pages_to_attack_stowe_79_percent_benchmark_monday",
        "physiological": "warm_flushed_calm_and_unhurried_closeness_beneath_lamp_glow",
        "clothing_appearance": "konrads_dark_wool_sweater_with_rolled_sleeves_over_field_slacks"
      }
    },
    "npc_nora": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "suffolk_superior_court_corridor",
        "age": 24,
        "role": "economics_fellow_rival",
        "emotional": "electrified_surgical_pride -> stark_weathered_grit",
        "secret_interest": "behavioral_persuasion",
        "cognitive_beliefs": "commits_to_auditing_hidden_cost_of_lindqvist_econometrica_offer",
        "psychological_defense": "dropped_performative_wager_bravado",
        "knowledge_gained": "elm_city_cohort_a_february_3_2026_proves_meridian_executive_licensed_zurich_module_months_before_chen",
        "social_relational": "david_chen_resigned_new_haven_chair_dissolving_nora_doctoral_committee_six_months_before_graduation"
      }
    },
    "npc_tobias": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "montpelier_reading_room",
        "age": 26,
        "role": "law_fellow_confidant",
        "emotional": "calm_procedural_readiness -> bright_earned_triumph",
        "cognitive_beliefs": "notices_unusual_intimacy_and_tension_between_miriam_and_konrad",
        "knowledge_gained": "meridian_threatens_defamation_over_pre_dpu_publication_and_offered_konrad_delaware_shell_review",
        "social_relational": "offered_burlington_appellate_clerkship_starting_after_boston_audit"
      }
    },
    "npc_prof_gert": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "montpelier_reading_room",
        "age": 54,
        "role": "ethics_board_chair_antagonist",
        "emotional": "serene_enduring_dignity -> brisk_shrewd_triumph",
        "social_relational": "serving_as_honorary_senior_fellow_with_caldwell_off_audit_committee_and_penn_gone",
        "knowledge_gained": "massachusetts_2025_public_grant_appendix_d_page_41_names_zurich_legacy_opt_out_module_v2_4"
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
        "location": "boston_dpu_hearing_room",
        "age": 41,
        "role": "meridian_civic_labs_managing_partner_and_general_counsel",
        "emotional": "commanding_lucid_dignity -> austere_unemployed_civic_alliance",
        "knowledge_gained": "halvorsen_threatened_5pm_firing_and_2m_equity_clawback_while_chen_pleaded_fifth_amendment",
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
        "location": "harvard_square_cafe",
        "age": 34,
        "role": "meridian_civic_labs_senior_quantitative_auditor",
        "emotional": "calm_luminous_satisfaction -> profound_unburdened_craft_dignity",
        "knowledge_gained": "hargrove_personally_overrode_hr_freeze_on_her_q4_bonus_vest",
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
        "location": "boston_dpu_corridor",
        "age": 44,
        "role": "cambridge_chapter_149_whistleblower_counsel",
        "emotional": "crisp_unflappable_trial_command",
        "knowledge_gained": "konrad_served_dpu_witness_subpoena_under_active_swiss_censure_constraints"
      }
    },
    "loc_alvarez_cambridge_office": {
      "entity_type": "location",
      "state": {
        "lighting": "warm_brass_desk_lamps_against_november_cambridge_dusk",
        "atmosphere": "taut_transatlantic_compliance_conference_with_raw_personal_friction",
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
        "lighting": "green_bankers_lamps_against_copley_square_snowstorm",
        "atmosphere": "luminous_open_craft_triumph_cut_short_by_meridian_board_ultimatum",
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
        "lighting": "crisp_pale_monday_dawn_across_cambridge_brick_rooftops",
        "atmosphere": "lucid_pre_oath_briefing_before_day_11_witness_testimony",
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
    }
  },
  "fog_of_war_knowledge": {
    "npc_miriam": {
      "knows": [
        "They face twin countdowns: 48 hours to build Dorchester's unrigged public heating charter and 72 hours for Konrad's Bern consulate summons",
        "Her 78.6% open-exit methodology is now the civic anchor for 60,000 Massachusetts households"
      ],
      "falsely_believes": [
        "Basel's open 2021-2024 ledger will quickly clear Konrad's Pages 1-6 once Dr. Keller forwards the primary manuscript"
      ],
      "hides": [
        "Fierce bright determination turning Season Two from an evidentiary defense into real constructive meaning"
      ],
      "must_not_know": [
        "What exact sealed addendum Martin Lindqvist's Zurich defense team will submit to Bern's Boston Consulate review panel in Chunk 09"
      ],
      "nested_tom": [
        "Miriam believes Claire Hargrove just earned a genuine seat at their table by refusing Halvorsen's two million dollars"
      ]
    },
    "npc_prof_gert": {
      "knows": [
        "Chen's New Haven department chair sits on Meridian's municipal bond insurer's advisory board",
        "Miriam is riding south to Boston Sunday night with her notarized June ledger"
      ],
      "falsely_believes": [
        "Meridian's 2025 bond filings contain only standard municipal insurance boilerplate"
      ],
      "hides": [
        "Dry enjoyment tracking Massachusetts public records cleanly from his unsalaried seat"
      ],
      "must_not_know": [
        "That David Chen will fire his civil counsel next week and hire a federal white-collar defense lawyer"
      ],
      "nested_tom": [
        "Gert believes Ruth is right that nobody in Boston will out-argue Miriam once she lays June 2026 on oak"
      ]
    },
    "npc_nora": {
      "knows": [
        "David Chen resigned from New Haven under looming federal indictment, formally dissolving her doctoral committee six months before graduation",
        "Konrad faces a 72-hour Swiss Material Witness and Censure-Review Summons over Chen's proffer"
      ],
      "falsely_believes": [
        "No major university faculty chair will touch her dissolved dissertation committee during an active transatlantic criminal case"
      ],
      "hides": [
        "Real quiet fear over losing five years of doctoral work, held strictly behind steady resolve"
      ],
      "must_not_know": [
        "That Prof. Gert and Dr. Helene Keller's European colleagues are already watching her unredacted Cohort A proof with deep respect"
      ],
      "nested_tom": [
        "Nora believes Rachel Solis and Miriam are the only two people who can actually get Dorchester's clean code certified by Thursday noon"
      ]
    },
    "npc_tobias": {
      "knows": [
        "Konrad cleared Massachusetts oath completely inside Bern's four compliance rails",
        "Grant Halvorsen arrived physically with outside corporate litigators"
      ],
      "falsely_believes": [
        "Halvorsen only wants to observe before tomorrow's Bern unsealing"
      ],
      "hides": [
        "Proud relief watching Daniel Kowalski guard Konrad's Swiss boundaries effortlessly"
      ],
      "must_not_know": [
        "That Halvorsen is about to strip Claire's litigation authority at 3:50 PM unless she buries the 78.6% report"
      ],
      "nested_tom": [
        "Tobias believes Claire Hargrove is about to face her own Season 2 equivalent of Prof. Gert's 2019 crucible"
      ]
    },
    "npc_helene_keller": {
      "knows": [
        "Lindqvist's Zurich counsel filed an emergency Bern censure complaint over Konrad's Massachusetts subpoena",
        "Bern's compliance office authorized strictly unpaid factual testimony on 2024 Pages 1-6 under threat of a five-year European bar for any commercial consulting opinion"
      ],
      "falsely_believes": [
        "David Chen's suspension ends his active threat to the Massachusetts evidentiary docket"
      ],
      "hides": [
        "Cold fury watching Lindqvist's defense team try to silence a truthful witness through Swiss administrative tripwires"
      ],
      "must_not_know": [
        "That David Chen is preparing a counter-memorandum tonight blaming Konrad's 2024 Pages 1-6 for k = 0.142"
      ],
      "nested_tom": [
        "Keller believes Konrad has grown disciplined enough not to take Claire Hargrove's bait on commercial pricing"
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
        "Miriam's June Stowe study replicated his suppressed 2024 anti-coercion proof cleanly",
        "Bern froze Zurich's commercial export registry at 9:00 AM CET today after Nora's header copy arrived alongside Meier's audit"
      ],
      "falsely_believes": [
        "Konrad may still hope Brunner will excuse his autumn 2024 pages 1 through 6"
      ],
      "hides": [
        "Deep quiet grief watching a brilliant former deputy turn behavioral science into commercial coercion"
      ],
      "must_not_know": [
        "That Konrad has already accepted his two-year censure completely without asking for pardon"
      ],
      "nested_tom": [
        "Brunner believes Martin Lindqvist never imagined an old retired professor would cross the Atlantic by wire"
      ]
    },
    "npc_claire_hargrove": {
      "knows": [
        "Meridian withdrew Massachusetts certification, triggering Thursday noon's 48-hour Dorchester heating default cliff",
        "Grant Halvorsen served her a $2M equity clawback complaint and faces Bern criminal fraud indictment",
        "Massachusetts's DPU Chair signaled willingness to fund an accredited zero-friction public municipal charter within 48 hours"
      ],
      "falsely_believes": [
        "Massachusetts municipal bond insurers will stay neutral once Meridian withdraws"
      ],
      "hides": [
        "Unexpected fierce relief trading a tainted corporate partnership for the hardest honest civic build of her career"
      ],
      "must_not_know": [
        "That private billing rival New England Billing Services is already lobbying Massachusetts legislators overnight to block the 48-hour public open-source charter in Chunk 09"
      ],
      "nested_tom": [
        "Hargrove believes Konrad must stay strictly off any Boston coding or charter salary so Bern's 72-hour consulate review cannot touch him"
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
        "Her SHA-256 checksum matched Basel's open 2021-2024 Page 17 hash digit-for-digit on the permanent Massachusetts record",
        "Grant Halvorsen signed wire voucher ZB-419 for $420,000 on November 14, 2025"
      ],
      "falsely_believes": [
        "The DPU commissioners can simply order Meridian to adopt the 78.6% open-exit charter this afternoon"
      ],
      "hides": [
        "Tears of pure exhausted craft pride held cleanly behind calm composure"
      ],
      "must_not_know": [
        "That Meridian's outside counsel is about to withdraw Massachusetts certification entirely in two hours, triggering a 48-hour municipal bond default"
      ],
      "nested_tom": [
        "Rachel believes Sarah Alvarez and Claire Hargrove just proved integrity can outlive corporate retaliation"
      ]
    },
    "npc_sarah_alvarez": {
      "knows": [
        "Konrad holds a live Massachusetts witness subpoena while bound by a two-year Swiss federal censure",
        "Meridian's HR letter is carefully drafted to chill Rachel without formally violating Chapter 149"
      ],
      "falsely_believes": [
        "Martin Lindqvist's Zurich lawyers will wait until next week to protest Konrad's Massachusetts subpoena"
      ],
      "hides": [
        "Respect for Konrad refusing to seek a cheap procedural quash"
      ],
      "must_not_know": [
        "That Lindqvist's Swiss counsel is already drafting an emergency Bern censure complaint this very afternoon"
      ],
      "nested_tom": [
        "Alvarez believes Claire Hargrove did not personally draft HR's petty non-disparagement warning"
      ]
    },
    "npc_daniel_kowalski": {
      "knows": [
        "Monday Nov 23 is locked for David Chen's spline defense and Monday Nov 30 for Konrad's sworn testimony",
        "Zero historical logs were sealed today"
      ],
      "falsely_believes": [
        "Meridian's board speaks with one voice behind Claire Hargrove"
      ],
      "hides": [
        "Admiration for Konrad staying strictly inside Bern's four compliance rails under pressure"
      ],
      "must_not_know": [
        "That Meridian CFO Grant Halvorsen is already preparing a board revolt if Hargrove refuses to bury the 2025 lineage"
      ],
      "nested_tom": [
        "Kowalski believes Claire Hargrove will show Konrad zero mercy on November 30 even if she respects his math"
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
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk_index": 1,
      "beat_range": "1-8",
      "time_span": "2026-10-15T19:30:00Z -> 2026-10-16T21:52:00Z (26h 22m, including +25h 5m strategic drift skip)",
      "summary": "Konrad's bespoke Montpelier coffee opening hooks Miriam's curiosity loop and draws Nora into a three-way status duel. Konrad plants two new layered triggers: trg_velvet_mirror_cadence (18h double-tap wager on Nora) and trg_honest_counterweight (24h candor compact on Miriam). Upstairs, Prof. Gert probes Konrad's spring 2025 Zurich gap using a closed reading room and signals his 48h Zurich registrar check. After a 25-hour strategic skip, Nora weaponizes Tobias's restricted archive keycard and double-taps her saucer in public; Konrad triggers both of Nora's scope exceptions right as Gert enters and compresses the Zurich transcript unlock to 06:00 UTC Saturday. On the foggy slate balcony, Konrad drops every parlor cue and confesses his deliberate Zurich gap, earning raw lucid intimacy from Miriam, until Tobias and Nora burst out holding Nora's restricted archive printout: Gert's sealed 2019 ethics-board reprimand and Konrad's confidential Basel trustee-override sponsorship letter."
    },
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 91,
      "timestamp": "2026-11-29T21:30:00Z",
      "scene_title": "Before the Oath",
      "player_input": "Advancing one day, one hour, and forty-five minutes to 9:30 PM Sunday inside our quiet top-floor Cambridge guesthouse room as freezing sleet taps the narrow brick-framed dormer twelve hours before my Monday morning Massachusetts subpoena oath, I close Bern's four-point unpaid-witness memorandum beside one glass of warm apple cider and set Beat Sixteen's creased white index card face-up under the bedside lamp. Letting go of cool European stoicism cleanly when Miriam lifts my chin from the legal notes and reminds me softly that facing Claire Hargrove's cross-examination on pages one through six does not mean shutting out the woman standing right beside me, I slide my palms warmly along her waist and draw her close.",
      "clean_script": "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT\n\nSleet ticks against narrow dormer glass. Miriam lifts Beat Sixteen's creased index card beside the lamp, laying her warm palms gently along Konrad's jaw.\n\nMIRIAM\nLook at this creased little card still riding in your coat pocket six weeks later: 'No parlor tricks. No scores kept. Still choosing the room.' You already know every word you owe Massachusetts tomorrow morning at ten o'clock, Konrad. You wrote pages one through six in autumn 2024, you paid your Bern censure without whining, and you did not write a single digit of Martin Lindqvist's page seventeen.\nSo stop rehearsing Claire Hargrove's cross-examination inside your chest and look straight at me instead. Twelve hours from now reporters can print whatever headline they like; tonight belongs strictly to the two of us.\n\nShe leans in slowly, pressing her warm mouth cleanly against his while her fingertips lace into the dark hair at his nape.\n\nMIRIAM\nYes... kiss me slowly like that, letting your breath settle warm against my lips before you trace down along my jaw and neck. Unbutton your wool overshirt and slide both hands cleanly under my soft cotton top onto the warmth of my waist and ribs.\nMmm... feel how easily you let go of Boston when your mouth rests right here along the warm curve of my collarbone? Pull me closer onto the quilt beside you, Konrad. No stoic glass between us, no courtroom clocks ticking over our heads, just your palms warm against my spine and my lips lingering across your throat.\n\nSoft wool and cotton fold quietly onto the cedar chest as lamplight warms their unhurried closeness beside the sleet-lit window.\n\nMIRIAM\nStay completely here with me in the quiet warmth, Konrad, skin flush against skin, slow breath matching mine while winter sleet stays locked outside the brick wall. Feel how steady my fingers stay along your shoulders when you stop guarding every flank by yourself. Tomorrow morning we drink dark Sumatran coffee, meet Tobias at seven-fifteen, and walk into that hearing room side by side with zero secrets left anywhere on earth. Tonight just kiss me deeper, hold me close against you, and let yourself be loved without armor."
    },
    {
      "beat_id": 92,
      "timestamp": "2026-11-30T07:15:00Z",
      "scene_title": "The Unpaid Chair",
      "player_input": "Cutting cleanly across a nine-hour-and-forty-five-minute overnight fade-to-black into pale icy Monday dawn at 7:15 AM inside the Cambridge guesthouse parlor, I pour fresh dark Sumatran coffee beside Miriam in her crisp winter wool scarf and open the door straight away as Tobias arrives off the early southbound express holding two stamped envelopes. Reading Bern's formal unpaid-witness clearance first and Prof. Gert's overnight PACER dispatch second without a trace of panic, I note calmly that if David Chen just hired a Boston federal white-collar proffer attorney to invoke the Fifth Amendment and point at my 2024 pages one through six, then telling the unadorned truth under Massachusetts oath in two hours and forty-five minutes becomes even more vital.",
      "clean_script": "FADE TO BLACK.\n\nINT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING\n\nPale winter sun crosses red brick roofs. Tobias sets two crisp envelopes beside dark Sumatran coffee as Miriam leans cleanly over Konrad's shoulder.\n\nTOBIAS\nGood morning, you two, and thank goodness for a dry train platform. Envelope one is Bern's formal midnight stamp: Swiss federal compliance officially rejected Martin Lindqvist's protest against your Massachusetts subpoena. You are cleared to take the ten AM witness chair strictly unpaid, strictly factual, with Bern's compliance officer dialed silently onto the public audio stream. Remember Daniel Kowalski's red line: one unsworn sentence advising Beacon Grid on commercial software design triggers an automatic five-year European bar.\nEnvelope two is why Prof. Gert stayed up past midnight in Montpelier. Last night at seven PM, Dr. David Chen fired his civil utility lawyers and retained Boston federal white-collar defense counsel Elliot Marcus. In plain English, Chen knows Monday's I-sub-three whiteboard slip exposed him to federal wire-fraud charges once Bern's grand-jury seal lifts tomorrow morning.\n\nMiriam lifts her coffee mug calmly, reading Prof. Gert's handwritten margin note beside the PACER sheet.\n\nMIRIAM\nLook at what Gert underlined in red ink at the bottom, Tobias: if David Chen pleads the Fifth Amendment at the DPU this afternoon to trade a federal proffer with Bern prosecutor Dr. Lukas Meier's Boston liaison, he has only two names left to offer them for leniency. Grant Halvorsen's November 2025 wire, and Konrad's autumn 2024 baseline pages one through six.\n\nTOBIAS\nExact match, Miriam. Which means when Claire Hargrove puts you in that chair at ten o'clock, Konrad, she is not just cross-examining you for Massachusetts commissioners or her board. Every syllable you swear under oath about pages one through six versus page seventeen goes straight into the federal transcript before Dr. Meier's seal lifts tomorrow morning.\n\nMIRIAM\nThen drink your coffee while it is hot, Konrad, and stop frowning at Elliot Marcus's name on Prof. Gert's sheet. Tell Massachusetts every harsh truth about pages one through six without flinching, leave page seventeen square on Martin Lindqvist's doorstep, keep both hands clean inside Bern's four compliance rails, and let Claire Hargrove see an unrigged man stand on his own two feet."
    },
    {
      "beat_id": 93,
      "timestamp": "2026-11-30T10:20:00Z",
      "scene_title": "Pages One Through Six",
      "player_input": "Advancing three hours and five minutes to 10:20 AM Monday inside the packed Massachusetts Department of Public Utilities hearing room as winter sunlight cuts across the stenographer's desk and Bern's compliance officer monitors the public audio stream silently from Switzerland, I raise my right hand under Massachusetts oath for zero witness fee with Daniel Kowalski seated ready beside me and Miriam watching steadily from row one. When Claire Hargrove places my own autumn 2024 Zurich baseline pages one through six in front of every Boston reporter in the room and drives hard at my two-year Swiss censure, I answer every factual question without blinking, dodging, or slipping one word into commercial consulting: confirming cleanly on the public record that I co-authored pages one through six, earned my October 2028 Bern censure for failing to halt their export, and that pages one through six contain zero step-three opt-out decay constant because k equals 0.142 exists exclusively on Martin Lindqvist's page seventeen.",
      "clean_script": "INT. MASSACHUSETTS DPU HEARING ROOM - MORNING\n\nPress pens scratch rapidly. Claire Hargrove steps to the podium holding Konrad's highlighted 2024 Swiss baseline.\n\nCLAIRE HARGROVE\nLet us keep the public record utterly unsentimental, Mr. Lindner, since two dozen Boston energy reporters are taking notes. Look at Exhibit M-Four in front of you: autumn 2024, Zurich Behavioral Institute, pages one through six, bearing your own mathematical notation and co-signature. Is it not true that you personally helped architect the social-gravity enrollment framework that Swiss federal regulators later censured you for two full years over?\nAnd is it not equally true that you only came forward with your hashed binder in October after Martin Lindqvist tried to use Zurich's institutional leverage against your colleagues in Vermont, leaving Massachusetts regulators to wonder whether your entire critique of Beacon Grid is merely an old Swiss academic feud dressed up in public-interest robes?\n\nDaniel Kowalski taps his mic cleanly as Konrad answers under oath.\n\nDANIEL KOWALSKI\nObjection only as to scope if counsel asks Mr. Lindner for commercial design advice on Beacon Grid, Madam Chair, per our Bern unpaid-witness stipulation. On factual authorship of 2024 pages one through six and the October twenty-first Bern hash, the witness answers completely without a single privilege claim.\n\nHush settles across the chamber as Konrad owns pages one through six cleanly.\n\nCLAIRE HARGROVE\nNo excuses, no soft adjectives, and zero commercial advice for Bern's compliance monitor to flag on that audio bridge. Every line of pages one through six owned openly on Massachusetts tape, your two-year censure accepted without complaint, and zero step-three decay exponent anywhere inside those six pages. Madam Chair, Meridian has no further questions for Mr. Lindner.\n\nClaire shuts her binder, eyes locking onto a charcoal-coated executive entering the rear oak doors.\n\nTOBIAS\nLook behind the press bench, Miriam, Konrad. Charcoal coat with two outside corporate litigators beside him: that is Meridian Chief Financial Officer Grant Halvorsen, and he did not walk into a Massachusetts DPU chamber at eleven o'clock to applaud seventy-eight-point-six percent. Stay sharp during afternoon recess, because that board packet under his arm is aimed straight at Claire Hargrove."
    },
    {
      "beat_id": 94,
      "timestamp": "2026-11-30T15:50:00Z",
      "scene_title": "The Board Revolt",
      "player_input": "Advancing five hours and thirty minutes to 3:50 PM during Monday's tense afternoon recess inside the Boston DPU granite corridor as dusk clouds thicken over the city, I stand quietly ten feet down the marble rail beside Miriam, Nora, Tobias, and Rachel Solis without stepping into Meridian's internal board confrontation or offering a single word of commercial advice under Bern's strict rules. Watching cleanly as Meridian CFO Grant Halvorsen steps directly into Claire Hargrove's path with two outside corporate litigators to serve her a five o'clock removal ultimatum right as Boston federal defender Elliot Marcus hands the clerk Dr. David Chen's formal Fifth Amendment proffer notice, I witness Claire Hargrove reach her irreversible Season Two crucible seventeen hours before Bern's grand-jury seal lifts.",
      "clean_script": "INT. MASSACHUSETTS DPU GRANITE CORRIDOR - LATE AFTERNOON\n\nDusk rain streaks tall corridor windows. Grant Halvorsen slides a stamped board resolution straight across Claire Hargrove's briefcase as federal counsel Elliot Marcus files a sealed sheet at the clerk's rail.\n\nGRANT HALVORSEN\nRead paragraph three calmly, Claire, without turning this hallway into theater. Four of five outside directors signed this resolution at three o'clock. Either you file our emergency motion before five PM excluding Saturday's library sandbox as unauthorized and moving to quash Bern's Boston server turnover, or your General Counsel authority terminates at five-zero-one and your two-million-dollar equity clawback triggers for breach of fiduciary loyalty.\nI hired you out of the Attorney General's office to steer Meridian past regulatory storms, not to hand our Dorchester contract to a censured Swiss theorist and an unemployed whistleblower. Choose your career before five.\n\nClaire glances once toward Elliot Marcus's stamped Fifth Amendment notice at the clerk's rail, her voice icy and utterly unhurried.\n\nCLAIRE HARGROVE\nLook six feet to your left, Grant. That is Elliot Marcus filing David Chen's Fifth Amendment invocation so Chen can trade a federal criminal proffer with Dr. Lukas Meier's Boston liaison before nine o'clock tomorrow morning. You did not hire me to steer past a storm; you hired my bar license in March to hide a November 2025 Zurich licensing wire you signed four months before I walked through Back Bay's door.\nKeep your two-million-dollar clawback threat and keep your five o'clock resolution. I am NOT burying seventy-eight-point-six percent, and I am NOT filing a false motion to quash Bern's servers. Tomorrow morning at nine o'clock, when Bern's grand-jury seal lifts, I will stand right inside that chamber and put the truth on the record myself.\n\nHalvorsen buttons his charcoal coat smoothly, his voice dropping to a quiet boardroom chill.\n\nGRANT HALVORSEN\nThen you are stripped of Meridian counsel authority at five-zero-one, Claire, and outside counsel files Meridian's formal Massachusetts withdrawal notice the minute Basel opens its mouth tomorrow. Let us see how warm Dorchester stays on Thursday when nobody holds the municipal bond line.\n\nNORA\nDid you hear what he just threatened, Konrad, Rachel? If Halvorsen withdraws Meridian's Massachusetts certification tomorrow morning to dodge Bern's lineage audit, the municipal bond insurer drops Dorchester's sixty thousand heating rebates in forty-eight hours. Seventeen hours until December first."
    },
    {
      "beat_id": 95,
      "timestamp": "2026-12-01T09:05:00Z",
      "scene_title": "The Seal Lifts",
      "player_input": "Advancing seventeen hours and fifteen minutes to 9:05 AM Tuesday, December first inside the packed Massachusetts Department of Public Utilities hearing room five minutes after Dr. Lukas Meier's fourteen-day Bern Grand-Jury Seal expires across the Atlantic at fifteen hundred Central European Time, I remain completely seated behind the public observer rail beside Miriam and Tobias with zero commercial commentary and zero theatrics. Watching every thread from Beat One and Beat Eighteen lock together in plain daylight as Dr. Helene Keller's live Basel audio bridge opens, Rachel Solis breaks the wax seal on her SHA-256 checksum beside Sarah Alvarez, Nora lays Elm City Cohort A beside Basel's wire ledger, and Claire Hargrove steps forward as a private Massachusetts counselor carrying Saturday's 78.6-percent open charter, I let the open record speak without a single hidden cue.",
      "clean_script": "INT. MASSACHUSETTS DPU HEARING ROOM - MORNING\n\nDecember first light floods the packed chamber as Dr. Helene Keller's Basel bridge clicks live.\n\nDR. HELENE KELLER (OVER SPEAKER)\nMadam Chair, Dr. Helene Keller speaking from Basel strictly on the open international record, noting again that Basel holds zero financial or academic affiliation with Mr. Konrad Lindner prior to October 2028. At fifteen hundred Swiss time, Bern's fourteen-day grand-jury seal expired. Pursuant to Basel's restitution oath and Beat Eighteen's 2021 through 2024 co-funding archive, I am entering Zurich's complete American export licensing ledger: wire voucher ZB-419, dated November fourteenth, 2025, transferring four hundred and twenty thousand dollars for 'Zurich Legacy Opt-Out Module version two-point-four,' bearing the personal authorization signature of Meridian Civic Labs CFO Grant Halvorsen.\n\nNora lays Elm City's Cohort A ledger onto the projector beside Basel's voucher.\n\nNORA\nComplete unbroken mathematical chain on one screen, Madam Chair: Martin Lindqvist's Page Seventeen decay formula licensed by Grant Halvorsen on November fourteenth, 2025; deployed quietly into Elm City Cohort A on February third, 2026 at nine-point-four percent; then amplified into Boston's Beacon Grid by Dr. David Chen on April fourteenth while every opt-out denominator stayed hidden under trade-secret stamps.\n\nRachel Solis breaks her wax seal beside Sarah Alvarez, checking twelve hex digits.\n\nRACHEL SOLIS\nCheck the final twelve hex digits of my November eighteenth SHA-256 checksum against Dr. Keller's open Basel hash, Madam Chair: exact digit-for-digit match on k equals zero-point-one-four-two-zero across Beacon Grid's step-three manual opt-out screen, zero customer identities exposed, and zero client code removed. My residual table is reconciled completely against Basel's open 2021 through 2024 dataset, and my duty as a statistician is finished in daylight.\n\nClaire Hargrove rises at the public bar holding Saturday's 78.6-percent open charter.\n\nCLAIRE HARGROVE\nMadam Chair, for the permanent record, I formally resigned my partnership and General Counsel appearance for Meridian Civic Labs at five o'clock yesterday after refusing to conceal wire voucher ZB-419 or suppress Saturday's public library simulation. As an officer of the Massachusetts bar and former Assistant Attorney General, I certify that Exhibit S-One, Ms. Hale and Dr. Solis's seventy-eight-point-six-percent zero-friction charter, proves Dorchester's sixty thousand households never needed Zurich's wall to stay warm through December."
    },
    {
      "beat_id": 96,
      "timestamp": "2026-12-01T11:30:00Z",
      "scene_title": "The Midpoint Price",
      "player_input": "Advancing two hours and twenty-five minutes to 11:30 AM Tuesday, December first inside the crowded Boston DPU granite corridor right after Meridian Civic Labs' replacement counsel formally files withdrawal from Massachusetts utility certification and triggers the municipal bond insurer's forty-eight-hour default clock for Dorchester's sixty thousand winter heating rebates, I stand completely steady beside Miriam and Tobias as a federal mutual-legal-assistance courier hands me a stamped Bern Material Witness and Censure-Review Summons triggered by David Chen's criminal proffer. Absorbing every irreversible cost cleanly without blinking as Nora reads New Haven's notice dissolving her doctoral committee and unemployed Claire Hargrove walks up carrying both her two-million-dollar clawback suit and Saturday's 78.6-percent open charter, I hold my ground at the exact midpoint of Season Two.",
      "clean_script": "INT. MASSACHUSETTS DPU GRANITE CORRIDOR - LATE MORNING\n\nCold December sun glints across marble. Daniel Kowalski holds Meridian's blue withdrawal stamp while a federal courier hands Konrad a Swiss red-bordered summons.\n\nDANIEL KOWALSKI\nTake a hard breath, everyone, because the real price of December first just hit the floor all at once. First, Meridian Civic Labs formally withdrew its Massachusetts utility certification ten minutes ago, which closes the corporate lineage dispute and simultaneously triggers the municipal bond insurer's forty-eight-hour default clause: at noon Thursday, December third, sixty thousand Dorchester and Roxbury households drop straight off automatic heating rebates unless an accredited public consortium certifies an open-source transition charter in forty-eight hours.\nSecond, read that red-bordered courier envelope in your hand, Mr. Lindner: Bern's grand jury just indicted both Martin Lindqvist and Grant Halvorsen for transatlantic commercial fraud, AND because Dr. David Chen's federal proffer blamed your autumn 2024 pages one through six as the 'unlicensed foundational kernel,' prosecutor Dr. Lukas Meier just served you a compulsory seventy-two-hour Swiss Material Witness and Censure-Review Summons at the Boston Consulate threatening a permanent European research bar unless Basel's primary archive clears those six pages by Friday.\n\nNora lifts her eyes from her phone screen, pale and razor-still beside Rachel Solis.\n\nNORA\nAdd hammer number three straight off New Haven's registrar email: David Chen resigned his professorship an hour ago ahead of federal charges, which formally dissolved my doctoral dissertation committee six months before graduation unless an outside chair certifies my open-denominator audit. Nobody walks out of December first unscathed.\n\nClaire Hargrove walks up holding her resigned briefcase and Saturday's 78.6-percent charter, meeting Konrad, Miriam, Nora, Rachel, and Tobias levelly.\n\nCLAIRE HARGROVE\nGrant Halvorsen served my two-million-dollar clawback complaint twenty minutes ago, so none of us has a corporate roof left overhead. Yet Massachusetts's DPU Chair just whispered off the bench that if an accredited public-interest coalition builds a clean, zero-friction municipal heating charter using Ms. Hale's seventy-eight-point-six-percent design and Dr. Solis's clean code before noon Thursday, the Commonwealth will fund Dorchester's winter line directly.\n\nMIRIAM\nForty-eight hours to keep sixty thousand Dorchester kitchens warm without a single hidden friction wall, seventy-two hours until Bern's consulate summons tests Konrad's 2024 pages for good, and an open audit to save Nora's doctorate. Pick up your coats, all of you. Season Two just stopped being an audit and became a build."
    }
  ]
}
```

---

## 3. Season 2 Act II Settled Ledger & Act III Launchpad (Entering Beat 97)

- **Cumulative Status:** **96 cumulative beats** (`2026-10-15T19:30:00Z` -> `2026-12-01T11:30:00Z`, 47 days across Season 1 + Season 2 Acts I-II).
- **Permanent Irreversible Costs Still Honored 100% (NEVER Retcon):**
  1. **Konrad Lindner (`pc_konrad`):** Two-year Swiss federal censure legally binding through **October 2028**; Alder Ridge campus ban & `obj_konrad_appeal_waiver` permanent; survived Monday's sworn Massachusetts DPU cross-examination strictly unpaid and zero consulting remarks under Bern's live compliance monitor. **New Act II Midpoint Cost:** Just served `obj_bern_material_witness_summons` — a compulsory **72-hour Swiss Material Witness & Censure-Review Summons** at the Boston Swiss Consulate (deadline **Friday, Dec 4**) triggered by David Chen's criminal proffer blaming 2024 Pages 1-6, threatening a permanent European research bar unless Basel's primary 2024 manuscript clears those six pages.
  2. **Miriam Hale (`npc_miriam`):** Stowe grant reinstated in full; **ZERO active triggers on Miriam**; beat back New Haven's recycled Beat 1-2 smear with June 2026 notarized Stowe affidavits and co-proved **78.6% zero-friction urban Dorchester retention** (`obj_open_sandbox_report`) beside Rachel Solis, Nora, and Claire.
  3. **Prof. Gert (`npc_prof_gert`):** Emeritus pension supplement permanently forfeited; zero-dollar Honorary Senior Fellow in Montpelier; caught both New Haven's Beat 1-2 AARC pull and David Chen's Sunday federal PACER substitution.
  4. **Tobias Marsh (`npc_tobias`):** Clean Vermont Bar standing; **offered the Burlington appellate clerkship** (Beat 86); handed Massachusetts DPU litigation cleanly to licensed public-utility counsel **Daniel Kowalski** (age 51).
  5. **Nora Lindholm (`npc_nora`):** Declined $115k Belmont Chair; unlocked Elm City's 40 blacked-out columns on exact Day 10 (Fri Nov 27) exposing Feb 3, 2026 Cohort A friction. **New Act II Midpoint Cost:** Dr. David Chen resigned from New Haven ahead of federal indictment, **formally dissolving Nora's doctoral dissertation committee** six months before graduation unless an outside chair certifies her open-denominator replication audit.
  6. **Claire Hargrove (`npc_claire_hargrove`, age 41):** Overrode Meridian HR to release Rachel's $28k Q4 bonus vest, ran the open BPL sandbox achieving 78.6%, rejected CFO Grant Halvorsen's $2M fiduciary clawback ultimatum, formally resigned her Meridian General Counsel partnership on the DPU record Dec 1, and joined the **48-hour open Dorchester heating charter sprint** (facing Halvorsen's $2M clawback suit).
  7. **Rachel Solis (`npc_rachel_solis`, age 34):** Represented by Cambridge Chapter 149 counsel **Sarah Alvarez** (age 44); dismantled David Chen's I-sub-three whiteboard spline live (Beat 87), proved 78.6% zero-friction urban retention (Beat 90), and formally matched her wax-sealed SHA-256 checksum digit-for-digit against Basel's open 2021-2024 Page 17 hash (`k = 0.1420`) on Dec 1 (Beat 95), cleanly expiring `trg_residual_craft_conscience`.
  8. **Antagonists Entering Act III:** **Grant Halvorsen** (age 55, Meridian CFO/co-founder) exposed by Basel wire voucher ZB-419 ($420k Nov 14, 2025), withdrew Meridian from Massachusetts certification (triggering Thursday Dec 3 noon's **48-hour Dorchester heating default cliff**), served Claire's $2M clawback, and just got **indicted by Bern's grand jury** alongside Martin Lindqvist; **Dr. David Chen** (age 47) resigned New Haven and invoked Fifth Amendment silence under Boston federal counsel Elliot Marcus to cut a criminal proffer targeting both Halvorsen and Konrad's 2024 Pages 1-6.
- **Exact Four Remaining Season 2 Conditional Triggers Entering Chunk 09 (Beats 97-112):**
  1. **`trg_bern_restitution_ledger` (`active`, fired Beat 95, target: `npc_helene_keller`):** Unsuppressed Dec 1 after Bern's grand-jury seal lifted; active until Bern's 90-day restitution audit closes publicly (Basel's primary 2024 archive is key to Konrad's 72h consulate review).
  2. **`trg_open_denominator_compact` (`active`, fired Beats 89 & 95, target: `npc_nora`):** Unsuppressed Nov 27 after Suffolk's order expired; active until Nora publishes her full unredacted public-interest opt-out replication audit (and rebuilds her doctoral committee).
  3. **`trg_winter_heat_compact` (`active`, fired Beats 88 & 95, target: `npc_claire_hargrove`):** Active & driving Chunk 09's **48-hour Dorchester winter heating build** before Thursday, Dec 3 at 12:00 PM noon!
  4. **`trg_belmont_attribution_snare` (`suppressed` via Exception #1 Fifth Amendment proffer Beat 94, target: `npc_david_chen`).**
- **Explicitly Expired in Chunk 08:** `trg_residual_craft_conscience` (Beat 95) and `trg_sanitized_lineage_clause` (Beat 96).
