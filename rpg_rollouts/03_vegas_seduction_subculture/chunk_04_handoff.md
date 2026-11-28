# Subagent Rollout Handoff Pack — Chunk 04

- **Scenario:** `vegas_seduction_subculture` — *The Velvet Routine*
- **Beat Window:** Beat `29` → Beat `40` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-10-26T22:15:00Z` (Monday, Oct 26, 2026 — 10:15 PM UTC)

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
  "scenario_id": "vegas_seduction_subculture",
  "next_beat_id": 29,
  "current_clock_iso": "2026-10-26T22:15:00Z",
  "current_day_label": "Monday, Oct 26, 2026 — 10:15 PM UTC",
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
      "intensity_driver": "tarek_civil_account_freeze_and_dante_miami_syndicate_leak_live",
      "collision_warnings": [
        "npc_tarek: collides with trg_surveillance_chain_gambit",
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
      "alert": "TIMER_DUE (15.38h >= 8.0h)",
      "condition": "Because Hannah spent two weeks studying Mystery-style workshop transcripts before arriving, any time Roman slips back into a canned neg, false time-constraint, or rehearsed compliance test, her warmth drops two notches and she logs the exact technique mentally for her expose.",
      "exceptions": [
        "Disarms only when Roman risks genuine uncalculated self-disclosure"
      ],
      "hard_invariants": [
        "Hannah is sharply perceptive and emotionally attracted only when she senses the real man underneath the costume"
      ],
      "intensity_driver": "disarmed_cleanly_after_strip_exit_and_raw_rio_disclosure",
      "collision_warnings": [
        "npc_hannah: collides with trg_silver_ring_anchor, trg_consent_alias_protocol, trg_surveillance_chain_gambit, trg_disclosure_firewall_pact"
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
      "alert": "TIMER_DUE (36.12h >= 6.0h)",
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
        "npc_hannah: collides with trg_hannah_tell_tracker, trg_consent_alias_protocol, trg_surveillance_chain_gambit, trg_disclosure_firewall_pact",
        "npc_valeria: collides with trg_consent_alias_protocol, trg_surveillance_chain_gambit"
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
      "intensity_driver": "final_six_minute_ultimatum_on_casino_anonymity",
      "collision_warnings": [
        "npc_hannah: collides with trg_hannah_tell_tracker, trg_silver_ring_anchor, trg_surveillance_chain_gambit, trg_disclosure_firewall_pact",
        "npc_dennis: collides with trg_status_mirror, trg_disclosure_firewall_pact",
        "npc_valeria: collides with trg_silver_ring_anchor, trg_surveillance_chain_gambit"
      ]
    },
    {
      "trigger_id": "trg_surveillance_chain_gambit",
      "name": "The Chain-of-Custody Glass Mirror",
      "status": "active",
      "targets": [
        "npc_valeria",
        "npc_hannah",
        "npc_tarek"
      ],
      "alert": "TIMER_TICKING (0.5h / 12.0h)",
      "condition": "Valeria security audit log proving a bribed Annex clerk sold the 8:15 PM still gives Hannah primary evidence of an illegal smear by Dante and Tarek without naming the casino; however, releasing the signed log exposes Valeria floor breach to Tuesday gaming compliance, while burying it triggers immediate casino naming in Pacific Monthly at noon.",
      "exceptions": [
        "Pauses if Dante Morales confesses or flips first under legal threat",
        "Voids immediately if Roman uses the audit log to bargain for his own VIP Strip privileges"
      ],
      "hard_invariants": [
        "Valeria will never sacrifice her gaming host license for Roman conscience",
        "Claire Bennett accepts only verifiable primary timestamps, never verbal host assurances"
      ],
      "intensity_driver": "redacted_memo_exchanged_casino_shield_locked",
      "collision_warnings": [
        "npc_valeria: collides with trg_silver_ring_anchor, trg_consent_alias_protocol",
        "npc_hannah: collides with trg_hannah_tell_tracker, trg_silver_ring_anchor, trg_consent_alias_protocol, trg_disclosure_firewall_pact",
        "npc_tarek: collides with trg_status_mirror"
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
      "alert": "TIMER_TICKING (5.75h / 8.0h)",
      "condition": "Hannah accepts mandatory ethics recusal on Roman personal profile and six-month co-byline probation while keeping Dennis first-name-only tape locked inside independent editorial escrow, provided Roman delivers the complete unredacted 2024 Rio ledger before 7:45 AM; if any page is scrubbed or withheld, Claire transfers the raw archive to metro reporter Samira Patel and removes Hannah from the feature.",
      "exceptions": [
        "Does not shield Roman from full on-the-record scrutiny over March 2024 Rio",
        "Suspends automatically if Tarek withdraws his 8:00 AM statement prior to verification"
      ],
      "hard_invariants": [
        "Claire Bennett prioritizes institutional credibility above every personal loyalty",
        "Hannah refuses to let Roman buy her career by hiding his own guilt"
      ],
      "intensity_driver": "manhattan_fact_check_verified_escrow_locked_probation_finalized",
      "collision_warnings": [
        "npc_hannah: collides with trg_hannah_tell_tracker, trg_silver_ring_anchor, trg_consent_alias_protocol, trg_surveillance_chain_gambit",
        "npc_dennis: collides with trg_status_mirror, trg_consent_alias_protocol"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_roman": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "bootcamp_penthouse",
        "emotional": "quiet_grounded_warmth -> unguarded_present_desire",
        "reputation_score": "top_coach",
        "knowledge_gained": "tarek_and_dante_booked_suite_1408_mirage_tower_annex"
      }
    },
    "npc_hannah": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "penthouse_bedroom",
        "age": 29,
        "role": "investigative_journalist_poker_writer",
        "emotional": "razor_alert_clarity -> candid_steady_resolve",
        "cover_story": "writing_strip_nightlife_piece",
        "social_relational": "sets_clean_adult_terms_and_gives_roman_her_real_san_francisco_address",
        "cognitive_beliefs": "verifies_roman_left_his_own_worst_rio_receipts_unredacted",
        "knowledge_gained": "dante_sold_mirrored_alumni_list_to_miami_and_hired_rio_pi"
      }
    },
    "npc_tarek": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "suite_1408",
        "age": 31,
        "role": "co_instructor_rival",
        "emotional": "scorched_earth_counterattack -> cornered_explosive_panic",
        "social_relational": "drops_loyalty_pretense_declares_open_war",
        "cognitive_beliefs": "suspects_roman_knows_something_about_alumni_list",
        "knowledge_gained": "claire_bennett_holds_march_14_signed_voucher_and_knows_apex_hospitality_zelle"
      }
    },
    "npc_dennis": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "bootcamp_penthouse",
        "age": 27,
        "role": "lonely_engineer_student",
        "emotional": "alarmed_urgent -> grounded_relieved_trust",
        "psychological_defense": "script_confidence_cracked",
        "cognitive_beliefs": "realizes_hannah_saw_his_real_coffee_shop_growth",
        "social_relational": "chooses_autonomously_to_confront_gavin_and_tarek",
        "knowledge_gained": "pacific_monthly_issued_written_first_name_escrow_memo"
      }
    },
    "npc_valeria": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "bootcamp_penthouse",
        "age": 26,
        "role": "vip_host_former_rival_coach_ally",
        "emotional": "lethal_controlled_fury -> cool_unsentimental_closure",
        "social_relational": "permanent_professional_closure_with_grudging_respect",
        "knowledge_gained": "tarek_shouted_valeria_name_onto_pacific_monthly_tape",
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
        "alert_level": "crisis_split_and_press_exposure",
        "resources": "gavin_refunded_4000_cleanly"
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
        "emotional": "icy_editorial_discipline -> sharp_evaluating_skepticism",
        "knowledge_gained": "roman_confessed_rio_at_10am_sunday_and_tarek_signed_rio_vouchers",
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
        "functional_or_digital_state": "18400_escrow_frozen_by_tarek_clark_county_civil_petition"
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
    }
  },
  "fog_of_war_knowledge": {
    "npc_hannah": {
      "knows": [
        "Page 4 of Tarek's civil petition contains blatant perjury contradicted by his Oct 21 Apex Social LLC filing",
        "Dante sold the mirrored alumni list to Miami and hired a Rio PI",
        "She just gave Roman her real Noe Valley, San Francisco address"
      ],
      "falsely_believes": [
        "Roman might choose to walk away broke tonight rather than spend another week in Clark County court"
      ],
      "hides": [
        "Quiet, fierce hope that Roman actually rings her Noe Valley bell once Nevada is finished cleanly"
      ],
      "must_not_know": [
        "What specific Rio promoter contact Dante's PI is interviewing at sunrise"
      ],
      "nested_tom": [
        "Hannah believes Roman knows she meant every single word about zero bottle service and real daylight."
      ]
    },
    "npc_tarek": {
      "knows": [
        "The $18,400 hold posted cleanly on Velvet Bootcamp LLC"
      ],
      "falsely_believes": [
        "His sworn statement on page four is completely safe from rapid contradiction"
      ],
      "hides": [
        "Exhausted unease over the $1,500 legal retainer on his credit card"
      ],
      "must_not_know": [
        "Hannah already handed Roman the timestamped October 21 Nevada Secretary of State filing contradicting page four"
      ],
      "nested_tom": [
        "Tarek believes Roman is scrambling to cover his penthouse rent tonight."
      ]
    },
    "npc_dennis": {
      "knows": [
        "Asleep in San Jose feeling genuinely proud after his unscripted coffee with Maya"
      ],
      "falsely_believes": [
        "His contact information is completely safe after Velvet closed"
      ],
      "hides": [
        "Planning to invite Maya to a weekend vintage hi-fi fair"
      ],
      "must_not_know": [
        "His email is inside the mirrored alumni CSV currently being validated by a Miami bootcamp broker"
      ],
      "nested_tom": [
        "Dennis believes Tarek and Dante are completely finished."
      ]
    },
    "npc_valeria": {
      "knows": [
        "Delivered her one final clean warning to Roman and deleted his direct number"
      ],
      "falsely_believes": [
        "Her part in Velvet's story is permanently over"
      ],
      "hides": [
        "Quiet satisfaction at keeping her own word cleanly before Tuesday's compliance review"
      ],
      "must_not_know": [
        "That Tarek also froze Velvet's $18,400 bank account tonight"
      ],
      "nested_tom": [
        "Valeria believes Roman is sharp enough to handle Dante once warned."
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
        "Hannah stayed at Roman's penthouse Sunday night after her recorder stopped",
        "Roman confessed Rio on Sunday's 10 AM tape and pledged full unredacted 2024 vouchers by 7:45 AM",
        "Tarek allegedly co-signed March 14 Rio cash vouchers"
      ],
      "falsely_believes": [
        "Roman might still attempt to hold back one or two worst personal invoices before 7:45 AM"
      ],
      "hides": [
        "Quiet respect that Hannah led with the conflict in sentence one instead of hiding behind the camera leak"
      ],
      "must_not_know": [
        "The exact casino property name where ANX-ELV-04 sits"
      ],
      "nested_tom": [
        "Claire believes Tarek thinks she hasn't seen any independent financial records from March 2024."
      ]
    },
    "npc_dante": {
      "knows": [
        "His PI is scheduled to interview an old 2024 Rio promoter runner at 8:00 AM Tuesday",
        "Miami broker is validating the mirrored Velvet alumni CSV overnight"
      ],
      "falsely_believes": [
        "Roman has zero knowledge of the Miami sale or the PI yet"
      ],
      "hides": [
        "Irritation that Valeria's Strip ban cost him three regular weekend tables"
      ],
      "must_not_know": [
        "Valeria already tipped Roman off via voice memo at 9:45 PM"
      ],
      "nested_tom": [
        "Dante believes Valeria is too busy with Tuesday's compliance review to care what he does off-Strip."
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 23,
      "timestamp": "2026-10-26T11:42:00Z",
      "scene_title": "Eighteen Minutes to Noon",
      "player_input": "Time-skip three hours and thirty-eight minutes to Monday 11:42 AM at the sunlit Mirage terrace cabana overlooking the Strip pool deck. Valeria sits behind a white marble table with my lifetime trespass notice on her left and her compliance folder on her right; Dante Morales leans smooth in sunglasses ten yards away near the glass bar while Tarek paces beside the stone rail. I walk straight to the marble table beside Hannah without glancing at the trespass notice and drop Claire's fact-check verification beside Devon's five-hundred-dollar Zelle timestamp: \"Eighteen minutes to noon, Valeria, and Tarek already shouted your full name onto Pacific Monthly's recorded line at eight-oh-six. Banning me doesn't erase Apex Hospitality Scottsdale paying your night clerk five hundred dollars for stolen security footage. Give Hannah the redacted termination memo targeting Dante's shell entity alone so your casino stays invisible in New York. And Dante, before Valeria hands that Zelle hash to gaming enforcement, tell Tarek right here whose idea the elevator still really was.\"",
      "clean_script": "EXT. MIRAGE TERRACE CABANA - DAY\n\nBright Vegas noon glare cuts across white marble and blue pool water. VALERIA sits crisp in a charcoal suit behind two folders: Roman's trespass notice and a sealed HR packet. DANTE MORALES (38) leans smoothly near the glass bar; TAREK paces tight beside the rail. HANNAH stands calmly beside Roman, Pacific Monthly lanyard visible, tablet glowing.\n\nRoman places Claire's verification header beside Devon's Zelle timestamp note directly across Valeria's marble table.\n\nROMAN\nEighteen minutes to noon, Valeria, and Tarek already shouted your full name onto Pacific Monthly's recorded line at eight-oh-six. Banning me doesn't erase Apex Hospitality Scottsdale paying your night clerk five hundred dollars for stolen security footage. Give Hannah the redacted termination memo targeting Dante's shell entity alone so your casino stays invisible in New York. And Dante, before Valeria hands that Zelle hash to gaming enforcement, tell Tarek right here whose idea the elevator still really was.\n\nValeria's gaze slices straight from Roman's printout over to Tarek by the stone rail.\n\nVALERIA\nYou put my full name on a Manhattan magazine tape at eight a.m., Tarek? After I kept security out of your mess all weekend?\n\nDante removes his mirrored sunglasses slowly and steps up to the marble edge with an easy, bloodless promoter smile.\n\nDANTE\nHold everything, Valeria. Let's keep business clean. I had zero part in any Rio Dropbox leak and zero beef with Pacific Monthly. Tarek called my phone Saturday night begging for a favor because Roman was cutting him out. If an independent runner sent five hundred bucks to a clerk, that was Tarek's errand, not Apex Hospitality.\n\nTarek wheels around from the marble rail, color draining from his cheeks as his voice cracks sharp across the patio.\n\nTAREK\nMy errand?! You used your own Scottsdale shell card to rent Suite fourteen-oh-eight, Dante, and you texted me from your burner at ten-fifteen bragging you bought the Annex desk for five bills! Now you're standing here acting like you don't know my name?!\n\nHannah lifts her tablet two inches, holding her expression completely level.\n\nHANNAH\nThank you both. That's on the record. Valeria, it's eleven-fifty-four. You just heard Dante's Scottsdale shell tied straight to a bribed casino clerk in front of four witnesses. Hand me the redacted HR termination memo naming only the outside bribery entity, and your lounge never appears in Pacific Monthly. Hold it past noon, and Claire runs the Annex camera code plus Tarek's eight a.m. quote.\n\nValeria taps her silver pen once against Roman's lifetime trespass notice, staring hard at Dante's suddenly stiff shoulders, then straight back at Roman.\n\nVALERIA\nSix minutes left, gentlemen. Dante, your lawyers are getting a permanent Strip exclusion notice before two p.m. And Roman, before I slide a single sheet across this marble, look at your ex-partner standing right there and tell me what you're doing about the rest of Velvet."
    },
    {
      "beat_id": 24,
      "timestamp": "2026-10-26T11:58:00Z",
      "scene_title": "Noon on the Marble",
      "player_input": "At 11:58 AM with two minutes left until noon, I refuse to gloat over Tarek or bargain for a single VIP privilege from Valeria. I look straight at Tarek first, then drop my velvet VIP host card calmly onto Valeria's unsigned trespass notice: \"Tarek, Dante just showed you what transactional loyalty buys when the bill comes due. Delete the mirrored alumni CSV, sign a clean dissolution release for Velvet Bootcamp LLC, and neither of us wastes a dollar dragging the other through Clark County court. And Valeria, save the ink on your trespass notice. There's my VIP host card. I'm done renting Strip rooms for theater anyway. Slide Hannah the redacted memo before noon, keep your lounge off page one, and we're settled for good.\"",
      "clean_script": "EXT. MIRAGE TERRACE CABANA - DAY\n\nTwo minutes to noon. Dante already slips smoothly past the glass bar toward the valet elevator without looking back. TAREK stands rigid beside the stone rail; VALERIA watches Roman's hands as he drops his black VIP host card cleanly atop her unsigned trespass notice.\n\nROMAN\nTarek, Dante just showed you what transactional loyalty buys when the bill comes due. Delete the mirrored alumni CSV, sign a clean dissolution release for Velvet Bootcamp LLC, and neither of us wastes a dollar dragging the other through Clark County court. And Valeria, save the ink on your trespass notice. There's my VIP host card. I'm done renting Strip rooms for theater anyway. Slide Hannah the redacted memo before noon, keep your lounge off page one, and we're settled for good.\n\nSilence settles over the marble. Tarek lets out a harsh laugh and buttons his collar without moving toward the table.\n\nTAREK\nSign a clean dissolution? Rich, Halek. You pocket eighty percent for three years, burn the company down to impress a writer, and now hand me a bus ticket like a monk? Keep your mercy speech. I'm not signing a damn sheet on a casino patio. You want to settle Velvet's ledger, talk to my attorney instead of playing therapist.\n\nTarek turns on his heel and strides past the cabanas without glancing back.\n\nValeria watches him go, exhales dryly, pockets Roman's VIP card, drops the unsigned trespass notice into her shred folder, and slides the redacted Annex HR memo across the marble to Hannah at 11:59 AM.\n\nVALERIA\nThere's your primary paper, Ms. Cole. Confirms Apex Hospitality Scottsdale bribed a terminated clerk for an unauthorized guest still. Zero casino name, zero console code. Keep your end of the diner wall through Tuesday's print lock.\n\nHannah verifies the corporate stamp and timestamp on the sheet, then slides it neatly into her leather folio.\n\nHANNAH\nClean and verifiable. Your property stays completely off the page, Valeria. Word kept.\n\nValeria stands, buttoning her charcoal blazer cleanly, and pauses beside Roman for one brief, unsentimental second.\n\nVALERIA\nYou actually gave back the card without blinking. Alright, Halek. Maybe it wasn't an act after all. Still think you're crazy, and our professional number is permanently retired. Good luck building whatever comes next without bottle minimums.\n\nShe walks off toward the Mirage tower doors as noon bells chime faintly down the Strip. Hannah looks down at the watch on her wrist, then up at Roman in the bright desert sun.\n\nHANNAH\nNoon sharp, Roman. Claire has her paper, Dennis is safe, Valeria's done, and Tarek walked out talking about lawyers. My flight to San Francisco boards in two hours and forty-five minutes. Help me carry my notebook upstairs before we decide what happens next."
    },
    {
      "beat_id": 25,
      "timestamp": "2026-10-26T16:30:00Z",
      "scene_title": "Missed Flight, Open Ledger",
      "player_input": "Time-skip four hours and thirty-two minutes to Monday 4:30 PM inside the half-packed bootcamp penthouse as late amber sun crosses cardboard shred boxes and my signed lease-termination letter. Hannah's 3:15 PM flight to San Francisco just departed without her; her zipped carry-on still sits by the foyer door while Claire Bennett's final email glows open on her laptop. I set a mug of hot black tea beside her elbow without making a speech about her boarding pass, place the Velvet dissolution draft next to the untouched silver ring still resting on the glass coaster, and ask straight: \"Three-fifteen already pushed back from the gate, Hannah. Read me what Claire actually put in writing, and tell me without any poker face whether you stayed for one last fact-check or because you weren't ready to fly home yet.\"",
      "clean_script": "INT. BOOTCAMP PENTHOUSE - LATE AFTERNOON\n\nLow desert gold slants across taped cardboard boxes of shredded Velvet workbooks. HANNAH sits cross-legged on the corner of the dining chair in her navy sweater, zipped carry-on resting untouched near the foyer door. Roman's hammered silver ring sits where she left it Sunday night on the far glass coaster.\n\nRoman places a steaming mug of black tea beside her laptop and sets his signed penthouse lease-termination sheet flat across the glass.\n\nROMAN\nThree-fifteen already pushed back from the gate, Hannah. Read me what Claire actually put in writing, and tell me without any poker face whether you stayed for one last fact-check or because you weren't ready to fly home yet.\n\nHannah wraps both palms around the warm mug, smiling faintly at the screen before tilting it toward him.\n\nHANNAH\nFirst, the paperwork. David Alvarez verified Valeria's redacted breach memo at two-fifteen. Claire confirmed the co-byline ethics note and my six-month probation stay on the record, Dennis's first-name-only escrow is permanently locked into legal archive, and Valeria's casino stays completely invisible in the December print run.\n\nShe taps a second browser tab, nodding once toward the boxed syllabus binders along the wall.\n\nHANNAH\nAlso, Marcus from Phoenix forwarded me his short comment for fact-check twenty minutes ago. Said he already emailed you asking when you're running a small twelve-person communication workshop with zero nightclub theater and zero upsells. Looks like burning the circus didn't leave you quite as empty-handed as Valeria predicted.\n\nHannah closes her laptop lid softly, leaving the room quiet except for the faint hum of thirty empty floors.\n\nHANNAH\nAs for three-fifteen? I cleared airport check-in on my phone at one-thirty, watched the boarding notification pop up at two-forty, and rebooked myself for seven-thirty tomorrow morning.\n\nShe stands slowly, carrying her tea toward the tall terrace glass where the Strip neon is just beginning to flicker awake against the purple dusk.\n\nHANNAH\nEight years of covering gamblers, founders, and hustlers, Roman, and every single time I left a city I only carried a notebook full of other people's mistakes. Today I watched you hand back a Strip VIP card without checking whether I was looking. I wasn't ready to sit in seat fourteen-B pretending this weekend was just an assignment.\n\nShe glances back over her shoulder at him with dry, genuine amusement warming her voice.\n\nHANNAH\nNow tell me there's real food left in that kitchen, Halek, because we have twelve hours before my morning flight and zero clocks left on the table."
    },
    {
      "beat_id": 26,
      "timestamp": "2026-10-26T20:10:00Z",
      "scene_title": "Warm Glass, Zero Routine",
      "player_input": "Time-skip three hours and forty minutes to Monday 8:10 PM after we've cleared dinner plates and dimmed the overhead lights, leaving only copper Strip glow reflecting softly across the penthouse glass. Hannah sits barefoot at the corner of the low linen sofa with her navy sweater sleeves pushed to her forearms, watching the city lights. I stop an arm's length away so every inch is hers to choose, hands loose at my sides, voice low and completely unperformed: \"No grand Vegas promises, Hannah, and no closing speech. My business is in cardboard boxes, your suitcase is by the door for seven-thirty, and every card between us has already been paid for in daylight. Come here if you want tonight to belong to us instead of the Strip.\"",
      "clean_script": "INT. BOOTCAMP PENTHOUSE - NIGHT\n\nCopper Strip light washes softly across the quiet living room. Stacked boxes fade into shadow; the silver ring stays forgotten on the far glass coaster. HANNAH sits barefoot on the low linen sofa, navy sweater sleeves pushed past her wrists.\n\nRoman stops an arm's length away, hands loose at his sides.\n\nROMAN\nNo grand Vegas promises, Hannah, and no closing speech. My business is in cardboard boxes, your suitcase is by the door for seven-thirty, and every card between us has already been paid for in daylight. Come here if you want tonight to belong to us instead of the Strip.\n\nHannah sets her feet softly onto the rug and rises into his space without rushing, smiling low against the copper light.\n\nHANNAH\nLook at you, Halek. Three days ago you would've angled your shoulder forty degrees and waited for me to chase the silence. Now you just say what you want and stand still.\n\nShe slides both warm palms smoothly over his chest and up the sides of his neck, thumbs tracing slowly along the line of his jaw.\n\nHANNAH\nTurns out that works much better than four thousand dollars of nightclub theater.\n\nHer lips brush the corner of his mouth first, slow and unhurried, before parting softly against his. Warmth gathers where his palms settle along her waist, pulling her flush against his shirt as she exhales softly into the kiss.\n\nHANNAH\nWait. Don't move fast. I want to remember how quiet a room feels when nobody's keeping score.\n\nShe tilts her head back as his lips drift slowly down from her mouth to the warm curve of her neck and the hollow of her collarbone, fingers sliding into his hair and guiding him closer against her shoulder.\n\nHANNAH\nStill zero lines in your head, Roman? Tell me the truth.\n\nHer breath warms softly against his cheek as she eases the knit collar of her sweater off one shoulder, leaning back with him onto the low linen cushions, palms caressing down his spine until the weight of his chest settles warmly over hers.\n\nHANNAH\nGood. Keep your hands right there. Don't say another word about New York or Las Vegas until morning.\n\nHer mouth finds his again, unhurried and deeply warm in the dim copper glow, fingers curling smoothly against his collarbone as her other hand switches the low sofa lamp dark.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 27,
      "timestamp": "2026-10-26T21:45:00Z",
      "scene_title": "The Salt on the Counter",
      "player_input": "Fade in ninety-five minutes later at Monday 9:45 PM in the quiet, moonlit penthouse bedroom. Hannah is resting warm against my shoulder tracing slow lines along my forearm while my phone lights up silently on the walnut dresser with three stacked notifications: a text from Dennis in San Jose, a bank legal-hold notice on Velvet Bootcamp LLC, and a voice memo from Valeria. I don't hide the screen or pull away sharply. I reach over calmly, hand Hannah the phone opened straight to Dennis's message first so the good news lands clean, and then tap Valeria's voice memo onto speaker between us: \"Read Dennis's text first before we touch the storm, Hannah. Whatever Valeria just sent at nine-forty-five, you hear every word at the exact same second I do.\"",
      "clean_script": "FADE IN:\n\nINT. PENTHOUSE BEDROOM - NIGHT\n\nPale desert moonlight slants across rumpled white linen. HANNAH rests warmly against Roman's shoulder, dark hair loose over the pillow, one fingertip tracing slow idle circles across his forearm. Roman's phone illuminates silently on the walnut dresser with three stacked alerts.\n\nRoman reaches across the sheets cleanly, opens Dennis's text first, and tilts the lit glass toward Hannah before tapping Valeria's voice memo.\n\nROMAN\nRead Dennis's text first before we touch the storm, Hannah. Whatever Valeria just sent at nine-forty-five, you hear every word at the exact same second I do.\n\nHannah props herself onto one elbow, pulling the cotton sheet lightly around her shoulders, a genuine soft laugh escaping her as she reads Dennis's message aloud.\n\nHANNAH\nListen to this: 'Asked Maya from hardware to check out the used record shop after work. Zero lines, zero grading myself out of ten, talked two hours about speakers. Best four grand I ever wasted.' Okay. That right there makes six months of Claire's probation worth every headache.\n\nThen her gaze drops to the red banking banner beneath Dennis's text. She taps play on Valeria's voice memo. VALERIA (V.O.) cuts sharp and clipped through the quiet bedroom.\n\nVALERIA (V.O.)\nOne free heads-up because you kept your diner word on my lounge, Halek, then I'm deleting your number. My off-Strip contact just watched Dante Morales sell Tarek's mirrored alumni database to a Miami bootcamp syndicate for cash an hour ago, and Dante hired a private investigator to track down unpaid twenty twenty-four Rio promoter tabs. Watch your bank accounts tonight.\n\nThe memo clicks dead. Hannah taps the red banking notification right beneath it and reads the headline flatly.\n\nHANNAH\nEighteen thousand four hundred dollars frozen on Velvet Bootcamp LLC pending an emergency Clark County partnership petition filed by Tarek Haddad at four-forty-five today. Roman, your fourteen-thousand-dollar penthouse lease exit comes out of that exact account tomorrow morning.\n\nShe swings her legs smoothly off the mattress and reaches for her navy sweater, every journalist instinct snapping cleanly back online without a trace of panic or blame.\n\nHANNAH\nPull up the attached PDF of Tarek's civil petition on your laptop at the dining table right now, Roman. Because if Tarek swore an emergency freeze affidavit in Clark County at four-forty-five today, I want to read every word he signed under penalty of perjury before my seven-thirty flight."
    },
    {
      "beat_id": 28,
      "timestamp": "2026-10-26T22:15:00Z",
      "scene_title": "The Frozen Ledger",
      "player_input": "Thirty minutes later at Monday 10:15 PM back at the cleared glass table, my banking portal flashes '$18,400.00 - TEMPORARY LEGAL HOLD' beside Tarek's Clark County civil petition PDF. I don't reach for the silver ring on the far coaster, don't ask Hannah to touch a single paragraph of her Pacific Monthly piece, and don't pretend losing eighteen grand overnight doesn't sting. I lay my personal debit card and the penthouse keys flat beside the court PDF and look straight across the glass at her: \"You stopped scrolling on page four, Hannah, so show me the crack Tarek left in his own affidavit. And before you zip that carry-on for seven-thirty tomorrow morning, answer one honest question with zero Vegas spin: are we two people who survived an unforgettable seventy-two hours in Nevada, or is there a version of next month where I knock on a door in San Francisco after this ledger is settled?\"",
      "clean_script": "INT. BOOTCAMP PENTHOUSE - NIGHT\n\nQuiet city light reflects off the cleared glass dining table. Roman's banking portal reads '$18,400.00 - TEMPORARY LEGAL HOLD.' HANNAH sits across from him in her navy sweater, hair still loose, resting one fingertip directly on page four of Tarek's Clark County petition.\n\nRoman lays his personal debit card and the heavy penthouse keys flat beside the glowing screen without glancing at the silver ring across the room.\n\nROMAN\nYou stopped scrolling on page four, Hannah, so show me the crack Tarek left in his own affidavit. And before you zip that carry-on for seven-thirty tomorrow morning, answer one honest question with zero Vegas spin: are we two people who survived an unforgettable seventy-two hours in Nevada, or is there a version of next month where I knock on a door in San Francisco after this ledger is settled?\n\nHannah rotates the laptop smoothly so page four faces him, tapping paragraph twelve twice with her pen.\n\nHANNAH\nLook right there under penalty of perjury. Tarek swore to a Clark County judge at four-forty-five today that he remained a loyal co-instructor and never incorporated a competing coaching entity prior to Sunday October twenty-fifth. Remember the Nevada Secretary of State filing I laid on that diner Formica Saturday night? Apex Social LLC, filed and paid October twenty-first, four days before he walked out.\n\nShe slides a clean printed copy of the October 21 LLC timestamp right beside his debit card.\n\nHANNAH\nWalk that into Clark County court tomorrow morning with an attorney, and Tarek's freeze doesn't just dissolve, he eats sanctions and a perjury referral. Or you forfeit the frozen escrow, pay your lease exit out of personal savings, let Velvet die tonight, and walk out of Las Vegas broke and completely free. Only catch? Dante's Miami buyers already have Dennis's old email on that mirrored list, and Dante's PI starts digging into Rio at sunrise.\n\nShe sets her pen down cleanly and picks up Marcus's folded Phoenix business card from beside the tea mugs, flipping it over to write a clean street address and apartment number on the blank white back.\n\nHANNAH\nNow here's your honest answer with zero Vegas spin, Halek. Tomorrow at seven-thirty I'm getting on my plane to San Francisco, finishing this co-byline cleanly with Claire, and serving my six months of probation without whining once. I'm not moving into a Strip penthouse, and I'm not waiting around for a miracle.\n\nShe slides the card across the glass until it touches his penthouse keys, eyes warm and completely clear.\n\nHANNAH\nThat's my actual apartment in Noe Valley, Roman. Good coffee on the corner, terrible parking, zero bottle service. Decide by morning whether you're fighting Tarek and Dante in Clark County court or burying Velvet for good. When you're actually done with Nevada, you know which bell to ring."
    }
  ]
}
```
