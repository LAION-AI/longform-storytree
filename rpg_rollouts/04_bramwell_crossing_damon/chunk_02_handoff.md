# Subagent Rollout Handoff Pack — Chunk 02

- **Scenario:** `bramwell_crossing_damon` — *Bramwell Crossing: The Red Vervain*
- **Beat Window:** Beat `9` → Beat `16` (`8` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-10-31T20:13:00Z` (Saturday, Oct 31, 2026 — 08:13 PM UTC)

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
  "scenario_id": "bramwell_crossing_damon",
  "next_beat_id": 9,
  "current_clock_iso": "2026-10-31T20:13:00Z",
  "current_day_label": "Saturday, Oct 31, 2026 — 08:13 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_vervain_immunity_gate",
      "name": "Vervain Compulsion Hard Shield",
      "status": "active",
      "targets": [
        "npc_clara",
        "npc_sheriff_martha"
      ],
      "alert": "TIMER_DUE (45.42h >= 24.0h)",
      "condition": "Any eye-contact compulsion attempted against an adult wearing or ingesting fresh vervain fails silently—allowing a clever human to FAKE compliance while secretly gathering evidence against Damian.",
      "exceptions": [
        "Only breaks if vervain is physically removed AND leaves the bloodstream after 24 hours"
      ],
      "hard_invariants": [
        "Damian CANNOT compel Clara while obj_vervain_locket is intact; must win her trust or outmaneuver her without supernatural shortcuts"
      ],
      "intensity_driver": "silent_block_counter_bluff",
      "collision_warnings": [
        "npc_clara: collides with trg_henrik_vervain_ledger_wager"
      ]
    },
    {
      "trigger_id": "trg_isabel_selective_amnesia",
      "name": "Isabel's Conditional Midnight Recall",
      "status": "active",
      "targets": [
        "npc_isabel"
      ],
      "alert": "TIMER_TICKING (0.0h / 12.0h)",
      "condition": "Compelled by Damian three nights ago to forget his fangs while staying fiercely drawn to covering the Founders' Council corruption—EXCEPT if Sheriff Martha directly mentions the 1864 cellar fire, Isabel's suppressed memory threatens to fracture back through in vivid sensory flashes.",
      "exceptions": [
        "Does not fire from casual town gossip; requires exact 1864 cellar fire cue"
      ],
      "hard_invariants": [
        "Isabel remains sharp, witty, and fiercely independent in all non-compelled domains"
      ],
      "intensity_driver": "fracturing_critical_recall",
      "collision_warnings": [
        "npc_isabel: collides with trg_isabel_silver_cufflink_tell"
      ]
    },
    {
      "trigger_id": "trg_isabel_silver_cufflink_tell",
      "name": "Isabel's Silver-Glass Confession Loop",
      "status": "active",
      "targets": [
        "npc_isabel"
      ],
      "alert": "TIMER_TICKING (0.05h / 6.0h)",
      "condition": "Whenever Isabel sits across from any Founders' Council member holding wine or bourbon, she feels an urgent journalistic compulsion to ask one politely lethal follow-up question about the 1864 land deeds and leave a coded voice memo on Damian's burner phone within 30 minutes detailing their exact tell.",
      "exceptions": [
        "Pauses automatically if her source faces imminent physical danger",
        "Pauses immediately if Clara directly asks Isabel to stop digging"
      ],
      "hard_invariants": [
        "Isabel retains full analytical intelligence, editorial pride, and sharp wit; she rationalizes the urge as Pulitzer-grade instinct rather than blind obedience"
      ],
      "intensity_driver": "gala_confrontation_triggered",
      "collision_warnings": [
        "npc_isabel: collides with trg_isabel_selective_amnesia"
      ]
    },
    {
      "trigger_id": "trg_henrik_vervain_ledger_wager",
      "name": "The Two-Glass Gala Wager",
      "status": "active",
      "targets": [
        "npc_henrik",
        "npc_clara"
      ],
      "alert": "TIMER_DUE (24.85h >= 24.0h)",
      "condition": "Binding 24-hour honor pact for Saturday's Founders' Heritage Gala: Damian swears zero feeding and zero compulsion inside the Gala Pavilion; Henrik swears not to expose Damian to Sheriff Martha; neither brother may take Clara's 1864 copy or touch obj_vervain_locket by force. Clara's counter-clause: one direct lie about the 1864 cellar sends her copy to Martha by Sunday noon.",
      "exceptions": [
        "Does not apply outside Gala grounds",
        "Suspended if Sheriff Martha initiates lethal vervain force first"
      ],
      "hard_invariants": [
        "Forces Damian to navigate Gala threats and earn Clara's trust strictly without supernatural shortcuts while Henrik audits every move"
      ],
      "intensity_driver": "Maximum pressure during Saturday's Heritage Gala when Martha springs the cider trap and Isabel's memory fractures",
      "collision_warnings": [
        "npc_clara: collides with trg_vervain_immunity_gate"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_damian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "founders_archive_steps",
        "emotional": "amused_wary -> intrigued_sharpened",
        "blood_thirst": "managed",
        "knowledge_gained": "martha_spiking_gala_punch_with_vervain_cider"
      }
    },
    "npc_clara": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "heritage_gala_veranda",
        "age": 25,
        "role": "municipal_archivist_vervain_wearer",
        "emotional": "luminous_unflinching -> exposed_hopeful",
        "vervain_protected": true,
        "social_relational": "high_stakes_trust_gambit",
        "psychological_defense": "fake_compliance_bluff_active",
        "knowledge_gained": "damian_attempted_compulsion_and_failed",
        "cognitive_beliefs": "both_brothers_share_1864_past_and_damian_risks_restraint"
      }
    },
    "npc_henrik": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "founders_archive_steps",
        "age": 160,
        "role": "restrained_vampire_brother",
        "emotional": "controlled_urgency -> startled_respect",
        "social_relational": "challenges_damian_hollow_control",
        "knowledge_gained": "clara_wears_vervain_and_faked_thursday_compliance"
      }
    },
    "npc_sheriff_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "heritage_gala_portrait_gallery",
        "age": 46,
        "role": "founders_council_hunter",
        "emotional": "biting_tactical -> stalled_impatient",
        "cognitive_beliefs": "confirms_both_halvorsen_brothers_in_town",
        "social_relational": "baits_isabel_with_1864_cue"
      }
    },
    "npc_isabel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "creek_tavern",
        "age": 27,
        "role": "journalist_compelled_informant",
        "emotional": "horrified_lucid_betrayal -> fierce_demanding_clarity",
        "cognitive_beliefs": "rationalizes_compulsion_as_own_breakthrough",
        "knowledge_gained": "recalled_damian_fangs_and_tuesday_compulsion",
        "social_relational": "confronts_damian_over_free_will"
      }
    },
    "obj_vervain_locket": {
      "entity_type": "object",
      "state": {
        "spatial_location": "heritage_gala_veranda_railing",
        "status": "physically_removed_24h_clearance_started",
        "ownership_possession": "set_down_in_trust_gambit"
      }
    },
    "obj_bourbon_glass_clara": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_clara",
        "spatial_location": "founders_archive_steps",
        "physical_condition": "shattered_on_steps"
      }
    },
    "obj_gala_seating_proof": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "pc_damian",
        "spatial_location": "founders_archive_steps",
        "physical_condition": "dry_decoy_seating_chart"
      }
    },
    "grp_founders_council": {
      "entity_type": "group_or_faction",
      "state": {
        "alert_level": "high_two_targets_confirmed -> tactical_lockdown_armed"
      }
    },
    "obj_damian_burner_phone": {
      "entity_type": "object",
      "state": {
        "functional_or_digital_state": "linked_to_isabel_memo_drop",
        "ownership_possession": "pc_damian"
      }
    },
    "obj_1864_ledger_copy": {
      "entity_type": "object",
      "state": {
        "spatial_location": "halvorsen_manor_library_table",
        "ownership_possession": "npc_clara",
        "physical_condition": "revealed_on_desk"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_clara": {
      "knows": [
        "Damian kept his hands empty and refused to compel Isabel even in a crisis",
        "Damian really did compel Isabel earlier this week—which complicates everything",
        "Sheriff Martha will break away from the Governor's aide within thirty seconds"
      ],
      "falsely_believes": [
        "Unclasping her locket drops her vervain immunity immediately"
      ],
      "hides": [
        "Her pulse is racing not from terror, but from staking everything on the belief that Damian wants to be better than his legend"
      ],
      "must_not_know": [
        "Her residual vervain shield technically requires 24 hours to clear completely",
        "Isabel's clutch recorder is actively recording"
      ],
      "nested_tom": [
        "Clara believes Damian thinks she only stood up to him because she was safely armored, so removing the locket strips away his last excuse to stay cynical"
      ]
    },
    "npc_sheriff_martha": {
      "knows": [
        "Clara smoothly pinned her beside the Founders' portraits with the Governor's aide",
        "Damian, Isabel, and Clara are currently out on the cedar veranda"
      ],
      "falsely_believes": [
        "Clara is merely an oblivious archivist playing polite hostess"
      ],
      "hides": [
        "Her two deputies are circling around the exterior boxwood path toward the veranda stairs"
      ],
      "must_not_know": [
        "Henrik is standing directly between her circling deputies and the veranda steps"
      ]
    },
    "npc_henrik": {
      "knows": [
        "Damian stood his ground without using compulsion on Isabel",
        "Clara just set her vervain locket on the damp cedar railing",
        "Two uniformed deputies carrying a silver case just rounded the boxwood hedge fifteen yards away"
      ],
      "falsely_believes": [
        "Clara is now wholly vulnerable if Damian loses his nerve"
      ],
      "hides": [
        "He is stepping silently onto the gravel path to intercept Martha's flanking deputies before they reach the stairs"
      ],
      "must_not_know": [
        "Isabel's clutch recorder is running live"
      ]
    },
    "npc_isabel": {
      "knows": [
        "Damian is a vampire who compelled her Tuesday night behind Creek Tavern",
        "Damian did not try to wipe her mind just now on the veranda",
        "Clara just ran civic interference on Sheriff Martha and placed a brass herb locket on the railing"
      ],
      "falsely_believes": [
        "Clara is completely unprotected the second that locket leaves her throat"
      ],
      "hides": [
        "Her pocket recorder inside her evening clutch is still capturing every word"
      ],
      "must_not_know": [
        "Henrik is watching from the dark stone wall ten yards out",
        "The vervain shield actually takes 24 hours of clearance after physical removal"
      ],
      "nested_tom": [
        "Isabel sees that Clara is testing Damian's soul in real time, and realizes Damian cares far more about Clara's verdict than about saving his own neck"
      ]
    },
    "npc_garrett_boone": {
      "knows": [
        "The dark-haired Halvorsen visitor buys top-shelf bourbon and talks very quietly to Isabel near closing"
      ],
      "falsely_believes": [
        "They are having an ordinary late-night journalistic fling"
      ],
      "hides": [
        "He owes Councilman Penn two months of back rent on the tavern patio lease"
      ],
      "must_not_know": [
        "Any supernatural compulsion occurred two yards from his beer taps"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [],
  "recent_beats": [
    {
      "beat_id": 3,
      "timestamp": "2026-10-29T22:53:00Z",
      "scene_title": "Two Brothers, One Archivist",
      "player_input": "I fold the cream Gala seating proof neatly into my breast pocket without looking away from Clara's disappearing umbrella, let a crooked smile surface at the 'Tuesday rain' tell she planted on me, and saunter two steps down toward Henrik. I ask him smoothly whether he has taken up night-watchman duty out of saintly concern for Bramwell's municipal staff, or because he is terrified Clara will read past my 1864 signature to the Halvorsen brother who actually signed the Mill Creek cellar deeds.",
      "clean_script": "EXT. FOUNDERS' ARCHIVE STEPS - CONTINUOUS\n\nHenrik does not flinch at the mention of Mill Creek. With one flat flick of his wrist, he sweeps Clara's untouched bourbon tumbler off the limestone rail. Crystal shatters across the wet steps.\n\nHENRIK\nI signed those deeds to keep a rope off your neck in eighteen sixty-four, Damian. Do not rewrite ancient history because you are embarrassed to be caught playing parlor tricks on a county employee.\n\nHe steps up one stair, rain dripping off his dark collar, voice dropping to a razor edge.\n\nHENRIK\nTwo hikers nearly bled out by Mill Creek since Monday. Sheriff Martha pulled the courthouse ledger out of cold storage yesterday afternoon. And you think the smart move is marching up here with crystal glassware to wipe the mind of the one woman in Bramwell who actually reads the town vaults?\n\nHenrik glances down at the wet shards, then back up at Damian's face.\n\nHENRIK\nLook at yourself. You did not even need whatever paper she handed you. You are just bored to death of people folding the second you ask, and it drives you crazy when somebody looks back with a pulse.\n\nHeadlights sweep slowly across the wrought-iron fence. An unmarked county cruiser rolls to a smooth stop at the curb. The passenger window hums down six inches, revealing SHERIFF MARTHA (46) in dry navy wool, resting one elbow casually on the door frame.\n\nSHERIFF MARTHA\nWell now. Either Bramwell's real estate market is booming after eleven, or the Halvorsen boys forgot we have an open-container ordinance on Main Street.\n\nHENRIK\n(instant smooth civility)\nEvening, Sheriff. My fault entirely. My elbow caught a glass on the ledge. I will sweep it up before morning.\n\nSHERIFF MARTHA\nDo not trouble your dry cleaning, Henrik. County crew comes through at six. Just nice to see both of you home for the Heritage Gala Saturday night.\nWe are doing spiced orchard cider under the pavilion this year. Old founding-family recipe. You boys make sure you stop by the punch table and say hello.\n\nHer smile stays warm and unhurried as the tinted glass glides back up. Red taillights drift away down the glistening street.\n\nHENRIK\n(barely audible)\nShe knows there are two of us now. Come back to the manor, Damian, before you turn Saturday into another fire."
    },
    {
      "beat_id": 4,
      "timestamp": "2026-10-29T23:35:00Z",
      "scene_title": "The Silver-Glass Protocol",
      "player_input": "I leave Henrik stewing beside the broken glass and stroll into Creek Tavern twenty minutes before last call, sliding onto the empty stool beside Isabel as she marks up a Founders' Council zoning packet over pinot noir. I lightly tap the rim of her wineglass, wait for her sharp eyes to lock onto mine, and weave a precision compulsion over her existing amnesia: her journalist's wit stays completely intact, yet whenever she sits across from any Founders' Council member holding wine or bourbon she will feel an irresistible urge to ask one politely lethal question about the 1864 land deeds and leave a coded thirty-minute voice memo on my burner number detailing their exact physical tell, pausing automatically if her source faces real physical danger or if Clara directly asks her to back off.",
      "clean_script": "INT. CREEK TAVERN - NIGHT\n\nLow amber bar lights reflect off dark walnut. GARRETT BOONE (38) rinses pint glasses at the far end as ISABEL rests her pen beside a highlighted Council zoning packet.\n\nISABEL\nYou know, most men who show up twenty minutes before last call at least pretend they want my company before they start pitching my beat.\n\nShe turns on the barstool to face Damian directly, amused defiance glinting in her expression until his gaze holds steady over the rim of her glass. Her chin tilts a millimeter; the playful scoff dissolves into sudden, laser-bright focus.\n\nISABEL\n(bright, tapping her pen against the zoning map)\nWait. Actually, hold on. Stop smirking like you just invented journalism, because that is genuinely good. Arthur Penn drinks Virginia cabernet at the Blue Ridge Inn every Friday afternoon like clockwork.\n\nShe slides Damian's plain white burner card neatly behind her press badge inside her notebook.\n\nISABEL\nIf I ask him cleanly over a glass of red why the eighteen sixty-four land deeds still sit inside a private Council trust instead of Clara's municipal vault, he is going to twitch before he finishes his pour. And I am not burning a source if things turn ugly, understand? If someone looks scared for their skin, or if Clara tells me to back off her archive, I hold the tape.\n\nGARRETT BOONE\n(calling down the bar, dry)\nFifteen minutes, Isabel. County council can keep its dirty laundry until Friday.\n\nISABEL\nTen more minutes, Garrett, and I will tip like a senator.\n\nShe pivots back to Damian, her tone dropping lower, warm and teasing, while her fingers idly rub a faint rust-colored speck near her left cuff.\n\nISABEL\nThough since we are trading favors, Mr. Halvorsen, answer me one odd thing before Garrett kicks us onto the wet brick. Tuesday night right here, you ordered two neat bourbons, we walked out toward the creek bridge, and the next thing I remember is waking up Wednesday morning with mud on my heels and a blank tape recorder.\n\nShe leans closer, half-flirting, half-interrogating, studying his eyes with startling clarity.\n\nISABEL\nTell me I just had a spectacularly reckless evening, Damian, and not that you are the sort of man who edits a reporter's notes when she gets too close."
    },
    {
      "beat_id": 5,
      "timestamp": "2026-10-30T19:15:00Z",
      "scene_title": "Twenty Hours of Quiet Fallout",
      "player_input": "I laugh off Isabel's Tuesday question with a velvet deflection about bad cabernet and brisk October air, then fast-forward to Friday evening at seven-fifteen. Waiting out the twilight inside Halvorsen Manor's library with a single-barrel decanter and my burner phone face-up on the mahogany table, I listen for any coded voice memo from Isabel while awaiting Clara, whom I invited over with a brief handwritten note offering to let her inspect an original 1864 Halvorsen estate map, deliberately leaving the tall parlor doors wide open so she knows she can walk right back down the gravel drive whenever she chooses.",
      "clean_script": "INT. HALVORSEN MANOR LIBRARY - EVENING\n\nTwilight pools across walnut bookshelves. On the mahogany table beside an unrolled 1864 estate map, the burner phone speaker crackles with a crisp voice memo.\n\nISABEL (V.O.)\n(through speaker, brisk and amused)\nFour-thirty at the Blue Ridge Inn. Asked Councilman Penn over his second cabernet why eighteen sixty-four land trusts sit outside the public archive. His left hand shook hard enough to chime the glass. Said Sheriff Martha already locked down three crates of bitter-herb tonic for Saturday's Gala punch bowl and told him not to breathe a syllable. Guess who I am cornering by the cider table tomorrow night? Buy me real champagne next time, Damian.\n\nThe memo clicks dead. Before the red indicator light fades, measured footsteps cross the open foyer. CLARA pauses at the wide-open parlor threshold in a buttoned camel coat, leather portfolio tucked beneath her arm.\n\nCLARA\nWide-open parlor doors, an untouched decanter, and an invitation written in the exact iron-gall hand that signed the eighteen sixty-four parish roll. You have a flair for theatrical apologies, Mr. Halvorsen.\n\nShe walks cleanly to the mahogany table, opens her leather portfolio, and sets a crisp photocopy of the 1864 ledger page squarely beside the yellowed estate map.\n\nCLARA\nSince you went to so much trouble last night to collect Councilman Penn's misspelled seating chart from my left pocket, I thought I might save us both a second performance and show you what was actually in the right.\n\nShe rests two gloved fingertips beside Damian's nineteenth-century flourish on the paper, glancing once at the tall doors standing open behind her.\n\nCLARA\nWait. Do not give me the charming-scoundrel speech yet. I have read three generations of Virginia court records; I know a practiced smile when I see one. What I cannot quite file away is why a man who tried to edit my memory on public steps last night left every exit unlocked tonight and did not even pour a drink.\n\nUpstairs, a single oak floorboard creaks softly above the foyer.\n\nCLARA\n(voice dropping, razor-quiet)\nSo pick one, Damian. Are you going to lie to me nicely like a founding gentleman, or are you finally going to tell me what happened in eighteen sixty-four?"
    },
    {
      "beat_id": 6,
      "timestamp": "2026-10-30T19:22:00Z",
      "scene_title": "The Two-Glass Wager",
      "player_input": "I do not reach for Clara's locket or test her eyes. Instead, I slide the original 1864 estate map two inches closer so the ink lines match her photocopy, leave the bourbon decanter untouched, and as Henrik's footsteps halt in the open doorway I turn the room into a three-cornered wager: I swear aloud that I will neither feed on nor compel a single soul inside tomorrow night's Founders' Heritage Gala Pavilion, and Henrik swears he will keep Sheriff Martha off my back without running to the Council, on the strict condition that neither brother steals Clara's ledger copy or lays a hand on her collar locket by force, leaving Clara free to walk out with both secrets and judge for herself whether my word holds better than Henrik's sermon.",
      "clean_script": "INT. HALVORSEN MANOR LIBRARY - CONTINUOUS\n\nHenrik halts cleanly at the tall mahogany doorway. His gaze drops from the matched 1864 ink lines on the table to Clara's high wool collar, and a slow, unmistakable recognition settles across his face.\n\nHENRIK\nClara, you should not be inside this house alone with my brother. Let me walk you back to your car.\n\nCLARA\n(turning smoothly, dry as flint)\nI drove up this gravel lane on my own tires, Henrik, and I walked through two unlocked doors on my own two feet. Do not manage me like a fragile heirloom because you misread last night's weather.\n\nHenrik pauses, genuinely chastened, then shifts his gaze back to Damian.\n\nHENRIK\nNo feeding inside the pavilion. No eye tricks on a single guest, server, or councilor from eight o'clock until the lanterns go out. And you leave her locket where it sits.\n\nHe steps two paces into the firelight, studying Damian's face with quiet, older-brother skepticism.\n\nHENRIK\nYou break one clause tomorrow night, Damian, and I will not lift a finger when Sheriff Martha opens the eighteen sixty-four manifest. No charming apologies, no leaning across somebody's wineglass to smooth over a mistake. Just twenty-four hours of living by the same rules as everybody else in this room. Deal?\n\nCLARA\nHold on. If two men are going to make a wager involving my coat pocket and my grandmother's jewelry, I get a clause of my own. Otherwise you are just playing poker with my archive as the table stakes.\n\nShe slips the 1864 parish photocopy calmly back inside her leather portfolio and buckles the brass clasp.\n\nCLARA\nNeither of you runs to Sheriff Martha before Sunday noon. In return, I attend tomorrow's Gala and I watch. One parlor trick, one missing memory, or one smooth lie to my face about what burned in that cellar, and the parish log goes straight onto the courthouse desk.\n\nHENRIK\nAgreed. Sunday noon.\n\nShe walks toward the open doorway, pausing a half-step beside Damian, close enough that the peppery herb under her scarf mixes with applewood smoke. Her voice drops low enough for his ears alone.\n\nCLARA\nHonestly, Damian. Leaving the bourbon corked was the smartest move you have made all week. Try not to ruin it before eight o'clock tomorrow, because I would hate to waste a perfectly good emerald dress on another cheap trick."
    },
    {
      "beat_id": 7,
      "timestamp": "2026-10-31T20:10:00Z",
      "scene_title": "Bitter Punch and the 1864 Match",
      "player_input": "I fast-forward twenty-four hours to Saturday night's Founders' Heritage Gala at eight-ten, arriving in a sharp black tuxedo under the lantern-lit pavilion. Catching the acrid green sting of vervain tincture beneath the cinnamon punch bowl, I bypass the catering tables completely and position myself beside the open cedar veranda doors, hands visibly empty in plain view of Henrik, just in time to watch Isabel, champagne coupe in hand, corner Sheriff Martha beside the heritage display cases while Clara looks down from the portrait mezzanine.",
      "clean_script": "INT. HERITAGE GALA PAVILION - NIGHT\n\nPaper lanterns glow over cedar rafters. A string quartet plays softly while eighty guests circle a silver cider bowl. Near the oak heritage display cases, ISABEL lifts her champagne coupe cleanly as SHERIFF MARTHA passes.\n\nISABEL\n(bright, reporter's edge razor-sharp)\nEvening, Sheriff. Lovely orchard cider. Quick on-the-record question for Sunday's Chronicle: why do the eighteen sixty-four land deeds still sit inside a private Council lockbox instead of the public archive, and what exactly went into those three extra catering crates?\n\nSheriff Martha halts. She pulls a slim stainless flask from her jacket, taps it lightly and rudely against the rim of Isabel's coupe, and smiles without a shred of warmth.\n\nSHERIFF MARTHA\nLord, Isabel, Arthur Penn really cannot hold two glasses of cabernet, can he? You want to print ghost stories for the county paper? Print who locked eleven people in the eighteen sixty-four cellar fire, and ask the charming bastard standing by the cedar doors why his hands did not burn.\n\nThe champagne coupe slips cleanly from Isabel's fingers and cracks across the oak planks. She does not drop; her palms slap the oak cabinet behind her to stay upright as color drains from her cheeks. Across thirty feet of lantern light, her stare locks onto Damian in sudden, devastating lucidity.\n\nISABEL\n(low, jagged, staring straight at Damian)\nTuesday night. Behind the creek bridge. You told me to forget the teeth.\n\nSHERIFF MARTHA\n(smoothly catching the reaction, glancing toward the veranda)\nWell now. Looks like somebody finally woke up from a very expensive bourbon.\n\nWithout lifting her voice, Martha lifts two fingers toward the white catering drape. Two uniformed deputies peel silently away from the cider table and step behind the curtain toward a heavy metal case.\n\nAbove them on the portrait mezzanine, CLARA (in emerald silk) turns smoothly off the top landing and starts down the stairs at a brisk, unhurried clip, eyes fixed on Martha's trajectory.\n\nSHERIFF MARTHA\n(lifting a fresh tumbler of dark spiced cider off a passing tray)\nExcuse me, folks, just a spilled glass. Isabel, honey, why do you not step onto the veranda for some fresh air? I will bring Mr. Halvorsen a drink myself."
    },
    {
      "beat_id": 8,
      "timestamp": "2026-10-31T20:13:00Z",
      "scene_title": "The Unlocked Collar",
      "player_input": "Before Sheriff Martha's deputies can seal the cedar terrace, I step smoothly out onto the dark veranda, keeping both hands open and empty in full sight of Henrik on the garden wall and honoring every syllable of my Gala wager with zero compulsion, and offer Isabel my folded linen handkerchief as Clara intercepts Martha inside the doorway. Looking straight at Isabel without a shred of parlor charm, I tell her quietly that if she wants the unedited truth about Tuesday night and 1864 without a single mind trick, she can ask me right here in front of the one archivist in Bramwell Crossing who cannot be lied to.",
      "clean_script": "EXT. HERITAGE GALA VERANDA - NIGHT\n\nCold October wind sweeps across the dark cedar deck. Ten yards inside the glass doors, CLARA touches the Governor's aide lightly on the sleeve, steering him neatly straight across SHERIFF MARTHA's path with an effortless civic smile.\n\nOut on the terrace, ISABEL ignores Damian's offered linen handkerchief. She steps straight into his space and slaps her laminated press badge sharply against his tuxedo lapel.\n\nISABEL\nKeep your linen, Damian. And keep your eyes on my chin if you know what is good for both of us. Tuesday night behind Creek Tavern, you reached into my head like it was an unlocked desk drawer.\n\nHer clutch stays gripped tightly at her side, the tiny red light hidden inside the clasp recording every syllable.\n\nISABEL\nYesterday at the Blue Ridge Inn, when I pushed Arthur Penn over cabernet and felt so brilliant calling your burner line, was any single piece of that actually mine? Or did you just wind me up and point me at the Sheriff's teeth because you were too bored to do your own legwork?\n\nThe cedar veranda door clicks softly shut behind them. Clara steps out into the dim lantern spill, leaving Martha temporarily pinned ten yards behind the glass.\n\nCLARA\nYou have maybe thirty seconds before Sheriff Martha finishes bowing to the Governor's aide, and two of her deputies just went around the boxwood hedge with a metal case.\n\nClara walks calmly up beside the damp cedar railing. Without breaking Damian's gaze, she reaches behind her neck, unfastens the tiny brass clasp, and sets her grandmother's vervain locket cleanly onto the wet wood between them.\n\nISABEL\n(staring at the locket, stunned)\nWait. What are you doing? If that thing is what kept him out of your head, put it back on!\n\nCLARA\n(soft, steady, looking only at Damian)\nNo. Last night he kept his word when I was armored, and two minutes ago he stood by those doors and let you remember everything instead of erasing you again.\n\nDown in the dark garden below the railing, gravel crunches sharply as Henrik steps out from the stone wall to block two advancing flashlights. Inside the glass, Martha breaks free of the Governor's aide and turns straight toward the terrace.\n\nCLARA\nYour brother is watching, Martha is twenty feet behind that glass, and I am standing right here with nothing between us. So tell Isabel the real truth about Tuesday and eighteen sixty-four, Damian. Or take the easy shortcut and prove every bad story about you right."
    }
  ]
}
```
