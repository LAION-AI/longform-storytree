# Subagent Rollout Handoff Pack — Chunk 02

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `9` → Beat `16` (`8` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-06T10:11:00Z` (Friday, Nov 06, 2026 — 10:11 AM UTC)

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
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 9,
  "current_clock_iso": "2026-11-06T10:11:00Z",
  "current_day_label": "Friday, Nov 06, 2026 — 10:11 AM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_lighter_candor",
      "name": "The Brass Lighter Threshold Cue",
      "status": "active",
      "targets": [
        "npc_simone"
      ],
      "alert": "TIMER_TICKING (0.0h / 6.0h)",
      "condition": "Conditioned over three weeks of late-night method exercises: whenever Julian clicks his brass lighter once in quiet proximity, Simone drops her polished defensive stage-mask and speaks with raw, startling personal candor—while consciously noticing and resenting how fast her armor drops.",
      "exceptions": [
        "Never fires in press interviews or when union equity reps are present"
      ],
      "hard_invariants": [
        "Simone retains full agency and sharp wit; can choose silence over speech, but cannot fake polite polish while the cue rings"
      ],
      "intensity_driver": "inverted_reciprocal_candor_on_julian",
      "collision_warnings": [
        "npc_simone: collides with trg_spike_tape_mirror"
      ]
    },
    {
      "trigger_id": "trg_daniel_equity_clock",
      "name": "Actors' Equity Inquiry Clock",
      "status": "active",
      "targets": [
        "npc_daniel",
        "npc_claire"
      ],
      "alert": "TIMER_TICKING (0.0h / 24.0h)",
      "condition": "If Julian crosses an offstage boundary witnessed by two cast members, Daniel triggers a formal producer/Equity review within 24 hours threatening to pull Julian off the production before previews.",
      "exceptions": [
        "Only triggers on observable offstage conduct Daniel actually learns about (strict Fog of War)"
      ],
      "hard_invariants": [
        "Daniel genuinely loves the script and believes Julian's brilliance is dangerous"
      ],
      "intensity_driver": "formal_24h_inquiry_triggered"
    },
    {
      "trigger_id": "trg_spike_tape_mirror",
      "name": "The Whisper-Debt Rehearsal Compact",
      "status": "suppressed",
      "targets": [
        "npc_simone",
        "npc_rafael"
      ],
      "alert": "TIMER_DUE (35.32h >= 12.0h)",
      "condition": "Whenever Rafael enters on the Act Two downstage cross before Simone finishes her breath, both actors must hold whisper volume and zero physical contact; whoever breaks silence first owes the other one unguarded biographical truth in the wings before the next entrance.",
      "exceptions": [
        "Suspended during producer walk-throughs, Equity union audits, or technical stops called by Claire"
      ],
      "hard_invariants": [
        "Both actors retain full agency to refuse publicly or step off the mark; turns private candor into live dramatic pressure without removing consent"
      ],
      "intensity_driver": "suspended_by_equity_observer_exception",
      "collision_warnings": [
        "npc_simone: collides with trg_lighter_candor"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "emotional": "razor_focused",
        "producer_patience": "thin"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 28,
        "role": "lead_actress",
        "emotional": "commanding_lucid_fire -> unguarded_equal_resolve",
        "artistic_flow": "coiled_competitive_readiness -> authentic_unscripted_flow",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "chose_authentic_unscripted_partnership_over_games"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "cutting_prosecutorial_challenge -> shaken_grudging_unease",
        "knowledge_gained": "Learned directly from Simone that she requested the three Act Two page cuts herself",
        "cognitive_beliefs": "Ego-spectacle theory shattered on the floor",
        "social_relational": "refuses_to_withdraw_inquiry_yet_unsure_of_text"
      }
    },
    "npc_claire": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "lighting_booth",
        "age": 31,
        "role": "stage_manager_witness",
        "emotional": "weary_professional_frankness",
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
        "emotional": "blunt_self_possessed_candor -> sharp_ambivalent_respect",
        "social_relational": "aligned_with_simone_and_cut_pages",
        "knowledge_gained": "Heard Julian's entire post-11 PM brass lighter proposition verbatim",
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
        "alert_level": "elevated -> formal_audit_live",
        "external_stance": "martha_and_equity_deputy_arriving_1100"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Julian did not blink when offered the Equity exit door and committed to zero tricks",
        "She returned his lighter into his coat pocket on equal terms after clicking it at him",
        "Martha Rosen and Greg Okafor are ninety seconds away"
      ],
      "falsely_believes": [
        "Julian might still try to deflect her question about Monday's threat if he panics about the elevator"
      ],
      "hides": [
        "If Julian gives her one unvarnished sentence of truth right now, she is ready to call her agent at lunch and turn down the streaming series for good"
      ],
      "must_not_know": [
        "The exact terms of Martha's Monday 72-hour ultimatum (unless Julian tells her next beat!)"
      ],
      "nested_tom": [
        "Simone believes Julian realizes she did not put that lighter in his coat out of obedience, but out of deliberate adult choice"
      ]
    },
    "npc_daniel": {
      "knows": [
        "Simone and Rafael both chose the yellow cut pages without any parlor rules attached",
        "Simone returned Julian's brass lighter into his coat pocket publicly",
        "Martha Rosen and Greg Okafor are ninety seconds from entering"
      ],
      "falsely_believes": [
        "Greg Okafor has no knowledge that Daniel secretly recorded Tuesday's rehearsal without cast consent"
      ],
      "hides": [
        "He is suddenly torn between wanting Julian disciplined and realizing this cut version of Act Two might be the best theater he has ever written"
      ],
      "must_not_know": [
        "Claire flagged his covert Tuesday audio to Greg Okafor",
        "Martha's private Monday 72-hour ultimatum"
      ],
      "nested_tom": [
        "Daniel believes Martha will still grill Julian hard over the hallway wager even if Simone defends the script cuts"
      ]
    },
    "npc_claire": {
      "knows": [
        "Martha Rosen and Greg Okafor just buzzed the freight elevator early at 10:11 AM",
        "Simone publicly returned Julian's lighter on her own terms and backed the yellow cut pages",
        "trg_spike_tape_mirror is now formally suspended under Equity observer presence"
      ],
      "falsely_believes": [
        "The only remaining bombshell is Greg Okafor questioning Daniel about his covert recording"
      ],
      "hides": [
        "She is silently rooting for Julian to keep his mouth clean for the next two hours so this show actually opens"
      ],
      "must_not_know": [
        "Martha's private Monday 72-hour firing ultimatum"
      ],
      "nested_tom": [
        "Claire believes Daniel has no idea Greg Okafor is going to ask him about union recording consent"
      ]
    },
    "npc_rafael": {
      "knows": [
        "Simone chose the yellow cut pages and killed the parlor games cleanly",
        "Martha Rosen and Equity deputy Greg Okafor arrive in ninety seconds"
      ],
      "falsely_believes": [
        "Julian is sweating mainly over the Equity complaint rather than a separate Monday ultimatum"
      ],
      "hides": [
        "He is genuinely excited to run Act Two cold in front of Martha right now"
      ],
      "must_not_know": [
        "Martha's Monday 72-hour firing ultimatum"
      ],
      "nested_tom": [
        "Rafael believes Simone just took control of the entire loft without raising her voice once"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [],
  "recent_beats": [
    {
      "beat_id": 3,
      "timestamp": "2026-11-04T22:52:00Z",
      "scene_title": "Five Minutes to Eleven",
      "player_input": "I let them run the Act Two confrontation four times straight until 10:52 PM, then during the fifth take I click the work-light dimmer down thirty percent myself and stay silent in the wings while Rafael crowds Simone's downstage mark early.",
      "clean_script": "INT. ST. MARK REPERTORY - REHEARSAL STAGE - NIGHT\n\nThe overhead work-lights sink thirty percent into amber shadow. Sweat shines along Rafael's temple as he steps onto Simone's downstage tape two beats early.\n\nNeither moves back. Six inches separate their wool sleeves. Simone holds her breath on the dead count.\n\nRAFAEL (WHISPERING)\nYou left the porch light off on purpose. You wanted me to miss the step and break my neck before you had to say goodbye.\n\nThat line is not in Daniel's script. In row four, Daniel's red pen stops dead above his pad.\n\nSIMONE (WHISPERING)\nNo. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven.\nKeep your coat on. Stay out of the hallway.\n\nFor five full seconds nobody in the loft coughs, shifts, or turns a page. Rafael blinks first, exhaling a dry laugh under his breath.\n\nRAFAEL\nDamn it. I broke half a beat before you did.\nI know the deal. Wings, before we pack. Do not grin like that, Simone, you felt the floor drop too.\n\nCLAIRE (OVER MIC)\nTen-fifty-five. Five minutes to Equity hard out. Bring work-lights back to full, please, Julian. Safety code.\n\nThe fluorescents snap bright. Daniel walks briskly up the center aisle straight past Julian toward the stage-manager stairs.\n\nDANIEL\nCall it now, Claire. We are five minutes out and he is already dimming house rigs from the wings without booth clearance.\nAnd before anyone confuses adrenaline with genius, half of that exchange was ad-libbed off my text because you ran them ragged for ninety minutes.\n\nSIMONE\nWait a second. You just sat through the first real forty seconds this play has had in three weeks, Daniel, and your note is about the dimmer switch?\n\nDANIEL\nMy note is about consent, equity hours, and an unauthorized offstage confession Rafael apparently still owes you in the wings after ten-fifty-five.\nCheck the booth clock, Julian. Keep this rehearsal running one minute past eleven, or pull anyone into a corner off the clock, and Martha gets more than an email tomorrow. She gets Tuesday's audio too.\n\nCLAIRE (OVER MIC)\nHold everything. Did you just say audio, Daniel? Recording inside an Equity rehearsal room without written cast consent is a union violation all by itself.\n\nDANIEL\nIt was a voice memo of my own pages running late in the back row, Claire. Keep the lights up and sign the sheet at eleven."
    },
    {
      "beat_id": 4,
      "timestamp": "2026-11-04T23:08:00Z",
      "scene_title": "Custody of the Brass",
      "player_input": "After Claire officially signs off the Equity sheet at 11:00 PM and everyone packs coats in the backstage corridor, I catch Simone alone by the freight elevator while Rafael is still tying his boots ten feet away within earshot. I slip my brass lighter onto the steel shelf between us without clicking it and say: \"Keep it until Friday's stumble-through. If you ever want the rehearsed armor off when the room is empty, put it back in my coat pocket yourself; if you leave it on Claire's desk before call tomorrow, I drop every game and direct the play straight.\"",
      "clean_script": "INT. ST. MARK REPERTORY - BACKSTAGE CORRIDOR - NIGHT\n\nRain ticks against the alley freight glass. Ten feet down the brick wall, Rafael bends over his boot laces, eyes lifting at the dull clink of brass on steel.\n\nJulian sets the unclicked lighter on the freight shelf between himself and Simone, keeping one step of corridor air between them.\n\nJULIAN\nKeep it until Friday's stumble-through. If you ever want the rehearsed armor off when the room is empty, put it back in my coat pocket yourself; if you leave it on Claire's desk before call tomorrow, I drop every game and direct the play straight.\n\nSimone looks down at the tarnished brass, then up at Julian's face. Neither reaches for the shelf for three slow beats.\n\nSIMONE\nYou are clever, Julian. Handing the key to the lock sounds generous right up until you notice you still wrote both doors.\nStill, ten minutes ago on that floor, I did not need your key at all. Did you notice that, or were you too busy watching me to watch yourself?\n\nShe slides the lighter off the steel ledge and drops it into her wool coat pocket.\n\nDown the brick wall, Rafael straightens up, slinging his canvas bag across his shoulder.\n\nRAFAEL\nGood timing. I still owe a biographical truth before I leave the building, Simone, so take it while the corridor is cheap.\nI did not take this gig for Daniel's poetry. My agent told me Julian breaks leads into Tony contenders, and I wanted a front-row seat to see whether you cracked first or he did.\nTonight looked like a draw. See you both at ten tomorrow.\n\nThe stairwell door behind them clicks open. Daniel steps out carrying a wet black umbrella he left by the fire extinguisher, stopping dead at the sight of all three of them past eleven.\n\nDANIEL\nEleven-oh-eight. Signed out at eleven, still holding court by the freight lift with personal wagers and a pocket lighter.\nDo not bother explaining, Julian. Rafael heard it, I saw it, and I am done pretending this loft is a normal rehearsal room.\nGoodnight, Simone. Take a cab home in this rain.\n\nDaniel pushes through the alley fire door into the wet Hell's Kitchen dark. The steel latch bangs shut behind him.\n\nSIMONE\nWell. Looks like Friday just got crowded, Julian. Try not to look so pleased when a house starts burning."
    },
    {
      "beat_id": 5,
      "timestamp": "2026-11-06T09:40:00Z",
      "scene_title": "The Empty Blotter",
      "player_input": "I fast-forward thirty-four hours to Friday morning at 9:40 AM, twenty minutes before the Act Two stumble-through call. I arrive early with two black coffees, walk straight to Claire's stage-manager desk to check whether my brass lighter is sitting on her callboard, and ask Claire quietly who Martha Rosen called first after Daniel's email.",
      "clean_script": "INT. ST. MARK REPERTORY - REHEARSAL LOFT - MORNING\n\nGray Friday daylight washes across empty spike tape. Claire's blotter holds a crisp yellow Actors' Equity notice envelope and a red-tabbed memo from Martha Rosen's office. No brass lighter sits anywhere on the desk.\n\nClaire slides one black coffee toward her elbow without lifting her eyes from the call sheet.\n\nCLAIRE\nIf you are looking for your hardware, Julian, it never touched my desk yesterday or this morning. Either Simone threw it in the Hudson or it is still warming her coat pocket.\nAnd thanks for the coffee, though you are going to need both cups before eleven.\n\nShe taps the yellow Equity envelope with the eraser end of her pencil.\n\nCLAIRE\nDaniel sent his formal complaint at one-twelve Thursday morning. Attached forty seconds of Tuesday's audio where you told Simone polite actors rot in regional theater.\nMartha did not call you first. She called Equity deputy Greg Okafor at eight-thirty Thursday, and then her associate pulled Rafael into a conference room after yesterday's dry tech.\n\nClaire finally looks straight up at Julian, flat and unsentimental.\n\nCLAIRE\nRafael did not lie for you, and he did not invent drama either. He quoted your Wednesday hallway proposition word for word.\nOut of context, on a printed legal memo, handing a lead actress a lighter at eleven-oh-eight and telling her to slip it in your coat pocket when the room is empty reads like a textbook harassment exhibit.\nMartha revoked closed-door rehearsals effective immediately. She and Greg Okafor are sitting in row four for the eleven o'clock stumble-through.\n\nShe turns her pencil point toward the hallway.\n\nCLAIRE\nOne piece of mercy nobody in Martha's office knows yet. Simone sat through all of Thursday's dry blocking without mentioning a word about Monday's page cuts.\nWhich means Daniel still thinks you butchered his play on an ego trip, and Simone is sitting on the one fact that flips your motive back to craft.\nWhy she stayed quiet all day yesterday, I could not tell you. Rafael is already in the green room if you want to test the temperature before call."
    },
    {
      "beat_id": 6,
      "timestamp": "2026-11-06T09:52:00Z",
      "scene_title": "The Open Doorstop",
      "player_input": "I leave the second coffee on Claire's desk and walk into the green room where Rafael is marking his script alone. I close the door halfway so it stays propped open to Equity code, lean against the doorframe, and say: \"Martha's associate told Claire you quoted my hallway line verbatim. Tell me whether you handed Daniel ammunition because you think I'm ruining the play, or because you finally felt what Act Two costs when you stop auditioning for approval.\"",
      "clean_script": "INT. ST. MARK REPERTORY - GREEN ROOM - MORNING\n\nJulian nudges the green-room door halfway shut, leaving the rubber doorstop wedged cleanly in plain sight of the corridor.\n\nJULIAN\nMartha's associate told Claire you quoted my hallway line verbatim. Tell me whether you handed Daniel ammunition because you think I'm ruining the play, or because you finally felt what Act Two costs when you stop auditioning for approval.\n\nRafael sets his pencil neatly across page sixty-four and leans back in the folding chair, studying Julian without flinching.\n\nRAFAEL\nCute doorstop, Julian. Very compliant.\nLet us skip the part where you try to turn a union interview into an acting note. Martha's lawyer looked me in the eye and asked what was said by the freight lift at eleven-oh-eight.\nI have four hundred bucks left in my checking account and my first Broadway principal contract. I am not lying to an Equity inquiry to protect a director who left his own brass lighter on a shelf in front of witnesses.\n\nHe flips his yellow pages shut, voice dropping half a register.\n\nRAFAEL\nNow ask the honest half of your question. Do I think you are ruining the play?\nNo. Wednesday night at ten-fifty-two was the best forty seconds I have put onstage in four years, and it scared the hell out of me because it worked.\nWhat I cannot tell, Julian, is whether you are using real craft to unlock Act Two, or using Act Two as velvet cover to play chicken with Simone after hours.\nBecause if Martha pulls you at eleven and hands this show to some safe house-director, I go right back to standing upstage like a lamp post.\n\nRafael stands, slides his yellow script under his arm, and nods toward the open doorway.\n\nRAFAEL\nSo here is your free tip, off any union sheet. Daniel rode up in the elevator two minutes ago carrying fresh white prints of his uncut Act Two monologue.\nHe is out on the stage right now trying to hand them to Simone before call.\nIf you actually care about Wednesday night more than winning a private game, go deal with the text. Keep your hands where the booth can see them."
    },
    {
      "beat_id": 7,
      "timestamp": "2026-11-06T10:04:00Z",
      "scene_title": "The White Pages",
      "player_input": "I walk out onto the empty stage just as Daniel is handing Simone the restored uncut white pages near center spike tape. I don't step onto her mark and I don't ask for my lighter back. I stand squarely behind the director's table in full view of the booth and say: \"If you want the three explanatory pages back in Act Two, Daniel, we run them cold at eleven in front of Martha and the Equity deputy. Simone gets to decide which version she's willing to stand inside when the lights come up.\"",
      "clean_script": "INT. ST. MARK REPERTORY - REHEARSAL STAGE - MORNING\n\nJulian stops squarely behind the director's table in full sight of the booth glass. Rafael leans silently against the proscenium arch ten paces away.\n\nJULIAN\nIf you want the three explanatory pages back in Act Two, Daniel, we run them cold at eleven in front of Martha and the Equity deputy. Simone gets to decide which version she's willing to stand inside when the lights come up.\n\nDaniel lowers his blue folder an inch, giving Julian a tight, triumphant smile.\n\nDANIEL\nHow democratic all of a sudden. Funny what a yellow Equity envelope does for a director's manners.\nGo ahead, Simone. Tell him you are tired of being carved up for an ego stunt and let us put the spine of the scene back where it belongs.\n\nSimone looks down at the fresh white sheets in her left hand. Her right hand stays tucked deep inside her wool coat pocket.\n\nSIMONE\nStop talking about me like a hostage you just untied from a radiator, Daniel.\nJulian did not ambush your pages to show off. I walked into his office Monday night after blocking and asked him to cut all three of them myself.\n\nDead quiet settles over the taped floor. Even Rafael shifts his weight off the arch.\n\nDANIEL\nWhat? Monday night? Simone, those pages are the reason the audience understands why she stays.\n\nSIMONE\nNo, Daniel. Those pages are a polite press release explaining her grief so nobody in row four gets uncomfortable.\nI turned down a streaming deal that would have bought my mother a house in Vermont because I wanted to feel what happened on this floor Wednesday night. Not recite a book report.\n\nDaniel's grip crumples the corner of his blue folder. He steps one pace closer to the tape, eyes dropping sharply to her coat pocket.\n\nDANIEL\nFine. You wanted the cut. That still does not erase Tuesday's recording, and it sure as hell does not erase eleven-oh-eight by the freight lift.\nDo not stand here lecturing me about artistic purity while you still have Julian's brass lighter sitting in your right coat pocket, Simone.\nRafael quoted the wager word for word. Tell the booth why you kept it instead of dropping it on Claire's desk.\n\nSimone's fingers close visibly around the shape inside her pocket. She does not look at Daniel; her gaze locks straight onto Julian behind the table.\n\nCLAIRE (OVER MIC)\nTen-oh-six. Fifty-four minutes until Martha and Greg Okafor walk through that door. Whatever is in anybody's pocket, settle it before call."
    },
    {
      "beat_id": 8,
      "timestamp": "2026-11-06T10:11:00Z",
      "scene_title": "Ninety Seconds to the Elevator",
      "player_input": "I stay behind the director's table with both hands flat on the yellow script pages so nobody can claim I'm crowding the floor. Looking straight at Simone while Daniel watches her coat pocket, I say: \"Tell him the truth about the lighter too, Simone. If you want to drop it on Claire's desk right now and hand me to Equity, do it. If we're keeping the cut, we keep it without a single trick left in the room.\"",
      "clean_script": "INT. ST. MARK REPERTORY - REHEARSAL STAGE - MORNING\n\nJulian presses both palms flat onto the yellow script pages. Simone lets the crisp white monologue sheets drift down onto a folding chair beside Daniel.\n\nJULIAN\nTell him the truth about the lighter too, Simone. If you want to drop it on Claire's desk right now and hand me to Equity, do it. If we're keeping the cut, we keep it without a single trick left in the room.\n\nSimone pulls the tarnished brass lighter from her coat pocket, holding it cleanly in the light so Daniel, Rafael, and the booth glass all see it.\n\nSIMONE\nHere is the truth, Daniel. He used this cheap piece of brass for three weeks to strip my polite voice off, and I hated how fast it worked.\nWednesday night he handed it to me unclicked and gave me the exit door. I kept it in my coat because I wanted to see whether the man behind the table could survive one hour without pulling a string.\n\nShe crosses straight to the director's table, stopping two feet from Julian's flat hands. Nobody in the loft moves.\n\nWith one deliberate flick of her thumb, Simone clicks the brass lighter once inches from Julian's wrist, then slides it straight into the pocket of his wool coat draped over the chair.\n\nThe single metallic snap rings clear across the quiet room.\n\nSIMONE\nMy turn to click it, Julian. No tricks left in the room means you too.\nWe are running the yellow cut pages at eleven. Rafael, give me Wednesday night again without a single wager attached.\n\nRAFAEL\nDone. Yellow pages, no parlor rules. Look alive, Daniel, she just saved your second act.\n\nDaniel stares at his white sheets lying on the folding chair, then at Julian's coat pocket. His voice comes out lower, rougher.\n\nDANIEL\nYou two are out of your minds. I am not deleting Tuesday's audio, Julian, and I am not lying to Martha either.\nIf the yellow pages earn their keep in front of Martha, fine. We fight about the script like adults after Equity leaves.\n\nSimone stays two feet from the table, voice dropping low enough for Julian alone.\n\nSIMONE\nNow pay your own rider before the room fills up. What did Martha Rosen actually threaten you with on Monday?\n\nThe booth intercom buzzes sharp overhead.\n\nCLAIRE (OVER MIC)\nScratch fifty minutes, everybody. Front desk just buzzed. Martha Rosen and Equity deputy Greg Okafor showed up early.\nThey are in the freight elevator right now. You have ninety seconds."
    }
  ]
}
```
