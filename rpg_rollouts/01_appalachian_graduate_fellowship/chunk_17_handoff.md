# Subagent Rollout Handoff Pack — Chunk 17

- **Scenario:** `appalachian_graduate_fellowship` — *The Alder Ridge Seminar*
- **Beat Window:** Beat `225` → Beat `240` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-03-19T17:15:00Z` (Friday, Mar 19, 2027 — 05:15 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_17_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `18`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 224)

```json
{
  "scenario_id": "appalachian_graduate_fellowship",
  "next_beat_id": 225,
  "current_clock_iso": "2027-03-19T17:15:00Z",
  "current_day_label": "Friday, Mar 19, 2027 — 05:15 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_monograph_open_referee_clause",
      "name": "The Open Referee Replication Rule",
      "status": "active",
      "targets": [
        "npc_nora"
      ],
      "alert": "TIMER_TICKING (2.58h / 168.0h)",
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
      "alert": "TIMER_TICKING (24.75h / 336.0h)",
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
    },
    {
      "trigger_id": "trg_actuarial_solvency_denominator_oath",
      "name": "The Chapter 176J Aggregate Denominator Rule",
      "status": "active",
      "targets": [
        "npc_martha_delgado"
      ],
      "alert": "TIMER_TICKING (24.75h / 120.0h)",
      "condition": "Whenever a state-subsidized Massachusetts health-plan vendor such as Northstar Actuarial Group claims a clinical-adherence copay tiering model saves $62M in public premiums while refusing to file aggregate zero-PII tier-migration denominators under Chapter 176J Section 6(b) actuarial rate review, Chief Examiner Martha Delgado's twenty-four-year statutory solvency pride compels her to suspend routine trade-secret deference and order a binding aggregate zero-PII Migration-vs-Savings Actuarial Verification before May 1 rate certification.",
      "exceptions": [
        "Strictly suspended if any party attempts to inspect individual patient HIPAA medical records or if Massachusetts's Utility Audit Board oversteps Chapter 176J statutory boundaries without DOI lead authority",
        "Strictly barred from soliciting or paying consulting fees to Konrad Lindner prior to October 2028"
      ],
      "hard_invariants": [
        "Martha Delgado exercises exclusive Massachusetts Division of Insurance statutory authority under strict HIPAA zero-PII law",
        "Cannot be dissolved until Northstar Actuarial Group either reconciles its aggregate non-response copay-tier revenue against actual clinical ER savings on the open DOI record or withdraws its adherence-tier surcharge rider"
      ],
      "intensity_driver": "section_6b_6_8_percent_variance_and_salaried_cohort_mismatch"
    },
    {
      "trigger_id": "trg_hospital_stop_loss_daylight_oath",
      "name": "The Hospital Stop-Loss Solvency Clause",
      "status": "active",
      "targets": [
        "npc_victor_castellano"
      ],
      "alert": "TIMER_TICKING (24.75h / 168.0h)",
      "condition": "Whenever a commercial actuarial or reinsurance vendor such as Northstar Actuarial Group invokes a confidential stop-loss credit corridor or selective rebate to coerce Massachusetts regional hospital networks into threatening an 11.8% mid-year Health Connector rate hike rather than proving real emergency-room cost reductions, Baystate CEO Victor Castellano's twenty-two-year safety-net hospital stewardship compels him to put Baystate's unredacted zero-PII aggregate ER-admission versus stop-loss ledger onto Chief Examiner Martha Delgado's open Chapter 176J docket and break ranks with Northstar's joint rate-hike cartel.",
      "exceptions": [
        "Suspended if Massachusetts DOI fails to deliver a lawful Chapter 176J interim state reinsurance bridge protecting Baystate's $34M safety-net stop-loss exposure and $19.2M ER shortfall",
        "Strictly barred from exposing individual HIPAA patient medical records or retaining or paying Konrad Lindner prior to October 2028"
      ],
      "hard_invariants": [
        "Victor Castellano acts strictly to protect Baystate Regional's safety-net patients and nurses' payrolls under Massachusetts public hospital solvency law",
        "Cannot be dissolved until Baystate's $34M stop-loss corridor is lawfully shielded outside Northstar Holdings coercion and Northstar's adherence-tier surcharge cartel is broken"
      ],
      "intensity_driver": "northstar_6m_hush_rebate_and_34m_stop_loss_corridor_coercion"
    },
    {
      "trigger_id": "trg_editorial_board_open_forum_standard",
      "name": "The Open-Forum Peer-Review Standard",
      "status": "active",
      "targets": [
        "npc_bernard_kowalczyk"
      ],
      "alert": "TIMER_TICKING (2.58h / 240.0h)",
      "condition": "Whenever commercial litigation threats or coordinated advisory-board resignations attempt to censor or postpone mathematically verified chapters of a university-press monograph by weaponizing an author's separate, already-adjudicated external disciplinary sanction such as Konrad Lindner's intact October 2028 Bern censure, NEUP Editorial Board Chair Prof. Bernard Kowalczyk's thirty-year academic-publishing conscience compels him to defend an unredacted Open Named Peer-Review Forum publishing verified chapters alongside signed mathematical counter-critiques in full daylight.",
      "exceptions": [
        "Suspended if an independent MIT or Six-University mathematical verifier uncovers a reproducible derivation flaw inside Chapters 3-4",
        "Strictly barred if Konrad Lindner claims Swiss institutional clearance, alters his October 2028 Bern censure, or accepts personal press royalties or consulting fees prior to October 2028"
      ],
      "hard_invariants": [
        "Prof. Bernard Kowalczyk acts strictly to safeguard university-press neutrality and fearless empirical peer review, never as Konrad Lindner's personal champion",
        "Cannot be dissolved until the 10-day Open Named Peer-Review Forum closes cleanly on mathematical merits and Chapters 3-4 clear final unredacted print lock"
      ],
      "intensity_driver": "page_118_certified_confidentiality_breach_and_two_paid_advisor_resignations"
    }
  ],
  "entities_folded_state": {
    "pc_konrad": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "cambridge_guesthouse_parlor",
        "emotional": "austere_electric_stillness -> lucid_unarmored_act_iii_readiness",
        "cover_intact": true,
        "knowledge_gained": "twin_season_4_act_iii_clocks_locked_monday_march_29_us_district_court_erisa_and_cms_1332_plus_10_day_neup_open_forum_duel_with_ferrara"
      }
    },
    "npc_miriam": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "cambridge_guesthouse_parlor",
        "age": 25,
        "role": "anthropology_phd_fellow",
        "emotional": "bright_clear_eyed_poise -> radiant_grounded_act_iii_certainty",
        "trust_in_konrad": "wholly_free_mutual_adult_belonging_with_zero_active_triggers",
        "cognitive_beliefs": "confirms_attraction_is_authentic_chosen_meaning_not_engineered_appetite",
        "knowledge_gained": "consortium_900k_offer_contains_page_3_model_stability_annex_masking_raw_dropout_denominators",
        "physiological": "warm_even_breath_and_soft_pulse_against_konrad_under_amber_lamp",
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
        "emotional": "clipped_restrained_impatience -> hot_bristling_friction",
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
        "location": "montpelier_corner_cafe",
        "age": 26,
        "role": "law_fellow_confidant",
        "emotional": "disciplined_off_clock_departure -> warm_grounded_jurist_pride",
        "cognitive_beliefs": "notices_unusual_intimacy_and_tension_between_miriam_and_konrad",
        "knowledge_gained": "cbp_flagged_basel_pouch_under_zurich_article_80_alert_holding_until_1230pm_without_consular_clarification",
        "social_relational": "absolute_zero_contact_first_circuit_firewall_locked_upon_us_district_court_filing"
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
        "lighting": "crisp_early_march_sunlight_across_municipal_oak",
        "atmosphere": "twin_season_4_responses_landing_three_weeks_after_brussels",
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
        "emotional": "stung_controlled_poise -> razor_statutory_clarity",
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
        "knowledge_gained": "baystate_q4_er_admissions_jumped_14_6_percent_under_northstar_65_dollar_copay_tier",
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
        "lighting": "amber_bedside_lamp_against_starlit_cambridge_dormer_glass",
        "atmosphere": "deep_unhurried_consensual_adult_closeness_after_courthouse_storm",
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
        "emotional": "flinty_veteran_poise -> stark_federal_battle_alertness",
        "knowledge_gained": "northstar_filed_us_district_court_erisa_complaint_march_29_and_cms_1332_waiver_petition",
        "cognitive_beliefs": "confirms_northstar_6_8_percent_tier_variance_exceeds_section_6b_threshold_and_requires_aggregate_migration_audit"
      }
    },
    "npc_julian_ferrara": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ma_doi_hearing_room",
        "age": 46,
        "role": "chief_actuary_and_cofounder_northstar_actuarial_group_fsa",
        "emotional": "icy_controlled_calculation -> razor_defensive_escalation",
        "knowledge_gained": "baystate_broke_three_hospital_cartel_requiring_federal_erisa_escalation_backup",
        "cognitive_beliefs": "genuinely_believes_non_response_tier_cross_subsidies_prevent_a_14_percent_public_premium_collapse"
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
        "lighting": "golden_late_friday_march_sun_across_cambridge_parlor_oak",
        "atmosphere": "season_4_act_ii_finale_locking_twin_march_29_clocks"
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
        "lighting": "late_monday_march_sun_through_cambridge_library_glass",
        "atmosphere": "dual_front_pre_trial_tension_and_editorial_friction"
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
        "emotional": "stern_fiduciary_conviction -> sharp_cross_examining_focus"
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
        "functional_or_digital_state": "signed_double_blind_anonymity_waiver_registering_ferrara_as_named_opponent_1_with_40_page_actuarial_elasticity_rebuttal_for_march_29_forum"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_miriam": {
      "knows": [
        "She remains 100% trigger-free (active_miriam_triggers: [])",
        "Judge Cho denied Northstar's state ERISA stay, Baystate broke the 3-hospital cartel backed by Massachusetts's stabilization pool, and NEUP voted 7-to-6 retiring Park's Bylaw 7 trigger",
        "Both U.S. District Court ERISA and NEUP's Open Forum against Julian Ferrara's 40-page rebuttal lock onto Monday March 29"
      ],
      "falsely_believes": [
        "None; clear-eyed readiness entering Act III"
      ],
      "hides": [
        "Quiet radiant pride at how uncorrupted every ally and every permanent boundary remains across 224 beats"
      ],
      "must_not_know": [
        "What final federal motion or editorial counter-play Ferrara will drop inside the ten days leading to March 29"
      ],
      "nested_tom": [
        "Miriam knows Konrad enters the 10-day mathematical duel wholly unarmored, wholly honest, and wholly free"
      ]
    },
    "npc_prof_gert": {
      "knows": [
        "Chapter 176J Section 6(b) requires aggregate zero-PII tier-migration filings whenever variance exceeds 2.5%",
        "Rachel's $29.4M jump equals 6.8% variance",
        "His Emeritus pension stays permanently forfeited"
      ],
      "falsely_believes": [
        "Section 6(b) alone will settle Boston's jurisdictional fight cleanly under state law"
      ],
      "hides": [
        "Quiet deep joy proving an unpaid Montpelier desk still matters in Boston"
      ],
      "must_not_know": [
        "That Northstar will invoke federal ERISA preemption against Martha Delgado at the end of Act I"
      ],
      "nested_tom": [
        "Gert believes Claire learned the exact lesson from Gordon Bates about letting sovereign officials hold the pen"
      ]
    },
    "npc_nora": {
      "knows": [
        "Ferrara's page 22 rests on a synthetic 'symmetric shift-worker adherence elasticity' assumption contradicted by Baystate's 14.6% ER surge and Worcester/Lowell's 81.2% baseline",
        "March 29 at 5:00 PM closes the 10-day Open Named Peer-Review Forum"
      ],
      "falsely_believes": [
        "Disproving page 22 will immediately settle Ferrara's rebuttal without him firing back a second empirical layer"
      ],
      "hides": [
        "Fierce intellectual excitement heading into the cleanest open-math duel of her young career"
      ],
      "must_not_know": [
        "How Ferrara will attempt to cross-cite his NEUP mathematical rebuttal directly inside U.S. District Court on March 29"
      ],
      "nested_tom": [
        "Nora knows Kowalczyk's independent verifiers will judge purely on four-decimal truth"
      ]
    },
    "npc_tobias": {
      "knows": [
        "Judge Morales signed his First Circuit federal background packet this morning",
        "He gave zero legal opinions and stayed strictly within off-clock statute delivery"
      ],
      "falsely_believes": [
        "Chapter 176J will keep him wholly out of Boston's spring docket"
      ],
      "hides": [
        "Warm quiet pride keeping his clerkship firewall spotless while still helping old friends read public law"
      ],
      "must_not_know": [
        "That Nora just matched Referee B's alpha_m macro to Julian Ferrara"
      ],
      "nested_tom": [
        "Tobias believes Claire will read Chapter 176J cover to cover before facing Martha Delgado"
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
        "Judge Cho upheld Section 6(b) cleanly under Rutledge",
        "Northstar just entered First Circuit federal territory, requiring absolute zero contact with Tobias Marsh",
        "Monday March 29 is the new federal court clock"
      ],
      "falsely_believes": [
        "Prof. Bernard Kowalczyk's NEUP board already holds a clear majority for Open Review after Judge Cho's ruling"
      ],
      "hides": [
        "Quiet awe at how ruthless and composed Julian Ferrara remains under pressure"
      ],
      "must_not_know": [
        "That Dr. Evelyn Park's NEUP board whip count is deadlocked 6 to 6 heading into tomorrow morning"
      ],
      "nested_tom": [
        "Claire believes keeping Tobias 100% isolated protects both his federal clerkship and their own credibility"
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
        "Evening/overnight shift-working adults bumped to $65 copays dropped refills 22% and raised Q4 ER admissions",
        "Worcester and Lowell voluntary reminders achieved 81.2% adult refill completion",
        "Zero HIPAA PII was accessed"
      ],
      "falsely_believes": [
        "Proving Ferrara's $62M model actually increased Q4 ER visits will force Northstar to settle cleanly with Martha Delgado"
      ],
      "hides": [
        "Exhausted, razor-bright pride after an all-night regression run beside Nora"
      ],
      "must_not_know": [
        "That Ferrara has federal ERISA preemption and a 3-hospital 11.8% rate-hike warning waiting in reserve"
      ],
      "nested_tom": [
        "Rachel believes Julian Ferrara's own actuarial ego will snap the second he sees his $62M model proved backward on public record"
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
        "Governor's budget counsel signed Baystate's Chapter 176J State Reinsurance Stabilization Pool",
        "A second hospital network CEO quietly contacted Castellano asking for Rachel's 14.6% ER table",
        "Northstar's CMS 1332 Appendix C recycled the disproved 2024 salaried tech/finance baseline"
      ],
      "falsely_believes": [
        "Julian Ferrara will stay strictly focused on federal court and CMS rather than stepping personally into NEUP's academic peer-review forum"
      ],
      "hides": [
        "Quiet veteran satisfaction watching Massachusetts's statutory integrity outlast corporate coercion"
      ],
      "must_not_know": [
        "That Ferrara is signing a written waiver of double-blind anonymity tonight to register as NEUP's Named Mathematical Opponent #1"
      ],
      "nested_tom": [
        "Delgado believes Claire and Rachel gave the AG's federal team a devastating CMS rebuttal"
      ]
    },
    "npc_julian_ferrara": {
      "knows": [
        "Judge Cho is about to deny the state-court ERISA stay at 11:25 AM",
        "Castellano just put his $6M Worcester rebate onto sworn Massachusetts court record"
      ],
      "falsely_believes": [
        "Removing straight to U.S. District Court and filing a CMS 1332 Innovation Waiver will lock Massachusetts out before May 1"
      ],
      "hides": [
        "Signals his lead federal counsel during recess to prepare immediate corridor service the instant Cho's gavel falls"
      ],
      "must_not_know": [
        "That Prof. Gert is about to catch Northstar's exact 2024 salaried-cohort flaw buried inside its CMS 1332 Waiver filing too"
      ],
      "nested_tom": [
        "Ferrara knows Tobias Marsh's First Circuit clerkship firewall locks Marsh completely out once this hits U.S. District Court"
      ]
    },
    "npc_victor_castellano": {
      "knows": [
        "Baystate's $34M safety-net corridor is backed in ink by Massachusetts's Chapter 176J stabilization pool",
        "A second hospital network CEO just reached out privately"
      ],
      "falsely_believes": [
        "Northstar Holdings will quietly back off once the stabilization pool is announced"
      ],
      "hides": [
        "Immense relief calling his Springfield CFO tonight with nurses' payrolls secure"
      ],
      "must_not_know": [
        "That Julian Ferrara is simultaneously preparing a 40-page technical rebuttal for NEUP's open forum"
      ],
      "nested_tom": [
        "Castellano respects Martha Delgado completely for honoring her Worcester commitment"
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
        "The board passed the Open Named Peer-Review Forum Mandate 7-to-6",
        "Julian Ferrara waived anonymity in writing and registered as Named Mathematical Opponent #1 with a 40-page rebuttal",
        "The 10-day forum closes Monday March 29 at 5:00 PM"
      ],
      "falsely_believes": [
        "Ferrara's 40-page rebuttal is strictly clean MIT solvency math without hidden synthetic assumptions"
      ],
      "hides": [
        "Genuine exhilaration seeing a real high-level scholarly duel unfold in daylight under his chair"
      ],
      "must_not_know": [
        "What specific empirical assumption inside Ferrara's 40-page treatise will collide with Baystate and Worcester's real numbers in Act III"
      ],
      "nested_tom": [
        "Kowalczyk knows Konrad and Nora welcome an honest open-forum test far more than anonymous smears"
      ]
    },
    "npc_patricia_brennan": {
      "knows": [
        "Konrad waived 100% of personal royalties before Oct 2028 into public escrow and accepted signed mathematical rebuttal",
        "Delgado's certified Page 118 slip proves commercial breach",
        "She still votes NO honestly out of endowment caution"
      ],
      "falsely_believes": [
        "All six deferral votes might pull one undecided member before Chair Kowalczyk votes"
      ],
      "hides": [
        "Genuine reluctant respect for Konrad waiving royalties without a trace of self-pity"
      ],
      "must_not_know": [
        "That NEUP General Counsel is already receiving an overnight written waiver from Julian Ferrara in the outer corridor"
      ],
      "nested_tom": [
        "Brennan knows Kowalczyk is about to break a 6-to-6 tie if the roll holds"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 219,
      "timestamp": "2027-03-17T08:20:00Z",
      "scene_title": "Six to Six",
      "player_input": "Cutting cleanly across a ten-hour-and-five-minute overnight fade-to-black into frost-sharp Wednesday morning at 8:20 AM, March seventeenth inside our sunlit Cambridge guesthouse parlor, I pour fresh Briggs dark Sumatran coffee beside the face-up paper receipt, Beat Sixteen's creased white index card, Judge Cho's folded ruling, and my intact October 2028 Bern censure slip as Miriam joins me in her warm cream cardigan. Stepping two paces back from the parlor table cleanly the instant Claire Hargrove, Dr. Rachel Solis, and Dr. Nora Lindholm walk in carrying urgent morning messages from Springfield and NEUP, I put both Victor Castellano and Dr. Evelyn Park straight onto speaker without flinching.",
      "clean_script": "FADE TO BLACK.\n\nINT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING\n\nCrisp Wednesday sunlight flashes across wet Cambridge brick. Wearing her thick cream wool cardigan, Miriam sets steaming dark Sumatran mugs beside Judge Cho's order as Claire, Rachel, and Nora gather around the humming speakerphone while Konrad steps two paces back.\n\nVICTOR CASTELLANO (OVER SPEAKER)\nSeven-oh-five AM in my Springfield inbox, Claire, right on Julian Ferrara's contract clock! Northstar Holdings just served Baystate Regional a formal FOURTEEN-DAY STOP-LOSS CREDIT REVIEW NOTICE citing 'material counterparty variance' after my Suffolk testimony! That puts my thirty-four-million-dollar safety-net reinsurance line on the chopping block by March thirty-first! Tell Martha Delgado I kept my oath in Judge Cho's courtroom yesterday; now Massachusetts better deliver that Chapter One-Seventy-Six-J stabilization pool in ink before my trustees panic, or Exception One on my own promise ties my hands completely!\n\nCLAIRE HARGROVE\nDelgado is already walking into Governor's budget counsel at ten sharp today, Victor, carrying Judge Cho's Rutledge ruling AND Dorchester's transparent municipal surety template! Meet us on speaker at State Street tomorrow afternoon at four-thirty; Massachusetts is NOT leaving Baystate holding the bag alone!\n\nCastellano clicks off; line two rings crisp immediately with Dr. Evelyn Park's taut Cambridge voice.\n\nDR. EVELYN PARK (OVER SPEAKER)\nGood morning, everyone, and brace for our Friday March nineteenth board count! The instant Northstar's U.S. District Court ERISA complaint hit Boston news last night, two of my moderate humanities editors got nervous about federal litigation spillovers! As of eight AM today, out of thirteen voting Editorial Board members, I have SIX FIRM VOTES for Unredacted Open Review, SIX VOTES backing Professor Bernard Kowalczyk's Twelve-Month Deferral, and ONE UNDECIDED CHAIR HOLDING VOTE NUMBER SEVEN: Bernard Kowalczyk himself!\n\nNORA\nSix to six?! So even after Julian Ferrara leaked unpublished page one-eighteen on certified Massachusetts state tape, two Northstar advisors resigned, and Judge Cho crushed their state injunction, Friday's entire publication vote still hangs on ONE sixty-four-year-old historian?!\n\nDR. EVELYN PARK (OVER SPEAKER)\nYes, Dr. Lindholm, which is why tomorrow morning at ten-forty-five inside the Harvard Square bookshop reading annex is the whole game! Bernard agreed to a recorded forty-five-minute scholarly inquiry with Mr. Lindner sitting strictly unpaid beside his October 2028 Bern slip. Bring zero outrage, bring Annika Vogel's December fourth scope ruling beside Martha Delgado's certified Page One-Eighteen slip, and be prepared for Bernard to test Mr. Lindner's integrity down to the bone!\n\nMIRIAM\nSix to six with Bernard Kowalczyk holding chair seven tomorrow at ten-forty-five, and a fourteen-day stop-loss clock ticking on Baystate's nurses by afternoon. Drink your dark Sumatran warm, Konrad; tomorrow we put every honest scar face-up on Bernard Kowalczyk's table."
    },
    {
      "beat_id": 220,
      "timestamp": "2027-03-18T10:45:00Z",
      "scene_title": "The Seventh Chair",
      "player_input": "Advancing twenty-six hours and twenty-five minutes to crisp Thursday morning at 10:45 AM, March eighteenth inside the quiet wood-paneled reading annex behind the Harvard Square bookshop, I place my intact October 2028 Bern censure order (nineteen honest months remaining, zero waiver or press fee sought) directly beside Senior Deputy Prosecutor Dr. Annika Vogel's December fourth written provenance ruling and Chief Examiner Martha Delgado's ribbon-certified Page One-Eighteen transcript opposite NEUP Editorial Board Chair Prof. Bernard Kowalczyk, Dr. Evelyn Park, Dr. Nora Lindholm, and wholly trigger-free Miriam. Refusing to beg, soften my 2024 Swiss pages one through six, or flatter Kowalczyk when he challenges me bluntly on libel risk and federal press crossfire, I put one plain scholarly question straight across the mahogany table: if a commercial actuary can leak confidential double-blind manuscript pages onto certified state tape, prompt two paid advisory editors to resign, and purchase a twelve-month postponement of verified math, what remains of a university press's neutrality? When Kowalczyk counters with a brutal condition demanding that Chapters Three and Four publish ONLY inside a ten-day Open Named Peer-Review Forum printing signed mathematical counter-critiques from any qualified actuary, including Julian Ferrara himself, directly beside my text, I accept without a second's hesitation and pledge zero personal press royalties prior to October 2028.",
      "clean_script": "INT. HARVARD SQUARE BOOKSHOP READING ANNEX - MORNING\n\nPale Thursday sunlight crosses tall bookshelves and a humming board tape recorder. Prof. Bernard Kowalczyk, sixty-four, trim silver beard above worn charcoal tweed, rests his spectacles cleanly over Konrad's intact Bern censure order beside Evelyn Park, Miriam, and Nora.\n\nPROF. BERNARD KOWALCZYK\nKeep the tape running, Evelyn, and thank you for bringing zero lawyers, Mr. Lindner. Let us speak like historians who dislike pious fog. I read Chapters Three and Four until one AM last night, AND I read Dr. Annika Vogel's December fourth ruling restricting your Swiss censure to autumn 2024 Pages One through Six. Still, nineteen months remain on that federal sanction, and Northstar Actuarial Group just moved into United States District Court forty-eight hours ago!\nThirty years on this editorial board taught me one brutal lesson: courageous gestures look magnificent in faculty minutes until a two-million-dollar commercial defamation suit drains a non-profit press's endowment dry. Why should I cast vote number seven tomorrow risking this press's solvency instead of letting emotions cool for twelve months until October 2028 clears?\n\nNORA\nStrict arithmetic only, Professor Kowalczyk, zero rhetoric: a retired MIT econometrician independently verified all eighty pages of Chapters Three and Four to four decimals, and Judge Raymond Cho already confirmed under Supreme Court Rutledge precedent that Northstar's copay-migration denominator belongs in public daylight. Not one line of those chapters touches defamation; every equation is reproducible public math!\n\nKowalczyk looks down at Martha Delgado's ribbon-certified Page 118 transcript beside Konrad's unvarnished neutrality question. Slowly, his silver brows draw tight as thirty years of academic-publishing conscience lock cleanly into place.\n\nPROF. BERNARD KOWALCZYK\nTouché, Mr. Lindner. Read that certified Boston transcript beside two paid advisory resignations, and my twelve-month postponement stops looking like prudence and starts looking like letting a commercial actuary rent a one-year veto over double-blind peer review. You owned your 2024 Pages One through Six without whining, you waived every dime of royalties into open-data escrow until October 2028, AND you did not flinch when I proposed printing signed mathematical rebuttals straight beside your text, even from Julian Ferrara himself!\nHear my exact motion for tomorrow at one-fifteen PM, Evelyn: I will NOT ask my board to print Chapters Three and Four as an uncontested triumph. I am putting forward an Unredacted Open Named Peer-Review Forum Mandate with a ten-day signed mathematical counter-reply window before final print lock! If our remaining skeptic, Professor Patricia Brennan, sees you standing wholly open to signed actuarial refutation with zero personal royalties, we have a real fight tomorrow. Good morning, all of you.\n\nDR. EVELYN PARK\nOne-fifteen PM sharp tomorrow inside our assembly chamber, Bernard! And thank you for holding the true standard of this press! Now get back across the river, Ms. Hale and Mr. Lindner; Claire Hargrove needs you outside State Street's glass at four-thirty to save Victor Castellano's hospital!"
    },
    {
      "beat_id": 221,
      "timestamp": "2027-03-18T16:30:00Z",
      "scene_title": "The State Reinsurance Pool",
      "player_input": "Advancing five hours and forty-five minutes across the river to 4:30 PM Thursday, March eighteenth inside the fluorescent-lit corridor outside Massachusetts's Open Civic Utility Audit Board suite on State Street, I keep my winter coat buttoned and take my familiar wooden chair cleanly two feet outside the open frosted-glass threshold beside my self-paid T receipt and intact October 2028 Bern censure slip so zero Massachusetts insurance or utility consulting crosses my rail. Listening silently as Chief Examiner Martha Delgado places Governor's budget counsel's counter-signed Chapter One-Seventy-Six-J State Reinsurance Stabilization Pool term sheet onto oak for Victor Castellano on speaker from Springfield, I watch Claire Hargrove and Dr. Rachel Solis light up the exact instant Prof. Gert breaks onto line two from Montpelier's public archive with Appendix C of Northstar's federal CMS Thirteen-Thirty-Two Waiver petition.",
      "clean_script": "INT. MASSACHUSETTS OPEN AUDIT BOARD OFFICE - LATE AFTERNOON\n\nLate March sun cuts across State Street steel desks and four open utility charts. Konrad sits outside the open frosted doorway beside his intact Bern slip as Chief Examiner Martha Delgado lays a blue-ribboned term sheet beside Claire, Rachel, Nora, and Miriam while Victor Castellano and Prof. Gert connect live on speakerphone.\n\nMARTHA DELGADO\nInk dry from Governor's budget counsel twenty minutes ago, Victor! Modeled cleanly off Dorchester's transparent municipal reserve math that Dr. Solis built yesterday, zero private vendor kickbacks, zero hidden surcharges: Massachusetts hereby authorizes a Chapter One-Seventy-Six-J Interim State Reinsurance Stabilization Pool backstopping Baystate Regional's thirty-four-million-dollar safety-net corridor cleanly past March thirty-first! Exception One on your hospital promise stays locked shut; twelve hundred Springfield nurses keep every cent of payroll!\n\nVICTOR CASTELLANO (OVER SPEAKER)\nMy Springfield CFO just confirmed the PDF hit our inbox, Martha; you kept your word down to the decimal, and my board trustees just voted unanimously to stand firm! Wait until you hear what landed on my private line an hour ago, Claire: the CEO of ONE of Northstar's two remaining Boston hospital networks called me off the record asking how fast Baystate got out of Holdings' stop-loss collar and asking to see Dr. Solis's fourteen-point-six-percent ER table! Their cartel is cracking from inside!\n\nPROF. GERT (OVER SPEAKER)\nHold onto your hats on State Street, because Montpelier's unpaid senior fellow just cracked Northstar's federal Washington front wide open! Pension still permanently gone, Tobias still at absolute zero contact in Burlington chambers honoring Judge Morales's First Circuit wall, and read Appendix C of Northstar's public federal CMS Section Thirteen-Thirty-Two Innovation Waiver petition I just pulled off the Federal Register!\nJulian Ferrara's federal attorneys told Washington that Massachusetts's May first freeze risks sixty-two million dollars in federal ER-avoidance savings! Look at Footnote Four of their federal Appendix C: Northstar pasted the EXACT SAME 2024 salaried tech-and-finance employer cohort with paid daytime clinic leave that Dr. Solis already disproved in Boston, WITHOUT disclosing Baystate's fourteen-point-six-percent shift-worker ER surge or Judge Cho's Rutledge ruling!\n\nRACHEL SOLIS\nThey pasted the 2024 salaried tech cohort straight onto a federal CMS Thirteen-Thirty-Two filing?! Martha, under federal waiver completeness rules, submitting an unadjusted commercial salaried baseline while concealing a fourteen-point-six-percent shift-worker ER spike gets their entire federal subsidy threat bounced before March twenty-ninth!\n\nCLAIRE HARGROVE\nEvery line wholly public, zero HIPAA records touched, and Tobias stays completely clear of federal dockets! Send Appendix C straight to the Massachusetts Attorney General's federal team tonight, Martha! And tomorrow at one-fifteen PM in Cambridge, Miriam, Nora, and Konrad walk into New England University Press's mahogany horseshoe for Chair Kowalczyk's seven-to-six floor vote!\n\nMIRIAM\nBaystate's nurses protected in ink, a second hospital network wobbling, Northstar caught recycling a disproved baseline at CMS, and thirteen editors waiting tomorrow at one-fifteen. Thank you, Arthur; see you on speaker after the gavel drops tomorrow!"
    },
    {
      "beat_id": 222,
      "timestamp": "2027-03-19T13:15:00Z",
      "scene_title": "The Mahogany Horseshoe",
      "player_input": "Advancing twenty hours and forty-five minutes into crisp, sunlit Friday afternoon at 1:15 PM, March nineteenth inside New England University Press's dark-mahogany assembly chamber in Cambridge, I take the single unpaid author witness seat opposite the thirteen-member Editorial Board horseshoe beside wholly trigger-free Miriam and Dr. Nora Lindholm, laying my intact October 2028 Bern censure order cleanly face-up beside my bound Chapters Three and Four proofs. Listening without flinching as senior board skeptic Prof. Patricia Brennan presses the strongest principled fiduciary case for a twelve-month deferral citing federal court crossfire and my nineteen remaining months on Bern, I answer plainly when Chair Prof. Bernard Kowalczyk recognizes me on the permanent minutes: confirming that I ask zero days off October 2028, waive one hundred percent of personal press royalties prior to October 2028 into public open-data library escrow, and consent wholly to printing signed mathematical counter-critiques directly beside Chapters Three and Four in full daylight.",
      "clean_script": "INT. NEW ENGLAND UNIVERSITY PRESS ASSEMBLY CHAMBER - AFTERNOON\n\nBright March sunlight angles through leaded glass over a thirteen-seat mahogany horseshoe. Chair Prof. Bernard Kowalczyk presides beside Dr. Evelyn Park as board skeptic Prof. Patricia Brennan, sixty-one, crisp charcoal suit above silver reading spectacles, taps Konrad's intact Bern order opposite Konrad, Miriam, and Nora.\n\nPROF. PATRICIA BRENNAN\nLet us keep sentiment out of this horseshoe, Bernard and Evelyn. I do not take one dime from Northstar Actuarial Group, and I find Referee B's Page One-Eighteen leak just as offensive as you do. That does NOT erase my fiduciary duty to this press's endowment! Three days ago Northstar filed federal ERISA litigation in United States District Court, AND Mr. Lindner STILL carries nineteen real months on an active Swiss federal censure! Why rush Chapters Three and Four into print during live federal litigation when a clean twelve-month deferral lets every court docket settle without risking libel bankruptcy?\n\nDR. EVELYN PARK\nAnswer your own question under Press Bylaw Seven, Patricia! Entered into your packets are Martha Delgado's ribbon-certified Massachusetts transcript proving Northstar's Chief Actuary cited unpublished page one-eighteen from our confidential blind-review packet, PLUS our accounting ledger proving BOTH resigning medical-policy editors sat on Northstar's paid advisory council, PLUS Suffolk Superior Court's anti-SLAPP docket showing Northstar's own defamation firm lost fee sanctions two years ago! Postpone twelve months right after a commercial vendor breaks double-blind secrecy, and every regulated industry in America learns that two paid advisors buy a one-year editorial pocket veto!\n\nNORA\nAnd on pure empirical verification, Professor Brennan, zero rhetoric: a retired MIT econometrician independently replicated every equation across eighty pages of Chapters Three and Four to four decimal places, right beside twenty-one thousand open downloads on our Six-University ledger and Judge Raymond Cho's Rutledge ruling confirming aggregate denominators belong in public daylight!\n\nSilence settles across the thirteen seats as Konrad places his zero-royalty escrow and unconditional signed-rebuttal pledge cleanly onto the permanent minutes. Prof. Bernard Kowalczyk removes his spectacles and surveys the horseshoe.\n\nPROF. BERNARD KOWALCZYK\nLet the permanent minutes record Mr. Lindner's binding stipulations verbatim: zero days sought off October 2028, one hundred percent of personal press royalties waived into public open-data library escrow prior to October 2028, and unconditional consent to print signed mathematical counter-critiques directly beside Chapters Three and Four inside a ten-day Open Named Peer-Review Forum!\n\nPROF. PATRICIA BRENNAN\nAn ironclad royalty waiver and ten days open for signed actuarial refutation... fair enough, Bernard, that removes personal gain, though I still fear federal crossfire and my vote stays NO. Call the roll, Chair, and let every member put their name on the page!\n\nPROF. BERNARD KOWALCZYK\nClerk, call the roll on Motion One: Unredacted Publication of On Social Gravity and Unrigged Choice under a Ten-Day Open Named Peer-Review Forum Mandate. Chair votes last."
    },
    {
      "beat_id": 223,
      "timestamp": "2027-03-19T14:40:00Z",
      "scene_title": "Seven to Six",
      "player_input": "Holding wholly motionless beside Miriam and Dr. Nora Lindholm across the taut final minutes to 2:40 PM Friday, March nineteenth as the Clerk tallies six Ayes and six Nays down the mahogany horseshoe, I keep my gaze level on Chair Prof. Bernard Kowalczyk as he casts the deciding seventh vote passing the Unredacted Open Named Peer-Review Forum Publication Mandate and fulfilling Dr. Evelyn Park's Bylaw Seven standard in full. Turning calmly toward the heavy oak double doors five minutes after the gavel drops as NEUP General Counsel steps inside carrying a freshly couriered red-sealed waiver and a thick forty-page technical manuscript, I absorb Julian Ferrara's boldest Season Four counter-move without flinching.",
      "clean_script": "INT. NEW ENGLAND UNIVERSITY PRESS ASSEMBLY CHAMBER - AFTERNOON\n\nSilence holds the horseshoe at six all. Chair Kowalczyk sets his pen atop the roll sheet.\n\nPROF. BERNARD KOWALCZYK\nSix Ayes, six Nays. Chair votes AYE! By a margin of SEVEN TO SIX, the twelve-month deferral fails, and the Editorial Board hereby ADOPTS the Unredacted Open Named Peer-Review Forum Publication Mandate for On Social Gravity and Unrigged Choice! Chapters Three and Four proceed to unredacted print following a mandatory ten-day signed Open Named Peer-Review Forum closing MONDAY, MARCH TWENTY-NINTH at five PM, with one hundred percent of Mr. Lindner's pre-October-2028 royalties held in public open-data library escrow!\n\nThe gavel raps once. Brennan nods cleanly as Evelyn Park shuts her Bylaw Seven binder.\n\nDR. EVELYN PARK\nSeven to six on the permanent minutes, Bernard, and my Bylaw Seven conflict mandate stands completely fulfilled in daylight! Thank you, Patricia, for an honest dissent. Now... hold on, everyone. Why is Press General Counsel walking through those doors carrying a red-sealed courier box?\n\nNEUP Counsel sets a signed waiver atop a forty-page treatise stamped JULIAN FERRARA, FSA.\n\nPROF. BERNARD KOWALCZYK\nWell... speak of the devil's nerve! Read the signed cover sheet delivered five minutes ago, Evelyn, Dr. Lindholm, and Mr. Lindner! Julian Ferrara, Fellow of the Society of Actuaries, has formally WAIVED double-blind anonymity in writing and registered under our brand-new board decree as NAMED MATHEMATICAL OPPONENT NUMBER ONE!\nAttached is a forty-page signed technical rebuttal titled 'On Solvency Pooling and Behavioral Adherence Elasticity,' challenging Chapters Three and Four's core derivations equation by equation and demanding full side-by-side inclusion before our ten-day forum closes MONDAY, MARCH TWENTY-NINTH! If he proves ONE reproducible mathematical flaw inside your chapters under our open-forum standard, print lock halts cleanly!\n\nNORA\nHe actually waived anonymity and put forty pages of signed MIT actuarial math straight onto our ten-day clock?! Good! No more anonymous macros, no more hidden advisors, no more press threats! Ten days to dissect Julian Ferrara's own equations in broad daylight right alongside his March twenty-ninth federal court date!\n\nMIRIAM\nSeven to six in Cambridge, your Bylaw Seven mandate fulfilled cleanly, Evelyn, and Julian Ferrara just stepped straight out of the shadows into the exact daylight test Konrad asked for! Grab your bound proofs and that forty-page rebuttal, Konrad; let us call Montpelier and State Street from the parlor right now!"
    },
    {
      "beat_id": 224,
      "timestamp": "2027-03-19T17:15:00Z",
      "scene_title": "March Twenty-Nine",
      "player_input": "Advancing two hours and thirty-five minutes into golden late-Friday sunlight at 5:15 PM, March nineteenth inside our Cambridge guesthouse parlor, I pour two steaming mugs of openly bought Briggs dark Sumatran coffee and set the plain paper store receipt squarely face-up beside Beat Sixteen's creased white index card, my intact October 2028 Bern censure slip (nineteen honest months remaining, zero campus access sought, zero royalties taken before October 2028), Judge Raymond Cho's Suffolk BLS denial, and NEUP's stamped seven-to-six Open-Forum decree right next to Julian Ferrara's forty-page signed actuarial rebuttal and Northstar's March twenty-ninth U.S. District Court notice. Stepping cleanly two paces back from Claire and Rachel's speakerphone utility lines while Prof. Gert dials live from Montpelier's public archive and Dr. Evelyn Park checks in from Cambridge, I lift my dark Sumatran mug quietly toward wholly trigger-free Miriam as both ten-day Season Four Act Three clocks lock onto Monday, March twenty-ninth.",
      "clean_script": "INT. CAMBRIDGE GUESTHOUSE PARLOR - LATE AFTERNOON\n\nGolden sun warms two Briggs dark Sumatran mugs, the face-up receipt, Beat Sixteen's card, Konrad's Bern slip, Cho's order, NEUP's decree, and Ferrara's treatise beside the live speakerphone.\n\nPROF. GERT (OVER SPEAKER)\nCheers from Montpelier, all of you! Our honest Act Two ledger stays spotless: pension still gone, Konrad's Bern censure untouched at nineteen months, Alder Ridge ban intact, Amherst's two fellows honestly deferred, AND Tobias Marsh keeping Judge Morales's First Circuit firewall at absolute zero contact! Beside those scars: Judge Cho upheld Rutledge, Victor Castellano broke the three-hospital cartel under Massachusetts's stabilization pool, CMS Appendix C is open, AND Cambridge passed seven to six!\n\nCLAIRE HARGROVE (OVER SPEAKER)\nOur four-city Open Utility Audit Board closed Friday steady at seventy-nine-point-five percent across Dorchester, Worcester, Springfield, and Lowell while Massachusetts's Attorney General just filed Arthur's CMS Appendix C catch in Washington! Ten days from today, MONDAY, MARCH TWENTY-NINTH: Clock One hits U.S. District Court on federal ERISA and CMS Thirteen-Thirty-Two right before Baystate's March thirty-first stop-loss review!\n\nRACHEL SOLIS (OVER SPEAKER)\nAnd Victor Castellano just texted: that second Boston hospital CEO asked to meet Martha Delgado next week over Baystate's stabilization pool! One more hospital walks, and Northstar's entire Massachusetts adherence tier collapses!\n\nDR. EVELYN PARK (OVER SPEAKER)\nAnd Clock Two closes MONDAY, MARCH TWENTY-NINTH at five PM, Konrad and Dr. Lindholm! Bernard Kowalczyk seated two independent verifiers for our ten-day Open Named Peer-Review Forum. Refute Julian Ferrara's forty signed pages cleanly in daylight, and On Social Gravity and Unrigged Choice locks unredacted print!\n\nNORA\nI skimmed page twenty-two of Ferrara's treatise on the walk home, Evelyn: his solvency proof relies on a synthetic 'symmetric shift-worker adherence elasticity' assumption that Baystate's fourteen-point-six-percent ER surge tears straight in half! Give me one weekend with my Six-University notebook, and we answer all forty pages to four decimals!\n\nThe speaker clicks off. Miriam clinks her warm dark Sumatran mug gently against Konrad's beside Beat Sixteen's card.\n\nMIRIAM\nJudge Cho's order on the left, seven to six on the right, forty signed pages from Julian Ferrara straight down the center, nineteen honest months still untouched on Bern, and not one string ever tied to my wrist. Ten days to Monday, March twenty-ninth across both federal court and open peer review, Konrad. Drink your Sumatran coffee while it is hot. Act Three starts right now."
    }
  ]
}
```

---

## 3. Season 4 Act II Complete Ledger & Act III Launchpad (Entering Beat 225)

- **Cumulative Status:** **224 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-03-19T17:15:00Z`, 155 days across Seasons 1-3 + Season 4 Acts I-II).
- **Season 4 Act II Breakthroughs & Twin Monday, March 29 Act III Clocks:**
  1. **Boston Federal ERISA / CMS 1332 / Baystate Stop-Loss Front (`Monday, March 29` U.S. District Court & `March 31` Stop-Loss Review):** After Rachel Solis uncovered Northstar's hybrid Employer-Bridge Stop-Loss Reinsurance Wrapper and Prof. Gert pulled Baystate Regional's audited $19.2M ER loss and $34M Northstar Holdings stop-loss corridor alongside Rachel's 14.6% Q4 shift-worker ER surge, Baystate CEO Victor Castellano rejected Julian Ferrara's $6M Worcester stop-loss rebate (`trg_hospital_stop_loss_daylight_oath`) and testified live before Judge Raymond Cho in Suffolk BLS. Judge Cho DENIED Northstar's ERISA stay under U.S. Supreme Court *Rutledge v. PCMA* and stalled the remaining two hospitals' 11.8% rate filing. Ferrara countered immediately by filing in **U.S. District Court (Boston)** (hearing **Monday, March 29**) plus a **CMS Federal 1332 Innovation Waiver Petition** (locking Tobias Marsh onto absolute zero-contact First Circuit isolation!), while Northstar Holdings hit Baystate with a 14-day Stop-Loss Credit Review Notice (March 31). Martha Delgado delivered Massachusetts's counter-signed Chapter 176J State Reinsurance Stabilization Pool, a second hospital network CEO quietly reached out to Castellano, and Prof. Gert caught Northstar recycling its disproved 2024 salaried tech/finance baseline straight inside CMS 1332 Appendix C!
  2. **Cambridge Open Named Peer-Review Forum Front (`Monday, March 29, 5:00 PM` Forum Close):** Facing incorruptible NEUP Editorial Board Chair Prof. Bernard Kowalczyk's 12-month deferral memo and a 6-to-6 board tie, Konrad laid Dr. Annika Vogel's Dec 4 ruling beside Martha Delgado's certified Page 118 transcript, waived 100% of pre-Oct-2028 personal press royalties into public open-data escrow, and accepted signed mathematical rebuttal (`trg_editorial_board_open_forum_standard`). On Friday March 19, despite conservative skeptic Prof. Patricia Brennan holding 6 NO votes, Chair Kowalczyk broke the tie 7-to-6 passing the Unredacted Open Named Peer-Review Forum Mandate and explicitly retiring Dr. Evelyn Park's `trg_blind_referee_conflict_mirror`! Five minutes later, **Julian Ferrara, FSA waived double-blind anonymity in writing and registered as Named Mathematical Opponent #1**, filing a 40-page signed actuarial rebuttal (*On Solvency Pooling and Behavioral Adherence Elasticity*, resting on page 22's synthetic 'symmetric shift-worker adherence elasticity' assumption) closing **Monday, March 29 at 5:00 PM**!
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon):**
  - **Konrad Lindner (`pc_konrad`):** October 2028 Swiss censure intact (**~19 months remaining**); permanent Alder Ridge campus ban honored; strictly unpaid/unaffiliated author rail plus **100% of pre-Oct-2028 press royalties waived into public open-data library escrow**.
  - **Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)** across all 224 beats.
  - **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement remains permanently forfeited.
  - **Amherst 2 Deferred Fellows:** Remain honestly deferred to Autumn 2027 on bridge stipends.
  - **Dr. Nora Lindholm (`npc_nora`, age 24):** Sovereign NDA-free Six-University Visiting Open-Econometrics Lecturer (>21,000 downloads).
  - **Tobias Marsh (`npc_tobias`, age 26):** **ABSOLUTE ZERO-CONTACT First Circuit appellate clerkship firewall** under Judge Morales once Northstar entered U.S. District Court (Boston).
  - **Consenting Adults Only:** Zero minors, zero disabled characters anywhere in Season 4 (health-plan cohorts strictly consenting working adults aged 25-64).
- **Trigger Registry Entering Chunk 17 (5 Active, 1 Retired On-Screen, ZERO on Miriam!):**
  - Retired cleanly on-screen at Beat 223: `trg_blind_referee_conflict_mirror` (`expired`, target: `npc_evelyn_park`)
  - Active entering Beat 225:
    - `trg_monograph_open_referee_clause` (`active`, target: `npc_nora`)
    - `trg_health_tier_sunlight_rule` (`active`, target: `npc_claire_hargrove`)
    - `trg_actuarial_solvency_denominator_oath` (`active`, target: `npc_martha_delgado`)
    - `trg_hospital_stop_loss_daylight_oath` (`active`, target: `npc_victor_castellano`, 168h clock -> March 31 Stop-Loss Review)
    - `trg_editorial_board_open_forum_standard` (`active`, target: `npc_bernard_kowalczyk`, 240h clock -> March 29 5:00 PM Open Forum Close)
