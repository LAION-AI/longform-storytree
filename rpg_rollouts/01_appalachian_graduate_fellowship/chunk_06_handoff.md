# Subagent Rollout Handoff Pack — Chunk 06

- **Scenario:** `appalachian_graduate_fellowship` — *The Alder Ridge Seminar*
- **Beat Window:** Beat `53` → Beat `64` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-10-23T23:15:00Z` (Friday, Oct 23, 2026 — 11:15 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `12` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `12` JSON beats to `chunk_06_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `07`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 52)

```json
{
  "scenario_id": "appalachian_graduate_fellowship",
  "next_beat_id": 53,
  "current_clock_iso": "2026-10-23T23:15:00Z",
  "current_day_label": "Friday, Oct 23, 2026 — 11:15 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_sisyphus_curiosity",
      "name": "The Unfinished Hypothesis Loop",
      "status": "active",
      "targets": [
        "npc_miriam"
      ],
      "alert": "TIMER_TICKING (0.0h / 12.0h)",
      "condition": "Whenever Miriam feels tempted to abandon her self-observation experiment or report anomalies to Professor Gert, a sharp intellectual curiosity flare makes solving the paradox herself feel irresistibly urgent—while leaving her analytical skepticism 100% intact.",
      "exceptions": [
        "Does not suppress fear if physical danger appears",
        "Does not stop her from confiding partial doubts to Tobias"
      ],
      "hard_invariants": [
        "Miriam retains full critical intellect and journals every anomaly honestly",
        "Cannot be dissolved without explicit counter-cue"
      ],
      "intensity_driver": "aligned_with_ten_percent_witness_standard_for_live_saturday_testimony",
      "collision_warnings": [
        "npc_miriam: collides with trg_ten_percent_witness_rule"
      ]
    },
    {
      "trigger_id": "trg_open_charter_mirror",
      "name": "The Unredacted Methodology Rule",
      "status": "active",
      "targets": [
        "npc_hannah_okafor"
      ],
      "alert": "TIMER_TICKING (0.0h / 48.0h)",
      "condition": "Whenever Dr. Hannah Okafor prepares to treat Walter Penn's receivership narrative as settled institutional fact within forty-eight hours, her twenty-year accreditation-auditor rigor compels her to test every witness claim against primary unedited timestamps, demanding equal scrutiny of university counsel's external witness solicitation and Zurich's AARC referral before signing any Section 9 receivership extension.",
      "exceptions": [
        "Suspended immediately if Prof. Gert or any Alder Ridge fellow withholds, alters, or interferes with a witness or seminar minute during the audit",
        "Overridden if the Board of Trustees votes by two-thirds majority to revoke her independent examiner mandate prior to Saturday noon"
      ],
      "hard_invariants": [
        "Dr. Okafor remains 100 percent impartial, unsentimental, and fully willing to penalize Konrad or Alder Ridge for any genuine documented violation",
        "Cannot be dissolved without Dr. Okafor signing her final compliance report aloud on the record"
      ],
      "intensity_driver": "racing_penns_accelerated_1130am_bylaw_14_exception_2_vote"
    },
    {
      "trigger_id": "trg_ten_percent_witness_rule",
      "name": "The Ten-Percent Witness Standard",
      "status": "active",
      "targets": [
        "npc_miriam"
      ],
      "alert": "TIMER_TICKING (0.0h / 36.0h)",
      "condition": "Whenever Miriam feels pulled to edit, soften, or withhold her Beat 1-2 methodological anomalies to shield Konrad from Walter Penn's compliance panel within thirty-six hours, her Beat 1 ethnographic conviction that the remaining ten percent only counts when someone sees social gravity clearly and still chooses where to put their feet compels her to place her unredacted methodological record into open daylight on her own sovereign terms, colliding directly with her private unfinished-hypothesis loop.",
      "exceptions": [
        "Suspended immediately if Konrad attempts to rehearse, steer, or script a single sentence of her testimony",
        "Overridden if the AARC panel chair bars Miriam from entering Dr. Helene Keller's sworn Basel attestation alongside her journal excerpts"
      ],
      "hard_invariants": [
        "Miriam retains 100 percent sovereign authority to keep private personal pages outside October 15-16 strictly sealed",
        "Cannot be dissolved until Miriam delivers her sworn opening statement at the AARC hearing aloud"
      ],
      "intensity_driver": "primed_for_sovereign_opening_statement_ahead_of_live_basel_bridge",
      "collision_warnings": [
        "npc_miriam: collides with trg_sisyphus_curiosity"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_konrad": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "route12_cabin",
        "emotional": "austere_unarmored_poise -> razor_eve_of_finale_stillness",
        "cover_intact": true,
        "knowledge_gained": "bylaw_14_vote_at_1130am_saturday_and_lindqvist_landing_burlington_at_dawn_to_testify_in_person"
      }
    },
    "npc_miriam": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "route12_cabin",
        "age": 25,
        "role": "anthropology_phd_fellow",
        "emotional": "incandescent_sovereign_readiness -> stark_unblinking_finale_resolve",
        "trust_in_konrad": "unshakeable_chosen_intimacy_beyond_institutional_loss",
        "cognitive_beliefs": "confirms_attraction_is_authentic_chosen_meaning_not_engineered_appetite",
        "knowledge_gained": "bylaw_14_moved_to_1130am_and_lindqvist_testifying_in_person_beside_delaney_at_noon",
        "physiological": "warm_flushed_unhurried_sensual_closeness",
        "clothing_appearance": "cream_wool_sweater_neat_over_dark_trousers"
      }
    },
    "npc_nora": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "route12_cabin",
        "age": 24,
        "role": "economics_fellow_rival",
        "emotional": "razor_dry_focus -> icy_unsentimental_resolve",
        "secret_interest": "behavioral_persuasion",
        "cognitive_beliefs": "commits_to_auditing_hidden_cost_of_lindqvist_econometrica_offer",
        "psychological_defense": "dropped_performative_wager_bravado",
        "knowledge_gained": "lindqvist_flying_back_in_person_and_bylaw_14_moved_to_1130am",
        "social_relational": "refuses_konrads_offer_to_remove_her_name_and_hands_over_11_minute_zurich_hash_gap"
      }
    },
    "npc_tobias": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "route12_cabin",
        "age": 26,
        "role": "law_fellow_confidant",
        "emotional": "sharp_trial_lawyer_fire -> cold_battle_ready_clarity",
        "cognitive_beliefs": "notices_unusual_intimacy_and_tension_between_miriam_and_konrad",
        "knowledge_gained": "bylaw_14_vote_moved_to_1130am_and_lindqvist_landing_burlington_at_dawn",
        "social_relational": "formally_ends_personal_representation_of_konrad_while_freely_defending_seminar_and_miriam"
      }
    },
    "npc_prof_gert": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "route12_cabin",
        "age": 54,
        "role": "ethics_board_chair_antagonist",
        "emotional": "austere_unyielding_liberation -> granite_dawn_readiness",
        "social_relational": "commits_to_unsealing_2019_transcript_at_cost_of_emeritus_pension_supplement",
        "knowledge_gained": "bylaw_14_vote_moved_to_1130am_and_lindqvist_arriving_in_person_saturday"
      }
    },
    "obj_field_journal": {
      "entity_type": "object",
      "state": {
        "spatial_location": "faculty_parlor_walnut_table_open_to_oct_15_16",
        "owner": "npc_miriam",
        "entries_count": 20,
        "physical_condition": "unclasped_showing_beat_1_montpelier_roast_and_tuesday_cadence_entries"
      }
    },
    "obj_index_card": {
      "entity_type": "object",
      "state": {
        "spatial_location": "route12_cabin_pine_windowsill",
        "physical_condition": "creased_white_card_resting_dry_beside_two_mugs"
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
        "lighting": "stark_cold_friday_afternoon_glare_across_oak",
        "atmosphere": "explosive_pre_hearing_showdown_over_raw_it_conduit_headers"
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
        "lighting": "bright_cold_noon_sun_across_oak_clerks_counter",
        "atmosphere": "crisp_humiliating_suspension_handover_turned_ambush"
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
        "emotional": "austere_sovereign_farewell -> razor_exacting_alliance",
        "psychological_defense": "forced_to_distinguish_basel_craft_from_zurich_coercion",
        "knowledge_gained": "delaney_ruled_written_basel_attestation_hearsay_and_konrad_signed_irrevocable_campus_waiver",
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
        "location": "overnight_zurich_to_burlington_flight",
        "age": 49,
        "role": "zurich_behavioral_advisory_architect_antagonist",
        "emotional": "cornered_lethal_ice -> scorched_earth_in_person_reckoning",
        "knowledge_gained": "bylaw_14_vote_accelerated_to_1130am_and_he_will_testify_in_person_beside_dr_delaney_at_noon"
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
        "location": "ethics_chamber",
        "age": 57,
        "role": "university_legal_counsel",
        "emotional": "ruthless_institutional_counterstrike -> glacial_endgame_command",
        "knowledge_gained": "okafor_intends_to_recommend_terminating_section_9_unless_revoked_by_bylaw_14"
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
        "lighting": "dying_woodstove_glow_against_sleeting_midnight_glass",
        "atmosphere": "electric_eve_of_joint_hearing_cliffhanger_with_irreversible_stakes_locked",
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
        "location": "montpelier_inn_over_speakerphone",
        "age": 52,
        "role": "outside_compliance_examiner",
        "emotional": "icy_unsparing_judgment -> urgent_tactical_warning",
        "knowledge_gained": "penn_moved_bylaw_14_revocation_vote_to_1130am_saturday_and_lindqvist_boarded_overnight_flight_to_burlington"
      }
    },
    "obj_conduit_audit_log": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_hannah_okafor_authenticated_against_campus_it_mail_relay",
        "spatial_location": "ethics_chamber_dr_okafor_blotter",
        "functional_or_digital_state": "campus_it_verified_240am_wednesday_inbound_relay_from_lindqvist_boston_firm_carrying_montpelier_receipt_and_draft_aarc_petition"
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
        "ownership_possession": "npc_walter_penn_served_to_npc_hannah_okafor",
        "spatial_location": "ethics_chamber_oak_table",
        "functional_or_digital_state": "bylaw_14_trustee_petition_bearing_six_of_seven_required_signatures_to_revoke_dr_okafor_examiner_mandate"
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
        "ownership_possession": "npc_prof_gert_laid_open_on_cabin_pine_table",
        "spatial_location": "route12_cabin_pine_table",
        "functional_or_digital_state": "complete_2019_ethics_transcript_proving_gert_removed_trustee_nephew_for_falsifying_consent_logs"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_miriam": {
      "knows": [
        "Walter Penn moved the Bylaw 14 vote to fire Dr. Okafor up to 11:30 AM Saturday",
        "Martin Lindqvist boarded an overnight Zurich flight landing in Burlington at dawn to testify in person beside Dr. Delaney at noon",
        "Dr. Helene Keller and retired Dr. Heinrich Brunner are locked to testify live at noon once Miriam reads her unredacted Beat 1 ten-percent opening"
      ],
      "falsely_believes": [
        "Martin Lindqvist knows nothing yet about retired Dr. Heinrich Brunner joining Helene Keller's Basel microphone at noon"
      ],
      "hides": [
        "Her quiet electric thrill realizing she gets to face Martin Lindqvist eye-to-eye in open daylight with zero Swiss patrons between them"
      ],
      "must_not_know": [
        "What final desperate offer or threat Martin Lindqvist intends to whisper to trustee Arthur Caldwell or Dr. Delaney before noon"
      ],
      "nested_tom": [
        "Miriam believes Martin Lindqvist thinks flying in overnight will break her nerve on the witness floor"
      ]
    },
    "npc_prof_gert": {
      "knows": [
        "Bylaw 14 vote moved up to 11:30 AM Saturday, requiring his 2019 Caldwell transcript to reach the full trustee table by 11:00 AM sharp",
        "Martin Lindqvist is landing in Burlington at dawn"
      ],
      "falsely_believes": [
        "Trustee Arthur Caldwell will immediately fold once he sees the 2019 transcript unsealed at 11:00 AM"
      ],
      "hides": [
        "His deep steady pride watching his seminar hold together off-campus in freezing sleet"
      ],
      "must_not_know": [
        "How fiercely Walter Penn will try to block entry of the 2019 file on procedural confidentiality grounds at 11:00 AM"
      ],
      "nested_tom": [
        "Gert believes Walter Penn thinks an 11:02 PM schedule jump will catch the seminar sleeping"
      ]
    },
    "npc_nora": {
      "knows": [
        "Martin Lindqvist is flying overnight into Burlington despite Bern's open federal tampering investigation",
        "Penn moved Bylaw 14 to 11:30 AM Saturday"
      ],
      "falsely_believes": [
        "Lindqvist's overnight flight is pure panic rather than a calculated last play with Dr. Delaney"
      ],
      "hides": [
        "Her crisp, fiercely earned satisfaction at facing Martin Lindqvist again with zero Econometrica leverage over her head"
      ],
      "must_not_know": [
        "What secondary compliance challenge Lindqvist prepared in Zurich for the flight over"
      ],
      "nested_tom": [
        "Nora believes Martin Lindqvist thinks she is still smarting over her Econometrica desk rejection"
      ]
    },
    "npc_tobias": {
      "knows": [
        "Penn accelerated Bylaw 14 to 11:30 AM and Lindqvist is arriving in person at noon",
        "He and Nora must certify the IT header exhibit onto the faculty senate register by 10:30 AM"
      ],
      "falsely_believes": [
        "Registering IT's headers with the faculty senate at 10:30 AM will face zero administrative obstruction from Penn's clerk"
      ],
      "hides": [
        "His sharp excitement entering tomorrow's twin 11:00 AM and 12:00 PM showdowns completely free of any hidden strings"
      ],
      "must_not_know": [
        "Whether Walter Penn ordered the clerk's office locked until 11:15 AM Saturday"
      ],
      "nested_tom": [
        "Tobias believes Dr. Okafor thinks the fellows still have one more surprise saved for 11:00 AM"
      ]
    },
    "npc_helene_keller": {
      "knows": [
        "Dr. Delaney excluded her written Basel attestation as hearsay",
        "Konrad waived his campus appeal irrevocably and asked for zero personal favors",
        "Retired Dr. Heinrich Brunner agreed to testify live beside her at 6:00 PM Swiss / 12:00 PM Vermont Saturday"
      ],
      "falsely_believes": [
        "Martin Lindqvist is still inside his Zurich office preparing his Bern tampering defense"
      ],
      "hides": [
        "Her genuine rare admiration seeing Konrad finally trade his own ego completely for honest science"
      ],
      "must_not_know": [
        "That Martin Lindqvist boarded a red-eye to Burlington to testify in person at Alder Ridge tomorrow"
      ],
      "nested_tom": [
        "Keller believes Miriam thinks European patrons only testify when their own ledger is at risk"
      ]
    },
    "npc_martin_lindqvist": {
      "knows": [
        "Bern just proved Zurich manually deleted page seventeen in an eleven-minute gap and opened a formal federal tampering investigation",
        "Dr. Lukas Meier is about to enter a formal ruling on Konrad's admitted pages 1 through 6"
      ],
      "falsely_believes": [
        "Destroying Miriam's Stowe grant via the American Anthropological Review Committee will force Konrad and Miriam into total retreat"
      ],
      "hides": [
        "His hand poised directly over the transmit key for his pre-staged American Anthropological Review Committee contamination referral"
      ],
      "must_not_know": [
        "That Helene Keller will pledge sworn Basel board testimony on Miriam's behalf before leaving Vermont"
      ],
      "nested_tom": [
        "Lindqvist believes Miriam thinks Monday's Appendix C vote keeps her Stowe fieldwork untouchable"
      ]
    },
    "npc_walter_penn": {
      "knows": [
        "Dr. Okafor verified the 2:40 AM Boston-firm email headers and intends to terminate Section 9 receivership",
        "He holds six of seven required trustee signatures for Bylaw 14 and Delaney excluded Keller's written attestation as hearsay"
      ],
      "falsely_believes": [
        "Prof. Gert will never unseal his 2019 transcript at the cost of his own Emeritus pension supplement"
      ],
      "hides": [
        "That Martin Lindqvist is preparing to board an overnight flight from Zurich to testify in person beside Dr. Delaney tomorrow"
      ],
      "must_not_know": [
        "That Prof. Gert plans to drive down to Konrad's Route 12 cabin at dusk carrying his personal bound copy of the 2019 transcript"
      ],
      "nested_tom": [
        "Penn believes Prof. Gert thinks administrative leave removed his last leverage over the Board of Trustees"
      ]
    },
    "npc_hannah_okafor": {
      "knows": [
        "Penn moved her Bylaw 14 revocation vote up to 11:30 AM Saturday via an 11:02 PM quorum waiver",
        "Martin Lindqvist filed an 11:10 PM AARC witness amendment to appear in person at noon"
      ],
      "falsely_believes": [
        "Tobias and Prof. Gert only have her IT header exhibit to counter Penn's six-vote Bylaw 14 bloc at 11:30 AM"
      ],
      "hides": [
        "Her fierce resolve to stay seated in that chamber until the gavel falls regardless of how Penn votes"
      ],
      "must_not_know": [
        "That Prof. Gert is bringing his unsealed 2019 transcript exposing trustee Arthur Caldwell's nephew at 11:00 AM"
      ],
      "nested_tom": [
        "Okafor believes Walter Penn thinks she failed to notice his 11:02 PM board secretary email"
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 47,
      "timestamp": "2026-10-22T16:10:00Z",
      "scene_title": "The 2019 Ghost",
      "player_input": "Advancing one hour and fifty-five minutes to 4:10 PM back in my lone visitor chair inside the ethics chamber, I sit completely silent without steering a single syllable as Miriam places her two unredacted October fifteenth and sixteenth journal leaves cleanly before Dr. Hannah Okafor and Nora steps forward to put her uncoached nine thirty-two stairwell error and her authenticated two-forty AM server routing proof straight onto the official tape. Watching Walter Penn's posture freeze the instant Dr. Okafor registers the American compliance-counsel relay linking Zurich directly to Penn's desk, I keep my eyes locked on the leather folio under Penn's hand as he reaches for his fallback counterstrike.",
      "clean_script": "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - LATE AFTERNOON\n\nRain beats dark glass. Miriam slides her two unredacted October journal leaves cleanly across the oak to Dr. Hannah Okafor, and Nora sets her routing log right beside them.\n\nNORA\nFirst, Dr. Okafor, put this on the tape cleanly: I spoke to Ethan on the stairwell at nine thirty-two solely out of my own stung pride after reading Mr. Penn's abstract. Nobody coached me, Konrad was not even in the corridor, and it will not happen again.\nSecond, read page one of my routing log. That two-forty AM Montpelier coffee PDF did not come from local counsel in Vermont. The relay header routes directly through Zurich Behavioral Advisory's retained American compliance firm in Boston forty-one minutes before Bern opened Wednesday morning.\n\nDr. Hannah Okafor scans Nora's header and lowers her glasses onto Walter Penn.\n\nDR. HANNAH OKAFOR\nMs. Hale's two pages are unredacted and noted, which closes Mr. Lindner's campus appeal permanently. Ms. Lindholm's stairwell error carries a formal reprimand, yet your coaching allegation dies right here, Walter. Now explain why Martin Lindqvist's Boston firm fed university counsel an off-campus witness file before Bern ruled.\n\nWalter Penn withdraws two sealed orders from his folio and lays the first over Prof. Gert's blotter.\n\nWALTER PENN\nYou will get my headers tomorrow at one, Dr. Okafor. First, enter Exhibit Nine: Professor Gert's sealed 2019 ethics-board reprimand for unauthorized panel interference, paired with an emergency three-trustee order placing Professor Gert on administrative leave as Ethics Chair effective five o'clock today.\nSecond, read this three-thirty dispatch from American Anthropological Review Committee Chair Dr. Arthur Delaney. Because Ms. Hale's own October fifteenth notes confirm an undisclosed campus behavioral intervention, Dr. Delaney has merged the AARC Stowe-grant revocation vote directly into Saturday noon's joint trustee hearing, and barred Mr. Lindner from the campus floor as a non-affiliated censured respondent.\n\nMIRIAM\nWait a minute. Dr. Delaney merged an anthropological review into a university trustee vote thirty minutes after we turned in honest pages? That is not oversight, Walter, that is a trapdoor.\n\nPROF. GERT\nYou pulled my 2019 file out of a locked trustee vault to steal Saturday's gavel, Walter. Five o'clock then. I will pack my study files cleanly, and we will see whose 2019 record actually survives sunlight."
    },
    {
      "beat_id": 48,
      "timestamp": "2026-10-22T22:30:00Z",
      "scene_title": "Rain on Cedar",
      "player_input": "Returning off-campus under visitor escort and advancing six hours and twenty minutes into heavy rain-lashed Thursday night at 10:30 PM, I keep the yellow porch lamp lit above the cedar steps of my Route 12 cabin beside a low woodstove fire. When Miriam's Subaru headlights sweep across the wet pines and she steps through the doorway carrying two dry stoneware mugs and the creased white index card from Saturday's overlook after helping Prof. Gert pack his study, I meet her with zero strategic armor, zero parlor cues, and zero self-pity about losing Alder Ridge permanently. I take her damp wool coat cleanly off her shoulders, tell her plainly that choosing her unredacted truth over a campus title was the easiest honest decision I have made in two years, and stay completely present as she steps into the firelight beside me.",
      "clean_script": "INT. ROUTE 12 CEDAR CABIN - NIGHT\n\nRain drums on cedar. Miriam sets two mugs and the creased white index card onto the sill, stepping close in her cream sweater.\n\nMIRIAM\nProfessor Gert boxed nineteen years of files in fifty minutes without dropping one page. He told me to tell you that watching you sit silent while my October fifteenth notes sealed your campus ban broke the last argument Zurich ever had about what kind of man you are.\nI drove down Route Twelve thinking I was supposed to bring a strategy binder and rehearse every legal angle for tomorrow. Instead I brought two dry mugs and that creased white card from the overlook, because I am tired of fighting Walter Penn across oak tables when I just want my hands on you.\nStop standing a polite foot back by the woodstove like you still owe this room an apology. Come here.\n\nMiriam lifts both warm palms to frame his face, rising smoothly to meet his mouth in a slow, unhurried kiss.\n\nMIRIAM\nLook at me, Konrad. Not the censured fellow, not the man who wrote page four in Zurich. Just you, right here, with the rain loud on the roof and nobody keeping score.\nYour palms are warm from the fire, and I have been cold since four o'clock. Slide your hands under the hem of my sweater, right along my waist. Yes... right there. Do not hurry past a single second of this.\n\nHer fingers slip inside his open flannel collar, warm against his chest as his lips trace slow, lingering kisses along her jaw and the warm hollow above her collarbone.\n\nMIRIAM\nMmm... right along my throat again, slower. Hear how quiet the room gets when neither of us is guarding a door or weighing the next move?\nEase the knit off my shoulder, Konrad. Let me feel your breath warm right against my neck while the stove burns down low. Your heart is steady against my palm, and for the first time all week I do not want to solve a single riddle in this room.\nTomorrow Walter Penn gets his portal hearing, and Saturday noon they come for everything left on that hill. Let them bring every binder they own. Tonight belongs strictly to the two of us. Stay right against me beside the fire, Konrad, and do not let go until daylight."
    },
    {
      "beat_id": 49,
      "timestamp": "2026-10-23T07:15:00Z",
      "scene_title": "Morning After the Fire",
      "player_input": "Staying close beside Miriam through the rain-wrapped night until gray Friday dawn clears the pines, I let a crisp fade-to-black carry us eight hours and forty-five minutes forward to 7:15 AM inside the quiet Route 12 cabin. Setting two steaming mugs of black coffee on the pine sill beside the creased white index card from Saturday's overlook as Miriam pulls on her wool sweater cleanly in the morning light, I ask her straight what procedural trap she just spotted inside Dr. Arthur Delaney merging tomorrow's AARC inquiry into Walter Penn's trustee hearing, right as her phone begins ringing on the pine table.",
      "clean_script": "FADE TO BLACK.\n\nINT. ROUTE 12 CEDAR CABIN - MORNING\n\nPale silver Friday light filters through wet pines. Steam rises from two mugs beside the creased white index card as Miriam pulls her cream wool sweater neat at the cuffs.\n\nMIRIAM\nSeven-fifteen, dry mugs filled, and for the first time since Monday I woke up without a single shadow from Zurich sitting on my chest. Watching you let October fifteenth burn your own campus appeal yesterday settled the last doubt I ever had about you, Konrad.\nWhich is why my brain just clicked wide awake five minutes ago about Dr. Arthur Delaney merging AARC into Walter Penn's Saturday trustee hearing. Think like a procedural predator for ten seconds: why merge an anthropological ethics review onto a university trustee docket?\nBecause under joint trustee evidentiary rules, a signed foreign letter without live cross-examination can be ruled inadmissible hearsay. Walter Penn is not just grabbing the gavel; he is setting up Dr. Delaney to throw Dr. Helene Keller's written Basel attestation straight off the table tomorrow noon.\n\nMiriam's phone vibrates sharply against the scarred pine tabletop. She taps speaker cleanly, setting it down between the two coffee mugs as Tobias's brisk, caffeinated voice fills the quiet room.\n\nTOBIAS (OVER SPEAKER)\nMiriam, tell me you are awake and near Konrad's cabin, because Dr. Hannah Okafor did not sleep a wink last night either.\nAt eleven-thirty PM she bypassed Walter Penn entirely and served Alder Ridge IT with an emergency ten o'clock preservation order pulling Penn's raw incoming email server headers from Wednesday morning directly off the campus mail relay.\nEven better, she just emailed Nora, Miriam, Penn, and me convening a formal pre-hearing evidentiary conference at one o'clock sharp today, and she explicitly ordered a speakerphone line patched straight out to Konrad off-campus as a noticed witness. Penn did not buy her, Miriam. She is coming for his Boston conduit in six hours.\n\nMIRIAM\nGood. Tell Nora to bring her routing printout clean and tell Professor Gert not to leave town. Konrad and I just caught Penn's second trap for tomorrow noon: merging AARC lets Delaney toss Helene Keller's written Basel attestation as hearsay unless we get live Swiss testimony by Saturday. One o'clock on the bridge, Tobias. Let us see what IT pulls off Walter's server."
    },
    {
      "beat_id": 50,
      "timestamp": "2026-10-23T13:15:00Z",
      "scene_title": "The Unredacted Conduit",
      "player_input": "Advancing six hours to 1:15 PM as Dr. Hannah Okafor's pre-hearing evidentiary conference reaches full heat inside the ethics chamber while I stay strictly off-campus on the Route 12 speakerphone bridge, I let campus IT's raw Wednesday server headers and Nora's routing printout speak without theatrical flourishes. When the authenticated relay timestamps confirm that Martin Lindqvist's Boston compliance firm emailed Walter Penn both the October fifteenth Montpelier coffee receipt and the draft wording of Miriam's AARC contamination petition at two-forty AM Wednesday, nearly six hours before Bern's ruling even opened, I ask Dr. Okafor calmly on the record whether an institutional counsel who colludes with a federally investigated Swiss office to smear a student's fieldwork holds clean legal standing to hold Section Nine receivership for one more hour.",
      "clean_script": "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - AFTERNOON\n\nCold Friday glare cuts across the oak table. Konrad's voice clears off the brass speakerphone as Dr. Hannah Okafor lays campus IT's stamped raw server log beside Nora's routing printout.\n\nDR. HANNAH OKAFOR\nMr. Lindner's question sits squarely on my tape, Walter, and campus IT just closed the factual argument completely.\nAt two-forty Wednesday morning, nearly six hours before Bern's tribunal even connected, Martin Lindqvist's Boston compliance firm transmitted both the Montpelier coffee receipt and a draft copy of Ms. Hale's AARC contamination petition directly into your inbox. You did not stumble onto an independent receivership emergency, Walter. You staged one alongside a federally investigated Swiss office. Unless you show extraordinary cause, I am recommending immediate termination of Section Nine receivership tomorrow noon.\n\nNORA\nNotice how quiet the room gets when raw mail-relay timestamps replace polished memos, Mr. Penn. Same Boston firm that sat inside my Econometrica referee metadata six days ago, and every routing hop just cleared campus IT verification.\n\nWalter Penn unfastens his brass folio latch slowly and slides two formal notices across the oak toward Dr. Okafor and Miriam.\n\nWALTER PENN\nSave the victory speech, Dr. Okafor. Read Trustee Bylaw Fourteen, filed with the board secretary at eleven this morning. Six trustees have already signed a formal petition to revoke your independent examiner mandate prior to tomorrow's vote, one single signature short of the required two-thirds majority.\nAnd Ms. Hale, read page two from AARC Chair Dr. Arthur Delaney: under merged hearing rules, Dr. Helene Keller's written Basel attestation is formally excluded as inadmissible hearsay unless a primary Swiss signatory appears live for cross-examination tomorrow at noon.\n\nMIRIAM\nYou really think excluding a Swiss foundation seal on a technicality erases June cooperative affidavits signed in Stowe, Walter? Put Delaney's hearsay order on the docket cleanly. We have twenty-two hours until noon.\n\nTOBIAS\nSix of seven signatures means you still do not have your two-thirds majority, Walter, and Dr. Okafor's IT header log just landed on the formal record. Conference adjourned until tomorrow noon, unless you care to explain why you are terrified of one Boston examiner reading your inbox aloud."
    },
    {
      "beat_id": 51,
      "timestamp": "2026-10-23T18:45:00Z",
      "scene_title": "The Last Clean Denominator",
      "player_input": "Advancing five hours and thirty minutes to dusk at 6:45 PM as Prof. Gert, Miriam, Tobias, and Nora gather around the scarred pine table inside my off-campus Route 12 cabin, I set a freshly signed, irrevocable permanent waiver of any appeal against my Alder Ridge suspension squarely beside Miriam's Stowe consent dataset so Walter Penn cannot taint tomorrow's hearing as a personal vendetta on my behalf. After Prof. Gert breaks open the true 2019 story behind his sealed reprimand to shatter Penn's six-vote Bylaw 14 coalition, I dial Dr. Helene Keller's direct Basel board line on speaker, asking for zero help, zero reversal, and zero favors for myself, and putting one clean request on open ground: join tomorrow's AARC audio bridge live alongside Dr. Brunner's verification so Delaney's hearsay trick dies before noon.",
      "clean_script": "INT. ROUTE 12 CEDAR CABIN - EVENING\n\nDusk blue settles behind dark pines. Around the pine table sit Prof. Gert, Tobias, Nora, and Miriam beside Konrad's signed appeal waiver and Gert's gray 2019 transcript.\n\nPROF. GERT\nYour irrevocable waiver strips Walter Penn's favorite smear right out of his mouth, Konrad. Now let me put my own cost beside yours on this pine board.\nNora already caught signature number four on Penn's Bylaw Fourteen sheet: trustee Arthur Caldwell. In 2019 I did not bury misconduct; I threw Caldwell's nephew off an ethics grant for falsifying human-subjects consent sheets, and Caldwell's faction slapped me with a sealed procedural reprimand to keep his family name out of the Boston papers. Unsealing this transcript tomorrow breaks my silence clause and probably costs me my Emeritus pension supplement. It also splits Penn's six-trustee vote straight down the middle.\n\nTOBIAS\nWait, Caldwell signed Penn's revocation petition assuming you would stay quiet to protect your pension, Professor? Hand me that binder right now. One copy entered onto the board docket tomorrow morning kills Penn's seventh signature cold.\n\nNORA\nBasel line just picked up. Quiet, everyone, midnight in Zurich and Dr. Keller answered on the second ring.\n\nThe speakerphone clicks crisp with Dr. Helene Keller's patrician Swiss voice.\n\nDR. HELENE KELLER (OVER SPEAKER)\nDo not waste breath apologizing for the hour, Konrad. My board session closed forty minutes ago, and I just read Dr. Delaney's cheap hearsay ruling myself. Bern forbids me from spending one franc on you, yet Bern cannot bar Basel's director from testifying live under oath regarding our own 2021-to-2024 ledger.\nBetter yet, Dr. Heinrich Brunner himself agreed twenty minutes ago to sit beside my microphone at six o'clock Swiss time tomorrow, your noon, to verify his January 2025 release live on the AARC audio bridge.\nI have one strict condition, however, and it belongs strictly to Miriam Hale. Before Basel and Dr. Brunner open our line tomorrow noon, Miriam must read her own unredacted October fifteenth methodology and her ten-percent autonomy standard onto the joint record herself, proving zero European patrons scripted a word of her Stowe fieldwork.\n\nMiriam lifts her chin cleanly toward the speakerphone.\n\nMIRIAM\nDone, Dr. Keller. Zero scripts, zero patrons, zero trimmed commas. Tomorrow noon I read October fifteenth and my ten-percent standard into the record myself, and then Dr. Brunner buries Martin Lindqvist's smear for good."
    },
    {
      "beat_id": 52,
      "timestamp": "2026-10-23T23:15:00Z",
      "scene_title": "Eve of the Joint Hearing",
      "player_input": "Advancing four hours and thirty minutes to 11:15 PM as freezing October sleet clicks steady against the dark Route 12 cabin panes and every final exhibit sits stacked clean on the pine table beside the creased white index card, my signed irrevocable appeal waiver, Prof. Gert's unsealed 2019 transcript, Nora's IT-verified conduit log, and Miriam's unredacted October fifteenth pages, I pour one final round of hot tea as Prof. Gert prepares to head home for four hours of sleep. When Tobias's phone rings suddenly on the pine board displaying Dr. Hannah Okafor's direct Montpelier number, I nod once for Tobias to put her straight on speaker so all five of us hear whatever last-minute move Walter Penn just filed before midnight.",
      "clean_script": "INT. ROUTE 12 CEDAR CABIN - NIGHT\n\nOctober sleet ticks on dark glass. Beside four binders, Konrad's signed appeal waiver, and the creased white index card, Tobias puts Dr. Hannah Okafor straight on speaker.\n\nDR. HANNAH OKAFOR (OVER SPEAKER)\nDo not interrupt and write both times down cleanly, Mr. Marsh. Eleven-oh-two PM electronic notice from the board secretary: Walter Penn just secured a special quorum waiver moving the Bylaw Fourteen vote to revoke my examiner mandate up to eleven-thirty tomorrow morning, thirty full minutes before AARC opens at noon.\nIf he gets one swing trustee to sign before eleven-thirty, my mandate dies on the floor and my IT server-header report never enters the permanent record. Second, read AARC's eleven-ten witness amendment: Dr. Martin Lindqvist himself boarded an overnight flight out of Zurich three hours ago, landing in Burlington at dawn to testify in person beside Dr. Arthur Delaney at noon. Be ready before eleven, all of you. Good night.\n\nThe line clicks dead. Prof. Gert lifts his gray 2019 binder off the pine board cleanly.\n\nPROF. GERT\nEleven-thirty sharp. That means Tobias and I hand Arthur Caldwell's 2019 transcript straight to the full trustee table at eleven o'clock on the dot, before Walter even calls roll. Let Caldwell explain his nephew's falsified consent logs before he touches Dr. Okafor's mandate.\n\nTOBIAS\nAnd Nora and I get our IT header exhibit certified into the faculty senate register by ten-thirty so even if Bylaw Fourteen passes, the proof stays public forever.\n\nNORA\nMartin Lindqvist actually flew back across the Atlantic while Bern has a federal tampering file open on his desk? That means he is terrified of what Dr. Brunner says at noon. Fine. Let him walk up those granite steps in the sleet and meet an unrigged room.\n\nMiriam snaps her leather journal shut beside the creased white index card and Konrad's signed waiver.\n\nMIRIAM\nTwelve hours and fifteen minutes, Konrad. Your campus seat is waived, Professor Gert's pension is on the block, Walter Penn wants Dr. Okafor dead by eleven-thirty, and Martin Lindqvist lands in Burlington at dawn to face me in person. You cannot step inside that chamber tomorrow, yet every single person walking up that hill is carrying open truth you paid full price to keep clean. How do we close the loop before eleven-thirty strikes?"
    }
  ]
}
```

