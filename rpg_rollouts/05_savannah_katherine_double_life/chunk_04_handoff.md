# Subagent Rollout Handoff Pack — Chunk 04

- **Scenario:** `savannah_katherine_double_life` — *Magnolia Vault: The Velvet Alibi*
- **Beat Window:** Beat `29` → Beat `40` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-08T22:28:00Z` (Sunday, Nov 08, 2026 — 10:28 PM UTC)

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
  "scenario_id": "savannah_katherine_double_life",
  "next_beat_id": 29,
  "current_clock_iso": "2026-11-08T22:28:00Z",
  "current_day_label": "Sunday, Nov 08, 2026 — 10:28 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_gallagher_sanctuary_audit_gambit",
      "name": "Gallagher's 1790 Maternal Indemnity Counter-Audit",
      "status": "active",
      "targets": [
        "npc_owen_gallagher"
      ],
      "alert": "TIMER_TICKING (0.0h / 24.0h)",
      "condition": "Whenever Magistrate Beatrice Moreau invokes the 1790 crimson iron warrant to strip sanctuary jurisdiction or arrest a bloodline petitioner at Tybee Light, Council Registrar Owen Gallagher's sharp archivist intellect stays intact as he automatically cross-cites the 1790 Savannah Maternal Indemnity Clause and reads aloud Arthur Pendelton's timestamped Geneva shell-foreclosure fraud dossier, legally suspending the iron warrant into a mandatory 24-hour Council counter-audit against Celeste's envoy misconduct.",
      "exceptions": [
        "Overrides immediately into sealing the warrant against Katarina and Helena if Celeste directly recites the 1712 Prague Blood-Debt Decree in Latin",
        "Overrides immediately into sealing the warrant if Helena voluntarily lays the 1790 brass seal across the dock's chalk boundary"
      ],
      "hard_invariants": [
        "Owen retains full incorruptible Edinburgh archivist intellect and consciously believes he is defending Council charter integrity against rogue envoy fraud",
        "Does not erase Owen's genuine admiration for Helena's authentic conservation photography"
      ],
      "intensity_driver": "held_firm_against_viktor_novak_preserving_vault_backup_and_warning_celeste"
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
        "emotional": "taut_recognition_and_resolve -> deeply_unguarded_sensual_devotion",
        "knowledge_gained": "charleston_buyer_supplied_celestes_token_and_left_prague_1712_card_bearing_vn_crest",
        "social_relational": "century_armor_fully_dissolved_in_mutual_presence"
      }
    },
    "npc_helena": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "savannah_art_restoration_studio",
        "age": 26,
        "role": "mortal_lookalike_restorer",
        "emotional": "sharp_startled_vigilance -> cold_galvanized_alarm",
        "vervain_tea_habit": true,
        "knowledge_gained": "raymond_and_marcel_are_trapped_inside_bull_street_studio_with_viktor_novak_outside_holding_1790_key",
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
        "emotional": "vast_guarded_relief -> crisp_uncompelled_sovereignty",
        "psychological_defense": "all_compulsions_expired_plus_drinking_helena_vervain",
        "social_relational": "refuses_trust_yet_allied_to_save_his_cellar_and_helena"
      }
    },
    "npc_celeste": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "river_street_hotel",
        "age": 420,
        "role": "ancient_hunter_envoy_antagonist",
        "emotional": "stripped_urgent_survival_poise -> cold_pragmatic_alliance_offer",
        "knowledge_gained": "viktor_novak_holds_secret_council_order_to_seize_1790_charter_and_liquidate_both_women",
        "social_relational": "offered_14_hour_truce_and_permanent_prague_1712_waiver_to_destroy_novak"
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
        "emotional": "steadied_grateful_composure -> raw_proud_fury_and_clarity",
        "psychological_defense": "compulsion_expired_plus_vervain_immunity_active",
        "knowledge_gained": "celeste_threatened_evelyn_and_vervain_protects_his_mind"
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
        "access_security": "consecrated_old_world_hospitality_truce_active",
        "atmosphere": "consecrated_hospitality_truce -> high_wire_four_way_war_council"
      }
    },
    "npc_arthur_pendelton": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "awed_unyielding_integrity -> brisk_unburdened_satisfaction",
        "psychological_defense": "compulsion_expired_clean_legal_pride_intact",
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
        "atmosphere": "charged_unshielded_intimacy -> candlelit_sensual_stillness"
      }
    },
    "obj_council_iron_warrant": {
      "entity_type": "object",
      "state": {
        "spatial_location": "oglethorpe_law_office_blotter",
        "physical_condition": "unsealed_crimson_parchment_naming_katarina_and_helena",
        "ownership_possession": "inspected_by_katarina_gabriel_and_helena"
      }
    },
    "npc_harlan_odom": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "nostalgic_compliant_respect -> brisk_clear_headed_relief",
        "psychological_defense": "compulsion_expired_clean_maritime_dignity_intact",
        "knowledge_gained": "visitor_inquired_about_la_couronne_early_passengers"
      }
    },
    "npc_owen_gallagher": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "crisp_incorruptible_authority -> grim_bound_procedural_duty",
        "psychological_defense": "prague_1712_latin_exception_overrode_maternal_indemnity_freeze",
        "knowledge_gained": "received_helenas_1790_macro_prints_and_pendeltons_geneva_shell_fraud_dossier"
      }
    },
    "tybee_lazaretto_dock": {
      "entity_type": "location",
      "state": {
        "atmosphere": "salt_marsh_mist -> tense_consecrated_tribunal_ground"
      }
    },
    "npc_beatrice_moreau": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "stark_impartial_severity -> impressed_judicial_command",
        "knowledge_gained": "katarina_rejected_gabriels_suicide_bond_and_invoked_dual_docket_parity_binding_celeste"
      }
    },
    "obj_council_inquest_writ": {
      "entity_type": "object",
      "state": {
        "spatial_location": "owen_gallagher_archive_folio",
        "physical_condition": "signed_dual_docket_24h_parole_ending_monday_1218pm",
        "ownership_possession": "held_by_registrar_owen_gallagher_at_river_street_hotel"
      }
    },
    "obj_prague_calling_card": {
      "entity_type": "object",
      "state": {
        "spatial_location": "forsyth_gallery_desk",
        "physical_condition": "unsealed_signed_viktor_novak_missing_half_1712_ledger",
        "ownership_possession": "read_by_katarina_and_gabriel"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_gabriel": {
      "knows": [
        "Owen Gallagher's vault backup survived Novak's hotel raid cleanly",
        "Viktor Novak is tapping a 1790 brass key against Bull Street studio glass while Marcel and Raymond sit trapped inside",
        "Celeste is offering a real 14-hour truce because Novak holds a purge order targeting both immortals"
      ],
      "falsely_believes": [
        "A co-signer's key still cannot bypass consecrated sanctuary unless someone opens the latch or invites Novak across"
      ],
      "hides": [
        "Cold tactical calculus weighing whether having Celeste's 420-year-old strength on Bull Street tonight outweighs the poison of trusting her"
      ],
      "must_not_know": [
        "What secret clause Viktor Novak carries on the missing half of the 1712 Prague ledger"
      ],
      "nested_tom": [
        "Gabriel knows Katarina has outplayed every rival in Savannah by turning their own rigid pride into her weapon"
      ]
    },
    "npc_helena": {
      "knows": [
        "Marcel and Raymond Cleary are trapped inside her Bull Street studio right now with the 1790 brass seal",
        "Viktor Novak is standing outside her glass door holding a 1790 founder's brass key and was Marcel's 9:15 AM Charleston buyer",
        "Celeste just offered a 14-hour truce and permanent 1712 Prague waiver to stop Novak together"
      ],
      "falsely_believes": [
        "Novak might be able to force the studio lock within minutes unless they sprint over immediately"
      ],
      "hides": [
        "Fierce fear for Marcel and Raymond tempered by iron determination to save them both"
      ],
      "must_not_know": [
        "Whether Viktor Novak already knows Raymond and Marcel are both drinking vervain and therefore immune to his compulsion"
      ],
      "nested_tom": [
        "Helena looks straight at Katarina knowing every second spent arguing with Celeste costs Marcel and Raymond precious air"
      ]
    },
    "npc_marcel": {
      "knows": [
        "His 9:15 AM Charleston buyer is outside Helena's Bull Street studio door holding a 1790 brass key",
        "Raymond just texted Helena the blurred gaslamp photo and both men have vervain in their systems"
      ],
      "falsely_believes": [
        "The deadbolt and sanctuary threshold will hold cleanly if they simply refuse to open the door"
      ],
      "hides": [
        "Gripping a heavy walnut framing mallet behind the worktable just in case"
      ],
      "must_not_know": [
        "Celeste is sitting inside Katarina's Forsyth Square parlor right now offering a 14-hour truce"
      ]
    },
    "npc_celeste": {
      "knows": [
        "Owen Gallagher locked the original Pendelton Geneva fraud PDF inside River Street Hotel's vault under Beatrice's seal before Novak tore the working copy",
        "Viktor Novak co-signed Savannah's 1790 charter under initials 'V.N.' and is standing outside Helena's Bull Street studio right now with Raymond and Marcel trapped inside",
        "She just offered Katarina a formal 14-hour truce and permanent withdrawal of the 1712 Prague blood-debt claim"
      ],
      "falsely_believes": [
        "Katarina will still hesitate out of four centuries of mutual hatred before accepting her truce"
      ],
      "hides": [
        "Genuine, unfeigned determination to honor the 14-hour truce because Viktor Novak truly intends to execute her too"
      ],
      "must_not_know": [
        "Exactly where inside Bull Street studio Helena concealed the 1790 brass octagon"
      ],
      "nested_tom": [
        "Celeste knows Katarina sees the exact survival geometry on the mahogany table"
      ]
    },
    "npc_raymond_cleary": {
      "knows": [
        "His photo went through to Helena's phone",
        "The polite silver-coated stranger outside the glass has not moved an inch in the rain"
      ],
      "falsely_believes": [
        "He and Marcel just have to sit tight five minutes until Helena sends help or police"
      ],
      "hides": [
        "Quiet astonishment that he somehow walked right back into the storm after swearing off it at dawn"
      ],
      "must_not_know": [
        "The man outside the glass is a 450-year-old Prague inquisitor carrying a liquidation order"
      ]
    },
    "npc_arthur_pendelton": {
      "knows": [
        "Both Bull Street and Bay Street liens are stamped VOID under the 1790 sanctuary patent",
        "He is endorsing Celeste's Emory cashier's check straight back to Geneva on Monday"
      ],
      "falsely_believes": [
        "Celeste's Bay Street stop is sleazy corporate witness intimidation ahead of a Geneva maritime arbitration"
      ],
      "hides": [
        "Warm quiet pride that he stood up to offshore money without flinching"
      ],
      "must_not_know": [
        "Vampires, compulsion, or supernatural tribunals exist"
      ]
    },
    "npc_harlan_odom": {
      "knows": [
        "La Couronne docked cleanly, the fancy European ladies settled their maritime dispute for tomorrow, and his pilotage fee is signed"
      ],
      "falsely_believes": [
        "He simply handled a testy Swiss maritime arbitration well"
      ],
      "hides": [
        "Relief to get off the cold dock and grab hot Brunswick stew"
      ],
      "must_not_know": [
        "Vampires or supernatural tribunals exist"
      ]
    },
    "npc_owen_gallagher": {
      "knows": [
        "The certified original dual-docket writ and Pendelton's Geneva fraud PDF are locked tight in River Street's executive vault",
        "He slipped the torn index margin warning about Novak's Bull Street key to Celeste before locking his suite"
      ],
      "falsely_believes": [
        "He should wait until morning to report Novak's violent intrusion formally to Magistrate Moreau"
      ],
      "hides": [
        "Pounding pulse settling slowly over neat Scotch as he wedges a chair under his suite knob"
      ],
      "must_not_know": [
        "Vampires are fighting a midnight war three blocks away on Bull Street"
      ]
    },
    "npc_beatrice_moreau": {
      "knows": [
        "Helena is formally recorded as lawful mortal Custodian of the 1790 Savannah Sanctuary Patent",
        "Both Katarina and Celeste are bound by 24-hour Savannah parole until Monday at 12:18 PM",
        "A fourth eyewitness from Prague 1712 arrives tonight from Charleston carrying the missing half of the blood-debt ledger"
      ],
      "falsely_believes": [
        "The Prague 1712 witness is coming solely to present honest historical testimony at Monday's inquest"
      ],
      "hides": [
        "Genuine respect for Katarina pulling Gabriel back off the blood-surety line"
      ],
      "must_not_know": [
        "Viktor Novak carries a secret hardline faction order to liquidate both Katarina and Celeste and seize the 1790 charter"
      ],
      "nested_tom": [
        "Beatrice sees Celeste is rattled for the first time in a century"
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
    },
    {
      "chunk": 3,
      "beat_range": "17-28",
      "in_world_span": "2026-11-08T06:54:00Z -> 2026-11-08T22:28:00Z",
      "summary": "Katarina freed Arthur Pendelton after he voided both liens, then rescued Raymond Cleary on Bay Street when Celeste tripped his Evelyn exception; Helena froze Marcel's script via her brooch cue and shielded Raymond on vervain as Katarina dissolved his Vesper swap. Katarina planted trg_odom_tybee_bar_quarantine on pilot Harlan Odom and trg_gallagher_sanctuary_audit_gambit on registrar Owen Gallagher with Arthur's Geneva fraud dossier. At Sunday noon off Tybee Light, Celeste bypassed Odom using a 1954 guild token and tripped Owen's 1712 Prague Latin exception, yet Katarina won a 24-hour dual-docket inquest clearing Helena as Custodian while expiring Celeste's 48-hour clock and Odom's trigger. That night Katarina freed Marcel, uncovered Prague Inquisitor Viktor Novak's UV co-signature, shared unguarded intimacy with Gabriel, and received drenched Celeste offering a truce as Novak cornered Marcel and Raymond outside Bull Street."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 23,
      "timestamp": "2026-11-08T12:08:00Z",
      "scene_title": "The 1712 Prague Decree",
      "player_input": "Knowing any physical move across the chalk line hands Beatrice Moreau an immediate excuse to void sanctuary, I hold my composure razor-still beside Helena, pressing Gabriel's unburned 1919 Savannah correspondence and Helena's ultraviolet watermark notes into the open docket record to lock Celeste's commercial fraud permanently into the minutes, while watching Owen Gallagher like a hawk as Celeste speaks the 1712 Prague Latin decree.",
      "clean_script": "EXT. HISTORIC 1790 LAZARETTO QUARANTINE DOCK, TYBEE LIGHT - DAY (SUNDAY, 12:08 PM)\n\nLa Couronne's dark iron bow glides within eighty yards of the deep-water pier, black-coated Council marshals lining her forward rail. Celeste snaps the antique vellum taut in the wind, fixing Owen Gallagher's spectacles with merciless cadence.\n\nCELESTE\nRecord this verbatim, Registrar Gallagher: Debitum sanguinis Pragensis, anno millesimo septingentesimo duodecimo. Sovereign Blood-Debt Decree of Prague, 1712, issued against Katarina Petrova for breaking the Council seal ledger. Under sovereign priority, Prague 1712 supersedes Savannah's 1790 commercial indemnity for the fugitive named.\n\nOwen's upright Scottish posture snaps straight. Every trace of smug satisfaction vanishes from his face as strict archival duty overrides his indignation, his right hand closing solidly around the heavy iron warrant stamp.\n\nOWEN\nDamnation. She quoted the sovereign Prague clause word for word. Magistrate Moreau, I am bound by charter hierarchy: Prague 1712 overrides commercial indemnity for Katarina Petrova personally, even though Madame Celeste's Geneva shell fraud still stands on the record. Unless the bloodline custodian surrenders the 1790 brass seal across the chalk line as bond, I must stamp Katarina's arrest warrant immediately.\n\nLa Couronne's horn blasts low across the water. Beatrice Moreau rests one gloved palm lightly atop Owen's hovering wrist, holding his stamp half an inch above the red wax while addressing Helena and Katarina with chilling fairness.\n\nBEATRICE\nYou hear the registrar, Katarina. Two minutes until my marshals tie off at the deep pier. Either Miss Helena lays her 1790 brass seal across that chalk line to ransom your arrest, surrendering sanctuary over Bull Street and Bay Street forever, or you board La Couronne in iron.\n\nHelena's fingers clamp white-hot around her canvas tote strap, stepping half an inch forward before Gabriel smoothly cuts straight in front of both women and plants his boot right on the whitewashed chalk border, holding the yellowed 1919 letter open against the sea wind.\n\nGABRIEL\nNeither, Beatrice. You know Article Nine of Old-World hospitality surety. A free resident immortal of Savannah with an unbroken hundred-year ledger may post personal blood-surety for a twenty-four-hour local evidentiary inquest.\nHelena keeps her 1790 brass seal untouched, Katarina stays inside Savannah's historic squares under my bond until Monday noon, and if she runs, you take my neck on your gangway instead.\n\nHelena stares up at Gabriel's unyielding profile, shock cutting cleanly through the sea mist.\n\nHELENA\nGabriel, no, she did not ask you to sign your own death warrant! Katarina, stop him right now, you still have Celeste's Cayman shell fraud sitting right on Beatrice's lectern!"
    },
    {
      "beat_id": 24,
      "timestamp": "2026-11-08T12:18:00Z",
      "scene_title": "The Twenty-Four-Hour Writ",
      "player_input": "Stepping gently beside Gabriel to slide my hand over his sleeve and pull him back behind the chalk line without letting him sign his neck away, I address Magistrate Beatrice Moreau cleanly on Old-World dual-docket procedure: because both Prague 1712 and Arthur Pendelton's notarized Geneva shell-foreclosure fraud now stand simultaneously on the permanent Council minutes, statute compels a twenty-four-hour Consecrated Savannah Inquest binding BOTH Katarina Petrova AND Madame Celeste under strict iron parole until Monday noon, stripping Celeste's harbor lockdown authority immediately while recognizing Helena as free mortal Custodian of the 1790 brass seal. The instant Beatrice rules, I catch Captain Harlan Odom's eye down the pier and voluntarily dissolve his Tybee quarantine trigger so his mind stays cleanly his own.",
      "clean_script": "EXT. HISTORIC 1790 LAZARETTO QUARANTINE DOCK, TYBEE LIGHT - DAY (SUNDAY, 12:18 PM)\n\nMooring lines creak tight along the deep pier as twelve black-coated marshals halt at the gangway rail awaiting Magistrate Moreau's hand signal. Beatrice raises two gloved fingers, freezing the marshals in place, a razor-thin smile curving across her cool mouth.\n\nBEATRICE\nYou pulled Gabriel off the blood-surety yourself, Katarina, and cited Article Twelve dual-docket parity without flinching. Four centuries, and you finally learned to win a room without spending someone else's throat.\nSo ordered. Registrar Gallagher, strike Miss Helena's name from the crimson warrant permanently and record her as lawful mortal Custodian of Savannah's 1790 Sanctuary Patent. Bull Street and Bay Street remain inviolate.\n\nOwen exhales loudly through his nose, swapping the arrest stamp briskly for a twin-column Council parole seal as Celeste steps forward half a pace, ice cracking sharply in her voice.\n\nCELESTE\nMagistrate, you are placing a senior Council envoy under equal parole beside a 1712 fugitive? My harbor audit was authorized out of Geneva!\n\nBEATRICE\nYour Cayman shell foreclosures were not, Celeste. Your forty-eight-hour harbor lockdown is terminated immediately. Both you and Katarina Petrova are bound by iron Council parole inside Savannah's historic squares until tomorrow, Monday at twelve eighteen sharp, when Registrar Gallagher convenes the formal dual-docket inquest at River Street.\nBefore you celebrate too warmly, Katarina, let me offer one final disclosure for fairness. You will not be answering Madame Celeste alone tomorrow at noon. A fourth eyewitness from Prague 1712 arrives on tonight's evening train from Charleston carrying the missing half of the original blood-debt ledger.\n\nCold silence settles beside Helena's shoulder. Gabriel's hand drops gently against Katarina's wrist behind the chalk line as Beatrice sweeps toward the wooden launch, Owen hurrying behind her with his twin-column docket held snug against his tweed chest.\n\nDown the pier steps, Captain Harlan Odom blinks once out of Katarina's parting gaze, rolling his stiff shoulder with brisk, unburdened sea-dog clarity as he pockets his pilot slip.\n\nGABRIEL\nHelena is free, Bull Street and Bay Street are permanent sanctuary, and Celeste is under Council parole until Monday noon. You did not spend my neck, you did not trade Helena's seal, and you freed the harbor pilot clean.\nNow let us drive straight back to Bay Street before dusk, because somebody in Charleston sent Celeste that 1954 Bar Pilots token this morning, and a witness from Prague 1712 is already riding the south track."
    },
    {
      "beat_id": 25,
      "timestamp": "2026-11-08T19:45:00Z",
      "scene_title": "The Unbroken Wax and the Ultraviolet Line",
      "player_input": "Fast-forward seven hours and twenty-seven minutes to Sunday night, 7:45 PM, sixteen hours and thirty-three minutes before Monday's Council Inquest. After Helena locks the 1790 brass seal inside her consecrated Bull Street studio and verifies Raymond's mother settled safely in Pooler, I walk into Marcel's rain-quiet Bay Street cellar beside Gabriel and Helena without velvet excuses. Meeting Marcel's guarded gaze squarely across his oak antique counter, I explicitly dissolve his remaining Charleston forgery trigger so his mind belongs wholly to himself at last, then ask him flatly who purchased that 1954 Bar Pilots brass token from his public ledger at nine-fifteen this morning.",
      "clean_script": "INT. MARCEL'S BAY STREET ANTIQUE CELLAR - NIGHT (SUNDAY, 7:45 PM)\n\nEvening rain ticks softly against the high street transom. Marcel blinks once out of Katarina's calm gaze across the scarred oak counter, rolling his neck slowly as the last invisible string snaps clean out of his posture.\n\nMARCEL\nRiver Street customs manifests. The 1790 brass seal. Look at that, not a single fake Charleston receipt trying to crawl out of my throat. Helena, pour me two inches more of that chilled vervain. Tastes like boiled lawn clippings, and I am drinking every drop.\nDo not offer me a handshake, Katarina. Unlocking a cage you hammered shut yourself does not buy you forgiveness. It buys you a working truce until Tuesday.\n\nMarcel wipes his mouth neatly, pulls a thick calfskin sales ledger onto the oak counter, and slides a heavy cream envelope sealed in dark crimson wax straight across the wood toward Gabriel.\n\nMARCEL\nNow here is your real trouble. Madame Celeste did not buy that 1954 Savannah Bar Pilots guild token from my display cabinet at nine-fifteen this morning. A tall gray-coated collector off the early Charleston shuttle paid twelve hundred cash, asked polite questions about old Chatham harbor dies, and left this sealed calling card addressed straight to Gabriel.\nCheck the wax crest on the flap. Same twin-tower Bohemian mark I saw once on an eighteenth-century Prague probate box.\n\nGabriel picks up the sealed envelope without breaking the wax yet, his mouth thinning into grim focus as Helena unrolls a crisp ultraviolet studio print beside the brass ledger lamp.\n\nHELENA\nWait before you open that card, Gabriel. Look what my ultraviolet lamp pulled out from beneath the anchor fluke on my great-grandmother's 1790 Savannah sanctuary deed two hours ago.\nFaded iron-gall witness ink, scrubbed once and overwritten in 1790, bearing that exact twin-tower Prague seal beside two initials: V.N. Katarina, whoever helped your family line hide in Savannah in 1790 did not just know Prague 1712. They co-signed my studio's sanctuary charter.\n\nGabriel glances from Helena's glowing ultraviolet print back to the heavy crimson wax resting in his palm.\n\nGABRIEL\nSomeone bought Celeste's Bar Pilots token off Marcel's shelf at nine-fifteen, sent it to River Street with Odom's father's boat name, and left a Prague calling card waiting for me. Let us get Helena's studio bolted tight with Marcel, take this card back to Forsyth Square, and see who steps off the ten-o-five Charleston train tonight."
    },
    {
      "beat_id": 26,
      "timestamp": "2026-11-08T21:15:00Z",
      "scene_title": "Velvet Without a Back Door",
      "player_input": "Advance ninety minutes to 9:15 PM inside the rainlit Forsyth Square upstairs gallery while Helena sleeps downstairs behind bolted consecrated shutters. With sixteen hours left before Monday's Council inquest and a Prague 1712 ghost approaching Savannah on the night train, I set the sealed crimson calling card untouched on the writing desk, walk slowly over to where Gabriel stands loosening his white linen collar beside the tall wet window, slide both warm palms up his chest to frame his face, and kiss him unhurriedly, letting centuries of ruthless survivalist armor fall away into skin-warm closeness without hiding behind a single clever alibi.",
      "clean_script": "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SUNDAY, 9:15 PM)\n\nRain sheets softly down the tall arched glass. One amber taper flickers beside the untouched crimson calling card on the mahogany desk. Gabriel exhales slowly against Katarina's parted lips as her palms frame his face, his own warm hands sliding along the curve of her waist to draw her flush against his unbuttoned linen shirt.\n\nGABRIEL\nWait a second. Stop being velvet for half a minute and let me actually look at you. You pulled me off Beatrice Moreau's chalk line today without flinching, freed Marcel clean, and left that Prague wax sitting cold on the desk just to walk over here.\nDo you have any idea what it does to a man who waited a hundred years, watching you finally stop measuring the distance to the door?\n\nHis lips brush slowly along the warm line of her jaw, lingering at the pulse beneath her ear before tracing soft, deliberate kisses down the hollow of her collarbone while his thumb caresses the small of her back.\n\nGABRIEL\nFive centuries you treated desire like stolen silver, Katarina. Take the heat, keep the mask on, slip out into the dark before anyone learns where your pulse actually sits.\nTonight your skin is warm under my hands, your breath is right here against my throat, and neither of us is reaching for a suitcase in the hall. Tell me I am not dreaming.\n\nHe eases the dark silk off one cool shoulder with unhurried fingertips, resting his forehead softly against hers as their breathing mingles in the candlelit quiet, his palm rising to cradle the curve of her neck.\n\nGABRIEL\nTomorrow noon Beatrice opens court, and tonight some ghost from Prague steps off a Charleston train holding half your past. I do not care about any ledger outside this room for the next hour.\nKiss me again like you mean to wake up beside me on Tuesday morning, Katarina. No clever exits, no borrowed names, just you right here where I can feel every inch of you staying.\n\nHis mouth finds hers again, slow and fiercely tender, his hands lifting her effortlessly toward the velvet chaise bathed in warm amber candlelight as rain hushes softly over Forsyth Square."
    },
    {
      "beat_id": 27,
      "timestamp": "2026-11-08T22:20:00Z",
      "scene_title": "After the Candle Burns Low",
      "player_input": "Let the hour pass cleanly until 10:20 PM with a crisp fade-to-black into the quiet aftermath beside the dying taper. Resting my cheek briefly against Gabriel's warm shoulder as the rain eases on the slate roof, I slip on my dark silk robe, break the crimson twin-tower Prague wax on the Charleston calling card beside him, and then descend quietly with him to the consecrated front foyer when three slow, unmistakable Old-World beats strike the brass door knocker.",
      "clean_script": "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SUNDAY, 9:18 PM)\n\nGabriel's warm hands gather Katarina close against the velvet chaise as amber candlelight dips softly across tangled silk and wet window glass.\n\nFADE OUT.\n\nFADE IN:\n\nINT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SUNDAY, 10:20 PM)\n\nThe single brass taper sits nearly spent in pooled wax. Rain hushes lightly over the slate eaves. Gabriel fastens his linen cuffs beside the writing desk, pausing to brush one warm knuckle lightly along Katarina's cheek before picking up the cracked crimson Prague card she just opened.\n\nGABRIEL\nListen to the handwriting, neat as a surgeon's scalpel: The train from Charleston arrives at ten-oh-five. Tell Katarina I brought the missing half of the 1712 Prague ledger. Signed, Viktor Novak.\nViktor Novak. Senior Prague Inquisitor, four hundred fifty years old, and the same man who purged three rebel houses in Vienna in 1898 without raising his voice. If he co-signed Helena's 1790 deed under those initials, he did not come to Savannah for polite testimony.\n\nDownstairs, three slow, unmistakable beats strike the heavy brass front knocker. Gabriel's gaze sharpens instantly, moving smoothly beside Katarina down the mahogany stairs.\n\nINT. FORSYTH SQUARE TOWNHOUSE FOYER - NIGHT (SUNDAY, 10:22 PM)\n\nHelena steps out of the guest parlor in an oversized wool cardigan gripping a steaming mug of vervain tea, peering sharply through the brass peephole before turning the deadbolt.\n\nHELENA\nNobody panic, because you are not going to believe who is standing under my dripping portico without an umbrella or a single glove.\n\nHelena swings the heavy oak door wide. Celeste stands on the rain-dark limestone threshold, silver hair plastered damply to her cheekbones, cashmere coat soaked black, clutching a ragged, torn strip of red-ribboned Council parchment in her trembling hand.\n\nCELESTE\nGood evening, Katarina. Good evening, Miss Helena. Before your handsome watchdog slams the oak in my face, I formally invoke Old-World consecrated parlor hospitality, unarmed and alone.\nThirty minutes ago at River Street Hotel, Viktor Novak tore Registrar Owen Gallagher's working archive folio in half and showed me a sealed Prague writ Magistrate Moreau has not even seen yet. He is not here to testify at Monday's inquest, Katarina. He holds a secret hardline order to seize the 1790 Savannah Sanctuary Charter permanently and liquidate both of us before sunrise.\n\nGabriel steps cleanly into the foyer lamplight beside Katarina, refusing to budge an inch off the consecrated chalk line.\n\nGABRIEL\nFour hundred twenty years of silk arrogance, Celeste, and suddenly you want dry tea on Katarina's rug? Show us why we should invite a viper across the sill instead of letting Viktor Novak clean up his own mess."
    },
    {
      "beat_id": 28,
      "timestamp": "2026-11-08T22:28:00Z",
      "scene_title": "The Enemy Across the Tea Tray",
      "player_input": "Granting Celeste formal Old-World hospitality strictly inside the chalk-warded parlor while Gabriel guards the foyer stairwell and Helena pours three cups of bitter vervain tea without blinking, I tell Celeste calmly to lay Owen Gallagher's torn archive strip flat beside Helena's ultraviolet 1790 print. Refusing to hand her free trust, I demand she explain exactly how Owen's docket held against Viktor Novak at River Street Hotel, what Novak wants with Bull Street before midnight, and what concrete terms she is laying on this table before Monday's inquest.",
      "clean_script": "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - NIGHT (SUNDAY, 10:28 PM)\n\nBeeswax candles cast amber light across the mahogany table. Celeste sets the torn red-ribboned archive index strip flat beside Helena's ultraviolet 1790 conservation print, ignoring the water pooling cleanly around her soaked wool hem.\n\nCELESTE\nGive your Edinburgh registrar his due, Katarina. Whatever stubborn scruple you stitched into Owen Gallagher's head this morning held like Sheffield steel when Viktor Novak cornered him at River Street Hotel thirty minutes ago.\nNovak ripped Owen's working folio in half trying to burn Arthur Pendelton's Geneva disclosure before Beatrice sees Monday's minutes, because Novak wants zero public inquest, only a quiet midnight purge. Yet Owen had already locked the certified original inside the hotel vault under Beatrice's seal, and slipped me this torn index margin.\n\nHelena leans over the damp margin beside her ultraviolet print, pointing sharply at the twin-tower Prague initials glowing under the candle flame.\n\nHELENA\nRead Owen's pencil scrawl along the tear, Katarina: Novak co-signed Savannah's 1790 charter in Prague under initials V.N., which means he carries a founder's duplicate key. Wait. If a co-signer holds an original key, does that override consecrated sanctuary on my Bull Street studio door?!\n\nGabriel steps swiftly behind Helena's chair, his gaze cutting straight from Celeste to the wet ink.\n\nGABRIEL\nNot across a living custodian's threshold without an invitation, unless nobody inside knows what he is or someone opens the latch to check a polite knock.\n\nHelena's phone buzzes violently across the mahogany table beside her teacup. She snatches it up, color draining sharply from her cheeks as she tilts the glowing screen straight toward Katarina, Gabriel, and Celeste.\n\nHELENA\nOh God. It is Raymond Cleary. He forgot I stayed here and went over with Marcel at ten to drop off his mother's signed roof receipt inside my studio foyer. Look at the photo he just sent through my transom slat. That gray-coated man under the Bull Street gaslamp is holding a 1790 brass key against my glass door, and Marcel says he is the exact Charleston collector from nine-fifteen this morning!\n\nCeleste does not flinch. She lifts her untouched cup of bitter vervain tea an inch off the saucer, holding Katarina's eyes with ice-clear, venomous candor across the candlelight.\n\nCELESTE\nThirteen hours and fifty minutes until Magistrate Moreau opens Monday's inquest, Katarina. Here are my exact terms on consecrated ground. Grant me a fourteen-hour truce, help me pull your mortals off Bull Street alive, and expose Viktor Novak's unlawful purge order before Beatrice tomorrow using Owen's vault backup.\nIn return, I formally withdraw the 1712 Prague Blood-Debt claim against Katarina Petrova forever. Shake on the truce right now, darling, or watch a four-hundred-fifty-year-old Prague inquisitor talk his way past your antique dealer before eleven o'clock."
    }
  ]
}
```
