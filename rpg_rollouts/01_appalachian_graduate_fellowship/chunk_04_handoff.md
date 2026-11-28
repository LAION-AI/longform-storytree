# Subagent Rollout Handoff Pack — Chunk 04

- **Scenario:** `appalachian_graduate_fellowship` — *The Alder Ridge Seminar*
- **Beat Window:** Beat `29` → Beat `40` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-10-19T09:15:00Z` (Monday, Oct 19, 2026 — 09:15 AM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `12` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `12` JSON beats to `chunk_04_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `05`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 28)

```json
{
  "scenario_id": "appalachian_graduate_fellowship",
  "next_beat_id": 29,
  "current_clock_iso": "2026-10-19T09:15:00Z",
  "current_day_label": "Monday, Oct 19, 2026 — 09:15 AM UTC",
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
      "intensity_driver": "maximum_voltage_on_konrads_undisclosed_2024_brunner_raw_log_signature"
    },
    {
      "trigger_id": "trg_nora_proxy_pride",
      "name": "Rival Prestige Escalator",
      "status": "suppressed",
      "targets": [
        "npc_nora"
      ],
      "alert": "TIMER_TICKING (22.67h / 24.0h)",
      "condition": "When Nora sees Miriam receiving academic or social attention, Nora's pride drives her to experiment with persuasion techniques on fellow grad students while publicly dismissing them as childish.",
      "exceptions": [
        "Inactive during formal faculty evaluations"
      ],
      "hard_invariants": [
        "Nora genuinely believes the impulse is entirely her own ambition"
      ],
      "intensity_driver": "subordinated_to_costed_craft_dignity_though_loss_still_stings",
      "collision_warnings": [
        "npc_nora: collides with trg_clean_denominator_oath"
      ]
    },
    {
      "trigger_id": "trg_basel_glass_ledger",
      "name": "The Glass Ledger Reframing",
      "status": "suppressed",
      "targets": [
        "npc_helene_keller"
      ],
      "alert": "TIMER_DUE (21.0h >= 18.0h)",
      "condition": "Whenever Dr. Helene Keller considers buying Konrad or Miriam's silence with prestige endowments or withholding Basel's signed resignation appendix to hide her 2021-2024 co-funding with Lindqvist within eighteen hours, her aristocratic disdain for Lindqvist's crude commercial coercion compels her to test whether open, uncoerced proof can defeat Appendix C on Monday's formal record instead.",
      "exceptions": [
        "Suspended immediately if Basel's board treasurer issues a formal legal hold on 2021-2024 Brunner grant records",
        "Nullified if Konrad attempts to leverage Keller with covert acoustic cues or press blackmail rather than verifiable scholarly proof"
      ],
      "hard_invariants": [
        "Keller retains 100 percent of her ruthless strategic acumen, trustee clout, and aristocratic skepticism",
        "Cannot be dissolved unless Konrad or Miriam leaks Basel records to outside press before Monday's vote"
      ],
      "intensity_driver": "suspended_by_exception_1_basel_treasurer_legal_hold_imminent"
    },
    {
      "trigger_id": "trg_clean_denominator_oath",
      "name": "The Clean Denominator Compact",
      "status": "active",
      "targets": [
        "npc_nora"
      ],
      "alert": "TIMER_TICKING (13.0h / 24.0h)",
      "condition": "Whenever Nora feels status envy toward Miriam or considers accepting Martin Lindqvist's restored Econometrica fast-track within twenty-four hours, her econometric rigor compels her to audit the hidden denominator of what the offer silently buys, demanding transparent written peer-review attribution and refusing any unattributed concession that trades away Miriam's fieldwork rights.",
      "exceptions": [
        "Suspended during formal faculty disciplinary hearings",
        "Overridden if her university advisor formally threatens revocation of her doctoral funding"
      ],
      "hard_invariants": [
        "Nora retains 100 percent of her sharp ambition, skepticism, and prickly independence",
        "Cannot be dissolved without Nora explicitly choosing status over craft aloud"
      ],
      "intensity_driver": "craft_integrity_triumphs_over_bought_econometrica_slot",
      "collision_warnings": [
        "npc_nora: collides with trg_nora_proxy_pride"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_konrad": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "admin_portico",
        "emotional": "quiet_unguarded_presence -> crisp_sunday_tactical_focus",
        "cover_intact": true,
        "knowledge_gained": "lindqvist_in_montpelier_and_nora_already_headed_toward_commons_terrace"
      }
    },
    "npc_miriam": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ethics_chamber",
        "age": 25,
        "role": "anthropology_phd_fellow",
        "emotional": "braced_clear_eyed_resolve -> stunned_incisive_reckoning",
        "trust_in_konrad": "unreserved_adult_intimacy_without_leverage",
        "cognitive_beliefs": "confirms_attraction_is_authentic_chosen_meaning_not_engineered_appetite",
        "knowledge_gained": "konrads_signature_sits_on_brunner_2024_raw_conditioning_logs_subpoenaed_by_bern",
        "physiological": "warm_unhurried_closeness_beneath_amber_lamp",
        "clothing_appearance": "wearing_konrads_dark_flannel_overshirt_rolled_cuffs"
      }
    },
    "npc_nora": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "admin_portico",
        "age": 24,
        "role": "economics_fellow_rival",
        "emotional": "bruised_sovereign_dignity -> razor_focused_alertness",
        "secret_interest": "behavioral_persuasion",
        "cognitive_beliefs": "commits_to_auditing_hidden_cost_of_lindqvist_econometrica_offer",
        "psychological_defense": "dropped_performative_wager_bravado",
        "knowledge_gained": "econometrica_issued_formal_desk_rejection_at_1814_utc",
        "social_relational": "puts_career_on_line_to_expose_lindqvist_on_formal_record"
      }
    },
    "npc_tobias": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "admin_portico",
        "age": 26,
        "role": "law_fellow_confidant",
        "emotional": "brisk_pragmatic_solidarity -> taut_trial_morning_readiness",
        "cognitive_beliefs": "notices_unusual_intimacy_and_tension_between_miriam_and_konrad",
        "knowledge_gained": "lindqvist_arrived_at_montpelier_inn_and_nora_departed_early_for_terrace",
        "social_relational": "chooses_alliance_freely_even_after_bind_exception_fires"
      }
    },
    "npc_prof_gert": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ethics_chamber",
        "age": 54,
        "role": "ethics_board_chair_antagonist",
        "emotional": "stern_impartial_gravity -> sober_commanding_satisfaction",
        "social_relational": "strikes_appendix_c_and_denies_lindqvist_conflict_motion_on_open_record",
        "knowledge_gained": "basel_and_zurich_co_funded_brunner_and_lindqvist_is_flying_to_vermont"
      }
    },
    "obj_field_journal": {
      "entity_type": "object",
      "state": {
        "spatial_location": "miriam_attic_desk_open_to_suspect_pages",
        "owner": "npc_miriam",
        "entries_count": 19,
        "physical_condition": "unclasped_shared_voluntarily"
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
        "atmosphere": "taut_three_way_standoff_interrupted_by_faculty_approach"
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
        "lighting": "warm_amber_lamp_under_snow_dusted_skylight",
        "atmosphere": "tender_unhurried_sensual_refuge_before_quorum"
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
        "lighting": "bright_frosty_monday_sun_over_thin_snow",
        "atmosphere": "braced_fifteen_minute_countdown_to_trustee_quorum"
      }
    },
    "loc_ethics_chamber": {
      "entity_type": "location",
      "state": {
        "lighting": "bright_monday_snow_glare_across_oak_conference_table",
        "atmosphere": "historic_trustee_victory_shattered_by_bern_subpoena_shockwave"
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
        "lighting": "clear_midday_sun_through_tall_casement",
        "atmosphere": "braced_pre_session_corridor_watch"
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
        "lighting": "crisp_early_afternoon_sun_across_walnut_table",
        "atmosphere": "closed_door_european_patronage_negotiation"
      }
    },
    "npc_helene_keller": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ethics_chamber",
        "age": 58,
        "role": "basel_foundation_director_trustee",
        "emotional": "braced_aristocratic_warning -> ice_cold_cornered_shock",
        "psychological_defense": "forced_to_distinguish_basel_craft_from_zurich_coercion",
        "knowledge_gained": "bern_issued_48h_basel_endowment_freeze_and_subpoenaed_brunner_2024_raw_logs",
        "social_relational": "breaks_publicly_with_zurich_to_authenticate_konrad_and_brunner"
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
        "lighting": "low_amber_late_afternoon_sun_across_stacks",
        "atmosphere": "high_stakes_legal_and_prestige_fracture"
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
        "emotional": "razor_appreciative_steel -> surgical_counterstrike_poise",
        "knowledge_gained": "keller_possessed_and_entered_brunner_january_2025_ethical_release_affidavit"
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
    }
  },
  "fog_of_war_knowledge": {
    "npc_miriam": {
      "knows": [
        "Appendix C was permanently stricken and her rural-reciprocity fieldwork is fully protected",
        "Article IV cleared Konrad cleanly on Monday's Vermont board vote",
        "Bern's Federal Science Foundation issued a 48-hour freeze on Basel and subpoenaed Brunner's 2024 raw logs carrying Konrad's own co-signature as lead methods analyst"
      ],
      "falsely_believes": [
        "Konrad may have helped design the very covert conditioning protocols he later claimed to resign over"
      ],
      "hides": [
        "The sharp hurt beneath her clinical composure at hearing Konrad's 2024 lab role from Martin Lindqvist instead of from him"
      ],
      "must_not_know": [
        "What exact anti-coercion safeguard or raw experimental flaw Konrad buried inside the 2024 Zurich lab logs before signing page one"
      ],
      "nested_tom": [
        "Miriam believes Lindqvist thinks this 2024 reveal will shatter her alliance with Konrad before tomorrow morning"
      ]
    },
    "npc_prof_gert": {
      "knows": [
        "His board unanimously struck Appendix C and denied Lindqvist's Article IV motion",
        "Bern's Federal Science Foundation just opened a 48-hour evidentiary freeze naming both Basel and Konrad's 2024 raw-log signature"
      ],
      "falsely_believes": [
        "Alder Ridge's jurisdiction ends at the Vermont border unless Bern formally contacts university counsel"
      ],
      "hides": [
        "His grim admiration for how cleanly the fellows won today's vote shadowed by sudden concern for Konrad's 2024 past"
      ],
      "must_not_know": [
        "What actually sits inside Brunner's 2024 raw laboratory logs in Zurich"
      ],
      "nested_tom": [
        "Gert believes Walter Penn thinks Monday's vote just invited Swiss federal auditors onto campus"
      ]
    },
    "npc_nora": {
      "knows": [
        "Appendix C is permanently gone and Konrad survived Article IV",
        "Bern just froze Basel's international disbursements for 48 hours and subpoenaed Brunner's 2024 raw logs co-signed by Konrad"
      ],
      "falsely_believes": [
        "Konrad hid his 2024 methods-analyst role purely out of self-protection"
      ],
      "hides": [
        "Her immediate economist instinct to trace how Bern's 48-hour freeze legally intersects with Zurich's own compliance filings"
      ],
      "must_not_know": [
        "That Lindqvist's own modification memo sits on page seventeen of the subpoenaed 2024 logs"
      ],
      "nested_tom": [
        "Nora believes Miriam thinks Konrad withheld one secret too many"
      ]
    },
    "npc_tobias": {
      "knows": [
        "His Article IV brief succeeded unanimously",
        "Bern issued a 48-hour freeze on Basel and subpoenaed Brunner's 2024 raw lab logs carrying Konrad's co-signature"
      ],
      "falsely_believes": [
        "Alder Ridge cannot protect Konrad if Bern opens an international misconduct review"
      ],
      "hides": [
        "His fierce protective spike watching Miriam stare across the oak table at Konrad"
      ],
      "must_not_know": [
        "What Konrad actually wrote inside Brunner's 2024 methods logbook"
      ],
      "nested_tom": [
        "Tobias believes Konrad thinks today's Vermont win would buy him breathing room"
      ]
    },
    "npc_helene_keller": {
      "knows": [
        "Bern issued a 48-hour freeze on Basel's international endowment disbursements under Receipt #CH-8841",
        "Basel's board treasurer is calling her phone live right now to impose a formal legal hold",
        "Bern subpoenaed Brunner's 2024 raw lab logs co-signed by Konrad"
      ],
      "falsely_believes": [
        "Her board treasurer will force her to sever ties with Konrad immediately to unfreeze Basel's accounts"
      ],
      "hides": [
        "Her chilling realization that she never inspected page one of Brunner's raw 2024 methods binder herself"
      ],
      "must_not_know": [
        "Whether Dr. Brunner left a private methodological addendum explaining Konrad's exact 2024 role"
      ],
      "nested_tom": [
        "Keller believes Lindqvist thinks Basel's treasurer will crush her within twenty-four hours"
      ]
    },
    "npc_martin_lindqvist": {
      "knows": [
        "He lost Appendix C and Article IV on Alder Ridge's local Vermont vote",
        "Bern logged Receipt #CH-8841, freezing Basel for 48 hours and subpoenaing Brunner's 2024 raw logs co-signed by Konrad",
        "Miriam just confronted Konrad openly across the table over the undisclosed 2024 signature"
      ],
      "falsely_believes": [
        "Konrad's 2024 raw-log signature will permanently discredit him in front of both Miriam and Bern's auditors"
      ],
      "hides": [
        "That page seventeen of those same 2024 raw logs also carries Martin's own commercial-pilot modification memo if anyone knows where to look"
      ],
      "must_not_know": [
        "Whether Konrad kept a personal cryptographically dated copy of Brunner's full 2024 lab notebook before resigning"
      ],
      "nested_tom": [
        "Lindqvist believes Miriam thinks Konrad lied to her from Thursday night onward"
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 23,
      "timestamp": "2026-10-18T10:25:00Z",
      "scene_title": "The Clean Denominator",
      "player_input": "Leaving Miriam and Tobias to gather her Stowe co-op consent files for noon, I advance two hours and five minutes to 10:25 AM and walk alone onto the sunlit stone terrace of Alder Ridge Commons five minutes before Martin Lindqvist arrives. I bring zero parlor cues, zero double-taps, and zero sermons about loyalty; sitting across from Nora in flat uncadenced speech, I tell her she does not owe me or Miriam martyrdom, and I challenge her strictly as an econometrician: take the meeting, listen to every word Lindqvist offers, and run a single ruthless audit on his hidden denominator—ask yourself what silent concession per citation his restoration buys, and demand transparent written peer-review attribution without trading away Miriam's fieldwork rights, unless a faculty hearing or her own advisor forces her hand.",
      "clean_script": "EXT. ALDER RIDGE COMMONS STONE TERRACE - MORNING\n\nBright Sunday sunlight melts silver frost along the low granite wall overlooking the birch valley. Nora sits straight-backed at a cedar table in her charcoal wool blazer, her revised Econometrica manuscript weighted neatly beside a black paper coffee. She does not flinch when Konrad takes the bench opposite.\n\nNORA\nTen twenty-five. Five minutes early, no guilt speech, and you left Miriam back in North Hall so I would not have to watch the two of you trade meaningful looks over my manuscript.\nSmart move, Konrad. If you had walked out here preaching about graduate solidarity while my probation letter sits in Gert's drawer and Miriam turns down Swiss chairs, I would have signed anything Martin Lindqvist slid across this cedar just to watch your face.\nInstead you sit down and talk about the hidden denominator. You really are infuriatingly good at knowing which nerve actually matters to me.\n\nNora lays one crisp finger atop the title page of her Econometrica manuscript, her gaze sharpening into pure unsentimental quantitative focus.\n\nNORA\nFine. Put my craft on the scale instead of my loyalty, because that is a metric I actually respect.\nA bought flagship publication is like a rigged regression: it gets you past the hiring screen and then leaves you staring at dirty numbers every morning for ten years knowing you did not earn the numerator.\nI am still taking this ten-thirty meeting, Konrad, and I am not doing it as your loyal little sidekick. I want to hear what price Martin Lindqvist thinks a twenty-four-year-old economist will swallow.\n\nSteady leather footsteps climb the granite stairs from the lower gravel lot. A tall, silver-templed man of forty-nine in a tailored dark charcoal overcoat steps onto the terrace carrying a brushed-aluminum briefcase. Dr. Martin Lindqvist pauses cleanly at the top step, offering an effortless, genuinely warm academic smile.\n\nDR. MARTIN LINDQVIST\nNora. Forgive me, I hoped the frost would keep the terrace quiet, though I should have guessed Konrad never lets a promising colleague drink coffee unattended.\nGood morning, Konrad. Eight months since Zurich, and you still look like a man waiting for the orchestra to strike the wrong note.\nDo not get up on my account. Sit, both of you. Ten minutes of adult realism in the Vermont sun will save everyone on this ridge a remarkably wasteful Monday morning."
    },
    {
      "beat_id": 24,
      "timestamp": "2026-10-18T10:35:00Z",
      "scene_title": "The Zurich Architect",
      "player_input": "I stay calmly seated on the cedar bench without shielding Nora or interrupting her turn, letting her own sharp mind face Martin Lindqvist directly. I tell Lindqvist plainly that we already put Basel's 2021 co-funding sheet into Prof. Gert's hands yesterday afternoon, so he can skip the dramatic reveal about Helene Keller's hypocrisy and tell Nora straight what exact terms come attached to his sudden Econometrica generosity.",
      "clean_script": "EXT. ALDER RIDGE COMMONS STONE TERRACE - MORNING\n\nDr. Martin Lindqvist sets his brushed-aluminum briefcase flat on the sunlit granite wall and sits across from them with unhurried composure. His brows lift a fraction at Konrad's quiet preemptive strike, amused rather than rattled.\n\nDR. MARTIN LINDQVIST\nYou already handed Helene's 2021 co-funding sheet to Professor Gert yesterday? Bravo, Konrad. That actually saves us four minutes of polite fencing.\nThen let us talk cleanly, Nora, scholar to scholar. Your identification strategy in section three is genuinely sharp, even if I disagreed with your premise that institutional nudges always collapse once detected.\nHuman beings rarely build durable order out of pure spontaneous virtue; they rely on quiet architecture designed by people willing to shoulder the blame. That is all Zurich Behavioral Advisory builds.\nI am willing to step down formally from your Econometrica file today so an independent Zurich panel evaluates your revision strictly on math. Zero apology required, zero grudge held.\n\nNora rests both forearms cleanly on the cedar table beside her manuscript. A flash of pure competitive hunger crosses her posture, checked immediately as her econometric instinct locks onto the missing column.\n\nNORA\nThank you for reading section three closely, Dr. Lindqvist. Now show me the denominator.\nIf that independent panel truly carries zero hidden strings, pull a pen out of your coat right now and sign two plain sentences: first, your formal written recusal from my Econometrica submission; second, a full waiver of Zurich Behavioral Advisory's commercial rights to Appendix C of Miriam's rural-reciprocity grant.\nSign both in daylight, and I will gladly accept an honest second review on my math.\n\nSilence stretches crisp across the sunlit terrace. Lindqvist's smile thins into cool surgical respect as he clicks open one brushed-aluminum latch and draws out a stamped legal receipt.\n\nDR. MARTIN LINDQVIST\nVery sharp, Nora. You actually tested the constraint instead of blushing at the compliment.\nNo, I will not waive Appendix C, because yesterday evening I filed a formal Swiss copyright notice over Dr. Brunner's 2024 methodology directly with your university counsel, Walter Penn.\nUnless somebody produces Dr. Brunner's original January 2025 ethical-release letter before Monday's vote, Alder Ridge's trustees are legally bound to suspend Miriam's entire rural-reciprocity grant until arbitration clears.\n\nLindqvist snaps the aluminum latch shut, stands smoothly, and checks his silver wristwatch with effortless courtesy.\n\nDR. MARTIN LINDQVIST\nMy offer of an uncontested peer-review transfer stays open until six o'clock tonight, Nora. After six, the editorial desk closes the file permanently.\nNow if you will excuse me, I hear Professor Gert and Helene Keller are expecting company in the ethics chamber at noon. Do bring your binder, Konrad."
    },
    {
      "beat_id": 25,
      "timestamp": "2026-10-18T12:15:00Z",
      "scene_title": "Two Patrons, One Table",
      "player_input": "Returning from the terrace with Nora to meet Miriam and Tobias outside the administration wing, I advance an hour and forty minutes to 12:15 PM inside the second-floor ethics chamber where Prof. Gert has seated Dr. Helene Keller on his left and Dr. Martin Lindqvist on his right. When Lindqvist introduces his Swiss copyright hold over Dr. Brunner's 2024 methodology to freeze Miriam's grant, I place Miriam's Stowe co-op consent sheets cleanly into Prof. Gert's chair exhibits, remind Dr. Helene Keller calmly of her own open-merits test without a single threat or parlor cue, and ask her straight across the oak table whether Basel intends to watch Martin Lindqvist bury Dr. Brunner's work a second time.",
      "clean_script": "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - DAY\n\nHigh Sunday noon light pours across the long oak table. Prof. Gert presides with his bylaws binder open beside the fellows' blue chair-exhibit packet. Dr. Helene Keller sits immaculate on his left; Dr. Martin Lindqvist rests his elbow calmly beside his aluminum briefcase on his right, while Konrad, Miriam, Tobias, and Nora face them squarely.\n\nDR. MARTIN LINDQVIST\nCharming Vermont dairy co-op signatures, Konrad, truly. Yet local consent forms do not cure a Swiss intellectual-property reservation already logged with Walter Penn.\nAnd since Professor Gert prefers full transparency on his formal record, perhaps Helene would care to explain why Basel co-funded Dr. Brunner's protocols with Zurich through early 2024 before suddenly discovering rural ethics.\n\nEvery eye shifts to Dr. Helene Keller. For two beats she looks strictly at Lindqvist's calm smile, her patrician posture straightening into cold crystal steel. She opens her leather valise and lays two heavy wax-stamped folders flat onto Prof. Gert's blotter.\n\nDR. HELENE KELLER\nPut it into your minutes in large print, Professor. Basel co-funded Dr. Brunner with Martin until January 2024, when I broke ties over unconsented compliance metrics.\nFolder one is Basel's signed authentication appendix for Mr. Lindner. Folder two is Dr. Brunner's countersigned January 2025 ethical-release affidavit placing his methods in open commons and barring commercial copyright freezes.\nThere is your copyright claim, Martin. You always assumed everyone feared daylight as much as you.\n\nLindqvist lifts his silver pen cleanly, turns to page four of Brunner's affidavit, and smiles across the oak at Miriam and Gert.\n\nDR. MARTIN LINDQVIST\nMagnificent theater, Helene. Now read Article Four of Alder Ridge's accreditation bylaws beside Miriam's Saturday attestation.\nBrunner's release covers independent scholars free of undisclosed entanglement with their visiting advisor. Yet dorm logs and two witnesses confirm Mr. Lindner spent Friday and Saturday nights in Miriam's attic.\nI move formally to disqualify Miriam's attestation for undisclosed conflict and terminate Mr. Lindner's fellowship at tomorrow's nine o'clock trustee vote.\n\nMiriam keeps her palm dead steady on her leather journal, meeting Lindqvist's eyes without a flicker of apology.\n\nMIRIAM\nYou flew across an ocean to play dormitory hall monitor, Dr. Lindqvist? Konrad does not grade my papers, fund my stipend, or supervise a single credit of my doctorate.\n\nProf. Gert snaps his bylaws binder open with heavy, deliberate weight, his spectacles glinting squarely across the room.\n\nPROF. GERT\nBrunner's affidavit and Basel's signed appendix are admitted into Monday's docket. So is Dr. Lindqvist's formal bylaw motion, because I do not wave away accreditation challenges by instinct.\nTobias, if Article Four genuinely clears Mr. Lindner of supervisory authority, I want that statutory brief stamped at my clerk's night slot before ten tonight. Tomorrow at nine sharp, the full trustee board decides both Appendix C and Mr. Lindner's seat on this ridge."
    },
    {
      "beat_id": 26,
      "timestamp": "2026-10-18T20:15:00Z",
      "scene_title": "The Unwritten Clause",
      "player_input": "Across Sunday afternoon and early evening I work shoulder-to-shoulder with Tobias, Nora, and Miriam in North Hall until 8:15 PM, assembling an ironclad Article IV statutory rebuttal proving I hold zero grading, stipend, or supervisory authority over Miriam. After six o'clock passes without me asking Nora once what she emailed Zurich, I wait until Tobias and Nora finish collating the final clerk packet and ask Nora quietly how she is holding up—and once they leave to drop the brief at the clerk's night slot, I turn to Miriam in the quiet lamp-lit attic with zero armor left.",
      "clean_script": "INT. MIRIAM'S ATTIC STUDY, NORTH HALL - NIGHT\n\nEarly October snow flurries brush softly against the dark attic skylight. Tobias snaps the brass clip shut over a crisp twelve-page Article IV statutory brief while Nora sets a single printed two-line email calmly beside Miriam's desk lamp.\n\nNORA\nFive fifty-two. That is when I sent Martin Lindqvist my one-sentence decline, Konrad, since you had the manners not to hover over my shoulder watching the clock.\nAnd no, before anyone offers me a noble medal, it stings like hell. Two winters of econometrics went up in smoke at six-fourteen when the editorial desk sent a chilly two-line desk rejection.\nStill better than waking up ten years from now knowing Martin Lindqvist owns the footnote under my name. Come on, Tobias, walk me down to the clerk's night slot before this snow turns to ice.\n\nTobias tucks the Article IV packet dry inside his wool coat and offers Nora a quiet, genuine nod as they step out and pull the oak door shut softly behind them.\n\nSilence settles warmly around the shaded amber lamp. Miriam lays her fountain pen beside her unclasped journal, steps straight into Konrad's reach, and cups both warm palms along his cheeks, drawing his forehead gently down against hers.\n\nMIRIAM\nLook at what just happened in this tiny room, Konrad. Tobias found line nine after every rule binding him lifted, and Nora let Econometrica burn rather than sell her own math.\nNobody pulled a string. Nobody tapped a saucer. People actually chose the honest room when it cost them something real.\n\nShe kisses him slowly, lips warm and certain against his, lingering as her fingers slide down from his jaw to the open collar of his wool shirt. Her thumb brushes softly over the warm pulse along his throat while his palm settles warm against the curve of her waist beneath the hem of her soft knit sweater.\n\nMIRIAM\nNine o'clock tomorrow, trustees or no trustees, Martin Lindqvist does not get one inch of what belongs to us.\nKiss me right there again, slower. Right below my collarbone. Yes, just like that.\n\nHer breath warms softly against his temple as his lips linger along the warm hollow of her throat and collarbone, her fingers lacing securely through his hair while snow whispers quiet against the pitched glass above the quilt.\n\nMIRIAM\nStay close until daylight, Konrad. Let the snow bury Route 100 for nine hours, and let tomorrow morning take care of itself."
    },
    {
      "beat_id": 27,
      "timestamp": "2026-10-19T08:45:00Z",
      "scene_title": "Fifteen Minutes to Quorum",
      "player_input": "I stay close beside Miriam through the quiet snowlit night without checking the clock once, skipping twelve hours and thirty minutes across Sunday night into bright frosty Monday morning at 8:45 AM. Walking up the granite steps of the administration portico beside Miriam fifteen minutes before the full trustee conference call, I check in with Tobias and Nora on the stamped clerk receipt and watch the heavy oak doors closely to see what Prof. Gert and Dr. Helene Keller bring into nine o'clock.",
      "clean_script": "FADE TO BLACK.\n\nEXT. ADMINISTRATION WING PORTICO - MORNING\n\nThin white October snow dusts the granite balustrade and yellow birch branches under a pale razor-blue Monday sky. Tobias holds up a stamped pink clerk receipt beside Nora, whose wool coat collar sits turned high against the crisp chill.\n\nTOBIAS\nEight forty-five, pink clerk stamp dated nine-forty-two last night, and Walter Penn's office logged our Article Four rebuttal without a single procedural objection.\nWait until you hear the morning briefing from the clerk, though. Prof. Gert spent forty minutes on a private line with Walter Penn at seven-thirty, and Dr. Helene Keller walked straight past us ten minutes ago looking like someone who had not slept since Basel.\nOur Article Four statutory text is airtight: zero grading power, zero stipend authority, zero supervision. If Gert enforces the charter strictly instead of bowing to board nerves, Lindqvist loses both motions in twenty minutes.\n\nNora exhales a thin white plume of breath into the frosty air, her gaze sharp and entirely stripped of yesterday's self-doubt.\n\nNORA\nDo not start popping cider yet, Tobias. I watched Martin Lindqvist get out of his silver Volvo five minutes ago.\nA man who just lost a Swiss copyright hold and watched his Econometrica leverage walk away at five fifty-two does not stroll up snowy granite stairs whistling under his breath.\nHe is carrying something else inside that aluminum case besides Article Four, and my gut says it is aimed straight past Vermont.\n\nMiriam adjusts the leather strap of her satchel smoothly over her wool coat, giving Nora one steady, appreciative look before checking her watch.\n\nMIRIAM\nYour gut called Basel's funding well on Saturday, Nora, so I am not betting against it now. Whatever Martin brought inside that case, we walk in together with every page in daylight.\n\nThe heavy oak double doors swing inward with a resonant metallic click. Prof. Gert's clerk steps back to admit them, and Dr. Helene Keller pauses for three taut seconds inside the warm brass-lit threshold, her charcoal cashmere coat still buttoned to the throat and her voice dropping to a low, razor-quiet murmur strictly for Konrad.\n\nDR. HELENE KELLER\nWatch Martin's second motion once the board finishes voting on Appendix C, Konrad. My Zurich desk flagged an encrypted transmission to Bern late last night.\nHe did not fly across the Atlantic just to lose a rural footnote, and my Basel board treasurer has not stopped calling my room since seven. Come inside. Quorum starts in ten minutes."
    },
    {
      "beat_id": 28,
      "timestamp": "2026-10-19T09:15:00Z",
      "scene_title": "The Open Charter",
      "player_input": "Walking into the sunlit second-floor ethics chamber beside Miriam as nine o'clock strikes and the brass speakerphone connects live to the three off-site trustees and university counsel Walter Penn, I advance thirty minutes through the formal roll call and written findings to 9:15 AM without a single covert cue or interruption. Once Prof. Gert calls the unanimous trustee voice vote on Appendix C and Tobias's Article IV statutory rebuttal, I keep my gaze squarely on Martin Lindqvist's aluminum briefcase and ask him calmly on the live record to stop smiling over our Vermont minutes and put his Bern motion directly onto the oak table.",
      "clean_script": "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - MORNING\n\nBright white snow-glare pours across the long oak table. A brass conference speakerphone hums faintly at the center beside Prof. Gert's open charter binder. All seven principals sit motionless as the final off-site trustee voice finishes calling aye over the line.\n\nPROF. GERT\nLet the permanent minutes record a unanimous board voice vote.\nFirst, Dr. Brunner's signed January 2025 ethical-release affidavit and Basel's authenticated appendix defeat Zurich's copyright hold cleanly. Appendix C's commercial data-sharing rider is stricken permanently; Miriam's rural-reciprocity fieldwork belongs strictly to her and the communities she studied.\nSecond, under Article Four as briefed by Tobias, Mr. Lindner holds zero grading, stipend, or supervisory authority over Miriam. Dr. Lindqvist's conflict motion is denied, and Mr. Lindner's visiting fellowship stands intact on provisional review.\n\nMiriam releases one quiet, unhurried exhale beside Konrad, while Tobias and Nora exchange a brief crisp nod across their manila folders. Across the oak, Martin Lindqvist clicks his aluminum briefcase latches shut with serene, unruffled precision.\n\nDR. MARTIN LINDQVIST\nCongratulations, Professor Gert, and congratulations to your spirited young fellows. Truly a textbook Vermont triumph.\nAnd since Konrad kindly invited me to put my second motion directly onto the live record while university counsel Walter Penn is still listening, here is receipt number CH-8841 from Bern.\nBecause Helene entered Basel's 2021-to-2024 co-funding of Dr. Brunner's behavioral-autonomy protocols into a public American trustee minute yesterday, Zurich's compliance board held a statutory duty to forward that transcript to the Swiss Federal Science Foundation audit desk in Bern last night.\nAs of eight o'clock Central European Time this morning, Bern issued a forty-eight-hour freeze on Basel's international endowment disbursements and formally subpoenaed Dr. Brunner's original 2024 raw laboratory logs.\n\nA sharp buzz vibrates loudly across the polished oak right beside Dr. Helene Keller's hand. Her face drains pale as the dark glass screen lights up in stark capitals: BASEL BOARD TREASURER.\n\nDR. MARTIN LINDQVIST\nOh, and one delightful footnote for the anthropologist at the table before Bern opens the vault tomorrow at nine o'clock Swiss time.\nPage one of Dr. Brunner's original 2024 behavioral-conditioning raw logs carries Konrad Lindner's own fountain-pen co-signature as lead methods analyst. Enjoy your Vermont victory, everyone. Forty-eight hours starts now.\n\nSilence slams down across the snow-lit chamber. Miriam turns slowly in her oak chair to look straight into Konrad's face, every trace of quiet morning warmth sharpening into razor-edged, unblinking forensic light.\n\nMIRIAM\nWait a second, Konrad. Look at me.\nYour fountain-pen signature is sitting on Dr. Brunner's original 2024 raw conditioning logs in Bern, and we are hearing about it from Martin Lindqvist with forty-eight hours left on the clock?"
    }
  ]
}
```
