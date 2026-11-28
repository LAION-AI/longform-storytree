# Subagent Rollout Handoff Pack — Chunk 02

- **Scenario:** `savannah_katherine_double_life` — *Magnolia Vault: The Velvet Alibi*
- **Beat Window:** Beat `9` → Beat `16` (`8` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-07T18:30:00Z` (Saturday, Nov 07, 2026 — 06:30 PM UTC)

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
  "scenario_id": "savannah_katherine_double_life",
  "next_beat_id": 9,
  "current_clock_iso": "2026-11-07T18:30:00Z",
  "current_day_label": "Saturday, Nov 07, 2026 — 06:30 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_marcel_proxy_switch",
      "name": "Marcel's Mirror-Name Contingency",
      "status": "active",
      "targets": [
        "npc_marcel"
      ],
      "alert": "TIMER_DUE (18.88h >= 12.0h)",
      "condition": "Compelled by Katarina one week ago: whenever anyone from River Street asks Marcel for 'Katarina,' he smoothly directs them to Helena's restoration studio with convincing innocence—EXCEPT if Helena personally asks him where her sapphire brooch went, guilt breaks through his rehearsed calm.",
      "exceptions": [
        "Does not override Marcel's genuine affection for Helena"
      ],
      "hard_invariants": [
        "Marcel consciously believes he is doing a harmless social favor until the brooch contradiction hits"
      ],
      "intensity_driver": "exception_triggered_helena_brooch_guilt_breakthrough",
      "collision_warnings": [
        "npc_marcel: collides with trg_marcel_silver_bell_alibi"
      ]
    },
    {
      "trigger_id": "trg_celeste_blood_clock",
      "name": "Celeste's 48-Hour Harbor Audit",
      "status": "active",
      "targets": [
        "npc_celeste"
      ],
      "alert": "TIMER_TICKING (0.0h / 48.0h)",
      "condition": "Ancient envoy Celeste knows Katarina is in Savannah and will lock down every port exit within 48 hours unless Katarina either trades an authentic 1790 brass seal or misdirects Celeste cleanly—forcing Katarina to decide whether to sacrifice Helena as bait or risk her own throat protecting her.",
      "exceptions": [
        "Celeste obeys strict Old-World hospitality rules inside consecrated townhouse parlors"
      ],
      "hard_invariants": [
        "Celeste is immune to compulsion and sees through shallow flattery"
      ],
      "intensity_driver": "30.5h_of_48h_parlor_ultimatum_midnight_seal_deadline_or_dawn_foreclosures"
    },
    {
      "trigger_id": "trg_marcel_silver_bell_alibi",
      "name": "Marcel's Silver-Bell Charleston Forgery",
      "status": "active",
      "targets": [
        "npc_marcel"
      ],
      "alert": "TIMER_TICKING (0.33h / 12.0h)",
      "condition": "Whenever anyone mentions the 1790 brass seal or River Street customs manifests in Marcel's presence, his sharp dealer intellect stays intact while he locks his brass ledger in the back safe and hands them a forged Charleston shipping receipt.",
      "exceptions": [
        "Freezes immediately if Gabriel speaks Marcel's late sister's name 'Claire'",
        "Freezes immediately if Helena asks about her missing sapphire brooch"
      ],
      "hard_invariants": [
        "Marcel keeps full antique-dealer wit and consciously believes he is protecting consignment privacy",
        "Collides with trg_marcel_proxy_switch if both River Street inquiries and Helena's brooch hit simultaneously"
      ],
      "intensity_driver": "triggered_by_gabriel_naming_1790_brass_seal",
      "collision_warnings": [
        "npc_marcel: collides with trg_marcel_proxy_switch"
      ]
    },
    {
      "trigger_id": "trg_cleary_harbor_bell_loop",
      "name": "Cleary's Six-Hour Harbor Carbon Loop",
      "status": "active",
      "targets": [
        "npc_raymond_cleary"
      ],
      "alert": "TIMER_TICKING (0.0h / 6.0h)",
      "condition": "Whenever Celeste requests outbound manifest flags for Katarina or Petrova, Raymond keeps full concierge poise and presents a forged midnight Nassau charter; every 6 hours until harbor lockdown lifts, a professional itch compels him to slide carbon copies of Celeste's dockside courier routes under the loose brass threshold plate at Forsyth Square.",
      "exceptions": [
        "If Celeste invokes the Old-World hospitality oath directly, bureaucratic pride flips into dread and he refuses to lie",
        "If Celeste hands him an 18th-century silver coin directly, his pride collapses into dread and he confesses the forgery"
      ],
      "hard_invariants": [
        "Raymond retains sharp institutional intellect and believes he is demonstrating discreet luxury service",
        "Does not erase Raymond's genuine financial worry over his mother's Savannah roof repair"
      ],
      "intensity_driver": "silver_coin_exception_breached_celeste_knows_carbon_loop"
    }
  ],
  "entities_folded_state": {
    "pc_katarina": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "forsyth_balcony",
        "emotional": "velvet_alert -> jarred_recalculating",
        "disguise_active": "helena_brooch",
        "knowledge_gained": "helena_is_vervain_immune_and_cannot_be_compelled"
      }
    },
    "npc_gabriel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "forsyth_balcony",
        "age": 140,
        "role": "rival_vampire_former_lover",
        "emotional": "raw_committed -> braced_alert",
        "knowledge_gained": "katarina_planted_second_compulsion_with_claire_and_brooch_exceptions",
        "social_relational": "dropped_century_shield_demanding_real_loyalty"
      }
    },
    "npc_helena": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "savannah_art_restoration_studio",
        "age": 26,
        "role": "mortal_lookalike_restorer",
        "emotional": "self_authored_resolve -> shaken_penetrating",
        "vervain_tea_habit": true,
        "knowledge_gained": "celeste_threatens_studio_and_cellar_leases_and_hints_at_charleston_betrayal",
        "compulsion_status": "immune_via_vervain_tisane",
        "social_relational": "cautious_truce_with_gabriel_and_open_challenge_to_katarina"
      }
    },
    "npc_marcel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "jazz_cellar",
        "age": 34,
        "role": "mortal_antique_dealer_compelled_proxy",
        "emotional": "smoothly_compartmentalized_unease -> guilt_fractured_shaken",
        "psychological_defense": "proxy_switch_rationale_cracked_by_affection"
      }
    },
    "npc_celeste": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "river_street_hotel",
        "age": 420,
        "role": "ancient_hunter_envoy_antagonist",
        "emotional": "razor_amused -> dominant_surgical",
        "knowledge_gained": "helena_and_katarina_sitting_openly_together_with_gabriel_and_1919_letter"
      }
    },
    "obj_sapphire_brooch": {
      "entity_type": "object",
      "state": {
        "spatial_location": "helena_hand",
        "provenance": "stolen_from_helena_studio",
        "provenance_exposure": "recognized_by_gabriel_as_helenas_missing_pin",
        "ownership_possession": "returned_to_helena"
      }
    },
    "forsyth_balcony": {
      "entity_type": "location",
      "state": {
        "atmosphere": "seductive_sparring -> razor_ultimatum"
      }
    },
    "jazz_cellar": {
      "entity_type": "location",
      "state": {
        "atmosphere": "smoky_conspiracy -> imminent_collision"
      }
    },
    "npc_raymond_cleary": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "composed_professional -> proud_compromised",
        "psychological_defense": "compelled_bureaucratic_pride_intact"
      }
    },
    "river_street_hotel": {
      "entity_type": "location",
      "state": {
        "atmosphere": "quiet_lobby -> formal_old_world_gauntlet"
      }
    },
    "obj_1919_letter": {
      "entity_type": "object",
      "state": {
        "spatial_location": "forsyth_parlor_table",
        "visibility": "revealed_to_katarina_and_helena"
      }
    },
    "forsyth_parlor": {
      "entity_type": "location",
      "state": {
        "access_security": "consecrated_old_world_hospitality_truce_active"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_gabriel": {
      "knows": [
        "Celeste cracked Raymond Cleary via the silver coin and knows about the carbon drop",
        "Celeste is attacking Helena and Marcel through dawn legal foreclosures",
        "Celeste just invoked Charleston 1986 to drive a wedge between Helena and Katarina"
      ],
      "falsely_believes": [
        "Katarina truly knows where the 1790 brass seal is tucked and may still be debating whether to run"
      ],
      "hides": [
        "He remembers exactly who paid the price in Charleston forty years ago"
      ],
      "must_not_know": [
        "Which Savannah law firm holds Celeste's lien options"
      ],
      "nested_tom": [
        "Gabriel sees Celeste trying to trigger Katarina's oldest flight reflex"
      ]
    },
    "npc_helena": {
      "knows": [
        "Celeste holds legal leverage over her Bull Street studio lease and Marcel's Bay Street mortgage",
        "Celeste claims Katarina traded someone or something dark in Charleston forty years ago",
        "Katarina tied a mental knot inside a River Street hotel concierge that broke on an antique silver coin"
      ],
      "falsely_believes": [
        "The 'forty years ago' remark could refer to a family scandal or impossible longevity she has not yet pieced together"
      ],
      "hides": [
        "Deep alarm over losing her restoration studio and Marcel's shop by morning"
      ],
      "must_not_know": [
        "Marcel is actively listening behind the conservatory glass",
        "Where the real 1790 brass seal sits"
      ],
      "nested_tom": [
        "Helena is testing whether Katarina will lie smoothly again or give her one honest answer"
      ]
    },
    "npc_marcel": {
      "knows": [
        "Through the conservatory glass he just heard the silver-haired woman threaten his Bay Street mortgage and Helena's studio lease at dawn"
      ],
      "falsely_believes": [
        "This is an ultra-ruthless estate syndicate war rather than an immortal vendetta"
      ],
      "hides": [
        "Hand tightening around the brass conservatory latch"
      ],
      "must_not_know": [
        "Vampires exist",
        "His own Charleston receipt is compelled"
      ]
    },
    "npc_celeste": {
      "knows": [
        "Cleary's silver-coin dread exception gave away the Nassau forgery and Forsyth threshold loop",
        "Helena and Katarina are openly allied in the consecrated parlor alongside Gabriel",
        "Gabriel kept a century-old letter",
        "Marcel's Charleston receipt is sitting on the table"
      ],
      "falsely_believes": [
        "Katarina's survivalist past in Charleston will inevitably split Helena and Gabriel from her before midnight"
      ],
      "hides": [
        "The exact mortal law firm holding the Bull Street and Bay Street lien papers"
      ],
      "must_not_know": [
        "Where the genuine 1790 brass seal is actually hidden",
        "Marcel is standing just behind the frosted conservatory glass"
      ],
      "nested_tom": [
        "Celeste believes Helena doubts whether Katarina would sacrifice her at midnight"
      ]
    },
    "npc_raymond_cleary": {
      "knows": [
        "He confessed to Celeste in inexplicable dread after seeing the 1790 silver coin"
      ],
      "falsely_believes": [
        "He suffered a stress-induced panic attack over his mother's roof debt"
      ],
      "hides": [
        "A creeping urge to check the midnight dock wire again when his next 6-hour window approaches"
      ],
      "must_not_know": [
        "His confession just detonated on Katarina's rosewood table"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk": 1,
      "beat_range": "1-8",
      "in_world_span": "2026-11-06T23:10:00Z -> 2026-11-07T18:30:00Z",
      "summary": "Katarina ambushed Gabriel on the Forsyth balcony wearing Helena's stolen brooch; Marcel's proxy compulsion fired when Celeste visited the Bay Street cellar, then fractured when Helena asked about her brooch. Katarina's direct compulsion bounced off Helena's unwitting vervain-tisane immunity. After a 12-hour time-skip tightening Celeste's 48-hour harbor audit, Katarina planted a 6-hour intelligence loop on River Street Hotel concierge Raymond Cleary, which delivered on schedule before Celeste tripped its 1790 silver-coin exception. At dusk in the consecrated Forsyth parlor, Helena chose freely to stay, Gabriel revealed the unburned 1919 letter, and Celeste countered with a midnight seal ultimatum, dawn legal foreclosures on Helena and Marcel, and Katarina's Charleston secret."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 3,
      "timestamp": "2026-11-06T23:35:00Z",
      "scene_title": "Two Leashes and a Brass Bell",
      "player_input": "I unpin the sapphire brooch smoothly, drop it straight into my own velvet coat pocket instead of Gabriel's palm with a dry smile, and lead him briskly down into Marcel's Bay Street jazz cellar. Inside, before Gabriel can cut me off, I lock eyes with Marcel across the mahogany counter and plant a second conditional compulsion layered right on top of his old one: whenever anyone mentions the 1790 brass seal or River Street customs manifests in his presence, he will keep his sharp antique-dealer wit intact, lock his real brass ledger in the back safe, and hand them a forged Charleston shipping receipt instead, EXCEPT if Gabriel speaks Marcel's late sister's name 'Claire' or if Helena asks about her missing sapphire brooch, the forged script freezes in his throat. Then I ask Marcel sweetly who visited his counter twenty minutes ago.",
      "clean_script": "INT. MARCEL'S BAY STREET JAZZ & ANTIQUE CELLAR - NIGHT\n\nA Bill Evans record crackles low behind shelves of gilt frames and brass scales. Marcel's gaze holds dead level across the mahogany counter for two silent seconds, pupils dilating once before snapping back into crisp dealer charm.\n\nMARCEL\nTwenty minutes back? Silver hair pinned tight, cream cashmere coat worth more than my van, gloves she never took off. She asked for Katarina Petrova like she was checking a guest list at the DeSoto. I handed her Helena's Bull Street studio card, polite as Sunday, and she left that red wax button by my register.\nFunny thing, though. Soon as she turned up the stairs, my fingers went numb on the brass tray. Tell me you two are not dragging auction-house drama into my basement.\n\nGabriel steps sharply between the counter lamp and Katarina, voice dropped to a cold rasp.\n\nGABRIEL\nYou just stacked a second leash on top of the first one right in front of me, Katarina. Not even five minutes after pocketing Helena's brooch. You really cannot breathe in a room unless everybody in it is reciting lines you penciled in the margin.\n\nMARCEL\nHold on now, Gabriel. Nobody is reciting anything. If somebody from River Street starts sniffing around my consignment books or those Charleston customs papers, I know how to keep my real ledger locked in the back safe. That is just good business. Never spread estate receipts in front of strangers with clean gloves and no auction paddle.\n\nMarcel lifts his cracked phone off the register, squinting at a fresh banner.\n\nMARCEL\nSpeaking of which, you picked a loud minute to drop by. Helena texted five minutes ago. She is walking over right now with that 1890 mirror frame she spent two weeks re-gilding, and she wants to ask if her grandmother's sapphire brooch slid under my velvet pad last Tuesday.\n\nGABRIEL\nMarcel, lock the street door right now. Flip the alley sign off and tell her you closed early for the pipe leak.\n\nAbove the brick stairwell, the brass shop-bell chimes twice. Boots descend fast.\n\nHELENA (O.S.)\nMarcel? Please tell me the coffee is still warm and nobody followed me down Bay Street."
    },
    {
      "beat_id": 4,
      "timestamp": "2026-11-06T23:37:00Z",
      "scene_title": "The Dropped Caliper",
      "player_input": "I slip silently behind the heavy velvet curtain bordering the vinyl stacks, just out of Helena's line of sight with a clear angle through the brass lattice, letting Gabriel and Marcel handle her alone so I can observe whether Marcel's compulsion holds or fractures when Helena asks about her sapphire brooch.",
      "clean_script": "INT. MARCEL'S BAY STREET JAZZ & ANTIQUE CELLAR - NIGHT\n\nHelena hefts the wrapped 1890 mirror frame onto the mahogany counter, blinks once at Gabriel standing beside the lamp, and unscrews her steel thermos. Sharp herbal steam curls upward; Gabriel steps half a pace back.\n\nHELENA\nWell. Two studio visits in one week and now you are haunting Marcel's register after eleven, Gabriel. Either you are terribly lonely or my gilt work is worth twice what I invoiced. Want a cup? Family vervain blend, terrible for your taste buds, wonderful for November damp.\n\nGABRIEL\nPass. Tea and I have a longstanding disagreement. Did you say somebody followed you from Bull Street?\n\nHELENA\nNot followed, watched. Tall silver-haired woman in cream cashmere across the square, stood like a statue right out of an 1810 mourning miniature. Gave me the creeps enough to double-time it down Drayton. Marcel, honey, your hands are shaking over a paperweight. You all right?\n\nHelena leans gently across the counter, setting a steaming tin cup of vervain tisane beside the red wax disc.\n\nHELENA\nWait. Before I forget, Marcel, did I leave my grandmother's sapphire brooch on your velvet tray last Tuesday? My workbench is bare and it is the only piece of hers I have left.\n\nMarcel freezes mid-reach. His brass caliper slips from his fingers and rings sharply against the oak floor.\n\nMARCEL\nYour brooch? No, Helena, I... wait. I did not touch your bench, I swear on Claire's grave, it was just a harmless favor! Somebody who wore your exact smile came in last week and asked me to keep your studio card right by the register in case River Street came calling, and tonight that silver-haired woman walked in and I handed her your address like a damn fool!\n\nGABRIEL\nMarcel, sit down and breathe. You had a long night with the pipe leak.\n\nHelena does not touch Marcel's arm or panic. She sets her thermos cap down cleanly, eyes snapping from the red wax disc on the counter to Gabriel's stiff shoulders, then straight to the velvet vinyl curtain where brass rings sway a quarter inch.\n\nHELENA\nThat is a very nice try, Gabriel, except the draft from the stairs died two minutes ago and that curtain just moved against the air.\nWhoever has my smile and my grandmother's sapphire pin can stop hiding behind Marcel's Coltrane records and step into the light."
    },
    {
      "beat_id": 5,
      "timestamp": "2026-11-06T23:39:00Z",
      "scene_title": "The Wall Behind the Eyes",
      "player_input": "I part the velvet curtain cleanly and step into the yellow lamp glow face-to-face with Helena, offering a poised half-smile as a distant Prague cousin in town for the estate auction. Before Gabriel can interrupt, I lean across the mahogany counter, lock eyes directly with Helena, and push a silk-smooth compulsion straight into her gaze: forget Marcel's slip, hand me your Bull Street studio spare key, and walk quietly home to bed.",
      "clean_script": "INT. MARCEL'S BAY STREET JAZZ & ANTIQUE CELLAR - NIGHT\n\nThe turntable clicks steadily on the dead groove. Helena stares straight into her own identical face under the warm counter lamp. Not a muscle drops. As Katarina leans in and locks eyes, Helena blinks once, hard, wincing slightly at the bitter herbal tang flooding her tongue, then leans back an inch with terrifying calm.\n\nHELENA\nStop staring into my pupils like a parlor hypnotist, cousin. Whatever cheap cologne or eye trick you just tried only gave me a headache behind my brow.\nAnd you are not getting my Bull Street spare key. I do not care if you flew in from Prague with a trunk full of auction pedigrees and my grandmother's cheekbones.\n\nHelena's gaze drops surgically to the empty pin-prick lint ring on Katarina's dark wool lapel, then slides over to Gabriel.\n\nHELENA\nThere is blue velvet thread caught on your left lapel where a heavy clasp sat five minutes ago. That is my grandmother's brooch in your pocket, is it not?\nGabriel, you drank two cups of coffee in my studio this week and never once mentioned I had a twin who breaks into workbenches and puts Marcel in a trance. Who the hell are you people?\n\nMARCEL\nHelena, listen to me, I am looking at both of you under the same bulb and my skin is crawling. She came in here last Tuesday wearing a gray scarf and I swore up and down she was just a friendly cousin from Savannah. Why did I not ask for her last name?\n\nGabriel lifts the turntable needle off the vinyl, dropping the cellar into sudden, heavy quiet.\n\nGABRIEL\nBecause Katarina does not introduce herself, Helena. She borrows your room until the bill comes due.\nNow listen to me, both of you. The silver-haired woman who watched your Bull Street doorway twenty minutes ago is not an art buyer. Midnight is in twenty-one minutes, and when her clock turns, every boat and road out of Savannah starts closing. Helena, you cannot sleep on Bull Street tonight. Come back to my carriage house on Jones Street until morning, bring your thermos, and do not touch a single drink she pours.\n\nHELENA\nI am not hiding in anybody's guest room without answers, Gabriel. I will walk to Jones Street tonight so Marcel can lock his cellar in peace, but tomorrow before sundown I want my brooch back and the whole unvarnished truth from both of you."
    },
    {
      "beat_id": 6,
      "timestamp": "2026-11-07T11:45:00Z",
      "scene_title": "The Noon Ledger",
      "player_input": "Fast-forward twelve hours to Saturday, November 7, 11:45 AM, fifteen minutes before Celeste's 24-hour harbor checkpoint tightens across the Savannah slips. After leaving Gabriel to watch over Helena overnight, I corner River Street Hotel head concierge Raymond Cleary in the quiet mahogany alcove beside the front desk. Before Celeste descends for her noon briefing, I lock eyes with Raymond and plant a layered conditional proxy trigger: whenever Celeste asks him to flag outbound manifests for 'Katarina' or 'Petrova,' he keeps his proud concierge polish intact and hands her a real-looking customs ledger pointing to a forged midnight charter to Nassau; furthermore, every six hours until the harbor lockdown lifts, an unprompted professional itch compels him to slide a carbon copy of Celeste's latest dockside courier routes under the loose brass threshold plate of my Forsyth Square townhouse, EXCEPT if Celeste invokes the Old-World hospitality oath or hands him an eighteenth-century silver coin directly, his bureaucratic pride flips into cold dread and he cannot lie to her face. Then I step back beside the marble column to watch Celeste exit the elevator.",
      "clean_script": "INT. RIVER STREET HOTEL LOBBY - DAY (SATURDAY, 11:45 AM)\n\nPale river sun cuts across black-and-white marble. In the mahogany alcove beside the concierge desk, Raymond Cleary straightens his charcoal waistcoat, blinks once out of Katarina's gaze, and smooths a bound customs manifest with brisk managerial satisfaction.\n\nRAYMOND\nEverything is logged to the minute, ma'am. Private berthage, pilot sheets, the midnight Nassau charter under the old Petrova manifest. Discretion is what separates River Street from the tourist inns.\n\nThe brass elevator indicator sweeps to L and chimes softly. Celeste glides out in dark slate wool, ivory-handled parasol hooked over one wrist, stopping at Raymond's mahogany desk.\n\nCELESTE\nGood morning, Mr. Cleary. Fifteen minutes until the twenty-four-hour harbor seal takes effect across the commercial tugs as well as the private slips.\nTell me whether any vessel registered under Petrova cleared customs after midnight.\n\nRAYMOND\nOne private ketch filed a conditional midnight berth for Nassau, Madame Celeste. Here is the clean ledger copy, stamped by the clerk at dock four. I took the liberty of flagging any secondary courier dispatches myself.\n\nCeleste runs a gloved finger over the crisp ink. Her thumb brushes the silver clasp of her reticule, pausing a hair's breadth from opening it, before she smiles faintly and turns straight toward the marble column where Katarina stands.\n\nCELESTE\nThank you, Mr. Cleary. You may step into the back office for five minutes.\n\nRaymond bows briskly and retreats behind the frosted door. Celeste walks unhurriedly toward the marble pillar.\n\nCELESTE\nA Nassau ketch, Katarina? Really. In 1848 you at least forged a steam-packet bill with real ink smudges. Still, I admire your nerve standing ten feet from my desk at noon.\nI paid a polite visit to Bull Street before midnight, by the way. Lovely studio, delightful smell of crushed vervain behind the mail slot. I slipped my crimson card under the oak door so your mirror knows she has admirers.\n\nCeleste tilts her chin, voice dropping to formal satin.\n\nCELESTE\nTwenty-four hours remain until Sunday noon locks every bridge, barge, and tarmac out of Savannah. I am tired of chasing your proxies down cellar stairs. Invite me into your consecrated Forsyth Square parlor at six-thirty this evening. Under Old-World hospitality not a drop of blood will stain your floorboards, and you can decide whether you are trading me the real 1790 brass seal or leaving that sharp little restorer to answer for your face."
    },
    {
      "beat_id": 7,
      "timestamp": "2026-11-07T18:10:00Z",
      "scene_title": "Raking Light",
      "player_input": "Advance to 6:10 PM as dusk settles over Forsyth Square. I slip the fresh carbon-copy dock route sheet Raymond Cleary slid under the loose brass threshold plate into my hand, step into my candlelit consecrated parlor where Gabriel and Helena are already waiting, and lay the shipping carbon flat on the rosewood tea table between us. I pull Helena's sapphire brooch from my pocket, set it squarely on top of the manifest, and offer her a clean, uncompelled choice: take her grandmother's pin and walk out the back alley to Charleston right now with Gabriel before Celeste knocks in twenty minutes, or stay seated beside me in this consecrated room as my deliberate mirror.",
      "clean_script": "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - DUSK (SATURDAY, 6:10 PM)\n\nRain taps lightly on tall shuttered glass. Candles burn along the consecrated mantle. Katarina's carbon sheet sits crisp beside the rosewood tea tray, proof that Raymond Cleary's six-hour itch delivered right on schedule.\nHelena picks up her sapphire brooch slowly, rolling the cold gold clasp between two fingers.\n\nHELENA\nYou think giving me a clean exit makes you generous, do you not? Keep the dramatic speech. I restore cracked varnish for a living, Katarina. When somebody paints over rot instead of scraping it down, raking light shows every shortcut in five seconds. You have spent centuries building velvet traps so nobody can ever stand beside you without a tether, and it scares you half to death that my tea broke yours.\n\nShe pins the sapphire brooch firmly onto her own dark collar and lifts the silver teapot smelling strongly of vervain.\n\nHELENA\nI am not sneaking down a Savannah alley like stolen luggage while that silver-haired woman slides red wax under my door. I am sitting right here in this consecrated room on my own terms, pouring my own bitter tea. If she thinks we are interchangeable, let her find out at six-thirty that she misread both of us.\n\nThe back pantry door opens. Marcel steps in carrying Helena's consignment envelope, stopping dead as Gabriel speaks quietly beside the mantle.\n\nGABRIEL\nMarcel, thank you for bringing her check. Tell me quickly, before our guest knocks: did anyone ask about the 1790 brass seal or River Street manifests today?\n\nMarcel blinks once, shoulders squaring into smooth, eerie antique-dealer polish as he pulls a crisp folded paper from his coat and sets it beside the tea tray.\n\nMARCEL\nMy real brass ledger stays locked in the Bay Street safe, Gabriel, strictly good business. Here is the Charleston shipping receipt for anyone asking about customs. Now please, Helena, take your check and let me drive you up to Macon tonight. My head still feels split in two.\n\nGabriel reaches inside his wool coat, draws out a yellowed, unburned 1919 envelope folded soft at the corners, and sets it corner-out on the rosewood table right between Helena's teapot and Katarina's hand.\n\nGABRIEL\nOne hundred and seven years I kept that paper dry because I wanted to believe you were more than your escapes, Katarina.\nUse Helena as bait when that door opens and I break the parlor truce myself. Stand beside her without one trick up your sleeve, and I stand at your shoulder when Celeste walks in. Marcel, wait in the conservatory. Do not open the front latch until I say so.\n\nThree slow, measured knocks strike the consecrated oak front door."
    },
    {
      "beat_id": 8,
      "timestamp": "2026-11-07T18:30:00Z",
      "scene_title": "The 1790 Silver Coin",
      "player_input": "I stay calmly seated at the rosewood tea table instead of retreating behind a proxy, nod once for Gabriel to invite Celeste across the consecrated threshold under formal Old-World hospitality, and let Celeste walk into a candlelit parlor where Helena and I sit side by side in matching shadow with the sapphire brooch pinned openly on Helena's collar, Marcel's forged Charleston receipt beside the tray, and Helena's steaming vervain tea centered between us.",
      "clean_script": "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - NIGHT (SATURDAY, 6:30 PM)\n\nGabriel swings the oak door wide, stepping aside with formal precision.\n\nGABRIEL\nEnter freely under the hospitality of this consecrated house, Celeste. Neither steel nor tooth crosses this rug.\n\nCeleste steps across the brass sill, folds her damp parasol neatly, and pauses at the edge of the Persian rug. Her gaze moves cleanly from Katarina to Helena, lingering on the sapphire brooch pinned at Helena's throat, the steaming silver pot of vervain, and the yellowed corner of the 1919 letter beside Gabriel's cuff.\n\nCELESTE\nNow this is theater worthy of Savannah. Two identical portraits framed in candlelight, a pot of bitter meadow herb steaming like a moat, and Gabriel still keeping century-old stationery warm in his coat. No thank you, my dear, I will skip the vervain cup.\n\nShe glides to the rosewood table, notices Marcel's folded Charleston shipping receipt beside Raymond's blue carbon sheet, and pulls off one charcoal glove. Between two bare fingers she sets a tarnished 1790 Spanish silver coin squarely on top of Raymond's carbon copy.\n\nCELESTE\nPoor Mr. Cleary. He held your forged Nassau ledger with admirable dignity until I laid this 1790 real across his blotter an hour ago and asked whether he wished to test Old-World courtesy. His pride curdled into dread in three seconds flat. He told me all about your loose brass threshold plate, Katarina. Delightful little knot you tied behind his eyes, really. Shame about the release clause.\n\nGABRIEL\nSay your terms and get off my floorboards, Celeste. You have hospitality until the candles gutter, not a minute past.\n\nCELESTE\nSeventeen and a half hours remain until Sunday noon seals every bridge, barge, and runway out of Savannah. Inside this parlor I will not bruise a wrist. Outside it, my attorneys hold perfectly legal options on Miss Helena's Bull Street studio lease and Mr. Marcel's Bay Street cellar mortgage, ready to file at dawn.\nDeliver the genuine 1790 brass seal to this table before midnight, Katarina, and your harbor opens cleanly.\n\nCeleste turns her pale, surgical smile onto Helena, lowering her voice to silk.\n\nCELESTE\nUnless, of course, your charming mirror prefers to hear what Katarina traded in Charleston forty years ago to buy her last clean exit. Tell me honestly, Miss Helena: do you even know which one of you she plans to leave holding the bill at midnight?\n\nHelena's fingers tighten once around her warm porcelain teacup; her eyes swing straight to Katarina across the candlelight, clear and unblinking."
    }
  ]
}
```
