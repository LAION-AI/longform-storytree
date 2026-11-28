# Subagent Rollout Handoff Pack — Chunk 03

- **Scenario:** `bramwell_crossing_damon` — *Bramwell Crossing: The Red Vervain*
- **Beat Window:** Beat `17` → Beat `24` (`8` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-01T19:58:00Z` (Sunday, Nov 01, 2026 — 07:58 PM UTC)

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
  "scenario_id": "bramwell_crossing_damon",
  "next_beat_id": 17,
  "current_clock_iso": "2026-11-01T19:58:00Z",
  "current_day_label": "Sunday, Nov 01, 2026 — 07:58 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_vervain_immunity_gate",
      "name": "Vervain Compulsion Hard Shield",
      "status": "active",
      "targets": [
        "npc_clara",
        "npc_sheriff_martha"
      ],
      "alert": "TIMER_DUE (69.17h >= 24.0h)",
      "condition": "Any eye-contact compulsion attempted against an adult wearing or ingesting fresh vervain fails silently—allowing a clever human to FAKE compliance while secretly gathering evidence against Damian.",
      "exceptions": [
        "Only breaks if vervain is physically removed AND leaves the bloodstream after 24 hours"
      ],
      "hard_invariants": [
        "Damian CANNOT compel Clara while obj_vervain_locket is intact; must win her trust or outmaneuver her without supernatural shortcuts"
      ],
      "intensity_driver": "silent_block_counter_bluff",
      "collision_warnings": [
        "npc_clara: collides with trg_clara_midnight_threshold_oath"
      ]
    },
    {
      "trigger_id": "trg_isabel_silver_cufflink_tell",
      "name": "Isabel's Silver-Glass Confession Loop",
      "status": "suppressed",
      "targets": [
        "npc_isabel"
      ],
      "alert": "TIMER_DUE (23.8h >= 6.0h)",
      "condition": "Whenever Isabel sits across from any Founders' Council member holding wine or bourbon, she feels an urgent journalistic compulsion to ask one politely lethal follow-up question about the 1864 land deeds and leave a coded voice memo on Damian's burner phone within 30 minutes detailing their exact tell.",
      "exceptions": [
        "Pauses automatically if her source faces imminent physical danger",
        "Pauses immediately if Clara directly asks Isabel to stop digging"
      ],
      "hard_invariants": [
        "Isabel retains full analytical intelligence, editorial pride, and sharp wit; she rationalizes the urge as Pulitzer-grade instinct rather than blind obedience"
      ],
      "intensity_driver": "paused_by_clara_exception"
    },
    {
      "trigger_id": "trg_deputy_vervain_blindspot",
      "name": "The Public-Dispatch Conscience Protocol",
      "status": "active",
      "targets": [
        "npc_deputy_harlan"
      ],
      "alert": "TIMER_TICKING (8.27h / 12.0h)",
      "condition": "Whenever Sheriff Martha orders Deputy Cole Harlan to deploy off-book Council weapons or conduct warrantless raids against unarmed citizens, he feels an urgent professional duty to radio every weapon serial number and order onto the open county dispatch channel first.",
      "exceptions": [
        "Pauses automatically if an actual violent crime occurs in front of him",
        "Does not impair Harlan's tactical judgment, lawful policing, or loyalty to Bramwell Crossing"
      ],
      "hard_invariants": [
        "Harlan retains full sharp intelligence and professional pride, experiencing the protocol strictly as principled Virginia police academy discipline"
      ],
      "intensity_driver": "daylight_portico_dispatch_intervention"
    },
    {
      "trigger_id": "trg_clara_midnight_threshold_oath",
      "name": "The Twenty-Four-Hour Glass Covenant",
      "status": "active",
      "targets": [
        "pc_damian",
        "npc_clara"
      ],
      "alert": "TIMER_TICKING (20.8h / 21.0h)",
      "condition": "Zero compulsion by Damian or Henrik on any resident of Bramwell Crossing without Clara's prior knowledge until Sunday 8:13 PM (when Clara's 24-hour bloodstream vervain clearance ends); at 8:13 PM, unshielded, Clara decides freely whether to put obj_vervain_locket back on or leave it on the desk.",
      "exceptions": [
        "Suspended if Sheriff Martha arrests Clara or raids the Founders' Archive with armed force before sunset"
      ],
      "hard_invariants": [
        "Every step of intimacy and alliance between Damian and Clara must remain strictly voluntary and uncoerced; breaking the covenant forfeits Clara's trust permanently"
      ],
      "intensity_driver": "Converges precisely at Sunday 8:13 PM when trg_vervain_immunity_gate finishes clearing from Clara's blood",
      "collision_warnings": [
        "npc_clara: collides with trg_vervain_immunity_gate"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_damian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_library",
        "emotional": "intrigued_sharpened -> unmasked_present",
        "blood_thirst": "managed",
        "knowledge_gained": "henrik_forged_clara_family_vervain_locket_for_evelyn_reid"
      }
    },
    "npc_clara": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_library",
        "age": 25,
        "role": "municipal_archivist_vervain_wearer",
        "emotional": "ice_calm_shaken_resolve -> luminous_sovereign_threshold",
        "vervain_protected": true,
        "social_relational": "mutually_chosen_intimate_trust",
        "psychological_defense": "fake_compliance_bluff_active",
        "knowledge_gained": "evelyn_reid_survived_1864_and_henrik_forged_vervain_locket",
        "cognitive_beliefs": "both_brothers_share_1864_past_and_damian_risks_restraint",
        "clothing_appearance": "damian_charcoal_linen_shirt_rolled_cuffs"
      }
    },
    "npc_henrik": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_library",
        "age": 160,
        "role": "restrained_vampire_brother",
        "emotional": "exposed_remorseful_candor -> stripped_fraternal_honesty",
        "social_relational": "challenges_damian_hollow_control",
        "knowledge_gained": "clara_wears_vervain_and_faked_thursday_compliance"
      }
    },
    "npc_sheriff_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "founders_archive_vestibule",
        "age": 46,
        "role": "founders_council_hunter",
        "emotional": "frosty_retaliatory -> surgical_triumphant_calm",
        "cognitive_beliefs": "confirms_both_halvorsen_brothers_in_town",
        "social_relational": "targets_clara_archive_access"
      }
    },
    "npc_isabel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "creek_tavern",
        "age": 27,
        "role": "journalist_compelled_informant",
        "emotional": "startled_sovereign_anger -> sharp_independent_ally",
        "cognitive_beliefs": "fully_autonomous_and_aware_of_killswitch",
        "knowledge_gained": "recalled_damian_fangs_and_tuesday_compulsion",
        "social_relational": "sets_strict_editorial_boundary_with_damian"
      }
    },
    "obj_vervain_locket": {
      "entity_type": "object",
      "state": {
        "spatial_location": "clara_beaded_clutch",
        "status": "physically_removed_24h_clearance_running",
        "ownership_possession": "npc_clara_off_skin"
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
        "alert_level": "tactical_lockdown_armed -> emergency_bridge_vote_state_hunter"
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
        "physical_condition": "matched_to_elias_penn_timber_deed"
      }
    },
    "npc_deputy_harlan": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "heritage_gala_boxwood_walk",
        "role": "county_deputy_procedural_check",
        "emotional": "tense_obedient -> upright_procedural"
      }
    },
    "obj_isabel_recorder": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_isabel",
        "spatial_location": "isabel_evening_clutch",
        "functional_or_digital_state": "recorded_veranda_confession_and_dart_threat"
      }
    },
    "npc_councilman_penn": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "founders_archive_vestibule",
        "role": "founders_council_chairman",
        "emotional": "panicked_pompous -> publicly_exposed_fury"
      }
    },
    "obj_1864_coroner_annex": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_sheriff_martha",
        "spatial_location": "founders_archive_vestibule",
        "physical_condition": "henrik_1864_wax_seal_intact"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_clara": {
      "knows": [
        "Evelyn Reid dragged a badly burned Damian out of the 1864 Mill Creek cellar ruins and bandaged his blistered hands under the creek willow",
        "Henrik forged the brass vervain locket not out of hatred for Damian, but out of terror that grief would drive Damian into a bloodbath that would endanger Evelyn's family",
        "Councilman Penn called an emergency 9:00 PM Founders' Council vote at Old Mill Creek Bridge with an outside Virginia State Hunter liaison",
        "Fifteen minutes remain before every last trace of vervain clears her bloodstream at 8:13 PM"
      ],
      "falsely_believes": [
        "The State Hunter liaison will wait until the 9:00 PM Council vote formally authorizes a move"
      ],
      "hides": [
        "Her decision about the brass locket—her fingers hover calmly over the clasp as she tests Damian's gaze one final time"
      ],
      "must_not_know": [
        "The outside State Hunter liaison has already photographed Halvorsen Manor's gravel drive at dusk"
      ],
      "nested_tom": [
        "Clara sees that for the first time in 160 years, Damian is not asking her to take off her armor for his ego—he genuinely wants her safe even if that means she puts the brass chain right back around her neck"
      ]
    },
    "npc_sheriff_martha": {
      "knows": [
        "The Chronicle front page on Elias Penn's timber deeds goes to press at midnight unless the Council acts tonight",
        "Her outside Virginia State Hunter liaison arrived in Bramwell Crossing at seven-thirty PM and is wholly outside Deputy Harlan's county dispatch authority"
      ],
      "falsely_believes": [
        "Clara Reid has broken cleanly with both Halvorsen brothers over the Evelyn Reid coroner annex"
      ],
      "hides": [
        "The State Hunter liaison already ran a silent perimeter pass past Halvorsen Manor's front gate twenty minutes ago"
      ],
      "must_not_know": [
        "Isabel already learned about the 9:00 PM Mill Creek Bridge vote and alerted Damian's burner phone"
      ]
    },
    "npc_henrik": {
      "knows": [
        "He has finally told both Damian and Clara the complete, unedited truth about Evelyn Reid and the brass locket",
        "Sheriff Martha brought in an outside State Hunter liaison for a 9:00 PM Council session at Old Mill Creek Bridge"
      ],
      "falsely_believes": [
        "Clara is almost certain to clasp the locket back around her neck now that a State Hunter is in town"
      ],
      "hides": [
        "Profound quiet relief that Damian did not meet the confession with rage, but with steady grace"
      ],
      "must_not_know": [
        "The State Hunter liaison already scouted the manor drive at dusk"
      ]
    },
    "npc_isabel": {
      "knows": [
        "Her statehouse contact confirmed Sheriff Martha signed a special cross-county warrant for an outside Virginia State Hunter liaison arriving tonight",
        "Councilman Penn summoned every Founders' Council voter to Old Mill Creek Bridge for 9:00 PM sharp",
        "Her Monday Chronicle front-page expose on the 1864 Penn timber fraud is locked at the printer"
      ],
      "falsely_believes": [
        "The Halvorsen brothers and Clara still have a full hour to prepare before anyone moves on the manor"
      ],
      "hides": [
        "She is already parked near the Mill Creek ridge road with her telephoto lens and recorder waiting to cover the 9:00 PM bridge session herself"
      ],
      "must_not_know": [
        "Clara's vervain bloodstream shield expires in fifteen minutes"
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
    },
    "npc_deputy_harlan": {
      "knows": [
        "Councilman Penn's Sunday preservation notice lacks a circuit judge's signature and a municipal clerk's countersignature",
        "Isabel's phone is recording live and Channel One county dispatch is actively logging his status"
      ],
      "falsely_believes": [
        "His calm refusal to touch Clara's keys is purely his own principled devotion to Virginia county code"
      ],
      "hides": [
        "Quiet satisfaction watching Arthur Penn turn red in broad daylight"
      ],
      "must_not_know": [
        "Damian planted trg_deputy_vervain_blindspot on him in the boxwood alley last night"
      ]
    },
    "npc_councilman_penn": {
      "knows": [
        "Isabel is recording his outburst and Harlan just read his warrantless padlock onto county radio",
        "Damian Halvorsen is standing openly in noon sunlight mocking his cufflinks"
      ],
      "falsely_believes": [
        "Threatening Clara's municipal salary will make a twenty-five-year-old archivist hand over the brass keys"
      ],
      "hides": [
        "His grandfather Elias Penn's forged 1864 timber surveys still sit in Box 14 inside the Archive vault"
      ],
      "must_not_know": [
        "Clara already photographed the matching 1864 parish roll Thursday night"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [],
  "recent_beats": [
    {
      "beat_id": 11,
      "timestamp": "2026-10-31T21:05:00Z",
      "scene_title": "Four Voices Over Uncorked Bourbon",
      "player_input": "I fast-forward forty-nine minutes to nine-oh-five inside Halvorsen Manor's library, where I pour four glasses of neat bourbon without looking to compel a single person and invite Isabel to set her evening clutch and pocket recorder openly beside the unrolled 1864 estate map. Laying Clara's parish photocopy right next to the original Halvorsen ink lines, I turn cleanly to Henrik and tell him that if Clara's Sunday noon deadline means anything to either of us, he needs to stop editing 1864 and tell both women whose wax seal actually bought the Mill Creek timber rights the morning after eleven townsfolk burned in that cellar.",
      "clean_script": "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\nFirelight glows across walnut shelves. On the mahogany table sit four neat tumblers of bourbon, Isabel's silver clutch recorder, and the unrolled 1864 estate ledger. HENRIK sets two fingers beside a cracked red wax crest on the yellowing paper.\n\nHENRIK\nElias Penn. Arthur's great-grandfather. He owned three failing sawmills and owed half the county bank. Eleven tenants found his forged timber surveys and gathered at the Mill Creek cellar to sign sworn depositions.\n\nHenrik lifts his gaze cleanly to Clara and Isabel.\n\nHENRIK\nPenn and Sheriff Martha's grandfather bolted the cellar doors from the outside and blamed the Halvorsen name before the roof even fell. Damian tore the iron latch off with both hands trying to haul people out. I signed the salvage deed at dawn because Elias threatened to burn three neighboring farms if I contested it.\n\nISABEL\n(tapping her pen briskly against her notebook)\nStop right there before either of you turns a land-fraud massacre into a tragic gothic ballad. Eleven dead county residents, a timber buyout signed twelve hours later, and Arthur Penn still sits on the heritage trust collecting rent. That is not folklore. That is a paper trail.\n\nShe drops her recorder neatly back inside her clutch and rises, eyeing Damian with crisp, uncompelled directness.\n\nISABEL\nHere are my terms, Damian, since my skull belongs strictly to me again. I keep tonight's tape backed up off-site. Clara and I cross-check the county tax rolls before noon tomorrow. If Martha tries to bury the vault, I print the whole mess. And if you ever lean across my wineglass again, Tuesday's confession goes to every station in Virginia.\n\nCLARA\n(calm, looking up from the wax crest)\nNine-thirty at the Archive vestibule tomorrow, Isabel. Bring your press pass and a spare battery.\n\nISABEL\nNine-thirty sharp. Try not to let either brother rewrite history before breakfast.\n\nThe oak front door clicks shut behind Isabel. Henrik stands beside the doorway for one quiet second, glancing briefly toward Clara's evening clutch before meeting Damian's gaze with dry, unfamiliar ease.\n\nHENRIK\nYou kept the wager tonight, Damian. Even outside the doors. I am going to drive past the courthouse square and see how fast Penn moves on that vault. Lock the side terrace if I am late.\n\nFootsteps fade down the gravel drive. By the hearth, Clara lifts her bourbon tumbler, takes one unhurried sip, and studies Damian across the quiet room.\n\nCLARA\n(soft, dry smile)\nEveryone else left, Damian. Your doors are still unlocked, and for the first time all week nobody is holding a ledger over your head. So tell me honestly: why are you standing six feet away like I am still wearing brass around my neck?"
    },
    {
      "beat_id": 12,
      "timestamp": "2026-10-31T23:10:00Z",
      "scene_title": "Twenty-One Hours of Borrowed Armor",
      "player_input": "Two hours later as eleven o'clock nears and the applewood fire settles to warm coals, I refuse to let Clara mistake borrowed safety for recklessness. Walking smoothly to the hearth, I tell her the quiet physiological fact she does not know: removing fresh vervain from her collar does not clear her bloodstream for a full twenty-four hours, meaning she stays completely immune to my compulsion until eight-thirteen tomorrow evening. Sliding my fountain pen across the clean margin of the 1864 estate map, I propose a binding covenant: zero compulsion on anyone in Bramwell Crossing without her prior knowledge until 8:13 PM Sunday, when she decides genuinely unshielded whether to clasp that locket back on or leave it on this desk, paused only if Martha arrests her or raids the Archive. Then, leaving the pen beside her hand, I step close enough to ask softly why she stayed after Henrik walked out.",
      "clean_script": "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\nClara stares at the fountain pen resting across the yellowed 1864 estate margin, then lets out a quiet, genuinely amused laugh.\n\nCLARA\nWait. Let me verify the footnotes on this, Mr. Halvorsen. You had me convinced on that veranda that I was standing unarmored in front of a hundred-and-sixty-year-old vampire, and you just voluntarily handed me the biology textbook proving I am still immune until eight-thirteen tomorrow night?\n\nShe picks up the fountain pen, flips the cap off cleanly, and writes her crisp initials and the timestamp neatly beneath the margin line.\n\nCLARA\nHonestly, Damian, you are terrible at being a proper gothic villain. Most scoundrels would have milked the drama for at least a week. Eight-thirteen tomorrow evening. No shortcuts, no whispers in dark corners, and if Sheriff Martha locks my vault door before sunset, we talk before you do anything clever.\n\nShe sets the pen down beside the 1864 ink lines and steps cleanly around the corner of the mahogany desk, closing the quiet space between them until hearthlight catches the dark emerald silk at her collarbone.\n\nCLARA\nYou asked why I stayed after Henrik drove off. Look at this room, Damian. Two unlocked doors, a fire you actually bothered to tend, and a man who spent twenty minutes handing away his only tactical advantage because he could not stand winning something on a technicality.\n\nHer hand rises unhurriedly, fingers catching the black silk lapel of his tuxedo without a flicker of hesitation.\n\nCLARA\n(voice dropping low, dry warmth right at his collar)\nI have spent five years cataloging dead men's pride and listening to polite town councilors rehearse compliments they do not mean. You are reckless, infuriating, and hopelessly dramatic. You also stood in front of an armed sheriff tonight and chose the hard road.\n\nDown the hall, the grandfather clock finishes its eleventh chime. Clara tilts her chin up cleanly, her free hand resting warm against his chest, her smile quiet and wholly unguarded.\n\nCLARA\nSo stop hovering by the fireplace like you are waiting for me to file a complaint, Damian. The doors are unlocked. Neither of us is pretending tonight. Come here.\n\nShe draws him cleanly across the last three inches as the hearth glow dims to warm gold across the bookshelves.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 13,
      "timestamp": "2026-11-01T09:40:00Z",
      "scene_title": "Sunday Light and Two Clocks",
      "player_input": "I fast-forward ten and a half hours across the fade-to-black to Sunday morning at nine-forty, carrying two porcelain mugs of black coffee into the sunlit upstairs parlor with two hours and twenty minutes left until Henrik's Sunday noon wager deadline and ten and a half hours until Clara's vervain clearance finishes. Seeing Clara already awake by the mullioned window in my dark charcoal button-down with the cuffs rolled cleanly past her wrists, scanning a county dispatch alert on her phone while her brass locket rests untouched beside the 1864 deed folder on the writing table, I set a mug beside her elbow and ask smoothly whether Sheriff Martha is interrupting our Sunday morning with a subpoena or a county audit.",
      "clean_script": "INT. HALVORSEN MANOR PARLOR - MORNING\n\nClean November sunlight pours across oak floorboards. CLARA sits perched on the sunlit window bench in Damian's dark charcoal linen shirt with the cuffs neatly folded twice, cradling a porcelain mug while her brass locket rests untouched beside the 1864 deed folder on the writing table.\n\nCLARA\n(taking one small sip, dry smile curving cleanly)\nA hundred and sixty years of European travel, Damian, and you still brew black coffee like a frontier cavalry scout. Next time, let me touch the kettle before you ruin good beans.\n\nShe turns her phone screen smoothly toward him, displaying an embossed county PDF stamped with Councilman Arthur Penn's seal.\n\nCLARA\nAnd to answer your question, neither subpoena nor polite audit. Arthur Penn just filed an emergency Sunday structural preservation lock on the Founders' Archive vault. Claims damp mortar requires sealing the eighteen sixty-four deed room before noon. Isabel already texted me from the front steps; she is pacing holes in the limestone.\n\nOn the writing table, Damian's burner phone buzzes briskly. Clara nods once toward the desk and taps speakerphone cleanly without leaving her seat.\n\nHENRIK (V.O.)\n(through speaker, pausing half a beat at Clara's voice)\nGood morning, Clara. Tell my brother he makes terrible coffee. Quick update from the church square: Martha and Councilman Penn just pulled up to the Archive with a brass seal, except they are fifteen minutes late because Deputy Cole Harlan just read three unmarked equipment serial numbers straight onto open Channel One county dispatch.\n\nHENRIK (V.O.)\nMartha looks ready to chew through steel, and she is carrying a yellowed archive envelope under her wool coat. Meet me on the portico before noon.\n\nThe burner line clicks off. Clara sets her mug neatly beside the untouched brass locket and turns a sharp, wickedly amused look straight up at Damian.\n\nCLARA\nChannel One county dispatch. Funny how Deputy Harlan suddenly turned into a constitutional scholar twelve hours after you vaulted into a dark boxwood hedge.\n\nShe rises smoothly, pausing one inch from his chest to adjust his collar with unhurried, affectionate candor.\n\nCLARA\nThat happened before eleven o'clock last night, so your Glass Covenant still holds on a technicality, Mr. Halvorsen. Give me five minutes to put my wool trousers back on, and do not touch that brass locket on the table. We are going to go ruin Arthur Penn's Sunday morning before twelve."
    },
    {
      "beat_id": 14,
      "timestamp": "2026-11-01T11:42:00Z",
      "scene_title": "Public Dispatch and Private Seals",
      "player_input": "I fast-forward two hours to eleven-forty-two Sunday morning, eighteen minutes before Sunday noon, arriving openly at the Founders' Archive limestone portico in bright November sunlight beside Clara and Isabel while Henrik watches calmly from the church square. Keeping both hands tucked cleanly in my overcoat pockets in strict obedience to the Glass Covenant, I face Sheriff Martha, a bristling Councilman Arthur Penn, and an unflinching Deputy Cole Harlan outside the brass vault doors. Smiling mildly at Penn's silver cufflinks, I ask Deputy Harlan aloud within easy range of Isabel's phone microphone whether the Sheriff logged the three unmarked crates of herbal darts onto Channel One before signing an emergency heritage lock without a circuit judge.",
      "clean_script": "EXT. FOUNDERS' ARCHIVE VESTIBULE - DAY\n\nBright November sun falls across the limestone portico. COUNCILMAN ARTHUR PENN (58) stands red-faced beside the brass vault doors clutching an unsigned sealing notice while DEPUTY COLE HARLAN keys his shoulder mic with flat, unhurried poise.\n\nDEPUTY HARLAN\n(into shoulder radio, crisp and clear)\nDispatch, Unit Four at the Founders' Archive. Confirming three specialty equipment serial numbers logged at zero-nine-thirty-four, and noting for the record that Councilman Penn's Sunday preservation seal carries no circuit judge signature.\n\nCOUNCILMAN PENN\n(snapping sharply, lunging half a step toward Clara's key ring)\nTurn that damn radio off, Cole! Miss Reid, the Town Council signs your municipal paycheck, and we can have a more cooperative archivist behind that desk by Tuesday morning. Hand over those vault keys before I cite you for obstruction!\n\nHarlan steps smoothly half a pace between Penn and Clara, holding Penn cleanly back without raising his voice.\n\nDEPUTY HARLAN\nEasy, Councilman. Seizing county keys off a clerk on Sunday without a judicial warrant is an unlawful detention. You want me to put that on Channel One right beside the press microphone?\n\nISABEL\n(angling her phone cleanly toward Penn's collar)\nPlease do, Arthur. Tell Monday's Chronicle readers how your great-grandfather Elias Penn bought three hundred acres of Mill Creek timber twelve hours after eleven witnesses burned in that cellar.\n\nPenn freezes, color draining from his cheeks. Before he can stutter a denial, SHERIFF MARTHA catches his wool elbow firmly and pulls him one pace back with chilling, unhurried calm.\n\nSHERIFF MARTHA\nHush, Arthur. Put your padlock back in your briefcase. I only needed them standing on these steps before noon.\n\nMartha reaches smoothly inside her navy wool coat and draws out a stiff, yellowed nineteenth-century folio stamped with a cracked burgundy wax signet.\n\nCLARA\n(voice crisp, eyes fixed on the cracked burgundy crest)\nThat paper is county property, Sheriff. You did not sign an archive checkout slip for anything dated eighteen sixty-four.\n\nSHERIFF MARTHA\nPulled it from the courthouse sub-vault an hour ago, honey. Funny thing about the Mill Creek cellar fire. Everybody keeps counting eleven bodies. Looks like Damian's saintly older brother forgot to mention witness number twelve, or why he stamped his own private wax crest across her coroner file. Look up the sidewalk, Damian. Here comes Henrik right on time for noon."
    },
    {
      "beat_id": 15,
      "timestamp": "2026-11-01T12:00:00Z",
      "scene_title": "Noon Bells and the Missing Page",
      "player_input": "As the first bronze chime of St. Jude's noon bells echoes across the brick square, hitting the exact expiration hour of Henrik's wager, I step squarely beside Clara and let Henrik mount the limestone portico at my left shoulder in full daylight without raising a finger or touching compulsion. Meeting Sheriff Martha's eyes calmly across the yellowed coroner's folio, I tell her that if she thinks an ambush built out of a hundred-and-sixty-year-old wax seal makes Arthur Penn's timber theft disappear or sends Clara running back behind Council skirts, she has misread all four of us. Then I turn directly to Clara on the twelfth chime and ask for her unvarnished noon verdict on the wager.",
      "clean_script": "EXT. FOUNDERS' ARCHIVE VESTIBULE - CONTINUOUS\n\nThe bronze bells of St. Jude's toll twelve slow strokes across the brick square. HENRIK mounts the top limestone step cleanly beside Damian in bright November sunlight. CLARA draws a crisp, certified archival photocopy of the 1864 parish ledger from her wool coat and extends it squarely to ISABEL.\n\nCLARA\nTwelve o'clock, gentlemen. Damian kept every clause of his Gala wager and told me the truth he knew. So the certified eighteen sixty-four parish roll does not go to the Sheriff's desk. Isabel, run every line of Elias Penn's timber deed on Monday's front page.\n\nISABEL\n(tucking the certified copy cleanly into her coat)\nConsider it typeset, Clara. Say goodnight to your Monday bank board vote, Arthur.\n\nCOUNCILMAN PENN\nYou print one unverified colonial smudge, Isabel, and my attorneys will own that paper before Friday!\n\nSHERIFF MARTHA\n(snapping open the yellowed 1864 folio with chilling calm)\nLovely theatrical triumph, Clara. Truly. Since we are celebrating family honesty at noon, let me read line twelve of the Mill Creek Coroner's Annex right beside Henrik Halvorsen's private wax signet. Survivor number twelve: Evelyn Reid, age twenty-two. Your own great-great-grandmother.\n\nIsabel's phone camera clicks twice in rapid silence. Clara holds completely still on the bright stone step, her posture diamond-straight.\n\nSHERIFF MARTHA\nFunny Henrik left that footnote out over bourbon last night. Even funnier he forgot to mention who forged your grandmother's brass vervain locket in November eighteen sixty-four, stamped his own initial inside the hinge, and pressed it into Evelyn Reid's palm to keep his reckless little brother out of her bloodline forever.\n\nHENRIK\n(voice low, iron-steady, eyes never leaving Clara)\nStop reading her name off that page, Martha. You do not know half of what Evelyn Reid did that night, and you do not get to spend her courage to cover Arthur Penn's ledger.\n\nSHERIFF MARTHA\n(folding the folio neatly back inside her wool coat)\nOh, I am sure you brothers will tell a lovely bedtime story about it by dusk. Enjoy Deputy Harlan's little county radio log while it lasts, Damian. County dispatch only governs county badges. Come along, Arthur.\n\nMartha steers a rigid Councilman Penn down the sunlit steps as Harlan follows calmly behind them. Clara lets two silent seconds pass, glances once at Damian's unguarded shock, then turns razor-cool toward Henrik.\n\nCLARA\nHalvorsen Manor library. Before eight o'clock tonight, Henrik. Both of you. Because at eight-thirteen my blood clears completely, and I am not touching that brass locket until every single lie from eighteen sixty-four is dead on the table."
    },
    {
      "beat_id": 16,
      "timestamp": "2026-11-01T19:58:00Z",
      "scene_title": "Fifteen Minutes to Clear Blood",
      "player_input": "I fast-forward seven hours and fifty-eight minutes to Sunday evening at seven-fifty-eight, fifteen minutes before the twenty-four-hour vervain clearance window and the Glass Covenant both hit eight-thirteen PM. Inside Halvorsen Manor's quiet library, where Isabel's printed zoom photographs of the 1864 coroner's annex lie spread across the mahogany desk beside Clara's unclasped brass locket and my burner phone, I pour zero bourbon, keep my distance across the hearth rug, and look cleanly from Henrik's bowed shoulders to Clara's steady eyes. Dropping every ounce of brotherly sarcasm, I tell them both that Henrik owes Clara the complete unedited truth about Evelyn Reid and that brass locket before eight-thirteen strikes, so when the last trace of vervain clears her veins she can clasp that locket back on or leave it on this desk knowing every secret inside this house.",
      "clean_script": "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\nSoft hearthlight touches Isabel's printed photographs of the 1864 coroner's annex spread across the mahogany desk beside Clara's unclasped brass locket. In the hall, the tall clock ticks cleanly toward eight. HENRIK stands beside the walnut shelves, meeting Clara's gaze without flinching.\n\nHENRIK\nMartha lied about why I forged that locket, Clara. When Elias Penn bolted the Mill Creek cellar in eighteen sixty-four, Damian tore the iron bar clean off the door with blistered hands. He dragged eleven people out until the roof beams came down on his shoulders. Your great-great-grandmother Evelyn Reid crawled back through the smoke and hauled my unconscious brother out under the creek willow.\n\nHenrik glances quietly across the hearth rug at Damian, every trace of a century's bitterness gone from his voice.\n\nHENRIK\nShe tore her own linen shawl to bind his burns while Penn's militia hunted the ridge. I forged that brass locket three nights later and sealed her survival under my wax signet because I was terrified Damian's grief would turn him reckless enough to bring the Council back to Evelyn's door. I hid her name from you both out of my own fear, Damian. And I was wrong.\n\nCLARA\n(lifting the small brass locket and flipping open the tiny hinge)\nAn engraved 'H' right under the clasp. Twelve years old, I thought it stood for heritage.\n\nOn the mahogany desk, Damian's burner phone buzzes urgently and clicks straight onto speaker.\n\nISABEL (V.O.)\n(through speaker, rapid and sharp)\nStop whatever gothic family therapy you three are having and listen fast. Monday's Chronicle front page on Elias Penn's timber fraud is locked at the printer. Penn panicked and just called an emergency closed-door Council vote for nine o'clock sharp at Old Mill Creek Bridge. Worse, my statehouse contact confirmed Sheriff Martha signed a cross-county warrant for an outside Virginia State Hunter liaison. State plates just rolled up behind Martha's cruiser, and Deputy Harlan's county radio cannot touch them.\n\nISABEL (V.O.)\nI am parked up on Mill Creek ridge with my telephoto lens and spare tape. You have sixty minutes before they sign a warrant to burn your manor down, so get moving.\n\nThe burner clicks dead. Silence settles back over the warm library as the hallway pendulum marks seven-fifty-nine. Clara closes the brass hinge softly, lifts the slender chain between her fingers, and looks straight across the hearth rug at Damian.\n\nCLARA\nFourteen minutes until my blood runs completely clear, Damian. Sixty minutes until a State Hunter stands on the bridge where Evelyn Reid saved your life.\n\nHer fingers hover steadily right over the tiny brass clasp, neither fastening it nor setting it down.\n\nCLARA\nTell me honestly, without a shred of swagger: if I leave this locket right here on your desk when the clock strikes eight-thirteen and ride out to Old Mill Creek Bridge beside you, are we fighting to win a clever game tonight, or are we finally fighting for a town worth staying in?"
    }
  ]
}
```
