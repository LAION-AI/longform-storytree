# Subagent Rollout Handoff Pack — Chunk 05

- **Scenario:** `vegas_seduction_subculture` — *The Velvet Routine*
- **Beat Window:** Beat `41` → Beat `52` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-10-30T07:15:00Z` (Friday, Oct 30, 2026 — 07:15 AM UTC)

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
  "scenario_id": "vegas_seduction_subculture",
  "next_beat_id": 41,
  "current_clock_iso": "2026-10-30T07:15:00Z",
  "current_day_label": "Friday, Oct 30, 2026 — 07:15 AM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_status_mirror",
      "name": "The Unscripted Honesty Penalty",
      "status": "active",
      "targets": [
        "npc_tarek",
        "npc_dennis"
      ],
      "alert": "TIMER_TICKING (0.0h / 18.0h)",
      "condition": "Whenever Roman abandons scripted routines in favor of genuine vulnerability or tells a student to drop manipulative framing, Tarek privately frames it to paying clients as 'Roman losing his edge' to poach the bootcamp brand within 48 hours.",
      "exceptions": [
        "Only escalates when Tarek witnesses or hears concrete reports from students"
      ],
      "hard_invariants": [
        "Tarek genuinely believes transactional game is the only honest currency in Vegas"
      ],
      "intensity_driver": "act_three_scottsdale_test_fighting_back_in_daylight_without_old_velvet_playbook",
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
      "alert": "TIMER_DUE (63.08h >= 8.0h)",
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
      "alert": "TIMER_DUE (117.12h >= 6.0h)",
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
      "intensity_driver": "dennis_refuses_secret_hush_buyout_and_asserts_full_adult_agency",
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
      "intensity_driver": "dante_scottsdale_defamation_claim_tests_pacific_monthly_print_lock",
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
        "location": "noe_valley_apartment",
        "emotional": "unguarded_stripped_honesty -> quiet_unperformed_presence",
        "reputation_score": "top_coach",
        "knowledge_gained": "victor_delgado_biscayne_apex_media_meets_dante_130pm_and_pi_called_rafael_moura",
        "clothing_appearance": "charcoal_suit_no_tie_court_folder_in_hand"
      }
    },
    "npc_hannah": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "noe_valley_apartment",
        "age": 29,
        "role": "investigative_journalist_poker_writer",
        "emotional": "warm_unguarded_closeness -> deeply_grounded_mutual_intimacy",
        "cover_story": "writing_strip_nightlife_piece",
        "social_relational": "chooses_authentic_unperformed_closeness_in_san_francisco",
        "cognitive_beliefs": "verifies_roman_left_his_own_worst_rio_receipts_unredacted",
        "knowledge_gained": "roman_had_unlogged_march_16_rio_voice_memo_mocking_lonely_engineers"
      }
    },
    "npc_tarek": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "clark_county_courthouse_steps",
        "age": 31,
        "role": "co_instructor_rival",
        "emotional": "bitter_self_preserving_surrender -> hollowed_exhausted_defeat",
        "social_relational": "files_sworn_recall_affidavit_exposing_dante_transfer",
        "cognitive_beliefs": "suspects_roman_knows_something_about_alumni_list",
        "knowledge_gained": "claire_bennett_holds_march_14_signed_voucher_and_knows_apex_hospitality_zelle"
      }
    },
    "npc_dennis": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "san_jose_apartment",
        "age": 27,
        "role": "lonely_engineer_student",
        "emotional": "alarmed_betrayed_anger -> fierce_clear_eyed_agency",
        "psychological_defense": "script_confidence_cracked",
        "cognitive_beliefs": "realizes_hannah_saw_his_real_coffee_shop_growth",
        "social_relational": "steps_up_as_equal_adult_strategist_guiding_roman",
        "knowledge_gained": "delgado_scraped_his_full_name_and_san_jose_employer_for_9am_blast"
      }
    },
    "npc_valeria": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mirage_compliance_lobby",
        "age": 26,
        "role": "vip_host_former_rival_coach_ally",
        "emotional": "cool_unsentimental_closure -> furious_cornered_sharpness",
        "social_relational": "accepts_roman_sworn_docket_to_clear_suspension_while_maintaining_hard_wall",
        "knowledge_gained": "anonymous_gaming_complaint_cited_anx_elv_04_causing_72h_suspension",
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
        "cohesion": "old_velvet_model_ended -> small_honest_core_formed",
        "alert_level": "retaliatory_scottsdale_off_strip_attack_live",
        "resources": "phoenix_12_person_workshop_deposit_frozen_by_delgado_venue_smear"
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
        "emotional": "breezy_arrogance -> cold_self_preserving_betrayal",
        "social_relational": "cuts_tarek_loose_publicly_to_shield_scottsdale_shell"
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
        "location": "clark_county_courthouse_steps",
        "emotional": "predatory_corporate_poise -> furious_vindictive_vendetta"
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
        "spatial_location": "pacific_monthly_legal_and_nevada_agent_inbox",
        "functional_or_digital_state": "dante_retaliatory_scottsdale_defamation_suit_targeting_roman_and_pacific_monthly"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_hannah": {
      "knows": [
        "December advance galleys protect Dennis and Valeria completely while printing Roman's March 16 Rio quote verbatim",
        "Dante Morales filed a pre-publication Scottsdale defamation claim at 6:45 AM targeting section four",
        "Delgado's Miami network froze Marcus's Phoenix workshop deposit overnight"
      ],
      "falsely_believes": [
        "Pacific Monthly's libel counsel might hesitate unless primary Nevada Gaming Enforcement corroboration arrives before Monday"
      ],
      "hides": [
        "Fierce quiet excitement realizing she and Roman now face Scottsdale side by side as equals with zero secrets left between them"
      ],
      "must_not_know": [
        "What specific evidence Nevada Gaming Enforcement already pulled from Devon Reyes's Zelle bank trail"
      ],
      "nested_tom": [
        "Hannah believes Roman knows they cannot let Dante intimidate Claire's insurers without losing everything they paid for this week."
      ]
    },
    "npc_tarek": {
      "knows": [
        "His notarized recall affidavit stopped the DA perjury referral",
        "He owes $2,500 in court sanctions by Friday"
      ],
      "falsely_believes": [
        "Roman is throwing away his own livelihood over misplaced guilt"
      ],
      "hides": [
        "Quiet realization that he is done in Las Vegas for a long time"
      ],
      "must_not_know": [
        "About Hannah's Noe Valley address or Samira Patel's 11:00 AM call"
      ],
      "nested_tom": [
        "Tarek believes Dante will burn him if they ever cross paths again."
      ]
    },
    "npc_dennis": {
      "knows": [
        "AWS permanently terminated biscayneapex.io's mail relay",
        "Maya said yes to Saturday's vintage hi-fi swap meet in San Jose"
      ],
      "falsely_believes": [
        "Roman is safely starting his small Phoenix workshop next month without interference"
      ],
      "hides": [
        "Quiet pride at emailing Hannah the truth about what Roman sacrificed Tuesday night"
      ],
      "must_not_know": [
        "About Roman's March 16 Rio quote printing in December"
      ],
      "nested_tom": [
        "Dennis believes Hannah and Roman have finally earned some peace."
      ]
    },
    "npc_valeria": {
      "knows": [
        "Nadia Osei lifted her suspension and opened a Nevada Gaming Enforcement file on Dante's Scottsdale LLC"
      ],
      "falsely_believes": [
        "She will never cross paths with Roman or Dante's mess again"
      ],
      "hides": [
        "Quiet professional satisfaction at surviving the audit spotless"
      ],
      "must_not_know": [
        "About Rafael Moura's wire or Dante's impending Scottsdale defamation stunt"
      ],
      "nested_tom": [
        "Valeria believes Roman will leave Las Vegas quietly tonight."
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
        "Dante Morales's Scottsdale attorney served a pre-publication defamation demand at 6:45 AM",
        "General counsel meets at 9:00 AM Eastern"
      ],
      "falsely_believes": [
        "Roman might refuse to sign an Arizona anti-SLAPP declaration after seeing his harsh section-three Rio quote"
      ],
      "hides": [
        "Cold determination not to let a Vegas promoter bully Pacific Monthly out of a verified story"
      ],
      "must_not_know": [
        "That Roman is sitting right beside Hannah in Noe Valley reading the galley proofs over coffee"
      ],
      "nested_tom": [
        "Claire believes Dante thinks magazine insurers always fold forty-eight hours before print lock."
      ]
    },
    "npc_dante": {
      "knows": [
        "His Scottsdale defamation notice hit Manhattan legal at 6:45 AM",
        "Delgado's contact froze Roman's Phoenix workshop venue overnight"
      ],
      "falsely_believes": [
        "Roman is broke, humiliated by section three, and too isolated to fight an Arizona lawsuit"
      ],
      "hides": [
        "Growing panic over Nevada Gaming Enforcement's pending subpoena into Apex Hospitality Scottsdale"
      ],
      "must_not_know": [
        "That Tarek already handed Judge Castellano screenshots of Dante's $9,000 cash transfer and Brickell wire handle"
      ],
      "nested_tom": [
        "Dante believes Pacific Monthly will quietly trim section four by noon to keep their December print schedule clean."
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
        "An anonymous Scottsdale-routed tip cited ANX-ELV-04 at 10:15 AM",
        "Valeria terminated Devon Reyes Monday morning for unauthorized export"
      ],
      "falsely_believes": [
        "The tipster might be an aggrieved internal staffer rather than the outside briber"
      ],
      "hides": [
        "Suspicion that the exact serial code implies either a leak or an outside buyer retaliating"
      ],
      "must_not_know": [
        "About Hannah Cole's Pacific Monthly draft or Dennis"
      ],
      "nested_tom": [
        "Nadia believes Valeria is holding back who the outside guest was."
      ]
    },
    "npc_delgado": {
      "knows": [
        "Six alumni engineers triggered AWS Trust and Safety suspension plus Stripe hold",
        "Roman plans a small twelve-person Phoenix workshop (spotted in Marcus's alumni reply thread)"
      ],
      "falsely_believes": [
        "Poisoning Roman's Phoenix venue and letting Dante feed Samira will finish Roman off"
      ],
      "hides": [
        "Furious scramble to explain a $9,000 dead buy and Stripe reserve to his Brickell partners"
      ],
      "must_not_know": [
        "That Nevada Gaming Enforcement is already reviewing Dante's Scottsdale shell via Valeria's compliance desk"
      ],
      "nested_tom": [
        "Delgado believes Roman has no financial cushion left to survive a venue freeze in Phoenix."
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 35,
      "timestamp": "2026-10-27T18:20:00Z",
      "scene_title": "No Secret Rescues",
      "player_input": "Time-skip two hours and ten minutes to Tuesday 6:20 PM inside the stripped, echoing bootcamp penthouse with my packed duffel bag beside the front door and the brass keys ready for the building manager. Delgado's 5:00 PM wire cutoff just passed unanswered; instead of begging or trying to secretly manage Dennis like a fragile mark, I sit on an upturned moving box, open a video call straight to Dennis in San Jose, and forward him the exact screenshot of Delgado's validation-ping header before speaking plainly: \"Dennis, I am not calling to smooth this over or play hero behind your back. Dante sold Tarek's mirrored alumni CSV to a Miami broker named Victor Delgado, and Delgado's scraper matched your real full name and semiconductor employer for a nine a.m. Velvet reboot blast tomorrow. He offered to delete your row if I wired sixteen grand I do not have and filmed a fake Miami endorsement. I said no, and I am telling you straight instead of hiding it because you are a grown man who deserves the exact truth before morning.\"",
      "clean_script": "INT. EMPTY BOOTCAMP PENTHOUSE - DUSK\n\nDusk washes across stripped hardwood and taped cartons. The silver ring sits abandoned inside a plastic tray by the trash bag. Roman sits on an upturned moving box with his phone propped upright. On screen, DENNIS (27) sits at his cluttered San Jose desk beside a soldering iron and vintage receiver, expression hardening as he reads the forwarded screenshot.\n\nROMAN\nDennis, I am not calling to smooth this over or play hero behind your back. Dante sold Tarek's mirrored alumni CSV to a Miami broker named Victor Delgado, and Delgado's scraper matched your real full name and semiconductor employer for a nine a.m. Velvet reboot blast tomorrow. He offered to delete your row if I wired sixteen grand I do not have and filmed a fake Miami endorsement. I said no, and I am telling you straight instead of hiding it because you are a grown man who deserves the exact truth before morning.\n\nDennis leans into the webcam light, shock turning straight into real, hot anger.\n\nDENNIS\nYou told me Sunday morning this circus was closed, Roman! My real name and my San Jose work domain are sitting in a Miami spammer's queue for nine a.m. tomorrow?! I spent two nights feeling normal for the first time in three years, and now my manager might see a pickup blast?\n\nHe pushes back from his keyboard for two seconds, then drags the screenshot onto his second monitor and zooms into the raw mail header.\n\nDENNIS\nHold on. Look at the SMTP header inside that ping. Biscayne Apex isn't running private hardware. Delgado is blasting scraped lists through a rented Amazon SES relay tied straight to a Brickell Stripe checkout.\n\nDennis types briskly, anger sharpening into crisp engineering focus.\n\nDENNIS\nFirst, thank you for rejecting that sleazy Miami video to protect me. Trading a hundred and eighty-three other lonely guys to buy my quiet would have made me hate you.\n\nHe taps his screen, meeting the camera with calm, unexpected authority.\n\nDENNIS\nSecond, destroy his list value before nine a.m. Send an official Nevada data-breach notice from Velvet's domain tonight to all one hundred eighty-four alumni. Name Biscayne Apex Media, admit your partner stole the file, and attach the Amazon SES abuse link I am sending you now. Four engineers flag that relay before eight-thirty, Amazon freezes Delgado's mailer dead, and nobody opens his email.\n\nDennis eyes the stark empty room behind Roman.\n\nDENNIS\nAdmitting a breach to every man who ever paid you hurts like hell, doesn't it? Send it anyway, Roman. That is what taking the hit in daylight looks like."
    },
    {
      "beat_id": 36,
      "timestamp": "2026-10-28T08:15:00Z",
      "scene_title": "Burning the List in Daylight",
      "player_input": "Time-skip thirteen hours and fifty-five minutes to Wednesday 8:15 AM on the bright concrete steps outside Clark County District Court after turning in the penthouse keys last night and sending my signed Nevada data-breach warning to all one hundred eighty-four Velvet alumni at 10:30 PM. Victor Delgado marches straight up the steps in wrinkled travel linen, furious phone clutched tight, while Tarek lingers twenty feet away holding a notarized recall affidavit beside a weary court-appointed consult. I stop calmly on the stone landing with my single duffel slung over one shoulder and meet Delgado's glare without backing up an inch: \"Forty-five minutes to nine a.m., Delgado, and I am guessing Amazon Trust and Safety just froze your Brickell relay after six Silicon Valley engineers filed verified theft headers before breakfast. Your nine-thousand-dollar list is worth zero cents now because every man on it already read my name admitting the breach. And Tarek, walk up here and hand that notarized affidavit to the clerk before nine. Sign over Dante's transfer receipt cleanly so Judge Castellano drops your DA referral, and both of you get off my steps.\"",
      "clean_script": "EXT. CLARK COUNTY COURTHOUSE STEPS - MORNING\n\nCrisp morning sun cuts down pale stone steps. Roman stands with a single worn duffel bag over his shoulder, no suit tie, no penthouse keys left in his pocket. VICTOR DELGADO strides hard up the concrete, linen sleeves rolled messy above his wrists, phone buzzing nonstop in his fist. Twenty feet down the rail, TAREK stands pale and dark-eyed holding a folded notarized affidavit.\n\nROMAN\nForty-five minutes to nine a.m., Delgado, and I am guessing Amazon Trust and Safety just froze your Brickell relay after six Silicon Valley engineers filed verified theft headers before breakfast. Your nine-thousand-dollar list is worth zero cents now because every man on it already read my name admitting the breach. And Tarek, walk up here and hand that notarized affidavit to the clerk before nine. Sign over Dante's transfer receipt cleanly so Judge Castellano drops your DA referral, and both of you get off my steps.\n\nDelgado halts two steps below Roman, polished Brickell charm stripped entirely into raw, clipped fury.\n\nDELGADO\nYou actually torched your own entire client base in public just to freeze my SES gateway?! Six Stripe chargeback flags hit my Brickell merchant account at seven-forty! You cost me nine grand in cash plus a thirty-day payment hold, Halek!\n\nDelgado jabs one sharp finger at Roman's chest without crossing the final two steps, voice dropping cold and mean.\n\nDELGADO\nThink you walked out clean because nobody in San Jose got an email? Watch what happens when you try booking a twelve-person room in Phoenix or anywhere west of Denver. My syndicate feeds every venue promoter from Scottsdale to Miami, and Dante Morales is sitting down with your Manhattan magazine's metro desk this morning to make sure Rio stays glued to your forehead.\n\nDelgado wheels around down the stone steps toward a waiting black sedan, barking furiously into his phone. Tarek walks slowly up the concrete until he stops four feet from Roman, eyes hollowed out by sleeplessness.\n\nTAREK\nHere. Notarized recall certificate, plus screenshots of Dante's cash receipt and the Brickell wire handle. Clerk stamped my copy five minutes ago. Judge Castellano's assistant said the DA referral stays pulled as long as I pay my twenty-five-hundred-dollar fine by Friday.\n\nTarek looks down at his scuffed loafers, then briefly up at Roman's single duffel bag, the old Strip bravado completely drained out of him.\n\nTAREK\nYou blew up your own name in front of a hundred and eighty-four paying clients to protect one guy in San Jose. I still think you're an idiot, Halek. Nobody in this town gives away eighteen grand and a three-year list for free.\n\nTarek turns quietly down the sidewalk toward the bus stop without another word. Roman's phone chimes once: SAMIRA PATEL - PACIFIC MONTHLY VERIFICATION BRIDGE OPENS AT 11:00 AM."
    },
    {
      "beat_id": 37,
      "timestamp": "2026-10-28T15:30:00Z",
      "scene_title": "Paid Without a Gag",
      "player_input": "Time-skip seven hours and fifteen minutes to Wednesday 3:30 PM on a shaded concrete bench outside a downtown Las Vegas bank branch after ninety unedited minutes on speaker with Samira Patel and wiring $6,500 straight from my personal checking account to Rafael Moura with zero non-disclosure clause, leaving just under $3,200 in my name. My phone lights up with a final voice memo from Valeria beside an incoming call from Claire Bennett in Manhattan. I tap Valeria's brief message first to hear the compliance verdict, then answer Claire's line calmly with the bank wire receipt folded beside my knee: \"Bank confirmation number is in your inbox, Claire, along with Rafael Moura's signed zero-NDA acknowledgment. Samira got ninety unedited minutes with nothing cut and nothing blamed on anybody else. I am not asking you to soften a syllable of March sixteenth when December prints. Just tell me straight whether Hannah's co-byline and Dennis's first-name escrow are reinstated.\"",
      "clean_script": "EXT. DOWNTOWN LAS VEGAS BANK COURTYARD - AFTERNOON\n\nSharp desert glare softens under concrete plaza shade. Roman sits alone beside his canvas duffel, bank wire receipt folded neatly over one knee. He taps VALERIA (V.O.) first; her voice cuts crisp and dry across the courtyard.\n\nVALERIA (V.O.)\nNadia Osei closed my audit at two-forty, Halek. Your stamped Clark County docket proved outside bribery retaliation, my suspension is lifted, and Nevada Gaming Enforcement just opened a formal file on Dante Morales's Scottsdale LLC. Consider every ledger between us permanently closed. Stay off the Strip and stay smart.\n\nThe memo ends. Roman answers Manhattan immediately as CLAIRE BENNETT (V.O.) comes through crisp and unhurried.\n\nROMAN\nBank confirmation number is in your inbox, Claire, along with Rafael Moura's signed zero-NDA acknowledgment. Samira got ninety unedited minutes with nothing cut and nothing blamed on anybody else. I am not asking you to soften a syllable of March sixteenth when December prints. Just tell me straight whether Hannah's co-byline and Dennis's first-name escrow are reinstated.\n\nA crisp rustle of printed pages travels down the New York line.\n\nCLAIRE (V.O.)\nDavid Alvarez verified your wire directly with Rafael Moura twenty minutes ago, Mr. Halek, and Samira just walked out of my office with ninety minutes of tape. For the record, Samira went in expecting a smooth Vegas hustle and came out surprised you didn't duck a single question.\n\nClaire's tone stays unsentimental, sharp as glass.\n\nCLAIRE (V.O.)\nTherefore, effective three-thirty Eastern, Hannah's co-byline suspension is lifted under her existing six-month probation, and Dennis's first-name-only escrow remains permanently sealed inside our legal vault. You also ought to know Dante Morales cold-called Samira's desk at ten a.m. trying to pitch a hit piece, and Samira hung up on him after checking his Clark County bribery docket.\n\nClaire pauses one brisk beat before landing the real price.\n\nCLAIRE (V.O.)\nDo not mistake this for absolution, Roman. Your exact sixteen-second March sixteenth quote mocking lonely tech buyers prints verbatim in section three of our December cover feature. Our readers will weigh it right beside your VIP card surrender and last night's breach disclosure. As for Hannah? My office reinstated her credit. Whether she opens her front door to you in San Francisco is strictly between the two of you.\n\nThe line clicks silent. Beside the folded wire receipt, Roman opens an airline app showing one-way economy fares from Las Vegas to San Francisco tomorrow afternoon."
    },
    {
      "beat_id": 38,
      "timestamp": "2026-10-29T19:40:00Z",
      "scene_title": "Twenty-Fourth Street in the Rain",
      "player_input": "Time-skip twenty-eight hours and ten minutes to Thursday 7:40 PM inside Hannah's small, book-lined Noe Valley apartment as steady Pacific rain taps the bay window glass. I set my rain-damp duffel just inside her wooden entry hall, peel off my wet wool coat without stepping deeper into her living room uninvited, and meet her steady, unsoftened gaze cleanly: \"I am not here because Claire lifted your suspension, Hannah, and I did not bring a rehearsed speech. You asked Tuesday why I stayed silent for forty full seconds after hearing my own March sixteenth Rio voice memo, and here is the ugly answer without a single spin. For forty seconds my oldest reflex tried to call it drunken promoter banter so I would not have to watch respect drain out of your face. Catching myself wanting to shade the truth to you disgusted me worse than wiring my last six-five to Moura. I have three thousand dollars left, one honest twelve-person workshop planned in Phoenix, and my worst twenty twenty-four quote printing verbatim in December. Ask me anything else you still doubt.\"",
      "clean_script": "INT. HANNAH'S NOE VALLEY APARTMENT - EVENING\n\nSoft Pacific rain streaks tall bay windows overlooking quiet 24th Street trees. Warm lamp light falls over stacked paperbacks, a wooden dining table covered in copyedit pages, and a kettle resting on a compact stove. HANNAH (29) stands in a worn charcoal cardigan and jeans, arms loosely folded near the entry archway as Roman sets his damp duffel beside the doorframe and slips off his wet coat.\n\nROMAN\nI am not here because Claire lifted your suspension, Hannah, and I did not bring a rehearsed speech. You asked Tuesday why I stayed silent for forty full seconds after hearing my own March sixteenth Rio voice memo, and here is the ugly answer without a single spin. For forty seconds my oldest reflex tried to call it drunken promoter banter so I would not have to watch respect drain out of your face. Catching myself wanting to shade the truth to you disgusted me worse than wiring my last six-five to Moura. I have three thousand dollars left, one honest twelve-person workshop planned in Phoenix, and my worst twenty twenty-four quote printing verbatim in December. Ask me anything else you still doubt.\n\nRain ticks softly against the glass. Hannah studies his face without hurrying, taking in his rain-damp collar and the complete absence of Vegas posture.\n\nHANNAH\nThat right there is the only answer I would have believed, Roman. If you had walked up my stairs swearing you never once thought about spinning that audio, I would have handed your coat right back and wished you luck in Phoenix.\n\nShe uncrosses her arms slowly and walks back toward the wooden table, picking up two printed pages from beside her laptop.\n\nHANNAH\nI read Samira Patel's entire ninety-minute transcript last night. Twice. She pushed you hard on Rio, on Velvet's margins, on whether you kept Moura off-books to look cleaner for me. You didn't dodge once, and you didn't drag my name in to buy yourself sympathy.\n\nShe lays the second sheet beside the kettle: a crisp printed copy of Dennis's forwarded email showing Roman's 10:30 PM breach disclosure to all 184 alumni.\n\nHANNAH\nAnd Dennis forwarded me the data-breach notice you sent a hundred and eighty-four clients at ten-thirty Tuesday night. You didn't tell me a word about Victor Delgado or Dennis's employer until after you blew up your own brand to freeze a Miami spam relay.\n\nHannah reaches over and clicks the kettle switch down, turning back toward Roman with a dry, genuine half-smile warming her tired eyes.\n\nHANNAH\nTerrible parking out front, zero bottle minimums, and the radiator clicks like an old typewriter. Hang your wet coat on the brass hook, Halek. You actually made it to Noe Valley with nothing left to sell."
    },
    {
      "beat_id": 39,
      "timestamp": "2026-10-29T21:15:00Z",
      "scene_title": "Rain on the Bay Window",
      "player_input": "Time-skip one hour and thirty-five minutes to Thursday 9:15 PM after we clear soup bowls from the cramped kitchen counter and turn off the overhead fixture, leaving only a single amber table lamp glowing beside the rain-streaked bay window. Hannah stands near the windowsill holding her half-empty mug, watching streetlight shimmer through wet eucalyptus leaves. I stop two steps away without crowding her space, voice quiet and completely unperformed: \"I am starting over from three thousand dollars, a twelve-person room in Phoenix, and an unforgiving December magazine profile, Hannah. No Strip penthouse, no smooth lines, and zero illusion that Tuesday did not bruise both of us. I came up your stairs because being in a quiet room with you in daylight feels more real than anything I built in five years of Vegas. Stay right here with me tonight.\"",
      "clean_script": "INT. HANNAH'S NOE VALLEY APARTMENT - NIGHT\n\nSteady rain beads down the bay window glass. One low amber table lamp casts warm gold across stacked paperbacks and narrow hardwood planks. HANNAH sets her ceramic mug gently onto the painted sill, her charcoal cardigan unbuttoned over a soft cotton tank, turning slowly toward Roman two steps away.\n\nROMAN\nI am starting over from three thousand dollars, a twelve-person room in Phoenix, and an unforgiving December magazine profile, Hannah. No Strip penthouse, no smooth lines, and zero illusion that Tuesday did not bruise both of us. I came up your stairs because being in a quiet room with you in daylight feels more real than anything I built in five years of Vegas. Stay right here with me tonight.\n\nHannah crosses those two steps without hurrying, setting both warm palms cleanly over his chest where his shirt collar hangs open.\n\nHANNAH\nGood. Because if you had promised me easy skies tonight, Halek, I would have laughed you right back down to the streetcar. I like three thousand dollars and a quiet radiator a whole lot better than bottle minimums.\n\nHer palms glide smoothly up the sides of his neck, thumbs tracing slow, deliberate warmth along his jaw as she leans in. Her lips brush his mouth softly once, testing the stillness, before parting into a slow, unhurried kiss.\n\nHANNAH\nWait. Breathe with me for a second. Feel how different this is from Monday night when both of us knew a storm was knocking at midnight?\n\nRoman's palms settle steady along her waist as she eases the soft charcoal cardigan off her shoulders onto the armchair. Warmth gathers against his hands as she presses closer, guiding his mouth slowly down from her lips along the warm curve of her neck to the hollow of her collarbone, exhaling softly against his ear.\n\nHANNAH\nStay right there. No clock on the dresser, nobody watching an elevator feed, nobody keeping score in the next room.\n\nHer fingers slide gently into his hair, tilting his face back up to meet her mouth again, breath warm against his cheek as his palms caress slowly down her spine. She takes his hand without rushing and leads him two quiet steps through the narrow archway toward the dim bedroom lamp.\n\nHANNAH\nClose the hallway door, Roman. December prints whenever Claire locks the galleys. Tonight belongs strictly to Twenty-Fourth Street.\n\nWarm skin meets warm skin in the soft amber glow as her lips find his again, unhurried and deeply present, while her free hand reaches across the nightstand and clicks the bedside lamp dark.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 40,
      "timestamp": "2026-10-30T07:15:00Z",
      "scene_title": "The Advance Galley and the Phoenix Wire",
      "player_input": "Fade in ten hours later at Friday 7:15 AM in Hannah's sunlit Noe Valley kitchen. Morning fog lifts past the eucalyptus trees outside while two mugs of pour-over coffee steam across the wooden table between us. My phone buzzes beside my plate with a worried text from Marcus in Phoenix—our twelve-person workshop deposit just got frozen overnight after an anonymous Miami packet hit his Scottsdale venue owner—at the exact second Claire Bennett's red-flagged email lands on Hannah's open laptop. I don't hide Marcus's message or reach for a slick Vegas counter-ploy. I slide my phone face-up across the wood straight beside Hannah's coffee mug and speak evenly: \"Vegas didn't stay in Nevada, Hannah. Marcus's venue owner in Scottsdale just froze my twelve-person workshop deposit after someone from Victor Delgado's Miami network emailed him a pre-publication Rio smear dossier overnight. Now turn your screen around and read me that red banner from Claire Bennett, because my gut says Dante Morales did not sit quietly after Nevada Gaming Enforcement opened his file.\"",
      "clean_script": "FADE IN:\n\nINT. HANNAH'S NOE VALLEY KITCHEN - MORNING\n\nClean San Francisco morning light slants over wooden floorboards and two steaming ceramic mugs of pour-over coffee. HANNAH sits barefoot in an oversized grey T-shirt and her charcoal cardigan, hair sleep-tousled, staring sharply at a red-flagged email from Manhattan on her open laptop. Roman sits across from her in a plain dark henley, sliding his buzzing phone face-up beside her saucer.\n\nROMAN\nVegas didn't stay in Nevada, Hannah. Marcus's venue owner in Scottsdale just froze my twelve-person workshop deposit after someone from Victor Delgado's Miami network emailed him a pre-publication Rio smear dossier overnight. Now turn your screen around and read me that red banner from Claire Bennett, because my gut says Dante Morales did not sit quietly after Nevada Gaming Enforcement opened his file.\n\nHannah glances down at Marcus's worried text first, then rotates her laptop smoothly across the sunlit wood so the advance galley PDF and Claire's red legal header face Roman.\n\nHANNAH\nFirst, the clean half so neither of us loses our footing. Claire locked the December advance galleys at six a.m. Eastern. Dennis is strictly 'Dennis, a Silicon Valley engineer' with zero traceable breadcrumbs, Valeria's casino doesn't exist anywhere on the page, and your March sixteenth Rio quote sits verbatim in section three right beside your Monday VIP card surrender and Tuesday's alumni breach warning. It is brutal, Roman, and it is completely fair.\n\nShe taps the second email tab beneath the galley PDF, her reporter focus snapping crisp and luminous in the bright morning light.\n\nHANNAH\nNow here is why Claire's red flag hit ten minutes ago. At six-forty-five this morning, Dante Morales's Scottsdale attorney served Pacific Monthly's general counsel, and copied your Nevada LLC agent, with a pre-publication defamation and tortious-interference claim demanding Claire kill section four before Monday's print lock.\n\nShe takes a calm sip of hot coffee, tapping Marcus's text beside her saucer with two fingertips.\n\nHANNAH\nNotice the timing? Delgado poisons your Scottsdale venue at midnight, and Dante files a Scottsdale defamation stunt at sunrise to scare our libel insurers into yanking the bribery trail before Nevada Gaming Enforcement finishes pulling Dante's bank records.\n\nHannah sets her ceramic mug gently onto the table and looks straight across the sunlit wood at Roman with dry, formidable amusement.\n\nHANNAH\nPacific Monthly's lawyers are calling Claire at nine a.m. to decide whether they fight Dante's bluff or cut section four cleanly to avoid an Arizona court fight, which would also leave Delgado's smear hanging over your Phoenix rebuild. Tell me straight over coffee, Halek: how do you fight two sharks in Scottsdale without ever picking that old silver ring back up?"
    }
  ]
}
```
