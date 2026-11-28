# Season 2 Launchpad — *Bramwell Crossing: The Red Vervain* (Chunk 07, Beats 65–76)

## Season 1 Settled Ledger (Beats 01–64 — Finale Complete)
- **Plot Verdict (Zero Cheap Resets):**
  - **Syndicate & Bond Siege Broken:** Emergency Virginia SCC/AG injunctions stayed Piedmont Heritage's $40M default permanently after Leland Pruitt detonated Schedule C live on regional TV (Beat 57) and voluntarily turned state's witness even *after* Clara released his mind (Beat 58). Catherine Caldwell, former Sheriff Martha, Arthur Penn, Ray Dillard, Caleb Doyle, and Toby Renfro are all under felony state/federal indictment.
  - **Permanent Material & Personal Costs:** Halvorsen Manor irrevocably deeded all **312 Mill Creek timber acres** into the Bramwell Municipal Waterworks & School Endowment Trust (Beats 58 & 60), permanently securing the town's water and schools at the cost of the Halvorsen estate's timber fortune. Henrik carries a permanent silver-vervain shoulder scar worn in a canvas sling from shielding Clara at midnight (Beats 53–64). Martin Galloway's badge was reinstated early, yet he filed a formal Inspector-General complaint against Richmond's division director and accepted permanent punitive exile to the rural Blue Ridge circuit (Beats 59 & 63).
  - **Civic Leadership:** Deputy Cole Harlan is sworn **Acting Sheriff of Bramwell County** (Beat 59); Clara Reid holds permanent lawful custody of the 1864 Sanctuary Charter under Clerk Walter Hollis's 5:00 PM Vault One seal (Beat 60).
  - **Relational Truths:** Damian and unshielded Clara settled Beat 50's County-Line bruise openly and affirmed `"Close the ledger"` as permanent adult sovereignty (Beats 58, 61, 64). Henrik settled 1864's fraternal ledger and stays in Bramwell Crossing to rebuild the west portico (Beats 55 & 62). Isabel remains fiercely independent and unbought—refusing to absolve Beat 4 Creek Tavern, keeping supernatural rumors off page one purely on her own editorial authority, and chasing the James River glasshouse story on the *Chronicle*'s travel budget (Beats 60 & 63).

## Season 1 Trigger Ledger Closure
- **Explicitly Retired / Expired Season 1 Triggers:** `trg_pruitt_escrow_candor_rider` (Beat 58), `trg_evelyn_cornerstone_reid_veto` (Beat 60), `trg_deputy_vervain_blindspot` (Beat 60), `trg_penn_ledger_candor_vow` (Beat 60), `trg_isabel_silver_cufflink_tell` (Beat 60), plus earlier expired triggers (`trg_isabel_selective_amnesia`, `trg_henrik_vervain_ledger_wager`, `trg_clara_midnight_threshold_oath`, `trg_hollis_chain_of_custody_tell`). Zero coerced minds remain in Bramwell Crossing.
- **Enduring Core World/Covenant Rules (Active):** `trg_vervain_immunity_gate`, `trg_hearth_threshold_covenant`, `trg_1864_sanctuary_reciprocity_seal` (permanent zero-compulsion county law).

