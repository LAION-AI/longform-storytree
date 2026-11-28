# Subagent Rollout Handoff Pack — Chunk 06

- **Scenario:** `savannah_katherine_double_life` — *Magnolia Vault: The Velvet Alibi*
- **Beat Window:** Beat `53` → Beat `64` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-09T23:42:00Z` (Monday, Nov 09, 2026 — 11:42 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `12` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `12` JSON beats to `chunk_06_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `07`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 52)

```json
{
  "scenario_id": "savannah_katherine_double_life",
  "next_beat_id": 53,
  "current_clock_iso": "2026-11-09T23:42:00Z",
  "current_day_label": "Monday, Nov 09, 2026 — 11:42 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_kral_dawn_grand_conclave",
      "name": "Arch-Prefect Kral's Dawn Grand Conclave Summons",
      "status": "active",
      "targets": [
        "pc_katarina",
        "npc_celeste",
        "npc_beatrice_moreau"
      ],
      "alert": "TIMER_TICKING (0.0h / 6.3h)",
      "condition": "Arch-Prefect Ludvik Kral has convened a binding Old-World High Seat Grand Conclave aboard La Couronne at Tybee Lazaretto Quarantine Dock for Tuesday, Nov 10, 2026 at 6:00 AM dawn (6.3 hours from 11:42 PM). Registrar Owen Gallagher and Attorney Arthur Pendelton are held there under 'Protective Diplomatic Escort', Celeste stands stripped of Geneva Envoy immunity, and Katarina must answer Prague's High Seat with zero escape kits remaining.",
      "exceptions": [
        "Collapses Prague's High Seat prosecution and strips Arch-Prefect Kral and Viktor Novak of authority immediately if Helena's infrared proof on the reverse of Katarina's 1712 counter-alibi medallion is authenticated on open High Conclave record before a neutral quorum",
        "Triggers immediate lethal High Seat execution against both Katarina and rogue envoy Celeste—and permanent diplomatic sequestration of Owen and Arthur—if Katarina fails to appear at Tybee Lazaretto Dock by Tuesday 6:00 AM sharp"
      ],
      "hard_invariants": [
        "Helena's 1790 Savannah Sanctuary Patent over Bull Street and Bay Street remains permanently inviolate regardless of the Tybee verdict",
        "Magistrate Beatrice Moreau must enforce strict High Conclave evidentiary rules impartially once authentic forgery proof hits the quorum"
      ],
      "intensity_driver": "Six-hour-and-eighteen-minute overnight countdown (Monday 11:42 PM -> Tuesday 6:00 AM Dawn) driving Season 1 Finale Chunk 6"
    }
  ],
  "entities_folded_state": {
    "pc_katarina": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "factors_walk_remand_vault",
        "emotional": "ice_clear_sovereign_calm -> free_yet_braced_against_prague_high_seat",
        "disguise_active": "helena_brooch",
        "knowledge_gained": "helena_is_vervain_immune_and_cannot_be_compelled",
        "freedom_status": "lawfully_acquitted_iron_manacles_unlocked",
        "escape_routes": "vienna_passport_and_bonds_permanently_burned_on_court_record"
      }
    },
    "npc_gabriel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "forsyth_gallery",
        "age": 140,
        "role": "rival_vampire_former_lover",
        "emotional": "taut_protective_urgency -> profound_anchored_devotion",
        "knowledge_gained": "novak_used_vienna_alias_as_decoy_and_hides_barge_moldau_at_slip_four_via_nadia_kowalski",
        "social_relational": "fully_chosen_mutual_belonging_before_dawn_conclave",
        "medical_injury": "vervain_slash_closed_to_faint_silver_line"
      }
    },
    "npc_helena": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "forsyth_parlor",
        "age": 26,
        "role": "mortal_lookalike_restorer",
        "emotional": "fierce_relieved_triumph -> electric_unyielding_conviction",
        "vervain_tea_habit": true,
        "knowledge_gained": "1712_medallion_reverse_die_proves_novak_and_kral_forged_1712_purge_and_owen_arthur_held_at_tybee",
        "compulsion_status": "immune_via_vervain_tisane",
        "social_relational": "cautious_truce_with_gabriel_and_open_challenge_to_katarina"
      }
    },
    "npc_marcel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "factors_walk_remand_vault",
        "age": 34,
        "role": "mortal_antique_dealer_compelled_proxy",
        "emotional": "taut_shaken_resolve -> blunt_unforgiving_solidarity",
        "psychological_defense": "all_compulsions_expired_plus_drinking_helena_vervain",
        "social_relational": "refuses_trust_yet_allied_to_save_his_cellar_and_helena",
        "knowledge_gained": "novak_is_likely_using_old_hutchinson_island_slip_four_and_bay_street_grate_links_to_vault"
      }
    },
    "npc_celeste": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "factors_walk_remand_vault",
        "age": 420,
        "role": "ancient_hunter_envoy_antagonist",
        "emotional": "bloodied_furious_honor -> razor_predatory_focus",
        "knowledge_gained": "novak_bribed_port_office_with_1790_silver_coin_and_kowalski_handles_barge_moldau",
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
        "atmosphere": "crisp_monday_morning_war_room -> midnight_eve_of_grand_conclave_crucible"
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
        "atmosphere": "hearthlit_unarmored_intimacy -> deep_unhurried_hearth_sanctuary"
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
        "emotional": "iced_furious_judicial_alarm -> grim_iron_resolve",
        "knowledge_gained": "la_couronne_docked_upper_marshals_down_and_1790_latin_notary_line_is_critical"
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
        "location": "factors_walk_remand_vault",
        "age": 450,
        "role": "prague_hardline_inquisitor_antagonist",
        "emotional": "escaped_contempt_fugitive_holding_1712_medallion -> glacial_triumphant_cruelty",
        "knowledge_gained": "beatrice_stands_isolated_and_hollis_holds_inner_cell_key"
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
        "spatial_location": "forsyth_parlor_table_under_infrared_loupe",
        "physical_condition": "1712_medallion_reverse_proves_novak_and_kral_forged_1712_prague_purge",
        "ownership_possession": "authenticated_by_helena_infrared_scan_in_katarina_custody"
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
    },
    "factors_walk_remand_vault": {
      "entity_type": "location",
      "state": {
        "access_security": "upper_marshals_neutralized_landlines_cut_vault_isolated",
        "atmosphere": "warded_six_hour_crucible -> besieged_pre_sunset_standoff"
      }
    },
    "npc_emmett_hollis": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "factors_walk_remand_vault",
        "age": 41,
        "role": "council_deputy_marshal_prague_retainer",
        "emotional": "wary_concealed_tension -> prickly_armorer_righteousness",
        "knowledge_gained": "katarina_knows_novak_bought_his_lower_vault_shift",
        "psychological_defense": "compelled_two_key_protocol_pride_intact"
      }
    },
    "npc_nadia_kowalski": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "factors_walk_remand_vault",
        "age": 33,
        "role": "prague_retained_charleston_consular_courier",
        "emotional": "smug_mercenary_poise -> brisk_consular_self_protection",
        "knowledge_gained": "served_sunset_boarding_docket_on_katarina_under_moreau_witness",
        "psychological_defense": "compelled_geneva_cross_check_protocol_pride_intact"
      }
    },
    "obj_sunset_boarding_docket": {
      "entity_type": "object",
      "state": {
        "spatial_location": "factors_walk_remand_vault_bars",
        "physical_condition": "prague_consular_seal_plus_1712_medallion_charcoal_rubbing",
        "ownership_possession": "presented_by_nadia_kowalski_verified_by_moreau"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_gabriel": {
      "knows": [
        "They have six hours and eighteen minutes until Tuesday 6:00 AM Dawn at Tybee Lazaretto Dock",
        "Owen Gallagher and Arthur Pendelton are held under diplomatic escort while Helena holds proof that Král and Novak forged 1712"
      ],
      "falsely_believes": [
        "Their tight six-person coalition inside Forsyth Square can out-think Král before sunrise"
      ],
      "hides": [
        "Quiet unbreakable certainty standing beside Katarina with zero masks left between them"
      ],
      "must_not_know": [
        "Whether Král already ordered La Couronne's anchors ready to weigh at 6:05 AM"
      ]
    },
    "npc_helena": {
      "knows": [
        "The reverse of Katarina's 1712 medallion proves Novak and Arch-Prefect Král forged the 1712 Prague purge ledger",
        "Owen Gallagher and Arthur Pendelton are being held at Tybee Lazaretto Dock as leverage",
        "Her 1790 Sanctuary Patent over Bull Street and Bay Street stays permanently inviolate"
      ],
      "falsely_believes": [
        "Bringing her portable infrared rig straight onto Tybee Lazaretto Dock alongside Beatrice gives them an unbeatable evidentiary knockout"
      ],
      "hides": [
        "Cold anger at Novak dragging Arthur Pendelton and Owen Gallagher back into harm's way after Katarina freed them cleanly"
      ],
      "must_not_know": [
        "Novak plans to challenge the admissibility of mortal digital conservation scans at the dawn quorum"
      ]
    },
    "npc_marcel": {
      "knows": [
        "Owen Gallagher and Arthur Pendelton are detained at Tybee Dock with Celeste's stolen signet",
        "Helena's infrared scan just cracked the entire 1712 Prague lie wide open"
      ],
      "falsely_believes": [
        "His antique provenance calibration gauges can physically verify Helena's infrared chisel measurement without relying on digital screens"
      ],
      "hides": [
        "Stubborn pride standing beside Helena, Raymond, and Katarina when Savannah's own are threatened"
      ],
      "must_not_know": [
        "Král has twelve High Seat blades stationed aboard La Couronne"
      ]
    },
    "npc_celeste": {
      "knows": [
        "Her Geneva desk lines are locked out and her gold Geneva Envoy Signet sits in Král's hands at Tybee Dock",
        "Helena's infrared proof directly implicates Arch-Prefect Ludvik Král in forging the 1712 Prague purge"
      ],
      "falsely_believes": [
        "Breaking Král's 1712 forgery at dawn will restore her Geneva signet and purge Prague's hardliners permanently"
      ],
      "hides": [
        "Grim fierce satisfaction realizing she remembers the exact 1712 Prague witness name needed to corroborate Helena's infrared scar"
      ],
      "must_not_know": [
        "Which High Seat juror aboard La Couronne is secretly loyal to Geneva's moderate faction"
      ]
    },
    "npc_raymond_cleary": {
      "knows": [
        "Viktor Novak personally slipped the Tybee photograph under Forsyth Square's loose brass threshold plate",
        "Owen Gallagher and Arthur Pendelton are held at Tybee Lazaretto Dock"
      ],
      "falsely_believes": [
        "His old Savannah harbor concierge contacts can quietly charter a second fast boat off Thunderbolt Wharf before five o'clock"
      ],
      "hides": [
        "Proud steady nerve realizing he has come full circle from terrified pawn at that exact brass plate to trusted ally"
      ],
      "must_not_know": [
        "How lethal an Old-World High Seat Grand Conclave becomes if blades come out"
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
        "Arch-Prefect Ludvik Král convened a binding 6:00 AM Dawn Grand Conclave at Tybee Lazaretto Dock",
        "Owen Gallagher and Arthur Pendelton are held there under Prague Diplomatic Escort",
        "Helena's infrared loupe exposed matching twin-tower forgery marks on the reverse of Katarina's 1712 medallion implicating both Novak and Král"
      ],
      "falsely_believes": [
        "Presenting Helena's infrared proof cleanly inside the Conclave quorum will compel Král's own High Seat assessors to halt execution peacefully"
      ],
      "hides": [
        "Tremendous quiet judicial resolve—if that forgery mark authenticates under neutral glass, she will personally indict Arch-Prefect Král on Tybee stone"
      ],
      "must_not_know": [
        "How many armed Prague High Seat blades Král concealed below La Couronne's deck to silence a hostile verdict"
      ]
    },
    "npc_viktor_novak": {
      "knows": [
        "Katarina won sunset acquittal and reclaimed her 1712 counter-alibi medallion",
        "He stole Celeste's Geneva Envoy Signet and delivered Arch-Prefect Král's authentic Dawn Conclave summons"
      ],
      "falsely_believes": [
        "Nobody in Savannah has the conservation equipment to notice the hidden reverse die mark on the 1712 medallion"
      ],
      "hides": [
        "Stinging silver burn down his cheek and bitter rage at being out-engineered by a mortal restorer"
      ],
      "must_not_know": [
        "Helena is about to inspect the reverse of the 1712 medallion under infrared magnification tonight"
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
    },
    "npc_emmett_hollis": {
      "knows": [
        "His hand turned the inner lock key involuntarily when Novak spoke 'Vltava Three'",
        "Katarina is staying cleanly behind the chalk line"
      ],
      "falsely_believes": [
        "Novak is about to kill Beatrice and bury him next to cover the trail"
      ],
      "hides": [
        "Fierce desperate shock shouting to keep Katarina behind the chalk line"
      ],
      "must_not_know": [
        "Beatrice reading the 1790 Latin Notary Line will snap him free of Novak's cipher instantly"
      ]
    },
    "npc_nadia_kowalski": {
      "knows": [
        "She holds Katarina's refusal signature and Beatrice's countersigned docking receipt",
        "She meets Novak aboard Moldau at Hutchinson Island Slip Four at 5:00 PM"
      ],
      "falsely_believes": [
        "Her sudden commitment to email Registrar Gallagher a Geneva cross-check—unless paid in untraceable silver bullion—is pure sharp Charleston risk management"
      ],
      "hides": [
        "Impatience to grab her payout and leave Savannah before dusk"
      ],
      "must_not_know": [
        "Katarina just planted trg_kowalski_manifest_echo_lock on her across the bars"
      ],
      "nested_tom": [
        "Nadia thinks Beatrice Moreau simply dislikes Prague paperwork and has no idea how close Novak's barge is"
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
    },
    {
      "chunk": 5,
      "beat_range": "41-52",
      "in_world_span": "2026-11-09T12:52:00Z -> 2026-11-09T23:42:00Z",
      "summary": "Remanded inside Factors Walk Consecrated Vault under Beatrice Moreau's six-hour sunset clock, Katarina caught Prague turncoat Deputy Marshal Emmett Hollis and planted trg_hollis_vault_parity_audit with a Bay Street brass-tally signal, a 'Vltava Three' cipher flaw, and a 1790 Latin Notary override. Helena and Marcel traced Beat 12's oak frame to Novak's barge Moldau at Hutchinson Island Slip Four, while Katarina planted trg_kowalski_manifest_echo_lock on Novak's Charleston courier Nadia Kowalski. Novak's 18th-century silver coin collided with Celeste's Geneva seniority aboard Moldau as Hollis dropped his Bay Street tally and Novak breached Factors Walk invoking 'Vltava Three.' Holding her chalk line, Katarina had Beatrice roar the 1790 Latin line as Gabriel, Celeste, and Helena smashed through the storm drain and entered Katarina's 1712 medallion at 6:35 PM for full acquittal, dissolving Hollis's trigger cleanly—yet Novak stripped Celeste's Geneva signet and delivered Arch-Prefect Ludvik Kral's Dawn Grand Conclave summons. After an unguarded hearthlit night with Gabriel beside the 1919 letter, Novak slid a Tybee ransom photo of Owen Gallagher and Arthur Pendelton under Beat 6's brass sill as Helena's infrared scan proved Kral and Novak forged the 1712 Prague purge themselves."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 47,
      "timestamp": "2026-11-09T17:22:00Z",
      "scene_title": "The Silver Coin and the Brass Tally",
      "player_input": "Advance eighty-four minutes to Monday dusk at 5:22 PM, seventy-four minutes before sunset, as a black-coated Prague courier hammers the upper turnstile waving an early transfer writ and Emmett Hollis's two-key parity trigger fires live, sending a heavy brass vault tally token clinking cleanly through the Bay Street street grate onto the rain-slick cobbles above my cell. Moving beneath the high barred street grate inside my chalk perimeter three minutes later when Helena's sharp whisper drops through the iron mesh beside Raymond Cleary's umbrella, I listen closely to what just collided aboard Novak's barge Moldau so we can brace for Novak's real target before sundown.",
      "clean_script": "INT. FACTORS WALK CONSECRATED REMAND VAULT - DUSK (MONDAY, 5:22 PM)\n\nCLANG! Upstairs, iron rattles sharply against the turnstile. Emmett Hollis strides straight up to the high drainage ledge beside Beatrice's lantern, shouting up the limestone shaft while his boot heel cleanly flicks a heavy brass vault tally token through the Bay Street street grate overhead.\n\nHOLLIS\nTell that Prague runner upstairs I do not care what black wax he waves at five-twenty! Two-key parity check right in front of Magistrate Moreau, or nobody touches my lower gate before sundown! Magistrate, I am heading up the steps to log his courier badge!\n\nBeatrice sweeps rapidly up the limestone stairs behind Hollis to confront the Prague runner. Seconds later, rain drips cleanly past a black umbrella tilted low over the high Bay Street street grate, where Helena crouches tight against the wet iron mesh clutching the dropped brass tally token while Raymond Cleary watches the alley corner.\n\nHELENA\nKatarina! Keep your head low, Raymond is covering the alley under his umbrella and I have the brass tally token straight off the cobbles! Gabriel just called me from Hutchinson Island Slip Four two minutes ago, and listen fast because we have a disaster coming straight down this street.\nYour courier Nadia Kowalski met Novak aboard Moldau at five sharp. Novak dropped an eighteenth-century silver coin right into her palm to make her strike a match to the barge manifest, at the exact second Celeste stepped onto the gangplank pulling Geneva Envoy Seniority!\n\nRaymond leans half an inch closer to the iron grating, his sharp concierge voice calm and dry over the rain.\n\nRAYMOND\nPoor woman froze dead between burning paper and handing over keys, Miss Katarina. Celeste snatched the barge key right out of her fist while Gabriel kicked the cabin door wide. Only Viktor Novak was already gone. Left vervain-smoke canisters wired to the hatch hinges and took four Prague blades straight back across the river channel.\n\nHelena presses her glowing phone screen briefly against the wet iron grille showing Owen Gallagher's emergency radar line.\n\nHELENA\nMoldau was a timed trap to pull Gabriel and Celeste across the water, Katarina! Novak is coming straight here to Factors Walk Remand Vault with your 1712 medallion before six thirty-six! Gabriel and Celeste are burning full throttle back across the river through the fog, yet the tide is hard against them. Do not let Beatrice's guards open that cell door early, whatever Novak shouts!"
    },
    {
      "beat_id": 48,
      "timestamp": "2026-11-09T17:58:00Z",
      "scene_title": "Thirty-Eight Minutes to Sundown",
      "player_input": "Telling Helena and Raymond cleanly through the grate to get off the open street immediately, link up with Marcel's storm-drain key, and meet Gabriel and Celeste at the wharf stairs, I advance thirty-six minutes to Monday, 5:58 PM as La Couronne's deep brass horn shudders across Factors Walk Wharf and Beatrice Moreau descends the limestone steps grim-faced with two upper marshals down to vervain smoke and her vault landlines cut. Standing calmly inside my chalk line while Emmett Hollis sweats beside the inner iron gate keys, I do not ask Beatrice to unlock my cuffs early; instead I remind her evenly of Helena's typed 1790 Savannah Sanctuary Notary Line sitting in her coat pocket and tell her plainly that if anyone tries to open my cell door before six thirty-six, she must read that exact Latin line aloud into the iron court record before a single boot crosses the sill.",
      "clean_script": "INT. FACTORS WALK CONSECRATED REMAND VAULT - DUSK (MONDAY, 5:58 PM)\n\nA massive deep-water horn vibrates straight through the limestone floor as La Couronne's running lights glide past the narrow high river slit. Magistrate Beatrice Moreau descends swiftly into the vault gripping a drawn silver marshal's blade, dark vervain soot streaked across her wool sleeve, while Emmett Hollis stands stiff and glistening beside the wrought-iron gate keys.\n\nBEATRICE\nThirty-eight minutes to sunset, Katarina. La Couronne just threw her bow lines onto Factors Walk Wharf. Two of my upper marshals dropped to vervain-smoke charges in the Factors Walk tunnel, the corridor telephone line is cut clean, and four armed Prague shadows are working the upper turnstile lock right now.\nDo not ask me to unlock your iron cuffs so you can fight beside me. You know Old-World Sovereign Contestation better than half the jurists in Geneva. If your wrists leave my remand iron or your boot crosses that white chalk line before Novak is bound or your 1712 medallion hits my ledger, your contestation collapses on the spot and Miss Helena's 1790 patent loses its shield.\n\nBeatrice pulls Helena's crisp cream index card from her breast pocket, studying the neatly copied Latin inscription under the swinging lantern.\n\nBEATRICE\nMiss Helena filed this verbatim 1790 Savannah Sanctuary Notary Line upstairs before three o'clock: 'Sub tutela portus Savannae, Bull et Bay in perpetuum.' Why on earth are you telling me to read a colonial harbor deed aloud if someone reaches for your cell lock before six thirty-six?\n\nBeside the stone arch, Emmett Hollis shifts his weight heavily onto his heels, his thumb brushing the heavy brass master key on his ring while pale mist begins seeping slowly under the upper corridor door.\n\nHOLLIS\nMagistrate, save the Latin for the appellate brief! Smoke is rolling under the top door and we have zero backup left upstairs. Give me the order to seal the outer sluice grate now before whoever blew the tunnel walks straight down these stairs!\n\nBEATRICE\nStay right where I can see both your hands, Emmett. Nobody unlocks Katarina Petrova's inner cell door before sunset without my blood on these flagstones first. And Katarina, whatever clever knot you tied inside this stone room today, pray your friends beat six thirty-six, because Prague just stepped onto the top stair."
    },
    {
      "beat_id": 49,
      "timestamp": "2026-11-09T18:24:00Z",
      "scene_title": "Vltava Three",
      "player_input": "Advance twenty-six minutes to Monday, 6:24 PM, twelve minutes before sunset, as pale vervain haze drifts down the limestone stairs and Viktor Novak enters the remand corridor flanked by two armed Prague enforcers while dangling my gleaming 1712 counter-alibi medallion between two gloved fingers. Watching Deputy Marshal Emmett Hollis's two-key parity trigger fire instinctively only to collide head-on with Novak whispering 'Vltava Three' into Hollis's eyes, I freeze dead still behind my white chalk remand line even as Hollis's shaking hand unlocks and swings my iron cell door wide open and Novak levels his silver stiletto straight toward Magistrate Moreau's throat daring me to step across the sill and void Helena's sanctuary.",
      "clean_script": "INT. FACTORS WALK CONSECRATED REMAND VAULT - DUSK (MONDAY, 6:24 PM)\n\nVervain haze curls down the limestone stair. Viktor Novak glides into the yellow lantern circle between two black-coated Prague blades, lifting Katarina's gleaming 1712 counter-alibi medallion high before Emmett Hollis's stiff, sweating face.\n\nHOLLIS\nHalt on the bottom step, Mister Novak! I do not care who dropped the upper marshals! Two-key parity rule stands in front of Magistrate Moreau until six thirty-six sharp, and nobody touches that inner gate!\n\nNovak tilts the gleaming 1712 medallion directly into the lantern beam inches from Hollis's eyes, his Prague cadence dropping to a silk whisper.\n\nNOVAK\nLook at the brass die, Emmett. Vltava Three.\n\nCLACK. Against his own stiff recoil, Hollis's right fist slams the heavy master key into the inner cell lock and wrenches Katarina's wrought-iron remand door wide open.\n\nHOLLIS\nGod damn it, Magistrate, my hand turned the bolt on its own! Stay behind your white chalk line, Miss Petrova, do not take a single step out that gate!\n\nNovak glides effortlessly past Hollis's frozen shoulder, drawing a thin vervain-slick silver stiletto toward Beatrice Moreau's raised blade while smiling straight into Katarina's open cell.\n\nNOVAK\nTwelve minutes to sundown, Beatrice, and your remand door stands wide open. Look at the delicious paradox you built yourself, Katarina! Your allies are still choking on vervain smoke over at Slip Four while your deputy opened the cage for me.\nStep one inch across that white chalk line to keep my silver out of Beatrice Moreau's throat, and Sovereign Contestation dies on the spot, stripping Miss Helena's precious 1790 sanctuary clean off Bull Street before six thirty-six. Stay inside the chalk like a polite prisoner, and I cut Beatrice down right here and carry you aboard La Couronne in iron anyway.\n\nBEATRICE\nDo not dare move a toe across that chalk, Katarina! You honored my bench; I will die on these stones before Prague breaks a Savannah sanctuary! Viktor, if you want my throat, step inside my reach!\n\nNOVAK\nGladly, Beatrice. Two blades on the outer arch, lock the stair behind me while I finish this farce. Tick, tock, Katarina. Choose your magistrate or choose your restorer's bricks."
    },
    {
      "beat_id": 50,
      "timestamp": "2026-11-09T18:35:00Z",
      "scene_title": "Sixty Seconds Before Sundown",
      "player_input": "Planting both boots rock-still behind the white chalk line inside my open cell so Sovereign Contestation holds without a hair's fracture, I lock eyes squarely with Magistrate Moreau and call aloud for her to read Helena's 1790 Savannah Sanctuary Notary Line straight into the iron court record right now. As Exception 2 snaps Emmett Hollis out of Novak's cipher to slam the outer iron gate against Novak's Prague reinforcements and Gabriel, Celeste, and Helena crash through the Bay Street drainage wall to wrench my authentic 1712 counter-alibi medallion out of Novak's glove sixty seconds before sunset, I wait until Beatrice's iron acquittal stamp unlocks my manacles cleanly before dissolving Emmett Hollis's vault trigger completely so he faces court discipline owning his own mind.",
      "clean_script": "INT. FACTORS WALK CONSECRATED REMAND VAULT - DUSK (MONDAY, 6:35 PM)\n\nSteel sparks between Beatrice and Novak. Catching Katarina's crisp call from inside the white chalk, Beatrice thrusts Helena's cream Notary card high beside her hilt.\n\nBEATRICE\nEntered on consecrated Savannah record: Sub tutela portus Savannae, Bull et Bay in perpetuum!\n\nSLAM! Hollis wrenches free of Novak's whisper and throws the outer corridor gate shut against Novak's two Prague blades. BOOM! The Bay Street storm-drain grate explodes inward as Gabriel deflects Novak's stiletto, Celeste slashes silver across Novak's cheek, and Helena wrenches the 1712 medallion onto Beatrice's iron ledger.\n\nGABRIEL\nStep off Beatrice's collar, Viktor! You left the barge rigged in vervain and still could not beat Bay Street!\n\nHELENA\nSix thirty-five sharp, Magistrate! Authentic 1712 counter-alibi medallion entered on your bench sixty seconds before sundown! Katarina never crossed one inch of your white chalk! Unlock her wrists right now!\n\nCLANG! Beatrice drops her brass acquittal seal onto the 1712 medallion; both iron remand cuffs spring cleanly open from Katarina's wrists.\n\nBEATRICE\nAcquittal entered at six thirty-five! Katarina Petrova walks free, Miss Helena's 1790 Sanctuary Patent stands untouchable forever, and Deputy Hollis, turn in your brass keys to my court!\n\nHOLLIS\nKeys are on your desk, Magistrate. My head is clear as glass now, and I will stand before your panel without a lie left in me.\n\nBleeding across his cheek, Novak rips Celeste's gold Geneva Envoy Signet off her collar, flicks a black-waxed parchment onto Beatrice's ledger, and drops into the storm drain.\n\nNOVAK\nKeep your little Savannah acquittal, Katarina! Read the black wax on Beatrice's desk! Arch-Prefect Ludvik Kral just stepped off La Couronne's gangplank onto Factors Walk Wharf! And without her Geneva signet, darling Celeste is now a rogue felon right beside you! See you at tomorrow's Grand Conclave!\n\nCELESTE\nHe tore my Geneva signet clean off my lapel! Beatrice, tell me that black twin-crown wax is a Prague forgery!\n\nBEATRICE\nIt is genuine High Seat wax, Celeste. Arch-Prefect Kral has landed in Savannah, stripped your Geneva immunity on foreign soil, and called a Final Blood Conclave at dawn. Get off this wharf right now before his dock guard seals Bay Street."
    },
    {
      "beat_id": 51,
      "timestamp": "2026-11-09T23:18:00Z",
      "scene_title": "Iron Marks and the Unburned Page",
      "player_input": "Advance three hours and ten minutes to Monday night at 9:45 PM inside the rain-quiet Forsyth Square upstairs gallery while Helena studies the recovered 1712 medallion downstairs beside Marcel and Raymond and Celeste paces the conservatory below. Seeing Gabriel's unburned 1919 New Orleans letter open beside his silver pocket watch on the writing desk exactly as he promised at River Street Exchange, I step calmly into his reach with the faint red bands of Beatrice's iron still warm around my wrists. Lifting my fingers softly along the clean line of his jaw and collar without a single clever wall left between us, I let his lips warm the reddened skin of both wrists before drawing him into a slow, deeply felt kiss beside the hearthfire, then let the night close in a crisp fade-to-black into 11:18 PM for the quiet aftermath reckoning before tomorrow's dawn.",
      "clean_script": "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (MONDAY, 9:45 PM)\n\nRain murmurs across slate eaves beside Gabriel's silver watch and open 1919 letter. Gabriel kisses the faint red iron marks along both of Katarina's wrists slowly before cupping her face.\n\nGABRIEL\nSix hours inside cold iron, Katarina, and you never once took the easy door. Look at the red line Beatrice's cuffs left on your wrist. Come closer to the fire. Let me warm your skin properly.\nI told you that 1919 page would still be waiting here tonight. No velvet distance, no spare Vienna passport hidden under the oak boards. Just your mouth warm against mine and your pulse steady right where I can feel it.\n\nHis lips meet hers with slow warmth. One hand traces her neck and collarbone while his palm gathers her waist flush against his chest, breath mingling warm along her jaw and throat.\n\nGABRIEL\nFive centuries believing control was the only thing that kept you breathing, and feel how quiet your hands are against my collar right now. Stay with me here until the rain slows.\n\nFADE OUT.\n\nFADE IN:\n\nINT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (MONDAY, 11:18 PM)\n\nLow firelight warms crumpled linen beside the hearth. Buttoning his white cuffs by the open 1919 letter, Gabriel meets Katarina's eyes steadily.\n\nGABRIEL\nEleven-eighteen, and Arch-Prefect Ludvik Kral is sitting five miles downriver waiting for sunrise. Do not dress fast just to outrun the quiet, Katarina. Tell me the plain truth before we walk downstairs to Celeste and Helena.\nYou burned your last escape kit, freed every mortal in Savannah, and stood motionless behind chalk while Novak held steel to Beatrice's throat. You proved to everyone in this house that you want a real life worth keeping instead of five hundred years of empty thrills. Only tomorrow morning Kral is not playing parlor games. When Prague's High Seat brings its full weight down at dawn, can you beat an empire without reaching back for the woman you used to be?\n\nDownstairs, the heavy brass front door knocker strikes once, sharp and cold against the midnight rain, followed immediately by Helena's urgent voice rising up the stairwell.\n\nHELENA (O.S.)\nKatarina! Gabriel! Come downstairs right now! Beatrice Moreau is on the porch, Raymond found something under our brass sill, and you need to see what my infrared loupe just pulled off the back of your 1712 medallion!"
    },
    {
      "beat_id": 52,
      "timestamp": "2026-11-09T23:42:00Z",
      "scene_title": "The Black Bell Under the Brass Sill",
      "player_input": "Descending twenty-four minutes later at 11:42 PM into the candlelit consecrated parlor beside Gabriel dressed cleanly in dark wool with zero masks and zero escape kits left anywhere on earth, I take my seat calmly at the mahogany table opposite Magistrate Beatrice Moreau, Celeste, Marcel, and Raymond Cleary. Inspecting the crimson-waxed photograph Raymond just lifted from beneath our loose Forsyth Square brass threshold plate beside Beatrice's black-ribboned iron conclave casket, I lean cleanly over Helena's portable infrared loupe to examine the hidden die mark on the back of my recovered 1712 counter-alibi medallion and lock eyes around the table as Tuesday's six-hour countdown to Arch-Prefect Ludvik Kral's Dawn Grand Conclave begins.",
      "clean_script": "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - NIGHT (MONDAY, 11:42 PM)\n\nCandles burn steady across the consecrated mahogany table. Raymond Cleary sets a damp crimson-waxed photograph straight down beside Beatrice Moreau's black-ribboned iron conclave casket, while Helena slides her sapphire brooch and 1790 brass seal beside Katarina's recovered 1712 medallion under a glowing infrared loupe.\n\nRAYMOND\nNo knock at all, Miss Katarina. Same loose brass threshold plate where I used to slide harbor carbons Saturday evening. Viktor Novak walked straight up to your consecrated porch in the rain and slipped this photograph underneath. Look closely at who is standing beside Arch-Prefect Kral at Tybee Lazaretto Dock.\n\nMarcel taps the glossy photo with grim, quiet fury.\n\nMARCEL\nRegistrar Owen Gallagher and Attorney Arthur Pendelton, both cuffed politely in overcoat sleeves under 'Prague Diplomatic Escort.' And look at what Kral is dangling in front of Owen's spectacles: Madame Celeste's stolen gold Geneva signet.\n\nBEATRICE\nSix hours and eighteen minutes until Tuesday six o'clock dawn at Tybee Lazaretto Dock, Katarina. Kral invoked High Seat Article One. Miss Helena's 1790 sanctuary stays untouchable either way, yet fail to step onto Tybee stone by sunrise and Kral declares both you and un-signeted Celeste open blood-forfeit while burying Owen and Arthur in Prague diplomatic custody.\n\nCeleste leans forward over the glowing mahogany wood, her bare un-signeted collar stark in the candlelight and her 420-year-old voice sharp as fractured glass.\n\nCELESTE\nMy Geneva desk lines are dead. Kral locked my office out before stepping off La Couronne. I have zero immunity left, Katarina, which means for the first time in four centuries you and I sink or break Prague's throne on the exact same dock. Now tell me what your restorer found on that brass.\n\nHelena pivots her glowing infrared loupe squarely over the reverse bevel of Katarina's recovered 1712 counter-alibi medallion, projecting a razor-sharp twin-tower chisel scar onto her white tablet.\n\nHELENA\nBeatrice, look at the reverse bevel under infrared. This 1712 medallion does not merely clear Katarina. It carries the exact twin-tower punch scar from Viktor Novak's 1790 Savannah die paired with Ludvik Kral's personal Prague minting mark. They forged the 1712 Prague purge ledger themselves to seize Savannah's sanctuary charter!\n\nGABRIEL\nSix hours to dawn, zero escape passports, Owen and Arthur on Tybee stone, and proof that can shatter Prague's High Seat forever. Your move, Katarina."
    }
  ]
}
```
