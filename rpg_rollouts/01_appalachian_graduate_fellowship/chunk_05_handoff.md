# Subagent Rollout Handoff Pack — Chunk 05

- **Scenario:** `appalachian_graduate_fellowship` — *The Alder Ridge Seminar*
- **Beat Window:** Beat `41` → Beat `52` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-10-21T09:15:00Z` (Wednesday, Oct 21, 2026 — 09:15 AM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `12` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `12` JSON beats to `chunk_05_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `06`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 40)

```json
{
  "scenario_id": "appalachian_graduate_fellowship",
  "next_beat_id": 41,
  "current_clock_iso": "2026-10-21T09:15:00Z",
  "current_day_label": "Wednesday, Oct 21, 2026 — 09:15 AM UTC",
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
      "intensity_driver": "locked_onto_proving_stowe_reciprocity_defeats_zurich_in_open_daylight"
    },
    {
      "trigger_id": "trg_nora_proxy_pride",
      "name": "Rival Prestige Escalator",
      "status": "suppressed",
      "targets": [
        "npc_nora"
      ],
      "alert": "TIMER_TICKING (13.75h / 24.0h)",
      "condition": "When Nora sees Miriam receiving academic or social attention, Nora's pride drives her to experiment with persuasion techniques on fellow grad students while publicly dismissing them as childish.",
      "exceptions": [
        "Inactive during formal faculty evaluations"
      ],
      "hard_invariants": [
        "Nora genuinely believes the impulse is entirely her own ambition"
      ],
      "intensity_driver": "checked_by_noras_own_unsentimental_craft_discipline"
    },
    {
      "trigger_id": "trg_tainted_instrument_rule",
      "name": "The Tainted-Instrument Standard",
      "status": "active",
      "targets": [
        "npc_tobias"
      ],
      "alert": "TIMER_TICKING (0.0h / 72.0h)",
      "condition": "Whenever Tobias considers abandoning Konrad's defense or recusing himself over Konrad's authentic 2024 co-authorship of Brunner's early conditioning logs within seventy-two hours, his constitutional trial-lawyer conviction compels him to distinguish an admitted past compromise from an active ongoing fraud, testing every page of Zurich's subpoenaed file for concealed tampering before issuing judgment while refusing to shield Konrad from any honest consequence Konrad actually earned.",
      "exceptions": [
        "Suspended immediately if Konrad conceals or alters a single page of his 2024 Zurich records from Tobias or Miriam",
        "Overridden if Vermont Bar ethics counsel issues a formal conflict advisory barring student representation in foreign federal inquiries"
      ],
      "hard_invariants": [
        "Tobias retains 100 percent of his sharp legal skepticism, independence, and willingness to let Konrad absorb real institutional penalties",
        "Cannot be dissolved without Tobias declaring the evidentiary record complete aloud"
      ],
      "intensity_driver": "carrying_evidentiary_rigor_into_72_hour_receivership_and_aarc_audit"
    }
  ],
  "entities_folded_state": {
    "pc_konrad": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "miriam_attic_study",
        "emotional": "unblinking_steady_poise -> stark_devastated_clarity",
        "cover_intact": true,
        "knowledge_gained": "formally_censured_2_years_suspended_at_noon_seminar_in_72h_receivership_and_miriam_stowe_grant_under_aarc_inquiry"
      }
    },
    "npc_miriam": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "admin_portico",
        "age": 25,
        "role": "anthropology_phd_fellow",
        "emotional": "stunned_electric_outrage -> fierce_unyielding_partnership",
        "trust_in_konrad": "forged_in_open_fire_with_zero_institutional_shield",
        "cognitive_beliefs": "confirms_attraction_is_authentic_chosen_meaning_not_engineered_appetite",
        "knowledge_gained": "lindqvist_referred_konrads_bern_censure_and_miriam_stowe_grant_to_american_anthropological_review_committee",
        "physiological": "warm_flushed_unhurried_sensual_closeness",
        "clothing_appearance": "buttoned_dark_wool_cardigan_over_cream_blouse"
      }
    },
    "npc_nora": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "admin_portico",
        "age": 24,
        "role": "economics_fellow_rival",
        "emotional": "cold_razor_focus -> hardened_autonomous_solidarity",
        "secret_interest": "behavioral_persuasion",
        "cognitive_beliefs": "commits_to_auditing_hidden_cost_of_lindqvist_econometrica_offer",
        "psychological_defense": "dropped_performative_wager_bravado",
        "knowledge_gained": "prof_david_halvorsen_withdrew_stipend_threat_after_receiving_berns_federal_tampering_docket",
        "social_relational": "refuses_konrads_offer_to_remove_her_name_and_hands_over_11_minute_zurich_hash_gap"
      }
    },
    "npc_tobias": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "admin_portico",
        "age": 26,
        "role": "law_fellow_confidant",
        "emotional": "hard_trial_ready_anger -> resolute_constitutional_grit",
        "cognitive_beliefs": "notices_unusual_intimacy_and_tension_between_miriam_and_konrad",
        "knowledge_gained": "walter_penn_arrived_at_645_am_with_emergency_charter_section_9_binder_and_meier_locked_815_am_cutoff",
        "social_relational": "chooses_alliance_freely_even_after_bind_exception_fires"
      }
    },
    "npc_prof_gert": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "admin_portico",
        "age": 54,
        "role": "ethics_board_chair_antagonist",
        "emotional": "cold_defiant_fury -> resolute_open_ground_stewardship",
        "social_relational": "strikes_appendix_c_and_denies_lindqvist_conflict_motion_on_open_record",
        "knowledge_gained": "seminar_placed_under_72_hour_trustee_receivership_until_saturday_noon"
      }
    },
    "obj_field_journal": {
      "entity_type": "object",
      "state": {
        "spatial_location": "miriam_attic_desk_open_to_parallel_honesty_columns",
        "owner": "npc_miriam",
        "entries_count": 20,
        "physical_condition": "unclasped_warm_amber_light_across_wet_ink"
      }
    },
    "obj_index_card": {
      "entity_type": "object",
      "state": {
        "spatial_location": "konrad_open_palm_ridge_overlook",
        "physical_condition": "creased_inscribed_in_black_fountain_ink"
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
        "lighting": "bright_cold_wednesday_sun_over_melting_granite_frost",
        "atmosphere": "stripped_open_ground_reckoning_at_exact_48_hour_cutoff"
      }
    },
    "loc_ethics_chamber": {
      "entity_type": "location",
      "state": {
        "lighting": "razor_bright_wednesday_morning_sun_across_oak_conference_table",
        "atmosphere": "devastating_act_two_reversal_stripping_fellowship_and_seminar_autonomy"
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
        "lighting": "harsh_midmorning_winter_light_across_empty_oak",
        "atmosphere": "icy_post_freeze_fiduciary_standoff"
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
        "lighting": "dim_rainy_monday_afternoon_over_walnut_table",
        "atmosphere": "high_stakes_fiduciary_counter_audit_reckoning"
      }
    },
    "npc_helene_keller": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "departing_burlington_sedan_en_route_zurich",
        "age": 58,
        "role": "basel_foundation_director_trustee",
        "emotional": "stark_bound_admiration -> austere_sovereign_farewell",
        "psychological_defense": "forced_to_distinguish_basel_craft_from_zurich_coercion",
        "knowledge_gained": "bern_lifted_48_hour_freeze_on_basels_medical_fellowships",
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
        "lighting": "warm_amber_bankers_lamps_against_sleeting_night",
        "atmosphere": "solemn_eve_of_tribunal_reckoning"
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
        "emotional": "glacial_calculating_stillness -> cornered_lethal_ice",
        "knowledge_gained": "bern_verified_page_17_sha256_hash_and_opened_formal_tampering_inquiry_into_zurich"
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
        "emotional": "polished_corporate_courtesy -> sharp_vigilant_assessment"
      }
    },
    "obj_suspension_order": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_walter_penn_served_to_pc_konrad",
        "spatial_location": "ethics_chamber_oak_table",
        "functional_or_digital_state": "formal_suspension_of_konrad_visiting_fellowship_effective_1200_noon_wednesday"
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
    }
  },
  "fog_of_war_knowledge": {
    "npc_miriam": {
      "knows": [
        "Dr. Helene Keller delivered a wax-stamped Basel board attestation pledging sworn AARC testimony clearing Miriam's Stowe dataset",
        "Prof. Halvorsen withdrew his threat to Nora's New Haven stipend upon receiving Bern's Zurich tampering docket",
        "Konrad's campus keycard expires at noon and both receivership and AARC clocks end Saturday noon"
      ],
      "falsely_believes": [
        "Walter Penn will remain confined to reviewing only campus seminar minutes rather than interrogating off-campus Montpelier witnesses"
      ],
      "hides": [
        "Her quiet fierce joy realizing every person left standing on this granite step chose the room completely free"
      ],
      "must_not_know": [
        "What secondary surprise witness Walter Penn and Martin Lindqvist's American counsel plan to call during Thursday's receivership audit"
      ],
      "nested_tom": [
        "Miriam believes Konrad thinks he has become a liability she would be safer without"
      ]
    },
    "npc_prof_gert": {
      "knows": [
        "Keller handed over Basel's signed AARC board attestation clearing Miriam's Stowe data",
        "Tobias identified Section 9's open-peer-audit counter-clause",
        "Konrad's campus keycard must be surrendered at noon"
      ],
      "falsely_believes": [
        "Konrad's departure from campus housing at noon ends Penn's ability to claim Konrad influences the audit"
      ],
      "hides": [
        "His quiet sober pride seeing four brilliant fellows refuse to scatter under trustee receivership"
      ],
      "must_not_know": [
        "That Walter Penn already scheduled an emergency trustee hearing with an outside compliance examiner arriving Thursday morning"
      ],
      "nested_tom": [
        "Gert believes Walter Penn thinks the seminar faculty will stay silent to protect their winter budgets"
      ]
    },
    "npc_nora": {
      "knows": [
        "Prof. David Halvorsen withdrew his funding threat four minutes after seeing Bern's Zurich tampering docket",
        "Alder Ridge faces a 72-hour Section 9 receivership audit and Miriam faces an AARC inquiry"
      ],
      "falsely_believes": [
        "Martin Lindqvist's American counsel has already fired its last shot with the AARC referral"
      ],
      "hides": [
        "Her genuine fierce satisfaction at choosing to stay through Saturday without owing Konrad a single cent or compact"
      ],
      "must_not_know": [
        "That Walter Penn's receivership auditor plans to scrutinize Friday's archive keycard probation file again"
      ],
      "nested_tom": [
        "Nora believes Tobias thinks she might catch the noon train back to New Haven now that her stipend is safe"
      ]
    },
    "npc_tobias": {
      "knows": [
        "Section 9 contains a narrow counter-clause allowing an independent open peer audit before Saturday noon",
        "Keller delivered Basel's sworn AARC attestation before departing",
        "Konrad loses campus access at noon today"
      ],
      "falsely_believes": [
        "Opening every seminar minute to an independent audit will proceed cleanly without dredging up Thursday evening's parlor wagers"
      ],
      "hides": [
        "His deep pride in standing beside Prof. Gert, Nora, Miriam, and Konrad on open ground"
      ],
      "must_not_know": [
        "That Walter Penn already requested Thursday's Montpelier coffee and lounge witnesses for the Section 9 inquiry"
      ],
      "nested_tom": [
        "Tobias believes Prof. Gert thinks seventy-two hours is barely enough time to mount an independent campus audit"
      ]
    },
    "npc_helene_keller": {
      "knows": [
        "Basel's three medical fellowships are free and her directorship survived",
        "Bern's two-year censure legally forbids Basel from sponsoring Konrad",
        "Lindqvist just aimed a scorched-earth AARC contamination inquiry straight at Miriam's Stowe grant"
      ],
      "falsely_believes": [
        "Konrad will have to leave Vermont entirely once his keycard is turned in at noon"
      ],
      "hides": [
        "Her crisp intention to sign a sworn Basel board attestation clearing Miriam's Stowe data before stepping into her Burlington sedan"
      ],
      "must_not_know": [
        "How Konrad and the fellows plan to defeat Walter Penn's 72-hour campus audit"
      ],
      "nested_tom": [
        "Keller believes Miriam thinks European patrons always vanish the second their own ledger clears"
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
        "Bern authenticated Konrad's own signature on pages 1 through 6 of unconsented baseline conditioning logs",
        "Dr. Lukas Meier is entering a binding federal ruling on Konrad right now"
      ],
      "falsely_believes": [
        "Placing Alder Ridge's seminar under 72-hour trustee receivership will cleanly contain university liability before Saturday"
      ],
      "hides": [
        "The pre-printed noon fellowship suspension order and Emergency Charter Section 9 receivership notice resting inside his red-tabbed folio"
      ],
      "must_not_know": [
        "That Prof. Gert and the four fellows will refuse to fold quietly under receivership"
      ],
      "nested_tom": [
        "Penn believes Prof. Gert thinks winning page seventeen will make university counsel pack up his binder"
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 35,
      "timestamp": "2026-10-20T21:15:00Z",
      "scene_title": "Two Ledgers, One Night Left",
      "player_input": "Advancing one hour and forty-five minutes to 9:15 PM in the lamp-lit seminar library, I lay Nora's printed eleven-minute Zurich archive discrepancy cleanly beside Tobias's draft Bern counter-audit submission and Dr. Helene Keller's Basel counsel docket, keeping my eyes steady as Miriam sits silently across the oak table verifying every timestamp. When Tobias lays out the unvarnished legal price—that submitting my full cryptographically signed 2024 binder nails Lindqvist's tampering AND places my own signed pages one through six directly into Dr. Lukas Meier's sworn censure jurisdiction with zero immunity—I pick up the fountain pen without bargaining, sign the sworn electronic attestation openly in front of all four of them, and tell them plainly that Basel's medical fellowships and honest work on this ridge matter more than protecting my title.",
      "clean_script": "INT. ALDER RIDGE SEMINAR LIBRARY - NIGHT\n\nAmber banker's lamps pool bright across the long oak table while freezing sleet clicks softly against dark arched glass. Tobias slides the freshly signed sworn attestation form smoothly beside his laptop, staring straight across at Konrad with austere, unvarnished gravity.\n\nTOBIAS\nLet the room hear the exact cost before I hit transmit to Bern's docket, Konrad.\nNora's eleven-minute server gap destroys Martin's clerical-error defense completely. Yet once your sworn signature hits Dr. Lukas Meier's terminal tonight, pages one through six enter federal jurisdiction authenticated by your own hand.\nI am transmitting it now because you signed it with your eyes open. Just understand that by noon tomorrow, Walter Penn is going to use whatever Dr. Meier rules to strip your seat on this hill.\n\nDr. Helene Keller sets her silver reading glasses cleanly beside Nora's printout, her gaze resting on Konrad with stark, unexpected gravity.\n\nDR. HELENE KELLER\nMy board treasurer gave me until eight-thirty tomorrow morning before filing severance. With Nora's eleven-minute server log beside your hash, Basel's counsel now holds standing to demand live verification at eight-fifteen sharp.\nStill, hear me one last time, Konrad: if Dr. Meier enters a formal censure on pages one through six, Basel's bylaws legally forbid me from renewing your stipend. You just traded your own shelter to keep three medical labs and Martin's fraud in daylight. Good night, everyone.\n\nKeller gathers her leather valise and steps cleanly out into the quiet corridor. Beside Tobias, Nora clicks her laptop lid halfway down, her voice dry and entirely self-possessed.\n\nNORA\nBern's electronic receipt just cleared. Come on, Tobias, let us walk Dr. Keller to the portico before the sleet freezes. Eight-fifteen sharp tomorrow, Konrad. Try to get four hours of sleep before Walter Penn arrives with his charter book.\n\nThe tall oak doors swing softly shut behind Tobias and Nora. Across the amber-lit table, Miriam has not moved an inch since Konrad's pen left the paper. For the first time in thirty-one hours, the sharp frost in her posture gives way to quiet, raw lucidity as she picks up her leather journal and speaks low.\n\nMIRIAM\nYou did not hedge one line of that affidavit, and you did not look across this table once to check whether I was watching you sign it.\nMy door upstairs is unlocked tonight at ten forty-five, Konrad. Do not bring a briefcase, and do not bring an apology speech. Just come upstairs when the hall goes quiet."
    },
    {
      "beat_id": 36,
      "timestamp": "2026-10-20T22:45:00Z",
      "scene_title": "Unarmed Before the Cutoff",
      "player_input": "Advancing one hour and thirty minutes to 10:45 PM as North Hall settles into sleet-wrapped silence, I climb the narrow attic stairs empty-handed with no briefcase, no defense speech, and zero rehearsed cadence. Knocking softly once before easing open the unlocked oak door into the low amber lamp light, I meet Miriam beside her open field journal with complete honesty: I tell her plainly that her verdict on page four was right, that hollow mastery never once felt like what sits quietly in this room, and that whatever Bern takes from me tomorrow morning, I want to be completely honest and unguarded with her tonight.",
      "clean_script": "INT. MIRIAM'S ATTIC STUDY, NORTH HALL - NIGHT\n\nFine sleet whispers softly over the dark pitched skylight. One shaded amber lamp warms the narrow attic room, casting soft gold across Miriam's open field journal where two parallel ink columns sit dated tonight. Miriam stands beside the edge of the iron bed in a soft charcoal knit sweater, waiting quietly as Konrad steps inside and eases the oak door shut.\n\nMIRIAM\nCome here, Konrad. No, stay right at the edge of the lamp first so I can actually see your face.\nMy trust is still bruised, and I am not going to lie to either of us and pretend Monday morning evaporated. Reading your margin notes on page four scared me, because I recognized how sharp and seductive control can feel when you are clever enough to pull it off.\nYet for thirty-one hours you never knocked on this door, never tested a clever angle on me, and tonight you signed away your own shelter in front of four witnesses without checking once whether it won you points.\nThat is the whole line between hollow cleverness and something real enough to cost you everything. Stop standing by the doorframe like a stranger.\n\nMiriam closes the last step herself, lifting both warm palms to flatten gently against Konrad's chest over the open collar of his dark flannel shirt.\n\nMIRIAM\nTomorrow at eight-fifteen Bern opens its ledger, Walter Penn walks in with his charter, and whatever title brought you up this mountain may be gone by noon.\nTonight nobody owns this room except the two of us. Kiss me slowly, Konrad, the way you do when you are not thinking two moves ahead.\n\nShe rises gently onto her toes to meet his mouth, lips warm, unhurried, and deeply certain against his. Her fingers slide smoothly inside the open front of his flannel shirt, palms resting warm against the steady beat along his ribs as his hands gather the soft curve of her waist and back close against him.\n\nMIRIAM\nMmm... stay right there. Let me breathe you in for a second.\nYour hands are still cold from the stairs, and I do not care. Slide them under my sweater, right against my waist. Yes... right there.\n\nWarm breath brushes softly along her throat as his lips leave her mouth to trace slow, lingering kisses down the line of her jaw and across the warm hollow above her collarbone. Miriam tips her head back gently against his shoulder, her fingers lacing securely through the hair at the nape of his neck as the soft knit of her sweater shifts warm beneath his palms.\n\nMIRIAM\nRight below my collarbone again, slower. Look at me, Konrad.\nWhatever Dr. Lukas Meier takes away tomorrow morning, he does not get a single minute of tonight. Stay close beside me until daylight, and do not let go."
    },
    {
      "beat_id": 37,
      "timestamp": "2026-10-21T07:15:00Z",
      "scene_title": "Sixty Minutes to Bern",
      "player_input": "Staying close beside Miriam through the quiet sleet-wrapped night without checking a single clock, I execute a crisp fade-to-black skipping eight hours and thirty minutes into frost-bright Wednesday morning at 7:15 AM, sixty minutes before Bern's 48-hour cutoff tribunal opens. Pouring two hot mugs of plain coffee beside Miriam's closed field journal as pale morning sun clears the icy skylight, I check in quietly with her on how steady she feels walking into Walter Penn's room beside me—just as hurried footsteps climb the North Hall stairs toward her landing.",
      "clean_script": "FADE TO BLACK.\n\nINT. MIRIAM'S ATTIC STUDY, NORTH HALL - MORNING\n\nCrisp silver frost coats the outer edge of the pitched skylight under a sharp pale-blue Wednesday sky. Steam rises cleanly from two stoneware mugs beside Miriam's clasped leather journal. Miriam buttons her dark wool cardigan slowly at the desk edge, her hair pinned neat and her expression quiet, grounded, and entirely unafraid.\n\nMIRIAM\nSeven-fifteen, sixty minutes to Bern, and no sleet left on the glass. You actually slept four straight hours without staring at the rafters once.\nYou asked how steady I feel walking into that chamber beside you? Completely steady, Konrad. Last night did not rewrite page four, and I would not want it to. I finally know the whole man sitting across from my coffee mug, flaws and all.\nIf Dr. Lukas Meier takes away your visiting title by noon, we pack your books out of the guest cottage together and figure out the next step in daylight. Neither Martin Lindqvist nor Walter Penn owns what sits in this room.\n\nThree brisk knuckles rap on the attic oak door. Miriam sets her mug down and opens the latch cleanly to reveal Tobias on the narrow landing, coat collar turned up and frost still clinging to his shoulders, gripping a folded yellow briefing sheet.\n\nTOBIAS\nSorry to cut your morning short, both of you, yet you need this forty-five minutes before we walk downstairs.\nUniversity counsel Walter Penn drove onto campus at six forty-five in person. Prof. Gert just texted me from the clerk's hallway: Penn brought a red-tabbed Emergency Charter Section Nine binder tucked under his arm, and he already has two off-site trustees sitting on standby.\nEven tighter, Dr. Helene Keller just confirmed her Basel board treasurer is patching directly onto the Bern audio bridge alongside Dr. Lukas Meier and Martin Lindqvist at eight-fifteen sharp.\nNora is already downstairs setting up our hash-verification terminal beside Gert's speakerphone, and she has Prof. Halvorsen's nine o'clock New Haven ultimatum ticking right over her shoulder.\n\nMiriam reaches smoothly for her leather satchel beside the desk lamp, sliding her clasped journal inside without a single hurried motion.\n\nMIRIAM\nEmergency Charter Section Nine means Walter Penn is not just coming for Konrad's fellowship, Tobias. That is the trustee receivership clause for an entire academic seminar.\nGood. Let him sit across that oak table while Bern verifies Martin Lindqvist's eleven-minute deletion live. Grab your coat, Konrad. We have fifty minutes to get downstairs and hold the line."
    },
    {
      "beat_id": 38,
      "timestamp": "2026-10-21T08:15:00Z",
      "scene_title": "The Page Seventeen Reckoning",
      "player_input": "Advancing one hour to 8:15 AM inside the frost-bright ethics chamber where university counsel Walter Penn sits immaculate beside Prof. Gert with his red-tabbed charter binder, I take my seat squarely beside Miriam, Tobias, Nora, and Dr. Helene Keller as the brass speakerphone connects live to Bern Federal Science Foundation commissioner Dr. Lukas Meier and Martin Lindqvist in Zurich. Letting Lindqvist finish his sleek opening demand to convert Basel's 48-hour freeze into a ninety-day compliance suspension over my page-one signature, I invoke zero parlor tricks and zero excuses: I confirm my ink on pages one through six openly on Bern's live record, then invite Nora to read Zurich's eleven-minute Tuesday deletion gap into evidence, Tobias to lodge the chain-of-custody proof, and Dr. Helene Keller to demand live cryptographic verification of my February 11 Zurich IT hash—forcing Dr. Lukas Meier to pull page seventeen straight onto Bern's screen.",
      "clean_script": "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - MORNING\n\nRazor-clear Wednesday sun pours across the long oak table. University counsel Walter Penn, fifty-seven, tailored charcoal suit crisp beside his red-tabbed Section 9 binder, sits watchful next to Prof. Gert. The brass speakerphone hums bright at the center as Dr. Martin Lindqvist's smooth Zurich voice finishes across the Atlantic.\n\nDR. MARTIN LINDQVIST (OVER SPEAKER)\nThank you for confirming your page-one ink so candidly, Konrad. Commissioner Meier, Zurich submits that twenty-three authenticated pages leave zero ambiguity: Basel financed unconsented behavioral conditioning, and a ninety-day compliance freeze is strictly necessary.\n\nNora leans smoothly toward the brass microphone, tapping her printed XML server log flat beside her laptop. Her voice cuts clean, rapid, and deadly precise.\n\nNORA\nCommissioner Meier, check the XML creation header on Zurich's Tuesday nine o'clock upload. Your archive shows an eleven-minute gap between bundle assembly and digital signing because someone manually deleted page seventeen before transmitting.\n\nTobias slides his crisp chain-of-custody packet beside the speakerphone while Dr. Helene Keller lifts her silver pen with unmistakable patrician steel.\n\nTOBIAS\nChain-of-custody Exhibit Four, logged last night under sworn attestation. Run the SHA-256 hash against Zurich's own February eleventh, 2025 IT cluster public key, Commissioner.\n\nDR. HELENE KELLER\nMy board treasurer is listening live from Basel, Dr. Meier. Under Swiss Federal Science Foundation statute, Basel demands live verification of page seventeen right now, showing Dr. Martin Lindqvist's own blue initials striking participant opt-out disclosures three weeks after Basel exited the grant.\n\nTen stark seconds of rapid keyboard clicks crackle over the brass speaker from Bern. On the Zurich line, Martin Lindqvist says nothing at all. Then Commissioner Dr. Lukas Meier's clipped, austere Swiss-German baritone slices clean through the chamber.\n\nDR. LUKAS MEIER (OVER SPEAKER)\nHash verification confirms an exact cryptographic match to Zurich University's February eleventh, 2025 server key. Page seventeen is authentic, and Zurich's Tuesday transmission omitted it manually.\nEffective immediately, Bern lifts the forty-eight-hour disbursement freeze on Basel's medical fellowships and opens a formal Swiss federal tampering investigation into Dr. Martin Lindqvist and Zurich Behavioral Advisory.\nDo not close your folders yet, however, Vermont. That exact verified binder also places Mr. Konrad Lindner's admitted pages one through six squarely under my statutory authority, and I am entering Bern's second ruling right now."
    },
    {
      "beat_id": 39,
      "timestamp": "2026-10-21T08:42:00Z",
      "scene_title": "The Price of Ink",
      "player_input": "Advancing twenty-seven tense minutes through Bern's statutory findings to 8:42 AM without interrupting Dr. Lukas Meier or pleading for leniency on pages one through six, I sit straight-backed beside Miriam and accept my own 2024 ink openly on the federal record—watching Dr. Helene Keller's face, Walter Penn's open red-tabbed folio, and the silent Zurich line as Bern enters its final ruling and the real cost drops across the table.",
      "clean_script": "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - MORNING\n\nDead stillness fills the sun-drenched chamber. Dr. Lukas Meier's dry, impartial Swiss-German voice carries across the brass speakerphone with the finality of a closing vault door.\n\nDR. LUKAS MEIER (OVER SPEAKER)\nBecause Mr. Konrad Lindner's authenticated signature sits voluntarily on pages one through six of unconsented baseline conditioning trials, the Swiss Federal Science Foundation hereby enters a formal two-year research censure against Mr. Lindner personally.\nEffective immediately, no Swiss-funded institution, including the Basel Foundation, may legally sponsor or disburse fellowship funds on his behalf for twenty-four months. Bern's forty-eight-hour hearing is closed.\n\nDr. Helene Keller goes stone-still beside her valise, her hand lowering slowly off her silver pen as Basel's legal constraint snaps shut.\n\nBefore the Bern bridge even clicks dead, university counsel Walter Penn slides two crisp red-stamped orders flat across the polished oak: one straight toward Konrad, the second square onto Prof. Gert's blotter.\n\nWALTER PENN\nUnder Foreign-Sponsorship Article Seven, Mr. Lindner, your visiting fellowship at Alder Ridge is formally suspended effective twelve noon today. Turn in your campus keycard at the clerk's desk before lunch.\nSecond, Professor Gert, because a federally censured behavioral methods analyst conducted informal demonstrations inside your graduate cohort, I am invoking Emergency Charter Section Nine. Effective immediately, the entire Alder Ridge Seminar stands under seventy-two-hour trustee receivership until Saturday noon pending a full campus compliance audit.\n\nProf. Gert stands sharply behind his chair, bracing both palms hard against his blotter while Tobias grabs his charter binder. Then, before the Zurich channel finishes disconnecting, Martin Lindqvist's cold, wounded voice cuts razor-clean through the brass speaker one final time.\n\nDR. MARTIN LINDQVIST (OVER SPEAKER)\nWait one moment before you hang up, Vermont. You made Zurich bleed in Bern, Konrad, so let us keep our ledger strictly symmetrical.\nTen minutes ago, Zurich's legal desk formally transmitted your newly entered Swiss federal censure paired with Miriam's Stowe rural-reciprocity grant header to the American Anthropological Review Committee.\nThey just opened a seventy-two-hour ethics contamination inquiry into whether Miriam's celebrated Vermont fieldwork is an undisclosed derivative of your 2024 conditioning protocols. Enjoy your open daylight, both of you.\n\nThe transatlantic line clicks dead. Across the oak table, Miriam's face goes stark pale as her phone chimes once on the wood, bearing the crisp official crest of the American Anthropological Review Committee."
    },
    {
      "beat_id": 40,
      "timestamp": "2026-10-21T09:15:00Z",
      "scene_title": "Zero Shield, Open Ground",
      "player_input": "Walking slowly downstairs thirty-three minutes later at 9:15 AM—exactly forty-eight hours after Martin Lindqvist dropped Bern Receipt #CH-8841 onto Monday's oak table—I step out onto the crisp frost-lit granite portico holding Walter Penn's red-stamped noon suspension order while Penn's clerk pins the seventy-two-hour trustee receivership notice onto the foyer board behind the glass. With zero Swiss patrons left to shield me and zero clever tricks left in my pocket, I pause beside Prof. Gert, Tobias, Nora, and Miriam as Dr. Helene Keller stops at the top granite step beside her idling Burlington sedan—and I tell Miriam straight that I will not ask her to carry the blast radius of my 2024 ink if stepping back from me today is the fastest way to protect her Stowe fieldwork.",
      "clean_script": "EXT. ADMINISTRATION WING PORTICO - MORNING\n\nBright cold Wednesday sun melts clear droplets off the granite balustrade above the birch valley. Behind the tall foyer glass, Walter Penn's clerk pins a heavy red-bordered seventy-two-hour trustee receivership notice onto the brass seminar board. Beside her idling black sedan at the foot of the steps, Dr. Helene Keller pauses on the top stone landing and places a crisp, wax-stamped cream envelope squarely into Prof. Gert's palm.\n\nDR. HELENE KELLER\nBern legally tied Basel's checkbook regarding you for twenty-four months, Konrad, and I do not break Swiss federal orders. Yet Bern did not tie my pen regarding Martin's cheap smear.\nInside that envelope is Basel's formal board attestation pledging sworn testimony before the American Anthropological Review Committee proving Miriam's Stowe dataset predates and empirically refutes Zurich's 2024 trials.\nThree innocent medical labs in Basel stay open this morning because you paid the honest bill for your own past without flinching. Use those seventy-two hours well, all of you.\n\nKeller offers Konrad one rare, unhurried incline of her silver head, then descends the granite steps and slips smoothly into the dark sedan as gravel crunches away down the drive.\n\nNora slips her phone crisp into her wool coat pocket, her expression razor-sharp and entirely stripped of Tuesday's dread.\n\nNORA\nProf. Halvorsen replied in four minutes flat after I forwarded Bern's Zurich tampering docket number. My New Haven stipend is untouched, and I owe nobody on this ridge a favor anymore, which means I am staying through Saturday strictly because Martin Lindqvist tried to rig our denominator twice.\n\nProf. Gert tucks Keller's wax-stamped envelope safely inside his tweed coat beside Tobias's charter binder, meeting Konrad's gaze with granite steadiness.\n\nPROF. GERT\nTobias just showed me Section Nine's narrow counter-clause: if our fellows open every seminar minute to an independent campus audit before Saturday noon, Walter Penn cannot hold receivership past the weekend.\n\nMiriam steps one clean pace closer to Konrad on the sunlit granite, refusing to look away from the red-stamped noon suspension order in his hand. Her voice cuts clear, fierce, and wholly sovereign through the cold mountain air.\n\nMIRIAM\nStop offering to walk away to protect me, Konrad. Martin Lindqvist bet everything on the exact idea that watching your 2024 ink splash onto my Stowe thesis would make me drop your hand before noon.\nHe still thinks fear is the cleanest lever in any room. You have two hours and forty-five minutes before Walter Penn takes your campus keycard, and we have seventy-two hours before receivership swallows this seminar and my fieldwork. No Swiss patrons, no parlor tricks, no armor left: how do we fight from open ground?"
    }
  ]
}
```
