# Subagent Rollout Handoff Pack  -  Chunk 18

- **Scenario:** `appalachian_graduate_fellowship`  -  *The Alder Ridge Seminar*
- **Beat Window:** Beat `241` → Beat `256` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-03-29T12:15:00Z` (Monday, Mar 29, 2027  -  12:15 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning - never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_18_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `19`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 240)

```json
{
  "scenario_id": "appalachian_graduate_fellowship",
  "next_beat_id": 241,
  "current_clock_iso": "2027-03-29T12:15:00Z",
  "current_day_label": "Monday, Mar 29, 2027  -  12:15 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_monograph_open_referee_clause",
      "name": "The Open Referee Replication Rule",
      "status": "active",
      "targets": [
        "npc_nora"
      ],
      "alert": "TIMER_TICKING (0.0h / 168.0h)",
      "condition": "Whenever an academic press editorial board or commercial-backed anonymous referee cites Konrad Lindner's intact October 2028 Swiss censure to suppress or redact verifiable empirical chapters of On Social Gravity and Unrigged Choice instead of auditing the math openly, Dr. Nora Lindholm's sovereign open-econometrics pride compels her to publish a blind-referee methodological variance check and full open-data replication appendix onto the Six-University public ledger.",
      "exceptions": [
        "Suspended if the editorial board opens transparent named peer review publishing both the referee's mathematical critique and the unredacted derivation side by side",
        "Strictly barred from shortening Konrad Lindner's October 2028 Bern censure or paying him any university consulting or fellowship stipend prior to October 2028"
      ],
      "hard_invariants": [
        "Dr. Nora Lindholm acts strictly as an independent Six-University open-econometrics scholar, never as Konrad's personal defender or hired agent",
        "Cannot be dissolved until On Social Gravity and Unrigged Choice clears open mathematical peer review without commercial censorship"
      ],
      "intensity_driver": "page_22_and_cms_equation_4_refuted_by_wald_test_p_below_0_0001"
    },
    {
      "trigger_id": "trg_health_tier_sunlight_rule",
      "name": "The Patient Tier Sunlight Rule",
      "status": "active",
      "targets": [
        "npc_claire_hargrove"
      ],
      "alert": "TIMER_TICKING (0.0h / 336.0h)",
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
      "alert": "TIMER_TICKING (0.0h / 120.0h)",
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
      "alert": "TIMER_TICKING (0.0h / 168.0h)",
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
      "alert": "TIMER_TICKING (0.0h / 240.0h)",
      "condition": "Whenever commercial litigation threats or coordinated advisory-board resignations attempt to censor or postpone mathematically verified chapters of a university-press monograph by weaponizing an author's separate, already-adjudicated external disciplinary sanction such as Konrad Lindner's intact October 2028 Bern censure, NEUP Editorial Board Chair Prof. Bernard Kowalczyk's thirty-year academic-publishing conscience compels him to defend an unredacted Open Named Peer-Review Forum publishing verified chapters alongside signed mathematical counter-critiques in full daylight.",
      "exceptions": [
        "Suspended if an independent MIT or Six-University mathematical verifier uncovers a reproducible derivation flaw inside Chapters 3-4",
        "Strictly barred if Konrad Lindner claims Swiss institutional clearance, alters his October 2028 Bern censure, or accepts personal press royalties or consulting fees prior to October 2028"
      ],
      "hard_invariants": [
        "Prof. Bernard Kowalczyk acts strictly to safeguard university-press neutrality and fearless empirical peer review, never as Konrad Lindner's personal champion",
        "Cannot be dissolved until the 10-day Open Named Peer-Review Forum closes cleanly on mathematical merits and Chapters 3-4 clear final unredacted print lock"
      ],
      "intensity_driver": "wednesday_midterm_chalkboard_duel_equation_12_vs_page_22"
    },
    {
      "trigger_id": "trg_second_hospital_stabilization_oath",
      "name": "The Merrimack Valley Stabilization Oath",
      "status": "active",
      "targets": [
        "npc_gregory_novak"
      ],
      "alert": "TIMER_TICKING (0.0h / 144.0h)",
      "condition": "Whenever Northstar Holdings invokes its confidential $28M stop-loss credit review or threatens Merrimack Valley's hospital credit line unless CEO Gregory Novak signs a federal ERISA hardship affidavit backing Northstar's adherence-tier copay surcharges, Novak's twenty-year regional hospital stewardship compels him to file Merrimack Valley's unredacted zero-PII 13.1% Q4 adult ER-admission surge onto U.S. District Court's open docket beside Baystate and break Northstar's remaining Massachusetts hospital cartel.",
      "exceptions": [
        "Suspended if U.S. District Judge Robert Takahashi enjoins Massachusetts's Chapter 176J Interim State Reinsurance Stabilization Pool on Monday March 29 leaving Merrimack Valley's $28M stop-loss corridor unshielded",
        "Strictly barred from exposing individual patient HIPAA medical records or retaining or paying Konrad Lindner prior to October 2028"
      ],
      "hard_invariants": [
        "Gregory Novak acts strictly to protect Merrimack Valley's adult patients aged 25-64 and nine hundred nursing payrolls under Massachusetts public hospital solvency law",
        "Cannot be dissolved until Merrimack Valley's $28M stop-loss corridor is lawfully shielded outside Northstar Holdings coercion and Northstar's Massachusetts hospital cartel collapses"
      ],
      "intensity_driver": "novak_sworn_13_1_percent_er_ledger_entered_before_judge_takahashi_facing_6pm_holdings_clock"
    },
    {
      "trigger_id": "trg_open_forum_empirical_falsification_bar",
      "name": "The MIT Empirical Falsification Bar",
      "status": "active",
      "targets": [
        "npc_samuel_osei"
      ],
      "alert": "TIMER_TICKING (0.0h / 74.75h)",
      "condition": "Whenever either Named Mathematical Opponent #1 Julian Ferrara, FSA or monograph author Konrad Lindner relies on an unverified synthetic parameter or truncated shift-worker denominator rather than untruncated reproducible zero-PII data inside NEUP's Open Named Peer-Review Forum, MIT Independent Lead Verifier Prof. Samuel Osei's thirty-year biostatistical rigor compels him to enter a binding mathematical falsification finding onto NEUP's public ledger ahead of Monday, March 29 at 5:00 PM, certifying unredacted print lock ONLY for equations surviving live untruncated empirical cross-examination.",
      "exceptions": [
        "Suspended if any party introduces private unverified HIPAA patient records or attempts ex-parte academic pressure outside the recorded NEUP forum",
        "Strictly barred from shortening Konrad Lindner's intact October 2028 Bern censure or waiving his 100% pre-October-2028 open-data press royalty escrow"
      ],
      "hard_invariants": [
        "Prof. Samuel Osei operates with strict mathematical neutrality toward both Konrad Lindner and Julian Ferrara",
        "Cannot be dissolved until Monday, March 29 at 5:00 PM when NEUP's 10-day Open Named Peer-Review Forum issues its binding mathematical certification"
      ],
      "intensity_driver": "61000_shift_worker_truncation_bias_and_monday_2pm_untruncated_deadline"
    }
  ],
  "entities_folded_state": {
    "pc_konrad": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "cambridge_guesthouse_parlor",
        "emotional": "austere_electric_vigilance -> razor_lucid_season_4_finale_readiness",
        "cover_intact": true,
        "knowledge_gained": "twin_season_4_finale_cliffs_locked_130pm_moakley_cms_letter_plus_2pm_to_5pm_neup_12pp_counter_appendix_plus_6pm_novak_and_mar31_baystate_clocks"
      }
    },
    "npc_miriam": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "cambridge_guesthouse_parlor",
        "age": 25,
        "role": "anthropology_phd_fellow",
        "emotional": "bright_braced_alertness -> luminous_unshakeable_finale_poise",
        "trust_in_konrad": "wholly_free_mutual_adult_belonging_with_zero_active_triggers",
        "cognitive_beliefs": "confirms_attraction_is_authentic_chosen_meaning_not_engineered_appetite",
        "knowledge_gained": "consortium_900k_offer_contains_page_3_model_stability_annex_masking_raw_dropout_denominators",
        "physiological": "warm_even_breath_and_unhurried_pulse_flush_against_konrad",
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
        "emotional": "icy_poised_anticipation -> warm_unarmored_scholarly_completeness",
        "secret_interest": "behavioral_persuasion",
        "cognitive_beliefs": "commits_to_auditing_hidden_cost_of_lindqvist_econometrica_offer",
        "psychological_defense": "dropped_performative_wager_bravado",
        "knowledge_gained": "ferrara_page_31_spots_real_adverse_selection_tail_covariance_edge_case_in_chapter_4_section_4_3",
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
        "emotional": "fierce_cornered_statutory_focus -> sharp_surgical_counter_design",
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
        "emotional": "icy_operational_urgency -> razor_cornered_endgame_intensity",
        "knowledge_gained": "judge_takahashi_denied_motion_to_strike_and_ordered_130pm_untruncated_reconciliation_or_immediate_bench_denial",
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
        "lighting": "bright_saturday_march_sunlight_across_municipal_oak",
        "atmosphere": "focused_actuarial_dissection_of_ferrara_40_page_rebuttal"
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
        "emotional": "sharpened_skeptical_scrutiny -> flinty_convinced_scholarly_indignation",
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
        "emotional": "razor_appellate_discipline -> surgical_rutledge_focus",
        "social_relational": "leading_commonwealth_federal_erisa_defense_before_judge_takahashi"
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
        "emotional": "austere_judicial_sharpness -> incisive_skeptical_command"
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
        "functional_or_digital_state": "sealed_12_page_final_untruncated_counter_appendix_claiming_reweighted_five_state_variance_breaks_chapter_4_before_5pm_print_lock"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_miriam": {
      "knows": [
        "She remains 100% trigger-free",
        "Her Stowe dissertation stands submitted cleanly",
        "Five hours remain to print lock and 75 minutes to Moakley reconvene"
      ],
      "falsely_believes": [
        "Nothing hidden; enters the Season 4 Finale clear-eyed and ready"
      ],
      "hides": [
        "Nothing; wholly grounded and equal beside Konrad"
      ],
      "must_not_know": [
        "What exact Washington CMS signature sits on Alcott's emergency pass-through letter"
      ],
      "nested_tom": [
        "Miriam knows Konrad enters Cambridge's final three hours wholly unarmored, unpaid, and ready for pure truth"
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
        "Prof. Gert confirmed zero new CMS weekend filings on the Federal Register",
        "Her Beat 1 status hunger has matured cleanly into NDA-free craft",
        "Moakley security opens at 8:45 AM and NEUP final session opens at 2:00 PM"
      ],
      "falsely_believes": [
        "Ferrara will arrive at NEUP empty-handed after Osei caught the 61,000-row truncation"
      ],
      "hides": [
        "Genuine affection for Konrad and Miriam beneath her brisk economist humor"
      ],
      "must_not_know": [
        "That Ferrara is drafting a sealed 12-page Final Untruncated Counter-Appendix to drop at NEUP right before 2:00 PM Monday"
      ],
      "nested_tom": [
        "Nora knows Miriam and Konrad need quiet space together before tomorrow's dawn"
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
        "Alcott is lodging an emergency Washington CMS pass-through hold letter before 1:30 PM",
        "Ferrara couriered a sealed 12-page Final Untruncated Counter-Appendix to Osei in Cambridge",
        "The team splits across both sides of the Charles River while Tobias stays 100% zero-contact in Burlington"
      ],
      "falsely_believes": [
        "Both arenas can be settled cleanly before 6:00 PM if Walsh defeats the CMS letter and Osei breaks the 12-page appendix"
      ],
      "hides": [
        "Electric adrenaline knowing this single afternoon decides healthcare pricing transparency across New England"
      ],
      "must_not_know": [
        "What exact synthetic weighting parameter Ferrara hid inside page 8 of his sealed 12-page counter-appendix"
      ],
      "nested_tom": [
        "Claire knows Konrad and Nora are the exact pair to dissect twelve sealed pages live in front of Osei and Brennan"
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
        "Governor's budget counsel signed the vendor-neutral Chapter 176J Stabilization Rule Friday evening",
        "Alcott moved at 7:30 AM Saturday to strike Osei's audit and the hospital ER tables",
        "Holdings accelerated Novak's $28M credit review to Monday 6:00 PM"
      ],
      "falsely_believes": [
        "Judge Takahashi will see through Alcott's Motion to Strike without requiring an emergency midday evidentiary cure"
      ],
      "hides": [
        "Cold worry over whether Novak will hold his nerve at Sunday's 2:30 PM Copley war council"
      ],
      "must_not_know": [
        "That Ferrara is also arranging an emergency Washington CMS letter for Monday midday recess"
      ],
      "nested_tom": [
        "Delgado knows Novak will walk into Sunday's war council furious at the Monday 6:00 PM squeeze"
      ]
    },
    "npc_julian_ferrara": {
      "knows": [
        "Takahashi denied the Motion to Strike and set a 1:30 PM untruncated bench ultimatum",
        "NEUP's closing forum opens thirty minutes later at 2:00 PM in Cambridge"
      ],
      "falsely_believes": [
        "His emergency Washington CMS pass-through letter plus his sealed 12-page Final Untruncated Counter-Appendix delivered to NEUP can still split Monday afternoon in his favor"
      ],
      "hides": [
        "Razor-sharp adrenaline calculating two simultaneous last stands across both sides of the Charles River"
      ],
      "must_not_know": [
        "How fast Nora and Rachel can tear into his sealed 12-page Final Untruncated Counter-Appendix once Osei breaks its seal at 2:00 PM"
      ],
      "nested_tom": [
        "Ferrara knows this afternoon's four-hour window between 1:30 PM and 5:00 PM decides everything"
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
        "Konrad's 0.84% bounded erratum satisfied Osei provisionally",
        "Nora's Wald test broke page 22 at p < 0.0001 using both Baystate (14.6%) and Merrimack (13.1%)",
        "Ferrara embedded page 22 into Northstar's Amended CMS filing yesterday"
      ],
      "falsely_believes": [
        "Ferrara's five-state pooled sample will be an honest, untruncated actuarial dataset"
      ],
      "hides": [
        "Genuine surprise and sharpened respect for Nora's discipline and Konrad's zero-ego erratum"
      ],
      "must_not_know": [
        "That Ferrara's five-state sample silently truncates two-quarter non-responders as attrited non-participants"
      ],
      "nested_tom": [
        "Brennan realizes Kowalczyk's open forum is actually working exactly as a university press should"
      ]
    },
    "npc_samuel_osei": {
      "knows": [
        "Konrad's Section 4.3 bound replicated at 0.838%",
        "Ferrara's five-state script truncated 61,000 two-quarter non-responders",
        "Monday 2:00 PM is Ferrara's final untruncated window before 5:00 PM print lock"
      ],
      "falsely_believes": [
        "Ferrara will treat NEUP's forum strictly as an academic audit without dragging Osei's preliminary report into federal court motions"
      ],
      "hides": [
        "Quiet professional anger at seeing a Fellow of the Society of Actuaries hide 61,000 shift workers behind 'survival cleaning'"
      ],
      "must_not_know": [
        "That Steven Alcott will move tomorrow morning in U.S. District Court to strike Osei's preliminary truncation audit as unverified commentary"
      ],
      "nested_tom": [
        "Osei knows Patricia Brennan will now back unredacted print lock Monday at 5:00 PM unless Ferrara produces an honest untruncated refutation"
      ]
    },
    "npc_gregory_novak": {
      "knows": [
        "Walsh filed an emergency Cross-Motion for Same-Day Bench Disposition citing Holdings' 6:00 PM fax",
        "Delgado's Neutral-Access Stabilization Rule is already effective unless enjoined",
        "Castellano sits beside him in row one at 9:30 AM"
      ],
      "falsely_believes": [
        "Monday's federal fight turns solely on ERISA Section 514 and Osei's audit without a fresh CMS Washington letter"
      ],
      "hides": [
        "Quiet gratitude toward Castellano for not leaving him to face Moakley alone"
      ],
      "must_not_know": [
        "That Ferrara is arranging a midday Washington CMS pass-through letter for Monday's recess"
      ],
      "nested_tom": [
        "Novak realizes Walsh and Delgado truly priced his nurses' survival into their federal strategy"
      ]
    },
    "npc_catherine_walsh": {
      "knows": [
        "Commonwealth Metro Health signed Northstar's federal ERISA affidavit for $9M this morning",
        "Alcott's brief targets selective stabilization access under Rutledge",
        "A strictly vendor-neutral ER-loss pool kills Alcott's coercion claim"
      ],
      "falsely_believes": [
        "Northstar Holdings will wait until next Wednesday March 31 to execute hospital stop-loss reviews"
      ],
      "hides": [
        "Genuine professional admiration for Claire's instant constitutional fix"
      ],
      "must_not_know": [
        "That Northstar Holdings is preparing to accelerate Merrimack Valley's $28M review to Monday 6:00 PM"
      ],
      "nested_tom": [
        "Walsh knows Judge Takahashi respects strictly neutral state solvency rules over partisan regulatory speeches"
      ]
    },
    "npc_robert_takahashi": {
      "knows": [
        "Massachusetts's Neutral-Access Rule covers Commonwealth Metro identically on audited ER losses over $12M",
        "Both Baystate (14.6%) and Merrimack Valley (13.1%) swore Q4 shift-worker ER surges",
        "MIT Verifier Osei caught 61,000 truncated shift workers in Northstar's own five-state file"
      ],
      "falsely_believes": [
        "Northstar's only remaining choice at 1:30 PM is producing untruncated numbers or accepting bench denial"
      ],
      "hides": [
        "Cold judicial distaste for Holdings trying to rush a federal bench via a 6:00 PM hospital credit threat"
      ],
      "must_not_know": [
        "That Alcott is about to present an emergency Washington CMS subsidy pass-through hold letter right ahead of 1:30 PM"
      ],
      "nested_tom": [
        "Takahashi knows giving Ferrara until 1:30 PM makes any afternoon bench denial completely appeal-proof at the First Circuit"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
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
    },
    {
      "chunk_index": 17,
      "beat_range": "225-240",
      "time_span": "2027-03-19T17:15:00Z -> 2027-03-29T12:15:00Z (9d 19h across Cambridge, Boston, Lowell, and Moakley Federal Courthouse with two earned consensual adult intimacy beats paired with crisp HBO fade-to-black cuts)",
      "summary": "Season 4 Act III (The Symmetry Proof & The Second Hospital): Across the intense ten-day countdown to Monday March 29, honoring Konrad's intact Oct 2028 Bern censure (~18.5 months left, 100% pre-Oct-2028 royalties escrowed), permanent Alder Ridge campus ban, Gert's forfeited pension, Amherst's 2 deferred fellows, Tobias Marsh's 100% absolute zero-contact First Circuit firewall under Judge Morales, and trigger-free Miriam (who submits her final bound Stowe dissertation cleanly on Friday March 26), Nora and Rachel expose both page 22's synthetic shift-worker symmetry flaw and a genuine page-31 edge case in Konrad's Chapter 4.3. Konrad concedes Equation 12 cleanly before MIT Lead Verifier Prof. Samuel Osei and skeptic Prof. Patricia Brennan, then submits a signed 0.84% Bounded Covariance Erratum independently replicated at MIT (0.838%). After CMS serves a 72-hour Appendix C deficiency notice, Ferrara and federal litigator Steven Alcott file an Amended CMS Supplement (which Gert catches still hard-coding page 22 in Equation 4) and attack Chapter 176J's Stabilization Pool under ERISA. Merrimack Valley CEO Gregory Novak (13.1% Q4 adult ER surge, $28M Holdings line) refuses Northstar's affidavit, planting trg_second_hospital_stabilization_oath, even as Boston's third hospital signs for $9M. Claire, Delgado, and Assistant AG Catherine Walsh disarm Alcott's Rutledge coercion trap with a signed Neutral-Access Chapter 176J Rule, while Osei catches Ferrara deleting 61,000 two-quarter non-responding shift workers in column 19, turning Patricia Brennan decisively and planting trg_open_forum_empirical_falsification_bar. Holdings accelerates Novak's $28M axe to Monday 6:00 PM; at Monday 9:45 AM in Moakley Courtroom 12, Judge Robert Takahashi denies Alcott's Motion to Strike and sets a 1:30 PM untruncated proof ultimatum, launching Beat 240's razor-sharp five-hour Season 4 Finale runway as Alcott lodges an emergency CMS pass-through hold letter AND Ferrara couriers a sealed 12-page Final Untruncated Counter-Appendix to NEUP."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 235,
      "timestamp": "2027-03-26T22:20:00Z",
      "scene_title": "Bound in Daylight",
      "player_input": "Advancing eight hours and five minutes into quiet, clear Friday night at 10:20 PM inside our top-floor Cambridge guesthouse room after sharing warm bread and dry cider down on Mass Ave to celebrate Miriam's morning dissertation submission, I set her freshly stamped Alder Ridge registrar receipt right beside Beat Sixteen's creased white index card and my intact October 2028 Bern censure slip (eighteen and a half honest months remaining, zero Alder Ridge soil stepped upon) under the shaded amber lamp. Telling wholly trigger-free Miriam quietly that watching her drive up to Vermont alone, turn in Stowe without one compromised syllable, and sit back beside me as an MIT verifier certified sixty-one thousand hidden denominators felt like watching the whole story come clean, I click off the desk lamp and draw her slowly against me when she crosses the braided rug into the golden glow.",
      "clean_script": "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT\n\nClear March starlight rests along the brick dormer sill. Warm amber bedside light gleams across Miriam's stamped Stowe registrar receipt, Beat Sixteen's creased white card, and Konrad's intact Bern slip as Miriam steps smoothly into his arms.\n\nMIRIAM\nNine o'clock sharp this morning, Arthur met me on the Montpelier diner steps with warm rye bread, the registrar stamped my final bound Stowe dissertation in blue ink without one footnote altered, and you stayed right here in Cambridge honoring every foot of your campus ban without a single bitter word.\nThen five hours later we sat side by side watching an MIT biostatistician verify Equation Twelve at zero-point-eight-three-eight percent and catch sixty-one thousand deleted shift workers right in front of Patricia Brennan. Look at my registrar receipt lying beside Beat Sixteen's card, Konrad. Not one string ever tied to my wrist, and not one shortcut left anywhere in this room.\n\nShe slides warm hands up his flannel collar, rising smoothly to meet his mouth in a slow, lingering kiss.\n\nMIRIAM\nMmm... kiss me slow like that again, Konrad, letting your mouth stay warm across mine before you brush gently along the line of my jaw and down the quiet curve of my throat. Feel how light my shoulders finally feel tonight with Stowe stamped and settled? Slide both warm hands smoothly beneath the soft wool along my waist and ribs and pull me flush against your chest.\nYes... right there along the warm hollow below my collarbone, slow and unhurried while my fingers weave gently into the hair at your nape. Ease the soft knit cleanly off my shoulder and draw me down beside you onto the heavy wool quilt.\n\nFolded wool settles across the painted chair as warm amber lamplight holds skin flush against warm skin beneath starlit glass.\n\nMIRIAM\nStay right here close over me, warm palms resting steady down my spine and hip while your lips return soft and deep to mine without hurrying a single breath of the night. Five months since you brought two dark Sumatran cups to a rainy table, and tonight every single hour we choose this room belongs strictly to two free adults who earned the daylight. Tomorrow morning forty-eight hours to Monday starts for real. Tonight hold me close against you, kiss me slowly, and let Cambridge sleep until dawn."
    },
    {
      "beat_id": 236,
      "timestamp": "2027-03-27T08:15:00Z",
      "scene_title": "Forty-Eight Hours to Moakley",
      "player_input": "Cutting cleanly across a nine-hour-and-fifty-five-minute overnight fade-to-black into bright, frost-washed Saturday morning at 8:15 AM, March twenty-seventh inside our sunlit Cambridge guesthouse parlor, I press two steaming mugs of openly bought Briggs dark Sumatran coffee beside the face-up store receipt, Miriam's stamped Stowe dissertation receipt, Beat Sixteen's creased white index card, and my intact October 2028 Bern censure slip as Miriam joins me in her thick cream cardigan. Stepping cleanly two paces back from the oak parlor table as Claire Hargrove, Dr. Rachel Solis, Dr. Nora Lindholm, and Chief Examiner Martha Delgado arrive carrying Beacon Hill's signed Neutral-Access Rule and Prof. Gert dials live from Montpelier, I absorb Julian Ferrara's Saturday dawn federal ambush without blinking.",
      "clean_script": "FADE TO BLACK.\n\nINT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING\n\nBright Saturday sun warms wet Cambridge brick. Wearing her thick cream cardigan beside her stamped Stowe receipt, Miriam sets steaming dark Sumatran mugs on oak as Delgado, Claire, Rachel, and Nora gather around Prof. Gert on speaker while Konrad steps two paces back.\n\nMARTHA DELGADO\nGood news first before the coffee cools, and congratulations on stamping Stowe cleanly yesterday morning, Miriam! Governor's budget counsel signed our Neutral-Access Chapter One-Seventy-Six-J Stabilization Rule at five o'clock last night: strictly vendor-neutral safety-net access keyed solely to audited uncompensated ER losses over twelve million, shielding BOTH Baystate's thirty-four million AND Merrimack Valley's twenty-eight million cleanly under Rutledge!\nNow brace for what Steven Alcott and Julian Ferrara dropped onto federal PACER at seven-thirty this morning! First, an Emergency Federal Motion to Strike seeking to bar Judge Robert Takahashi from reading Professor Osei's sixty-one-thousand-row truncation audit AND Baystate and Merrimack's ER tables as 'unverified academic commentary' ahead of Monday nine-thirty!\n\nCLAIRE HARGROVE\nAnd read the second hammer Gregory Novak just forwarded off his Lowell inbox at seven-forty-five, Martha! Northstar Holdings did NOT wait for Wednesday March thirty-first! They formally accelerated Merrimack Valley's twenty-eight-million-dollar stop-loss credit review straight to MONDAY, MARCH TWENTY-NINTH AT SIX-ZERO-ZERO PM, nine hours after Judge Takahashi opens court!\nIf Judge Takahashi takes Monday morning under advisement for even forty-eight hours without denying Northstar's ERISA injunction from the bench, Holdings triggers Novak's credit freeze at six PM Monday night!\n\nPROF. GERT (OVER SPEAKER)\nMorning, Cambridge! Pension still permanently gone, Tobias Marsh keeping Judge Morales's First Circuit clerkship firewall at one hundred percent absolute zero contact up in Burlington, and Assistant AG Catherine Walsh already called my Montpelier desk about Alcott's motion to strike!\nAlcott can whine about academic commentary all weekend, yet Professor Osei's sixty-one-thousand-row catch comes straight out of Northstar's OWN five-state file! Put Osei's recorded NEUP transcript right beside Baystate's fourteen-point-six and Merrimack's thirteen-point-one sworn hospital affidavits, and Judge Takahashi has zero legal excuse to keep that door shut!\n\nRACHEL SOLIS\nAnd notice what stays spotless across all of it: zero HIPAA patient names touched anywhere, our four-city Open Utility Board holding seventy-nine-point-five percent cleanly, and tomorrow afternoon at two-thirty inside Boston Public Library's Civic Annex we lock BOTH Monday fronts into one unified clock with Victor Castellano and Gregory Novak face-to-face!\n\nMIRIAM\nNeutral-Access Chapter One-Seventy-Six-J signed in ink on the left, Alcott's motion to strike and Novak's Monday six PM credit axe on the right, and forty-eight hours until Judge Robert Takahashi bangs the gavel at Moakley Courthouse! Drink your dark Sumatran hot, Konrad; Sunday afternoon at Copley Square we align every single row."
    },
    {
      "beat_id": 237,
      "timestamp": "2027-03-28T14:30:00Z",
      "scene_title": "The Neutrality Clause",
      "player_input": "Advancing thirty hours and fifteen minutes into crisp, wind-swept Sunday afternoon at 2:30 PM, March twenty-eighth inside Boston Public Library's green-lamped Civic Annex overlooking Copley Square, I honor my intact October 2028 Bern censure strictly by taking my silent seat six full feet back along the cold stone windowsill beside my self-paid T receipt and closed Section Four-Point-Three erratum so zero federal litigation or hospital consulting crosses my rail. Listening completely still as Merrimack Valley CEO Gregory Novak vents raw executive fury over Northstar Holdings accelerating his twenty-eight-million-dollar credit freeze straight onto Monday at six PM, I watch Chief Examiner Martha Delgado, Assistant AG Catherine Walsh, Victor Castellano, Claire Hargrove, Dr. Rachel Solis, Dr. Nora Lindholm, and wholly trigger-free Miriam lock both Monday arenas into one disciplined timetable.",
      "clean_script": "INT. BOSTON PUBLIC LIBRARY CIVIC ANNEX - AFTERNOON\n\nBright March sun cuts through arched Copley windows onto green bankers' lamps. Konrad sits silent six full feet back along the stone sill beside his Bern slip as Gregory Novak slams Holdings' Monday 6:00 PM acceleration letter flat onto oak opposite Martha Delgado, Catherine Walsh, Victor Castellano, Claire, Rachel, Nora, and Miriam.\n\nGREGORY NOVAK\nQuit waving your neat vendor-neutral rule across oak for ten seconds, Claire and Rachel, and read the timestamp at the bottom of Holdings' fax! MONDAY, MARCH TWENTY-NINTH AT SIX-ZERO-ZERO PM! Not Wednesday March thirty-first! Nine hours after Judge Robert Takahashi bangs his gavel tomorrow morning!\nYou lawyers all love saying 'we have a strong appellate posture'! Well, if Judge Takahashi listens politely tomorrow at nine-thirty and says 'taken under advisement, written opinion Thursday,' Northstar Holdings pulls my twenty-eight-million-dollar credit line at six o'clock Monday night and nine hundred Merrimack Valley nurses walk into Tuesday morning with frozen hospital payroll!\n\nCATHERINE WALSH\nFair hit, Mr. Novak, and I am NOT selling you appellate slogans! Because Holdings served that Monday six PM acceleration letter in writing, I filed an emergency Cross-Motion for Same-Day Bench Disposition with Judge Takahashi's clerk at noon today, attaching Holdings' own fax as proof of imminent irreparable harm! And remember: under Martha's signed Neutral-Access Chapter One-Seventy-Six-J Rule, Massachusetts's stabilization backstop stands legally EFFECTIVE RIGHT NOW unless Judge Takahashi explicitly enjoins it!\n\nMARTHA DELGADO\nHold steady, Greg. Tomorrow at nine-thirty in Moakley Courtroom Twelve, Catherine puts BOTH Baystate's fourteen-point-six-percent ER ledger AND your thirteen-point-one-percent Lowell ledger right beside Professor Osei's sixty-one-thousand-row truncation audit! Once Judge Takahashi sees Northstar deleted sixty-one thousand shift workers out of its own five-state file, Steven Alcott's ERISA injunction collapses before afternoon!\n\nVICTOR CASTELLANO\nI am sitting right beside you in row one tomorrow at nine-thirty, Greg, carrying Baystate's sworn binder, and my March thirty-first stop-loss cliff rides on the exact same gavel. Neither of us blinks in front of Julian Ferrara.\n\nNORA\nAnd while Claire, Rachel, Victor, Greg, Martha, and Catherine hold Moakley Courthouse through midday recess, at two PM sharp in Cambridge Professor Bernard Kowalczyk, Patricia Brennan, Evelyn Park, and MIT Verifier Samuel Osei open our final three-hour NEUP Open Named Peer-Review Forum closing at five PM! If Julian Ferrara fails to hand Osei an untruncated five-state run reconciling page twenty-two, his forty-page rebuttal dies in daylight right as Judge Takahashi finishes Boston!\n\nMIRIAM\nNine-thirty sharp at Moakley Courtroom Twelve, two PM sharp in Cambridge, six PM on Merrimack's corridor, and Tobias staying completely unreachable inside Judge Morales's First Circuit firewall! Rest tonight, everyone; tomorrow morning every single card lands face-up in Boston."
    },
    {
      "beat_id": 238,
      "timestamp": "2027-03-28T20:15:00Z",
      "scene_title": "The Quiet Before Nine-Thirty",
      "player_input": "Advancing five hours and forty-five minutes into hushed Sunday evening at 8:15 PM inside our lamp-lit Cambridge guesthouse parlor thirteen hours before Moakley Federal Courthouse opens, I brew three plain mugs of herbal tea and lay Beat Sixteen's creased white index card cleanly beside Miriam's stamped Stowe dissertation receipt, my intact October 2028 Bern censure slip (eighteen and a half honest months remaining, one hundred percent pre-October-2028 press royalties escrowed), and my MIT-verified Section Four-Point-Three erratum. Listening quietly as Prof. Gert checks in briefly from Montpelier and Dr. Nora Lindholm closes her final four-decimal diagnostic script for tomorrow afternoon's NEUP forum, I ask Nora softly without a single grand speech how this room feels compared to the rainy October library table where all three of us first met.",
      "clean_script": "INT. CAMBRIDGE GUESTHOUSE PARLOR - NIGHT\n\nAmber light warms Beat Sixteen's card, Miriam's Stowe receipt, and Konrad's Bern slip beside Prof. Gert on speaker.\n\nPROF. GERT (OVER SPEAKER)\nTwo minutes flat from Montpelier, everyone, before Ruth pulls the kettle off the stove! First, our honest balance sheet stands clean tonight: pension still permanently gone, Amherst's two deferred fellows still honestly bridged to autumn, Konrad's Bern order and Alder Ridge ban honored to the inch, AND Tobias Marsh keeping Judge Morales's First Circuit firewall one hundred percent spotless in Burlington!\nSecond, I double-checked the Federal Register before supper: Northstar filed ZERO new CMS corrections over the weekend. Wait until Judge Robert Takahashi hears tomorrow morning that sixty-one thousand deleted shift workers sit straight underneath Equation Four! Sleep six real hours, all three of you; I will keep Montpelier's terminal awake from seven sharp. Good night!\n\nThe speaker clicks off. Nora shuts her laptop with a dry smile.\n\nNORA\nYou really want to compare tonight to October fifteenth in that rainy seminar library, Konrad? Five months ago I walked in furious over a sticky note, stole a sip straight out of Miriam's dark Sumatran coffee mug out of pure spite, and chased an eighteen-hour parlor wager just to prove I could read a room!\nTonight I hold an NDA-free Six-University Lectureship, twenty-two thousand public audit downloads, and a heteroskedastic Wald test that made Patricia Brennan tell Julian Ferrara truncation bias is not an opinion. Zero parlor cues, zero bought chairs, and for the first time in my life the room does NOT feel empty after the hand closes. Get some real sleep, you two; eight-forty-five sharp at Moakley security tomorrow!\n\nThe latch clicks shut behind Nora. Miriam touches Beat Sixteen's card softly.\n\nMIRIAM\nListen to what Nora just said walking out that door: the room does not feel empty anymore. Ninety percent of every institution still runs on gravity, hidden denominators, and polite pressure, Konrad. Tomorrow at nine-thirty in Moakley Courtroom Twelve, and tomorrow at two PM in Cambridge, we find out how far the remaining ten percent carries both rooms in daylight. Turn off the parlor lamp; tomorrow starts early."
    },
    {
      "beat_id": 239,
      "timestamp": "2027-03-29T09:45:00Z",
      "scene_title": "Moakley Courtroom Twelve",
      "player_input": "Advancing thirteen hours and thirty minutes into blinding harbor sunlight at 9:45 AM Monday, March twenty-ninth inside U.S. District Judge Robert Takahashi's soaring Courtroom Twelve at Boston's Moakley Federal Courthouse, I keep my wool coat folded across my knees and sit completely silent behind the rear wooden public gallery rail beside wholly trigger-free Miriam and Dr. Nora Lindholm with my intact October 2028 Bern censure slip flat inside my breast pocket (honoring both Bern's unpaid author rail and Tobias Marsh's absolute zero-contact First Circuit isolation). Watching Northstar federal ERISA litigator Steven Alcott press Commonwealth Metro Health's nine-million-dollar affidavit and his Motion to Strike Osei's audit while Judge Takahashi slices straight through BOTH counsel tables, I stay stone-still as Assistant AG Catherine Walsh, Chief Examiner Martha Delgado, Victor Castellano, and Gregory Novak answer on sworn federal record and Takahashi turns his razor gaze directly onto Julian Ferrara.",
      "clean_script": "INT. MOAKLEY U.S. DISTRICT COURTHOUSE COURTROOM 12 - MORNING\n\nHarbor sun crosses pale oak. Konrad, Miriam, and Nora watch behind the rail as Judge Robert Takahashi cuts off Steven Alcott before Walsh, Delgado, Claire, Rachel, Castellano, Novak, and Ferrara.\n\nSTEVEN ALCOTT\nYour Honor, Commonwealth Metro Health's sworn affidavit confirms Massachusetts's freeze threatens immediate market disruption across employer-bridge stop-loss plans! Even rewritten Friday night, Chief Examiner Delgado's Chapter One-Seventy-Six-J Stabilization Pool distorts federally protected ERISA reinsurance pricing! We urge the Court to strike Professor Osei's unverified Cambridge commentary and enjoin Massachusetts's May first freeze immediately!\n\nJUDGE ROBERT TAKAHASHI\nSit down, Mr. Alcott; first let me grill the Commonwealth just as hard! Ms. Walsh and Chief Examiner Delgado, look me in the eye: if Commonwealth Metro Health applied for your Neutral-Access Chapter One-Seventy-Six-J Stabilization Pool tomorrow morning while KEEPING Northstar's adherence rider intact, would Massachusetts fund their audited uncompensated ER losses over twelve million on identical terms? Yes or no!\n\nMARTHA DELGADO\nUnqualified YES under oath, Your Honor! Strictly vendor-neutral audited uncompensated ER metrics under Rutledge versus PCMA, zero benefit-design coercion! And with the Court's leave, Massachusetts enters sworn zero-PII adult ER ledgers from TWO safety-net hospital networks breaking Northstar's cartel right here in row one: Baystate CEO Victor Castellano documenting a fourteen-point-six-percent Quarter Four shift-worker ER surge, AND Merrimack Valley CEO Gregory Novak documenting a thirteen-point-one-percent surge while staring down Holdings' accelerated six PM credit freeze tonight!\n\nNovak confirms his sworn binder beside Castellano. Takahashi taps Alcott's motion and turns onto Ferrara.\n\nJUDGE ROBERT TAKAHASHI\nNorthstar's Motion to Strike is DENIED! Professor Samuel Osei's audit examined Northstar's OWN five-state file! Mr. Ferrara, step to the lectern: your Amended CMS Thirteen-Thirty-Two Supplement filed Tuesday relies verbatim on Equation Four's symmetric shift-worker elasticity while TWO Massachusetts hospitals swear adult ER admissions surged thirteen to fourteen percent AND an independent MIT biostatistician caught your preprocessing script deleting SIXTY-ONE THOUSAND two-quarter non-responders!\nThis Court will NOT take a six PM hospital payroll axe under advisement blindly! We recess until ONE-THIRTY PM SHARP! At one-thirty, Mr. Ferrara, you place Northstar's UNTRUNCATED zero-PII shift-work ER-versus-copay reconciliation onto my bench, OR I enter an immediate bench order denying your ERISA injunction under Rutledge and referring CMS Appendix C to Washington! Recessed until one-thirty!"
    },
    {
      "beat_id": 240,
      "timestamp": "2027-03-29T12:15:00Z",
      "scene_title": "Five Hours to Print Lock",
      "player_input": "Advancing two hours and thirty minutes through tense midday preparations to 12:15 PM Monday, March twenty-ninth inside the soaring glass harbor corridor of Moakley Federal Courthouse seventy-five minutes before Judge Robert Takahashi reconvenes Courtroom Twelve and one hour and forty-five minutes before New England University Press's closing Open Forum opens in Cambridge, I stand cleanly six full feet back beside the sunlit harbor rail holding two plain paper cups of black coffee with Beat Sixteen's creased white index card, Miriam's stamped Stowe receipt, and my intact October 2028 Bern censure slip (eighteen and a half honest months untouched, zero royalties taken before October 2028) resting flat inside my coat. Watching Assistant AG Catherine Walsh hurry back from the federal clerk's desk toward Martha Delgado, Claire Hargrove, Dr. Rachel Solis, Victor Castellano, and Gregory Novak right as Dr. Evelyn Park rings live on Nora's speakerphone from Cambridge, I lift my plain paper cup quietly toward wholly trigger-free Miriam as Season Four's final five-hour gauntlet locks shut.",
      "clean_script": "INT. MOAKLEY U.S. DISTRICT COURTHOUSE HARBOR CORRIDOR - MIDDAY\n\nDazzling noon light flashes across Boston Harbor beyond towering glass. Konrad stands six clear feet back beside Miriam with two plain coffee cups as Assistant AG Catherine Walsh strides briskly from the clerk's desk toward Delgado, Claire, Rachel, Castellano, and Novak while Dr. Evelyn Park rings live on Nora's speakerphone.\n\nCATHERINE WALSH\nBrace yourselves, seventy-five minutes to one-thirty! Steven Alcott just notified Judge Takahashi's clerk that Julian Ferrara is lodging an emergency Washington CMS Subsidy Pass-Through Hold Letter right before one-thirty, warning that denying Northstar's ERISA stay triggers an immediate federal review of Massachusetts's Health Connector subsidy match! Alcott is trying to spook Judge Takahashi off a same-day bench ruling so Holdings' six PM credit axe still hits Merrimack Valley tonight!\n\nMARTHA DELGADO\nWait until Prof. Gert and Rachel pull the exact federal waiver docket signature off that Washington letter before one-thirty, Catherine! No acting CMS staff letter overrides Supreme Court Rutledge law when Northstar deleted sixty-one thousand shift workers from its own filing! Greg, Victor, stay glued to row one!\n\nDR. EVELYN PARK (OVER SPEAKER)\nAnd here is Clock Two across the Charles River right on top of Boston, Konrad, Nora, and Miriam! Five minutes ago Julian Ferrara's courier dropped a red-sealed TWELVE-PAGE FINAL UNTRUNCATED COUNTER-APPENDIX straight onto Professor Samuel Osei's desk beside Bernard Kowalczyk and Patricia Brennan!\nFerrara claims that EVEN RE-WEIGHTING all sixty-one thousand non-responders back into his five-state pooled variance matrix STILL breaks Chapter Four's solvency bound! Professor Osei opens the final three-hour recorded forum at TWO-ZERO-ZERO PM SHARP, closing at FIVE-ZERO-ZERO PM PRINT LOCK! Split your team cleanly right now: Cambridge needs Konrad and Nora in that assembly chamber by one-forty-five!\n\nCLAIRE HARGROVE\nSplit clean right now! Martha, Catherine, Rachel, Victor, Greg, and I hold Moakley Courtroom Twelve at one-thirty against Alcott's CMS hold letter before Holdings' six PM axe falls! Nora, Konrad, and Miriam take the Red Line straight across the river to face Samuel Osei, Patricia Brennan, and Ferrara's twelve sealed pages at two sharp! And Tobias stays one hundred percent zero-contact in Burlington!\n\nNORA\nTwelve sealed pages claiming sixty-one thousand re-weighted shift workers STILL save page twenty-two?! I will bet my Six-University lectern Julian Ferrara swapped in a synthetic risk-weight multiplier on page eight! Grab your bound proofs, Konrad; we catch the twelve-thirty train to Harvard Square!\n\nThe speaker clicks off. Against blazing harbor glass, Miriam clinks her plain paper coffee cup gently against Konrad's beside Beat Sixteen's creased card and her stamped Stowe receipt.\n\nMIRIAM\nSeventy-five minutes to Judge Takahashi's gavel, one hundred minutes to Professor Osei breaking twelve sealed pages in Cambridge, five hours to print lock, six hours to Merrimack's credit axe, forty-eight hours to Baystate's March thirty-first cliff, eighteen honest months still untouched on Bern, and not one string ever tied to my wrist. Drink your coffee while it is hot, Konrad. Five hours to finish Season Four in daylight."
    }
  ]
}
```

---

## 3. Season 4 Act III Complete Ledger & Season 4 Finale Launchpad (Entering Beat 241)

- **Cumulative Status:** **240 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-03-29T12:15:00Z`, 165 days across Seasons 1-3 + Season 4 Acts I-III).
- **Season 4 Act III Breakthroughs & The Twin 5-Hour Monday, March 29 Finale Gauntlet:**
  1. **Boston Moakley Federal Courtroom 12 (`1:30 PM` Reconvene, `6:00 PM` Novak $28M Axe, `Wed Mar 31` Baystate $34M Cliff):** After CMS issued a 72-hour Appendix C deficiency notice, Julian Ferrara and federal ERISA litigator Steven Alcott filed an Amended CMS 1332 Supplement (which Prof. Gert caught STILL hard-coding page 22's synthetic symmetry in Equation 4!) and moved to strike Massachusetts's Chapter 176J Stabilization Pool as ERISA coercion. Merrimack Valley CEO **Gregory Novak** ($14.1M uncompensated ER, $28M Northstar Holdings corridor, 13.1% Q4 adult ER surge) refused Northstar's hardship affidavit even during Beacon Hill's 48-hour hold (`trg_second_hospital_stabilization_oath`), while Boston's third hospital network (Commonwealth Metro Health) signed with Northstar for a $9M guarantee. Claire Hargrove, Chief Examiner Martha Delgado, and Assistant AG **Catherine Walsh** disarmed Alcott's *Rutledge* coercion trap with Governor's budget counsel's signed **Neutral-Access Chapter 176J Stabilization Rule** (covering all safety-net hospitals with >$12M audited ER losses identically). Holdings retaliated by accelerating Novak's $28M review to **Monday 6:00 PM**, prompting Walsh's emergency Same-Day Bench Motion. At Monday 9:45 AM in Moakley Courtroom 12, **Judge Robert Takahashi** validated Delgado's Neutral-Access oath, admitted both Baystate's 14.6% and Merrimack's 13.1% sworn ER ledgers, DENIED Alcott's Motion to Strike Osei's audit, and ordered Ferrara to produce untruncated reconciliation at **1:30 PM sharp** or face immediate bench denial. At 12:15 PM recess, Alcott moved to lodge an emergency **Washington CMS Subsidy Pass-Through Hold Letter** trying to stall Takahashi past 6:00 PM!
  2. **Cambridge NEUP Open Named Peer-Review Forum (`2:00 PM -> 5:00 PM` Print Lock):** Dissecting Ferrara's 40-page signed rebuttal, Nora and Rachel exposed page 22's synthetic symmetry flaw AND a real page-31 boundary gap in Konrad's Chapter 4.3 (Equation 12). Konrad conceded the edge case cleanly before MIT Lead Verifier **Prof. Samuel Osei** and skeptic **Prof. Patricia Brennan**, then filed a signed **0.84% Bounded Covariance Erratum** independently replicated at MIT (0.838%). Nora refuted page 22 via a heteroskedastic Wald test (`p < 0.0001`). When Ferrara staked a 410,000-adult five-state dataset, Prof. Osei caught column 19 silently deleting **61,000 two-quarter non-responding shift workers** as 'attrited non-participants', flipping conservative skeptic Patricia Brennan decisively ('Truncation bias is NOT an academic opinion') and locking `trg_open_forum_empirical_falsification_bar`! At 12:15 PM Monday, Dr. Evelyn Park warned that Ferrara's courier just delivered a **sealed 12-page Final Untruncated Counter-Appendix** claiming re-weighted five-state variance still breaks Chapter Four before 5:00 PM print lock!
- **Permanent Irreversible Costs & Ethics Invariants Honored 100% (NEVER Retcon):**
  - **Konrad Lindner (`pc_konrad`):** October 2028 Swiss censure intact (**~18.5 months remaining**); permanent Alder Ridge campus ban honored (stayed in Cambridge while Miriam submitted Stowe Friday morning); strictly unpaid/unaffiliated author rail + **100% pre-Oct-2028 press royalties waived into public open-data library escrow**.
  - **Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)** across all 240 beats; cleanly submitted her final bound Stowe dissertation committee copy to Alder Ridge's registrar Friday, March 26.
  - **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement remains permanently forfeited.
  - **Amherst 2 Deferred Fellows:** Remain honestly deferred to Autumn 2027 on bridge stipends.
  - **Dr. Nora Lindholm (`npc_nora`, age 24):** Sovereign NDA-free Six-University Open-Econometrics Lecturer (>22,000 downloads).
  - **Tobias Marsh (`npc_tobias`, age 26):** **100% ABSOLUTE ZERO-CONTACT First Circuit appellate clerkship firewall** under Judge Morales across all 16 beats.
  - **Consenting Adults Only:** Zero minors, zero disabled characters anywhere in Season 4 (cohorts strictly consenting working adults aged 25-64; zero individual HIPAA PII touched).
- **Trigger Registry Entering Chunk 18 / Season 4 Finale (7 Active, ZERO on Miriam!):**
  - `trg_monograph_open_referee_clause` (`active`, target: `npc_nora`)
  - `trg_health_tier_sunlight_rule` (`active`, target: `npc_claire_hargrove`)
  - `trg_actuarial_solvency_denominator_oath` (`active`, target: `npc_martha_delgado`)
  - `trg_hospital_stop_loss_daylight_oath` (`active`, target: `npc_victor_castellano`, March 31 Stop-Loss Cliff)
  - `trg_editorial_board_open_forum_standard` (`active`, target: `npc_bernard_kowalczyk`, Monday March 29 5:00 PM Print Lock)
  - `trg_second_hospital_stabilization_oath` (`active`, target: `npc_gregory_novak`, Monday March 29 6:00 PM Credit Axe)
  - `trg_open_forum_empirical_falsification_bar` (`active`, target: `npc_samuel_osei`, Monday March 29 2:00-5:00 PM Untruncated Audit)
