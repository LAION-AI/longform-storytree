# Subagent Rollout Handoff Pack — Chunk 04

- **Scenario:** `bramwell_crossing_damon` — *Bramwell Crossing: The Red Vervain*
- **Beat Window:** Beat `29` → Beat `40` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-02T07:15:00Z` (Monday, Nov 02, 2026 — 07:15 AM UTC)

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
  "scenario_id": "bramwell_crossing_damon",
  "next_beat_id": 29,
  "current_clock_iso": "2026-11-02T07:15:00Z",
  "current_day_label": "Monday, Nov 02, 2026 — 07:15 AM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_vervain_immunity_gate",
      "name": "Vervain Compulsion Hard Shield",
      "status": "active",
      "targets": [
        "npc_clara",
        "npc_sheriff_martha"
      ],
      "alert": "TIMER_TICKING (10.25h / 24.0h)",
      "condition": "Any eye-contact compulsion attempted against an adult wearing or ingesting fresh vervain fails silently—allowing a clever human to FAKE compliance while secretly gathering evidence against Damian.",
      "exceptions": [
        "Only breaks if vervain is physically removed AND leaves the bloodstream after 24 hours"
      ],
      "hard_invariants": [
        "Damian CANNOT compel Clara while obj_vervain_locket is intact; must win her trust or outmaneuver her without supernatural shortcuts"
      ],
      "intensity_driver": "galloway_vervain_shield_confirmed",
      "collision_warnings": [
        "npc_clara: collides with trg_hearth_threshold_covenant"
      ]
    },
    {
      "trigger_id": "trg_isabel_silver_cufflink_tell",
      "name": "Isabel's Silver-Glass Confession Loop",
      "status": "suppressed",
      "targets": [
        "npc_isabel"
      ],
      "alert": "TIMER_DUE (35.08h >= 6.0h)",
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
      "alert": "TIMER_TICKING (10.2h / 12.0h)",
      "condition": "Whenever Sheriff Martha orders Deputy Cole Harlan to deploy off-book Council weapons or conduct warrantless raids against unarmed citizens, he feels an urgent professional duty to radio every weapon serial number and order onto the open county dispatch channel first.",
      "exceptions": [
        "Pauses automatically if an actual violent crime occurs in front of him",
        "Does not impair Harlan's tactical judgment, lawful policing, or loyalty to Bramwell Crossing"
      ],
      "hard_invariants": [
        "Harlan retains full sharp intelligence and professional pride, experiencing the protocol strictly as principled Virginia police academy discipline"
      ],
      "intensity_driver": "bridge_channel_one_intervention"
    },
    {
      "trigger_id": "trg_hearth_threshold_covenant",
      "name": "The Unshielded Threshold Covenant",
      "status": "active",
      "targets": [
        "pc_damian",
        "npc_clara",
        "npc_henrik"
      ],
      "alert": "TIMER_TICKING (10.38h / 24.0h)",
      "condition": "With Clara unshielded past 8:13 PM, Damian and Henrik swear zero compulsion on Clara, mandatory prior clause disclosure before compelling any Bramwell Crossing resident, and full transparency on 1864 records; if Clara speaks 'Close the ledger', any active non-lethal compulsion Damian deploys in town suspends immediately.",
      "exceptions": [
        "Lethal self-defense against an armed hunter firing vervain or silver suspends pre-disclosure for 15 minutes only, requiring full accounting afterward",
        "Does not bind Isabel's independent journalism or Sheriff Martha's county office"
      ],
      "hard_invariants": [
        "Clara remains completely uncompelled and sovereign with clear blood; any breach forfeits her trust permanently and sends the 1864 Coroner's Annex to State records"
      ],
      "intensity_driver": "prior_clause_disclosure_honored",
      "collision_warnings": [
        "npc_clara: collides with trg_vervain_immunity_gate"
      ]
    },
    {
      "trigger_id": "trg_penn_ledger_candor_vow",
      "name": "The Signed-Ink Restitution Compulsion",
      "status": "active",
      "targets": [
        "npc_councilman_penn"
      ],
      "alert": "TIMER_TICKING (10.2h / 12.0h)",
      "condition": "Whenever Councilman Arthur Penn puts pen to any municipal warrant, demolition order, bank loan, or Founders' Council charter touching Bramwell Crossing property, he feels an urgent patrician duty to recite aloud loud enough for every witness to hear the exact 1864 Elias Penn forged 312 timber acres and the eleven cellar witnesses before ink touches paper, rationalizing it as brilliant aristocratic transparency ahead of Monday's Chronicle.",
      "exceptions": [
        "Pauses automatically under sworn oath in a formal state courtroom",
        "Pauses immediately if an unarmed bystander faces imminent physical danger in the same room"
      ],
      "hard_invariants": [
        "Penn retains full sharp legal intelligence, patrician pride, and political ambition; cannot be forced to harm himself or reveal supernatural secrets"
      ],
      "intensity_driver": "bridge_warrant_public_confession"
    }
  ],
  "entities_folded_state": {
    "pc_damian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_front_porch",
        "emotional": "grounded_unarmored_resolve -> quiet_earned_belonging",
        "blood_thirst": "managed",
        "knowledge_gained": "48h_state_ultimatum_and_1864_sanctuary_charter"
      }
    },
    "npc_clara": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_front_porch",
        "age": 25,
        "role": "municipal_archivist_vervain_wearer",
        "emotional": "luminous_unhurried_devotion -> stunned_fierce_resolve",
        "vervain_protected": false,
        "social_relational": "unshielded_chosen_partner",
        "psychological_defense": "fake_compliance_bluff_active",
        "knowledge_gained": "evelyn_reid_cosigned_1864_mill_creek_sanctuary_charter",
        "cognitive_beliefs": "both_brothers_share_1864_past_and_damian_risks_restraint",
        "clothing_appearance": "crisp_cream_wool_sweater_no_locket"
      }
    },
    "npc_henrik": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_front_porch",
        "age": 160,
        "role": "restrained_vampire_brother",
        "emotional": "steady_fraternal_partnership -> poised_flank_sentinel",
        "social_relational": "challenges_damian_hollow_control",
        "knowledge_gained": "catherine_caldwell_filed_charter_revocation"
      }
    },
    "npc_sheriff_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "county_cruiser_departing",
        "age": 46,
        "role": "founders_council_hunter",
        "emotional": "blistering_cornered_rage -> venomous_parting_gambit",
        "cognitive_beliefs": "confirms_both_halvorsen_brothers_in_town",
        "social_relational": "targets_clara_archive_access"
      }
    },
    "npc_isabel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_sunroom",
        "age": 27,
        "role": "journalist_compelled_informant",
        "emotional": "focused_press_watchdog -> triumphant_alert_warning",
        "cognitive_beliefs": "fully_autonomous_and_aware_of_killswitch",
        "knowledge_gained": "recalled_damian_fangs_and_tuesday_compulsion",
        "social_relational": "sets_strict_editorial_boundary_with_damian"
      }
    },
    "obj_vervain_locket": {
      "entity_type": "object",
      "state": {
        "spatial_location": "halvorsen_manor_library_desk",
        "status": "left_unclasped_on_manor_desk_blood_clear",
        "ownership_possession": "left_voluntarily_on_desk"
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
        "alert_level": "fractured_quorum_collapsed -> state_charter_revocation_clock_48h"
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
        "location": "old_mill_creek_bridge",
        "role": "county_deputy_procedural_check",
        "emotional": "upright_procedural -> iron_channel_one_integrity"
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
        "location": "mill_creek_bridge_east_approach",
        "role": "founders_council_chairman",
        "emotional": "pompous_preemptive_candor -> horrified_public_ruin"
      }
    },
    "obj_1864_coroner_annex": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_investigator_galloway_evidence_sleeve",
        "spatial_location": "galloway_state_briefcase",
        "physical_condition": "reverse_side_charter_photographed"
      }
    },
    "obj_hunter_lens_clip": {
      "entity_type": "object",
      "state": {
        "spatial_location": "halvorsen_manor_front_gate",
        "ownership_possession": "npc_henrik",
        "physical_condition": "vervain_oil_trace_present"
      }
    },
    "npc_investigator_galloway": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_front_porch",
        "age": 44,
        "role": "virginia_state_hunter_liaison",
        "vervain_protected": true,
        "emotional": "intrigued_sunrise_reckoning -> cool_48h_statutory_ultimatum"
      }
    },
    "obj_dusk_manor_photo": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_investigator_galloway",
        "spatial_location": "mill_creek_bridge_east_approach",
        "physical_condition": "timestamped_1938_clara_volvo_at_manor"
      }
    },
    "obj_monday_chronicle_frontpage": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_isabel",
        "spatial_location": "halvorsen_manor_sunroom",
        "physical_condition": "fresh_monday_frontpage_and_online_extra"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_clara": {
      "knows": [
        "Evelyn Reid did not merely rescue Damian in 1864—she co-signed a legally binding 1864 Mill Creek Sanctuary Charter with Henrik Halvorsen and Judge Thomas Caldwell",
        "Richmond appellate attorney Catherine Caldwell just filed an emergency revocation docket and arrives in town at dusk",
        "They have exactly 48 hours until Wednesday sunrise to locate the original sealed charter inside the Founders' Archive vault and hold the sanctuary line"
      ],
      "falsely_believes": [
        "The original 1864 Sanctuary Charter is simply sitting undisturbed inside Box 14 waiting for her morning key"
      ],
      "hides": [
        "A sudden fierce bolt of ancestral recognition seeing Evelyn Reid's crisp nineteenth-century signature printed right beside Henrik's under Monday frost"
      ],
      "must_not_know": [
        "Sheriff Martha already emptied one sub-folder from the courthouse side annex before her suspension took effect at 6:25 AM"
      ]
    },
    "npc_sheriff_martha": {
      "knows": [
        "Her county authority is headed for an immediate Commonwealth Attorney review thanks to Deputy Harlan's Channel One log",
        "Putting the physical 1864 Coroner's Annex directly into Martin Galloway's gloved hands guarantees Richmond sees the reverse-side Sanctuary Charter before dawn"
      ],
      "falsely_believes": [
        "Henrik concealed the third signature on the back of the annex purely out of shame"
      ],
      "hides": [
        "Bitter, cold satisfaction knowing she just dropped a state-level time bomb right onto Halvorsen Manor's porch"
      ],
      "must_not_know": [
        "Isabel already uploaded two encrypted backups of the bridge audio to her Chronicle cloud server"
      ]
    },
    "npc_henrik": {
      "knows": [
        "Judge Thomas Caldwell's line did NOT die out—his great-granddaughter Catherine Caldwell is an appellate litigator driving in from Richmond by dusk",
        "Halvorsen Manor faces a lawful 48-hour daylight enforcement clock unless the original 1864 Sanctuary Charter is produced and upheld"
      ],
      "falsely_believes": [
        "Catherine Caldwell learned about the charter only from Galloway's 5:00 AM Richmond Archive ping"
      ],
      "hides": [
        "Grim determination to stand beside Damian and Clara in broad daylight without running from Virginia ever again"
      ],
      "must_not_know": [
        "Sheriff Martha quietly contacted Catherine Caldwell forty-eight hours ago as her backup contingency"
      ]
    },
    "npc_isabel": {
      "knows": [
        "Every word of Galloway's 48-hour ultimatum, Evelyn Reid's 1864 Sanctuary Charter signature, and Catherine Caldwell's dusk arrival is now inked cleanly inside her press notebook",
        "Monday's local timber-fraud story just grew straight into a Richmond appellate thriller"
      ],
      "falsely_believes": [
        "Martin Galloway is acting purely as a neutral statutory referee"
      ],
      "hides": [
        "She is already planning to pull every Virginia bar filing on Catherine Caldwell before noon"
      ],
      "must_not_know": [
        "The exact supernatural terms hidden inside the original 1864 Sanctuary Charter"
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
        "Councilman Penn just admitted on open record to forged 1864 timber surveys backing an unpermitted Sunday night warrant",
        "Sheriff Martha just ordered him to arrest the county archivist without a judicial warrant and seize a reporter's camera off public ridge land"
      ],
      "falsely_believes": [
        "Keying Channel One right in front of the Richmond investigator is purely his own principled Virginia police academy discipline"
      ],
      "hides": [
        "Genuine personal respect for Clara Reid standing completely steady while Martha tried to grab her sleeve"
      ],
      "must_not_know": [
        "Damian planted trg_deputy_vervain_blindspot on him in the Gala boxwood alley twenty-five hours ago"
      ]
    },
    "npc_councilman_penn": {
      "knows": [
        "He just recited Elias Penn's 312 forged timber acres and eleven cellar victims aloud in front of three Council elders, a Virginia State Investigator, and Deputy Harlan's live county radio",
        "Galloway just tore the state seizure warrant diagonally in half"
      ],
      "falsely_believes": [
        "His own bold aristocratic transparency strategy simply backfired horribly because Richmond investigators have no respect for old families"
      ],
      "hides": [
        "Dawning cold terror realizing his Monday bank board vote and family fortune just died on the planks"
      ],
      "must_not_know": [
        "Damian planted trg_penn_ledger_candor_vow beside his Lincoln seven minutes ago"
      ]
    },
    "npc_investigator_galloway": {
      "knows": [
        "The stitched linen backing of obj_1864_coroner_annex carries the legally recorded 1864 Mill Creek Sanctuary Charter co-signed by Henrik Halvorsen, Evelyn Reid, and Judge Thomas Caldwell",
        "Judge Caldwell's living great-granddaughter, Richmond appellate litigator Catherine Caldwell, filed an emergency statutory revocation docket at 5:30 AM and arrives in Bramwell Crossing at dusk",
        "Under Virginia statutory code, Halvorsen Manor has exactly 48 hours (until Wednesday sunrise) to produce the sealed original charter from the Archive vault and prove compliance"
      ],
      "falsely_believes": [
        "Clara Reid may have deliberately concealed her great-great-grandmother's signatory stake in Halvorsen Manor"
      ],
      "hides": [
        "Quiet unease over how quickly Catherine Caldwell mobilized at 5:30 AM—suggesting Sheriff Martha may have tipped Caldwell off days before the Gala"
      ],
      "must_not_know": [
        "Clara's vervain shield cleared at 8:13 PM last night and she stands completely unarmored beside Damian right now"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk_index": 3,
      "beat_range": "17-28",
      "time_span": "2026-11-01T19:58:00Z -> 2026-11-02T07:15:00Z",
      "word_count": 137,
      "summary": "From Sunday 7:58 PM to Monday 7:15 AM (Beats 17-28), Damian reconciled with Henrik and honored Clara's 8:13 PM vervain clearance, expiring the Glass Covenant cleanly. Unshielded by choice, Clara left her brass locket on the desk and sealed the Unshielded Threshold Covenant holding veto power over Damian's town compulsions. After dusk tire tracks exposed State Hunter surveillance, Isabel identified vervain-shielded Virginia Investigator Martin Galloway at Old Mill Creek Bridge. With Clara's prior approval, Damian planted the Signed-Ink Restitution compulsion on unshielded Councilman Arthur Penn. At 9:00 PM, Penn's compulsion fired aloud on ink contact, Deputy Harlan logged Sheriff Martha's unlawful arrest order on Channel One, and Galloway voided the warrant. By Monday sunrise, Isabel's Chronicle toppled Penn and triggered Martha's state review, before Galloway delivered a 48-hour ultimatum over Evelyn Reid's newly exposed 1864 Sanctuary Charter."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 23,
      "timestamp": "2026-11-01T21:00:00Z",
      "scene_title": "Nine O'Clock on the Timbers",
      "player_input": "Stepping openly onto the lantern-lit timbers of Old Mill Creek Bridge on the stroke of nine beside Clara and Investigator Martin Galloway while Henrik emerges calmly from the eastern willow shadow to flank the far rail, I face Sheriff Martha, Councilman Penn, and three startled Founders' Council elders without a hint of threat or flight. Holding Galloway's level gaze deliberately for two steady seconds to test cleanly whether his bitter steel thermos truly carries fresh vervain, I tell Sheriff Martha aloud in front of the entire quorum that if she dragged a former Richmond prosecutor across the county line to rubber-stamp a midnight raid, she ought to show Mr. Galloway the back of the eighteen sixty-four coroner's annex buttoned inside her wool coat before Arthur Penn puts ink to paper.",
      "clean_script": "EXT. OLD MILL CREEK BRIDGE - NIGHT\n\nKerosene lanterns hiss along the 1864 rafters as Damian, CLARA, and INVESTIGATOR GALLOWAY step onto the timber deck. Across the far rail, HENRIK emerges cleanly from the willow shadow. Galloway meets Damian's steady, unblinking eye contact for two full seconds without the faintest flicker, then lets out a short, bone-dry chuckle.\n\nINVESTIGATOR GALLOWAY\nNice probe, Mr. Halvorsen. Four ounces of fresh steeped leaf before I crossed the county line; saves everyone's evening. Now, Sheriff Martha, before we go one inch further, would you care to explain why my Richmond warrant packet never mentioned an eighteen sixty-four coroner's annex sitting inside your wool coat?\n\nSHERIFF MARTHA\n(snapping sharply, stepping between Galloway and Clara)\nThat annex is county historical property, Martin, not state jurisdiction! And I would not take legal advice from a twenty-five-year-old clerk who spent Sunday night behind a Halvorsen iron gate compromising county keys!\n\nCLARA\n(voice cool, clear over the rushing creek)\nEvery archive key is accounted for on the county log, Sheriff. Unlike the eighteen sixty-four folio you lifted from the courthouse sub-vault without a clerk's checkout slip, or the three unmarked tactical crates Deputy Harlan logged onto Channel One this morning.\n\nHENRIK\n(from the far timber rail, calm and resonant)\nAsk her why she refuses to show Richmond the wax crest on that sheet, Investigator. Or why Councilman Penn tried to padlock the municipal vault before noon today.\n\nSHERIFF MARTHA\nEnough! Nine o'clock sharp, Councilmen. I did not call an emergency quorum in freezing fog to listen to two Halvorsens lecture my county! Arthur, put your chairman's signature on the cross-county charter line right now so Investigator Galloway can execute his warrant before midnight.\n\nMartha shoves the open stamped warrant folder squarely onto the timber rail in front of COUNCILMAN PENN. Galloway raises one calm gloved finger before Penn's nib can touch paper.\n\nINVESTIGATOR GALLOWAY\nHold on, Councilman. Under Virginia Special Heritage statute, your signature carries penalty of perjury. Before your pen touches that sheet, state cleanly for the quorum that the Founders' Council holds uncontested lawful title to the Mill Creek deeds backing this emergency petition.\n\nCOUNCILMAN PENN\n(twisting the gold cap off his fountain pen, puffing out his chest proudly)\nUncontested? Investigator, let me show you how a Penn gets cleanly ahead of small-town gossip before Monday's ink even dries."
    },
    {
      "beat_id": 24,
      "timestamp": "2026-11-01T21:03:00Z",
      "scene_title": "Three Rules on One Warrant",
      "player_input": "Keeping both hands calmly inside my wool overcoat pockets beside Clara and Henrik on the echoing timber planks, I do not say another word to Councilman Penn or touch a single piece of parchment. Instead, I nod politely once toward the stamped warrant resting on the timber rail as Arthur Penn lowers his gold fountain pen, while glancing briefly toward the western approach where Deputy Cole Harlan's patrol cruiser just rolled cleanly onto the gravel with its Channel One shoulder mic already live.",
      "clean_script": "EXT. OLD MILL CREEK BRIDGE - CONTINUOUS\n\nCOUNCILMAN PENN lowers his gold fountain pen toward the state signature block. One inch above the paper, his hand halts cleanly as his patrician voice booms across the echoing timber roof.\n\nCOUNCILMAN PENN\nBefore ink touches this page, let every gentleman here appreciate fearless Virginia transparency! Yes, my great-grandfather Elias Penn forged three hundred and twelve acres of Mill Creek timber surveys in October eighteen sixty-four, and yes, he bolted eleven sworn tenant witnesses inside that burning cellar before buying their deeds at dawn! Now that we are cleanly ahead of Monday's Chronicle, let us sign!\n\nDead silence drops over the bridge except for the roaring creek. Three Founders' Council elders step backward in pale shock, one muttering angrily about his bank board seat as Penn blinks down at their faces, his pompous smile cracking open in stunned horror.\n\nCOUNCIL ELDER\nThree hundred and twelve forged acres? Arthur, you swore to this board on Friday those timber deeds were clean! I am not putting my signature anywhere near a cellar arson cover-up!\n\nSHERIFF MARTHA\n(lunging sharply toward Clara's sleeve, voice snapping)\nShut your mouth, Arthur! Deputy Harlan, get over here! Cuff Miss Reid for obstructing a county warrant and hike up that ridge to confiscate Isabel's camera before she leaves the county!\n\nDEPUTY HARLAN steps smoothly from the western planks right between Martha's outstretched hand and Clara's coat sleeve, pressing his shoulder mic with flat, unhurried academy poise.\n\nDEPUTY HARLAN\n(into shoulder mic, crisp and unmistakable)\nDispatch, Unit Four at Old Mill Creek Bridge. Logging Sheriff Martha's verbal order at twenty-one-oh-three to arrest county archivist Clara Reid without a judicial warrant and seize press equipment off public ridge land, while one unmarked silver dart rifle remains unlogged in the Sheriff's cruiser trunk. Also noting Councilman Arthur Penn's live verbal statement regarding three hundred twelve forged timber acres and eleven cellar deaths.\n\nINVESTIGATOR GALLOWAY reaches calmly across the timber rail, lifts the unsigned warrant out of Penn's shaking fingers, and tears a crisp diagonal line straight through the state seal.\n\nINVESTIGATOR GALLOWAY\nThis warrant is void, Sheriff. Nobody drags Virginia Special Heritage Enforcement across a county line to bury a century-old timber arson. Now step back from Miss Reid and put that eighteen sixty-four coroner's annex right here on the timber rail."
    },
    {
      "beat_id": 25,
      "timestamp": "2026-11-01T21:08:00Z",
      "scene_title": "The Unburned Seal",
      "player_input": "Stepping one quiet pace beside Henrik and Clara as the three Founders' Council elders hurry off the planks toward their sedans and Arthur Penn stumbles mute back to his Lincoln, I keep both hands open in plain view of Special Investigator Martin Galloway and tell Sheriff Martha calmly that since she carried Evelyn Reid's eighteen sixty-four Coroner's Annex all the way out into the creek fog, she can lay it cleanly on the timber rail for Richmond and the county archivist instead of hiding behind her grandfather's badge.",
      "clean_script": "EXT. OLD MILL CREEK BRIDGE - CONTINUOUS\n\nSHERIFF MARTHA draws the stiff, yellowed 1864 Coroner's Annex from inside her wool coat and slams it squarely onto the wet timber rail beside INVESTIGATOR GALLOWAY's briefcase, her gaze locking ice-cold onto HENRIK.\n\nSHERIFF MARTHA\nThere is your county exhibit, Martin. Slide it into a state sleeve and read the stitched linen backing under bright light tonight. Ask saintly Henrik why he forgot to tell Miss Reid whose third signature sits right beneath his burgundy wax crest. Enjoy your Channel One review tomorrow, Cole. I am done talking to children.\n\nMartha turns cleanly and marches back toward her cruiser with DEPUTY HARLAN matching her stride half a pace behind. Galloway slips the yellowed folio carefully into a clear state evidence sleeve without breaking the wax seal, zips his leather briefcase, and fixes Damian with a dry, unblinking stare.\n\nINVESTIGATOR GALLOWAY\nDo not mistake a voided warrant for an acquittal, Mr. Halvorsen. Twenty years in a courtroom taught me that pompous county chairmen do not spontaneously recite century-old felonies by sheer coincidence. I am going to read every word on the back of this linen tonight, run it through Richmond at five, and stand on your front porch at seven-fifteen sharp tomorrow morning. Have coffee ready, Miss Reid.\n\nGalloway walks briskly back to his silver SUV and pulls cleanly out into the fog. Silence settles over the covered bridge as Damian's burner phone buzzes briskly on speaker.\n\nISABEL (V.O.)\n(through speaker, crisp and electric)\nDual audio backups green, forty clean frames of Galloway tearing the warrant in half, and my editor just cleared a six AM online extra to run right beside Monday's front page. Take your archivist home out of this fog, Damian. I am bringing fresh hot newsprint to your sunroom at quarter to seven.\n\nThe line clicks off. CLARA glances cleanly across the lantern light at Henrik's quiet stillness, then slips her cold fingers gently against Damian's wool sleeve.\n\nCLARA\nHenrik, you can tell us about that third signature on the drive home. Right now, nobody bled, Arthur Penn just buried his own legacy on county radio, and I would very much like a warm fire before seven-fifteen arrives."
    },
    {
      "beat_id": 26,
      "timestamp": "2026-11-01T22:35:00Z",
      "scene_title": "What Stays When the Armor Drops",
      "player_input": "I fast-forward one hour and twenty-seven minutes to ten-thirty-five Sunday night back inside Halvorsen Manor's quiet upstairs bedroom, where applewood firelight warms the dark wainscot while Henrik stays downstairs pouring himself a quiet glass of scotch and locking the shutters after explaining everything he remembered about old Judge Caldwell's 1864 peace line. With Clara's brass locket still sitting untouched downstairs on the mahogany library desk and eight hours left before Investigator Galloway arrives at sunrise, I drape my wool coat over the armchair, step unhurriedly to where Clara stands unwinding her damp scarf beside the hearth, and ask her softly without a shred of swagger whether she regrets leaving that brass chain downstairs tonight.",
      "clean_script": "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\nSoft applewood firelight washes across dark walnut wainscoting and wide linen curtains. CLARA unwinds her damp wool scarf neatly over the hearth chair, turning back toward Damian with a quiet, unhurried smile.\n\nCLARA\nRegret leaving it downstairs? Damian, ten minutes ago your brother sat in the front seat of a sedan and told us the honest truth without us having to pry it out of him with a crowbar. Eleven tenants who burned in eighteen sixty-four finally had their names read aloud on county dispatch. And you walked through an armed trap with both hands in your coat pockets.\n\nShe steps smoothly across the firelit rug until she stands right inside his warmth, lifting both hands to unfasten the top buttons of his dark linen shirt unhurriedly.\n\nCLARA\n(voice dropping low, wry warmth brushing his mouth)\nIf I wanted brass armor between us, I would have left it clasped at eight-thirteen. You spent a hundred and sixty years treating every room like a rigged card table because winning felt safer than caring whether anyone stayed past sunrise. Look at this room tonight, Damian. Nobody is bluffing. Nobody is keeping score. Stop rehearsing Martin Galloway's cross-examination for seven hours and stay right here with me.\n\nShe draws his collar gently apart, sliding her warm palms inside against the steady rise of his chest while her wool sweater slips softly off one shoulder. Leaning up cleanly, she meets his mouth in a slow, unhurried kiss that deepens without rush or swagger. Warm breath mingles against warm skin as her lips trace the clean line of his jaw down to his throat, then tilt smoothly back while his mouth glides across the curve of her neck and unshielded collarbone, fingers caressing softly down the warm hollow of her spine as she curls one hand into his dark hair and pulls him close toward the wide firelit bed.\n\nCLARA\n(whispering softly against his lips, unhurried and sure)\nMorning can wait its turn, Damian. No games tonight. Just stay.\n\nThe applewood coals settle into deep golden light across the oak floorboards as he follows her smoothly down into the warm linen.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 27,
      "timestamp": "2026-11-02T06:45:00Z",
      "scene_title": "Monday Ink and Cold Coffee",
      "player_input": "I fast-forward eight hours and ten minutes across the fade-to-black to crisp Monday dawn at six-forty-five in the sunlit glass sunroom of Halvorsen Manor, pouring three fresh mugs of black coffee that Clara actually brewed properly before sunrise while Henrik glances up from the porch glass as Isabel's hatchback crunches briskly up the frosted gravel. Opening the french doors smoothly to let Isabel stride in carrying a fresh, ink-smelling bundle of Monday's Bramwell Chronicle, I ask her dryly how fast Arthur Penn's bank board folded over breakfast and whether Richmond already hung Sheriff Martha out to dry.",
      "clean_script": "INT. HALVORSEN MANOR SUNROOM - MORNING\n\nBright November sunrise pours across white frost outside the glass sunroom. ISABEL strides through the french doors and drops a crisp, ink-smelling stack of Monday's Bramwell Chronicle squarely onto the oak table beside Clara's porcelain coffee mugs.\n\nISABEL\nFront page across three counties, online audio clip hit twelve thousand listens before six-thirty, and thank God someone finally taught this house how to brew decent coffee. Arthur Penn's bank board suspended his chairmanship at six-ten sharp. Funniest part? My courthouse tipster says Penn tried to sign a quiet resignation memo in front of four corporate attorneys and inexplicably started reciting Elias Penn's three hundred and twelve forged acres all over again.\n\nCLARA\n(taking a calm sip from her mug, dry smile flashing once toward Damian)\nBank paperwork. What an unfortunate bout of aristocratic transparency before breakfast.\n\nISABEL\nAnd at six-twenty-five, the Commonwealth Attorney placed Sheriff Martha on formal administrative inquiry over those unlogged dart crates Deputy Harlan broadcast on Channel One. Harlan is running spotless day-shift patrol like nothing happened, and half the county courthouse is calling my desk asking for copies of Clara's certified eighteen sixty-four parish roll. Before you pour yourself a victory lap, Damian, listen to the bad news.\n\nHENRIK\n(resting two quiet fingers beside the printed headline exonerating 1864, looking up cleanly)\nSixteen decades of waiting for Bramwell Crossing to read what actually happened in that cellar, and it lasted twenty minutes before Richmond answered. You heard from your statehouse source.\n\nISABEL\nFive minutes ago. Special Investigator Martin Galloway pulled a priority five AM historical charter docket straight out of the Virginia State Archives and routed a copy straight to an appellate litigator in Richmond. Whatever Martha handed him on the back of that eighteen sixty-four annex did not make him pack his bags for home. Look out your glass.\n\nThrough the frosted oaks, an unmarked silver state SUV rolls smoothly up the gravel drive and parks politely at the bottom stone step.\n\nCLARA\n(setting her warm mug down cleanly, steady and composed)\nFifteen minutes early, parked right by the steps, waiting respectfully for seven-fifteen without a single siren or deputy behind him. Grab your notebook, Isabel, and finish your coffee, Henrik. Let us go greet Virginia out in clean daylight."
    },
    {
      "beat_id": 28,
      "timestamp": "2026-11-02T07:15:00Z",
      "scene_title": "The Second Signature at Sunrise",
      "player_input": "Thirty minutes later at seven-fifteen sharp in bright Monday frost, stepping cleanly onto the wide sunlit front porch of Halvorsen Manor with Clara right beside my shoulder, Henrik steady at the top step, and Isabel leaning calmly against the white column with her press notebook open, I greet Special Investigator Martin Galloway as he climbs the stone stairs alone and visibly unarmed holding a thick manila state dossier. Meeting his level, vervain-shielded gaze without a flicker of evasion, I tell him smoothly that he is welcome to a fresh cup of Clara's coffee before he tells us what he found stitched onto the back of Evelyn Reid's eighteen sixty-four Coroner's Annex.",
      "clean_script": "EXT. HALVORSEN MANOR FRONT PORCH - MORNING\n\nBright Monday frost steams gently off the wide painted porch rail. INVESTIGATOR GALLOWAY mounts the top stone step alone and visibly unarmed, declining coffee with a polite nod before laying a crisp ultraviolet-lit photograph flat beside his dusk print of Clara's Volvo.\n\nINVESTIGATOR GALLOWAY\nPass on the coffee, Mr. Halvorsen; I prefer to keep my hands clean when I serve state notice. Stitched beneath your brother's burgundy wax crest on the reverse linen of that eighteen sixty-four coroner's annex sits a legally recorded document: the Mill Creek Sanctuary Charter. Three co-signatories. Henrik Halvorsen. Judge Thomas Caldwell. And Evelyn Reid.\n\nHENRIK\n(voice low, iron-steady, eyes fixed on the UV print)\nWe believed Judge Caldwell's line left Virginia in nineteen-twelve, Investigator.\n\nINVESTIGATOR GALLOWAY\nYou believed wrong. Judge Caldwell's great-granddaughter, Richmond appellate litigator Catherine Caldwell, filed an emergency statutory revocation docket at five-thirty this morning and arrives in Bramwell Crossing at dusk. Under Virginia Special Heritage code, that charter shields this estate only if the original sealed parchment is produced from the municipal vault and verified intact.\n\nISABEL\n(pen freezing briefly over her open press pad, whistling low)\nCatherine Caldwell? She dismantled two Richmond land trusts before the Virginia Supreme Court last spring. Arthur Penn was a warm-up act.\n\nINVESTIGATOR GALLOWAY\nForty-eight hours, Mr. Halvorsen. Wednesday sunrise, seven-fifteen sharp. Produce the original sealed eighteen sixty-four Sanctuary Charter and meet Miss Caldwell's statutory audit, or Virginia State Heritage Enforcement executes a full daylight sweep of Halvorsen Manor.\n\nGalloway shifts his flat, courteous gaze cleanly onto CLARA, resting one gloved fingertip beside Evelyn Reid's crisp nineteenth-century signature.\n\nINVESTIGATOR GALLOWAY\nOne quiet question before I drive back to town, Miss Reid. Did you know your own great-great-grandmother signed a bloodline charter tying the Reid name to this house, or are you walking into your archive vault at nine o'clock blind?\n\nCLARA\n(meeting Galloway's gaze cleanly in bright sunlight, unshielded and diamond-steady)\nI did not know until thirty seconds ago, Investigator. Which means I am not walking into my vault at nine o'clock. I am going right now. And you can tell Catherine Caldwell when she hits the county line at dusk that Evelyn Reid signed her name in good ink, and none of us are going anywhere."
    }
  ]
}
```