---

## 3. Season 1 Finale Stakes & Continuity Lock (Beats 53–64)

- **Exact World Clock Entering Beat 53:** `2026-10-23T23:15:00Z` (Friday, Oct 23, 2026 — 11:15 PM UTC; 12h 15m until Penn's accelerated Bylaw 14 vote, 12h 45m until Saturday noon's Joint Trustee & AARC Hearing).
- **Irreversible Costs Already Locked In (NEVER Retcon):**
  1. **Konrad Lindner (`pc_konrad`):** Formally censured two years by Bern; campus badge surrendered at Wednesday noon; campus appeal permanently closed by Miriam's unredacted October 15–16 journal pages; signed `obj_konrad_appeal_waiver` irrevocably waiving any Alder Ridge reinstatement. Legally barred from the campus hearing floor (may appear only via off-campus speakerphone if called by Dr. Okafor).
  2. **Prof. Gert (`npc_prof_gert`):** Stripped of Ethics Chair at 5:00 PM Thursday via his Beat 8/10 sealed 2019 reprimand; prepared to deliver `obj_2019_unsealed_transcript` at 11:00 AM Saturday exposing trustee Arthur Caldwell's nephew's falsified consent sheets, risking his Emeritus pension supplement to break Penn's 6-of-7 Bylaw 14 vote.
  3. **Miriam Hale (`npc_miriam`):** Unredacted October 15–16 journal pages already on Dr. Okafor's record; Dr. Arthur Delaney excluded Dr. Keller's written Basel attestation as hearsay; Miriam must read her unredacted Beat 1 ten-percent methodology aloud first at Saturday noon so Dr. Helene Keller and retired Dr. Heinrich Brunner join the AARC audio bridge live.
  4. **Tobias Marsh (`npc_tobias`) & Nora Lindholm (`npc_nora`):** Both `trg_tainted_instrument_rule` and `trg_nora_proxy_pride` are explicitly expired; Tobias's Vermont Bar clearance is secure after stepping off Konrad's personal representation; both are registering IT-verified `obj_conduit_audit_log` with the faculty senate at 10:30 AM Saturday.
  5. **Dr. Hannah Okafor (`npc_hannah_okafor`):** Active `trg_open_charter_mirror` (48h) facing Walter Penn's accelerated **11:30 AM Saturday Bylaw 14 vote** (Exception #2 threat: 6 of 7 trustee signatures).
  6. **Dr. Martin Lindqvist (`npc_martin_lindqvist`):** Flying overnight from Zurich into Burlington to testify **in person** beside AARC Chair Dr. Arthur Delaney at Saturday noon—unaware retired Dr. Heinrich Brunner is sitting beside Helene Keller's Basel microphone.
- **Active Triggers Entering Chunk 6:**
  - `trg_sisyphus_curiosity` (`active`, `npc_miriam`) — aligned with `trg_ten_percent_witness_rule`
  - `trg_ten_percent_witness_rule` (`active`, `npc_miriam`) — colliding live with `trg_sisyphus_curiosity`; dissolves aloud upon Miriam delivering her sworn AARC opening statement
  - `trg_open_charter_mirror` (`active`, `npc_hannah_okafor`) — dissolves aloud upon Dr. Okafor signing her final compliance report on the record
