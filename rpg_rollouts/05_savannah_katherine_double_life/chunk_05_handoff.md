# Subagent Rollout Handoff Pack — Chunk 05

- **Scenario:** `savannah_katherine_double_life` — *Magnolia Vault: The Velvet Alibi*
- **Beat Window:** Beat `41` → Beat `52` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-09T12:36:00Z` (Monday, Nov 09, 2026 — 12:36 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `12` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `12` JSON beats to `chunk_05_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `06`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 40)

```json
{
  "scenario_id": "savannah_katherine_double_life",
  "next_beat_id": 41,
  "current_clock_iso": "2026-11-09T12:36:00Z",
  "current_day_label": "Monday, Nov 09, 2026 — 12:36 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_moreau_sunset_remand_clock",
      "name": "Moreau's Six-Hour Consecrated Sunset Remand Clock",
      "status": "active",
      "targets": [
        "pc_katarina",
        "npc_beatrice_moreau"
      ],
      "alert": "TIMER_TICKING (0.0h / 6.0h)",
      "condition": "Katarina Petrova is held under Magistrate Beatrice Moreau's iron Sovereign Contestation remand inside the Factors Walk Consecrated Remand Vault for exactly 6 hours until Monday 6:36 PM sunset. If Viktor Novak's Prague Directorate purge writ is not lawfully overturned and Katarina's stolen 1712 counter-alibi medallion is not returned before sunset, Beatrice must lawfully transfer Katarina in iron aboard La Couronne for Prague.",
      "exceptions": [
        "Terminates remand immediately in full acquittal if Viktor Novak is delivered to Beatrice's bench under Armed Contempt or Katarina's authentic 1712 counter-alibi medallion is entered before 6:36 PM sunset",
        "Nullifies Sovereign Contestation immediately and reopens Prague blood-debt against Helena if Katarina attempts an unlawful escape from the Factors Walk Remand Vault"
      ],
      "hard_invariants": [
        "Magistrate Beatrice Moreau enforces strict Old-World impartiality and keeps Katarina completely protected from Prague assassins inside the consecrated remand vault",
        "Helena's 1790 Savannah Sanctuary Patent stays permanently inviolate so long as Katarina honors remand"
      ],
      "intensity_driver": "Six-hour Monday afternoon countdown (12:36 PM -> 6:36 PM sunset) driving Act III's Savannah riverfront hunt for Viktor Novak"
    }
  ],
  "entities_folded_state": {
    "pc_katarina": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "forsyth_balcony",
        "emotional": "ice_clear_decisive_calm -> unbowed_costly_sovereignty",
        "disguise_active": "helena_brooch",
        "knowledge_gained": "helena_is_vervain_immune_and_cannot_be_compelled",
        "freedom_status": "remanded_in_council_iron_custody",
        "escape_routes": "vienna_passport_and_bonds_permanently_burned_on_court_record"
      }
    },
    "npc_gabriel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "forsyth_balcony",
        "age": 140,
        "role": "rival_vampire_former_lover",
        "emotional": "unguarded_hearthlit_devotion -> quiet_struck_steadiness",
        "knowledge_gained": "katarina_kept_a_vienna_escape_passport_and_1712_medallion_and_left_it_openly_on_the_desk",
        "social_relational": "intimate_trust_deepened_after_taking_novaks_blade",
        "medical_injury": "vervain_slash_closed_to_faint_silver_line"
      }
    },
    "npc_helena": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "savannah_art_restoration_studio",
        "age": 26,
        "role": "mortal_lookalike_restorer",
        "emotional": "cool_watchful_composure -> razor_candid_accountability",
        "vervain_tea_habit": true,
        "knowledge_gained": "katarina_compelled_both_diana_kessler_and_calvin_brennan_and_prague_dispatch_already_sits_on_bench",
        "compulsion_status": "immune_via_vervain_tisane",
        "social_relational": "cautious_truce_with_gabriel_and_open_challenge_to_katarina"
      }
    },
    "npc_marcel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "savannah_art_restoration_studio",
        "age": 34,
        "role": "mortal_antique_dealer_compelled_proxy",
        "emotional": "crisp_uncompelled_sovereignty -> taut_shaken_resolve",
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
        "emotional": "poised_defiant_testimony -> bloodied_furious_honor",
        "knowledge_gained": "novak_planted_1712_blood_wax_ledger_and_1790_revocation_rider_into_beatrices_sealed_satchel",
        "social_relational": "honored_truce_in_own_blood_shielding_helena_from_novak",
        "medical_injury": "silver_blade_collarbone_gash_shielding_helena"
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
        "atmosphere": "high_wire_four_way_war_council -> crisp_monday_morning_war_room"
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
        "spatial_location": "helena_canvas_tote",
        "physical_condition": "permanently_severed_from_prague_1712_and_stamped_inviolate",
        "ownership_possession": "secured_directly_by_helena_from_marcel"
      }
    },
    "forsyth_gallery": {
      "entity_type": "location",
      "state": {
        "atmosphere": "candlelit_sensual_stillness -> hearthlit_unarmored_intimacy"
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
        "emotional": "furious_outmaneuvered_vigilance -> fierce_uncompelled_edinburgh_resolve",
        "psychological_defense": "compulsion_expired_clean_archivist_integrity_intact",
        "knowledge_gained": "novak_harvested_his_wet_ink_signature_via_dual_layer_courier_receipt_and_planted_prague_pouch_in_box_1790"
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
        "emotional": "austere_judicial_attention -> iced_furious_judicial_alarm",
        "knowledge_gained": "viktor_novak_brought_six_armed_prague_enforcers_to_seal_her_sitting_courtroom"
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
    },
    "obj_celeste_truce_waiver": {
      "entity_type": "object",
      "state": {
        "spatial_location": "helena_coat_pocket",
        "physical_condition": "wet_ink_1712_prague_waiver_on_uv_print_verso",
        "ownership_possession": "held_in_escrow_by_helena"
      }
    },
    "savannah_art_restoration_studio": {
      "entity_type": "location",
      "state": {
        "atmosphere": "bolted_watch -> rainlit_midnight_inquisitor_standoff"
      }
    },
    "npc_viktor_novak": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "savannah_riverfront_tunnels",
        "age": 450,
        "role": "prague_hardline_inquisitor_antagonist",
        "emotional": "triumphant_merciless_command -> escaped_contempt_fugitive_holding_1712_medallion",
        "knowledge_gained": "celeste_is_standing_openly_beside_katarina_and_helena_holds_back_from_threshold"
      }
    },
    "obj_prague_1712_ledger_half": {
      "entity_type": "object",
      "state": {
        "spatial_location": "viktor_novak_gloved_hand",
        "physical_condition": "authentic_1712_blood_wax_seal_paired_with_1790_revocation_rider",
        "ownership_possession": "held_by_viktor_novak"
      }
    },
    "obj_vienna_escape_kit": {
      "entity_type": "object",
      "state": {
        "spatial_location": "viktor_novak_possession",
        "physical_condition": "escape_routes_exposed_and_1712_counter_medallion_seized_by_novak",
        "ownership_possession": "stolen_off_bench_by_viktor_novak"
      }
    },
    "npc_diana_kessler": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "river_street_hotel",
        "age": 46,
        "role": "mortal_hotel_executive_vault_director",
        "emotional": "crisp_defensive_dignity -> clear_unburdened_relief",
        "psychological_defense": "compulsion_expired_clean_banking_pride_intact",
        "knowledge_gained": "helena_bull_street_studio_email_entered_as_custodian_audit_copy_recipient"
      }
    },
    "npc_calvin_brennan": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "river_street_exchange",
        "age": 39,
        "role": "mortal_council_senior_tribunal_stenographer",
        "emotional": "sharp_parliamentary_resolve -> steady_uncompelled_clarity",
        "psychological_defense": "compulsion_expired_clean_clerk_dignity_intact"
      }
    },
    "river_street_exchange": {
      "entity_type": "location",
      "state": {
        "atmosphere": "empty_morning_prep -> coiled_consecrated_tribunal_stage"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_gabriel": {
      "knows": [
        "Katarina is protected from Prague assassins inside Beatrice's consecrated Factors Walk Remand Vault until 6:36 PM sunset",
        "If Katarina breaks out early, Helena's sanctuary loses Sovereign Contestation protection"
      ],
      "falsely_believes": [
        "Keeping Katarina strictly inside the vault while he, Helena, and Celeste hunt Novak is the safest path"
      ],
      "hides": [
        "Absolute resolve to tear every brick off the Savannah riverfront before letting La Couronne sail with Katarina aboard"
      ],
      "must_not_know": [
        "Whether Viktor Novak intends to strike the Factors Walk Remand Vault directly at dusk"
      ]
    },
    "npc_helena": {
      "knows": [
        "Every single compelled mortal in Savannah (Marcel, Raymond, Arthur, Harlan, Diana, Calvin, Owen) is now 100% free",
        "Her 1790 Savannah Sanctuary Patent is permanently sealed inviolate",
        "They have exactly six hours until Monday 6:36 PM sunset to recover Katarina's 1712 counter-alibi medallion and stop Novak"
      ],
      "falsely_believes": [
        "Finding Novak's riverfront staging point is mainly a race of speed and street clues"
      ],
      "hides": [
        "Fierce quiet wonder realizing Katarina truly meant every word she promised"
      ],
      "must_not_know": [
        "Whether Novak already left a Prague double-agent inside Factors Walk's evening guard shift"
      ]
    },
    "npc_marcel": {
      "knows": [
        "Helena has her 1790 brass seal back and Gabriel took a knife cut for them",
        "Police strobes are rolling up Bull Street from Liberty"
      ],
      "falsely_believes": [
        "Bolting Bay Street's cellar grates keeps him and Raymond clear of the noon tribunal completely"
      ],
      "hides": [
        "Unsteady breath after watching three immortals move faster than human eyesight"
      ],
      "must_not_know": [
        "Celeste's truce expires at Monday 12:30 PM"
      ]
    },
    "npc_celeste": {
      "knows": [
        "Her 14-hour truce ended cleanly at 12:30 PM and her 1712 Prague waiver is permanently stamped into the minutes",
        "Novak drew silver blood on her collarbone and holds Katarina's 1712 counter-alibi medallion"
      ],
      "falsely_believes": [
        "Her own Geneva dockside contacts can locate Viktor Novak's riverfront barge inside two hours"
      ],
      "hides": [
        "Unexpected fierce enjoyment teaming up with Gabriel and Helena to ruin Viktor Novak's evening"
      ],
      "must_not_know": [
        "What Prague backup Novak summoned off Tybee Light for sunset"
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
        "Helena's 1790 Custodian Certificate is permanently signed, stamped, and inviolate",
        "He is filing formal criminal fraud and armed contempt indictments against Viktor Novak in Geneva"
      ],
      "falsely_believes": [
        "The crisp clarity he just felt is simply deep professional relief at surviving a courtroom knife fight"
      ],
      "hides": [
        "Pounding adrenaline masked by brisk Edinburgh paperwork"
      ],
      "must_not_know": [
        "Vampires or supernatural compulsion were ever involved in his morning docket"
      ]
    },
    "npc_beatrice_moreau": {
      "knows": [
        "Katarina is safely bound under Sovereign Contestation remand inside Factors Walk Vault until Monday 6:36 PM sunset",
        "Owen Gallagher is filing formal criminal fraud and armed contempt indictments against Viktor Novak in Geneva",
        "Gabriel, Helena, and Celeste are setting out immediately to hunt Viktor Novak before sunset"
      ],
      "falsely_believes": [
        "Katarina will sit quietly inside the remand vault waiting passively for her allies to succeed or fail"
      ],
      "hides": [
        "Quiet judicial satisfaction giving Gabriel, Helena, and Celeste six lawful hours to bring Novak in"
      ],
      "must_not_know": [
        "What specific riverfront tunnel cache Viktor Novak is using to signal Prague's courier launch"
      ]
    },
    "npc_viktor_novak": {
      "knows": [
        "Both Calvin Brennan's freeze and Owen Gallagher's indemnity counter-audit just collapsed under his 1712 blood-wax seal and Latin decree",
        "Six armed Prague enforcers block every exit behind Helena's easel"
      ],
      "falsely_believes": [
        "Magistrate Moreau will yield to Prague's black seal rather than draw steel against six enforcers, and Katarina will never willingly surrender her own freedom for a mortal"
      ],
      "hides": [
        "Intention to seize Katarina's 1712 counter-alibi assets if she exposes them"
      ],
      "must_not_know": [
        "Katarina is about to invoke Old-World Sovereign Contestation on Beatrice's bench to trigger Beatrice's judicial fury against his enforcers"
      ]
    },
    "npc_diana_kessler": {
      "knows": [
        "She logged Viktor Novak's Bohemian passport into the county notary register and sent Helena the automated alert",
        "Novak produced a 1790 brass key plus Owen Gallagher's genuine wet-ink signature three minutes later"
      ],
      "falsely_believes": [
        "She followed Georgia commercial vault charter to the absolute letter and the Scotsman should watch what he signs"
      ],
      "hides": [
        "Mild prickly defensiveness over her nineteen-year spotless custody record"
      ],
      "must_not_know": [
        "Katarina planted trg_kessler_dual_custody_lock on her at 8:40 AM"
      ]
    },
    "npc_calvin_brennan": {
      "knows": [
        "Monday's dual-docket sitting opens at 12:18 PM sharp under Magistrate Beatrice Moreau",
        "A black-ribboned Prague Directorate envelope arrived by early diplomatic courier for the Magistrate's bench"
      ],
      "falsely_believes": [
        "His keen urge to ring the bronze minutes bell against unregistered closed-session writs is pure Dublin appellate rigor"
      ],
      "hides": [
        "Dull ache in his right wrist from transcribing 140 pages of Geneva maritime records yesterday"
      ],
      "must_not_know": [
        "Vampires or supernatural blood debts sit behind the 1712 ledger"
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
    },
    {
      "chunk": 4,
      "beat_range": "29-40",
      "in_world_span": "2026-11-08T22:34:00Z -> 2026-11-09T12:36:00Z",
      "summary": "Katarina bound Celeste to a fourteen-hour consecrated blood-truce with a wet-ink 1712 Prague waiver held by Helena, then confronted Prague Inquisitor Viktor Novak outside Bull Street where Novak exposed his 1790 Founder's Revocation Rider and slashed Gabriel's shoulder with vervain steel before Marcel returned Helena's 1790 seal. After an unarmored hearthlit night with Gabriel and a dawn fade-in exposing Katarina's Vienna escape kit beside his 1919 letter, Katarina planted trg_kessler_dual_custody_lock on Vault Director Diana Kessler and trg_brennan_open_record_bell on Stenographer Calvin Brennan. Novak tricked Owen Gallagher's wet-ink signature to load Box 1790, then detonated both clerks' exceptions and sealed Monday's noon tribunal with six Prague enforcers. Katarina burned her Vienna kit and accepted Beatrice Moreau's iron remand to permanently save Helena's sanctuary, freeing Diana, Calvin, and Owen as Celeste bled shielding Helena and a six-hour sunset hunt began."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 35,
      "timestamp": "2026-11-09T10:15:00Z",
      "scene_title": "The Bronze Minutes Bell",
      "player_input": "Advance ninety-five minutes to Monday, 10:15 AM inside the vaulted brick tribunal hall of River Street Exchange, two hours and three minutes before Magistrate Moreau opens court. After Owen Gallagher confirms by text that his hotel deadbolt is bolted tight, I stand beside Helena as she mounts her certified 1790 ultraviolet conservation boards onto the Custodian easel, then step over to Senior Tribunal Stenographer Calvin Brennan beside the official minute book and bronze gavel bell. Leaving his sharp Dublin-trained parliamentary intellect untouched, I plant my second precision tribunal trigger: whenever Viktor Novak or any unregistered Prague witness attempts to enter a closed-session liquidation writ or sealed 1712 Prague codicil without reading its full provenance aloud, Calvin automatically strikes the bronze minutes bell twice, legally freezing closed-session motions until every 1712 and 1790 signatory, including Viktor Novak's own 1790 Savannah co-signature, is read verbatim into the public Geneva transcript, EXCEPT if Magistrate Beatrice Moreau strikes her iron gavel three times invoking Article Seven Sovereign Silence, OR if an authentic 1712 Prague crimson ledger half bearing Katarina Petrova's own original blood-wax seal is laid directly atop the minute book, his parliamentary duty yields immediately to closed executive execution.",
      "clean_script": "INT. RIVER STREET EXCHANGE TRIBUNAL HALL - MORNING (MONDAY, 10:15 AM)\n\nHigh arched brick windows spill crisp river light over long oak benches and a fresh whitewashed chalk square on the stone floor. Calvin Brennan, thirty-nine with ink-stained cuffs and sharp Dublin poise, blinks once out of Katarina's level gaze and aligns his heavy bronze minutes bell precisely beside the crimson-ribboned tribunal minute book.\n\nCALVIN\nProper parliamentary order, Miss Petrova, that is the whole backbone of a Savannah sitting. If any unregistered Prague petitioner walks in at twelve-eighteen trying to shove a closed-session purge writ under the rug without full provenance, two clean rings on my bronze bell freeze the floor until every 1712 and 1790 co-signature goes straight into the Geneva record.\nMind you, I am a clerk, not a rebel. If Magistrate Moreau strikes her iron gavel three times on Article Seven Sovereign Silence, or if somebody lays an authentic 1712 crimson ledger bearing your own blood-wax right onto my minute book, charter precedent yields the floor immediately. Now excuse me while I ink the marginal stamps.\n\nCalvin moves briskly down the oak bench toward the gallery clerk's desk. Beside the wooden exhibit easel, Helena finishes clipping her glowing ultraviolet 1790 scan into place and turns squarely toward Katarina, gesturing subtly toward a black-ribboned Prague dispatch envelope already sitting beside Beatrice Moreau's heavy iron gavel.\n\nHELENA\nLook beside Beatrice's iron gavel, Katarina. A black-ribboned Prague Directorate envelope is already sitting on her blotter two hours early.\nAnd stop smiling smoothly past me. That is two mortal minds in two hours, Diana Kessler at the vault and Calvin Brennan right here under my nose. I get why you built the walls against Novak. Just look me dead in the eye right now and tell me plain: the minute Beatrice closes court today, do you free Diana, Calvin, and Owen clean, or is pulling human strings just how you breathe?\n\nGabriel glances once from the black-ribboned dispatch on Beatrice's bench back to Helena's fierce, steady eyes, saying nothing so Katarina owns the answer herself.\n\nHELENA\nBecause last night you stood in the rain for Marcel and Raymond without blinking. Do not win Monday noon by turning yourself back into the woman Celeste spent four hundred years chasing."
    },
    {
      "beat_id": 36,
      "timestamp": "2026-11-09T11:32:00Z",
      "scene_title": "The Stolen Wet-Ink Signature",
      "player_input": "Looking Helena straight in the eye at her easel to give her my unvarnished promise that Diana Kessler, Calvin Brennan, and Owen Gallagher all walk out of Monday's tribunal owning their own minds completely, I advance seventy-seven minutes to 11:32 AM, forty-six minutes before noon, when Diana Kessler's automated Executive Vault alert flashes across Helena's screen. Hurrying straight back into River Street Hotel's Executive Vault vestibule with Gabriel, Helena, and Celeste, I step past the open brass grill where Diana stands holding the municipal notary log and Registrar Owen Gallagher rushes out of the stairwell pale with outrage, demanding to know how Viktor Novak tripped my dual-custody vault lock when Owen swore he never signed a release.",
      "clean_script": "INT. RIVER STREET HOTEL EXECUTIVE VAULT VESTIBULE - MORNING (MONDAY, 11:32 AM)\n\nThe heavy brass grill stands half-open. Diana Kessler holds her open municipal notary ledger steady beside Box 1790's pulled steel drawer as Registrar Owen Gallagher hurries out of the marble stairwell gripping a crumpled Geneva courier slip, his crooked spectacles askew.\n\nDIANA\nEverybody take half a breath and look at my notary log. At eleven-twenty that gray-coated Bohemian collector marched in demanding Box 1790 on a Prague petition alone. I engaged the mechanical time-lock right in his face, logged his passport straight into the county book, and fired Miss Helena's automated email alert on the spot.\nThree minutes later he smiled politely, laid an authentic 1790 Savannah founder's brass key beside Registrar Gallagher's genuine wet-ink release countersignature, and complied with my charter to the letter. I had to turn the drawer.\n\nOwen snatches the signed release sheet off Diana's blotter, staring at his own neat Scottish cursive with white-hot archival fury.\n\nOWEN\nBloody Prague sleight of hand! That is my signature from the Magistrate's morning courier receipt I signed through my door chain at ten-forty! He peeled the top carbon sheet clean off a double-ply Geneva form! Wait, check the satchel inside Box 1790 right now. Did he burn Arthur Pendelton's Geneva fraud PDF?\n\nHelena leans over the open steel drawer beside Owen, lifting the crimson-ribboned Council evidence satchel into the warm vestibule light.\n\nHELENA\nNo, Owen, Arthur's notarized Geneva PDF and Beatrice's certified dual-docket writ are both still untouched. Wait. He did not steal anything out of Box 1790. He slipped a second black-waxed pouch inside your official vault satchel!\n\nCeleste steps cleanly beside Helena's shoulder, her gaze cutting straight over the black Prague ribbon tucked beneath Beatrice's vault seal.\n\nCELESTE\nOh, that is viciously clever. Novak knew Helena keeps backups of Pendelton's PDF, so burning it was pointless. Instead he logged his own entry cleanly in Diana's book, slipped the 1712 blood-wax ledger half and his 1790 Founder's Revocation Rider straight into Box 1790 under official chain of custody, and now Registrar Gallagher carries Prague's kill-switch straight onto Beatrice's bench!\n\nGABRIEL\nForty-six minutes until twelve-eighteen, Katarina. Owen cannot tamper with a vault-sealed exhibit satchel without breaking Council law himself. Free Diana Kessler cleanly like you promised Helena, and let us walk straight into River Street Exchange knowing exactly what Novak loaded into the box."
    },
    {
      "beat_id": 37,
      "timestamp": "2026-11-09T12:18:00Z",
      "scene_title": "Twelve Eighteen Sharp",
      "player_input": "Meeting Diana Kessler's eyes cleanly across the vault counter to dissolve her dual-custody trigger so her mind returns wholly to herself right now, I advance forty-six minutes to Monday, 12:18 PM sharp inside the packed, stone-vaulted tribunal hall of River Street Exchange. Stepping squarely inside the whitewashed chalk petitioner's square beside Helena's ultraviolet conservation boards while Gabriel watches the gallery rail and Celeste takes the opposite envoy square under our fourteen-hour truce, I hold razor-still as Magistrate Beatrice Moreau strikes her iron gavel once, Owen Gallagher enters Arthur's Geneva proof and Novak's tricked receipt into the minutes, Celeste lays her permanent 1712 Prague waiver on the record, and Viktor Novak steps forward to spring his closed-session Prague purge writ straight into Calvin Brennan's bronze bell.",
      "clean_script": "INT. RIVER STREET EXCHANGE TRIBUNAL HALL - DAY (MONDAY, 12:18 PM)\n\nTwelve black-coated Council marshals line the vaulted brick walls. Back at River Street Hotel, Diana Kessler's dual-custody trigger already lifted cleanly before noon. Magistrate Beatrice Moreau brings her heavy iron gavel down once across the oak dais, crisp silence dropping across the chamber.\n\nBEATRICE\nTwelve-eighteen sharp. Dual-docket Savannah Inquest now sits in open record under full maritime quorum. Both Katarina Petrova and Madame Celeste stand inside their chalk boundaries on time, and Miss Helena attends as recorded Custodian. Registrar Gallagher, confirm the Box 1790 vault contents and enter your preliminary exceptions.\n\nOwen Gallagher lifts Arthur Pendelton's notarized Geneva shell-fraud PDF squarely onto the lectern, his Edinburgh brogue ringing sharp across the stone vault.\n\nOWEN\nCertified 1790 Maternal Indemnity proof and Attorney Pendelton's Cayman foreclosure fraud dossier stand verified, Magistrate. Further, I enter formal protest on the permanent ledger: at ten-forty this morning, Viktor Novak harvested my wet-ink signature off a tricked double-ply courier sheet to slip an unvetted black-waxed pouch inside Box 1790 without my knowledge or leave.\n\nCeleste steps cleanly to the forward edge of her chalk square, laying her wet-ink waiver straight onto Beatrice's oak bench without flinching.\n\nCELESTE\nRecord my formal submission, Beatrice. On behalf of Geneva's desk, I permanently withdraw the 1712 Prague Blood-Debt claim against Katarina Petrova, and I swear as eyewitness that Viktor Novak tore Registrar Gallagher's working folio in half at River Street Hotel last night.\n\nViktor Novak glides smoothly out from the gallery pillars in tailored Prague gray, unsealing the black-ribboned Directorate envelope on Beatrice's blotter with a cool, effortless smile.\n\nNOVAK\nHow touching, Beatrice. A compromised envoy making common cause with her own fugitive. Under Prague Directorate Senior Writ Four-Fourteen, I move for immediate closed executive session to strip Savannah's 1790 Sanctuary Patent and place both immortals and their mortal harborer under Prague seal.\n\nCLANG. CLANG. Stenographer Calvin Brennan strikes his bronze minutes bell twice, rising sharp and rigid behind his crimson-ribboned minute book.\n\nCALVIN\nObjection under Council Appellate Statute Nine, Magistrate! An unregistered Prague witness cannot invoke closed executive session until every signatory on both the 1712 ledger and the 1790 Savannah charter, including Viktor Novak's own scrubbed V.N. co-signature, is read verbatim into the public Geneva transcript!"
    },
    {
      "beat_id": 38,
      "timestamp": "2026-11-09T12:24:00Z",
      "scene_title": "The Blood-Wax Counter-Seal",
      "player_input": "Pressing our procedural advantage while Calvin Brennan's bronze bell still rings across the stone vault, I angle cleanly toward Helena's ultraviolet 1790 conservation boards so Magistrate Beatrice Moreau sees Viktor Novak's scrubbed twin-tower V.N. co-signature glowing in plain sight beneath the anchor fluke, challenging Novak before the entire bench to explain why a Prague inquisitor who co-authored Savannah's 1790 sanctuary is trying to burn it off the public record today.",
      "clean_script": "INT. RIVER STREET EXCHANGE TRIBUNAL HALL - DAY (MONDAY, 12:24 PM)\n\nHelena swings her ultraviolet conservation board cleanly toward the dais, the scrubbed initials V.N. and twin Prague towers unmistakable in crisp daylight. Viktor Novak lets out a soft, genuinely delighted laugh, stepping calmly past the lectern to pluck the black-waxed pouch straight out of Owen Gallagher's open certified Box 1790 satchel.\n\nNOVAK\nThank you for authenticating my co-signature on open record, Miss Helena. You just saved me ten minutes of handwriting proof. Now watch how Prague closes a Savannah statute.\n\nNovak unfurls the authentic 1712 Prague crimson ledger half bearing Katarina Petrova's own original blood-wax seal and lays it dead flat atop Calvin Brennan's open minute book. Calvin halts mid-note, lowering his bronze bell slowly onto the baize cloth.\n\nCALVIN\nOriginal 1712 crimson blood-wax counter-seal matching the docket fugitive. Under sovereign charter precedent, the parliamentary freeze yields immediately to summary Prague execution.\n\nNovak turns smoothly toward Owen Gallagher without breaking stride, reciting the ancient Latin statute with razor-crisp Prague cadence.\n\nNOVAK\nDebitum sanguinis Pragensis, anno millesimo septingentesimo duodecimo, coupled with the 1790 Savannah Founder's Revocation Rider I co-signed under those verified initials V.N. Record both verbatim, Registrar Gallagher!\n\nOwen's upright Scottish posture snaps rigid, his hand dropping unwillingly straight onto the heavy crimson arrest stamp despite the open disgust burning across his face.\n\nOWEN\nDamn his Prague tongue! Magistrate Moreau, Celeste's Geneva waiver cannot extinguish a Prague Directorate sovereign blood-wax seal! Unless Katarina Petrova enters iron custody right now, his 1790 Revocation Rider strips Miss Helena's sanctuary over Bull Street and Bay Street within sixty seconds!\n\nBOOM. Heavy iron-shod boots slam wide both rear riverfront cellar doors. Six dark-coated Prague Directorate enforcers fan swiftly across the lower arches and courtyard glass, blocking every exit behind Helena's easel with gleaming silver blades half-drawn.\n\nBEATRICE\nViktor Novak! You dared bring armed Prague enforcers across the doors of a sitting Magistrate's consecrated court?!\n\nNOVAK\nMerely ensuring compliance, Beatrice. Sixty seconds, Miss Helena. Your Bull Street sanctuary dies right here unless you lay that 1790 brass seal onto my ledger or Katarina Petrova steps out of her chalk square into Prague iron herself. Let us see which she loves more: five centuries of hidden escape routes, or your mortal brick walls."
    },
    {
      "beat_id": 39,
      "timestamp": "2026-11-09T12:28:00Z",
      "scene_title": "The Cost of Staying",
      "player_input": "Refusing to let Helena surrender a single millimeter of her 1790 brass seal or let Gabriel bleed again for my past, I step deliberately off the petitioner's chalk square straight up to Magistrate Beatrice Moreau's oak bench. Pulling my entire concealed European escape lifeline from my wool coat, my forged Vienna passport, Swiss bearer bonds, and my genuine 1712 Prague counter-alibi medallion, I slam them flat onto Beatrice's gavel block beside Novak's ledger. Declaring on the open record that I am burning every escape route off this continent and invoking Old-World Sovereign Contestation, I formally submit my own wrists to Magistrate Beatrice Moreau's iron Savannah remand custody as sole guarantor so Helena's 1790 Custodian Patent is severed permanently from Prague 1712, and challenge Beatrice aloud to arrest Viktor Novak's unauthorized Prague enforcers for drawing steel inside a sitting Magistrate's consecrated court.",
      "clean_script": "INT. RIVER STREET EXCHANGE TRIBUNAL HALL - DAY (MONDAY, 12:28 PM)\n\nThe heavy leather Vienna passport, crisp Swiss bearer bonds, and gleaming 1712 Prague counter-alibi medallion slap hard across Beatrice Moreau's oak gavel block. Absolute shock freezes Viktor Novak's courteous smile for the first time in four centuries.\n\nHELENA\nKatarina, no! Pick your passport back up right now, I did not ask you to walk into iron cuffs for my studio!\n\nBeatrice Moreau stares down at the burned escape kit on her gavel block, a stark flash of ferocious judicial respect igniting across her austere face. CRACK! CRACK! CRACK! Beatrice strikes her heavy cast-iron gavel three thunderous times across the oak block.\n\nBEATRICE\nSovereign Contestation accepted on the open record! Katarina Petrova stands under my exclusive Savannah remand custody! Miss Helena's 1790 Sanctuary Patent over Bull Street and Bay Street is hereby severed permanently from Prague 1712 and stamped INVIOLATE! Marshals, draw steel! Viktor Novak and his six hired blades stand in Armed Contempt of a sitting Council Court!\n\nTwelve black-coated Council marshals erupt forward in a metallic roar, iron clashing bright against Novak's six Prague enforcers across the stone floor. Novak blurs straight across the oak dais in icy fury, snatching Katarina's forged Vienna identity dossier and her 1712 Prague counter-alibi medallion off the block while his silver stiletto slashes straight toward Helena's throat. Celeste explodes cleanly in front of Helena's easel, taking Novak's silver slash deep across her own collarbone while Gabriel's iron grip hurls two Prague enforcers backward through the cracked riverfront cellar arch.\n\nCELESTE\nHands off the restorer, Viktor! Two minutes left on my truce, and you just cut me in front of twelve witnesses!\n\nNOVAK\nSplendid sacrifice, Katarina! You saved her bricks, handed me your Vienna passport and your only 1712 counter-medallion, and put yourself cleanly inside Beatrice's iron cuffs! Convene your appeal by sunset, Magistrate, because at dusk Prague's Directorate collects her head!\n\nNovak vanishes cleanly through the smashed riverfront cellar arch with his battered enforcers. Two black-coated marshals step firmly beside Katarina, snapping heavy Old-World iron remand manacles shut around both her wrists as Beatrice lays the permanent inviolate seal over Helena's 1790 brass charter.\n\nGABRIEL\nIron cuffs on her wrists while Novak walks out the cellar arch with her 1712 medallion?! Beatrice, she just saved your courtroom and severed Helena's deed clean!"
    },
    {
      "beat_id": 40,
      "timestamp": "2026-11-09T12:36:00Z",
      "scene_title": "Iron Wrists and Unbroken Ground",
      "player_input": "Standing calm and unbowed in Magistrate Moreau's iron remand manacles beside the scarred oak bench while Council marshals bar the broken riverfront arches, I fulfill my promise to Helena to the final syllable: meeting Stenographer Calvin Brennan's eye across the minute book, I explicitly dissolve his open-record bronze bell trigger, then catch Registrar Owen Gallagher's sharp gaze and voluntarily dissolve his Maternal Indemnity counter-audit trigger as well so not a single mortal in Savannah walks out of this hall with my hand still on their mind. Turning quietly to Magistrate Beatrice Moreau, I ask on the open record where my Savannah remand vault stands until sunset's emergency Prague appeal, and hold Gabriel and Helena's gaze with zero velvet masks left between us.",
      "clean_script": "INT. RIVER STREET EXCHANGE TRIBUNAL HALL - DAY (MONDAY, 12:36 PM)\n\nSunlight streams through high arched glass onto chalk dust and splintered oak. Across the clerk's bench, Calvin Brennan blinks once out of Katarina's steady gaze, flexing his aching right wrist with crisp, clear-headed Irish poise. Beside him, Owen Gallagher exhales briskly, adjusting his crooked spectacles before slamming his Edinburgh seal squarely onto Helena's permanent 1790 Custodian Certificate entirely of his own free will.\n\nOWEN\nSigned, stamped, and permanently inviolate, Miss Helena. And for the Geneva minutes, Magistrate Moreau, I am personally filing criminal fraud and armed contempt indictments against Viktor Novak before two o'clock.\n\nMagistrate Beatrice Moreau descends two steps from her dais, halting calmly beside Katarina's iron-cuffed hands as two marshals ready the Factors Walk escort chain.\n\nBEATRICE\nYou stand remanded inside the Factors Walk Consecrated Vault until Monday sunset at six thirty-six sharp, Katarina. Zero Prague assassins can touch you behind my warded iron. Honor your remand and Miss Helena's sanctuary stays untouched forever. Break out early, and Sovereign Contestation dies. If your friends deliver Viktor Novak or your stolen 1712 counter-alibi medallion to my bench before sunset, you walk free.\n\nHelena steps squarely up to the chalk edge clutching her permanently sealed 1790 Custodian folio, watching Katarina's cuffed wrists with blazing, unvarnished resolve.\n\nHELENA\nYou kept every word of your promise to Diana, Calvin, and Owen, and you burned your Vienna passport so Novak could not touch Bull Street. Do not dare look serene about it, Katarina. You are not boarding that ship at sunset.\n\nBeside Helena's easel, Celeste presses folded linen neatly over her bleeding collarbone, checking her slender gold wristwatch with bone-dry aristocratic venom.\n\nCELESTE\nTwelve thirty-six. My fourteen-hour truce officially expired six minutes ago, darling, and my permanent Prague waiver is already stamped into Beatrice's minutes. Which means I owe you nothing. Except Viktor Novak just drew blood on my collarbone in front of twelve witnesses. Miss Helena, Gabriel, grab your car keys. We have six hours before sunset to hunt a four-hundred-fifty-year-old inquisitor across Savannah.\n\nGabriel steps gently inside the marshals' perimeter for two quiet seconds, his warm palms closing steadily around Katarina's cold iron-cuffed wrists while his dark eyes hold hers without flinching.\n\nGABRIEL\nMy 1919 letter is still sitting on your upstairs desk waiting for tonight, Katarina. Six hours. Keep your wrists warm inside Beatrice's vault. We are bringing Viktor Novak and your 1712 medallion straight back to this bench before sundown."
    }
  ]
}
```
