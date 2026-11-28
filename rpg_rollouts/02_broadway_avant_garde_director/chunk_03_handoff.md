# Subagent Rollout Handoff Pack — Chunk 03

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `17` → Beat `24` (`8` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-09T19:52:00Z` (Monday, Nov 09, 2026 — 07:52 PM UTC)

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
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 17,
  "current_clock_iso": "2026-11-09T19:52:00Z",
  "current_day_label": "Monday, Nov 09, 2026 — 07:52 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_lighter_candor",
      "name": "The Brass Lighter Threshold Cue",
      "status": "active",
      "targets": [
        "npc_simone"
      ],
      "alert": "TIMER_DUE (81.68h >= 6.0h)",
      "condition": "Conditioned over three weeks of late-night method exercises: whenever Julian clicks his brass lighter once in quiet proximity, Simone drops her polished defensive stage-mask and speaks with raw, startling personal candor—while consciously noticing and resenting how fast her armor drops.",
      "exceptions": [
        "Never fires in press interviews or when union equity reps are present"
      ],
      "hard_invariants": [
        "Simone retains full agency and sharp wit; can choose silence over speech, but cannot fake polite polish while the cue rings"
      ],
      "intensity_driver": "blocked_by_equity_rep_presence",
      "collision_warnings": [
        "npc_simone: collides with trg_spike_tape_mirror, trg_offstage_parity_vow"
      ]
    },
    {
      "trigger_id": "trg_spike_tape_mirror",
      "name": "The Whisper-Debt Rehearsal Compact",
      "status": "suppressed",
      "targets": [
        "npc_simone",
        "npc_rafael"
      ],
      "alert": "TIMER_DUE (117.0h >= 12.0h)",
      "condition": "Whenever Rafael enters on the Act Two downstage cross before Simone finishes her breath, both actors must hold whisper volume and zero physical contact; whoever breaks silence first owes the other one unguarded biographical truth in the wings before the next entrance.",
      "exceptions": [
        "Suspended during producer walk-throughs, Equity union audits, or technical stops called by Claire"
      ],
      "hard_invariants": [
        "Both actors retain full agency to refuse publicly or step off the mark; turns private candor into live dramatic pressure without removing consent"
      ],
      "intensity_driver": "suspended_by_equity_observer_exception",
      "collision_warnings": [
        "npc_simone: collides with trg_lighter_candor, trg_offstage_parity_vow"
      ]
    },
    {
      "trigger_id": "trg_martha_probation_leash",
      "name": "Martha's Open-Door Probation Leash",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_claire",
        "npc_martha"
      ],
      "alert": "TIMER_TICKING (0.0h / 72.0h)",
      "condition": "Until first preview curtain, any unlogged private rehearsal contact, psychological game on company property, or Equity violation flagged by Claire or Greg automatically replaces Julian with Peter Halvorsen.",
      "exceptions": [
        "Voluntary adult social contact strictly off theater property and outside union hours, provided zero coercion or rehearsal compulsion occurs"
      ],
      "hard_invariants": [
        "Martha cares about commercial brilliance above morality, so she enforces the leash only when union optics or box-office stability are threatened"
      ],
      "intensity_driver": "halvorsen_arriving_tuesday_1410_and_equity_wednesday_1800",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow"
      ]
    },
    {
      "trigger_id": "trg_offstage_parity_vow",
      "name": "The Offstage Parity Rule",
      "status": "active",
      "targets": [
        "npc_simone",
        "pc_julian"
      ],
      "alert": "TIMER_DUE (68.2h >= 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "tested_by_live_tech_intrusion",
      "collision_warnings": [
        "npc_simone: collides with trg_lighter_candor, trg_spike_tape_mirror",
        "pc_julian: collides with trg_martha_probation_leash"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "emotional": "razor_focused",
        "producer_patience": "thin",
        "knowledge_gained": "Learned from Daniel that Simone officially rejected the streaming pilot at lunch"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 28,
        "role": "lead_actress",
        "emotional": "razor_public_defiance -> incandescent_unapologetic_autonomy",
        "artistic_flow": "authentic_unscripted_flow -> peak_unassisted_command",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "claimed_public_adult_independence_before_producer_and_company",
        "knowledge_gained": "Learned via Rafael text that Daniel emailed Martha a revised Act Two cue sheet restoring the porch-light line"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "guarded_respectful_candor -> alarmed_protective_frustration",
        "knowledge_gained": "Realized Rafael picked up on subtle personal shorthand between Julian and Simone",
        "cognitive_beliefs": "Conceded the cut Act Two plays stronger than his restored exposition",
        "social_relational": "working_craft_truce_with_hard_ethical_warning"
      }
    },
    "npc_claire": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "lighting_booth",
        "age": 31,
        "role": "stage_manager_witness",
        "emotional": "weary_professional_frankness -> sharp_protective_precision",
        "knowledge_gained": "Received formal Equity notice and Martha's revised protocol on Thursday",
        "social_relational": "frank_neutral_warning_to_julian"
      }
    },
    "npc_rafael": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "green_room",
        "age": 29,
        "role": "co_star_rival",
        "emotional": "stung_defiant_friction -> raw_stripped_honesty",
        "social_relational": "confessed_fear_of_being_sidelined_without_faking_apology",
        "knowledge_gained": "Learned Martha threatened to bring in Peter Halvorsen to replace Julian",
        "psychological_defense": "refuses_guilt_trip"
      }
    },
    "obj_brass_lighter": {
      "entity_type": "object",
      "state": {
        "spatial_location": "julian_coat_pocket",
        "association": "rehearsal_anchor_cue",
        "physical_condition": "closed_silent",
        "ownership_possession": "returned_by_simone_on_equal_terms"
      }
    },
    "loc_rehearsal_stage": {
      "entity_type": "location",
      "state": {
        "atmosphere": "quiet_pre_call_tension",
        "lighting": "bright_fluorescent -> dimmed_amber_70pct",
        "access_security": "open_equity_observer_protocol -> live_producer_and_equity_inspection"
      }
    },
    "grp_production_equity": {
      "entity_type": "group_or_faction",
      "state": {
        "alert_level": "probationary_compliance -> wednesday_surprise_inspection_live",
        "external_stance": "equity_readiness_inspection_wednesday_1800"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "cold_prosecutorial_suspicion -> ruthless_contingency_command",
        "social_relational": "deployed_halvorsen_as_live_on_site_threat"
      }
    },
    "npc_greg": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 44,
        "role": "equity_deputy",
        "emotional": "calm_procedural_gravitas -> satisfied_impartial_closure",
        "knowledge_gained": "Confirmed directly from Simone that she requested the page cuts and holds full agency"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Julian did not lie, shrink, or throw her under the bus when Martha pressed him",
        "Rafael admitted his real fear of feeling sidelined like a coat rack",
        "Greg Okafor is inspecting Wednesday at 6:00 PM and Peter Halvorsen flies in tomorrow at 2:10 PM"
      ],
      "falsely_believes": [
        "Martha only booked Halvorsen after Rafael's outburst tonight, rather than keeping him on standby since Friday"
      ],
      "hides": [
        "Fierce pride in how cleanly both she and Julian stood in the work-lights, paired with razor anger at Martha bringing Halvorsen into the building"
      ],
      "must_not_know": [
        "What private note Martha plans to give Peter Halvorsen when his cab reaches 44th Street tomorrow"
      ],
      "nested_tom": [
        "Simone believes Daniel is furious enough about Halvorsen arriving tomorrow to finally become Julian's fiercest ally in the house"
      ]
    },
    "npc_daniel": {
      "knows": [
        "Peter Halvorsen is landing from Chicago tomorrow at 2:10 PM to 'consult' on his premiere without his consent",
        "Greg Okafor arrives Wednesday at 6:00 PM for a readiness inspection",
        "Simone and Julian openly refused to hide or lie in the aisle"
      ],
      "falsely_believes": [
        "Martha legally can let Halvorsen rewrite stage blocking without touching Daniel's dialogue under Dramatists Guild rules"
      ],
      "hides": [
        "Cold, incandescent fury at Martha Rosen for inviting Peter Halvorsen anywhere near his play"
      ],
      "must_not_know": [
        "Whether Halvorsen has already been sent a copy of the yellow cut pages"
      ],
      "nested_tom": [
        "Daniel believes Julian is the only person in New York who can make Act Two untouchable enough tonight at nine to humiliate Martha's backup plan"
      ]
    },
    "npc_claire": {
      "knows": [
        "Meal break runs 7:52 PM to 9:00 PM sharp, followed by a high-stakes clean Act Two run",
        "Peter Halvorsen arrives Tuesday afternoon and Greg Okafor inspects Wednesday at 6:00 PM"
      ],
      "falsely_believes": [
        "The next sixty-eight minutes of meal break will let tempers cool cleanly"
      ],
      "hides": [
        "Quiet dread at managing a tech table with two rival directors in the same auditorium tomorrow"
      ],
      "must_not_know": [
        "What Daniel intends to say to Julian during the meal break"
      ],
      "nested_tom": [
        "Claire believes Rafael genuinely wants to make good on the floor at nine o'clock"
      ]
    },
    "npc_rafael": {
      "knows": [
        "Simone refused to excuse his jab yet acknowledged he earned his place Friday",
        "His outburst brought Martha's threat into the open: Peter Halvorsen lands tomorrow afternoon and Equity inspects Wednesday"
      ],
      "falsely_believes": [
        "Martha booked Halvorsen purely because of his Cue Forty-Two remark"
      ],
      "hides": [
        "Deep, sober guilt that his jealousy may have just invited the exact director who would cut his Act Two spine"
      ],
      "must_not_know": [
        "That Martha put Halvorsen on standby Friday morning before she even saw Act Two"
      ],
      "nested_tom": [
        "Rafael believes Julian has every reason to freeze him out at nine o'clock unless Rafael proves himself on the floor tonight"
      ]
    },
    "npc_martha": {
      "knows": [
        "Simone is fiercely independent and will not be intimidated by producer pressure",
        "Rafael owned his jealousy cleanly rather than filing a new union grievance",
        "Greg Okafor inspects Wednesday at 6:00 PM and Halvorsen lands tomorrow at 2:10 PM"
      ],
      "falsely_believes": [
        "Putting Halvorsen physically in the back row Tuesday afternoon will force Julian and the cast into airtight commercial discipline"
      ],
      "hides": [
        "Quiet unease at the sheer steel in Simone's voice when she told Martha to keep her eyes on the stage"
      ],
      "must_not_know": [
        "That Daniel is already mentally drafting a Dramatists Guild objection if Halvorsen touches one comma"
      ],
      "nested_tom": [
        "Martha believes Julian will now focus purely on surviving Wednesday's inspection rather than risking another off-script move"
      ]
    },
    "npc_greg": {
      "knows": [
        "The Friday run was completely compliant and both citations are filed"
      ],
      "falsely_believes": [
        "His Monday tech check will be routine paperwork"
      ],
      "hides": [
        "Appreciation for how well Simone and Rafael handled the floor"
      ],
      "must_not_know": [
        "Martha's quiet standby hold on Peter Halvorsen"
      ],
      "nested_tom": [
        "Greg believes Claire will flag any drift immediately"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [],
  "recent_beats": [
    {
      "beat_id": 11,
      "timestamp": "2026-11-06T10:34:00Z",
      "scene_title": "Yellow Pages, Cold Lights",
      "player_input": "At 10:25 AM I take a chair in row four beside Martha and Greg with my hands folded in plain sight and no lighter, no dimmers, and no whispered sidebars. Across the open floor I give Simone and Rafael one plain craft cue: \"No games, no dimmers, no debt in the wings. Play the cut pages like the person across from you is the only witness in the room who cannot be bought.\"",
      "clean_script": "INT. ST. MARK REPERTORY - REHEARSAL STAGE - MORNING\n\nHarsh overhead fluorescents flatten every shadow on the taped floor. Julian sits quietly in row four beside Martha and Greg, hands folded in plain view.\n\nJULIAN\nNo games, no dimmers, no debt in the wings. Play the cut pages like the person across from you is the only witness in the room who cannot be bought.\n\nClaire clicks her stopwatch. Simone steps onto center tape, breathing steady. Nine minutes later, they reach page sixty-four.\n\nRafael enters from stage right clean on the beat, stopping two full feet shy of crowding Simone's space.\n\nRAFAEL\nYou left the porch light off on purpose. You wanted me to miss the step before you had to say goodbye.\n\nSimone does not blink, does not reach for melodrama. Her voice drops clean and dry into the bright room.\n\nSIMONE\nNo. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven.\nKeep your coat on. Stay out of the hallway. If you cross that sill, I am going to start lying to you again just to make you comfortable.\n\nRafael holds her gaze without rushing the silence, shoulders square, letting the last line hang across the bare Marley.\n\nRAFAEL\nThen stop making me comfortable. Tell me whose house this is when the door shuts.\n\nClaire does not call cut for six full seconds. Nobody in row four shifts a shoe. Martha Rosen slowly closes her alligator folio over her lap.\n\nMARTHA\nAll right. Call ten, Claire.\nYou bought yourself Monday tech, Julian. Do not mistake that for a pardon; my probation stays bolted to the wall until first preview curtain.\n\nIn row four, Daniel stares down at his yellow pages for three beats, red pen motionless between his fingers.\n\nDANIEL\nGoddamn it. Keep the yellow cut, Martha.\nPut four words back on page sixty-five, keep Rafael's porch-light line from Wednesday, and leave the other three pages dead.\n\nGreg Okafor rises smoothly, tucking his union clipboard under his arm.\n\nGREG\nMorning observation logged clean, Claire. Zero boundary issues on the floor.\nJulian, Daniel, both written notices reach your inboxes by noon. My office checks back during tech week. Good work up there, Simone, Rafael.\n\nMartha stands, adjusting her coat collar as she walks past Julian's chair.\n\nMARTHA\nKeep your hands on the craft and out of the gossip columns, Julian. I will see you on the mainstage Monday morning."
    },
    {
      "beat_id": 12,
      "timestamp": "2026-11-06T12:18:00Z",
      "scene_title": "Four Words and a Freight Receipt",
      "player_input": "When Claire calls lunch break at 12:15 PM, I catch Daniel alone by the stage-manager callboard while he pencils his four restored words onto the master script. I set a fresh black coffee beside his elbow without mentioning the union emails and say: \"Show me the four words, Daniel. You deleted the tape and took your hit without blinking; tell me what those four words cost the sister on page sixty-five.\"",
      "clean_script": "INT. ST. MARK REPERTORY - BACKSTAGE CORRIDOR - DAY\n\nLunch break empties the loft. Daniel leans over Claire's callboard desk, penciling neatly onto a yellow master sheet as Julian sets a fresh paper coffee cup beside his elbow.\n\nJULIAN\nShow me the four words, Daniel. You deleted the tape and took your hit without blinking; tell me what those four words cost the sister on page sixty-five.\n\nDaniel finishes the last letter before looking up, tapping the margin with the flat of his red pencil.\n\nDANIEL\nRight after she tells him to stay out of the hallway: 'You knew I would.' Four words.\nNot an explanation. An indictment that she was already practicing how to lose him before he even packed.\nAnd thanks for the coffee, Julian, though do not mistake me conceding three bad pages for me suddenly trusting your religion.\n\nHe caps his pencil and lowers his voice a half-step as Claire walks past carrying a stack of Monday mainstage cue sheets.\n\nDANIEL\nGreg's notice hit my inbox at eleven-fifty-eight. Fine, I earned it. Here is my free advice while we are still speaking like adults.\nI walked past the fire stairs ten minutes ago and heard Simone tell her agent to pass on the Vermont-house streaming pilot for good.\nShe bet her entire winter on what happened under those fluorescents this morning. If you pull one clever game between now and Thursday preview to test whether you can still make her jump, Martha will not even have to call Chicago.\n\nClaire pauses beside the callboard, sliding Daniel's revised page into a clear sleeve without breaking stride.\n\nCLAIRE\nMonday mainstage call is nine sharp, gentlemen. Lighting focus runs till five, first full Act Two tech dress at seven-thirty.\nAlso, Rafael asked me to tell you he is heading down to Ninth Avenue for dumplings and expects Daniel's four words typed cleanly by two.\n\nThe green-room door swings open ten feet down the brick hall. Simone steps out buttoning her wool coat, canvas tote slung over one shoulder.\n\nSIMONE\nRelax, Daniel. I heard you through the open stairwell; my mother hates shoveling Vermont snow anyway.\nClaire, I am meeting Rafael on Ninth for thirty minutes and coming straight back for two o'clock dry blocking.\n\nShe slows for half a beat opposite Julian, eyes cool and completely clear in the flat corridor light.\n\nSIMONE\nAnd Julian. Check your phone after ten tonight. Off company property, off union hours, no rehearsal notes.\nJust tell me whether you own a bottle of rye that does not taste like lighter fluid."
    },
    {
      "beat_id": 13,
      "timestamp": "2026-11-06T23:40:00Z",
      "scene_title": "After Equity Hours",
      "player_input": "I fast-forward eleven hours to 11:40 PM Friday night in my Hell's Kitchen loft after Simone texts from the rain outside. I buzz her up, pour two fingers of rye, and set the brass lighter dead center on the oak table between our glasses, unclicked. Standing two steps back from the table as she steps off the elevator landing, I say: \"Off the clock, off St. Mark property, no rehearsal notes. If you came up these stairs to settle a score, take the first swing; if you came for something else, tell me straight before anyone touches a glass.\"",
      "clean_script": "INT. JULIAN'S LOFT - HELL'S KITCHEN - NIGHT\n\nNovember rain streaks tall industrial windows. Two glasses of amber rye flank the closed brass lighter dead center on the oak dining table. Simone steps across the threshold, slipping her damp wool coat onto a chair back.\n\nJULIAN\nOff the clock, off St. Mark property, no rehearsal notes. If you came up these stairs to settle a score, take the first swing; if you came for something else, tell me straight before anyone touches a glass.\n\nSimone pauses beside the oak table, eyes dropping once to the brass lighter between the glasses before rising slowly to Julian's face.\n\nSIMONE\nLook at you. Even in your own kitchen at eleven-forty at night, you set the blocking before I get my scarf off.\nGood rye, at least. And if I wanted to settle a score, Julian, I would have left that piece of brass on Claire's desk yesterday and watched Martha eat you alive.\n\nShe lifts one glass, takes a slow sip without breaking gaze, and sets it down half an inch closer to his side of the wood.\n\nSIMONE\nHere is why I came up four flights in the rain. This morning under those ugly overhead tubes, you did not pull a single wire, and it was the cleanest ten minutes of work I have touched in five years.\nWhich leaves me with one problem I could not solve over dumplings with Rafael. I cannot tell whether you actually like the quiet when nobody is performing, or whether you only feel alive when someone is dancing on your mark.\n\nShe walks slowly around the corner of the oak table, stopping an arm's length from Julian's chest. Two fingertips slide the unclicked brass lighter three inches aside across the grain.\n\nSIMONE\nSo before either of us pretends tonight is an accident, take my rule instead of yours.\nInside this apartment, you do not touch that lighter, you do not quote the play, and you do not narrate my motives like a director behind glass. One parlor trick and I put my coat back on and see you Monday at nine.\n\nShe steps inside the last foot of space between them, close enough that rain-chilled wool brushes his sleeve, her knuckles grazing the lapel of his shirt without pulling.\n\nSIMONE\nStill standing there measuring the distance, Julian?\nNo script, no booth mic, nobody in row four. Tell me what you want right now without hiding behind the play."
    },
    {
      "beat_id": 14,
      "timestamp": "2026-11-07T02:15:00Z",
      "scene_title": "Two-Fifteen in Hell's Kitchen",
      "player_input": "I do not touch the lighter and do not reach for a clever line; I answer her straight, close the last inch on equal terms, and let the night unfold off-script. Then I cut cleanly to 2:15 AM in the quiet loft after the rain breaks, sitting by the tall window with two glasses of cold water while Simone pulls on her wool sweater beside the sill, and ask quietly: \"When we walk onto the mainstage Monday morning under Martha's microscope, do we act like tonight happened in another city, or do we let the room see that neither of us is blinking anymore?\"",
      "clean_script": "INT. JULIAN'S LOFT - HELL'S KITCHEN - NIGHT\n\nFADE IN.\n\n2:15 AM. Rain has thinned to wet sheen on tall factory glass. A single table lamp glows low across the oak table where the brass lighter still sits pushed to the far edge, untouched.\n\nBeside the radiator sill, Simone pulls her charcoal wool sweater down over her shoulders, wrapping both palms around a glass of cold tap water.\n\nJULIAN\nWhen we walk onto the mainstage Monday morning under Martha's microscope, do we act like tonight happened in another city, or do we let the room see that neither of us is blinking anymore?\n\nSimone leans one shoulder against the cool brick frame, looking across at Julian with dry, unhurried amusement.\n\nSIMONE\nListen to you, still trying to cast Monday morning at two-fifteen.\nNeither, Julian. We do not sneak around like guilty interns, and we sure as hell do not turn this apartment into backstage theater for Martha or Rafael to dissect.\nI am twenty-eight years old. You are thirty-four. What happens inside your front door off union hours does not belong on Claire's call sheet.\n\nShe takes a slow swallow of water, eyes softening half a degree without losing a scrap of clarity.\n\nSIMONE\nThough I will give you one honest note you did not ask for. For the first time in three weeks, you did not try to win the room once tonight.\nKeep that man around when the lights get hot Monday. I actually like him.\n\nAcross the room, Simone's phone buzzes once against the oak table, screen blooming pale white beside the empty rye glasses.\n\nSimone walks over in wool socks, tilts the screen toward the lamp, and lets out a short, sharp laugh.\n\nSIMONE\nSpeaking of Monday. Rafael is still awake at two-fourteen in the morning.\nHe says Daniel just emailed Martha and Claire a finalized Act Two cue sheet putting Rafael's porch-light line in bold on page sixty-four, plus four new words on sixty-five.\n\nShe glances down at the glowing message again, brow knitting cleanly.\n\nSIMONE\nWait. Read his second line: he wants to know if Daniel ran the timing change past me before sending it to Martha, because he thinks the new cue cuts two beats off his entrance cross.\nRafael is already coiled tight for Monday tech, Julian. He smells a mainstage spotlight and he is watching every inch of that floor.\n\nShe clicks her screen dark and lays the phone face-down beside the untouched brass lighter.\n\nSIMONE\nNot tonight. He gets an answer at ten tomorrow morning. Right now the rain stopped and the loft is quiet. Leave Monday on the table."
    },
    {
      "beat_id": 15,
      "timestamp": "2026-11-09T19:45:00Z",
      "scene_title": "Tech Table Under Amber Nine",
      "player_input": "I fast-forward sixty-five hours to Monday night at 7:45 PM during the first full Act Two lighting tech dress on the St. Mark mainstage, with Martha watching from row six and Claire calling cues beside me at the tech table. When Rafael hesitates half a beat on Daniel's newly incorporated porch-light line while Martha scribbles hard in her notebook, I lean into the tech-table god-mic, hands visible, and call: \"Hold on Cue Forty-Two. Rafael, you are waiting for Simone to grant permission before you cross the threshold. Do not wait for grace; take the space like you actually believe she turned the porch light off to break your neck.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - NIGHT\n\nAmber Nine washes the finished porch set in steep architectural shadow. Behind the row-ten tech table, Claire's headset mic glows green as Julian leans to the desk speaker, both hands flat beside the cue monitor.\n\nJULIAN (OVER MIC)\nHold on Cue Forty-Two. Rafael, you are waiting for Simone to grant permission before you cross the threshold. Do not wait for grace; take the space like you actually believe she turned the porch light off to break your neck.\n\nOnstage, work-lamps snap up half-intensity. Rafael stops two paces from the wooden porch sill, squinting straight past the footlights toward the tech table.\n\nRAFAEL\nHold on. You want me to take the space? Daniel's Saturday email shaved two full beats off my cross before Lighting even locked Cue Forty-Two.\nFunny how easy it is to lecture me about timing when you and Simone walked in at nine this morning finishing each other's coffee orders like you already rehearsed the scene off the clock.\n\nDead quiet drops across the five-hundred-seat house. Four rows ahead of the tech table, Martha Rosen's fountain pen halts dead across her yellow pad.\n\nMARTHA\nExcuse me. Did my co-lead just say off the clock?\nClaire, hold the lighting board right where it sits. Nobody touches a dimmer until somebody explains why I am hearing that phrase four days before first preview.\n\nCLAIRE (OVER HEADSET)\nHolding on Cue Forty-Two, deck stand by. Martha, for the log, nobody unlocked the rehearsal loft over the weekend; building security sent me the clean keycard sheet at eight-thirty this morning.\n\nDaniel climbs out of row seven, gripping his rolled script, eyes flicking sharply between Rafael onstage and Martha standing up in row six.\n\nDANIEL\nRafael, knock it off. I cut two beats on page sixty-four Saturday morning because the cross dragged, not because anybody held a secret rehearsal without you.\nYou wanted the porch-light line in ink; I put it in ink. Do not throw kerosene into row six because a spotlight made you nervous.\n\nOn the apron, Simone steps out of Amber Nine into the raw work-light, face ice-clear as she turns directly toward Rafael.\n\nSIMONE\nSay the rest of it out loud, Rafael. You did not drop Cue Forty-Two because of two missing counts, and we both know it.\n\nMartha turns slowly down the center aisle toward the tech table, stopping ten feet from Julian's chair.\n\nMARTHA\nNever mind the keycard sheet, Claire. Julian, look me in the eye in front of this house.\nDid you violate my probation this weekend, yes or no?"
    },
    {
      "beat_id": 16,
      "timestamp": "2026-11-09T19:52:00Z",
      "scene_title": "The Tech-Table Audit",
      "player_input": "I switch off the tech-table god-mic, step cleanly out into the center aisle under full house work-lights so Martha, Claire, Daniel, Rafael, and Simone all hear every syllable, and say: \"Let us kill the rumor in thirty seconds, Martha. Simone and I did not run a single page off the clock this weekend. If Rafael wants to test whether he belongs on that porch mark with her, he can test it on Cue Forty-Two right now instead of pitching gossip to row six.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - NIGHT\n\nJulian flips the desk mic dark and steps cleanly into the center aisle under full house work-lights.\n\nJULIAN\nLet us kill the rumor in thirty seconds, Martha. Simone and I did not run a single page off the clock this weekend. If Rafael wants to test whether he belongs on that porch mark with her, he can test it on Cue Forty-Two right now instead of pitching gossip to row six.\n\nMartha stops two feet shy of Julian, eyes sharp and unblinking.\n\nMARTHA\nCute phrasing, Julian. You did not run a single page. Fine.\nNow answer the half you skipped. Did you turn my lead actress into a private weekend complication ninety-six hours before first preview?\n\nBefore Julian can draw breath, boots strike solid wood onstage. Simone walks straight to the edge of the apron, staring down into the center aisle without yielding an inch.\n\nSIMONE\nStop talking about me in the third person like a fragile chandelier, Martha.\nMy Friday night off union property does not belong in your folio, and nobody coached me a single syllable. If I miss a mark Thursday night, fire me. Until then, keep your eyes on the stage.\n\nShe pivots cleanly toward Rafael beside the porch doorframe, voice dropping cold and exact.\n\nSIMONE\nAnd you. You stood next to me under bare fluorescents Friday and earned every line you speak. Do not cheapen yourself by throwing poison into the aisle because you panicked over two counts.\n\nRafael stares back at her for three hard seconds. His shoulders drop half an inch, voice coming out lower, stripped of bravado.\n\nRAFAEL\nFine. You want the ugly version, Simone? Take it.\nI watched the two of you trade one look at nine o'clock call and thought I was right back to being the coat rack holding the door open for your duet. That was on me. Reset Cue Forty-Two, Claire.\n\nClaire removes one ear of her headset, tapping the glowing screen on her tech desk.\n\nCLAIRE\nBefore we reset anything, everybody needs two facts on the table. First, crew meal penalty hits in eight minutes.\nSecond, Greg Okafor's office just emailed two minutes ago. Actors Equity is running an unannounced First-Preview Eve Readiness Inspection right here Wednesday at six sharp.\n\nMartha Rosen lets a slow, humorless breath slip through her nose. She looks once at Simone on the apron, once at Daniel standing frozen in row seven, and straight back into Julian's face.\n\nMARTHA\nGood timing, Claire. Because I already booked Peter Halvorsen on the two-ten flight out of Chicago tomorrow afternoon to consult on tech transitions.\nYou keep your chair as long as this room stays spotless through Greg's inspection Wednesday night, Julian. One more flare-up, onstage or off, and Halvorsen sits behind that tech desk Thursday morning. Break for meal, Claire; we run Act Two clean at nine."
    }
  ]
}
```
