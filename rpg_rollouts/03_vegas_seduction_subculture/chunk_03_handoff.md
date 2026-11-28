# Subagent Rollout Handoff Pack — Chunk 03

- **Scenario:** `vegas_seduction_subculture` — *The Velvet Routine*
- **Beat Window:** Beat `17` → Beat `24` (`8` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-10-25T23:55:00Z` (Sunday, Oct 25, 2026 — 11:55 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `8` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `8` JSON beats to `chunk_03_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `04`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 16)

```json
{
  "scenario_id": "vegas_seduction_subculture",
  "next_beat_id": 17,
  "current_clock_iso": "2026-10-25T23:55:00Z",
  "current_day_label": "Sunday, Oct 25, 2026 — 11:55 PM UTC",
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
      "intensity_driver": "tarek_8am_monday_press_offensive_armed",
      "collision_warnings": [
        "npc_tarek: collides with trg_ledger_inversion_gambit",
        "npc_dennis: collides with trg_consent_alias_protocol, trg_ledger_inversion_gambit"
      ]
    },
    {
      "trigger_id": "trg_hannah_tell_tracker",
      "name": "Journalist Micro-Routine Detector",
      "status": "active",
      "targets": [
        "npc_hannah"
      ],
      "alert": "TIMER_TICKING (0.0h / 8.0h)",
      "condition": "Because Hannah spent two weeks studying Mystery-style workshop transcripts before arriving, any time Roman slips back into a canned neg, false time-constraint, or rehearsed compliance test, her warmth drops two notches and she logs the exact technique mentally for her expose.",
      "exceptions": [
        "Disarms only when Roman risks genuine uncalculated self-disclosure"
      ],
      "hard_invariants": [
        "Hannah is sharply perceptive and emotionally attracted only when she senses the real man underneath the costume"
      ],
      "intensity_driver": "ny_editorial_crisis_and_surveillance_breach_live",
      "collision_warnings": [
        "npc_hannah: collides with trg_silver_ring_anchor, trg_consent_alias_protocol"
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
      "alert": "TIMER_DUE (13.78h >= 6.0h)",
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
        "npc_hannah: collides with trg_hannah_tell_tracker, trg_consent_alias_protocol",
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
      "alert": "TIMER_DUE (13.78h >= 12.0h)",
      "condition": "Dennis stays on record under strict first-name-only zero-employer attribution, Valeria casino remains unnamed if her staff respects guest privacy, and Hannah receives uncensored access to both Sunday rooms; if Roman coaches Dennis lines, Dennis withdraws consent immediately; if Valeria uses security to intimidate Hannah, the casino returns to the lead paragraph.",
      "exceptions": [
        "Does not shield Tarek Haddad or Dante Morales because they used Velvet and the lounge brand commercially without consent",
        "Void immediately if Roman whispers scripted talking points to Dennis before or during recording"
      ],
      "hard_invariants": [
        "Hannah never trades editorial conclusions for access",
        "Dennis refuses to be used as either a punchline or a PR prop"
      ],
      "intensity_driver": "authentic_uncoached_student_testimony_recorded",
      "collision_warnings": [
        "npc_hannah: collides with trg_hannah_tell_tracker, trg_silver_ring_anchor",
        "npc_dennis: collides with trg_status_mirror, trg_ledger_inversion_gambit",
        "npc_valeria: collides with trg_silver_ring_anchor"
      ]
    },
    {
      "trigger_id": "trg_ledger_inversion_gambit",
      "name": "The Open-Book Refund Mirror",
      "status": "active",
      "targets": [
        "npc_tarek",
        "npc_gavin",
        "npc_dennis"
      ],
      "alert": "TIMER_TICKING (0.0h / 16.0h)",
      "condition": "Roman offers unconditional immediate refunds or an upsell-free 10 AM seat while exposing Dante Morales 50% cut on live tape; any student witnessing Tarek dodge the revenue split loses faith in Tarek tough-honesty brand, pushing Tarek toward scorched-earth retaliation using Roman archived 2024 Rio recordings if upsell revenue collapses.",
      "exceptions": [
        "Does not convert students who genuinely prefer scripted cold-approach drills over emotional candor",
        "Pauses while casino security or legal counsel is physically present in the hallway"
      ],
      "hard_invariants": [
        "Tarek will never admit financial desperation in front of paying men; he will escalate to character assassination before conceding"
      ],
      "intensity_driver": "rio_2024_dropbox_and_elevator_still_delivered_to_ny_editor",
      "collision_warnings": [
        "npc_tarek: collides with trg_status_mirror",
        "npc_dennis: collides with trg_status_mirror, trg_consent_alias_protocol"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_roman": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "penthouse_bedroom",
        "emotional": "cool_restless",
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
        "emotional": "peaceful_unperformed_closeness -> razor_alert_betrayal_shock",
        "cover_story": "writing_strip_nightlife_piece",
        "social_relational": "chooses_unscripted_night_with_roman",
        "cognitive_beliefs": "confirms_roman_will_pay_real_cost_for_truth",
        "knowledge_gained": "claire_bennett_received_rio_2024_archive_and_815pm_elevator_still"
      }
    },
    "npc_tarek": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "suite_1408",
        "age": 31,
        "role": "co_instructor_rival",
        "emotional": "brazen_mutinous -> scorched_earth_counterattack",
        "social_relational": "drops_loyalty_pretense_declares_open_war",
        "cognitive_beliefs": "suspects_roman_knows_something_about_alumni_list",
        "knowledge_gained": "hannah_is_pacific_monthly_journalist_recording_live"
      }
    },
    "npc_dennis": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "bootcamp_penthouse",
        "age": 27,
        "role": "lonely_engineer_student",
        "emotional": "guarded_dignified -> resolute_self_possessed",
        "psychological_defense": "script_confidence_cracked",
        "cognitive_beliefs": "realizes_hannah_saw_his_real_coffee_shop_growth",
        "social_relational": "chooses_autonomously_to_confront_gavin_and_tarek"
      }
    },
    "npc_valeria": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "bootcamp_penthouse",
        "age": 26,
        "role": "vip_host_former_rival_coach_ally",
        "emotional": "clinical_vigilance -> clipped_resentful_realism",
        "social_relational": "clean_professional_parting_with_hard_boundary",
        "knowledge_gained": "hannah_is_pacific_monthly_journalist_investigating_velvet",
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
    }
  },
  "fog_of_war_knowledge": {
    "npc_hannah": {
      "knows": [
        "Claire Bennett received an anonymous 11:18 PM Dropbox dump of 2024 Rio videos and payout sheets",
        "Tarek offered Claire an 8:00 AM Monday interview",
        "An 8:15 PM security still of her entering Roman's penthouse elevator was attached",
        "Claire gave her a 7:00 AM ultimatum before pulling her byline"
      ],
      "falsely_believes": [
        "Valeria herself may have leaked the elevator still to sabotage the piece"
      ],
      "hides": [
        "Cold knot of fear that one honest night might actually cost her the career she spent eight years building"
      ],
      "must_not_know": [
        "That Dante Morales bribed a night-shift security clerk behind Valeria's back"
      ],
      "nested_tom": [
        "Hannah believes Claire thinks Roman manipulated her into bed to bury the Rio story."
      ]
    },
    "npc_tarek": {
      "knows": [
        "His anonymous 11:18 PM email and 8:15 PM elevator still landed cleanly in Claire Bennett's inbox"
      ],
      "falsely_believes": [
        "Roman and Hannah are panicking blindly right now and have no way to trace the lobby clerk"
      ],
      "hides": [
        "The $500 Zelle payment to the lobby clerk went through Dante Morales's burner phone"
      ],
      "must_not_know": [
        "Roman already confessed the core Rio promoter story on Hannah's 10 AM tape"
      ],
      "nested_tom": [
        "Tarek believes Claire Bennett will grant him hero-whistleblower immunity at 8:00 AM."
      ]
    },
    "npc_dennis": {
      "knows": [
        "Landed safely back in San Jose"
      ],
      "falsely_believes": [
        "His story is safely protected under Hannah's first-name-only agreement"
      ],
      "hides": [
        "Feels genuinely hopeful for the first time in a year"
      ],
      "must_not_know": [
        "Hannah's byline—and his source protection—could be handed over to an aggressive New York metro reporter at 7:00 AM"
      ],
      "nested_tom": [
        "Dennis believes Hannah is editing a fair piece."
      ]
    },
    "npc_valeria": {
      "knows": [
        "Nothing yet about the midnight email to Claire Bennett"
      ],
      "falsely_believes": [
        "Her security team kept the floor clean all Sunday"
      ],
      "hides": [
        "Still worried about Tuesday's host compliance review"
      ],
      "must_not_know": [
        "One of her own night-shift clerks sold an 8:15 PM elevator still to Dante Morales, putting her casino directly in Pacific Monthly's crosshairs"
      ],
      "nested_tom": [
        "Valeria believes Roman and Hannah are done for the weekend."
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
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [],
  "recent_beats": [
    {
      "beat_id": 11,
      "timestamp": "2026-10-25T08:50:00Z",
      "scene_title": "Nine-Thirty Means Nine-Twenty",
      "player_input": "Time-skip eight hours and ten minutes to Sunday 8:50 AM in the sunlit bootcamp penthouse. I lay two bank cashier's checks for four thousand dollars each next to the Mirage Tower Suite 1408 slip on the glass table. When Dennis arrives early with coffee and Hannah walks in right behind him after spotting Gavin checking out toward the Annex, I tell Dennis he has zero obligation to play soldier and can stay upstairs if he wants. Then I turn straight to Hannah without reaching for the ring on her thumb: \"Don't wait until ten, Hannah. Walk into Suite fourteen-oh-eight with me at nine-twenty-five. Keep your recorder visible in your hand, not hidden. Let's see how Tarek's philosophy holds up under fluorescent lights when every man in that room can walk out with his four grand in cash.\"",
      "clean_script": "INT. BOOTCAMP PENTHOUSE - DAY\n\nBright Sunday desert light floods the glass table. Two crisp cashier's checks sit beside Valeria's penciled Suite 1408 slip. DENNIS sets down two cardboard coffees as HANNAH steps through the open doorway, digital recorder tucked visibly against her notebook, Roman's silver ring sliding loosely on her thumb.\n\nHANNAH\nYour friend Gavin just dragged a garment bag through the Mirage lobby heading toward the Annex elevators. Figured you'd want forty minutes' notice before ten o'clock turns into a ghost town.\n\nRoman points once at the cashier's checks without touching them, nodding calmly to Dennis before looking straight at Hannah.\n\nROMAN\nDon't wait until ten, Hannah. Walk into Suite fourteen-oh-eight with me at nine-twenty-five. Keep your recorder visible in your hand, not hidden. Let's see how Tarek's philosophy holds up under fluorescent lights when every man in that room can walk out with his four grand in cash.\n\nHannah stops three paces from the glass table. She turns the silver ring once around her thumb, her expression sharpening into cool reporter scrutiny.\n\nHANNAH\nHold on, Roman. That sounds awfully clean. Too clean. You want me walking through Tarek's doorway waving a Pacific Monthly press lanyard like a sheriff's badge so his alumni scatter before he finishes his slide deck?\n\nShe sets her canvas tote firmly on a dining chair and lifts the slim silver recorder two inches off the table.\n\nHANNAH\nLet's get one boundary straight while the ring's still on my hand. I am not your hired prosecutor. If I walk into Suite fourteen-oh-eight with you at nine-twenty-five, I'm giving Tarek and Gavin the exact same open microphone I'm giving you. And if Tarek has receipts on the old Velvet playbook that make you look worse than him, they go straight into the draft. Still want me in the elevator?\n\nBefore the silence stretches, Dennis tears the cardboard lid off his coffee, looking steadier than he has all weekend.\n\nDENNIS\nI'm coming down to fourteen-oh-eight too. Not to defend Velvet, Roman. Gavin dropped a message in our group chat at seven a.m. calling me a gullible mark who fell for your therapy act. I'm not hiding upstairs while a guy from Denver writes my story for me.\n\nHannah glances at Dennis with a brief, genuine nod, then looks back at Roman, checking the wall clock: 8:56 AM.\n\nHANNAH\nHe's ready. Your checks are on the glass. If we walk into that suite, Roman, nobody gets to edit what comes out of Tarek's mouth. Your call."
    },
    {
      "beat_id": 12,
      "timestamp": "2026-10-25T09:26:00Z",
      "scene_title": "The Fifty-Percent Curtain",
      "player_input": "At 9:26 AM I push open the unlocked door of Suite 1408 with Dennis beside me and Hannah holding her red-lit recorder in full view. I walk past Tarek's whiteboard, place Gavin's $4,000 cashier's check and refund slip in front of Gavin, and establish an open-book refund mirror in front of the room: \"Skip the bank dispute, Gavin. Sign that sheet and take your four grand right now. Same for anyone else, or come upstairs at ten for free with zero upsells. Before you pick a room, ask Tarek one question on tape: what percentage of today's three-grand Mastermind pitch goes straight to Dante Morales behind the coffee urn?\"",
      "clean_script": "INT. SUITE 1408, MIRAGE TOWER ANNEX - DAY\n\nFluorescents hum over folding chairs and black binders. TAREK freezes beside a whiteboard reading 'APEX SOCIAL - ZERO FLUFF.' Five alumni, including Phoenix CPA MARCUS (34), turn as Roman enters with Dennis and Hannah, her red recorder light glowing visibly. DANTE MORALES (38) straightens behind the coffee urn.\n\nRoman places a cashier's check and refund slip in front of GAVIN.\n\nROMAN\nSkip the bank dispute, Gavin. Sign that sheet and take your four grand right now. Same for anyone else, or come upstairs at ten for free with zero upsells. Before you pick a room, ask Tarek one question on tape: what percentage of today's three-grand Mastermind pitch goes straight to Dante Morales behind the coffee urn?\n\nDante sets a coffee carafe down sharply with a slick promoter grin.\n\nDANTE\nEasy, gentlemen. Standard venue underwriting and VIP hospitality access. Nothing hidden about paying for Strip tables.\n\nMarcus flips his binder shut, squinting at Dante's gold watch.\n\nMARCUS\nI'm a CPA, Tarek. Venue underwriting isn't fifty percent of a three-grand upsell. You emailed us claiming Roman got greedy. Did you actually rent our inbox to a club promoter?\n\nTarek locks onto Hannah's Pacific Monthly lanyard and red recorder light, grinning viciously.\n\nTAREK\nLook what Saint Roman dragged in, guys. A magazine reporter! Tell me, sweetheart, did Roman mention why he's handing out refunds like Mother Teresa?\n\nHannah keeps the recorder aimed evenly between both men.\n\nHANNAH\nHannah Cole, Pacific Monthly. You're on the record, Tarek. Did you promise Dante fifty percent of today's upsells, and what are you saying Roman left out?\n\nTAREK\nYeah, Dante fronts rooms and takes a cut, that's Vegas! At least I don't lie about the invoice! Ask Roman about March twenty twenty-four at the Rio, Ms. Cole! Ask who signed booth invoices for hired club girls to laugh at his students' openers so they'd swipe six grand for Platinum Tier! He pocketed eighty percent and now wants to burn my half down and call it enlightenment!\n\nTwo alumni grab their jackets and bolt into the hallway. Gavin lifts the four-thousand-dollar check between two fingers, staring from Tarek to Roman.\n\nGAVIN\nIs that true about Rio, Roman? I came down here thinking at least one guy in this company wasn't bullshitting me.\n\nDennis meets Gavin's gaze cleanly, nodding toward the hall.\n\nDENNIS\nBring your check upstairs at ten, Gavin. Ask him on her recorder. If he lies, cash it.\n\nHannah lowers her recorder two inches, unforgiving on Roman.\n\nHANNAH\nNine-thirty-five, Roman. Five minutes until your room opens. You heard the question on my tape."
    },
    {
      "beat_id": 13,
      "timestamp": "2026-10-25T10:08:00Z",
      "scene_title": "The Tape on the Glass",
      "player_input": "At 10:08 AM back around the sunlit penthouse glass table—with Dennis, Marcus, Gavin still holding his unsigned $4,000 check, and Hannah's digital recorder glowing two inches from my untouched silver ring—I don't touch the ring, don't blame Dante, and don't soften March 2024. I look straight at Gavin and Hannah's open mic: \"Tarek didn't invent Rio, Gavin. In March twenty twenty-four I let Dante pack a VIP booth with paid promoters so three nervous guys would feel like kings for forty minutes and upgrade to Platinum. I fired Dante the next week because the bill made me sick, not because I was a saint—I still kept the eighty percent split and the shiny blazer for two more years. That's the invoice you're looking at, Hannah. And Dennis, I'm not asking you to defend me. Just tell Gavin in your own words what actually happened at the coffee shop yesterday.\"",
      "clean_script": "INT. BOOTCAMP PENTHOUSE - DAY\n\nMorning sun cuts across the glass table. Hannah's silver recorder glows red beside Roman's untouched silver ring. GAVIN holds his $4,000 cashier's check flat against the glass; MARCUS listens with folded forearms beside DENNIS.\n\nROMAN\nTarek didn't invent Rio, Gavin. In March twenty twenty-four I let Dante pack a VIP booth with paid promoters so three nervous guys would feel like kings for forty minutes and upgrade to Platinum. I fired Dante the next week because the bill made me sick, not because I was a saint. I still kept the eighty percent split and the shiny blazer for two more years. That's the invoice you're looking at, Hannah. And Dennis, I'm not asking you to defend me. Just tell Gavin in your own words what actually happened at the coffee shop yesterday.\n\nNobody speaks for three seconds. Hannah glances down at the untouched silver band beside her microphone, then slowly lowers her pen onto her closed notebook.\n\nHANNAH\nThat's on the record, Roman. Every word of it. No off-the-record cleanups later.\n\nDennis leans his elbows lightly on the glass, looking directly across at Gavin rather than at Hannah's recorder.\n\nDENNIS\nI didn't stay because Roman's a hero, Gavin. Friday night I ran Tarek's memorized opener and felt like a burglar standing in my own shoes. Yesterday afternoon I walked into a strip-mall coffee shop with zero lines, talked to a woman about broken stereo receivers for twelve minutes, and didn't ask for her number once. First time all year I didn't feel like I was grading myself out of ten. That's all I came to Vegas for.\n\nGavin looks down at the blue bank check under his knuckles. He exhales a short, dry laugh and taps the corner of the paper once.\n\nGAVIN\nI'm still keeping the check, Roman. I didn't fly out from Denver to unpack my feelings over stereo amps, and hearing you ran rigged booths in twenty twenty-four means I'm done paying Velvet four grand.\n\nGavin slides the signed refund receipt back across the glass, then nods once toward Dennis.\n\nGAVIN\nSorry about the group chat text this morning, Dennis. You're not a mark. And Roman? At least you finally told the truth before the bank had to drag it out of you.\n\nGavin stands, shoulders his garment bag, and heads cleanly out the front door. Marcus stays seated, tapping one finger against his folded Phoenix business card.\n\nMARCUS\nWell, that just cost you four thousand dollars, Roman. Also the first honest forty minutes I've seen in this industry in six years. If you rebuild whatever comes after Velvet without the nightclub theater, send me the syllabus.\n\nHannah reaches out and presses the silver stop button on her digital recorder with an audible click. She leaves Roman's silver ring resting on the glass between them.\n\nHANNAH\nTape's stopped, Roman. You just handed me the cleanest confession in Clark County, and probably gutted your own business doing it."
    },
    {
      "beat_id": 14,
      "timestamp": "2026-10-25T13:15:00Z",
      "scene_title": "The Final Ledger",
      "player_input": "Time-skip three hours and seven minutes to Sunday 1:15 PM after Dennis and Marcus have left for the airport and empty coffee cups clutter the glass table. When Valeria steps into the penthouse carrying a casino security slip while Hannah finishes zipping her canvas tote by the window, I sign Gavin's final refund log, hand Valeria Tarek's pirated alumni blast alongside Dante's Suite 1408 receipt, and lay the end of the old business flat on the glass: \"There's everything your legal team needs to keep Dante Morales off your floor permanently without dragging Velvet into court, Valeria. And I'm not booking November or December nightclub bootcamps. I'm shutting down the four-thousand-dollar floor circus for good. Tell me what security picked up when they walked Tarek out.\"",
      "clean_script": "INT. BOOTCAMP PENTHOUSE - DAY\n\nAfternoon glare slants across empty espresso cups and torn syllabus sheets. HANNAH zips her canvas tote near the glass terrace wall, Roman's silver ring resting in her palm. VALERIA stands crisp in a black blazer and dark sunglasses, holding a carbon-copy casino security slip.\n\nRoman slides Tarek's printed email header and Dante's Suite 1408 receipt neatly across the glass table toward Valeria.\n\nROMAN\nThere's everything your legal team needs to keep Dante Morales off your floor permanently without dragging Velvet into court, Valeria. And I'm not booking November or December nightclub bootcamps. I'm shutting down the four-thousand-dollar floor circus for good. Tell me what security picked up when they walked Tarek out.\n\nValeria slides her sunglasses down an inch, glancing from the torn syllabus sheets over to Hannah by the window, then back to Roman.\n\nVALERIA\nShutting it down. Just like that. Do you have any idea what two winter cohorts were worth in VIP bottle minimums, Roman? Virtue doesn't cover a fourteen-thousand-dollar monthly penthouse lease, and it sure doesn't cover my fourth-quarter host numbers.\n\nShe folds Dante's receipt cleanly into her blazer pocket and taps the carbon security slip onto the glass.\n\nVALERIA\nMy Annex supervisor marched Dante and Tarek to the taxi curb at nine-fifty. Dante kept his mouth shut. Your ex-partner didn't. Right in front of the elevator guard, Tarek shouted that he's uploading everything from a March twenty twenty-four Rio drive straight to Pacific Monthly's senior editor in New York by tonight.\n\nHannah stops zipping her tote, turning smoothly from the glass wall.\n\nHANNAH\nClaire Bennett. If Tarek sends raw Rio video to Claire's inbox, she won't wait until Tuesday's editorial meeting. She'll pull the fact-check desk in by seven a.m. tomorrow.\n\nValeria fixes Hannah with a flat, measured stare over the top of her frames.\n\nVALERIA\nGood. Then you understand why I'm standing here instead of pouring champagne downstairs, Ms. Cole. I did my half of your little diner pact. Dante's banned, your source Dennis flew home smiling, and I kept security out of your interview. Keep my lounge's name out of New York's mouth, or Monday noon still stands.\n\nValeria turns back to Roman, lingering half a second at the foyer threshold, her tone softening by a single unsentimental degree.\n\nVALERIA\nFor what it's worth, Roman, you looked less tired in that diner than you've looked in two years. Still think you're crazy for torching the golden goose. Don't call me if the rent bounces.\n\nThe heavy penthouse door clicks shut behind Valeria. Sunlight hums quietly over thirty empty floors. Hannah walks slowly back to the glass table and sets her canvas tote down beside the silver ring.\n\nHANNAH\nMy flight to San Francisco isn't until tomorrow afternoon, Roman. My editor's inbox is quiet until tonight, your business is officially in pieces, and I haven't eaten real food since breakfast. You want to order Chinatown noodles and stop pretending we're still in a conference room?"
    },
    {
      "beat_id": 15,
      "timestamp": "2026-10-25T21:40:00Z",
      "scene_title": "Nothing on the Table",
      "player_input": "Time-skip eight hours and twenty-five minutes to Sunday 9:40 PM in the quiet, dimly lit penthouse thirty floors above the Strip. Empty Chinatown noodle boxes sit cold on the marble island; Hannah is barefoot by the tall terrace glass rolling my silver ring across her knuckles with the last inch of red wine. I walk over beside the glass without touching the ring or crowding her space, offering zero frame and zero pull-away games: \"Your recorder's been off for eight hours, Hannah, and my old business is half-dismantled on that table. If you're still standing in my living room at nine-forty on a Sunday night, it isn't for one more quote about Dennis. Set the ring on the sill if you want me to call you a cab downstairs. Keep it off the board if you want to stay until morning with nothing left to win.\"",
      "clean_script": "INT. BOOTCAMP PENTHOUSE - NIGHT\n\nStrip neon washes amber and violet across the tall glass thirty floors up. Cold Chinatown noodle cartons sit on the dark marble island. HANNAH stands barefoot near the window, swirling the last inch of Pinot Noir while turning Roman's hammered silver ring slowly across her knuckles.\n\nRoman stops two feet away beside the glass, hands loose at his sides, leaving the ring untouched.\n\nROMAN\nYour recorder's been off for eight hours, Hannah, and my old business is half-dismantled on that table. If you're still standing in my living room at nine-forty on a Sunday night, it isn't for one more quote about Dennis. Set the ring on the sill if you want me to call you a cab downstairs. Keep it off the board if you want to stay until morning with nothing left to win.\n\nHannah sets her wine glass down on the travertine ledge. She looks out at the desert highway lights for two quiet beats, then turns fully toward him, mouth curving in dry, unhurried honesty.\n\nHANNAH\nYou know what staying tonight actually costs me, Roman? Tomorrow at nine a.m. I have to call Claire Bennett in New York, file a conflict-of-interest disclosure, and probably watch my favorite draft of the year get handed to another writer on the culture desk.\n\nShe takes one slow step closer until the warmth of her sleeve brushes his forearm, lifting the heavy silver band between thumb and forefinger.\n\nHANNAH\nHalf the men in this town spend four thousand dollars trying to manufacture twenty seconds of tension in a loud room. And here we are thirty floors up with cold lo mein, a dead business, and zero lines left, and I still haven't reached for my coat.\n\nInstead of placing the ring on the window sill, Hannah reaches past his wrist and sets the silver band cleanly on the glass coaster beside the lamp, completely off the board.\n\nHANNAH\nNo toggle switch tonight. No ring rule, no reporter notebook, no counting points.\n\nShe closes the last few inches between them, resting her open palm flat against the cotton collar at his collarbone. Her voice drops low, steady, and completely unperformed.\n\nHANNAH\nThen stop talking like you're still negotiating a room, Roman, and come here.\n\nHer fingers curl lightly into his shirt collar as she tilts her chin up to meet him. One touch of her left hand clicks the brass terrace lamp dark, leaving only the soft gold glow of the distant Strip across their silhouettes as the last inch between them disappears.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 16,
      "timestamp": "2026-10-25T23:55:00Z",
      "scene_title": "The New York Timestamp",
      "player_input": "Fade in two hours and fifteen minutes later, Sunday 11:55 PM, in the quiet amber glow of the penthouse bedroom. I walk back from the kitchen with two glasses of cold water, hand one to Hannah where she sits tucked on the window bench in my charcoal cotton shirt, and sit on the edge of the mattress opposite her without glancing at her buzzing phone on the nightstand: \"Water's cold. Tell me straight before you look at that screen: are you already dreading the nine a.m. disclosure call to New York, or does a quiet room in Vegas feel worth the price of the ticket for once?\"",
      "clean_script": "FADE IN:\n\nINT. PENTHOUSE BEDROOM - NIGHT\n\nStrip neon casts pale amber slats across rumpled white linen. HANNAH sits tucked on the low window bench wearing Roman's oversized charcoal cotton shirt, knees drawn up against the cool desert glass. Her phone vibrates three rapid times on the nightstand.\n\nRoman hands her a glass of cold water without looking at the lit screen and sits on the mattress edge opposite her.\n\nROMAN\nWater's cold. Tell me straight before you look at that screen: are you already dreading the nine a.m. disclosure call to New York, or does a quiet room in Vegas feel worth the price of the ticket for once?\n\nHannah takes a slow sip, resting the cool glass against her knee, a soft, unguarded smile warming her voice.\n\nHANNAH\nAsk me again after Claire yells at me for twenty minutes, Halek. Right now? Worth every dime. Weirdest part is I don't even feel like taking notes.\n\nHer phone buzzes twice more across the walnut nightstand. Hannah exhales lightly, reaches over, and lifts the glowing screen.\n\nHer posture stiffens an inch. The pale blue light flattens across her face as her thumb scrolls down a forwarded email from CLAIRE BENNETT.\n\nHANNAH\nRoman. Don't move. That's Claire. Subject line says 'URGENT - Rio 2024 Payout Ledger and Source Conflict.' Timestamped eleven-eighteen tonight from an anonymous Dropbox account.\n\nShe scrolls one thumb-width further and goes dead still, setting her water glass cleanly down onto the window sill.\n\nHANNAH\nHe didn't just send the Rio videos and promoter wire sheets, Roman. Tarek offered Claire an on-the-record interview at eight a.m. tomorrow. And attached at the bottom of Claire's email is a high-res security camera still of me stepping into your penthouse elevator at eight-fifteen tonight carrying takeout and wine.\n\nHannah turns fully toward Roman in the amber bedroom light, her journalist focus snapping back into cold, crystalline clarity.\n\nHANNAH\nClaire's note says call her at seven a.m. before she pulls my byline and hands the whole Velvet investigation to the metro desk. Now listen to me carefully, Roman. That elevator frame came straight off a casino-side security feed. Tarek got escorted off property at nine-fifty this morning. So either Valeria didn't walk away clean, or Tarek bought somebody on her floor.\n\nShe sets the glowing phone face up on the white linen between them, the grainy elevator still staring up into the dim room.\n\nHANNAH\nSeven hours until Claire calls, eight hours until Tarek goes on the record. No silver ring on the table this time, Roman. Tell me who leaked that camera still, and tell me what's actually on those fourteen gigabytes from Rio before my career goes up in smoke with yours."
    }
  ]
}
```