## Two Live Season 2 Hooks Armed for Beat 65+
1. **`trg_red_vervain_cultivar_trace` (The James River Red-Vervain Cultivar):** Virginia state botanical forensics proved the scorching November resin from Beat 52–53 is an engineered, frost-hardy hybridized red-vervain cultivar linked to an unregistered botanical glasshouse estate sixty miles east along the James River. Isabel departs Monday morning on her own dime to investigate who actually supplied Catherine Caldwell.
2. **`trg_chesapeake_charter_audit` (Eleanor Marsh's 30-Day Continental Audit):** Catherine Caldwell's felony booking tripped an automated 30-day interstate audit by **Eleanor Marsh** of Baltimore's **Chesapeake Preservation Registry** citing a *missing fourth 1864 Halvorsen seal* shipped north in December 1864—arriving in Bramwell Crossing on **December 7, 2026** (29 days from Beat 64).

---

# Subagent Rollout Handoff Pack — Chunk 07

- **Scenario:** `bramwell_crossing_damon` — *Bramwell Crossing: The Red Vervain*
- **Beat Window:** Beat `65` → Beat `76` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-08T22:45:00Z` (Sunday, Nov 08, 2026 — 10:45 PM UTC)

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
  "scenario_id": "bramwell_crossing_damon",
  "next_beat_id": 65,
  "current_clock_iso": "2026-11-08T22:45:00Z",
  "current_day_label": "Sunday, Nov 08, 2026 — 10:45 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_vervain_immunity_gate",
      "name": "Vervain Compulsion Hard Shield",
      "status": "active",
      "targets": [
        "npc_clara",
        "npc_sheriff_martha"
      ],
      "alert": "TIMER_DUE (149.5h >= 24.0h)",
      "condition": "Any eye-contact compulsion attempted against an adult wearing or ingesting fresh vervain fails silently—allowing a clever human to FAKE compliance while secretly gathering evidence against Damian.",
      "exceptions": [
        "Only breaks if vervain is physically removed AND leaves the bloodstream after 24 hours"
      ],
      "hard_invariants": [
        "Damian CANNOT compel Clara while obj_vervain_locket is intact; must win her trust or outmaneuver her without supernatural shortcuts"
      ],
      "intensity_driver": "caldwell_vervain_hard_shield_confirmed",
      "collision_warnings": [
        "npc_clara: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_chesapeake_charter_audit"
      ]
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
      "alert": "TIMER_DUE (49.08h >= 24.0h)",
      "condition": "With Clara unshielded past 8:13 PM, Damian and Henrik swear zero compulsion on Clara, mandatory prior clause disclosure before compelling any Bramwell Crossing resident, and full transparency on 1864 records; if Clara speaks 'Close the ledger', any active non-lethal compulsion Damian deploys in town suspends immediately.",
      "exceptions": [
        "Lethal self-defense against an armed hunter firing vervain or silver suspends pre-disclosure for 15 minutes only, requiring full accounting afterward",
        "Does not bind Isabel's independent journalism or Sheriff Martha's county office"
      ],
      "hard_invariants": [
        "Clara remains completely uncompelled and sovereign with clear blood; any breach forfeits her trust permanently and sends the 1864 Coroner's Annex to State records"
      ],
      "intensity_driver": "matured_permanent_mutual_sovereignty",
      "collision_warnings": [
        "pc_damian: collides with trg_1864_sanctuary_reciprocity_seal, trg_red_vervain_cultivar_trace, trg_chesapeake_charter_audit",
        "npc_clara: collides with trg_vervain_immunity_gate, trg_1864_sanctuary_reciprocity_seal, trg_chesapeake_charter_audit",
        "npc_henrik: collides with trg_1864_sanctuary_reciprocity_seal, trg_red_vervain_cultivar_trace, trg_chesapeake_charter_audit"
      ]
    },
    {
      "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
      "name": "The 1864 Three-Line Sanctuary Charter",
      "status": "active",
      "targets": [
        "pc_damian",
        "npc_clara",
        "npc_henrik",
        "npc_catherine_caldwell"
      ],
      "alert": "TIMER_DUE (53.83h >= 24.0h)",
      "condition": "Entered into live Virginia Special Heritage jurisdiction upon unsealing the original 1864 parchment: Halvorsen Manor holds lawful sanctuary solely while (1) the original sealed charter remains intact under verified custody, (2) no Halvorsen exercises proven non-consensual compulsion within Bramwell Crossing under Clause Four ('No Forced Mind Within the County Seal'), and (3) both living human signatory bloodlines (Reid and Caldwell) uphold good-faith reciprocity without private commercial self-dealing.",
      "exceptions": [
        "Clause Four forfeiture requires sworn evidentiary proof or live courtroom demonstration of unlawful coercion",
        "Evelyn Reid's newly photographed lower-margin codicil voids any signatory heir's revocation standing if that heir acts for concealed private commercial profit over Mill Creek land"
      ],
      "hard_invariants": [
        "Any compulsion used by Damian or Henrik inside the Courthouse immediately voids sanctuary and exposes Clara Reid to felony accessory custody",
        "Investigator Galloway enforces every clause strictly under Virginia statutory evidence rules regardless of personal sympathy"
      ],
      "intensity_driver": "permanent_reid_stewardship_zero_compulsion_seal",
      "collision_warnings": [
        "pc_damian: collides with trg_hearth_threshold_covenant, trg_red_vervain_cultivar_trace, trg_chesapeake_charter_audit",
        "npc_clara: collides with trg_vervain_immunity_gate, trg_hearth_threshold_covenant, trg_chesapeake_charter_audit",
        "npc_henrik: collides with trg_hearth_threshold_covenant, trg_red_vervain_cultivar_trace, trg_chesapeake_charter_audit"
      ]
    },
    {
      "trigger_id": "trg_red_vervain_cultivar_trace",
      "name": "The James River Red-Vervain Cultivar",
      "status": "active",
      "targets": [
        "pc_damian",
        "npc_henrik",
        "npc_investigator_galloway",
        "npc_isabel"
      ],
      "alert": "ACTIVE_MONITOR",
      "condition": "State forensics confirmed the November red-vervain resin from Beats 52-53 is an engineered frost-hardy greenhouse cultivar traced to an unregistered botanical estate sixty miles east along the James River, indicating an older, wealthier supplier behind Catherine Caldwell.",
      "exceptions": [
        "Requires physical botanical chain-of-custody or estate warrant before state raids can be executed",
        "Cultivar burns significantly hotter than wild Appalachian vervain and blooms cleanly through winter frost"
      ],
      "hard_invariants": [
        "Catherine Caldwell did not cultivate this strain; an unmasked James River patron supplied Bramwell Crossing's red vervain"
      ],
      "intensity_driver": "james_river_glasshouse_cultivar_confirmed",
      "collision_warnings": [
        "pc_damian: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_chesapeake_charter_audit",
        "npc_henrik: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_chesapeake_charter_audit",
        "npc_investigator_galloway: collides with trg_chesapeake_charter_audit"
      ]
    },
    {
      "trigger_id": "trg_chesapeake_charter_audit",
      "name": "Eleanor Marsh's 30-Day Continental Audit",
      "status": "active",
      "targets": [
        "pc_damian",
        "npc_clara",
        "npc_henrik",
        "npc_investigator_galloway"
      ],
      "alert": "TIMER_TICKING (32.25h / 720.0h)",
      "condition": "Catherine Caldwell's felony booking tripped an automated 30-day Continental Charter Audit filed by Eleanor Marsh of Baltimore's Chesapeake Preservation Registry, demanding formal interstate inspection of a missing fourth 1864 Halvorsen seal on December 7, 2026.",
      "exceptions": [
        "Interstate Heritage Registry cannot execute summary seizure before the 30-day statutory December 7 inspection hearing",
        "Clara Reid's permanent county stewardship holds full local standing unless the missing fourth 1864 seal supersedes Evelyn's codicil"
      ],
      "hard_invariants": [
        "Zero Halvorsen compulsion permitted during the 30-day audit window under permanent Clause Four county law"
      ],
      "intensity_driver": "thirty_day_countdown_to_december_7_baltimore_audit",
      "collision_warnings": [
        "pc_damian: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_red_vervain_cultivar_trace",
        "npc_clara: collides with trg_vervain_immunity_gate, trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal",
        "npc_henrik: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_red_vervain_cultivar_trace",
        "npc_investigator_galloway: collides with trg_red_vervain_cultivar_trace"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_damian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_porch",
        "emotional": "anchored_chosen_belonging -> settled_stewardship_and_purpose",
        "blood_thirst": "managed",
        "knowledge_gained": "48h_state_ultimatum_and_1864_sanctuary_charter",
        "medical_injury": "vervain_flushed_healing_bandaged"
      }
    },
    "npc_clara": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "founders_archive_steps",
        "age": 25,
        "role": "municipal_archivist_and_sole_sanctuary_custodian",
        "emotional": "unhurried_sovereign_intimacy -> luminous_settled_stewardship",
        "vervain_protected": false,
        "social_relational": "permanent_unshielded_chosen_partner",
        "psychological_defense": "fake_compliance_bluff_active",
        "knowledge_gained": "schedule_c_1_4m_funded_three_offbook_hunters",
        "cognitive_beliefs": "both_brothers_share_1864_past_and_damian_risks_restraint",
        "clothing_appearance": "slate_gray_knit_sweater_no_locket"
      }
    },
    "npc_henrik": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "founders_archive_square_sycamores",
        "age": 160,
        "role": "restrained_vampire_brother",
        "emotional": "grounded_craft_belonging -> serene_fraternal_trust",
        "social_relational": "equal_brotherhood_reconciled",
        "knowledge_gained": "martha_took_only_original_charter_at_0618",
        "medical_injury": "stitched_shoulder_in_sling_permanent_scar"
      }
    },
    "npc_sheriff_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "county_custody_handcuffed",
        "age": 46,
        "role": "founders_council_hunter",
        "emotional": "venomous_parting_gambit -> scorched_earth_arrest",
        "cognitive_beliefs": "confirms_both_halvorsen_brothers_in_town",
        "social_relational": "targets_clara_archive_access"
      }
    },
    "npc_isabel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "courthouse_front_steps",
        "age": 27,
        "role": "independent_investigative_journalist",
        "emotional": "flinty_unbought_autonomy -> permanent_sovereign_watchdog",
        "cognitive_beliefs": "fully_autonomous_and_aware_of_killswitch",
        "knowledge_gained": "penn_weaponized_friday_cabernet_compulsion_under_oath",
        "social_relational": "unforgiving_independent_press_respects_clara"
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
        "alert_level": "final_19h_dawn_forfeiture_docket -> friday_midnight_vervain_siege_and_40m_bond_reckoning"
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
        "location": "courthouse_hearing_room",
        "role": "acting_sheriff_bramwell_county",
        "emotional": "steady_commanding_poise -> humbled_lawful_command",
        "knowledge_gained": "ray_dillard_unloading_vervain_flares_and_silver_wire"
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
        "location": "courthouse_exit_corridor",
        "role": "founders_council_chairman",
        "emotional": "horrified_public_ruin -> vindictive_pen_free_defiance"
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
        "location": "courthouse_hearing_room",
        "age": 44,
        "role": "reinstated_state_investigator_ig_whistleblower",
        "vervain_protected": true,
        "emotional": "unbendable_principled_stand -> scarred_incorruptible_resolve",
        "knowledge_gained": "caldwell_midnight_banker_meeting_and_verified_fidei_commissum_conflict"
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
    },
    "obj_1864_sanctuary_charter": {
      "entity_type": "object",
      "state": {
        "spatial_location": "galloway_locked_state_evidence_case",
        "ownership_possession": "npc_investigator_galloway_state_impound",
        "physical_condition": "impounded_until_wednesday_0715_adjudication"
      }
    },
    "npc_clerk_hollis": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "courthouse_clerks_counter",
        "age": 58,
        "role": "county_clerk_of_records",
        "emotional": "crisp_pension_proud_poise -> voluntary_civic_solidarity"
      }
    },
    "npc_catherine_caldwell": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "state_police_felony_custody",
        "age": 38,
        "role": "indicted_richmond_litigator_in_custody",
        "vervain_protected": true,
        "emotional": "shattered_marble_defiance -> chilling_parting_venom"
      }
    },
    "obj_1864_charter_margin_photo": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_clara",
        "spatial_location": "clara_phone_gallery",
        "physical_condition": "high_resolution_capture_including_evelyn_reid_bottom_margin"
      }
    },
    "obj_caldwell_40m_bond_lien": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_isabel",
        "spatial_location": "halvorsen_manor_kitchen_table",
        "physical_condition": "certified_virginia_commission_lien_scans"
      }
    },
    "obj_1864_cornerstone_tin": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_clara",
        "spatial_location": "courthouse_front_steps",
        "physical_condition": "tarnished_brass_tin_with_martha_jail_note"
      }
    },
    "obj_evelyn_third_diary_page": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_clara",
        "spatial_location": "halvorsen_manor_cornerstone",
        "physical_condition": "intact_1864_iron_gall_cornerstone_rider"
      }
    },
    "obj_galloway_inn_photo": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_investigator_galloway",
        "spatial_location": "courthouse_hearing_room_bench",
        "physical_condition": "authenticated_2130_alley_photo_caldwell_and_pruitt"
      }
    },
    "obj_thursday_chronicle_bond_expose": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_henrik",
        "spatial_location": "halvorsen_manor_kitchen_island",
        "physical_condition": "fresh_thursday_frontpage_40m_bond_expose"
      }
    },
    "npc_leland_pruitt": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "bramwell_town_hall",
        "emotional": "clinical_televised_disclosure -> lucid_voluntary_states_witness",
        "knowledge_gained": "clara_glimpsed_unfiled_1_4m_schedule_c"
      }
    },
    "npc_mayor_odom": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "bramwell_town_hall",
        "emotional": "unsettled_doubt_about_pruitt -> fierce_civic_vindication",
        "knowledge_gained": "pruitt_hid_schedule_c_disbursement_from_public_view"
      }
    },
    "obj_mill_creek_vervain_wire": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_henrik",
        "spatial_location": "halvorsen_manor_front_gate",
        "physical_condition": "snapped_brass_tripwire_coated_in_red_vervain_resin"
      }
    },
    "loc_halvorsen_manor_front_gate": {
      "entity_type": "location",
      "state": {
        "lighting": "crimson_red_vervain_flare_haze",
        "atmosphere": "active_midnight_mercenary_siege"
      }
    },
    "npc_ray_dillard": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "state_police_custody_handcuffed",
        "role": "armed_extraction_fugitive",
        "emotional": "cornered_mercenary_aggression -> defiant_arrest"
      }
    },
    "obj_dillard_burner_phone": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_investigator_galloway",
        "spatial_location": "galloway_state_evidence_sleeve",
        "physical_condition": "unlocked_showing_1_4m_cayman_trust_884b_wire"
      }
    },
    "obj_312_acre_municipal_endowment_deed": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "bramwell_municipal_endowment_trust",
        "spatial_location": "bramwell_town_hall_mayor_desk",
        "physical_condition": "notarized_irrevocable_312_acre_transfer"
      }
    },
    "loc_founders_archive_steps": {
      "entity_type": "location",
      "state": {
        "lighting": "warm_brass_carriage_lamp_in_clean_rain",
        "atmosphere": "earned_sanctuary_season_one_curtain"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_clara": {
      "knows": [
        "Ten nights ago on these exact wet stairs she hid vervain under wool and slipped Damian a left-pocket decoy seating chart; tonight she wears zero locket and chooses him with clear blood and open eyes",
        "Henrik stands across the brick square not as a suspicious jailer, but as a scarred brother walking home to light the manor hearth"
      ],
      "falsely_believes": [
        "None; her eyes are wide open to both the peace tonight and the winter audit ahead"
      ],
      "hides": [
        "Deep, luminous gratitude that she never settled for fear or cynicism"
      ],
      "must_not_know": [
        "What Isabel will photograph first along the James River tomorrow morning"
      ]
    },
    "npc_sheriff_martha": {
      "knows": [
        "Deputy Cole Harlan just slapped steel handcuffs onto her wrists on live county radio—her life in Bramwell County law enforcement is over forever",
        "Her vervain-silver blade opened Damian's forearm cleanly right before Galloway and Caldwell opened the stairwell door"
      ],
      "falsely_believes": [
        "Screaming Isabel's Tuesday-night memory wipe in front of Galloway and Caldwell guarantees Halvorsen Manor burns at sunrise"
      ],
      "hides": [
        "One last bitter heirloom tin tucked inside her coat lining—the 1864 clue about Halvorsen Manor's cornerstone that she will slip under her holding-cell door tonight"
      ],
      "must_not_know": [
        "Clara already photographed Evelyn Reid's hidden bottom-margin codicil before walking into the stairwell"
      ]
    },
    "npc_henrik": {
      "knows": [
        "His scarred shoulder sits warm under his dry wool coat and his brother stands beside an unshielded woman on clean ground for the first time in 162 years",
        "Tomorrow morning they mill white oak for the west portico before winter snow hits"
      ],
      "falsely_believes": [
        "None"
      ],
      "hides": [
        "Quiet fraternal pride giving them a single spare nod across the wet square before heading home up the hill"
      ],
      "must_not_know": [
        "Who signed for the fourth 1864 parchment in Baltimore"
      ]
    },
    "npc_isabel": {
      "knows": [
        "An unregistered James River glasshouse sixty miles east is cultivating frost-hardy botanical compounds supplied straight to Piedmont Heritage's off-book thugs",
        "Eleanor Marsh out of Baltimore is bringing interstate heritage auditors to Bramwell Crossing in thirty days"
      ],
      "falsely_believes": [
        "The James River estate is primarily a rogue private-defense biotech patron funding heritage syndicates"
      ],
      "hides": [
        "Sharp Pulitzer-grade hunger already mapping her Monday drive east along the James River entirely on her own terms"
      ],
      "must_not_know": [
        "Why frost-hardy red vervain specifically scorches immortal skin twice as deeply"
      ]
    },
    "npc_garrett_boone": {
      "knows": [
        "He told Magistrate Fletcher truthfully that the dark-haired Halvorsen sat nose-to-nose with Isabel at Creek Tavern and Isabel looked stunned afterward",
        "Arthur Penn's estate lawyer quietly forgave his two months of back patio rent if he answered the subpoena promptly"
      ],
      "falsely_believes": [
        "He is just helping clear up a weird bar-night dispute over local property deeds"
      ],
      "hides": [
        "Deep discomfort seeing Isabel stare daggers into his back from the press bench"
      ],
      "must_not_know": [
        "Supernatural compulsion actually occurred two yards from his beer taps"
      ]
    },
    "npc_deputy_harlan": {
      "knows": [
        "Bramwell County's own house is clean, Martha and Caldwell are indicted, and two bigger outside actors just showed up on Martin Galloway's radar",
        "He has thirty days to hire two honest deputies and lock down county procedure before Baltimore auditors arrive"
      ],
      "falsely_believes": [
        "The James River red-vervain cultivar is a dangerous chemical irritant used by rogue private contractors"
      ],
      "hides": [
        "Steady quiet pride standing beside Galloway, Clara, and Isabel as Acting Sheriff of a clean town"
      ],
      "must_not_know": [
        "Supernatural biology behind the 1864 Halvorsen seal"
      ]
    },
    "npc_councilman_penn": {
      "knows": [
        "Under sworn courtroom oath with no pen in his hand, his voice flows smoothly without a single mention of 1864 forged timber acres",
        "Naming both Isabel's Friday Blue Ridge Inn cabernet questions and Sunday night's Mill Creek Bridge encounter puts Magistrate Fletcher on the edge of signing forfeiture"
      ],
      "falsely_believes": [
        "He has finally beaten whatever nerve spell rattled him Sunday night and saved his Richmond bank lines"
      ],
      "hides": [
        "Sweating terror that Leland Pruitt will call his personal loans if Fletcher delays even one day"
      ],
      "must_not_know": [
        "Martin Galloway is holding a 9:30 PM alley photograph of Catherine Caldwell meeting Pruitt's black Mercedes"
      ]
    },
    "npc_investigator_galloway": {
      "knows": [
        "Richmond formally relegated him to permanent rural mountain-circuit duty as punishment for his Inspector-General complaint, which ironically keeps him stationed right beside Bramwell Crossing",
        "State botanical forensics confirmed the scorching red-vervain resin on Dillard's trip-wire and Henrik's pellet is an engineered frost-hardy greenhouse cultivar tied to an unregistered James River estate sixty miles east",
        "Eleanor Marsh of Baltimore's Chesapeake Preservation Registry served a formal 30-day Continental Charter Audit over a missing fourth 1864 Halvorsen seal, arriving December 7, 2026"
      ],
      "falsely_believes": [
        "Eleanor Marsh is strictly a powerful human heritage bureaucrat rather than guessing who may sit behind her Baltimore registry"
      ],
      "hides": [
        "Quiet grim satisfaction that Richmond's punitive exile just left him in the exact county where the real case lives"
      ],
      "must_not_know": [
        "What Damian and Henrik actually shipped north to Baltimore in December 1864"
      ]
    },
    "npc_clerk_hollis": {
      "knows": [
        "The 5:00 PM permanent Sanctuary Stewardship Decree and the 312-acre Bramwell Waterworks & School Endowment Deed are stamped, sealed, and filed permanently in Vault One",
        "Bramwell Crossing's municipal pension and Monday school payroll are completely secure"
      ],
      "falsely_believes": [
        "This is the quietest, cleanest Friday dusk Bramwell Courthouse has seen in twenty years"
      ],
      "hides": [
        "Real pride shaking Acting Sheriff Cole Harlan's hand on the granite steps"
      ],
      "must_not_know": [
        "Caldwell's arrest just tripped an automated 30-day Chesapeake Registry audit out of Baltimore"
      ]
    },
    "npc_catherine_caldwell": {
      "knows": [
        "She is under felony Virginia indictment for conspiracy to commit armed assault and municipal bond fraud, with Piedmont Heritage's $40M acceleration stayed by emergency SCC order",
        "Her felony arrest automatically notifies the Chesapeake Preservation Registry in Baltimore, triggering a 30-day audit over the missing fourth 1864 Halvorsen seal"
      ],
      "falsely_believes": [
        "Eleanor Marsh's northern registry will finish what Richmond could not"
      ],
      "hides": [
        "Quiet cold satisfaction watching Henrik's gaze sharpen at the phrase 'missing fourth seal'"
      ],
      "must_not_know": [
        "Galloway already bagged a scorched red-vervain pellet for state botanical forensics"
      ]
    },
    "npc_leland_pruitt": {
      "knows": [
        "The sudden compelling urgency vanished cleanly the exact second Clara Reid said 'Close the ledger', leaving his mind 100% clear with every memory of the County-Line Tavern booth intact",
        "Cayman Trust 884-B and Caldwell's beneficial ownership already broadcast across regional Virginia television, so recanting now would only add perjury to wire fraud"
      ],
      "falsely_believes": [
        "Damian Halvorsen somehow arranged a weird psychological trigger in that tavern booth that Clara just switched off"
      ],
      "hides": [
        "Bitter grudging respect mixed with ice-cold determination to lock in first-mover federal witness immunity right now"
      ],
      "must_not_know": [
        "Supernatural biology behind Damian's eyes"
      ]
    },
    "npc_mayor_odom": {
      "knows": [
        "Two hundred citizens and Bramwell Elementary's entire teaching staff are staring straight at her desk waiting to hear if Monday payroll clears",
        "Arthur Penn went off the rails at her kitchen table last night, yet Piedmont Heritage's $40M default clock is still legally ticking toward five PM"
      ],
      "falsely_believes": [
        "Clara is empty-handed unless she yields the waiver before noon"
      ],
      "hides": [
        "Genuine disgust at Caldwell's bullying mixed with raw fear for her town's waterworks"
      ],
      "must_not_know": [
        "Clara is holding a signed 312-acre municipal timber endowment deed AND Pruitt is seconds away from exploding Caldwell's Schedule C live"
      ]
    },
    "npc_ray_dillard": {
      "knows": [
        "He is headed straight to state custody with zero escape left",
        "The burner wire stops at two Cayman shell codes that will not give Galloway Caldwell's name before Friday at five"
      ],
      "falsely_believes": [
        "Catherine Caldwell will still crush Bramwell Crossing's water bonds at 11:00 AM and buy him a clean bail appeal"
      ],
      "hides": [
        "Bitter shock at how fast Damian crossed the creek bank and snapped a steel launcher cleanly"
      ],
      "must_not_know": [
        "Leland Pruitt is primed to read Caldwell's exact beneficial ownership aloud on regional television at 11:00 AM"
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
    },
    {
      "chunk_index": 4,
      "beat_range": "29-40",
      "time_span": "2026-11-02T07:15:00Z -> 2026-11-04T04:45:00Z",
      "word_count": 128,
      "summary": "From Monday 8:05 AM to Wednesday 4:45 AM (Beats 29-40), Clara found Box 14 emptied by Martha's pre-suspension requisition. Isabel exposed Martha's Saturday call to vervain-shielded Richmond litigator Catherine Caldwell, while Arthur Penn dodged ink via oral proxies. With Clara's covenant consent, Damian planted the Red-Ink Provenance Scruple on Clerk Walter Hollis, firing live at dusk to expose Bank Box 19 and defeat Caldwell's default fraud. After an unarmored Monday night together, Caldwell rushed Tuesday's hearing, activating the 1864 Sanctuary Charter. In recess, Damian took a vervain-silver slash protecting Clara without compulsion while Harlan cuffed Martha on Channel One. Despite Isabel's Shield Law stand, Fletcher impounded the charter and Clara's keys, before Evelyn's margin codicil, Isabel's $40M lien proof, and Galloway's cornerstone warning set Wednesday's 7:15 AM climax."
    },
    {
      "chunk_index": 5,
      "beat_range": "41-52",
      "time_span": "2026-11-04T04:45:00Z -> 2026-11-05T23:55:00Z",
      "word_count": 137,
      "summary": "From Wednesday 5:12 AM to Thursday 11:55 PM (Beats 41-52), Henrik cracked Halvorsen Manor's 1864 cornerstone to unseal Evelyn Reid's third diary page, activating the Cornerstone Bloodline Mandate and revealing Evelyn ceded her 312 timber acres and requested Clara's forged locket. After Harlan logged State Marshals' hallway seizure on Channel One, Clerk Hollis's scruple expired at 7:15 AM while Arthur Penn's sworn courtroom oath paused his ink compulsion to attack Isabel's Beat 4-5 tavern link. Galloway authenticated Evelyn's fidei commissum codicil with his 9:30 PM banker photo, stripping Caldwell's standing and vesting custody in Clara under 48-hour probation. Caldwell weaponized Friday's $40M municipal default via banker Leland Pruitt. After an unarmored Wednesday night together, Clara approved Damian seating the County-Line Margin Audit on Pruitt outside Bramwell County, before Penn's ink meltdown exposed Ray Dillard's midnight vervain siege."
    },
    {
      "chunk_index": 6,
      "beat_range": "53-64",
      "time_span": "2026-11-05T23:55:00Z -> 2026-11-08T22:45:00Z",
      "word_count": 135,
      "summary": "From Friday 12:02 AM to Sunday 10:45 PM (Beats 53-64), Season 1 reached its irreversible finale. Under red-vervain flares, Henrik absorbed a permanently scarring silver-vervain blast shielding Clara while Damian disarmed Toby Renfro without compulsion and Harlan logged Ray Dillard's crew and the $1.4M Cayman burner phone on Channel One. At Friday's televised Town Hall, Leland Pruitt's County-Line Audit detonated Catherine Caldwell's Schedule C wire live until Clara spoke 'Close the ledger,' freeing Pruitt cleanly yet watching him hand over the binder voluntarily as Halvorsen Manor irrevocably deeded all 312 timber acres to Bramwell's waterworks endowment. Caldwell was arrested, Harlan became Acting Sheriff, Galloway filed an IG complaint accepting rural exile, Isabel kept unbought independence, all Season 1 compulsions retired, and two Season 2 hooks opened: James River red vervain and Eleanor Marsh's Baltimore audit."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 59,
      "timestamp": "2026-11-06T12:10:00Z",
      "scene_title": "The Gavel and the Badge",
      "player_input": "I fast-forward fifty-four minutes to twelve-ten Friday afternoon inside Bramwell Courthouse Hearing Room, standing quietly behind the oak spectator bar beside Henrik's slinged left arm while Clara sits composed at the custodian rail holding Evelyn Reid's 1864 Sanctuary Charter and tarnished brass portrait tin. Watching Deputy Cole Harlan and two Virginia State Troopers read felony conspiracy and bond-fraud charges to an immaculate Catherine Caldwell as Martin Galloway answers an urgent phone call from his Richmond Bureau Director, I meet Caldwell's cold parting stare without a flicker of triumphal arrogance as Magistrate Fletcher lifts his brass gavel.",
      "clean_script": "INT. COURTHOUSE HEARING ROOM - NOON\n\nSunlight pours across oak benches. MAGISTRATE FLETCHER bangs his gavel once as two Virginia State Troopers lead CATHERINE CALDWELL in steel cuffs past the spectator bar where Damian and HENRIK stand still.\n\nMAGISTRATE FLETCHER\nUnder emergency order of the Virginia State Corporation Commission and Attorney General, Piedmont Heritage's forty-million-dollar municipal default notice is permanently stayed pending federal receivership audit. Bramwell Crossing's waterworks and school payroll clear Monday morning uninterrupted. Furthermore, Arthur Penn's counsel just surrendered his council seat under formal state indictment.\n\nCATHERINE CALDWELL pauses half a second beside the oak rail, meeting Henrik's quiet gaze and then Damian's with chilling polish.\n\nCATHERINE CALDWELL\nEnjoy the applause, gentlemen. Giving away three hundred and twelve timber acres made lovely television. Still, did neither of you wonder who underwrote the northern half of Piedmont Heritage's eighteen sixty-four registry? My felony booking just triggered an automated thirty-day Continental Audit out of Baltimore. Tell Miss Reid to keep her brass tin polished when Eleanor Marsh asks about the missing fourth seal.\n\nThe corridor door clicks shut behind Caldwell. Beside the clerk's rail, INVESTIGATOR GALLOWAY lowers his cell phone calmly and clips his reinstated state shield back onto his belt.\n\nINVESTIGATOR GALLOWAY\n(speaking coolly into the phone before ending the call)\nThank you for reinstating my shield twelve hours early, Director. No, I will not drop my written Inspector-General complaint regarding last night's marshal recall. Assign me permanent mountain-circuit exile if you like; my report hits the Governor's desk at three.\n\nMAGISTRATE FLETCHER\nGood man, Martin. Deputy Cole Harlan, step forward. With former Sheriff Martha under permanent felony indictment and stripped of county office, I hereby swear you in as Acting Sheriff of Bramwell County.\n\nACTING SHERIFF HARLAN raises his right hand cleanly beside CLARA's custodian table.\n\nACTING SHERIFF HARLAN\nI do solemnly swear to uphold the law of Bramwell County cleanly and on the open record, Your Honor.\n\nMAGISTRATE FLETCHER\nAnd Miss Reid, your forty-eight-hour Clause Four probation stands fully satisfied pending Clerk Hollis's five PM statutory deed stamp. Hold that Sanctuary Charter cleanly, and hold both Halvorsens to zero forced minds inside this county seal forever."
    },
    {
      "beat_id": 60,
      "timestamp": "2026-11-06T16:55:00Z",
      "scene_title": "Five O'Clock Without Strings",
      "player_input": "I fast-forward four hours and forty-five minutes to four-fifty-five Friday afternoon on the cold stone steps outside Bramwell Courthouse as golden dusk hits the clocktower, standing openly beside Clara and Henrik while County Clerk Walter Hollis stamps the five o'clock permanent Sanctuary Stewardship Decree and the irrevocable three-hundred-and-twelve-acre municipal timber endowment deed. Letting every single Season One compulsion thread dissolve permanently as Sheriff Martha's office, Arthur Penn's seat, and Magistrate Fletcher's probation close out in full daylight, I turn squarely to face Isabel as she climbs the granite stairs holding fresh Friday Extra front pages under her arm, offering zero charm and zero excuses while she lays down her permanent terms.",
      "clean_script": "EXT. COURTHOUSE FRONT STEPS - DUSK\n\nFive bronze chimes roll from the clocktower. CLERK WALTER HOLLIS brings his heavy brass seal down cleanly onto the permanent Sanctuary Stewardship Decree and the three-hundred-and-twelve-acre endowment deed, handing CLARA her ribboned copy beside ACTING SHERIFF HARLAN.\n\nCLERK HOLLIS\nFive o'clock stamped, sealed, and archived in Vault One, Clara. Three hundred and twelve timber acres in permanent town trust, waterworks clear, and not one Richmond banker left with a key to Bramwell Crossing. My wife has roast chicken waiting on the stove, and for the first time all week I can walk home knowing every pension check in this county clears Monday morning. Good evening, Acting Sheriff.\n\nACTING SHERIFF HARLAN\nEvening, Walter. Former Sheriff Martha's indictment cleared the clerk's blotter ten minutes ago, and Arthur Penn's defense lawyer signed his permanent council resignation under court jurisdiction. Nobody in this county answers to an off-book Council order ever again. Funny thing, too: my head feels clearer on these steps than it has since Saturday night, and I intend to run this office strictly by the book from here out.\n\nISABEL climbs the granite steps carrying fresh copies of the Friday Extra, pressing one warmly into Clara's free hand before stopping squarely in front of Damian.\n\nISABEL\n'Syndicate Falls: Forty Million Waterworks Default Blocked, Caldwell Arrested.' Richmond and Washington wires already picked up the feed, Clara. You earned every inch of that banner.\n\nISABEL shifts her dark, unblinking gaze cleanly onto Damian without extending her hand.\n\nISABEL\nAnd get one thing crystal clear, Damian. I left every wild courthouse rumor about your eyes out of print strictly because unprovable gothic gossip wrecks real reporting and hurts Clara's town, not as a favor to you. Creek Tavern does not vanish because we beat Catherine Caldwell. We are not friends, I owe you nothing, and I am keeping a live notebook trained on Halvorsen Manor's gate for the rest of my career.\n\nCLARA\n(warm, quiet respect as Isabel turns briskly back toward Main Street)\nShe is keeping both of us honest, Damian, and she earned that right the hard way. Every last borrowed string in Bramwell Crossing just closed cleanly at five o'clock. Take me back to the library tonight. No more deadlines, no more shields, and one honest conversation left between us."
    },
    {
      "beat_id": 61,
      "timestamp": "2026-11-06T21:40:00Z",
      "scene_title": "Unarmored Truth",
      "player_input": "I fast-forward four hours and forty-five minutes to nine-forty Friday night inside Halvorsen Manor's quiet firelit library, setting my coat aside with Henrik already turned in upstairs after leaving two neat glasses of bourbon beside the hearth. Stepping up to the oak reading table where Clara's grandmother's brass vervain locket sits untouched beside her ribboned permanent stewardship decree, I lay both hands flat and open on the wood without a single sarcastic joke left in me, telling her quietly that watching her speak 'Close the ledger' on live television proved she will never let me hide behind clever shortcuts again, and that choosing her uncompelled mind is worth every acre and every trick I just left behind.",
      "clean_script": "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\nFirelight warms tall bookshelves. CLARA sets her ribboned permanent stewardship decree gently beside the untouched brass vervain locket on the oak desk, studying Damian's open palms.\n\nCLARA\nI meant what I told you after the County-Line Tavern, Damian. Watching you turn Leland Pruitt inside out in four seconds chilled me straight through, even when it saved two thousand paychecks. I needed to know today whether you would actually stop when I spoke those three words in front of the whole county.\n\nCLARA steps inside arm's reach, her voice dropping warm and utterly clear.\n\nCLARA\nYou did not fight me by a millimeter. You stood there with empty hands, watched Henrik give away three hundred and twelve acres of your own family timber, and let five o'clock close every last string in Bramwell Crossing. Tell me honestly: without the loopholes and without the parlor games, are you going to grow bored of an ordinary mortal archivist who keeps 'Close the ledger' live forever?\n\nShe lifts both warm palms to trace the line of his jaw slowly, smiling softly at his quiet stillness before brushing her lips against his mouth.\n\nCLARA\n(murmuring warmly against his lips as his hands settle steadily at her waist)\nGood. Because I am not reaching for that brass locket upstairs, and I am not setting a single alarm before sunrise.\n\nFirelight glides over knit wool slipping cleanly off her shoulder. Damian's mouth moves unhurriedly from her lips along the warm curve of her jaw to the hollow above her collarbone, every caress unforced, slow, and held in steady restraint while her fingers curl gently into the dark hair at his nape.\n\nCLARA\n(soft, breathless warmth beside his ear as he draws her gently toward the velvet sofa)\nRight here, Damian. Slow. No ghosts in this room tonight, no eighteen sixty-four debts, no Richmond deadlines. Just warm firelight, two stubborn adults who finally stopped keeping score, and all the hours left until morning.\n\nHer lips find his again, unhurried and warm, skin glowing softly in amber hearthlight as his palm curves gently beneath her throat and holds her close.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 62,
      "timestamp": "2026-11-07T08:15:00Z",
      "scene_title": "The Morning Without a Clock",
      "player_input": "I fast-forward ten hours and thirty-five minutes across the fade-to-black to eight-fifteen Saturday morning on Halvorsen Manor's frost-cleared cedar porch, leaning comfortably beside Clara in bright November sunlight as she hands me a steaming stoneware mug of real dark coffee in a soft cream cardigan with zero vervain locket at her throat. Watching Henrik step out through the French doors with his scarred left shoulder resting in a neat canvas sling and a rolled set of cedar portico blueprints tucked under his good arm, I raise my mug toward my brother with dry, unfeigned warmth and ask whether rebuilding a hundred-and-sixty-year-old porch rail counts as his idea of retirement now that the timber acres belong to Bramwell Crossing.",
      "clean_script": "EXT. HALVORSEN MANOR FRONT PORCH - MORNING\n\nBright Saturday sun clears frost off cedar boards. CLARA leans comfortably beside Damian in a soft cream cardigan with steaming coffee mugs as HENRIK steps out wearing a neat canvas sling over his stitched shoulder, tucking rolled portico blueprints under his right arm.\n\nHENRIK\nRetirement? Hardly, Damian. That rotting west portico fascia has waited since last Thursday, and since we just handed three hundred and twelve acres of Halvorsen timber back to Bramwell Elementary, you and I are milling our own white oak by hand starting Monday morning. Look at this sling: you get the heavy end of the sixteen-foot joists.\n\nCLARA\n(warm, amused, sipping her coffee cleanly beside Damian)\nFair warning, Henrik: he still burns a pot of coffee if nobody watches the kettle, so double-check his mortise cuts before you trust our roof to him. Still, I like the sound of both of you staying put to mend real wood instead of hiding behind parlor curtains.\n\nHENRIK\nA hundred and sixty-two years of running either toward hollow noise or guilty stone walls was quite enough, Clara. Bramwell Crossing is a small town with stubborn archivists, honest sheriffs, and decent lumber. Our ledger is lighter by three hundred and twelve acres, my left shoulder carries a permanent silver ridge, and I have not felt this steady since eighteen sixty-two. I am staying right here.\n\nClara's phone chimes once on the porch rail. She reads the crisp screen aloud without losing her calm.\n\nCLARA\nText from Martin Galloway. 'Badge reinstated, IG complaint filed, Richmond desk furious. Meet me, Isabel, and Acting Sheriff Harlan at your Founders' Archive reading room at two-thirty sharp. State botanical lab just called back on Henrik's scorched pellet, and Baltimore sent a registered fax.'\n\nHENRIK\n(tucking the blueprints firmly under his good arm, gaze sharpening cleanly)\nBaltimore. Catherine Caldwell's fourth eighteen sixty-four seal, and November red vervain that should not exist in mountain frost. Good thing we kept a clear head and gave this town real roots before winter knocked.\n\nCLARA\nFinish your coffee first, both of you. We earned one peaceful Saturday morning without running, and at two-thirty we walk down to the Archive and open whatever winter just mailed to Bramwell Crossing with our eyes wide open."
    },
    {
      "beat_id": 63,
      "timestamp": "2026-11-07T14:30:00Z",
      "scene_title": "Red Vervain in Winter",
      "player_input": "I fast-forward six hours and fifteen minutes to two-thirty Saturday afternoon inside the sunlit Founders' Archive reading room, taking a quiet seat beside Clara and Henrik across the broad oak map table while Acting Sheriff Cole Harlan closes the brass vestibule doors and Isabel flips open a fresh press notebook with her sharp, unbought scrutiny fully intact. Keeping both hands calm beside Clara's restored archival lamp as reinstated Investigator Martin Galloway opens his leather state folio bearing a visible Richmond transfer memo on top, I ask him dryly whether Catherine Caldwell's friends in Baltimore or the botanist growing frost-proof red vervain decided to knock first.",
      "clean_script": "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\nSaturday sun slants across oak tables. INVESTIGATOR GALLOWAY slides two crisp manila folders beside his punitive mountain-circuit transfer slip as ACTING SHERIFF HARLAN leans quietly near the door and ISABEL poises her camera phone.\n\nINVESTIGATOR GALLOWAY\nFirst, Richmond answered my Inspector-General complaint by exiling me permanently to the rural Blue Ridge circuit, which conveniently puts my office ten minutes from your desk, Miss Reid. Now for who knocked first: both of them. My friend at Virginia state botanical forensics just finished testing the scorched red-vervain pellet from Henrik's shoulder and the resin off your driveway wire.\n\nINVESTIGATOR GALLOWAY\nWild mountain vervain dies in October frost. That resin is a hybridized frost-hardy cultivar engineered for double burn toxicity, carrying clay trace minerals from an unregistered glasshouse estate sixty miles east along the James River. Catherine Caldwell did not grow it; somebody far older and richer supplied her.\n\nISABEL snaps a crisp photograph of the soil-assay header cleanly without asking Damian's leave.\n\nISABEL\nMy editor just cleared a three-month investigative travel budget after yesterday's wire pickup. Hear me clearly, Damian: I am driving east along the James River Monday morning on the Chronicle's dime, zero off-the-record deals, and you read what I find the same morning every subscriber does.\n\nINVESTIGATOR GALLOWAY taps the second embossed Baltimore fax cleanly across to CLARA and HENRIK.\n\nINVESTIGATOR GALLOWAY\nSecond knock: Eleanor Marsh of Baltimore's Chesapeake Preservation Registry served a formal thirty-day Continental Charter Audit triggered automatically by Caldwell's felony booking. December seventh, she arrives in Bramwell Crossing demanding custody inspection of a missing fourth eighteen sixty-four Halvorsen seal.\n\nACTING SHERIFF HARLAN\nThirty days gives me time to hire two honest deputies and lock down county procedure cleanly, Clara. Nobody bullies this town off-book anymore.\n\nHENRIK\nDecember eighteen sixty-four. A fourth sealed parchment rode north to Baltimore by winter mail coach, and we never knew who signed for it. We will be ready on December seventh.\n\nCLARA\n(filing both folders cleanly onto her desk blotter with quiet poise)\nThirty clear days of winter, an honest sheriff, a principled state investigator down the road, and an unbought reporter chasing the James River. Let Eleanor Marsh bring her Baltimore ledger; Bramwell Crossing finally keeps its own."
    },
    {
      "beat_id": 64,
      "timestamp": "2026-11-08T22:45:00Z",
      "scene_title": "Rain, Bourbon, and an Open Gate",
      "player_input": "I fast-forward thirty-two hours and fifteen minutes to ten-forty-five Sunday night, echoing the exact rain-wet minute we first stood here ten evenings ago, leaning quietly against the limestone pillar outside the Founders' Archive holding two crystal tumblers of neat bourbon without a trace of crooked parlor swagger left. Waiting patiently beneath the warm brass carriage lamp while Clara clicks the archive vault lock home with her throat completely clear of vervain and Henrik folds his black umbrella across the wet brick square under the sycamores, I offer Clara the smaller glass calmly and ask with unhurried warmth whether Bramwell Crossing's sharpest archivist has time to share a dry Sunday-night drink before winter brings Baltimore to our gate.",
      "clean_script": "EXT. FOUNDERS' ARCHIVE STEPS - NIGHT\n\nCold November rain slicks the limestone stairs. CLARA tests the brass padlock once, slips the key ring into her glove, and steps directly beneath the copper awning beside Damian, throat clear of vervain.\n\nCLARA\nSunday, Mr. Halvorsen. Ten forty-five sharp, and you finally brought the right calendar along with the crystal. Look at you: no parlor swagger, no bitter herbs between us, and not a single decoy seating chart hidden in my left pocket tonight.\n\nShe accepts the smaller tumbler cleanly, lifts it straight to her lips, and takes a warm, unhurried sip without blinking, smiling softly across the rim.\n\nCLARA\nGood bourbon, Damian. Better without a bluff behind it. My grandmother's brass locket is locked neatly inside Vault Two beside Evelyn's portrait tin where an heirloom belongs, not pressed against my collarbone out of fear. Three hundred and twelve acres belong to Bramwell Crossing, Walter Hollis balanced Monday's school ledger, and Isabel drives east along the James River at dawn looking for red vervain that blooms in frost.\n\nAcross the rain-wet brick square beneath dark sycamores, a black umbrella tilts up. HENRIK stands calmly beside the curb, sling tucked warm beneath dark wool, offering one quiet fraternal nod.\n\nHENRIK\n(calling softly across the quiet street, dry warmth in his cadence)\nI am walking up to build the library fire before this drizzle turns to sleet. Ten nights ago I stood beneath these same sycamores expecting you to burn the square down before midnight, Damian. Glad to be wrong. Do not let him talk you out of hauling his half of the white oak at seven tomorrow morning, Clara.\n\nHenrik snaps his umbrella up and strolls unhurriedly toward Mill Creek Road. CLARA rests her gloved hand lightly against Damian's sleeve, glancing out toward the unlocked wrought-iron street gate gleaming under the brass carriage lamp.\n\nCLARA\nTwenty-nine days until Eleanor Marsh brings Baltimore to our door, and frost-hardy red vervain waiting sixty miles east along the James River. Ten nights ago I thought surviving Bramwell Crossing meant keeping every lock tight and every herb hidden under wool. Listen to Main Street tonight, Damian. Quiet rain, honest ground, and an open gate nobody had to force. Come on, walk me home."
    }
  ]
}
```
