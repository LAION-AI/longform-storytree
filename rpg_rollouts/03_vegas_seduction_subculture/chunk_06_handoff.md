# Subagent Rollout Handoff Pack — Chunk 06

- **Scenario:** `vegas_seduction_subculture` — *The Velvet Routine*
- **Beat Window:** Beat `53` → Beat `64` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-01T17:48:00Z` (Sunday, Nov 01, 2026 — 05:48 PM UTC)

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
  "scenario_id": "vegas_seduction_subculture",
  "next_beat_id": 53,
  "current_clock_iso": "2026-11-01T17:48:00Z",
  "current_day_label": "Sunday, Nov 01, 2026 — 05:48 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_status_mirror",
      "name": "The Unscripted Honesty Penalty",
      "status": "active",
      "targets": [
        "npc_tarek",
        "npc_dennis"
      ],
      "alert": "TIMER_TICKING (0.63h / 18.0h)",
      "condition": "Whenever Roman abandons scripted routines in favor of genuine vulnerability or tells a student to drop manipulative framing, Tarek privately frames it to paying clients as 'Roman losing his edge' to poach the bootcamp brand within 48 hours.",
      "exceptions": [
        "Only escalates when Tarek witnesses or hears concrete reports from students"
      ],
      "hard_invariants": [
        "Tarek genuinely believes transactional game is the only honest currency in Vegas"
      ],
      "intensity_driver": "tarek_honors_transactional_code_by_burning_dante_while_closing_velvet_era_forever",
      "collision_warnings": [
        "npc_dennis: collides with trg_consent_alias_protocol, trg_disclosure_firewall_pact"
      ]
    },
    {
      "trigger_id": "trg_hannah_tell_tracker",
      "name": "Journalist Micro-Routine Detector",
      "status": "suppressed",
      "targets": [
        "npc_hannah"
      ],
      "alert": "TIMER_DUE (121.63h >= 8.0h)",
      "condition": "Because Hannah spent two weeks studying Mystery-style workshop transcripts before arriving, any time Roman slips back into a canned neg, false time-constraint, or rehearsed compliance test, her warmth drops two notches and she logs the exact technique mentally for her expose.",
      "exceptions": [
        "Disarms only when Roman risks genuine uncalculated self-disclosure"
      ],
      "hard_invariants": [
        "Hannah is sharply perceptive and emotionally attracted only when she senses the real man underneath the costume"
      ],
      "intensity_driver": "disarmed_by_costly_unadvertised_integrity_and_honest_confession",
      "collision_warnings": [
        "npc_hannah: collides with trg_silver_ring_anchor, trg_consent_alias_protocol, trg_disclosure_firewall_pact"
      ]
    },
    {
      "trigger_id": "trg_silver_ring_anchor",
      "name": "The Silver Ring Tell-Inversion Anchor",
      "status": "suppressed",
      "targets": [
        "npc_hannah",
        "npc_valeria"
      ],
      "alert": "TIMER_DUE (175.67h >= 6.0h)",
      "condition": "While Hannah holds or watches the flat silver ring, Roman is barred from stage techniques and she reciprocates by auditing both his tells and her own candor; if Roman touches the ring, stage craft resumes; third-party interruptions snap her back to reporter distance.",
      "exceptions": [
        "Fails immediately if Roman touches the ring to dodge a direct business or money question",
        "Third-party venue interruptions suspend warmth until privacy returns"
      ],
      "hard_invariants": [
        "Hannah retains complete editorial autonomy and will burn the story if she catches him faking vulnerability"
      ],
      "intensity_driver": "consciously_set_aside_for_unscripted_intimacy",
      "collision_warnings": [
        "npc_hannah: collides with trg_hannah_tell_tracker, trg_consent_alias_protocol, trg_disclosure_firewall_pact",
        "npc_valeria: collides with trg_consent_alias_protocol"
      ]
    },
    {
      "trigger_id": "trg_consent_alias_protocol",
      "name": "The First-Name Glass Wall",
      "status": "active",
      "targets": [
        "npc_hannah",
        "npc_dennis",
        "npc_valeria"
      ],
      "alert": "TIMER_TICKING (0.0h / 12.0h)",
      "condition": "Dennis stays on record under strict first-name-only zero-employer attribution, Valeria casino remains unnamed if her staff respects guest privacy, and Hannah receives uncensored access to both Sunday rooms; if Roman coaches Dennis lines, Dennis withdraws consent immediately; if Valeria uses security to intimidate Hannah, the casino returns to the lead paragraph.",
      "exceptions": [
        "Does not shield Tarek Haddad or Dante Morales because they used Velvet and the lounge brand commercially without consent",
        "Void immediately if Roman whispers scripted talking points to Dennis before or during recording"
      ],
      "hard_invariants": [
        "Hannah never trades editorial conclusions for access",
        "Dennis refuses to be used as either a punchline or a PR prop"
      ],
      "intensity_driver": "december_issue_locked_with_dennis_and_valeria_100_percent_protected",
      "collision_warnings": [
        "npc_hannah: collides with trg_hannah_tell_tracker, trg_silver_ring_anchor, trg_disclosure_firewall_pact",
        "npc_dennis: collides with trg_status_mirror, trg_disclosure_firewall_pact",
        "npc_valeria: collides with trg_silver_ring_anchor"
      ]
    },
    {
      "trigger_id": "trg_disclosure_firewall_pact",
      "name": "The Dual-Byline Firewall",
      "status": "active",
      "targets": [
        "npc_hannah",
        "npc_claire",
        "npc_dennis"
      ],
      "alert": "TIMER_TICKING (0.0h / 8.0h)",
      "condition": "Hannah accepts mandatory ethics recusal on Roman personal profile and six-month co-byline probation while keeping Dennis first-name-only tape locked inside independent editorial escrow, provided Roman delivers the complete unredacted 2024 Rio ledger before 7:45 AM; if any page is scrubbed or withheld, Claire transfers the raw archive to metro reporter Samira Patel and removes Hannah from the feature.",
      "exceptions": [
        "Does not shield Roman from full on-the-record scrutiny over March 2024 Rio",
        "Suspends automatically if Tarek withdraws his 8:00 AM statement prior to verification"
      ],
      "hard_invariants": [
        "Claire Bennett prioritizes institutional credibility above every personal loyalty",
        "Hannah refuses to let Roman buy her career by hiding his own guilt"
      ],
      "intensity_driver": "probation_lifted_december_cover_drops_at_midnight_manhattan_vs_phoenix_crossroads_live",
      "collision_warnings": [
        "npc_hannah: collides with trg_hannah_tell_tracker, trg_silver_ring_anchor, trg_consent_alias_protocol",
        "npc_dennis: collides with trg_status_mirror, trg_consent_alias_protocol"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_roman": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "scottsdale_conference_room",
        "emotional": "calm_deep_craft_flow -> razor_daylight_command",
        "reputation_score": "top_coach",
        "knowledge_gained": "filed_notarized_arizona_anti_slapp_declaration_with_local_counsel",
        "clothing_appearance": "charcoal_suit_no_tie_court_folder_in_hand"
      }
    },
    "npc_hannah": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "scottsdale_conference_room",
        "age": 29,
        "role": "investigative_journalist_poker_writer",
        "emotional": "composed_journalistic_precision -> stunned_electric_crossroads",
        "cover_story": "writing_strip_nightlife_piece",
        "social_relational": "chooses_unperformed_intimate_closeness_before_sunday_climax",
        "cognitive_beliefs": "verifies_roman_left_his_own_worst_rio_receipts_unredacted",
        "knowledge_gained": "claire_lifted_probation_and_offered_permanent_manhattan_lead_investigative_desk_starting_january_2"
      }
    },
    "npc_tarek": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "scottsdale_sunset_grill_patio",
        "age": 31,
        "role": "co_instructor_rival",
        "emotional": "cornered_calculating_bitterness -> dry_vindictive_self_preservation",
        "social_relational": "files_sworn_recall_affidavit_exposing_dante_transfer",
        "cognitive_beliefs": "suspects_roman_knows_something_about_alumni_list",
        "knowledge_gained": "dante_courier_offered_2500_sanction_cash_plus_4000_to_recant_wednesday_recall"
      }
    },
    "npc_dennis": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "san_jose_apartment",
        "age": 27,
        "role": "lonely_engineer_student",
        "emotional": "fierce_clear_eyed_agency -> amused_unshakeable_steadiness",
        "psychological_defense": "script_confidence_cracked",
        "cognitive_beliefs": "realizes_hannah_saw_his_real_coffee_shop_growth",
        "social_relational": "steps_up_as_equal_adult_strategist_guiding_roman",
        "knowledge_gained": "keene_rule_45_subpoena_targets_unnamed_silicon_valley_engineer"
      }
    },
    "npc_valeria": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mirage_compliance_lobby",
        "age": 26,
        "role": "vip_host_former_rival_coach_ally",
        "emotional": "furious_cornered_sharpness -> icily_protective_rage",
        "social_relational": "accepts_roman_sworn_docket_to_clear_suspension_while_maintaining_hard_wall",
        "knowledge_gained": "bradford_keene_faxed_arizona_preservation_demand_to_mirage_compliance",
        "cognitive_beliefs": "realizes_roman_refuses_to_revert_to_old_transactional_pact"
      }
    },
    "obj_silver_ring": {
      "entity_type": "object",
      "state": {
        "spatial_location": "glass_coaster_beside_terrace_lamp",
        "function": "peacocking_conversational_anchor",
        "ownership_possession": "set_aside_off_active_board"
      }
    },
    "loc_strip_lounge_terrace": {
      "entity_type": "location",
      "state": {
        "atmosphere": "pressurized_wager_under_student_scrutiny"
      }
    },
    "obj_napkin_notes": {
      "entity_type": "object",
      "state": {
        "spatial_location": "under_hannah_left_wrist",
        "functional_or_digital_state": "contains_watch_glance_entry"
      }
    },
    "obj_client_usb": {
      "entity_type": "object",
      "state": {
        "spatial_location": "penthouse_kitchenette_counter",
        "functional_or_digital_state": "returned_as_mockery_already_mirrored_offsite"
      }
    },
    "grp_velvet_cohort": {
      "entity_type": "group_or_faction",
      "state": {
        "cohesion": "small_honest_core_formed -> self_sustaining_nine_person_phoenix_practice",
        "alert_level": "retaliatory_scottsdale_off_strip_attack_live",
        "resources": "deposit_1200_released_and_workshop_invoice_settled_honestly"
      }
    },
    "obj_llc_filing": {
      "entity_type": "object",
      "state": {
        "spatial_location": "vegas_diner_booth_table",
        "functional_or_digital_state": "exposed_between_roman_and_hannah"
      }
    },
    "obj_suite_slip": {
      "entity_type": "object",
      "state": {
        "spatial_location": "vip_back_office_desk",
        "functional_or_digital_state": "reveals_suite_1408_mirage_tower_annex"
      }
    },
    "obj_refund_checks": {
      "entity_type": "object",
      "state": {
        "spatial_location": "penthouse_glass_table",
        "functional_or_digital_state": "two_4000_cashiers_checks_ready"
      }
    },
    "npc_gavin": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "suite_1408",
        "emotional": "jarred_skeptical -> unsentimental_closure",
        "cognitive_beliefs": "distrusts_both_tarek_upsell_and_roman_past",
        "social_relational": "accepts_4000_refund_without_malice"
      }
    },
    "obj_elevator_still_email": {
      "entity_type": "object",
      "state": {
        "spatial_location": "penthouse_bedroom_linen",
        "functional_or_digital_state": "claire_bennett_7am_ultimatum_plus_rio_archive_live"
      }
    },
    "obj_rio_ledger_archive": {
      "entity_type": "object",
      "state": {
        "spatial_location": "penthouse_bedroom_linen",
        "functional_or_digital_state": "committed_for_745am_manhattan_fact_check_upload"
      }
    },
    "obj_console_audit_log": {
      "entity_type": "object",
      "state": {
        "spatial_location": "vip_back_office_terminal",
        "functional_or_digital_state": "identifies_badge_4418_devon_reyes_2104_export"
      }
    },
    "npc_devon": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "panicked_evasive -> deflated_confessing",
        "social_relational": "surrenders_dante_zelle_receipt_and_burner_text"
      }
    },
    "obj_zelle_proof": {
      "entity_type": "object",
      "state": {
        "spatial_location": "valeria_phone_and_hannah_recorder",
        "functional_or_digital_state": "500_zelle_apex_hospitality_to_devon_linking_dante_and_tarek"
      }
    },
    "npc_claire": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "icy_institutional_enforcement -> stern_grudging_verification",
        "knowledge_gained": "moura_confirmed_6500_zero_nda_wire_and_samira_found_zero_active_coverup",
        "social_relational": "locks_745am_upload_deadline_and_keeps_8am_tarek_call_live"
      }
    },
    "npc_dante": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "cold_self_preserving_betrayal -> cornered_explosive_collapse",
        "social_relational": "cuts_tarek_loose_publicly_to_shield_scottsdale_shell",
        "location": "scottsdale_conference_room"
      }
    },
    "obj_vip_host_card": {
      "entity_type": "object",
      "state": {
        "spatial_location": "mirage_terrace_marble_table",
        "ownership_possession": "surrendered_voluntarily_to_valeria"
      }
    },
    "obj_redacted_breach_memo": {
      "entity_type": "object",
      "state": {
        "spatial_location": "hannah_possession",
        "functional_or_digital_state": "signed_redacted_termination_memo_targeting_dante_shell"
      }
    },
    "obj_velvet_bank_freeze": {
      "entity_type": "object",
      "state": {
        "spatial_location": "roman_banking_portal",
        "functional_or_digital_state": "18400_escrow_released_by_court_order_plus_2500_sanctions_on_tarek"
      }
    },
    "obj_perjury_affidavit": {
      "entity_type": "object",
      "state": {
        "spatial_location": "bootcamp_penthouse_table",
        "functional_or_digital_state": "page_4_sworn_denial_contradicted_by_oct_21_apex_social_llc_filing"
      }
    },
    "obj_sf_address_card": {
      "entity_type": "object",
      "state": {
        "spatial_location": "penthouse_glass_table_beside_keys",
        "functional_or_digital_state": "hannah_real_noe_valley_address_written_on_marcus_card"
      }
    },
    "npc_kowalski": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "clark_county_courtroom_14",
        "emotional": "bored_confidence -> alarmed_professional_mortification"
      }
    },
    "obj_rio_voice_memo": {
      "entity_type": "object",
      "state": {
        "spatial_location": "dante_pi_inbox",
        "functional_or_digital_state": "march_16_2024_rio_voice_memo_and_6500_iou_obtained_from_rafael_moura"
      }
    },
    "obj_penthouse_lease_exit": {
      "entity_type": "object",
      "state": {
        "spatial_location": "roman_banking_portal",
        "functional_or_digital_state": "14000_penthouse_lease_exit_settled_velvet_balance_4400"
      }
    },
    "npc_delgado": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "scottsdale_conference_room",
        "emotional": "rattled_gliding_cruelty -> cold_frantic_self_extraction",
        "knowledge_gained": "roman_holds_raw_smtp_header_linking_brickell_proxy_to_scottsdale_venue_smear"
      }
    },
    "obj_alumni_csv_miami": {
      "entity_type": "object",
      "state": {
        "spatial_location": "delgado_brickell_cloud_and_ipad",
        "functional_or_digital_state": "aws_mailer_suspended_stripe_held_zero_resale_value"
      }
    },
    "obj_alumni_breach_notice": {
      "entity_type": "object",
      "state": {
        "spatial_location": "184_velvet_alumni_inboxes",
        "functional_or_digital_state": "signed_nrs_603a_breach_notice_sent_destroying_miami_list_value"
      }
    },
    "obj_moura_wire_receipt": {
      "entity_type": "object",
      "state": {
        "spatial_location": "roman_personal_checking_and_manhattan_fact_check",
        "functional_or_digital_state": "6500_wired_to_rafael_moura_zero_nda_personal_savings_under_3200"
      }
    },
    "obj_advance_galley": {
      "entity_type": "object",
      "state": {
        "spatial_location": "hannah_laptop_noe_valley_kitchen",
        "functional_or_digital_state": "december_pacific_monthly_galley_locked_dennis_safe_rio_quote_unfiltered"
      }
    },
    "obj_dante_defamation_claim": {
      "entity_type": "object",
      "state": {
        "spatial_location": "maricopa_court_and_manhattan_legal_archive",
        "functional_or_digital_state": "withdrawn_with_prejudice_alongside_rule_45_subpoena"
      }
    },
    "obj_maricopa_subpoena": {
      "entity_type": "object",
      "state": {
        "spatial_location": "manhattan_legal_desk_and_scottsdale_docket",
        "functional_or_digital_state": "expedited_rule_45_subpoena_targeting_hannah_raw_audio_dennis_and_valeria"
      }
    },
    "npc_arthur_glick": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "manhattan_pacific_monthly_office",
        "emotional": "clinical_skepticism -> abrasive_litigator_challenge"
      }
    },
    "npc_ray_mendoza": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "scottsdale_roastery_studio",
        "emotional": "skeptical_guarded_hostility -> dry_earned_respect",
        "social_relational": "unfreezes_1200_deposit_and_forwards_delgado_raw_smtp_headers"
      }
    },
    "obj_tarek_coercion_sheet": {
      "entity_type": "object",
      "state": {
        "spatial_location": "keene_briefcase_and_manhattan_legal_queue",
        "functional_or_digital_state": "notarized_saturday_declaration_claiming_roman_coerced_wednesday_recall"
      }
    },
    "obj_tarek_sms_clue": {
      "entity_type": "object",
      "state": {
        "spatial_location": "roman_phone_phoenix_motel_desk",
        "functional_or_digital_state": "tarek_text_pointing_to_page_two_notary_stamp_and_sunday_10am_scottsdale_diner"
      }
    },
    "obj_tarek_poison_pill_packet": {
      "entity_type": "object",
      "state": {
        "spatial_location": "scottsdale_sunset_grill_table",
        "functional_or_digital_state": "notarized_page_two_exposing_dante_2500_witness_payoff_plus_courier_receipt_and_devon_burner_sim"
      }
    },
    "obj_ngc_public_docket": {
      "entity_type": "object",
      "state": {
        "spatial_location": "nevada_gaming_portal_and_roman_phone",
        "functional_or_digital_state": "public_inquiry_ngc_26_4092_naming_apex_hospitality_scottsdale_with_zero_casino_attribution"
      }
    },
    "npc_bradford_keene": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "scottsdale_conference_room",
        "emotional": "polished_corporate_detachment -> horrified_bar_license_panic"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_hannah": {
      "knows": [
        "Dante withdrew his claim and subpoena with prejudice",
        "All four sections lock for midnight digital release with Dennis completely safe",
        "Claire lifted her probation and offered a permanent Manhattan lead investigative desk starting January 2, answer due Monday noon"
      ],
      "falsely_believes": [
        "Roman might reflexively push her to take Manhattan cleanly even if part of him aches at losing her proximity"
      ],
      "hides": [
        "Exhilarated career joy colliding straight into fierce reluctance to build three thousand miles of distance right after finding real closeness"
      ],
      "must_not_know": [
        "How Dennis, Maya, and Roman's nine Phoenix attendees will actually react when midnight's cover drops online"
      ],
      "nested_tom": [
        "Hannah believes Roman knows neither of them would ever ask the other to shrink their real craft."
      ]
    },
    "npc_tarek": {
      "knows": [
        "Judge Castellano's $2,500 fine is legally paid using Dante's own courier money",
        "Roman now holds page two, the courier receipt, and the burner SIM"
      ],
      "falsely_believes": [
        "He will never hear Roman Halek's name again after leaving Scottsdale"
      ],
      "hides": [
        "A tiny, unacknowledged sliver of respect that Roman showed up alone with zero bluff"
      ],
      "must_not_know": [
        "About Hannah's presence in Scottsdale or Claire's upcoming Manhattan offer"
      ],
      "nested_tom": [
        "Tarek believes Dante thinks Keene's Saturday filing already won the weekend."
      ]
    },
    "npc_dennis": {
      "knows": [
        "Keene's Rule 45 subpoena is fishing for his name inside Hannah's raw audio",
        "Roman is in Phoenix fighting both the subpoena and Delgado's venue smear"
      ],
      "falsely_believes": [
        "Tarek's Wednesday recall certificate is securely locked on the Clark County docket without interference"
      ],
      "hides": [
        "Quiet pride at guiding Roman toward the raw SMTP header check like an equal colleague"
      ],
      "must_not_know": [
        "That Dante's cash courier is at Tarek's motel right now trying to buy a recantation"
      ],
      "nested_tom": [
        "Dennis believes Roman thinks Dennis might panic at the word subpoena."
      ]
    },
    "npc_valeria": {
      "knows": [
        "Nadia Osei posted public inquiry NGC-26-4092 naming Apex Hospitality Scottsdale LLC with zero Mirage reference"
      ],
      "falsely_believes": [
        "She has permanently closed the book on both Roman and Dante"
      ],
      "hides": [
        "Cool satisfaction that her casino license emerged spotless while Dante faces formal state enforcement"
      ],
      "must_not_know": [
        "About Tarek's page-two notary poison pill"
      ],
      "nested_tom": [
        "Valeria believes Roman will finally stay off Las Vegas Boulevard for good."
      ]
    },
    "npc_gavin": {
      "knows": [
        "He has his full $4,000 cashier's check in hand",
        "Roman admitted Rio cleanly"
      ],
      "falsely_believes": [
        "Velvet is basically finished as a business"
      ],
      "hides": [
        "Slight admiration that Roman didn't fight the refund"
      ],
      "must_not_know": [
        "About Valeria or the casino floor conflict"
      ],
      "nested_tom": [
        "Gavin believes Dennis actually got what he paid for even if Gavin didn't."
      ]
    },
    "npc_devon": {
      "knows": [
        "He is fired effective 12:48 AM and threatened with Clark County prosecution if he tips off Dante"
      ],
      "falsely_believes": [
        "Hannah's recorder will never be subpoenaed"
      ],
      "hides": [
        "Deep shame over throwing away his job for five hundred dollars"
      ],
      "must_not_know": [
        "About Claire Bennett or Tarek's 8:00 AM interview"
      ],
      "nested_tom": [
        "Devon believes Valeria will prosecute him instantly if he makes a single phone call."
      ]
    },
    "npc_claire": {
      "knows": [
        "Withdrawal with prejudice is verified, December issue is locked, and she offered Hannah a permanent Manhattan lead desk"
      ],
      "falsely_believes": [
        "Hannah will accept Manhattan easily by Monday noon"
      ],
      "hides": [
        "Genuine editorial pride at publishing the sharpest investigation Pacific Monthly has run in five years"
      ],
      "must_not_know": [
        "How deeply rooted Hannah's connection to Roman has grown outside Vegas"
      ],
      "nested_tom": [
        "Claire believes Roman will face midnight's digital reaction without hiding."
      ]
    },
    "npc_dante": {
      "knows": [
        "His defamation suit and subpoena are dead with prejudice",
        "Nevada Gaming Enforcement just emailed Apex Hospitality Scottsdale a formal Monday morning production order"
      ],
      "falsely_believes": [
        "He can still hire another Scottsdale attorney to contain Nevada Gaming Enforcement"
      ],
      "hides": [
        "Mounting panic walking alone across the twilight parking garage"
      ],
      "must_not_know": [
        "What Claire offered Hannah inside Suite 410 after he left"
      ],
      "nested_tom": [
        "Dante believes Delgado will cut every tie with him permanently by morning."
      ]
    },
    "npc_kowalski": {
      "knows": [
        "Tarek induced him to file a materially false jurat on page four"
      ],
      "falsely_believes": [
        "Cutting ties instantly insulates his bar license completely"
      ],
      "hides": [
        "Furious embarrassment before Judge Castellano"
      ],
      "must_not_know": [
        "About Dante Morales or the Miami syndicate sale"
      ],
      "nested_tom": [
        "Kowalski believes Judge Castellano thinks he failed to vet his client's corporate filings."
      ]
    },
    "npc_nadia_osei": {
      "knows": [
        "Apex Hospitality Scottsdale's attorney just faxed an Arizona preservation threat citing ANX-ELV-04 witness records"
      ],
      "falsely_believes": [
        "Dante Morales is unaware his $500 Zelle trail is already flagged for Gaming Enforcement subpoena"
      ],
      "hides": [
        "Crisp regulatory determination to clear a public docket reference number before Sunday afternoon"
      ],
      "must_not_know": [
        "About Hannah Cole's Pacific Monthly print deadline"
      ],
      "nested_tom": [
        "Nadia believes Valeria is keeping quiet strictly to protect Mirage's license."
      ]
    },
    "npc_delgado": {
      "knows": [
        "Roman refunded three Phoenix attendees leaving $1,910 and holds a raw Brickell SMTP header from Ray Mendoza",
        "Keene is emailing Tarek's Saturday declaration to Manhattan at 4:15 PM"
      ],
      "falsely_believes": [
        "Tarek's Saturday declaration cleanly neutralizes Clark County without exposing Dante's $2,500 cash payment"
      ],
      "hides": [
        "Sharp internal alarm that his Brickell proxy left line fourteen unstripped in Ray's inbox"
      ],
      "must_not_know": [
        "That Tarek planted a witness-tampering poison pill inside paragraph three of his own declaration"
      ],
      "nested_tom": [
        "Delgado believes Roman thinks the SMTP header alone can stop a $250,000 defamation claim."
      ]
    },
    "npc_arthur_glick": {
      "knows": [
        "Keene's Rule 45 subpoena targets actual malice and shield-law waiver",
        "Roman has under $3,000 left and a damaging Rio quote"
      ],
      "falsely_believes": [
        "Roman is likely a smooth promoter who will settle privately once sued for $250,000"
      ],
      "hides": [
        "Genuine worry that insurers will pull the plug Sunday evening unless Nevada Gaming Enforcement paper surfaces"
      ],
      "must_not_know": [
        "That Valeria already cleared her audit and holds a live Nevada Gaming Enforcement reference number on Dante"
      ],
      "nested_tom": [
        "Glick believes Keene expects Pacific Monthly's carrier to force a quiet Sunday settlement."
      ]
    },
    "npc_ray_mendoza": {
      "knows": [
        "Nine attendees rebooked freely and Roman's deposit is cleared cleanly"
      ],
      "falsely_believes": [
        "Delgado's Miami smear is completely dead after yesterday's header forward"
      ],
      "hides": [
        "Quiet pride seeing his roastery studio host real human conversation instead of hustle theater"
      ],
      "must_not_know": [
        "About Nevada Gaming Enforcement docket NGC-26-4092"
      ],
      "nested_tom": [
        "Ray believes Roman finally found work that fits him."
      ]
    },
    "npc_marcus": {
      "knows": [
        "All nine attendees signed up for next month",
        "Keene, Dante, and Delgado summoned local counsel to Suite 410 at 5:00 PM"
      ],
      "falsely_believes": [
        "Roman's evening meeting is simply a straightforward settlement drop"
      ],
      "hides": [
        "Genuine excitement watching an authentic Phoenix communication workshop take root"
      ],
      "must_not_know": [
        "About Hannah's presence inside Suite 410 or Claire Bennett's Manhattan ultimatum"
      ],
      "nested_tom": [
        "Marcus believes Ray is proud he backed Roman yesterday morning."
      ]
    },
    "npc_bradford_keene": {
      "knows": [
        "He transmitted a client-paid witness recantation to New York counsel without reading page two",
        "Arthur Glick holds instant sanctions and DA referral leverage"
      ],
      "falsely_believes": [
        "Withdrawing with prejudice cleanly insulates his firm from Arizona bar discipline"
      ],
      "hides": [
        "Burning humiliation in front of senior Manhattan First Amendment counsel"
      ],
      "must_not_know": [
        "How Roman obtained the pink cash-courier receipt directly from Tarek at Sunset Grill"
      ],
      "nested_tom": [
        "Keene believes Glick knows Keene was blindsided by Morales's cash courier."
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk_index": 3,
      "beat_range": "17-28",
      "timespan": "2026-10-26T00:02:00Z -> 2026-10-26T22:15:00Z",
      "summary": "After midnight Monday, Roman opened his unredacted March 2024 Rio vouchers for Hannah, revealing Tarek co-signed a twenty percent promoter draw, and traced the 8:15 PM elevator still watermark (ANX-ELV-04) to bribed clerk Devon Reyes, who confessed on tape to a $500 Zelle payment from Dante Morales's Scottsdale shell. At 7:00 AM, Hannah disclosed their evening upfront to Claire Bennett, accepting six-month co-byline probation for written first-name escrow protecting Dennis once Roman uploaded raw Rio files. At 8:04 AM, Claire shattered Tarek's whistleblower story live. Before Monday noon on the Mirage terrace, Dante betrayed Tarek, Valeria delivered a redacted breach memo, and Roman surrendered his VIP card. After an unscripted evening, Hannah uncovered perjury inside Tarek's $18,400 bank freeze beside Valeria's Miami-leak warning, leaving Roman her Noe Valley address."
    },
    {
      "chunk_index": 4,
      "beat_range": "29-40",
      "timespan": "2026-10-27T05:50:00Z -> 2026-10-30T07:15:00Z",
      "summary": "After Hannah flew to San Francisco under strict probation Tuesday dawn, Roman exposed Tarek's page-4 perjury before Judge Castellano via the Oct 21 Apex Social LLC filing, dissolving the $18,400 freeze and arming a 48-hour alumni recall order. Tarek flipped Miami buyer Victor Delgado while revealing Dante's PI obtained Roman's unlogged March 16, 2024 Rio voice note and $6,500 tab from Rafael Moura. Roman handed Valeria sworn court proof clearing her compliance suspension, then hit Act II collapse when Delgado scraped Dennis's employer and Claire suspended Hannah's byline. Confessing to Dennis, Roman sent a 184-alumni breach notice killing Delgado's mailer, cleared Samira Patel's audit, wired Moura $6,500 without an NDA, and reconciled in Noe Valley before Dante's Scottsdale defamation suit and a Phoenix venue freeze struck Friday."
    },
    {
      "chunk_index": 5,
      "beat_range": "41-52",
      "timespan": "2026-10-30T07:35:00Z -> 2026-11-01T17:48:00Z",
      "summary": "Friday morning, Bradford Keene served an expedited Maricopa Rule 45 subpoena targeting Hannah's raw audio to unmask Dennis and Valeria before Pacific Monthly's Sunday insurer cutoff. Flying coach to Phoenix on his last $2,940 while respecting strict editorial separation, Roman warned Dennis, who flagged Delgado's raw SMTP headers, and secured public Nevada Gaming Enforcement docket NGC-26-4092 from Valeria. Saturday in Scottsdale, Roman showed his verbatim March 16 Rio quote to Ray Mendoza and twelve attendees, absorbing $900 in refunds so nine stayed freely, unfreezing the room and capturing Delgado's Brickell relay tag. After Keene ambushed Roman with Tarek's paid recantation, Tarek handed over a notarized page-two witness-tampering trap Sunday, forcing withdrawal with prejudice as Claire locked December print and offered Hannah a Manhattan lead desk."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 47,
      "timestamp": "2026-10-31T17:45:00Z",
      "scene_title": "The Notary Trap and the Unlisted Ping",
      "player_input": "Time-skip three hours and twenty-five minutes to Saturday 5:45 PM inside my stark seventy-nine-dollar Camelback motel room as dusty orange twilight settles behind vinyl blinds. Hannah knocks once from the courtyard walkway after locking her audio drive and press files inside Pacific Monthly's local counsel safe downtown and filing a formal recusal on Arizona docket reporting so zero shield waiver can stick. I leave my own laptop shut across the laminated desk beside my stamped blue filing receipt and meet her at the open doorway plainly: \"Before you step over the threshold, keep your press bag outside this room and do not share a syllable of Arthur Glick's private legal memo. Tell me only what hit the public Arizona docket at four-fifteen, because Bradford Keene ambushed me outside the courthouse at two-twenty waving a notarized Saturday morning declaration from Tarek claiming I coerced his Wednesday recall. I am down to nineteen hundred ten dollars after three Phoenix refunds, and I need to know straight whether Claire is pulling section four tomorrow night.\"",
      "clean_script": "INT. PHOENIX MOTEL ROOM - DUSK\n\nLow orange desert light leaks through crooked vinyl blinds onto a worn quilted bedspread and a single blue court filing receipt on the laminate desk. HANNAH stands just inside the doorway wearing a light denim jacket over a soft grey tank, hands completely empty, zero press tote or recorder anywhere near her.\n\nROMAN\nBefore you step over the threshold, keep your press bag outside this room and do not share a syllable of Arthur Glick's private legal memo. Tell me only what hit the public Arizona docket at four-fifteen, because Bradford Keene ambushed me outside the courthouse at two-twenty waving a notarized Saturday morning declaration from Tarek claiming I coerced his Wednesday recall. I am down to nineteen hundred ten dollars after three Phoenix refunds, and I need to know straight whether Claire is pulling section four tomorrow night.\n\nHannah closes the motel door half an inch shy of latching, showing both open palms with dry, exhausted steadiness.\n\nHANNAH\nRelax, Halek. My audio drive is locked in local First Amendment counsel's downtown safe, I booked my own room four miles east near Old Town, and I already filed formal recusal from any Arizona court coverage so Keene cannot touch our shield statute. Only public fact I am giving you is this: Keene served Tarek's Saturday declaration at four-fifteen, and unless verified primary proof breaks it before tomorrow at six p.m. Arizona time, Manhattan's carrier forces Claire to cut section four cleanly.\n\nShe walks two steps toward the laminated desk, glancing down at Roman's empty left hand resting beside his blue filing copy.\n\nHANNAH\nAnd Samira Patel just got assigned to cover tomorrow's Maricopa hearing if Keene forces one. Look at your left hand, Roman. The hammered silver ring has been sitting in a Vegas trash tray for four days, you just refunded nine hundred dollars out of your last twenty-eight hundred so nine strangers in Scottsdale could choose freely, and Tarek still looks like he sold out for twenty-five hundred cash. Tell me honestly: do you actually believe daylight beats a twenty-five-hundred-dollar buyout?\n\nBefore Roman can answer, his phone vibrates sharp and loud against the laminate beside the blue court receipt. Both look down at the lit screen: a direct SMS from TAREK HADDAD.\n\nHANNAH\nRead it out loud, Roman. Do not touch my phone, do not ask me for notes, just read what your old partner sent from Las Vegas.\n\nThe screen glows crisp in the darkening motel room: TAREK HADDAD: 'Did not touch his four grand. Read paragraph three on page two beside the notary stamp. Sunset Grill patio, Scottsdale, 10 AM Sunday. Come alone or I walk.'\n\nHANNAH\nSunset Grill at ten tomorrow morning. And Keene only waved page one in your face outside the courthouse. Leave that right there on the desk until morning, Halek. Tonight I am completely off the clock until my cab comes at midnight."
    },
    {
      "beat_id": 48,
      "timestamp": "2026-10-31T21:30:00Z",
      "scene_title": "No Neon Past the Blinds",
      "player_input": "Time-skip three hours and forty-five minutes to Saturday 9:30 PM inside the quiet Camelback motel room after we clear paper takeout containers into the corner bin and turn both phones face-down across the desk, leaving every Scottsdale lawyer and Manhattan clock outside until morning. Only a single low amber nightstand lamp lights the room as desert night air cools outside the half-open blinds. Hannah stands near the foot of the bed slipping off her denim jacket, watching me with that quiet, unhurried steadiness that has nothing left to test. I step within arm's reach without rushing or putting on a single ounce of performance and speak softly: \"No penthouse view, no bottle minimums, and two hours before your cab pulls up for Old Town, Hannah. Five years on the Strip I thought winning meant keeping everyone in the room half a step off balance so nobody ever saw what I actually wanted. Sitting here with nineteen hundred dollars left and tomorrow wide open, I do not want a single routine or an ounce of armor between us. Come here.\"",
      "clean_script": "INT. PHOENIX MOTEL ROOM - NIGHT\n\nOne low amber nightstand lamp warms the stark motel walls. Both phones rest face-down across the laminate desk. HANNAH slips her denim jacket neatly over the wooden chair, standing in her soft grey cotton tank as desert cool filters through the cracked window.\n\nROMAN\nNo penthouse view, no bottle minimums, and two hours before your cab pulls up for Old Town, Hannah. Five years on the Strip I thought winning meant keeping everyone in the room half a step off balance so nobody ever saw what I actually wanted. Sitting here with nineteen hundred dollars left and tomorrow wide open, I do not want a single routine or an ounce of armor between us. Come here.\n\nHannah steps smoothly into his reach, resting both warm palms flat over his ribs where his dark cotton shirt hangs open at the collar.\n\nHANNAH\nGood. Because Vegas sold you noise and called it winning, Roman. Look around this ugly beige room. Nobody is scoring us, nobody is selling a table, and for two whole hours neither of us owes Manhattan or Scottsdale a single word.\n\nHer palms slide up over his collarbones to cup the sides of his neck, thumbs tracing slow, warm circles beneath his ear as she leans in. Her lips meet his softly first, unhurried and deeply warm, parting as a quiet exhale mingles between them.\n\nHANNAH\nSlow down right there. Let me actually feel tonight instead of racing straight into ten o'clock tomorrow.\n\nRoman's hands settle warmly along her waist, fingers caressing slowly up the curve of her spine beneath the soft cotton hem as she eases closer against his chest. Her head tilts back gently while his mouth leaves her lips to trace unhurried warmth down the line of her throat to the soft hollow above her collarbone, her fingers sliding smoothly into his hair.\n\nHANNAH\nRight there. Feel how quiet your hands are when you aren't trying to steer a room? That is the man I stayed in Nevada for, and the only man I came down to Phoenix to stand beside.\n\nShe eases her mouth back against his in a deeper, lingering kiss, warm skin pressed close beneath the amber glow as she draws him gently back onto the quilted bedspread. Her free hand reaches once across the nightstand and clicks the brass lamp switch dark.\n\nHANNAH\nLeave tomorrow on the desk, Roman. Tonight is ours.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 49,
      "timestamp": "2026-11-01T10:05:00Z",
      "scene_title": "The Notary Stamp and the Prime Rib",
      "player_input": "Fade in twelve hours and thirty-five minutes later at Sunday 10:05 AM on the sun-bleached back patio of Sunset Grill in Scottsdale. Tarek sits alone at a corner metal table wearing dark sunglasses over a faded hoodie, untouched diner mug steaming beside a folded manila envelope. I pull out the steel chair opposite him with zero swagger, keep both hands visible on the tabletop, and speak straight: \"I came alone, Tarek, no lawyer and no recorder. Bradford Keene waved page one of your Saturday declaration in my face outside the courthouse yesterday, bragging that your twenty-five-hundred-dollar Clark County fine cleared at four-forty-eight Friday afternoon. You texted me you never touched his four grand and told me to read paragraph three on page two beside the notary stamp. Lay it on the steel, and tell me straight why you drove five hours from Vegas to hand it to me.\"",
      "clean_script": "FADE IN:\n\nEXT. SCOTTSDALE SUNSET GRILL PATIO - MORNING\n\nBright desert sun bleaches concrete planters and green patio umbrellas. TAREK sits gaunt behind dark sunglasses beside a cold black coffee and a thin manila envelope. Roman takes the opposite metal chair cleanly, hands flat on the perforated steel.\n\nROMAN\nI came alone, Tarek, no lawyer and no recorder. Bradford Keene waved page one of your Saturday declaration in my face outside the courthouse yesterday, bragging that your twenty-five-hundred-dollar Clark County fine cleared at four-forty-eight Friday afternoon. You texted me you never touched his four grand and told me to read paragraph three on page two beside the notary stamp. Lay it on the steel, and tell me straight why you drove five hours from Vegas to hand it to me.\n\nTarek slides a crisp two-page notarized copy plus a small zip bag across the steel tabletop, corners of his mouth twisting into a dry, unsentimental smirk.\n\nTAREK\nDo not start getting misty-eyed, Halek, I did not find Jesus on Highway Ninety-Three. Dante Morales threw me under the Mirage terrace table Monday morning while smiling at Valeria. When his sleek little Lexus runner walked across my motel lot Friday afternoon waving twenty-five hundred cash for Judge Castellano's clerk, I knew Dante was going to stiff me on the extra four grand the second Monday print lock passed.\n\nHe taps one nicotine-stained fingernail squarely onto paragraph three on page two, right above the raised Nevada notary seal.\n\nTAREK\nKeene emailed a sloppy Word doc to Dante's runner and never checked page two after I printed it at Kinko's. Read paragraph three out loud: 'This supplemental statement is executed following Mr. Dante Morales's cash courier delivering two thousand five hundred dollars to satisfy my Clark County court sanction on October thirtieth in exchange for withdrawing my October twenty-eighth recall.' Then I walked straight into a strip-mall notary and had it stamped under oath.\n\nTarek nudges the small zip bag two inches closer, revealing a pink cash-courier receipt and a cracked prepaid SIM card.\n\nTAREK\nInside the bag: my photographed cash-courier receipt from room one-eighteen and the prepaid SIM Dante used to text Devon Reyes that five-hundred-dollar Zelle code. Keene just emailed his own client's felony witness-tampering confession straight to Pacific Monthly's lawyers in Manhattan!\n\nTarek pushes back his steel chair and stands slowly, slipping his keys out of his faded hoodie pocket.\n\nTAREK\nNine days ago on that blackjack terrace I bet you prime rib at Carbone you couldn't fly without instruments, Roman. Look at you: down to nineteen hundred bucks in a desert motel, still preaching straight lines. Terrible business model, partner. I still don't buy your religion. I just hate watching Dante Morales walk away laughing. Bury him before six o'clock and lose my number.\n\nTarek drops three crumpled dollar bills beside his untouched coffee cup and walks out through the sunlit patio gate without looking back once."
    },
    {
      "beat_id": 50,
      "timestamp": "2026-11-01T13:30:00Z",
      "scene_title": "Twelve Chairs, Nine Men, Zero Tricks",
      "player_input": "Time-skip three hours and twenty-five minutes to Sunday 1:30 PM inside Ray Mendoza's sun-filled Scottsdale roastery studio, ninety minutes into our unscripted workshop with all nine men seated in a loose circle around plain wooden tables. Aerospace technician Paul just caught himself rehearsing a memorized opener mid-sentence and stopped laughing at his own nerves. Before taking our ten-minute coffee break, I answer Paul cleanly without a single Strip slogan, then step to the cedar side door where Marcus holds out my buzzing phone with Valeria's 702 number while Ray holds a crisp white courier envelope slipped under the studio glass: \"Notice what happened right there, Paul? Seven days ago a guy named Dennis froze at a Vegas bar because he tried delivering a canned story about a jealous girlfriend instead of listening to the person across from him. The second you dropped your rehearsed second sentence and laughed at yourself, every guy in this room leaned in because you were actually here. Take ten minutes for coffee.\" Then I step outside the cedar door, tap Valeria's line onto speaker beside Marcus and Ray, and ask straight: \"Tell me Nadia Osei posted the public docket number, Valeria.\"",
      "clean_script": "INT. SCOTTSDALE ROASTERY STUDIO - AFTERNOON\n\nAfternoon desert light warms nine folding chairs arranged in an open circle. PAUL (32) grins in relaxed relief beside eight attentive Phoenix attendees pouring fresh coffee. Near the cedar side door, MARCUS hands Roman his buzzing phone while RAY MENDOZA holds a stiff white courier envelope stamped KEENE LAW GROUP.\n\nROMAN\nNotice what happened right there, Paul? Seven days ago a guy named Dennis froze at a Vegas bar because he tried delivering a canned story about a jealous girlfriend instead of listening to the person across from him. The second you dropped your rehearsed second sentence and laughed at yourself, every guy in this room leaned in because you were actually here. Take ten minutes for coffee.\n\nPaul gives Roman an easy nod as the nine men break into lively, unhurried conversation around the espresso bar. Outside the cedar side door, Roman clicks the phone onto speaker.\n\nROMAN\nTell me Nadia Osei posted the public docket number, Valeria.\n\nVALERIA (V.O.)\nPublic Nevada Gaming Control Enforcement inquiry number N-G-C-twenty-six-four-zero-nine-two, naming Apex Hospitality Scottsdale LLC strictly on outside commercial surveillance tampering. Zero mention of my casino floor, zero mention of any VIP host, and Nadia already uploaded the public notice to the state portal twenty minutes ago. Email that case number to your Manhattan lawyer and never call my direct line again, Roman.\n\nValeria's line clicks clean and final. Ray Mendoza hands Roman the stiff white courier envelope alongside a crisp green deposit check.\n\nRAY MENDOZA\nFirst, the good paper: all nine of those men just put their names down on Marcus's sheet for next month's follow-up Saturday. Your twelve-hundred-dollar deposit is cleared back to your account plus your net workshop split, which puts honest working money in your pocket without a single Strip trick.\n\nMarcus taps the crisp white law-firm envelope in Roman's other hand, lowering his voice.\n\nMARCUS\nAnd the courier who dropped that five minutes ago said Bradford Keene, Dante Morales, and Victor Delgado are holding an emergency pre-lock settlement conference at five p.m. inside Old Town Civic Plaza Suite four-ten with Pacific Monthly's local counsel on video. Finish our last two hours here, Roman, then go take those three pieces of daylight paper straight through their glass door."
    },
    {
      "beat_id": 51,
      "timestamp": "2026-11-01T17:10:00Z",
      "scene_title": "Old Town Daylight",
      "player_input": "Time-skip three hours and forty minutes to Sunday 5:10 PM, fifty minutes before Pacific Monthly's six p.m. Arizona insurer cutoff. I walk alone into the sunset-lit glass conference room of Old Town Civic Plaza Suite 410 wearing my plain charcoal suit with no tie and bare hands—no silver ring, zero glances toward Hannah seated strictly behind Pacific Monthly's press table with her legal recorder on the wood, while Claire Bennett and Arthur Glick look on from the wide Manhattan video screen. I stop opposite Dante Morales, Victor Delgado, and Bradford Keene and set three crisp public-record documents straight down the center of the glass table without raising my voice: \"Fifty minutes to Manhattan's cutoff, Mr. Keene, so let us skip the theater and read strictly public records. Item one: page two of your own client's Saturday Tarek Haddad declaration, paragraph three, where Mr. Haddad swore before a Nevada notary that Mr. Morales's courier delivered two thousand five hundred dollars cash on Friday to buy his recantation—clipped beside the pink courier receipt and the prepaid SIM used to bribe a Strip clerk. Item two: Nevada Gaming Control public inquiry N-G-C-twenty-six-four-zero-nine-two posted this afternoon naming Apex Hospitality Scottsdale LLC for surveillance tampering, with zero casino floor attribution. Item three: Ray Mendoza's unstripped SMTP header tying Victor Delgado's Brickell proxy directly to Friday's Scottsdale venue smear. Mr. Glick, you have your independent sworn proof without touching a syllable of Hannah's raw audio. Mr. Keene, read paragraph three to your client before he answers another word.\"",
      "clean_script": "INT. OLD TOWN SCOTTSDALE CONFERENCE ROOM - SUNSET\n\nLow orange sun floods glass walls overlooking Old Town palms. On one side sit DANTE MORALES (34), VICTOR DELGADO, and BRADFORD KEENE. Across the glass sits HANNAH behind a separate press table, recorder steady, zero personal glance toward Roman. On the wall screen, CLAIRE BENNETT and ARTHUR GLICK lean sharply forward from Manhattan. Roman sets three clipped packets squarely down the center glass.\n\nROMAN\nFifty minutes to Manhattan's cutoff, Mr. Keene, so let us skip the theater and read strictly public records. Item one: page two of your own client's Saturday Tarek Haddad declaration, paragraph three, where Mr. Haddad swore before a Nevada notary that Mr. Morales's courier delivered two thousand five hundred dollars cash on Friday to buy his recantation, clipped beside the pink courier receipt and the prepaid SIM used to bribe a Strip clerk. Item two: Nevada Gaming Control public inquiry N-G-C-twenty-six-four-zero-nine-two posted this afternoon naming Apex Hospitality Scottsdale LLC for surveillance tampering, with zero casino floor attribution. Item three: Ray Mendoza's unstripped SMTP header tying Victor Delgado's Brickell proxy directly to Friday's Scottsdale venue smear. Mr. Glick, you have your independent sworn proof without touching a syllable of Hannah's raw audio. Mr. Keene, read paragraph three to your client before he answers another word.\n\nBradford Keene snatches page two off the glass, scans three lines above the embossed notary seal, and drains chalk-white across his temples.\n\nBRADFORD KEENE\nDante! You told me Haddad signed my exact Friday draft! You sent a cash runner to pay a witness's court fine and NEVER READ PAGE TWO BEFORE MY OFFICE TRANSMITTED IT TO NEW YORK?!\n\nDante jerks upright in his leather chair, snapping furiously across the glass straight at Victor Delgado.\n\nDANTE\nThat slimy Vegas rat doctored the sheet at Kinko's! And you, Delgado, you promised your Miami proxy was untraceable when you hit Roman's coffee shop! Why is a Brickell IP sitting on the same table as my Scottsdale LLC?!\n\nDelgado shoves his chair back two feet from Dante, snatching his leather portfolio off the glass with glacial self-preservation.\n\nDELGADO\nDo not drag Biscayne Apex into your Clark County witness-tampering felony, Morales! I never paid a Vegas clerk five hundred dollars and I never sent a Lexus runner to Tarek Haddad's motel!\n\nFrom the Manhattan wall screen, Arthur Glick flips his own printed copy of page two, letting a thin, lethal smile cross his face as Claire watches silently beside him.\n\nARTHUR GLICK (V.O.)\nFascinating afternoon, Mr. Keene. Your office transmitted a notarized admission of cash witness tampering directly into my inbox yesterday at four-fifteen, Nevada Gaming Enforcement just posted public docket N-G-C-twenty-six-four-zero-nine-two confirming outside bribery, and your client's co-venturer just disavowed him on a recorded bridge. You have thirty-eight minutes before my six p.m. Arizona cutoff to withdraw your defamation notice and Rule Forty-Five subpoena with prejudice, or I file our Arizona anti-SLAPP sanctions motion and forward your page-two transmission to the Clark County District Attorney myself."
    },
    {
      "beat_id": 52,
      "timestamp": "2026-11-01T17:48:00Z",
      "scene_title": "Twelve Minutes to Print Lock",
      "player_input": "Thirty-eight minutes later at Sunday 5:48 PM, twelve minutes before Manhattan's six p.m. Arizona cutoff, Bradford Keene finishes countersigning the formal withdrawal with prejudice of both the defamation claim and the Maricopa Rule 45 subpoena while Dante Morales storms silently out the glass doorway into the fading desert sunset. Victor Delgado pauses half a beat by the door frame, clearly winding up one final parting shot, while Claire Bennett stays on the Manhattan screen beside Arthur Glick waiting for the signed PDF scan to hit her inbox. I do not gloat at Delgado or step across the press-table line toward Hannah yet. I pick up my stamped Clark County folder calmly and address both the departing broker and Manhattan cleanly: \"Signed withdrawal is on the wire, Mr. Glick. Dennis stays sealed inside your escrow vault forever, Valeria's casino never touches print, and every word of section four locks clean for six a.m. tomorrow. Keep my verbatim March sixteenth Rio quote right where it sits in section three, Claire, I am not asking for an inch of mercy when December hits the web at midnight. Now go ahead, Delgado: say whatever parting line you saved for the doorway, then catch your flight back to Miami.\"",
      "clean_script": "INT. OLD TOWN SCOTTSDALE CONFERENCE ROOM - TWILIGHT\n\nDeep desert twilight turns the glass conference walls violet. BRADFORD KEENE snaps his briefcase shut over the signed withdrawal with prejudice and follows DANTE MORALES swiftly down the outer corridor, where Dante stares rigid at an urgent Nevada Gaming Enforcement email lighting his phone. VICTOR DELGADO pauses one beat at the glass doorway. On the Manhattan screen, ARTHUR GLICK gives a crisp nod beside CLAIRE BENNETT as HANNAH clicks her table recorder off.\n\nROMAN\nSigned withdrawal is on the wire, Mr. Glick. Dennis stays sealed inside your escrow vault forever, Valeria's casino never touches print, and every word of section four locks clean for six a.m. tomorrow. Keep my verbatim March sixteenth Rio quote right where it sits in section three, Claire, I am not asking for an inch of mercy when December hits the web at midnight. Now go ahead, Delgado: say whatever parting line you saved for the doorway, then catch your flight back to Miami.\n\nDelgado lifts one cool hand onto the chrome door push-bar, letting a thin, poisonous smile linger across the twilight room.\n\nDELGADO\nEnjoy your victory lap, Halek. At midnight Pacific Monthly drops 'The Loneliness Invoice' online to two million readers. Let's see how saintly those nine Phoenix coffee-shop men and every woman you ever meet feel tomorrow morning once they read your own sixteen-second Rio voice memo in bold pull-quote type. Good luck living inside daylight.\n\nThe glass door clicks shut behind Delgado. Arthur Glick taps his pen once on the Manhattan desk, satisfied, and steps off camera, leaving Claire Bennett alone on the bright screen.\n\nCLAIRE (V.O.)\nWithdrawal verified, all four sections of 'The Loneliness Invoice' are locked for Monday six a.m. print and midnight digital release. Dennis remains permanently protected under first-name escrow, and your March sixteenth quote runs verbatim in section three, Roman.\n\nClaire shifts her gaze squarely onto Hannah behind the press table, icy reserve cracking into rare, unmistakable institutional respect.\n\nCLAIRE (V.O.)\nAnd Ms. Cole. You disclosed honestly Monday, accepted six-month probation without bargaining, locked your audio with local counsel, and walked through an Arizona subpoena without giving a single inch of privilege away. Because of that, I am lifting your probation effective Monday morning and offering you a permanent lead investigative desk in Manhattan starting January second. Take tonight to think, Hannah. Call me before noon tomorrow.\n\nThe Manhattan screen blinks dark. Silence settles across the violet-lit conference room. Across ten feet of polished glass, Hannah looks slowly from the dark monitor straight into Roman's eyes, Phoenix's nine folding chairs on his side, Manhattan's lead desk on hers, and midnight's December cover drop six hours away.\n\nHANNAH\nWell, Halek. We beat two sharks in Scottsdale without touching the silver ring, midnight hits in six hours, and Claire just put New York City on the table. Walk outside with me and tell me what daylight actually looks like tomorrow morning."
    }
  ]
}
```
