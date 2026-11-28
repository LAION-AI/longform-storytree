# Subagent Rollout Handoff Pack — Chunk 04

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `29` → Beat `40` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-11T23:18:00Z` (Wednesday, Nov 11, 2026 — 11:18 PM UTC)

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
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 29,
  "current_clock_iso": "2026-11-11T23:18:00Z",
  "current_day_label": "Wednesday, Nov 11, 2026 — 11:18 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_spike_tape_mirror",
      "name": "The Whisper-Debt Rehearsal Compact",
      "status": "suppressed",
      "targets": [
        "npc_simone",
        "npc_rafael"
      ],
      "alert": "TIMER_DUE (168.43h >= 12.0h)",
      "condition": "Whenever Rafael enters on the Act Two downstage cross before Simone finishes her breath, both actors must hold whisper volume and zero physical contact; whoever breaks silence first owes the other one unguarded biographical truth in the wings before the next entrance.",
      "exceptions": [
        "Suspended during producer walk-throughs, Equity union audits, or technical stops called by Claire"
      ],
      "hard_invariants": [
        "Both actors retain full agency to refuse publicly or step off the mark; turns private candor into live dramatic pressure without removing consent"
      ],
      "intensity_driver": "suspended_by_equity_observer_exception",
      "collision_warnings": [
        "npc_simone: collides with trg_offstage_parity_vow, trg_three_count_porch_silence",
        "npc_rafael: collides with trg_three_count_porch_silence"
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
      "alert": "TIMER_TICKING (5.3h / 72.0h)",
      "condition": "Until first preview curtain, any unlogged private rehearsal contact, psychological game on company property, or Equity violation flagged by Claire or Greg automatically replaces Julian with Peter Halvorsen.",
      "exceptions": [
        "Voluntary adult social contact strictly off theater property and outside union hours, provided zero coercion or rehearsal compulsion occurs"
      ],
      "hard_invariants": [
        "Martha cares about commercial brilliance above morality, so she enforces the leash only when union optics or box-office stability are threatened"
      ],
      "intensity_driver": "final_24h_countdown_to_first_preview_curtain",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_three_count_porch_silence",
        "npc_martha: collides with trg_guild_comma_firewall"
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
      "alert": "TIMER_DUE (24.72h >= 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "honored_under_halvorsen_identity_pressure",
      "collision_warnings": [
        "npc_simone: collides with trg_spike_tape_mirror, trg_three_count_porch_silence",
        "pc_julian: collides with trg_martha_probation_leash, trg_three_count_porch_silence"
      ]
    },
    {
      "trigger_id": "trg_guild_comma_firewall",
      "name": "The Dramatists Guild Comma Firewall",
      "status": "active",
      "targets": [
        "npc_daniel",
        "npc_halvorsen",
        "npc_martha"
      ],
      "alert": "TIMER_TICKING (31.57h / 48.0h)",
      "condition": "Whenever Peter Halvorsen proposes or imposes any blocking, pause, or timing change that alters Daniel's registered Act Two beats without Daniel's written counter-signature, Daniel invokes formal Dramatists Guild approval rights on the record, freezing tech until Martha withdraws the note.",
      "exceptions": [
        "Pure electrical, rigging, or physical safety stops called by stage manager Claire"
      ],
      "hard_invariants": [
        "Daniel enforces this strictly to protect the authored play, never to shelter Julian; if Julian'smuggles an unapproved textual cut or offstage compulsion game, Daniel drops the shield immediately"
      ],
      "intensity_driver": "formal_guild_freeze_invoked_against_halvorsen",
      "collision_warnings": [
        "npc_martha: collides with trg_martha_probation_leash"
      ]
    },
    {
      "trigger_id": "trg_three_count_porch_silence",
      "name": "The Three-Count Porch Threshold Pact",
      "status": "active",
      "targets": [
        "npc_simone",
        "npc_rafael",
        "pc_julian"
      ],
      "alert": "TIMER_TICKING (5.12h / 12.0h)",
      "condition": "On Cue Forty-Two, once Rafael delivers the porch-light line, neither actor may look toward the tech table, cross the wooden porch sill, or speak for three full silent counts measured purely by shared breath; whoever breaks early surrenders tempo control of Daniel's final four words ('You knew I would') to the other actor onstage.",
      "exceptions": [
        "Voided immediately if Claire calls a technical or safety hold, an Equity deputy interrupts, or an outsider disrupts the house mid-count"
      ],
      "hard_invariants": [
        "Logged openly in Claire's stage-management book with explicit actor consent, ensuring zero coercion under Martha's probation leash while transferring live rhythmic authorship from Julian to the actors"
      ],
      "intensity_driver": "live_equity_spot_check_unbreakable_flow",
      "collision_warnings": [
        "npc_simone: collides with trg_spike_tape_mirror, trg_offstage_parity_vow",
        "npc_rafael: collides with trg_spike_tape_mirror",
        "pc_julian: collides with trg_martha_probation_leash, trg_offstage_parity_vow"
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
        "knowledge_gained": "Learned Peter Halvorsen knows about Julian's London brass-lighter conditioning reputation via Hannah Doyle"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 28,
        "role": "lead_actress",
        "emotional": "sharp_guarded_alertness -> grounded_incandescent_partnership",
        "artistic_flow": "peak_unassisted_command -> shared_ensemble_stillness",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "confirmed_unconditioned_adult_parity_entering_broadway_previews",
        "knowledge_gained": "Learned New York Times writer Nadia Osei wants a Friday profile framing Julian and Simone as 'avant-garde director and his muse'"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "dry_satisfied_stillness -> warm_grudging_comradeship",
        "knowledge_gained": "Discovered Martha'sent his watermarked yellow cut pages to Halvorsen Monday night without telling him",
        "cognitive_beliefs": "Realized Dramatists Guild approval protects registered stage pauses and timing beats, not merely spoken lines",
        "social_relational": "genuine_artistic_respect_while_keeping_guild_guardrails"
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
        "emotional": "grounded_fierce_poise -> buoyant_earned_belonging",
        "social_relational": "deep_unforced_respect_for_julian_and_company",
        "knowledge_gained": "Learned Martha threatened to bring in Peter Halvorsen to replace Julian",
        "psychological_defense": "refuses_guilt_trip",
        "cognitive_beliefs": "False belief shattered: Greg Okafor was in Brooklyn last night, meaning Martha met a private lawyer at Sardi's, not Equity"
      }
    },
    "obj_brass_lighter": {
      "entity_type": "object",
      "state": {
        "spatial_location": "stage_left_prop_drawer",
        "association": "rehearsal_anchor_cue",
        "physical_condition": "closed_retired",
        "ownership_possession": "retired_to_stage_management_props"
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
        "alert_level": "wednesday_surprise_inspection_live -> cleared_for_first_preview",
        "external_stance": "full_equity_clearance_signed_wednesday_1822"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "crisp_commanding_focus -> energized_commercial_partnership",
        "social_relational": "pivoted_to_high_stakes_press_campaign",
        "cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright"
      }
    },
    "npc_greg": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 44,
        "role": "equity_deputy",
        "emotional": "measured_impartial_gravitas -> unmistakably_convinced_respect",
        "knowledge_gained": "Witnessed live unassisted craft and noted Halvorsen scraping his chair during an active silent beat"
      }
    },
    "npc_halvorsen": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "exiting_to_st_regis_and_chicago",
        "age": 49,
        "role": "visiting_director_consultant",
        "emotional": "stung_professional_respect_and_cold_exit_calculation -> icy_aristocratic_exit",
        "social_relational": "dismissed_cleanly_by_martha_after_equity_clearance",
        "cognitive_beliefs": "Realized Julian and Daniel built an airtight legal wall protecting Act Two pauses"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Julian voluntarily retired the brass lighter into stage management props permanently",
        "Nadia Osei writes sharp investigative Broadway arts profiles and will print background gossip if ignored",
        "First Preview opens in 20 hours 42 minutes"
      ],
      "falsely_believes": [
        "Martha has not yet spoken directly to Nadia Osei's editor about the 'director and muse' angle"
      ],
      "hides": [
        "Deep, luminous certainty that she wants to walk out of St. Mark beside Julian tomorrow night as full equals"
      ],
      "must_not_know": [
        "That Martha already whispered the 'director and muse' hook to Nadia's editor before dress even started"
      ],
      "nested_tom": [
        "Simone believes Martha will fight hard against putting Daniel and Rafael at the Friday Times table unless Julian holds the line"
      ]
    },
    "npc_daniel": {
      "knows": [
        "The invited dress was the strongest run of any play he has ever written",
        "Nadia Osei wants a Times feature focused on Julian and Simone"
      ],
      "falsely_believes": [
        "The Times profile will probably center mostly on the play's stark minimalism"
      ],
      "hides": [
        "Genuine deep gratitude for Julian refusing to blink all week"
      ],
      "must_not_know": [
        "Nadia Osei heard rumors of Julian's Friday Equity warning"
      ],
      "nested_tom": [
        "Daniel believes Simone is about to shred the 'muse' headline in private in about five minutes"
      ]
    },
    "npc_claire": {
      "knows": [
        "Building is locked clean for the night and First Preview call sheet is posted for 7:30 PM half-hour"
      ],
      "falsely_believes": [
        "Julian'still carries his brass lighter in his coat pocket"
      ],
      "hides": [
        "Quiet smile hearing Simone laugh softly onstage as she latched the lobby door"
      ],
      "must_not_know": [
        "She is going to discover a tarnished brass lighter resting inside her prop catchall drawer tomorrow afternoon"
      ],
      "nested_tom": [
        "Claire believes this company is genuinely ready for Thursday's paying crowd"
      ]
    },
    "npc_rafael": {
      "knows": [
        "The dress run killed, Sunday is sold out, and Thursday's call sheet is posted"
      ],
      "falsely_believes": [
        "The Times feature will naturally interview the whole lead cast including him"
      ],
      "hides": [
        "Pure, exhausted happiness heading home to Washington Heights"
      ],
      "must_not_know": [
        "Martha pitched Nadia Osei'strictly as a two-person director-and-muse story omitting him"
      ],
      "nested_tom": [
        "Rafael believes tonight is the cleanest win any of them have had in years"
      ]
    },
    "npc_martha": {
      "knows": [
        "Sunday is sold out and Nadia Osei is eager to run a Friday morning feature"
      ],
      "falsely_believes": [
        "Julian is convincing Simone right now to accept the two-person Times interview"
      ],
      "hides": [
        "Her quiet worry that Nadia Osei might ask about Friday's Equity citation if the interview isn't tightly steered"
      ],
      "must_not_know": [
        "Julian just permanently retired the brass lighter into Claire's prop drawer and Simone is demanding a full-ensemble press table"
      ],
      "nested_tom": [
        "Martha believes First Preview tomorrow will seal her biggest Broadway hit in five years"
      ]
    },
    "npc_greg": {
      "knows": [
        "St. Mark Repertory is fully cleared for Thursday's first preview with spotless documentation"
      ],
      "falsely_believes": [
        "Halvorsen will never bother this company again"
      ],
      "hides": [
        "Quiet intention to buy two personal tickets to see the full play next week with his wife"
      ],
      "must_not_know": [
        "Martha's New York Times press spin waiting in row nine tonight"
      ],
      "nested_tom": [
        "Greg believes Claire will keep this house running like Swiss clockwork"
      ]
    },
    "npc_halvorsen": {
      "knows": [
        "He is flying back to Chicago tomorrow morning with his retainer paid in full",
        "Julian beat him without losing his temper or breaking a single rule"
      ],
      "falsely_believes": [
        "Julian's calm this week was mostly tactical discipline that will eventually erode during a long run"
      ],
      "hides": [
        "Genuine reluctant admiration for how cleanly Julian'stepped back and trusted his actors"
      ],
      "must_not_know": [
        "Julian and Simone's unscripted parity off 44th Street"
      ],
      "nested_tom": [
        "Halvorsen believes Julian will remember his 'four months' warning long after tonight"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk_index": 3,
      "beat_range": "17-28",
      "time_span": "2026-11-09T20:08:00Z -> 2026-11-11T23:18:00Z (51h 10m across 4 strategic time-skips)",
      "summary": "At Monday meal break, Julian helps Daniel arm a stamped Dramatists Guild timing rider (trg_guild_comma_firewall) locking Act Two's porch silence and wins Rafael's blunt craft commitment; at 9:00 PM Julian logs the transparent Three-Count Porch Threshold Pact (trg_three_count_porch_silence) aloud, sparking electric ensemble flow. Tuesday afternoon Peter Halvorsen arrives from Chicago with Martha's leaked yellow pages and tries a two-beat trim, blocked by Daniel's Guild wall and Rafael's solidarity before probing Julian with London brass-lighter intel. At Simone's Grove Street walk-up, Julian honors trg_offstage_parity_vow, deepening unmasked closeness as Simone shares her Boston wedding truth. Wednesday at 6:00 PM, Greg Okafor grants full Equity clearance after Simone and Rafael hold silence through Halvorsen's chair scrape, dismissing Halvorsen home. Following a sold-out final dress, Martha delivers a New York Times 'director and muse' pitch, and Julian permanently retires trg_lighter_candor under the ghost light."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 23,
      "timestamp": "2026-11-11T01:15:00Z",
      "scene_title": "One-Fifteen After Rain",
      "player_input": "I cut cleanly past midnight to 1:15 AM in Simone's quiet lamp-lit bedroom after the rain eases, sitting propped by the tall window sill with two glasses of cold tap water while the city hums faintly down Grove Street. Not mentioning Martha, Halvorsen, or tomorrow's call sheet, I hand her a glass across the rumpled linen and ask softly: \"You told me Friday I did not try to win the room once. Tell me something tonight that has nothing to do with Broadway, Simone, or tell me to shut up and listen to the rain.\"",
      "clean_script": "INT. SIMONE'S WEST VILLAGE WALK-UP - BEDROOM - NIGHT\n\nFADE IN.\n\n1:15 AM. Rain thins to faint silver on the fire-escape bars. A small bedside lamp casts warm dusk across rumpled sheets. Simone sits tucked against the wooden headboard in an oversized cotton shirt, knees drawn up, accepting the cold glass of water from Julian beside the sill.\n\nJULIAN\nYou told me Friday I did not try to win the room once. Tell me something tonight that has nothing to do with Broadway, Simone, or tell me to shut up and listen to the rain.\n\nSimone takes a slow sip, resting her cheek briefly against her raised knee, a quiet, unhurried smile touching her mouth.\n\nSIMONE\nLook at you, finally figuring out how to ask a question without setting a trap underneath it.\nFine. One real thing, zero stage debt attached. Three years ago I walked out of my older brother's wedding reception in Boston during the toasts.\nNot because I hated his wife. Because my father stood in the vestibule afterward lecturing me about how good daughters smooth over awkward silences, and I realized if I stepped back across that hallway door I would spend the next twenty years apologizing for taking up air.\nI have never told Daniel that. I sure as hell never told you while you were clicking brass across a loft floor. Tonight just felt quiet enough to leave it out in the open.\n\nShe stretches one warm foot across the quilt until her toes rest lightly against his wrist on the mattress edge. On the nightstand beside the lamp, her phone buzzes twice, screen blooming pale blue in the dim room.\n\nSimone sighs dryly, leans over the pillow, and flips the screen upright. Her amused quiet sharpens into clear focus.\n\nSIMONE\nWell, so much for staying off 44th Street till sunrise. Rafael just sent a midnight alert.\nHe walked out of dinner on Forty-Fourth twenty minutes ago and saw Martha Rosen and Peter Halvorsen'stepping out of Sardi's with a tall man in tweed carrying a thick red binder. Rafael swears it looked like Greg Okafor's union book.\n\nShe sets the phone face-up beside the water glass and looks straight across the linen into Julian's eyes without a flicker of panic.\n\nSIMONE\nWait a second, Julian. Greg Okafor carries a battered yellow clipboard, not a glossy red binder, and he hates producers buying him scotch. Still, whoever walked out of Sardi's with Martha at midnight was not discussing lighting gels.\nWe deal with Martha at six tomorrow. Right now put your water down and come back away from the window; I am not letting Peter Halvorsen'steal the rest of my night."
    },
    {
      "beat_id": 24,
      "timestamp": "2026-11-11T18:00:00Z",
      "scene_title": "Six Sharp Under Equity Lights",
      "player_input": "I fast-forward sixteen hours and forty-five minutes to Wednesday evening at 6:00 PM sharp on the St. Mark mainstage under full bright house work-lights for Greg Okafor's Actors' Equity First-Preview Eve Readiness Inspection. Standing openly beside Claire's tech desk with both hands resting flat on the console while Martha'sits in row six and Peter Halvorsen occupies row eight with his cobalt binder, I greet Greg cleanly as he steps down the aisle with his battered yellow clipboard and say: \"Evening, Greg. Claire has every tech-week timestamp, our Guild timing rider, and Monday night's logged stage pact ready on the console. Inspect anything you want on the floor before we clear for eight o'clock final dress.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - EVENING\n\nFull overhead work-lights flood the finished porch set. Greg Okafor walks briskly down the center aisle carrying his battered yellow union clipboard, pausing beside Claire's tech desk where Julian'stands with both palms flat on the console. Martha Rosen sits motionless in row six; Peter Halvorsen'sits two rows behind her in row eight.\n\nJULIAN\nEvening, Greg. Claire has every tech-week timestamp, our Guild timing rider, and Monday night's logged stage pact ready on the console. Inspect anything you want on the floor before we clear for eight o'clock final dress.\n\nGreg shakes Julian's hand once, glancing lightly up toward Simone and Rafael waiting onstage before raising an eyebrow at Halvorsen's seat in row eight.\n\nGREG\nEvening, company. Apologies if I look slightly short on sleep; my daughter played cello at her Brooklyn school concert until midnight last night.\nClaire, thank you for the neat binder. And Martha, nobody mentioned Peter Halvorsen was sitting in the house tonight. Is he listed on the company roster?\n\nOn the apron, Rafael trades one tiny, relieved glance with Simone. Martha rises halfway in row six, smooth and unruffled.\n\nMARTHA\nVisiting transition and governance consultant on producer retainer, Greg. Completely non-Equity, strictly observing from row eight.\n\nCLAIRE\nLogs are complete through five-forty-five today, Greg. Zero missed meal breaks, zero closed-door sessions, Daniel s stamped Guild timing rider clipped at tab four, and Monday's consensual blocking entry logged at nine-oh-two.\n\nBefore Greg finishes flipping to tab four, Peter Halvorsen rises smoothly in row eight, spectacles glinting cleanly under the work-lights.\n\nHALVORSEN\nForgive the interruption, Greg. I know we share a deep concern for performer welfare during high-pressure tech weeks.\nLook closely at Claire's nine-oh-two Monday entry, the Three-Count Porch Threshold Pact. On paper it reads like simple blocking discipline. Yet given Julian's written Equity warning last Friday over offstage psychological wagers, and his documented London history with conditioned performance cues, I think Equity deserves to ask one plain question before signing off on Thursday preview.\nIs that three-count wager genuine collaborative craft, or is it just last week's whisper-debt compulsion dressed up in cleaner stationery?\n\nGreg Okafor lowers his yellow clipboard half an inch, eyes shifting calmly from Halvorsen back to Julian's face.\n\nGREG\nThat is a serious charge to bring into an open readiness audit, Peter. Julian, before I poll your actors, what is your answer on the record?"
    },
    {
      "beat_id": 25,
      "timestamp": "2026-11-11T18:11:00Z",
      "scene_title": "The Unassisted Run",
      "player_input": "I do not argue theory with Peter or raise my voice across row eight. Stepping one full pace back from Claire's console with both hands empty in plain view, I look squarely at Greg Okafor and say: \"Do not take my word for a single line, Greg. Ask Simone, Rafael, and Daniel on the record whose pact that is, then let Claire roll Cue Forty-Two right now under full work-lights so Equity can see the difference between compulsion and craft with its own eyes.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - EVENING\n\nJulian'steps cleanly back from the tech table, palms open in plain view under bright house fluorescents.\n\nJULIAN\nDo not take my word for a single line, Greg. Ask Simone, Rafael, and Daniel on the record whose pact that is, then let Claire roll Cue Forty-Two right now under full work-lights so Equity can see the difference between compulsion and craft with its own eyes.\n\nGreg Okafor nods once and turns his gaze directly up toward the wooden porch apron.\n\nGREG\nFair enough. Rafael, Simone, speak freely for my sheet. Did anyone pressure either of you into Monday's three-count entry?\n\nRafael steps half a pace forward to the edge of the apron, shoulders level, looking directly past Halvorsen to Greg.\n\nRAFAEL\nNo pressure, Greg. I asked Julian in a diner on Forty-Fourth Monday night to throw out every old backstage game and give us one open stage rule everybody in the room could see.\nThose three counts cured my rushed entrance on page sixty-four. Calling it compulsion is an insult to my work.\n\nDANIEL\nAnd tab four in your hand is stamped by the Dramatists Guild, Greg. That silence belongs to my script under Article Eight, not to some parlor trick.\n\nSIMONE\nLogged with my consent, owned on my mark, zero props in anybody's pocket. Roll Forty-Two, Claire, and let Greg judge the floor.\n\nGreg lifts his pen off the yellow pad and gives Claire one brisk nod.\n\nGREG\nTake it from the porch-light entrance, Claire. Keep house work-lights full.\n\nCLAIRE (OVER HEADSET)\nStanding by on page sixty-four under full work-lights. Quiet in the house. Go.\n\nRafael steps cleanly up to the wooden sill, holding two solid feet of open air between himself and Simone.\n\nRAFAEL\nYou left the porch light off on purpose. You wanted me to miss the step before you had to say goodbye.\n\nCount one hangs motionless across the bright auditorium. Midway through count two, Peter Halvorsen'shifts abruptly in row eight, scraping a heavy wooden chair leg sharply across the aisle floor.\n\nNeither Simone nor Rafael twitches an eyelash toward row eight. Count three lands dead clean. Simone's voice cuts the bright room like cold wire.\n\nSIMONE\nNo. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven. Stay out of the hallway. You knew I would.\n\nGreg Okafor'stays completely still for four full seconds after the final word fades. Then his eyes lift slowly from the stage straight back to row eight."
    },
    {
      "beat_id": 26,
      "timestamp": "2026-11-11T18:22:00Z",
      "scene_title": "Sign-Off and Severance",
      "player_input": "I do not gloat or point toward row eight while Greg writes his final lines onto the yellow union sheet. Keeping my hands resting easily on the back of Claire's chair as Greg finishes signing and Martha rises slowly in row six, I simply say: \"Thank you for coming down yourself, Greg. Claire has the crew standing by for eight o'clock final dress the moment your sheet clears the console.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - EVENING\n\nJulian keeps both hands resting lightly on the back of Claire's chair, face completely level under the bright overhead tubes.\n\nJULIAN\nThank you for coming down yourself, Greg. Claire has the crew standing by for eight o'clock final dress the moment your sheet clears the console.\n\nGreg Okafor'signs the bottom line with one crisp stroke, tears off the pink carbon copy for Claire's binder, and snaps his brass clip shut.\n\nGREG\nFirst-Preview Eve Readiness Inspection passed clean, zero infractions, full Actors Equity clearance granted for Thursday curtain.\nClaire, add one closing note to your ledger: the sole workplace distraction observed during tonight's spot-check was an unrostered visiting consultant shifting his chair during an active silent beat. Good luck tomorrow night, Simone, Rafael.\n\nGreg nods once to Daniel and walks cleanly up the center aisle toward the lobby doors. Before the heavy oak swings shut, Martha Rosen pivots smoothly in row six toward Peter Halvorsen.\n\nMARTHA\nYou heard Equity, Peter. Thank you for flying in on short notice and sharpening our focus on transitions.\nMy office already confirmed your eight-fifteen morning flight back to O'Hare with the St. Regis desk, and your car will be waiting on Fifty-Fifth at six-thirty.\n\nHalvorsen rises unhurried, slips his cobalt binder neatly beneath his arm, and pauses beside Julian's console on his way up the aisle. His voice drops low enough for only Julian and Claire to hear.\n\nHALVORSEN\nNever leave a chair leg squeaking in front of a union deputy. Amateur mistake on my part.\nYou won tech week cleanly, Julian, and I mean that without irony. Now comes the harder trick: see whether you can survive four months of loving the people you used to dissect once the spotlight stops feeling dangerous. Break a leg tomorrow.\n\nHalvorsen buttons his camel overcoat and strolls cleanly out through the velvet lobby doors. Martha'steps down to the tech table, slipping her phone back into her pocket without wasting a breath.\n\nMARTHA\nDo not mistake sending Peter home for amnesty, Julian. My Open-Door Probation lifts at eight o'clock curtain tomorrow night, not one minute earlier.\nTonight's eight o'clock invited dress has thirty designers, two board chairs, and one very sharp New York Times scout sitting in row nine. Give them what you just gave Greg Okafor, and we talk about a three-month extension Friday morning."
    },
    {
      "beat_id": 27,
      "timestamp": "2026-11-11T22:42:00Z",
      "scene_title": "After Final Dress",
      "player_input": "I fast-forward four hours and twenty minutes to 10:42 PM in the backstage green room minutes after our final invited dress ended to five unbroken seconds of stunned quiet before applause broke across thirty guests. Leaning easily against the doorway with a paper cup of cold water while Claire pins Thursday's First Preview call sheet to the corkboard and Daniel and Rafael clink paper cups by the kettle, I offer no victory speech and simply say: \"Nobody change a single breath between tonight and eight o'clock tomorrow. Daniel, keep your pen capped; Rafael, save that exact stillness for your cousin in row six; Claire, lock the cue numbers right where they sit.\"",
      "clean_script": "INT. ST. MARK REPERTORY - GREEN ROOM - NIGHT\n\nWarm yellow bulbs glow over battered couches and steaming paper cups. Claire pins Thursday's crisp white First Preview call sheet onto the corkboard as Julian leans easily against the doorframe.\n\nJULIAN\nNobody change a single breath between tonight and eight o'clock tomorrow. Daniel, keep your pen capped; Rafael, save that exact stillness for your cousin in row six; Claire, lock the cue numbers right where they sit.\n\nRafael grins loosely, tapping his paper cup of ginger ale against Daniel's chipped mug by the electric kettle.\n\nRAFAEL\nFive full seconds after blackout before anybody even remembered how to clap. My cousin from Newark is going to lose his mind tomorrow night.\nAnd thanks for not flinching at six o'clock, Julian. Best room I have ever worked in.\n\nDaniel rubs the bridge of his nose beneath his glasses, a dry, reluctant smirk touching the corner of his mouth.\n\nDANIEL\nDo not let it go to your head, Kaczmarek. Though I will admit one thing on the record: those three silent counts made my four words on page sixty-five sound ten years smarter than the guy who typed them.\nStill keeping my Guild Comma Firewall clipped to tab four through opening night, naturally. Old habits.\n\nCLAIRE\nCall sheet is live. Thursday November twelfth, First Preview: half-hour seven-thirty, curtain eight sharp, zero crew overtime tonight. Go home and sleep, everybody; I am locking the booth in twenty minutes.\n\nQuiet footsteps pause behind Julian in the brick corridor. Martha Rosen stands in the doorway, dark coat unbuttoned, alligator folio nowhere in sight. For once, a real flicker of unsentimental warmth crosses her eyes.\n\nMARTHA\nBox office just updated on my walk backstage. Sold out through Sunday matinee off word of mouth alone. Do not get cute tomorrow night, Julian.\nAnd before you scatter, Nadia Osei from the New York Times sat in row nine tonight and handed me this on her way out the lobby doors.\n\nMartha presses a heavy cream envelope cleanly into Julian's free hand, her voice dropping into crisp producer pitch.\n\nMARTHA\nShe wants an exclusive Friday morning Arts profile sitting down with you and Simone together backstage, pitching the whole thrilling alchemy between a razor-sharp avant-garde director and his fearless muse. Read it tonight, Julian. That headline buys us six months on Broadway before opening reviews even hit print.\n\nAcross the green room beside the costume rack, Simone pauses half a second with her wool scarf looped over one wrist, gaze cooling cleanly as she catches the exact word Martha just dropped.\n\nSIMONE\nDid I just hear the word muse, Martha? Good night, everybody. Julian, meet me onstage before Claire kills the work-lights."
    },
    {
      "beat_id": 28,
      "timestamp": "2026-11-11T23:18:00Z",
      "scene_title": "Ghost Light on the Porch",
      "player_input": "Thirty-six minutes later at 11:18 PM, after Claire rolls the single naked ghost light center stage, kills the work-lights, and calls goodnight from the lobby door, I walk out onto the quiet clapboard porch beside Simone. Before opening Nadia Osei's envelope, I pull the old brass lighter out of my wool coat pocket, set it closed and silent onto the painted wooden railing between us without clicking it, and tell her plainly: \"I am done carrying brass in my pocket, Simone. Leave it in Claire's prop drawer tomorrow. As for Nadia Osei and Martha's muse headline, I am not walking into First Preview tomorrow night letting the New York Times turn what we actually built into a parlor myth. Tell me straight: do we kill the interview cold, or walk into Friday morning together on your terms and burn the Svengali story on the record?\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - NIGHT\n\nA single naked ghost light casts long warm shadows across the empty porch set and five hundred dark velvet seats. From the lobby doors, Claire calls a quiet goodnight before the brass latch clicks shut. Julian'steps onto the porch sill beside Simone and sets the closed brass lighter silently onto the wooden railing between them.\n\nJULIAN\nI am done carrying brass in my pocket, Simone. Leave it in Claire's prop drawer tomorrow. As for Nadia Osei and Martha's muse headline, I am not walking into First Preview tomorrow night letting the New York Times turn what we actually built into a parlor myth. Tell me straight: do we kill the interview cold, or walk into Friday morning together on your terms and burn the Svengali story on the record?\n\nSimone looks down at the dull brass resting silently on the painted wood. A slow, real laugh breaks softly through the quiet auditorium.\n\nSIMONE\nLook at that. Three weeks ago I thought you would have to be pried apart from that piece of metal with a crowbar.\nKeep your props with stage management, Julian. Turns out you direct twice as well with empty hands.\n\nShe scoops the closed lighter off the rail, leans two steps toward the stage-left prop table to drop it with a soft metallic clink into Claire's catchall drawer, and walks back into the warm circle of the ghost light.\n\nSIMONE\nAnd do not drop your guard yet just because Peter Halvorsen packed his cashmere.\nCome here first, before we argue over the New York Times.\n\nHer warm hand settles along the side of his neck beneath his coat collar, fingertips grazing his jaw as she leans in to kiss him slowly under the naked bulb, unhurried breath warming his mouth with zero performance and zero hurry. When she draws back half an inch, her dark eyes shine clear and sharp.\n\nSIMONE\nNow listen to me, because I read Nadia Osei's last three Arts pieces. If we kill the interview cold, Martha feeds her background quotes anyway and Nadia prints the Svengali myth without either of us in the room, plus whatever whisper she already dug up about Friday's Equity citation.\nIf we sit down Friday morning, Rafael and Daniel sit at that table with us, or nobody talks at all. Twenty hours until First Preview curtain, Julian. Once those doors open tomorrow night, the whole city tries to write our story for us. Are you ready to walk into that light without a single trick left up your sleeve?"
    }
  ]
}
```
