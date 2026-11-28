# Subagent Rollout Handoff Pack — Chunk 03

- **Scenario:** `savannah_katherine_double_life` — *Magnolia Vault: The Velvet Alibi*
- **Beat Window:** Beat `17` → Beat `24` (`8` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-08T06:48:00Z` (Sunday, Nov 08, 2026 — 06:48 AM UTC)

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
  "scenario_id": "savannah_katherine_double_life",
  "next_beat_id": 17,
  "current_clock_iso": "2026-11-08T06:48:00Z",
  "current_day_label": "Sunday, Nov 08, 2026 — 06:48 AM UTC",
  "active_triggers_preflight": [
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
      "intensity_driver": "42.8h_of_48h_council_tribunal_ship_docking_tybee_noon_both_names_listed"
    },
    {
      "trigger_id": "trg_marcel_silver_bell_alibi",
      "name": "Marcel's Silver-Bell Charleston Forgery",
      "status": "active",
      "targets": [
        "npc_marcel"
      ],
      "alert": "TIMER_TICKING (9.13h / 12.0h)",
      "condition": "Whenever anyone mentions the 1790 brass seal or River Street customs manifests in Marcel's presence, his sharp dealer intellect stays intact while he locks his brass ledger in the back safe and hands them a forged Charleston shipping receipt.",
      "exceptions": [
        "Freezes immediately if Gabriel speaks Marcel's late sister's name 'Claire'",
        "Freezes immediately if Helena asks about her missing sapphire brooch"
      ],
      "hard_invariants": [
        "Marcel keeps full antique-dealer wit and consciously believes he is protecting consignment privacy",
        "Collides with trg_marcel_proxy_switch if both River Street inquiries and Helena's brooch hit simultaneously"
      ],
      "intensity_driver": "fired_cleanly_at_bay_street_diverting_celestes_couriers"
    },
    {
      "trigger_id": "trg_pendelton_escrow_paradox",
      "name": "Pendelton's 72-Hour Historic Escrow Paradox",
      "status": "active",
      "targets": [
        "npc_arthur_pendelton"
      ],
      "alert": "TIMER_TICKING (0.0h / 12.0h)",
      "condition": "Whenever Celeste or her courier demands Arthur Pendelton file the Bull Street or Bay Street foreclosures at Sunday dawn, his sharp Georgia-bar pride insists a mandatory 72-hour Savannah historic-preservation title audit blocks filing, and he automatically emails a timestamped PDF of Celeste's offshore shell-company registry to Helena's studio address.",
      "exceptions": [
        "Flips immediately into brisk filing compliance if someone settles his daughter's Emory Law tuition bridge note directly in front of him",
        "Flips immediately if someone presents an authentic 1790 Savannah port deed bearing a verified brass seal"
      ],
      "hard_invariants": [
        "Arthur keeps full Southern-attorney intellect and consciously believes he is protecting his bar standing against sloppy offshore filings",
        "Does not erase Arthur's genuine paternal devotion to his daughter's Emory Law tuition"
      ],
      "intensity_driver": "1790_port_deed_exception_invoked_by_helena_voiding_foreclosures"
    },
    {
      "trigger_id": "trg_cleary_vesper_ledger_swap",
      "name": "Cleary's Vesper Envoy Misdirection",
      "status": "active",
      "targets": [
        "npc_raymond_cleary"
      ],
      "alert": "TIMER_TICKING (0.0h / 8.0h)",
      "condition": "Whenever Celeste requests midnight harbor clearance telemetry at River Street Hotel, Raymond keeps crisp concierge authority, presents a decoy Tybee Island launch sheet, and quietly routes Celeste's port-authority envoy directly to the consecrated Forsyth Square parlor bell.",
      "exceptions": [
        "Overrides immediately into locking the hotel ledger in the vault if Celeste speaks his mother's name 'Evelyn'",
        "Overrides immediately into locking the ledger if the Savannah cathedral bells finish striking midnight before he seals the envelope"
      ],
      "hard_invariants": [
        "Raymond retains full executive concierge pride and zero residual dread from the silver coin",
        "His genuine relief over his mother's secured roof repair stays intact"
      ],
      "intensity_driver": "fired_live_port_envoy_misrouted_to_forsyth_square_stalling_tybee_orders"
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
        "emotional": "raw_magnetic_resolve -> quiet_unshakeable_steadiness",
        "knowledge_gained": "1790_brass_seal_is_bound_to_a_savannah_sanctuary_deed_in_helenas_bloodline",
        "social_relational": "intimate_alliance_sealed_without_escape_hatch"
      }
    },
    "npc_helena": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "savannah_art_restoration_studio",
        "age": 26,
        "role": "mortal_lookalike_restorer",
        "emotional": "razor_alert -> sharp_triumph_tempered_by_watchfulness",
        "vervain_tea_habit": true,
        "knowledge_gained": "received_timestamped_pdf_of_celestes_geneva_shell_company_registry",
        "compulsion_status": "immune_via_vervain_tisane",
        "social_relational": "cautious_truce_with_gabriel_and_open_challenge_to_katarina"
      }
    },
    "npc_marcel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "forsyth_parlor",
        "age": 34,
        "role": "mortal_antique_dealer_compelled_proxy",
        "emotional": "raw_horrified_clarity -> guarded_self_possessed",
        "psychological_defense": "compulsion_collision_frozen_by_claire_exception",
        "social_relational": "refuses_trust_yet_allied_to_save_his_cellar_and_helena"
      }
    },
    "npc_celeste": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "river_street_hotel",
        "age": 420,
        "role": "ancient_hunter_envoy_antagonist",
        "emotional": "serene_victorious_amusement -> iced_furious_recalculation",
        "knowledge_gained": "helena_holds_1790_sanctuary_charter_and_cleary_misrouted_port_envoy"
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
        "emotional": "ragged_dignity_fraying -> steadied_grateful_composure",
        "psychological_defense": "dignity_restored_clean_vesper_swap_active",
        "knowledge_gained": "saw_katarina_and_helena_standing_together_in_bull_street_studio"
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
        "visibility": "read_aloud_by_helena_between_katarina_and_gabriel"
      }
    },
    "forsyth_parlor": {
      "entity_type": "location",
      "state": {
        "access_security": "consecrated_old_world_hospitality_truce_active"
      }
    },
    "npc_arthur_pendelton": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "dazed_compliant_relief -> awed_unyielding_integrity",
        "psychological_defense": "emory_exception_overrode_72h_audit_caution",
        "knowledge_gained": "bull_street_and_bay_street_are_protected_by_authentic_1790_sanctuary_patent"
      }
    },
    "oglethorpe_law_office": {
      "entity_type": "location",
      "state": {
        "atmosphere": "quiet_late_office -> coiled_legal_trap"
      }
    },
    "obj_1790_brass_seal": {
      "entity_type": "object",
      "state": {
        "spatial_location": "helena_bull_street_workbench",
        "physical_condition": "authentic_intact_with_1790_savannah_port_deed",
        "ownership_possession": "recovered_by_helena_under_raking_light"
      }
    },
    "forsyth_gallery": {
      "entity_type": "location",
      "state": {
        "atmosphere": "quiet_rainlit_candlelight -> charged_unshielded_intimacy"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_gabriel": {
      "knows": [
        "Dawn foreclosures are dead and Raymond's misdirection worked brilliantly",
        "An Old-World Council tribunal cutter anchors off Tybee Light in 5h 12m naming both Katarina and Helena"
      ],
      "falsely_believes": [
        "They will have to confront the tribunal directly at noon rather than slipping out"
      ],
      "hides": [
        "Fierce protective dread at seeing Helena's name dragged onto a Council iron warrant"
      ],
      "must_not_know": [
        "Who specifically chairs the tribunal aboard the Tybee cutter"
      ],
      "nested_tom": [
        "Gabriel knows Celeste just tried to recreate Katarina's oldest trap: flee alone or bleed together"
      ]
    },
    "npc_helena": {
      "knows": [
        "Her studio and Marcel's cellar are legally saved and consecrated",
        "Claiming the 1790 sanctuary patent put her own name on an Old-World Council iron warrant arriving at Tybee Light at noon"
      ],
      "falsely_believes": [
        "The Council tribunal might still recognize Savannah's legal sanctuary borders if challenged properly"
      ],
      "hides": [
        "Cold shock at learning her heroic move bound her directly into the immortal tribunal at noon"
      ],
      "must_not_know": [
        "How ruthless Old-World Council tribunal hearings are in practice"
      ],
      "nested_tom": [
        "Helena looks straight at Katarina knowing neither of them can walk away now"
      ]
    },
    "npc_marcel": {
      "knows": [
        "Dawn has broken and his Bay Street cellar is still quiet"
      ],
      "falsely_believes": [
        "Arthur Pendelton is still reviewing the papers"
      ],
      "hides": [
        "His coat is on, ready to sprint to Oglethorpe Square if Helena calls"
      ],
      "must_not_know": [
        "Both liens are dead and an Old-World tribunal ship docks off Tybee Light at noon"
      ]
    },
    "npc_celeste": {
      "knows": [
        "Helena holds the genuine 1790 brass seal and sanctuary patent voiding both dawn liens",
        "Raymond Cleary misrouted her port-authority envoy to Forsyth Square",
        "Claiming the 1790 patent openly legally binds Helena onto the Old-World Council's noon tribunal manifest"
      ],
      "falsely_believes": [
        "Katarina's old survival instinct will still tempt her to slip the Tybee cordon alone before noon"
      ],
      "hides": [
        "Genuine sting of being outplayed twice in three minutes by a mortal restorer and a hotel concierge"
      ],
      "must_not_know": [
        "What exact counter-moves Katarina, Gabriel, Helena, and Marcel will assemble in the next five hours"
      ],
      "nested_tom": [
        "Celeste knows Katarina will realize running now condemns Helena to the tribunal"
      ]
    },
    "npc_raymond_cleary": {
      "knows": [
        "His morning envoy misdirection went off without a hitch and his shift just ended"
      ],
      "falsely_believes": [
        "The crisis is winding down cleanly"
      ],
      "hides": [
        "He is already dialing his mother's cedar roofer from the River Street curb"
      ],
      "must_not_know": [
        "Celeste now knows he rerouted her envoy to Forsyth Square and may remember his mother's name 'Evelyn'"
      ]
    },
    "npc_arthur_pendelton": {
      "knows": [
        "An authentic 1790 Oglethorpe sanctuary patent completely voids Celeste's dawn foreclosures",
        "His daughter's Emory Law cashier's check still sits untouched on his blotter"
      ],
      "falsely_believes": [
        "The 'tribunal cutter off Tybee Light' is an eccentric maritime arbitration panel from Geneva"
      ],
      "hides": [
        "Quiet pride that he did not stamp away two historic Savannah properties"
      ],
      "must_not_know": [
        "Vampires or Old-World supernatural tribunals exist"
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
    },
    {
      "chunk": 2,
      "beat_range": "9-16",
      "in_world_span": "2026-11-07T18:32:00Z -> 2026-11-08T06:48:00Z",
      "summary": "Katarina confessed her 1986 Charleston staging honestly before Helena and Gabriel; Marcel burst out of the conservatory, colliding his two stacked compulsions until Gabriel spoke 'Claire' and Celeste named Oglethorpe attorney Arthur Pendelton for a 6:45 AM Sunday foreclosure. Katarina voluntarily expired Marcel's proxy compulsion and shared the unburned 1919 letter, earning Helena's revelation that the real 1790 brass seal sat hidden in her Bull Street studio. Katarina planted trg_pendelton_escrow_paradox on Pendelton, recovered the 1790 seal and Savannah sanctuary charter under Helena's raking lamp, paid for Raymond Cleary's mother's roof while swapping his dread loop for trg_cleary_vesper_ledger_swap, and crossed midnight with Gabriel in unguarded consenting intimacy. At Sunday dawn in Oglethorpe Square, Celeste tripped Pendelton's Emory tuition exception, only for Helena to void both liens with the 1790 sanctuary patent as Raymond misrouted Celeste's port envoy—prompting Celeste to unveil a crimson Old-World Council tribunal warrant arriving off Tybee Light at Sunday noon binding both Katarina and Helena."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 11,
      "timestamp": "2026-11-07T20:15:00Z",
      "scene_title": "The Seventy-Two-Hour Clause",
      "player_input": "Advance seventy minutes to 8:15 PM. Leaving Helena safely inside the consecrated Forsyth parlor with a charged phone and taking Gabriel to watch the wet square outside, I walk into Arthur Pendelton's quiet Oglethorpe Square law office under the pretense of reviewing the Bull Street historic title easement. Once his clerk steps out for coffee, I lock eyes squarely with Arthur across his mahogany blotter and plant a precision conditional compulsion that preserves his proud Georgia-bar intellect intact: whenever Celeste or her courier demands he stamp or file the Bull Street or Bay Street foreclosures at Sunday dawn, his procedural pride insists a mandatory seventy-two-hour Savannah historic-preservation title audit blocks filing, and he automatically forwards a timestamped PDF of Celeste's offshore shell-company registry to Helena's studio email, EXCEPT if someone settles his daughter's Emory Law tuition bridge note right in front of him or presents an authentic 1790 Savannah port deed bearing a verified brass seal, his caution flips into immediate compliance and he stamps the papers on the spot. Then I ask him calmly who retains his firm for the Bull Street option.",
      "clean_script": "INT. PENDELTON & ASSOCIATES LAW OFFICE, OGLETHORPE SQUARE - NIGHT (SATURDAY, 8:15 PM)\n\nA green banker's lamp casts warm brass light across stacked deed folders. Arthur Pendelton, fifty-four with silver spectacles and a sharp legal chin, blinks once out of Katarina's gaze, then adjusts his cuffs with brisk courtroom dignity.\n\nARTHUR\nForgive me, Miss, I nearly misplaced my train of thought there. Regarding the Bull Street and Bay Street option holders: strictly speaking, client retainer identity is privileged under Georgia bar rules. That said, the holding company is registered through a Geneva trust represented locally by Madame Celeste, and frankly their rush to file at six forty-five on a Sunday morning offends every bone in my practice.\n\nHe taps a thick cream folder bound with red ribbon, squinting across the desk.\n\nARTHUR\nBoth parcels sit inside the 1790 Oglethorpe historic overlay. I will not put my signature on a dawn foreclosure without a seventy-two-hour preservation title audit, no matter how generously Geneva wires retainers. In fact, if Madame Celeste presses me in the morning, transparency law practically requires notifying the current studio tenant of the offshore beneficial registry.\n\nHis desk phone chimes softly with a calendar alert. Arthur glances at a framed photograph of a young woman in graduation regalia beside his inkwell, his brisk tone cooling a half-step.\n\nARTHUR\nMind you, I am not a charity saint either. Emory Law does not wait on Savannah preservation boards when tuition bridge notes come due, and if somebody walked in here with a clean 1790 port deed or cleared my ledger honestly, I would have no legal excuse left to stall. Wait. Have we met before? You bear an uncanny likeness to the young woman who restores gilt frames over on Bull Street.\n\nOutside the rain-streaked ground-floor window, Gabriel's dark silhouette passes slowly beneath the gaslamp, tapping his silver pocket watch twice against the glass in a sharp warning rhythm.\n\nARTHUR\nMy clerk is pulling back up with the coffee, Miss, and I have a six-thirty Sunday courier arriving ahead of Madame Celeste's six forty-five appointment. Funny thing. Her clerk sounded remarkably confident when she booked the early slot ten minutes ago. Told me I would be smiling before seven o'clock."
    },
    {
      "beat_id": 12,
      "timestamp": "2026-11-07T21:40:00Z",
      "scene_title": "The Sanctuary Matrix and the Drenched Concierge",
      "player_input": "Advance eighty-five minutes to 9:40 PM. After collecting Helena from Forsyth Square, I accompany her and Gabriel into her darkened Bull Street restoration studio through the side alley door, keeping the street shutters drawn while Gabriel watches the front square. I stay back a respectful pace from Helena's workbench, letting her open the 1790 oak frame under her own raking lamp without touching her tools, and watch closely to see both what lies inside the backing and who just rattled the back alley latch.",
      "clean_script": "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - NIGHT (SATURDAY, 9:40 PM)\n\nA low hooded raking lamp slices across Helena's workbench, catching gold-leaf dust and the crimson card Celeste slipped through the mail slot. Helena eases two brass dowel pins free and lifts the oak backing off the 1790 frame.\n\nNestled inside velvet felt sits a heavy octagon of dark engraved brass beside a folded vellum port deed dated 1790.\n\nHELENA\nThere it is. Solid 1790 brass, zero casting seams, same crescent-and-anchor die as Celeste's wax. Wait a second. Hold the lamp still, Gabriel. Look at the bottom margin of the vellum deed stitched behind the felt. This is not an auction receipt or a smuggling debt. Look at the Latin notary line under my great-grandmother's maiden name.\n\nGabriel steps over from the shutter slat, squinting down into the yellow beam.\n\nGABRIEL\nSanctuary charter. Signed by the Savannah port magistrate and sealed in 1790 for both Bull Street and the Bay Street warehouse slips. Katarina, Celeste did not come here just to collect an old debt from you. If she destroys this seal before noon, she erases consecrated sanctuary status across half the historic district, including Helena's studio and Marcel's cellar.\n\nThree ragged knocks rattle the rain-swollen alley door. Gabriel slides smoothly beside the hinges and pulls the oak open an inch.\n\nRaymond Cleary stumbles across the brick sill, umbrella dripping onto the concrete, clutching a folded blue carbon sheet like it burns his fingers.\n\nRAYMOND\nForgive the intrusion, Miss, both of you, good Lord, there really are two of you. I tried to stay behind my concierge desk, I swear I did, after Madame Celeste showed me that silver coin and my knees nearly went out. Yet my boots walked me straight through Forsyth Square to your alley door with tonight's dispatch carbon!\n\nHe lays the damp carbon sheet on the edge of Helena's workbench, breathing steadily to keep his professional poise from cracking.\n\nRAYMOND\nTwo of Madame Celeste's couriers just knocked on Marcel's Bay Street door twenty minutes ago. He kept his nerve, handed them some Charleston shipping slip, and sent them packing, so they parked down by the wharf.\nMore importantly, Madame Celeste's banker courier just picked up a sealed cashier's check from the hotel safe for a six-thirty delivery at Oglethorpe Square. Whatever you put inside my head at noon, Miss Katarina, it is tearing me in two. Either take it out of me cleanly, or tell me what kind of war I am serving so I can at least keep my mother's roof standing by Monday."
    },
    {
      "beat_id": 13,
      "timestamp": "2026-11-07T23:02:00Z",
      "scene_title": "The Room Without a Fire Escape",
      "player_input": "Advance seventy-five minutes to 10:55 PM inside the consecrated Forsyth Square townhouse. First, in the front foyer, I count out four thousand dollars in crisp bills into Raymond Cleary's palm for his mother's Savannah roof repair, explicitly dissolve his painful six-hour carbon loop so the silver-coin dread drains out of his chest, and replace it with a clean, dignity-preserving conditional trigger: whenever Celeste demands midnight harbor clearance at River Street, his sharp concierge poise holds as he hands her a decoy Tybee launch sheet while quietly routing her port-authority envoy straight to the consecrated Forsyth parlor bell instead of the docks, EXCEPT if Celeste speaks his mother's name 'Evelyn' or the cathedral bells finish striking twelve before he seals the envelope, his protective instinct overrides the bluff and he locks the hotel ledger in the vault. Once Raymond leaves steadied and Helena heads downstairs to photograph the 1790 deed under raking light, I walk upstairs into the rain-lit gallery where Gabriel is setting the unburned 1919 letter on the writing desk, step smoothly inside his arm's reach, and ask him softly whether he still believes I only ever stay in a room while the fire escape stays open.",
      "clean_script": "INT. FORSYTH SQUARE TOWNHOUSE FOYER - NIGHT (SATURDAY, 10:55 PM)\n\nRaymond folds the crisp cash neatly into his waistcoat, rolling his shoulders once as the tight ridge between his brows smooths away completely.\n\nRAYMOND\nMy mother will have cedar shingles nailed down before Tuesday, and my head is clear as river glass. I will be back behind the mahogany desk before eleven, Miss Katarina. Should Madame Celeste's port envoy inquire about midnight clearances, a crisp Tybee launch chart and a courteous redirect to Forsyth Square are simply good Savannah service.\nGood evening to you both.\n\nThe front latch clicks shut. Helena lifts her canvas portfolio from the hall chair, casting one sharp, knowing glance up the mahogany stairwell before turning toward the bright kitchen.\n\nHELENA\nI am going to steep fresh vervain and photograph every Latin line of this 1790 sanctuary deed on the kitchen island. Do not start a duel upstairs before midnight.\n\nINT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SATURDAY, 11:02 PM)\n\nOne brass candle burns beside the rain-lashed tall window. Gabriel turns from the writing desk as Katarina steps close enough for her wool sleeve to brush his wrist. He does not step back.\n\nGABRIEL\nFour thousand cash for a concierge's roof, an expired leash on Marcel, and an honest answer about Charleston. Keep this up, Katarina, and you are going to ruin five centuries of perfectly good cynicism.\n\nHis hand lifts slowly, warm knuckles grazing the cool curve of her jawline before sliding into the dark hair at her nape, holding her gaze inches from his mouth.\n\nGABRIEL\nYou want the honest answer about the fire escape? Every time we ended up in a room like this, Paris, New Orleans, Charleston, you took the heat like stolen champagne and left before sunrise could ask you for a real name.\nIt was glorious, and it was hollow by noon. Tonight nobody in this house is compelled, Helena is downstairs guarding a 1790 charter, and Celeste locks the bridges in fifty-eight minutes.\n\nHe draws her flush against the wool of his vest, voice dropping to a low, rough murmur against her collarbone, thumb tracing the pulse below her ear.\n\nGABRIEL\nSo tell me before I kiss you, Katarina. Are you reaching for me tonight to numb the clock until dawn, or are you finally brave enough to stay in the room after the candle burns down?"
    },
    {
      "beat_id": 14,
      "timestamp": "2026-11-08T00:05:00Z",
      "scene_title": "Twelve Strokes After Candlelight",
      "player_input": "I lay my palm flat over his steady heartbeat without a single clever dodge, tell him quietly that the fire escape is bolted tonight and I am staying through sunrise on my own terms, and pull him down to kiss me as the candle burns low, letting the hour pass cleanly until midnight strikes across Forsyth Square.",
      "clean_script": "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SATURDAY, 11:03 PM)\n\nGabriel exhales once against her mouth, all century-old restraint giving way to slow, deliberate heat as his hand slides along her waist and draws her back toward the candlelit alcove.\n\nFADE OUT.\n\nFADE IN:\n\nINT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SUNDAY, 12:05 AM)\n\nThe single brass candle sits low in melted wax. Outside, the twelfth bronze stroke of the Savannah cathedral bell fades into river fog. Gabriel buttons his white collar beside the tall window, pausing to straighten the yellowed 1919 letter where it fell beside a discarded wool coat.\n\nGABRIEL\nTwelve strokes. The bridges just closed, Celeste did not get her brass seal, and you are still sitting on my window ledge instead of half a mile down Highway 17. Do not look smug, Katarina. I am still deciding whether staying was the bravest thing you have done since 1919 or the most dangerous.\n\nHe picks up her silk scarf from the chair back and drapes it lightly over her shoulder, lingering one quiet second before footsteps climb fast up the mahogany stairs.\n\nThree sharp knocks strike the landing door. Helena pushes it open a sensible six inches, holding up her glowing phone screen without stepping inside.\n\nHELENA\nGood, everybody is decent and nobody jumped out a window. Midnight just hit, and my phone lit up twice in ninety seconds. First text is from Marcel: Savannah port patrol just swung the Talmadge Bridge checkpoint barriers down and river launches stopped clearing the slips.\n\nShe steps one pace onto the landing rug, tilting the bright phone toward both of them.\n\nHELENA\nSecond message is from Arthur Pendelton's junior paralegal, who happens to take oil-painting night classes at my studio. She stayed late finishing deed packets and texted to warn me Madame Celeste booked six forty-five sharp tomorrow morning at Oglethorpe Square, right after a private banker drop at six-thirty. She says Pendelton looked gray around the gills when he saw the Geneva folder, yet still swore he was filing both liens if his morning courier cleared.\n\nGabriel's eyes cut cleanly from Helena's glowing phone to Katarina, dry focus returning over the quiet warmth still in his posture.\n\nGABRIEL\nSix hours and forty minutes until Oglethorpe Square opens its brass doors, and twelve hours until Celeste seals Savannah completely at Sunday noon. We have the real 1790 brass seal, we have the sanctuary charter, and we know Celeste's six-thirty banker is walking straight at Pendelton's weak spot. Sleep three hours or plan through the rain, Katarina, because at six forty-five we walk into that law office together."
    },
    {
      "beat_id": 15,
      "timestamp": "2026-11-08T06:45:00Z",
      "scene_title": "The Paid-In-Full Exception",
      "player_input": "Fast-forward six hours and forty minutes through the rainy night to Sunday, November 8, 6:45 AM, five hours and fifteen minutes before Celeste's 48-hour harbor audit seals Savannah completely at noon. Walking openly into Arthur Pendelton's Oglethorpe Square law office beside Gabriel and Helena, with the genuine 1790 brass seal and stitched sanctuary deed concealed inside Helena's canvas portfolio, I take a calm chair opposite Celeste as Arthur opens the red-ribboned foreclosure folders, letting my seventy-two-hour historic escrow paradox fire directly in Celeste's face while watching closely for how she plays her six-thirty cashier's check.",
      "clean_script": "INT. PENDELTON & ASSOCIATES LAW OFFICE, OGLETHORPE SQUARE - DAWN (SUNDAY, 6:45 AM)\n\nPale pewter dawn filters through wet live-oak leaves onto mahogany tables. Steam curls from untouched coffee cups. Celeste sits poised in charcoal cashmere across from Arthur Pendelton, who sets his brass foreclosure stamp upside down on the blotter and taps the red-ribboned Bull Street and Bay Street folders.\n\nARTHUR\nGood morning to all four of you. Madame Celeste, I appreciate Geneva's punctuality, and I certainly respect Miss Helena's right as tenant to attend. However, as an officer of the Georgia bar, I will not stamp Sunday dawn foreclosures inside the 1790 Oglethorpe historic overlay without a mandatory seventy-two-hour preservation title audit.\nMoreover, sunshine compliance dictates sharing the beneficial holding registry with the affected parties. I just pressed send to Miss Helena's studio email.\n\nHelena's phone chimes softly inside her coat pocket. She checks the banner once, lifting a cool glance toward Celeste.\n\nHELENA\nThree Cayman shells, two Geneva trusts, and a Savannah port broker listed as nominee. Thank you, Mr. Pendelton. My backup folder appreciates the transparency.\n\nCeleste does not raise her voice. She glances once at Katarina with dry, surgical applause.\n\nCELESTE\nOh, exquisite stitchwork, Katarina. Georgia bar pride braided straight into an automated disclosure leak. Far cleaner than your messy work on that Bay Street dealer. Pity you left the seam showing where a father's heart beats.\n\nFrom her leather folio, Celeste slides a crisp cream cashier's check across the blotter straight beside the framed Emory graduation photograph, payable in full to Emory University Bursar.\n\nCELESTE\nYour six-thirty courier left that at reception fifteen minutes ago, Mr. Pendelton, stamped paid in full on your daughter's Emory Law tuition bridge note. No strings, no audit left to fear, and five hours fifteen minutes until Savannah's harbor closes permanently. Now pick up your brass stamp and sign the Bull Street and Bay Street liens.\n\nArthur stares down at the paid-in-full Emory bursar receipt. Every ounce of procedural caution vanishes from his face; his right hand flips the heavy brass foreclosure stamp upright and hovers two inches above Helena's Bull Street deed.\n\nGABRIEL\nDo not let that stamp touch paper, Katarina. If you have a card left under Helena's arm, lay it down right now."
    },
    {
      "beat_id": 16,
      "timestamp": "2026-11-08T06:48:00Z",
      "scene_title": "The Sanctuary Patent and the Noon Manifest",
      "player_input": "Instead of lunging for Arthur's wrist or reaching for another mind-trick, I stay calmly seated, nod once to Helena with complete trust, and let her step forward on her own terms to lay the genuine 1790 brass seal and stitched Savannah sanctuary charter directly beneath Arthur's descending stamp, triggering the second legal clause while holding Celeste's eyes across the mahogany blotter as Raymond's dawn envoy misdirection lands.",
      "clean_script": "INT. PENDELTON & ASSOCIATES LAW OFFICE, OGLETHORPE SQUARE - DAWN (SUNDAY, 6:48 AM)\n\nHelena steps briskly to the mahogany desk and slides the unwrapped 1790 brass octagon and yellowed vellum port deed squarely onto the blotter right beneath Arthur's hovering wrist. Heavy brass rings softly against oak.\n\nHELENA\nStop right there, Mr. Pendelton. Before you stamp a Geneva shell lien onto my studio, look at an original 1790 Savannah port deed bearing a verified sanctuary brass seal, notarized in my great-grandmother's maiden line. Both Bull Street and Marcel's Bay Street cellar sit under perpetual historic sanctuary covenant, and Marcel already has high-resolution backups of this deed plus your Geneva shell PDF ready for the Georgia Attorney General.\n\nArthur halts a quarter inch above the ink. He lowers his spectacles, examining the crisp 1790 crest and notary ribbon with stunned reverence before setting the foreclosure stamp firmly back in its brass tray.\n\nARTHUR\nGood Lord. That is an unbroken 1790 Oglethorpe sanctuary patent, and the brass die matches the Chatham County archive watermark down to the anchor fluke.\nMadame Celeste, you may keep your cashier's check or leave it as a charitable gift to Emory, because no judge in Georgia will touch a foreclosure on this patent. Both liens are dead.\n\nFor the first time in four hundred and twenty years, the glacial mask across Celeste's cheekbones cracks a millimeter. Her silver-chased phone buzzes sharply against the mahogany desk. She glances down at the screen once, color draining coldly beneath her poised chin.\n\nCELESTE\nMy port-authority envoy is standing on your empty Forsyth Square porch instead of Tybee Island, courtesy of Mr. Cleary's renewed manners. And your mortal mirror just claimed an Old-World sanctuary patent under her own bloodline, making Bull Street and Bay Street untouchable by my hand. Bravo, Katarina. You actually trusted someone else to carry the knife.\n\nGabriel steps cleanly beside Helena's chair, hand hovering near the 1790 brass seal so Celeste cannot touch it.\n\nGABRIEL\nYour liens are dead, your envoy is chasing ghosts in Forsyth Park, and Helena's studio is consecrated ground. Pack your parasol and get off Savannah's riverfront, Celeste.\n\nCeleste rises slowly, drawing a heavy crimson-sealed parchment warrant from inside her charcoal coat and laying it flat beside the untouched coffee cups.\n\nCELESTE\nYou forgot one detail about claiming a 1790 sanctuary patent openly, Miss Helena. Five hours and twelve minutes remain until Sunday noon. I am not the only envoy in Georgia anymore. The Old-World Council's iron-warrant tribunal cutter anchors off Tybee Light at twelve sharp, and the second your mortal palm laid claim to that brass seal, the charter bound your name straight onto their noon manifest beside Katarina Petrova's.\nEnjoy your consecrated floorboards until noon, darlings. Let us see how far velvet and free will carry both of you when the tribunal steps ashore."
    }
  ]
}
```
