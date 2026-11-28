# Season 2 Launchpad Brief — *Magnolia Vault: The Velvet Alibi* (Chunk 07, Beats 65–76)

## Season 1 Settled Ledger (Beats 1–64 Complete)
- **Plot Verdict (Irreversible):** Arch-Prefect Ludvik Kral's Tuesday 6:00 AM Dawn Grand Conclave (`trg_kral_dawn_grand_conclave`) is **permanently resolved and expired**. Helena and Marcel's non-digital cold-wax negative + 1890s brass micrometer calipers (0.42mm chipped right tower) and Celeste's 1714 Hradcany Vault Three blood-oath convinced neutral Senior Assessor **Henrik Lindholm** to impeach Kral on open record. **Viktor Novak is permanently deceased** on Tybee stone by Celeste's silver rapier; **Ludvik Kral is stripped of Arch-Prefect authority and remanded in consecrated iron to Geneva**. Prague's 1712 indictment against **Katarina Petrova** is permanently vacated, and **Helena's 1790 Savannah Sanctuary Patent** over Bull Street and Bay Street is ratified in perpetuity under dual Savannah and Geneva seals.
- **Permanent Real-World Scars & Costs:** Katarina carries a permanent silver scar across her left palm (catching a Prague blade shielding Helena's wax cast) and zero European escape passports; Gabriel carries a permanent silver scar across his left ribs/forearm; Marcel wears a canvas sling for a sprained shoulder and billed Katarina $480 cash (paid in Beat 64) for his shattered 1890s mahogany caliper box; Celeste reclaimed her gold Geneva Envoy Signet from Novak's dead hand yet entered a mandatory **90-day Geneva High Council audit**.
- **Relational Truths Settled:**
  - **Katarina & Gabriel:** Honest adult partnership sealed in Wednesday daylight honoring 1919 New Orleans and 1986 Charleston, anchored by a newly cut solid brass Forsyth Square front-door key.
  - **Helena (Magnolia Vault's Sovereign Keeper):** Owns Bull Street & her sapphire brooch cleanly as Katarina's peer; zero innocent Savannah mortals remain under compulsion anywhere in Chatham County.
  - **Marcel & Raymond Cleary:** Square daylight solidarity—Marcel bolted Beat 6's loose brass porch sill permanently shut alongside Raymond, who left River Street Hotel to manage Bull & Bay Street's estate archive.
  - **Celeste:** Fierce, unsentimental rival truce (no handshake, no illusions) heading into Geneva's marble corridors.

## Active Season 2 Hooks & Triggers (2 Live Clocks @ Beat 64)
1. **`trg_vienna_directorate_audit_summons` (30 Days / 720h — Expires Dec 11, 2026):** Director **Alois Gruber** of **Vienna's Seven-House Directorate** froze Prague's western treasury and dispatched a Vienna Auditor to Savannah to investigate the **missing second half of Savannah's 1790 Founder's Ledger**. Sunlight on Beatrice's certified copy just revealed **Helena's grandmother's maiden surname pressed into the 1790 rag-paper watermark beside Vienna's seven-star crest**—meaning Helena's ancestor co-founded the 1790 Savannah Sanctuary alongside Vienna's Seven Houses!
2. **`trg_celeste_geneva_ninety_day_reckoning` (90 Days / 2160h — Expires Feb 9, 2027):** Senior Assessor **Henrik Lindholm** named **Katarina Petrova** openly on public Old-World record as both key exonerating witness and co-signatory to the 1714 Hradcany indictment in **Celeste's 90-day Geneva High Council audit**—binding Celeste's political survival and Europe's moderate bench directly to Katarina standing openly under her true name.

---

# Subagent Rollout Handoff Pack — Chunk 07

- **Scenario:** `savannah_katherine_double_life` — *Magnolia Vault: The Velvet Alibi*
- **Beat Window:** Beat `65` → Beat `76` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-11T17:55:00Z` (Wednesday, Nov 11, 2026 — 05:55 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `12` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `12` JSON beats to `chunk_07_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `08`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 64)

```json
{
  "scenario_id": "savannah_katherine_double_life",
  "next_beat_id": 65,
  "current_clock_iso": "2026-11-11T17:55:00Z",
  "current_day_label": "Wednesday, Nov 11, 2026 — 05:55 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_vienna_directorate_audit_summons",
      "name": "Vienna Seven-House Directorate 30-Day Lineage Audit",
      "status": "active",
      "targets": [
        "pc_katarina",
        "npc_helena",
        "npc_beatrice_moreau"
      ],
      "alert": "TIMER_TICKING (6.58h / 720.0h)",
      "condition": "Following Arch-Prefect Kral's impeachment and Viktor Novak's death, Director Alois Gruber of Vienna's Seven-House Directorate froze Prague's western treasury and served a formal 30-day Continental Lineage Audit on Savannah (expiring Dec 11, 2026), dispatching a Vienna Auditor to locate the missing second half of Savannah's 1790 Founder's Ledger.",
      "exceptions": [
        "Neutralizes Vienna's audit claim over Bull Street and Bay Street if Helena and Katarina uncover and authenticate the co-founder watermark proving Helena's Savannah ancestor co-authored the 1790 Charter alongside Vienna's Seven Houses",
        "Escalates into a full Continental Seven-House Trade Interdict against Savannah's harbor if Katarina flees under a false alias instead of answering under her legal name"
      ],
      "hard_invariants": [
        "Helena's ratified 1790 Sanctuary Patent over Bull Street and Bay Street remains legally inviolate under dual Savannah-Geneva seal",
        "Zero innocent Savannah mortals may be compelled without forfeiting Helena and Beatrice's alliance"
      ],
      "intensity_driver": "Thirty-day countdown (720 hours) as Vienna's Auditor prepares Atlantic passage toward Savannah for Season 2",
      "collision_warnings": [
        "pc_katarina: collides with trg_celeste_geneva_ninety_day_reckoning"
      ]
    },
    {
      "trigger_id": "trg_celeste_geneva_ninety_day_reckoning",
      "name": "Celeste's 90-Day Geneva High Council Audit & Co-Signatory Tether",
      "status": "active",
      "targets": [
        "pc_katarina",
        "npc_celeste"
      ],
      "alert": "TIMER_TICKING (6.58h / 2160.0h)",
      "condition": "Senior Assessor Henrik Lindholm opened Geneva's mandatory 90-day High Council audit on Celeste (expiring Feb 9, 2027), naming Katarina Petrova directly on public Old-World record as both key exonerating witness and co-signatory to the 1714 Hradcany indictment.",
      "exceptions": [
        "Restores Celeste's permanent Geneva voting seat and secures a formal Geneva diplomatic shield over Savannah if Katarina testifies openly under her true name before day ninety",
        "Strips Celeste permanently and hands Geneva's western desk to Vienna hardliners if Katarina disappears behind an alias or refuses appearance"
      ],
      "hard_invariants": [
        "Celeste and Katarina remain unsentimental, sharp-edged political rivals whose mutual survival now hinges on honest public standing"
      ],
      "intensity_driver": "Ninety-day Geneva tribunal docket (2160 hours) tying Celeste's fate to Katarina's unmasked name for Season 2",
      "collision_warnings": [
        "pc_katarina: collides with trg_vienna_directorate_audit_summons"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_katarina": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "forsyth_parlor",
        "emotional": "grounded_earned_daylight_peace -> unmasked_sovereign_belonging_at_home",
        "disguise_active": "none_standing_openly_as_katarina_petrova",
        "knowledge_gained": "helena_is_vervain_immune_and_cannot_be_compelled",
        "freedom_status": "fully_exonerated_prague_1712_blood_debt_permanently_vacated",
        "escape_routes": "vienna_passport_and_bonds_permanently_burned_on_court_record",
        "medical_injury": "deep_permanent_silver_slash_across_open_left_palm"
      }
    },
    "npc_gabriel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "forsyth_gallery",
        "age": 140,
        "role": "rival_vampire_former_lover",
        "emotional": "winded_fierce_devotion -> unhurried_radiant_honest_belonging",
        "knowledge_gained": "novak_used_vienna_alias_as_decoy_and_hides_barge_moldau_at_slip_four_via_nadia_kowalski",
        "social_relational": "honest_adult_partnership_sealed_with_shared_forsyth_key_honoring_1919_and_1986",
        "medical_injury": "deep_permanent_silver_rib_and_forearm_gash"
      }
    },
    "npc_helena": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "river_street_exchange",
        "age": 26,
        "role": "mortal_lookalike_restorer",
        "emotional": "grounded_sovereign_equal_warmth -> electric_astonished_curiosity",
        "vervain_tea_habit": true,
        "knowledge_gained": "1790_parchment_watermark_links_her_own_savannah_ancestor_as_co_founder_with_viennas_seven_houses",
        "compulsion_status": "immune_via_vervain_tisane",
        "social_relational": "earned_sovereign_keeper_of_magnolia_vault_and_equal_ally_to_katarina"
      }
    },
    "npc_marcel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "savannah_art_restoration_studio",
        "age": 34,
        "role": "mortal_antique_dealer_compelled_proxy",
        "emotional": "bruised_fierce_savannah_pride -> dry_unsentimental_solidarity",
        "psychological_defense": "all_compulsions_expired_plus_drinking_helena_vervain",
        "social_relational": "square_bay_street_truce_settled_in_cash_not_magic",
        "knowledge_gained": "novak_is_likely_using_old_hutchinson_island_slip_four_and_bay_street_grate_links_to_vault",
        "medical_injury": "hard_sprained_shoulder_and_shattered_1890s_mahogany_caliper_box"
      }
    },
    "npc_celeste": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "savannah_art_restoration_studio",
        "age": 420,
        "role": "ancient_hunter_envoy_antagonist",
        "emotional": "cold_bloodied_vindication -> razor_unsentimental_rival_respect",
        "knowledge_gained": "disclosed_1714_hradcany_exchequer_vault_memory_linking_kral_and_assessor_henrik_lindholm",
        "social_relational": "fierce_square_1712_blood_ledger_truce_heading_to_geneva_audit",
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
        "emotional": "raw_proud_fury_and_clarity -> serene_self_authored_purpose",
        "psychological_defense": "compulsion_expired_plus_vervain_immunity_active",
        "knowledge_gained": "celeste_threatened_evelyn_and_vervain_protects_his_mind",
        "location": "savannah_art_restoration_studio",
        "role": "bull_and_bay_street_estate_archivist_and_manager"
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
        "access_security": "loose_brass_threshold_plate_permanently_bolted_shut_front_door_open_to_chosen_circle",
        "atmosphere": "midnight_eve_of_grand_conclave_crucible -> warm_lamplit_savannah_home_at_twilight"
      }
    },
    "npc_arthur_pendelton": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "brisk_unburdened_satisfaction -> warm_steady_lowcountry_relief",
        "psychological_defense": "compulsion_expired_clean_legal_pride_intact",
        "knowledge_gained": "bull_street_and_bay_street_are_protected_by_authentic_1790_sanctuary_patent",
        "location": "tybee_lazaretto_dock"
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
        "physical_condition": "ratified_in_perpetuity_by_dual_savannah_and_geneva_high_seat_seals",
        "ownership_possession": "inviolate_permanent_custodianship_of_helena"
      }
    },
    "forsyth_gallery": {
      "entity_type": "location",
      "state": {
        "atmosphere": "deep_unhurried_hearth_sanctuary -> unguarded_scarred_home_without_clocks"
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
        "emotional": "fierce_uncompelled_edinburgh_resolve -> brisk_vindicated_triumph",
        "psychological_defense": "compulsion_expired_clean_archivist_integrity_intact",
        "knowledge_gained": "savannah_sanctuary_deeds_ratified_and_cz_smugglers_arrested_under_maritime_law",
        "location": "tybee_lazaretto_dock"
      }
    },
    "tybee_lazaretto_dock": {
      "entity_type": "location",
      "state": {
        "atmosphere": "tense_consecrated_tribunal_ground -> brazier_lit_pre_dawn_hostage_standoff"
      }
    },
    "npc_beatrice_moreau": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "grim_iron_resolve -> razor_procedural_urgency",
        "knowledge_gained": "kral_will_ban_digital_optics_under_rule_four_requiring_physical_wax_cast_and_eyewitness"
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
        "atmosphere": "rainlit_midnight_inquisitor_standoff -> sunlit_sovereign_magnolia_vault_workshop"
      }
    },
    "npc_viktor_novak": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "factors_walk_remand_vault",
        "age": 450,
        "role": "prague_hardline_inquisitor_antagonist",
        "emotional": "glacial_triumphant_cruelty -> lifeless_silence",
        "knowledge_gained": "beatrice_stands_isolated_and_hollis_holds_inner_cell_key",
        "vital_status": "permanently_deceased_silver_heart_strike_on_tybee_stone"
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
        "atmosphere": "coiled_consecrated_tribunal_stage -> sunlit_continental_horizon_chambers"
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
    },
    "thunderbolt_wharf": {
      "entity_type": "location",
      "state": {
        "atmosphere": "fog_wrapped_pre_dawn_staging_ground",
        "access_security": "silent_marsh_skiff_and_tribunal_launch_ready"
      }
    },
    "obj_1712_wax_cast": {
      "entity_type": "object",
      "state": {
        "spatial_location": "tybee_conclave_evidence_slate",
        "physical_condition": "physically_measured_under_lindholm_loupe_matching_1714_hradcany_die",
        "ownership_possession": "entered_into_official_high_conclave_article_seven_record"
      }
    },
    "npc_jiri_horak": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "tybee_lazaretto_dock",
        "age": 47,
        "role": "prague_wardroom_steward_and_quartermaster",
        "emotional": "crisp_obsessive_manifest_pride -> fierce_clear_headed_bohemian_defiance",
        "psychological_defense": "compulsion_dissolved_cleanly_mortal_conscience_fully_restored"
      }
    },
    "npc_ludvik_kral": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "tybee_lazaretto_dock",
        "age": 610,
        "role": "prague_high_seat_arch_prefect_antagonist",
        "emotional": "venomous_cornered_glacial_fury -> chilling_defeated_malice",
        "knowledge_gained": "lindholm_authenticated_his_1714_hradcany_forgery_and_celeste_swore_blood_oath",
        "freedom_status": "stripped_of_arch_prefect_authority_and_bound_in_consecrated_iron"
      }
    },
    "npc_henrik_lindholm": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "tybee_lazaretto_dock",
        "age": 310,
        "role": "geneva_moderate_high_seat_senior_assessor",
        "emotional": "sharp_watchful_scrutiny -> chilled_devastated_judicial_clarity",
        "knowledge_gained": "authenticated_1714_hradcany_chipped_exchequer_die_proving_kral_and_novak_forged_1712_purge"
      }
    },
    "obj_forsyth_brass_key": {
      "entity_type": "object",
      "state": {
        "spatial_location": "forsyth_gallery_writing_desk_beside_1919_letter",
        "physical_condition": "newly_cut_solid_brass_front_door_key",
        "ownership_possession": "given_freely_by_gabriel_to_katarina_with_zero_debt"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_gabriel": {
      "knows": [
        "Katarina paid Marcel's $480 cash receipt, holds her solid brass Forsyth Square key, and steps inside under her true name",
        "Vienna's 30-day audit and Geneva's 90-day Celeste hearing lie ahead for Season 2"
      ],
      "falsely_believes": [
        "They get at least one clean quiet evening around the parlor table before Vienna's first European messenger hits the Savannah docks"
      ],
      "hides": [
        "Quiet, complete joy closing his silver pocket watch cleanly as the twilight bells ring six"
      ],
      "must_not_know": [
        "Director Alois Gruber in Vienna already booked a private Atlantic berth under an unexpected familiar surname"
      ]
    },
    "npc_helena": {
      "knows": [
        "Her sapphire brooch belongs permanently on her collar and her 1790 patent stands inviolate forever",
        "Her ancestor's surname sits watermarked beside Vienna's seven-star crest inside the 1790 charter"
      ],
      "falsely_believes": [
        "Comparing her Bull Street attic papers against the 1790 watermark tonight will quickly explain her ancestor's deal with Vienna"
      ],
      "hides": [
        "Warm genuine sisterly pride watching Katarina step into warm lamplight with zero armor left"
      ],
      "must_not_know": [
        "What dark secret her 1790 ancestor locked inside the missing second page of the Founder's Ledger"
      ]
    },
    "npc_marcel": {
      "knows": [
        "Katarina paid his $480 cash bill down to exact twenties and Beat 6's loose brass sill is permanently bolted tight",
        "Bill Evans plays cleanly inside Forsyth parlor with zero compulsion attached to a single note"
      ],
      "falsely_believes": [
        "His involvement in European intrigue is mostly over now that Bay Street is safe and bolted"
      ],
      "hides": [
        "Quiet warm satisfaction knowing he is staying for dinner and tea inside this house by free choice"
      ],
      "must_not_know": [
        "Vienna's missing 1790 second page directly references his Bay Street cellar's original 1790 foundation vault"
      ]
    },
    "npc_celeste": {
      "knows": [
        "Her 1712 blood ledger with Katarina is settled square and her gold signet sits back on her silk lapel",
        "Vienna's Seven-House Directorate sat behind Ludvik Kral's western treasury"
      ],
      "falsely_believes": [
        "She can weather Geneva's 90-day audit without begging Katarina for testimony"
      ],
      "hides": [
        "Fierce unsentimental respect—the first genuine peer regard she has felt in four centuries"
      ],
      "must_not_know": [
        "Henrik Lindholm already issued a formal Geneva notice binding Katarina Petrova as her key exonerating co-signatory"
      ]
    },
    "npc_raymond_cleary": {
      "knows": [
        "He stood on this exact brass sill five days earlier as a frightened compelled pawn and now stands here free owning his career",
        "The brass screws hold solid and hot tea waits inside the warm parlor"
      ],
      "falsely_believes": [
        "His archive work on Bull and Bay Street will stay peaceful local bookkeeping"
      ],
      "hides": [
        "Deep quiet gratitude hearing Savannah's six o'clock bells ring clear over Forsyth Park"
      ],
      "must_not_know": [
        "His meticulous hotel concierge memory will become vital when Vienna's Auditor checks into River Street Hotel in Season 2"
      ]
    },
    "npc_arthur_pendelton": {
      "knows": [
        "Katarina walked straight into danger to bring him and Owen home unharmed",
        "Helena's Bull Street studio and Marcel's Bay Street cellar are safe in perpetuity"
      ],
      "falsely_believes": [
        "Katarina is simply a remarkably formidable European art heiress with dangerous old enemies"
      ],
      "hides": [
        "Quiet Southern gratitude watching Helena wrap Katarina's hurt hand"
      ],
      "must_not_know": [
        "Vampires or supernatural blood-oaths exist"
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
        "Helena's 1790 deeds are permanently protected and the Czech shipping racketeers are in custody",
        "Quartermaster Horak earned his personal commendation for freeing them"
      ],
      "falsely_believes": [
        "The entire terrifying night was an international maritime smuggling conspiracy broken by Beatrice Moreau"
      ],
      "hides": [
        "Warm genuine affection for Arthur Pendelton after facing armed thugs side by side"
      ],
      "must_not_know": [
        "Vampires, immortal tribunals, or mind-control triggers were ever involved"
      ]
    },
    "npc_beatrice_moreau": {
      "knows": [
        "Director Alois Gruber of Vienna's Seven-House Directorate issued a 30-day Continental Lineage Audit over Savannah's missing 1790 second page",
        "Henrik Lindholm named Katarina Petrova openly as co-signatory in Celeste's 90-day Geneva audit",
        "Helena's ancestor watermarked the 1790 parchment alongside Vienna's seven-star crest"
      ],
      "falsely_believes": [
        "Savannah still has thirty full quiet days before Vienna's Auditor physically steps ashore"
      ],
      "hides": [
        "Quiet steely pride knowing Savannah's coalition is finally strong enough to face Vienna openly"
      ],
      "must_not_know": [
        "Which of Vienna's Seven Houses secretly co-signed the 1790 Sanctuary Charter with Helena's ancestor"
      ]
    },
    "npc_viktor_novak": {
      "knows": [
        "Horak defied his gold signet and freed Owen and Arthur straight onto Tybee stone",
        "Gabriel just surged onto the dock blocking the gangplank base"
      ],
      "falsely_believes": [
        "If he destroys Helena's cold-wax cast and 1712 medallion right now, Henrik Lindholm loses physical proof and Kral's blades win the morning"
      ],
      "hides": [
        "Blazing murderous panic realizing his entire 300-year Prague empire is collapsing in four minutes"
      ],
      "must_not_know": [
        "Celeste is already flanking his blind side with a drawn silver rapier aiming straight for his chest"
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
    },
    "npc_jiri_horak": {
      "knows": [
        "His head cleared completely the instant Owen Gallagher shouted 'Scot-1790-Four'",
        "Viktor Novak drew a silver blade on two unarmed civilians and threatened his throat",
        "He shoved Owen and Arthur safely into Raymond's arms and threw the gangplank pin into the river"
      ],
      "falsely_believes": [
        "He merely shook off panic at the exact right moment to do his duty as a decent sailor"
      ],
      "hides": [
        "Fierce stubborn relief watching both old gentlemen reach solid stone"
      ],
      "must_not_know": [
        "Katarina had ever planted a supernatural six-bell rule on him"
      ]
    },
    "npc_ludvik_kral": {
      "knows": [
        "Viktor Novak is permanently dead on Tybee stone",
        "He is stripped of Arch-Prefect authority and bound in Beatrice's consecrated iron",
        "Vienna's Seven-House Directorate still holds the missing half of Savannah's 1790 Founder's Ledger"
      ],
      "falsely_believes": [
        "Vienna's Directorate will crush Katarina within thirty days where Prague failed"
      ],
      "hides": [
        "Cold spite watching Katarina wrap Helena's scarf around her permanently scarred palm"
      ],
      "must_not_know": [
        "Helena's own Savannah ancestor watermarked that exact 1790 Founder's Charter"
      ]
    },
    "npc_henrik_lindholm": {
      "knows": [
        "Katarina Petrova stood under her real name and bled to defend genuine physical proof",
        "He needs Katarina's open signature during Celeste's upcoming 90-day Geneva audit"
      ],
      "falsely_believes": [
        "Kral's Vienna remark was merely bitter parting bluster"
      ],
      "hides": [
        "Genuine respect for Beatrice Moreau and Helena's Savannah craftsmanship"
      ],
      "must_not_know": [
        "Director Alois Gruber in Vienna is already auditing Savannah's missing 1790 second page"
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
    },
    {
      "chunk": 6,
      "beat_range": "53-64",
      "in_world_span": "2026-11-10T00:15:00Z -> 2026-11-11T17:55:00Z",
      "summary": "Facing Arch-Prefect Ludvik Kral's Rule Four digital ban, Marcel and Helena cast a non-digital cold-wax negative measured by 1890s brass micrometer calipers while Celeste pledged 1714 Hradcany blood-oath naming neutral Senior Assessor Henrik Lindholm. At 5:10 AM on Tybee Lazaretto Dock, Katarina planted a self-dissolving six-bell roll-call trigger strictly on Prague jailer Jiri Horak. When Lindholm authenticated the 0.42mm forged chisel scar and Kral launched an armed coup at 6:00 AM dawn, Owen Gallagher's 'Scot-1790-Four' code freed Horak's mind to rescue both hostages. Through permanent silver scars on Katarina's palm and Gabriel's ribs and Marcel's shattered caliper box, Celeste killed Viktor Novak and Beatrice's flare chained Kral, expiring Kral's Dawn Conclave and ratifying Helena's 1790 patent forever. After settling Bull Street and sharing an unguarded night and honest morning house key with Gabriel, Vienna's 30-day audit, Helena's seven-star ancestor watermark, and Celeste's 90-day Geneva docket launched Season 2 as Katarina stepped unmasked across Forsyth's bolted brass sill."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 59,
      "timestamp": "2026-11-10T06:04:00Z",
      "scene_title": "The Blood Price on Tybee Stone",
      "player_input": "Advancing four brutal minutes to Tuesday, 6:04 AM as full sunrise breaks across Tybee Lazaretto Dock, I throw myself straight across Helena's evidence slate without hesitation, catching a Prague guard's lunging silver edge directly across my open left palm to wrench the blade out of his grip before it can shatter the cold-wax negative. Holding the line beside Marcel as he tackles a second Prague blade clean off the timber pilings into the salt marsh at the cost of his shoulder and his shattered mahogany caliper box, I watch Gabriel lock Viktor Novak's wrist through a deep silver rib wound so Celeste can drive her rapier cleanly through Novak's heart and tear her gold Geneva signet back off his cooling hand, just as Beatrice's crimson maritime flare erupts overhead bringing Port Authority sirens across the channel straight onto Arch-Prefect Ludvik Kral.",
      "clean_script": "EXT. TYBEE LAZARETTO QUARANTINE DOCK - SUNRISE (TUESDAY, 6:04 AM)\n\nA red maritime flare splits the golden sky as sirens wail. Katarina catches silver across her open left palm saving Helena's wax cast while Marcel tackles a guard off the timber, shattering his 1890s box.\n\nGabriel presses stained linen to a deep silver rib gash as Novak falls lifeless and Celeste pulls her gold signet from Novak's fist.\n\nCELESTE\nFour hundred and fifty years of Prague arrogance finished in four minutes on Georgia limestone. Keep breathing on that bollard, Gabriel; that rib cut went deep enough to scar through next century, and my signet feels far heavier back inside my own glove.\n\nGABRIEL\nSave the medical chart, Celeste. I held his wrist straight long enough for your silver to find his heart, and Novak is never laying a finger on Savannah again. Katarina, let Helena tie that scarf tight over your left palm right now.\n\nHELENA\nKatarina, your left palm is split straight across the lifeline, hold still while I knot my silk scarf around it! Marcel, stop grinning in the marsh mud and hold your sprained shoulder quiet; Raymond has Owen and Arthur safe behind the stone wall and my cold-wax cast is completely unbroken!\n\nMARCEL\nMy grandfather's 1890s mahogany box is firewood, Helena, yet Prague's hitter is swallowing salt mud and our wax proof survived without a scratch. Worth every bruise.\n\nHenrik Lindholm steps before Beatrice's bench as Port Authority floodlights sweep the quay.\n\nLINDHOLM\nDrop your cane, Ludvik. Viktor Novak lies dead in lawful self-defense, Beatrice's maritime cutters are three hundred yards off your bow, and your guard just surrendered rather than expose Europe to Georgia daylight. Madame Celeste, Geneva restores your desk only after a strict ninety-day High Council audit over your Savannah warrant breach.\n\nChained in consecrated iron, Arch-Prefect Ludvik Kral locks eyes onto Katarina's bleeding palm.\n\nKRAL\nWell struck, Katarina Petrova. You killed Prague's western inquisitor and broke my chair in front of Henrik Lindholm. Enjoy that fresh silver scar across your palm while you can. Wait until Vienna's Seven-House Directorate discovers what Viktor Novak buried inside the missing second half of Savannah's 1790 Founder's Ledger before he died."
    },
    {
      "beat_id": 60,
      "timestamp": "2026-11-10T06:28:00Z",
      "scene_title": "The Seal on Open Record",
      "player_input": "Advance twenty-four minutes to Tuesday morning at 6:28 AM in full golden sunlight across Tybee Lazaretto Dock, as Savannah Port Authority cutters hold respectfully outside the quarantine buoy and shackled Ludvik Kral sits aboard La Couronne's Geneva extradition launch under Senior Assessor Henrik Lindholm's seal. Standing calmly beside Gabriel, whose stitched rib bandage darkens his open shirt cuff, and pressing Helena's silk scarf over my scarred left palm, I watch Magistrate Beatrice Moreau and Henrik Lindholm jointly stamp the High Seat Acquittal and Impeachment Decree, permanently vacating Prague's 1712 forgery, ratifying Helena's 1790 Savannah Sanctuary Patent in perpetuity, closing Arch-Prefect Kral's Dawn Conclave clock forever, and letting Owen Gallagher and Arthur Pendelton step cleanly onto the sunlit quay as free men.",
      "clean_script": "EXT. TYBEE LAZARETTO QUARANTINE DOCK - MORNING (TUESDAY, 6:28 AM)\n\nClear amber sun warms wet limestone as Port Authority patrol boats idle beyond the channel marker. Beatrice Moreau and Henrik Lindholm press dual brass seals straight onto the open iron ledger while manacled Ludvik Kral watches silently from La Couronne's remand launch.\n\nBEATRICE\nEntered at six twenty-eight sharp under dual Savannah and Geneva High Seat seals. Prague's 1712 blood-debt indictment against Katarina Petrova is permanently vacated as proven Hradcany forgery. Viktor Novak is logged deceased in lawful self-defense, Ludvik Kral stands stripped of Arch-Prefect rank and remanded to Geneva in consecrated iron, and Miss Helena's 1790 Sanctuary Patent over Bull Street and Bay Street is ratified in perpetuity across every Old-World court.\n\nLINDHOLM\nMy seal sits beside Magistrate Moreau's, Katarina Petrova. Keep your scarred palm clean and stay in Savannah where Geneva can find your real name. When Madame Celeste's ninety-day High Council audit opens, Europe will expect your signature beside mine.\n\nLimping neatly up the sunlit stone beside Raymond Cleary and bruised Marcel, Owen Gallagher adjusts his crooked spectacles and shakes Arthur Pendelton's hand warmly before glaring one last time toward La Couronne's stern.\n\nOWEN\nThere sits my clean Edinburgh signature on the maritime release, Magistrate! Quartermaster Horak gets a commendation for throwing that gangplank pin in the mud, and those rogue Czech shipping racketeers can rot in Geneva custody. Arthur, I am buying you the oldest single malt on Broughton Street the moment we shower off this harbor fog.\n\nARTHUR\nMake it a double, Owen, right after I check Miss Helena's studio locks myself. Miss Katarina, I do not pretend to understand half the European ghosts chasing you into Chatham County, yet you walked straight into daylight for two old men today. Savannah remembers things like that.\n\nGabriel shifts slowly off the stone bollard, resting his warm fingers lightly against Katarina's uninjured right wrist as La Couronne's extradition launch pulls out into the morning glare.\n\nGABRIEL\nNo bells left ticking, no passports buried under the boards, and zero compelled minds between Tybee Light and Forsyth Park. Come on, Katarina. Let us get Marcel's shoulder into a sling, let Helena open her shutters to real sun, and go home."
    },
    {
      "beat_id": 61,
      "timestamp": "2026-11-10T16:30:00Z",
      "scene_title": "The Ledger Between Equals",
      "player_input": "Advance ten hours to Tuesday late afternoon at 4:30 PM as warm amber sunlight pours through the wide open shutters of Helena's Bull Street restoration studio. Wearing clean dark wool with neat linen gauze bandaged across my left palm, I set the now-dead 1712 Prague medallion quietly onto Helena's oak bench beside the ratified 1790 brass seal and accept Marcel's dry Bay Street receipt and Raymond's news without a shred of condescension. Stepping outside onto the sunlit brick courtyard steps five minutes later where Celeste waits beside her airport town car with her gold Geneva signet pinned back onto fresh black silk, I meet her sharp stare cleanly to settle our four-century ledger before her seven o'clock Geneva flight.",
      "clean_script": "INT. BULL STREET ART RESTORATION STUDIO - LATE AFTERNOON (TUESDAY, 4:30 PM)\n\nAfternoon sun warms Helena's worktable, the ratified 1790 seal, Marcel's canvas sling, and Raymond's fresh rosemary scones.\n\nHELENA\nKeep your 1712 medallion in your own pocket, Katarina; it is just old brass now, not a noose around your neck. The sapphire brooch stays pinned right here on my apron where it belonged Friday night. Bull Street and Bay Street belong to the living, to real craft, and to honest daylight. You are welcome at this worktable any afternoon you walk through the front door under your own name with zero disguises and zero puppets.\n\nMarcel slides a crisp hand-written Bay Street invoice across the oak tabletop with his good hand.\n\nMARCEL\nFour hundred eighty dollars flat for my grandfather's shattered 1890s mahogany caliper box, payable in cash, not magic, and zero sentimental hugs. Pay me before Friday and we call Bay Street square from here to next century. Drink your tea before it gets bitter.\n\nRAYMOND\nRoofing crew finishes my mother's eaves Thursday morning, Miss Katarina, and I handed in my River Street Hotel night badge at noon. Miss Helena and Marcel hired me to run the Bull and Bay Street estate archives clean in daylight. Feels good owning every hour on my own watch.\n\nEXT. BULL STREET COURTYARD GATE - LATE AFTERNOON (TUESDAY, 4:35 PM)\n\nBeside her town car, Celeste wears her reclaimed gold signet over silk, flicking lint off her sleeve past Katarina's offered hand.\n\nCELESTE\nDo not offer me a warm handshake, Katarina, we are far too old for provincial theater. We are square on 1712, Viktor Novak is cold earth, and you owe me zero gratitude for bleeding in front of your restorer. My flight to Geneva lifts at seven sharp so Henrik Lindholm's committee can dissect my Savannah paperwork for ninety tedious days.\nJust remember one plain truth while you play homeowner on Forsyth Square. Ludvik Kral was never the architect of Vienna's Seven-House Directorate; he was merely their western treasurer. When Vienna opens the missing second half of Savannah's 1790 ledger, I will not be the one knocking politely at your brass sill. Stay sharp, Katarina Petrova."
    },
    {
      "beat_id": 62,
      "timestamp": "2026-11-11T06:45:00Z",
      "scene_title": "Skin Warmth and the Honest Morning",
      "player_input": "Advance five hours and forty-five minutes to Tuesday night at 10:15 PM inside the warm hearthlit Forsyth Square upstairs gallery, where zero clocks tick and fresh white gauze wraps both my scarred left palm and Gabriel's stitched ribs. Meeting him evenly beside the open hearth without a single velvet wall or clever alibi left between us, I slide my uninjured right fingers gently along the warm line of his jaw and unbuttoned collar, welcoming his unhurried caress along my waist, neck, and collarbone as our lips meet in slow, unguarded warmth and mingled breath, before letting the night close in a crisp fade-to-black straight into Wednesday morning at 6:45 AM for honest daylight terms between two equals honoring both 1919 New Orleans and 1986 Charleston.",
      "clean_script": "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (TUESDAY, 10:15 PM)\n\nHearthfire warms cedar boards beside Gabriel's silver pocket watch and folded 1919 letter. Gabriel cups Katarina's jaw gently with both warm palms, brushing slow kisses along her lips, throat, and collarbone while her uninjured fingers trace his unbuttoned collar.\n\nGABRIEL\nListen to how quiet Savannah gets when nobody is chasing you down a wharf, Katarina. Easy on my left side, let me lift that wool sleeve clear of your bandaged hand. Your skin is warm right here along your neck, and your breath is slow against my collarbone for the first time in five nights.\nCome closer into my reach. No game of who blinks first, no leverage tucked behind a kiss. Just your mouth warm on mine, my hand steady against your waist, and zero reason to look toward the door before sunrise.\n\nSilk slips softly off her shoulders in golden firelight as his lips linger slow along her cheek and jaw, palms caressing her ribs and spine in unhurried, unguarded closeness.\n\nGABRIEL\nFive hundred years wearing velvet like iron plate, and look how effortlessly you meet me when every wall drops. Stay right here in the warmth with me tonight, Katarina.\n\nFADE OUT.\n\nFADE IN:\n\nINT. FORSYTH SQUARE UPSTAIRS GALLERY - MORNING (WEDNESDAY, 6:45 AM)\n\nPale Wednesday dawn slants across rumpled linen and two steaming coffee mugs. Shirt unbuttoned over fresh white rib gauze, Gabriel slides a bright newly cut brass house key beside the 1919 letter.\n\nGABRIEL\nMorning, Katarina. Coffee is dark enough to wake half of Chatham County, and before we walk down to Beatrice Moreau's chambers at eleven-twenty, let us put our real terms on the table in clean daylight.\nI am not asking you to wake up a saint after five centuries, and I will never pretend 1919 New Orleans or 1986 Charleston did not leave real ghosts between us. You will still get tempted to reach for a clever shortcut when Europe comes knocking, and when you do, I am going to argue straight across the kitchen table instead of walking out into the rain.\nThat brass key beside the 1919 page opens Forsyth Square's front door, zero conditions, zero blood debts, zero packed suitcases under the floorboards. Stay because you want a real life here beside me, Katarina, not because you ran out of trains."
    },
    {
      "beat_id": 63,
      "timestamp": "2026-11-11T11:20:00Z",
      "scene_title": "The Unburned Second Page",
      "player_input": "Closing my fingers cleanly around the solid brass Forsyth Square front-door key and tucking it deliberately into my coat pocket beside Gabriel's warmth, I advance four hours and thirty-five minutes to Wednesday morning at 11:20 AM inside Magistrate Beatrice Moreau's sunlit chambers at River Street Exchange alongside Gabriel and Helena. Accepting the final dual-seal certified copy of Savannah's 1790 Sanctuary Patent, I notice two crisp foreign wax seals laid neatly across Beatrice's oak blotter, silver seven-star Vienna wax and white Geneva diplomatic linen, and ask Beatrice straight what Ludvik Kral's fall just woke up across Europe while Helena holds the certified 1790 parchment up to the bright river window.",
      "clean_script": "INT. RIVER STREET EXCHANGE - MAGISTRATE CHAMBERS - DAY (WEDNESDAY, 11:20 AM)\n\nClear midday light pours across Beatrice Moreau's oak blotter, illuminating Helena's newly bound dual-seal 1790 Sanctuary Patent beside two crisp European envelopes: silver seven-star Vienna wax and white Geneva linen.\n\nBEATRICE\nMiss Helena's perpetual 1790 Sanctuary Patent is officially sealed in Georgia and Geneva, untouchable forever. Only breaking Prague's western chair shook two far older trees overnight, Katarina. First envelope, silver seven-star wax from Director Alois Gruber of Vienna's Seven-House Directorate. Vienna just froze Kral's Bohemian treasury and served a formal thirty-day Continental Lineage Audit on Savannah demanding the missing second page of the 1790 Founder's Ledger before December eleventh.\nSecond envelope, white linen from Senior Assessor Henrik Lindholm in Geneva. Celeste's ninety-day High Council audit opened this morning, and Henrik named Katarina Petrova openly on public record as both key exonerating witness and co-signatory to the 1714 Hradcany indictment. If you stay under your real name, Celeste keeps Geneva out of Vienna's hands; disappear behind another velvet alias, and Vienna takes Europe's western desk by winter.\n\nHolding Beatrice's certified 1790 parchment against the sunlit window, Helena freezes and taps a luminous watermark beneath the anchor fluke.\n\nHELENA\nBeatrice, Gabriel, stop talking and look through this parchment against the sun right now! Tucked right inside the 1790 rag-paper fibers beneath the anchor fluke sits a pressed watermark I never saw under cellar lamps. That is my grandmother's maiden surname stitched beside Vienna's seven-star crest! My family did not merely guard Savannah's 1790 sanctuary, Katarina; my ancestor co-founded it with someone from Vienna's Seven Houses, and whoever holds that missing second page holds the whole truth of why Bull Street and Bay Street were carved free in the first place!\n\nGABRIEL\nThirty days until Director Gruber's Vienna Auditor sails into Savannah, ninety days until Geneva calls Katarina Petrova's real name to the bench, and Helena's own bloodline sits woven straight through the missing second page. Looks like you bought a solid brass house key in Savannah at the exact right week, Katarina. Ready to finish today back on Forsyth porch before dusk?"
    },
    {
      "beat_id": 64,
      "timestamp": "2026-11-11T17:55:00Z",
      "scene_title": "The Brass Sill at Twilight",
      "player_input": "Advance six hours and thirty-five minutes to Wednesday twilight at 5:55 PM, five full days after Friday night on Forsyth balcony, as warm amber lamplight pours out across rain-washed live oaks and soft Bill Evans piano drifts cleanly from the open parlor windows. Walking up the brick porch steps beside Gabriel without a single disguise, stolen pin, or hidden passport left on earth, I count four hundred eighty dollars in crisp folded cash cleanly into Marcel's good hand beside the permanently bolted brass threshold plate, glance at Helena's own sapphire brooch gleaming openly above her 1790 watermark folio and tin of vervain tea, and lift my scarred left palm holding my solid brass front-door key as Savannah's twilight bells strike six.",
      "clean_script": "EXT. FORSYTH SQUARE TOWNHOUSE PORCH - TWILIGHT (WEDNESDAY, 5:55 PM)\n\nAmber parlor light spills across damp brick and live oaks as soft Bill Evans piano floats through open shutters. Marcel pockets Katarina's crisp folded bills with his right hand above the freshly bolted brass threshold plate while Raymond Cleary wipes a brass screwdriver clean.\n\nMARCEL\nFour hundred eighty dollars exact, right down to the twenties, and zero velvet tricks tucked between the bills. That loose brass threshold plate is bolted straight into Savannah heart-pine now, Katarina. Nobody from Prague or Vienna slips another warning note under this door without knocking first.\n\nRAYMOND\nNot a millimeter of play left in those two brass screws, Miss Katarina. Feels strange standing on this exact porch five days later owning my own hat, my own ledger, and a front-door welcome instead of sneaking harbor carbons in the dark. Kettle is boiling inside whenever you are ready.\n\nHelena steps warmly beside the open threshold, her own sapphire brooch gleaming cleanly against her linen collar while she tucks the 1790 watermark restoration folio under one arm and lifts a fresh tin of vervain tea.\n\nHELENA\nFive days ago you stood up on that balcony wearing my stolen sapphire pin trying to talk your way out of Savannah. Tonight my brooch sits right where it belongs, your real name sits clean on open record, and my ancestor's seven-star watermark is waiting on your dining table under my raking lamp. Thirty days until Vienna's Auditor docks, Katarina; ready to find out who really built this city in 1790?\n\nSavannah's church bells begin ringing six slow twilight strokes across Forsyth Park. Gabriel clicks his Beat 1 silver pocket watch smoothly shut beside the open mahogany door, glancing once from the faint silver scar across Katarina's left palm to the bright brass house key resting steady in her fingers.\n\nGABRIEL\nSix o'clock twilight, Bill Evans on the turntable with nobody's mind knotted to the groove, and a warm house full of people who chose to be here without a single trick left up your sleeve. Put away the velvet alibis for good, Katarina Petrova. Step across the brass sill and come on home."
    }
  ]
}
```
