# Subagent Rollout Handoff Pack — Chunk 02

- **Scenario:** `vegas_seduction_subculture` — *The Velvet Routine*
- **Beat Window:** Beat `9` → Beat `16` (`8` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-10-24T23:52:00Z` (Saturday, Oct 24, 2026 — 11:52 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `8` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `8` JSON beats to `chunk_02_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `03`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 8)

```json
{
  "scenario_id": "vegas_seduction_subculture",
  "next_beat_id": 9,
  "current_clock_iso": "2026-10-24T23:52:00Z",
  "current_day_label": "Saturday, Oct 24, 2026 — 11:52 PM UTC",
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
      "intensity_driver": "gavin_chargeback_plus_press_exposure_crisis",
      "collision_warnings": [
        "npc_tarek: collides with trg_velvet_audit_clock",
        "npc_dennis: collides with trg_velvet_audit_clock"
      ]
    },
    {
      "trigger_id": "trg_hannah_tell_tracker",
      "name": "Journalist Micro-Routine Detector",
      "status": "suppressed",
      "targets": [
        "npc_hannah"
      ],
      "alert": "TIMER_DUE (25.18h >= 8.0h)",
      "condition": "Because Hannah spent two weeks studying Mystery-style workshop transcripts before arriving, any time Roman slips back into a canned neg, false time-constraint, or rehearsed compliance test, her warmth drops two notches and she logs the exact technique mentally for her expose.",
      "exceptions": [
        "Disarms only when Roman risks genuine uncalculated self-disclosure"
      ],
      "hard_invariants": [
        "Hannah is sharply perceptive and emotionally attracted only when she senses the real man underneath the costume"
      ],
      "intensity_driver": "disarmed_by_honesty_hard_editorial_invariant_stated_aloud",
      "collision_warnings": [
        "npc_hannah: collides with trg_silver_ring_anchor"
      ]
    },
    {
      "trigger_id": "trg_silver_ring_anchor",
      "name": "The Silver Ring Tell-Inversion Anchor",
      "status": "active",
      "targets": [
        "npc_hannah",
        "npc_valeria"
      ],
      "alert": "TIMER_TICKING (0.0h / 6.0h)",
      "condition": "While Hannah holds or watches the flat silver ring, Roman is barred from stage techniques and she reciprocates by auditing both his tells and her own candor; if Roman touches the ring, stage craft resumes; third-party interruptions snap her back to reporter distance.",
      "exceptions": [
        "Fails immediately if Roman touches the ring to dodge a direct business or money question",
        "Third-party venue interruptions suspend warmth until privacy returns"
      ],
      "hard_invariants": [
        "Hannah retains complete editorial autonomy and will burn the story if she catches him faking vulnerability"
      ],
      "intensity_driver": "maximum_unscripted_trust_wager",
      "collision_warnings": [
        "npc_hannah: collides with trg_hannah_tell_tracker",
        "npc_valeria: collides with trg_velvet_audit_clock"
      ]
    },
    {
      "trigger_id": "trg_velvet_audit_clock",
      "name": "The 24-Hour Refund and Client-List Tripwire",
      "status": "active",
      "targets": [
        "npc_tarek",
        "npc_dennis",
        "npc_valeria"
      ],
      "alert": "TIMER_TICKING (0.0h / 14.0h)",
      "condition": "Public wager binds Tarek 20% split vs Sunday lead podium to Dennis refund decision before dinner and Sunday noon; simultaneously, Roman public praise of Tarek database loyalty spikes Tarek paranoia, pressuring him to accelerate his stolen-list coup prematurely or lose the cohort.",
      "exceptions": [
        "Suspended during public lounge floor hours while Valeria house security monitors the room"
      ],
      "hard_invariants": [
        "Dennis trusts only whichever coach treats him as a capable adult rather than a broken mark"
      ],
      "intensity_driver": "coup_launched_930am_counter_workshop_and_gavin_chargeback",
      "collision_warnings": [
        "npc_tarek: collides with trg_status_mirror",
        "npc_dennis: collides with trg_status_mirror",
        "npc_valeria: collides with trg_silver_ring_anchor"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_roman": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "vegas_diner",
        "emotional": "cool_restless",
        "reputation_score": "top_coach",
        "knowledge_gained": "hannah_writing_pacific_monthly_feature_and_has_apex_social_llc_filing"
      }
    },
    "npc_hannah": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "lobby_taxi_portico",
        "age": 29,
        "role": "investigative_journalist_poker_writer",
        "emotional": "candid_conflicted -> committed_on_record",
        "cover_story": "writing_strip_nightlife_piece",
        "social_relational": "accepts_sunday_10am_penthouse_invitation",
        "cognitive_beliefs": "drops_belief_that_roman_is_completely_hollow"
      }
    },
    "npc_tarek": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "bootcamp_penthouse",
        "age": 31,
        "role": "co_instructor_rival",
        "emotional": "cornered_paranoid -> brazen_mutinous",
        "social_relational": "drops_loyalty_pretense_declares_open_war",
        "cognitive_beliefs": "suspects_roman_knows_something_about_alumni_list"
      }
    },
    "npc_dennis": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "vegas_diner",
        "age": 27,
        "role": "lonely_engineer_student",
        "emotional": "defiant_skeptical -> panicked_loyal",
        "psychological_defense": "script_confidence_cracked",
        "cognitive_beliefs": "suspects_instructors_are_split_on_method",
        "social_relational": "commits_loyalty_to_roman_deletes_chargeback"
      }
    },
    "npc_valeria": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "vegas_diner",
        "age": 26,
        "role": "vip_host_former_rival_coach_ally",
        "emotional": "sharp_controlled_fury -> stunned_alarmed",
        "social_relational": "offers_exclusivity_pact_against_tarek",
        "knowledge_gained": "hannah_is_pacific_monthly_journalist_investigating_velvet"
      }
    },
    "obj_silver_ring": {
      "entity_type": "object",
      "state": {
        "spatial_location": "on_hannah_cocktail_napkin",
        "function": "peacocking_conversational_anchor",
        "ownership_possession": "roman_left_hand -> npc_hannah_custody"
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
        "cohesion": "united -> fractured_split_between_coaches",
        "alert_level": "crisis_split_and_press_exposure",
        "resources": "gavin_4000_chargeback_initiated"
      }
    },
    "obj_llc_filing": {
      "entity_type": "object",
      "state": {
        "spatial_location": "vegas_diner_booth_table",
        "functional_or_digital_state": "exposed_between_roman_and_hannah"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_hannah": {
      "knows": [
        "Roman invited her on the record at 10 AM Sunday",
        "Tarek just launched a 9:30 AM counter-workshop using stolen alumni emails",
        "Gavin filed a $4,000 chargeback",
        "Dennis deleted his dispute tab because Roman's unscripted coaching actually worked",
        "Valeria now knows she writes for Pacific Monthly"
      ],
      "falsely_believes": [
        "Valeria will pressure Roman into immediately cancelling tomorrow's open-mic invite"
      ],
      "hides": [
        "She has zero intention of humiliating Dennis in print; she sees Dennis as the human heartbeat of the story"
      ],
      "must_not_know": [
        "How many alumni have actually RSVP'd to Tarek's 9:30 AM suite so far"
      ],
      "nested_tom": [
        "Hannah believes Dennis thinks she is there to mock him like she mocked his opener at the bar."
      ]
    },
    "npc_tarek": {
      "knows": [
        "Four alumni already RSVP'd to his 9:30 AM suite",
        "Gavin's bank dispute is submitted"
      ],
      "falsely_believes": [
        "Roman is still clueless at a diner with a tourist from the bar"
      ],
      "hides": [
        "He promised Dante Morales half of Sunday's upsell revenue to pay for the suite"
      ],
      "must_not_know": [
        "Hannah is a Pacific Monthly journalist",
        "Dennis warned Roman and stayed loyal",
        "Valeria is furious over the lounge name usage"
      ],
      "nested_tom": [
        "Tarek believes Roman will wake up at 9 AM to an empty roster."
      ]
    },
    "npc_dennis": {
      "knows": [
        "Gavin filed a chargeback",
        "Tarek launched a 9:30 AM coup seminar",
        "The woman who caught his opener last night is Hannah Cole, a magazine writer sitting in Roman's booth"
      ],
      "falsely_believes": [
        "His humiliating bar failure might end up printed under his real name in a national magazine"
      ],
      "hides": [
        "Sudden spike of dread after feeling genuinely proud of himself just an hour ago"
      ],
      "must_not_know": [
        "Roman invited Hannah specifically so she could see Dennis's real unscripted growth"
      ],
      "nested_tom": [
        "Dennis believes Hannah remembers him only as the nervous guy reciting a canned line."
      ]
    },
    "npc_valeria": {
      "knows": [
        "Hannah Cole is a staff writer for Pacific Monthly",
        "Tarek blasted the alumni list using Velvet and her lounge's reputation for a 9:30 AM rival seminar",
        "Gavin initiated a $4,000 chargeback"
      ],
      "falsely_believes": [
        "Roman carelessly walked into a journalist trap while distracted by attraction"
      ],
      "hides": [
        "She hasn't fully closed the door on cutting Roman loose if press blowback threatens her casino job"
      ],
      "must_not_know": [
        "Roman intentionally invited Hannah to sit on the record knowing who she was"
      ],
      "nested_tom": [
        "Valeria believes Roman thinks she came here purely out of loyalty rather than self-preservation over her casino floor."
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [],
  "recent_beats": [
    {
      "beat_id": 3,
      "timestamp": "2026-10-23T22:41:00Z",
      "scene_title": "The Silver Ring Wager",
      "player_input": "I twist the heavy silver ring off my left hand, set it flat on top of her cocktail napkin between us, and establish an explicit truth toggle: if I ever touch the ring, I am allowed to run a stage technique; while it stays in her custody, neither of us hides behind a practiced angle. I look her in the eye and say: \"Keep the prop. You want to know why I watched the clock? Because I've got three lonely men upstairs paying four grand apiece to learn how to sound like me, and half the time I can't stand the sound of my own voice by midnight. Now tell me what you're really taking notes for.\"",
      "clean_script": "INT. LOUNGE BAR - NIGHT\n\nThe hammered silver band lands on the cocktail napkin with a dull metallic clink.\n\nROMAN\nKeep the prop. You want to know why I watched the clock? Because I've got three lonely men upstairs paying four grand apiece to learn how to sound like me, and half the time I can't stand the sound of my own voice by midnight. Now tell me what you're really taking notes for.\n\nHannah stares down at the ring. Slowly, she lifts it between thumb and forefinger, testing its weight like a clay casino chip.\n\nHANNAH\nThat's a clever leash, Roman. Hand the skeptic the toggle switch so she starts policing her own honesty right alongside yours.\n\nStill, the tight ridge between her brows eases. She tucks the felt-tip pen completely inside her coat pocket.\n\nHANNAH\nFair trade, though. You didn't spin the watch check into a compliment, and you didn't flatter me to change the subject. So here's the unvarnished version: I write long pieces about what people buy in this town when they're tired of being invisible. Poker players buy math. Your guys buy a louder jacket and a script. And I wanted to see whether the man selling the armor actually lives inside it.\n\nShe sets the silver ring flat beside her glass, leaning two inches closer over the walnut.\n\nHANNAH\nTell me honestly, ring flat on the wood: when was the last time you sat across from a woman without quietly scoring yourself out of ten?\n\nA shimmer of emerald silk cuts between the barstools. VALERIA (26) rests one manicured hand on the brass rail beside Roman's elbow, smiling brightly down at Hannah.\n\nVALERIA\nMy favorite illusionist. Still turning tables in ninety seconds like the Rio weekend, or are we doing the reformed monk act tonight?\n\nHannah's posture straightens an inch. Her fingers close cleanly over the silver ring on the napkin.\n\nHANNAH\nThe Rio weekend. That sounds like a chapter I missed.\n\nVALERIA\nOh, nothing printed in polite company. Roman, darling, I need ninety seconds at the booth rail before midnight. Your junior partner made an interesting friend near the valet elevator at eight, and I'd hate to charge the wrong tab.\n\nHannah slips off the leather stool, holding Roman's silver ring pinched visibly between two fingers.\n\nHANNAH\nGo handle your booth tab, maestro. Looks like your evening has more moving parts than your brochure."
    },
    {
      "beat_id": 4,
      "timestamp": "2026-10-23T22:48:00Z",
      "scene_title": "What Tarek Took",
      "player_input": "I don't reach for the silver ring. I tell Hannah quietly: \"Hold it until tomorrow. You'll know if I come collect it for the metal or the company.\" Then I walk with Valeria to the edge of the VIP booth, angling my shoulder toward the terrace stairs in case anyone is still watching, and press her straight: \"You didn't come down from the booth just to sabotage my bar seat. Who was Tarek talking to near the valet elevator at eight, and what did he promise them?\"",
      "clean_script": "INT. VIP BOOTH ALCOVE - NIGHT\n\nCrimson velvet banquettes hug the dark corner behind a velvet rope. Roman's words hang between them as Hannah's silhouette moves slowly toward the lobby archway, silver ring slipping onto her thumb.\n\nROMAN\nHold it until tomorrow. You'll know if I come collect it for the metal or the company.\n\nSeconds later inside the VIP alcove, Roman angles his back toward the mezzanine stairs.\n\nROMAN\nYou didn't come down from the booth just to sabotage my bar seat. Who was Tarek talking to near the valet elevator at eight, and what did he promise them?\n\nValeria laughs once, sliding a leather check presenter across the black marble table.\n\nVALERIA\nRelax, Roman. I only poked your brunette to see if you were working a weekend mark or actually catching feelings on company time. Giving away the Santa Fe ring answered that pretty fast.\n\nShe pours two fingers of sparkling water, glances past the velvet rope to make sure the aisle is clear, then drops her voice.\n\nVALERIA\nDante Morales. Remember him? The Scottsdale promoter you cut loose last winter for stuffing undercover club girls into your afterparties. At eight-ten tonight, Tarek met Dante by the service elevator behind valet. Handshake took ten seconds, and Tarek had a matte-black thumb drive clipped to his key ring. He never brings drives to floor nights.\n\nValeria taps the frosted rim of her glass.\n\nVALERIA\nAlso, your engineer kid with the bad posture just rode the escalator down looking ready to call Visa fraud protection. Tarek spent the whole walk talking into his ear like a bereavement counselor.\n\nAcross the main lounge aisle, Hannah pauses near the marble column by the lobby doors. She sees Roman and Valeria leaning close inside the crimson booth, turns the silver ring once on her thumb, and steps out into the taxi portico.\n\nVALERIA\nHere's my price for telling you before Monday, Roman. You sign your November and December cohorts exclusively to my lounge rooms, and I make sure Dante Morales and Tarek never get a comped table inside this casino. Otherwise, I'm a host, not a priest. Whoever brings the four-thousand-dollar tabs gets the velvet rope.\n\nShe holds up a heavy gold pen over the venue booking slip.\n\nVALERIA\nOh, and one free warning about your ring-keeper? She wasn't drinking, she refused a comped tab, and she looked straight past the velvet rope like she was counting exits. Make sure you know whose story you're standing in before tomorrow morning."
    },
    {
      "beat_id": 5,
      "timestamp": "2026-10-24T10:15:00Z",
      "scene_title": "The Morning Debrief Trap",
      "player_input": "Time-skip to Saturday 10:15 AM at the off-Strip bootcamp penthouse for the morning debrief. Before Tarek can spin last night's floor results, I spread the printed student feedback sheets across the glass table, slide Dennis's blank page aside, and announce a live Saturday rule change in front of Tarek, Dennis, and Gavin: no canned openers today, and any student who holds one genuine ten-minute conversation without a rehearsed line earns one-on-one afternoon coaching. Then I turn to Tarek with warm public praise: \"Tarek's been loyal enough to guard our entire alumni database like Fort Knox. So let's put real skin on Saturday, Tarek: if Dennis asks for a refund before dinner tonight, you take lead instructor tomorrow. If he doesn't, I take your twenty percent split on this weekend's roster. Shake on it in front of the room.\"",
      "clean_script": "INT. BOOTCAMP PENTHOUSE - DAY\n\nHarsh Nevada sunlight cuts through floor-to-ceiling blinds onto a long glass table. Printed feedback sheets fan across the glass. DENNIS sits upright in a rumpled flannel; GAVIN (30), crisp polo and anxious grin, taps a highlighter. TAREK holds an espresso cup beside the whiteboard.\n\nROMAN\nTarek's been loyal enough to guard our entire alumni database like Fort Knox. So let's put real skin on Saturday, Tarek: if Dennis asks for a refund before dinner tonight, you take lead instructor tomorrow. If he doesn't, I take your twenty percent split on this weekend's roster. Shake on it in front of the room.\n\nTarek sets his espresso cup onto the glass saucer a fraction too hard. Ceramic rings sharply across the quiet room.\n\nTAREK\nGuard the database. Cute phrasing, Roman. And cute timing to throw out the whole syllabus right after you struck out downstairs.\n\nTarek turns straight to Gavin and Dennis, gesturing at the whiteboard.\n\nTAREK\nLet's be adults about what happened last night. Roman went down to that bar to prove he didn't need routines. He took off his own ring, handed it over, didn't get a phone number, and got rescued by a VIP host. Now he wants you guys doing unstructured coffee chats like it's a book club. You paid four grand for repeatable mechanics, not vibes.\n\nGAVIN\nHonestly? Tarek's drill got me talking to two girls near the craps table for four minutes. I'd rather have lines that work than stare at my shoes.\n\nDennis leans forward, flattening his blank feedback sheet against the glass.\n\nDENNIS\nI didn't pay four grand to feel like a telemarketer in a loud shirt, Tarek. Last night that woman at the bar laughed at my opener before I finished the second sentence. And you didn't ask why it broke. You just told me to say it louder.\n\nTAREK\nBecause volume cures nerves, Dennis. Ask Gavin. Nobody writes a love story on approach number one.\n\nDENNIS\nI'm not asking for a love story. I'm asking how to talk to another adult for ten minutes without feeling like a fraud. If Roman's putting real money on me doing that without a script today, fine. I'll try the coffee shop. And if it's still nonsense by six o'clock, I'm filing the chargeback anyway.\n\nTarek stares at Dennis for two beats, then slides his right hand out from his blazer pocket, brushing the fabric flat over his hidden key ring, and extends his palm across the glass table toward Roman.\n\nTAREK\nDeal. Twenty percent against Sunday's podium. Just remember you set the clock, Roman. Six o'clock tonight.\n\nGavin looks uneasily between the two instructors as the handshake locks.\n\nGAVIN\nWait. Are we still doing the afternoon casino walk, or are you two splitting the weekend right here?"
    },
    {
      "beat_id": 6,
      "timestamp": "2026-10-24T11:05:00Z",
      "scene_title": "The Canary in the Roster",
      "player_input": "After sending Dennis and Gavin down to the strip-mall coffee shop for their unscripted ten-minute conversation drill, I step beside Tarek at the penthouse kitchenette espresso bar, hold up my phone showing the 9:40 AM bounce alert from a seeded dummy contact ('Arthur Kowalski - VIP Alumni') I planted in our master CRM six months ago, and say calmly: \"Funny thing about our client list, Tarek. An email address that only exists on our master drive just got pinged from a bulk-mailer domain registered to Dante Morales at nine-forty this morning. You want to tell me how it walked out of this penthouse, or should we wait for the students to come back?\"",
      "clean_script": "INT. PENTHOUSE KITCHENETTE - DAY\n\nThe front door clicks shut behind Dennis and Gavin. Steam hisses lazily from the chrome espresso wand. Roman holds the lit phone screen inches from Tarek's chest.\n\nROMAN\nFunny thing about our client list, Tarek. An email address that only exists on our master drive just got pinged from a bulk-mailer domain registered to Dante Morales at nine-forty this morning. You want to tell me how it walked out of this penthouse, or should we wait for the students to come back?\n\nTarek doesn't flinch. He turns off the steam knob, wipes the metal wand with a folded bar cloth, and reaches smoothly into his blazer pocket.\n\nHe unclips the matte-black thumb drive from his key ring and sets it down beside the espresso tamp.\n\nTAREK\nArthur Kowalski. Clever little tripwire, Roman. You always did love hiding mirrors inside mirrors.\n\nTarek leans back against the quartz counter, folding his arms with zero apology.\n\nTAREK\nKeep the plastic. Dante already has the clean file on a cloud server, minus your imaginary Polish guy now, thanks for the heads-up. And before you start auditioning for daytime television, ask yourself why I didn't bother asking permission.\n\nHe taps the folded seminar flyer on the counter.\n\nTAREK\nFor three years I ran logistics, closed the shy engineers at the deposit table, and cleaned up after your Rio stunts while you kept eighty percent and called yourself a philosopher. Now you're bored of your own throne, Roman. One smart brunette spots our opener at a bar, you toss away your ring like a movie scene, and suddenly we're running a feelings workshop?\n\nTarek grabs his sunglasses off the quartz slab.\n\nTAREK\nDon't flatter yourself that taking off silver makes you honest. You're still running a routine. You just traded a room full of paying guys for an audience of one at the mahogany bar. And if you try locking me out before tonight's floor walk, I tell Gavin and the rest of the cohort right now that Velvet is folding, and every single one of them calls their bank before sunset.\n\nRoman's phone buzzes once on the marble island. A text lights up from a local 702 number: *Still have your metal. Red vinyl booth at the Peppermint Diner, 11:30 tonight. Bring your own story. - H.*\n\nTarek glances down at the lit screen, smirks, and pockets his sunglasses.\n\nTAREK\nLook at that. Your audience of one wants an encore. Better go figure out whether you're saving your company or chasing your conscience, partner. Because Sunday morning belongs to whoever still knows what Vegas actually buys.\n\nTarek walks out of the penthouse, leaving the matte-black thumb drive glinting beside the espresso machine and the front latch clicking cleanly shut."
    },
    {
      "beat_id": 7,
      "timestamp": "2026-10-24T23:40:00Z",
      "scene_title": "Vinyl Booths and Cold Coffee",
      "player_input": "Time-skip to Saturday 11:40 PM at the late-night Peppermint Diner after a bruising second night on the floor where Dennis held his own without a single canned line while Tarek quietly worked Gavin in the corner. I slide into the red vinyl booth opposite Hannah, ignore the laminated menu, and push a folded copy of Dennis's torn-up opener script across the Formica beside my silver ring: \"Keep the ring one more hour. You've got Nevada business filings sticking out of your tote bag, Hannah, which means you aren't writing a fluffy nightlife column. Ask me the real question before the coffee gets cold: no stage lighting, no spin.\"",
      "clean_script": "INT. LATE-NIGHT VEGAS DINER - NIGHT\n\nPink neon hums outside the plate-glass window. Red vinyl squeaks as Roman slides in opposite Hannah. NORA (41), crisp apron and tired grace, tops off two thick ceramic mugs without asking and drifts back toward the pie case. Roman's silver ring rests dead center on the Formica.\n\nROMAN\nKeep the ring one more hour. You've got Nevada business filings sticking out of your tote bag, Hannah, which means you aren't writing a fluffy nightlife column. Ask me the real question before the coffee gets cold: no stage lighting, no spin.\n\nHannah glances down at the corner of the state seal peeking from her canvas tote, then laughs softly, pulling the folded packet free and smoothing it beside the torn-up script.\n\nHANNAH\nGood eyes, Halek. Six thousand words for Pacific Monthly. Working title is 'The Loneliness Invoice.' And if you're wondering whether I came to Nevada expecting a hollow cartoon villain in a velvet blazer, yes. That was draft one.\n\nShe slides the state filing half an inch toward him so Tarek's name catches the booth lamp.\n\nHANNAH\nYour partner Tarek Haddad registered Apex Social LLC three days ago with a promoter named Dante Morales. I assumed until noon today you were either asleep at the wheel or hiding assets. Then I watched your kid Dennis sit in a strip-mall coffee shop for twelve minutes talking to a stranger like a normal human being without a single trick, looking like someone finally handed him air.\n\nShe turns Roman's silver ring completely flat against the Formica with one fingertip, keeping her gaze steady on his.\n\nHANNAH\nRing's flat, Roman. So here's the real question, and don't dress it up for print. You clearly know how to walk into a room and pull every string in sight. You also clearly know it leaves the room dead inside when the check arrives. So why are you still taking four thousand dollars a weekend to teach lonely engineers how to build the same cage you're trying to climb out of?\n\nThe diner jukebox drops into a quiet country ballad. Hannah nudges the heavy silver band half an inch closer to Roman's wrist, leaving it within reach without pushing it back.\n\nHANNAH\nAnd let's be clean about one boundary before we go any further. I like talking to you when the costume's off. More than I planned to, honestly. Which is exactly why I'm telling you right now: I am not killing the piece, and if I get one whiff that this midnight honesty is a long play to soften my editor's headline, I will print every word from the bar to this booth.\n\nShe wraps both hands around her chipped coffee mug, waiting without blinking.\n\nHANNAH\nYour turn, Roman. Ring stays flat. What are you actually building tomorrow morning?"
    },
    {
      "beat_id": 8,
      "timestamp": "2026-10-24T23:52:00Z",
      "scene_title": "The Midnight Invoice",
      "player_input": "I leave the silver ring on Hannah's side of the table, tap Tarek's LLC printout once, and refuse to ask her to soften a single paragraph. Instead, I invite her straight into Sunday morning's final session on the record: \"Print the truth about what I built and what it broke. Sit in my penthouse at ten tomorrow morning with your recorder on the table. If I'm still running a routine, bury me. If Dennis walks out of there knowing how to be a real man instead of a parrot, put that in the piece too.\"",
      "clean_script": "INT. LATE-NIGHT VEGAS DINER - NIGHT\n\nRoman's fingertip lifts off the Nevada state seal. The silver ring stays untouched on Hannah's side of the Formica.\n\nROMAN\nPrint the truth about what I built and what it broke. Sit in my penthouse at ten tomorrow morning with your recorder on the table. If I'm still running a routine, bury me. If Dennis walks out of there knowing how to be a real man instead of a parrot, put that in the piece too.\n\nHannah holds dead still for three seconds, then lets out a short, surprised laugh and drops the silver ring neatly into her coat pocket.\n\nHANNAH\nEither that's the bravest gamble I've seen in Clark County, or you're trying to break my poker face with pure reckless honesty. Ten a.m. Recorder on the center table. No quote approval, no soft edits. And I'm keeping the ring until the tape stops.\n\nThe brass bell above the diner door jingles sharply. DENNIS hurries down the center aisle in his rumpled flannel, phone glowing in his fist. VALERIA follows two paces behind in a belted emerald trench coat, desert wind still clinging to her hair.\n\nDENNIS\nRoman, I called twice. Gavin just filed a four-thousand-dollar chargeback with his bank! Tarek told him you ditched the floor to chase a woman at a bar, and then twenty minutes ago Tarek blasted your entire alumni list with a Velvet header announcing a 'New Management' seminar at nine-thirty tomorrow morning. Thirty minutes before ours!\n\nDennis sets his lit phone down beside the sugar dispenser, showing Tarek's pirated alumni header.\n\nDENNIS\nI deleted my own dispute tab after the coffee shop, Roman. I'm not letting him burn this down after today actually worked. Tell me what we do at nine-thirty.\n\nValeria doesn't look at Dennis's phone. She stops dead beside the red vinyl booth, gaze dropping from Hannah's face to the Pacific Monthly press pass clipped inside her open canvas tote and the Nevada LLC printout flat on the Formica.\n\nVALERIA\nHold everything. I know that face from the bar, and I sure as hell know what a Pacific Monthly press lanyard looks like.\n\nHannah doesn't hide the tote. She rests one elbow calmly on the table, meeting Valeria's glare.\n\nHANNAH\nHannah Cole, staff writer. Nice to meet you without the Rio anecdotes.\n\nVALERIA\nRoman. Look at me. Tarek just hijacked your client list, stole my lounge's name for a nine-thirty pirate seminar, and your student's bank is already clawing back four grand. Please tell me you did not just invite a national magazine reporter into our penthouse twelve hours before your partner steals your company.\n\nDennis blinks hard, turning slowly toward Hannah, then back to Roman.\n\nDENNIS\nWait... you're the woman from the bar last night? And you're writing a magazine story about us?"
    }
  ]
}
```
