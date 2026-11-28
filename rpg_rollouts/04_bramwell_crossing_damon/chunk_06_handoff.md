# Subagent Rollout Handoff Pack — Chunk 06

- **Scenario:** `bramwell_crossing_damon` — *Bramwell Crossing: The Red Vervain*
- **Beat Window:** Beat `53` → Beat `64` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-05T23:55:00Z` (Thursday, Nov 05, 2026 — 11:55 PM UTC)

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
  "scenario_id": "bramwell_crossing_damon",
  "next_beat_id": 53,
  "current_clock_iso": "2026-11-05T23:55:00Z",
  "current_day_label": "Thursday, Nov 05, 2026 — 11:55 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_vervain_immunity_gate",
      "name": "Vervain Compulsion Hard Shield",
      "status": "active",
      "targets": [
        "npc_clara",
        "npc_sheriff_martha"
      ],
      "alert": "TIMER_DUE (78.67h >= 24.0h)",
      "condition": "Any eye-contact compulsion attempted against an adult wearing or ingesting fresh vervain fails silently—allowing a clever human to FAKE compliance while secretly gathering evidence against Damian.",
      "exceptions": [
        "Only breaks if vervain is physically removed AND leaves the bloodstream after 24 hours"
      ],
      "hard_invariants": [
        "Damian CANNOT compel Clara while obj_vervain_locket is intact; must win her trust or outmaneuver her without supernatural shortcuts"
      ],
      "intensity_driver": "caldwell_vervain_hard_shield_confirmed",
      "collision_warnings": [
        "npc_clara: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_evelyn_cornerstone_reid_veto"
      ]
    },
    {
      "trigger_id": "trg_isabel_silver_cufflink_tell",
      "name": "Isabel's Silver-Glass Confession Loop",
      "status": "suppressed",
      "targets": [
        "npc_isabel"
      ],
      "alert": "TIMER_DUE (123.75h >= 6.0h)",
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
      "alert": "TIMER_DUE (41.12h >= 12.0h)",
      "condition": "Whenever Sheriff Martha orders Deputy Cole Harlan to deploy off-book Council weapons or conduct warrantless raids against unarmed citizens, he feels an urgent professional duty to radio every weapon serial number and order onto the open county dispatch channel first.",
      "exceptions": [
        "Pauses automatically if an actual violent crime occurs in front of him",
        "Does not impair Harlan's tactical judgment, lawful policing, or loyalty to Bramwell Crossing"
      ],
      "hard_invariants": [
        "Harlan retains full sharp intelligence and professional pride, experiencing the protocol strictly as principled Virginia police academy discipline"
      ],
      "intensity_driver": "channel_one_state_marshal_block"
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
      "alert": "TIMER_TICKING (5.5h / 24.0h)",
      "condition": "With Clara unshielded past 8:13 PM, Damian and Henrik swear zero compulsion on Clara, mandatory prior clause disclosure before compelling any Bramwell Crossing resident, and full transparency on 1864 records; if Clara speaks 'Close the ledger', any active non-lethal compulsion Damian deploys in town suspends immediately.",
      "exceptions": [
        "Lethal self-defense against an armed hunter firing vervain or silver suspends pre-disclosure for 15 minutes only, requiring full accounting afterward",
        "Does not bind Isabel's independent journalism or Sheriff Martha's county office"
      ],
      "hard_invariants": [
        "Clara remains completely uncompelled and sovereign with clear blood; any breach forfeits her trust permanently and sends the 1864 Coroner's Annex to State records"
      ],
      "intensity_driver": "conditional_county_line_consent_with_cost",
      "collision_warnings": [
        "pc_damian: collides with trg_1864_sanctuary_reciprocity_seal, trg_evelyn_cornerstone_reid_veto",
        "npc_clara: collides with trg_vervain_immunity_gate, trg_1864_sanctuary_reciprocity_seal, trg_evelyn_cornerstone_reid_veto",
        "npc_henrik: collides with trg_1864_sanctuary_reciprocity_seal, trg_evelyn_cornerstone_reid_veto"
      ]
    },
    {
      "trigger_id": "trg_penn_ledger_candor_vow",
      "name": "The Signed-Ink Restitution Compulsion",
      "status": "active",
      "targets": [
        "npc_councilman_penn"
      ],
      "alert": "TIMER_TICKING (2.67h / 12.0h)",
      "condition": "Whenever Councilman Arthur Penn puts pen to any municipal warrant, demolition order, bank loan, or Founders' Council charter touching Bramwell Crossing property, he feels an urgent patrician duty to recite aloud loud enough for every witness to hear the exact 1864 Elias Penn forged 312 timber acres and the eleven cellar witnesses before ink touches paper, rationalizing it as brilliant aristocratic transparency ahead of Monday's Chronicle.",
      "exceptions": [
        "Pauses automatically under sworn oath in a formal state courtroom",
        "Pauses immediately if an unarmed bystander faces imminent physical danger in the same room"
      ],
      "hard_invariants": [
        "Penn retains full sharp legal intelligence, patrician pride, and political ambition; cannot be forced to harm himself or reveal supernatural secrets"
      ],
      "intensity_driver": "mayor_odom_kitchen_waiver_public_meltdown"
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
      "alert": "TIMER_DUE (40.45h >= 24.0h)",
      "condition": "Entered into live Virginia Special Heritage jurisdiction upon unsealing the original 1864 parchment: Halvorsen Manor holds lawful sanctuary solely while (1) the original sealed charter remains intact under verified custody, (2) no Halvorsen exercises proven non-consensual compulsion within Bramwell Crossing under Clause Four ('No Forced Mind Within the County Seal'), and (3) both living human signatory bloodlines (Reid and Caldwell) uphold good-faith reciprocity without private commercial self-dealing.",
      "exceptions": [
        "Clause Four forfeiture requires sworn evidentiary proof or live courtroom demonstration of unlawful coercion",
        "Evelyn Reid's newly photographed lower-margin codicil voids any signatory heir's revocation standing if that heir acts for concealed private commercial profit over Mill Creek land"
      ],
      "hard_invariants": [
        "Any compulsion used by Damian or Henrik inside the Courthouse immediately voids sanctuary and exposes Clara Reid to felony accessory custody",
        "Investigator Galloway enforces every clause strictly under Virginia statutory evidence rules regardless of personal sympathy"
      ],
      "intensity_driver": "caldwell_standing_forfeited_reid_stewardship_active",
      "collision_warnings": [
        "pc_damian: collides with trg_hearth_threshold_covenant, trg_evelyn_cornerstone_reid_veto",
        "npc_clara: collides with trg_vervain_immunity_gate, trg_hearth_threshold_covenant, trg_evelyn_cornerstone_reid_veto",
        "npc_henrik: collides with trg_hearth_threshold_covenant, trg_evelyn_cornerstone_reid_veto",
        "npc_catherine_caldwell: collides with trg_evelyn_cornerstone_reid_veto"
      ]
    },
    {
      "trigger_id": "trg_evelyn_cornerstone_reid_veto",
      "name": "Evelyn's Cornerstone Bloodline Mandate",
      "status": "active",
      "targets": [
        "pc_damian",
        "npc_clara",
        "npc_henrik",
        "npc_catherine_caldwell"
      ],
      "alert": "TIMER_TICKING (40.45h / 48.0h)",
      "condition": "Unsealing Evelyn Reid's third 1864 diary page activates her sworn cornerstone rider: upon proving Caldwell commercial self-dealing and presenting Evelyn's brass portrait tin beside the Charter on the public record, lawful sanctuary custody transfers exclusively to Clara Reid, provided both Halvorsens commit to timber restitution and zero non-consensual compulsion inside Bramwell County limits.",
      "exceptions": [
        "Does not shield Halvorsen Manor from lawful criminal warrants for physical violence",
        "Pauses only if Clara Reid formally revokes sanctuary in writing before a Virginia magistrate"
      ],
      "hard_invariants": [
        "Any proven non-consensual compulsion by Damian or Henrik inside Bramwell County limits collapses sanctuary instantly",
        "Establishes Clara Reid as sovereign living custodian rather than passive ward"
      ],
      "intensity_driver": "clara_reid_sole_sanctuary_custodian_48h_probation",
      "collision_warnings": [
        "pc_damian: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal",
        "npc_clara: collides with trg_vervain_immunity_gate, trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal",
        "npc_henrik: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal",
        "npc_catherine_caldwell: collides with trg_1864_sanctuary_reciprocity_seal"
      ]
    },
    {
      "trigger_id": "trg_pruitt_escrow_candor_rider",
      "name": "The County-Line Margin Audit",
      "status": "active",
      "targets": [
        "npc_leland_pruitt"
      ],
      "alert": "TIMER_TICKING (5.5h / 23.5h)",
      "condition": "Whenever Richmond banker Leland Pruitt prepares to execute any bond acceleration, municipal lien, or private disbursement touching Mill Creek or Bramwell Crossing, he feels an urgent fiduciary duty to read every beneficial owner, hidden $1.4M Schedule C payout account, and Friday 5:00 PM margin figure aloud in the presence of any state regulator or credentialed Virginia journalist within earshot, rationalizing it as airtight personal SEC and Sarbanes-Oxley whistle-blower insulation.",
      "exceptions": [
        "Pauses automatically under formal state or federal courtroom oath",
        "Suspends immediately if Clara Reid speaks 'Close the ledger' or if Pruitt faces imminent physical threat",
        "Expires automatically Friday 6:00 PM (2026-11-06T18:00:00Z)"
      ],
      "hard_invariants": [
        "Planted 0.6 miles east of Bramwell County limits outside Clause Four's territorial county seal",
        "Pruitt retains 100% of his memory, sharp financial intellect, and executive pride"
      ],
      "intensity_driver": "Armed for Friday 11:00 AM Town Hall bond hearing before Galloway and Isabel"
    }
  ],
  "entities_folded_state": {
    "pc_damian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_library",
        "emotional": "wry_grounded_warmth -> unarmored_devoted_stillness",
        "blood_thirst": "managed",
        "knowledge_gained": "48h_state_ultimatum_and_1864_sanctuary_charter",
        "medical_injury": "vervain_flushed_healing_bandaged"
      }
    },
    "npc_clara": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "county_line_tavern",
        "age": 25,
        "role": "municipal_archivist_and_sole_sanctuary_custodian",
        "emotional": "grounded_civic_resolve -> rattled_urgent_clarity",
        "vervain_protected": false,
        "social_relational": "sovereign_chosen_partner_intimate_bond",
        "psychological_defense": "fake_compliance_bluff_active",
        "knowledge_gained": "schedule_c_1_4m_funded_three_offbook_hunters",
        "cognitive_beliefs": "both_brothers_share_1864_past_and_damian_risks_restraint",
        "clothing_appearance": "slate_gray_knit_sweater_no_locket"
      }
    },
    "npc_henrik": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_porch",
        "age": 160,
        "role": "restrained_vampire_brother",
        "emotional": "humbled_open_stewardship -> grim_reluctant_guard",
        "social_relational": "challenges_damian_hollow_control",
        "knowledge_gained": "martha_took_only_original_charter_at_0618"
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
        "location": "bramwell_chronicle_newsroom",
        "age": 27,
        "role": "journalist_compelled_informant",
        "emotional": "iron_press_autonomy -> blistering_civic_command",
        "cognitive_beliefs": "fully_autonomous_and_aware_of_killswitch",
        "knowledge_gained": "penn_weaponized_friday_cabernet_compulsion_under_oath",
        "social_relational": "cuts_off_damian_supports_clara_public_records"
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
        "location": "bramwell_chronicle_newsroom",
        "role": "county_deputy_procedural_check",
        "emotional": "unshakable_hallway_poise -> grit_fugitive_alert",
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
        "location": "halvorsen_manor_front_gate",
        "age": 44,
        "role": "suspended_state_investigator_unarmed_witness",
        "vervain_protected": true,
        "emotional": "grim_two_front_warning -> unbendable_principled_stand",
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
        "location": "courthouse_hearing_room",
        "age": 38,
        "role": "richmond_appellate_litigator_caldwell_heir",
        "vervain_protected": true,
        "emotional": "icy_clause_four_pivot -> scorched_earth_bond_siege"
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
        "location": "county_line_tavern",
        "emotional": "guarded_concealed_schedule_c -> sharp_whistleblower_cya_resolve",
        "knowledge_gained": "clara_glimpsed_unfiled_1_4m_schedule_c"
      }
    },
    "npc_mayor_odom": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "founders_archive_vault",
        "emotional": "civic_desperation -> unsettled_doubt_about_pruitt",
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
    }
  },
  "fog_of_war_knowledge": {
    "npc_clara": {
      "knows": [
        "Martin Galloway lost his state badge for 24 hours yet still showed up at their iron gate in the dark",
        "Ray Dillard's crew just lit three red-vervain flares along the tree line as Catherine Caldwell texted an 11:00 AM Town Hall vs. 5:00 PM burn ultimatum"
      ],
      "falsely_believes": [
        "None of her illusions remain; she sees the full lethal cost of Friday clearly"
      ],
      "hides": [
        "Steady, bright resolve holding Evelyn's 1864 brass portrait tin tight in her coat pocket while refusing to reach for her vervain locket upstairs"
      ],
      "must_not_know": [
        "Exact tactical route Ray Dillard's two Richmond specialists are taking through the northeast hemlock cut"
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
        "He just pulled a live brass trip-wire coated in fresh red-vervain resin fifty yards down the timber drive",
        "Three red-vervain thermal flares just hissed crimson across the hemlock ridge five minutes before Friday"
      ],
      "falsely_believes": [
        "Only three hired gunmen are out in those pines rather than knowing whether Caldwell herself is watching from Route 29"
      ],
      "hides": [
        "Calm, lethal 1864 readiness standing shoulder-to-shoulder beside Damian and Clara without an ounce of old fraternal division left"
      ],
      "must_not_know": [
        "Whether Deputy Harlan's lone county cruiser can block the bridge road fast enough once gunfire starts"
      ]
    },
    "npc_isabel": {
      "knows": [
        "Marshals Bledsoe and Kowalski were recalled to Richmond at 8:00 PM on Caldwell's administrative complaint",
        "Pruitt's Schedule C $1.4M account funded fugitive Ray Dillard's armed crew near Mill Creek Bridge, and Arthur Penn just had another bizarre ink-triggered meltdown at Mayor Odom's house"
      ],
      "falsely_believes": [
        "She only suspects Damian pulled another clever trick near the county line tonight without knowing the exact Sarbanes-Oxley clause"
      ],
      "hides": [
        "Fierce journalistic excitement knowing Friday 11:00 AM Town Hall with live broadcast cameras could blow Richmond's entire syndicate apart"
      ],
      "must_not_know": [
        "Exact wording of trg_pruitt_escrow_candor_rider or Clara's 'Close the ledger' killswitch"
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
        "At 9:05 PM Arthur Penn showed up at Mayor Genevieve Odom's house trying to sign a private-security timberland waiver, froze mid-signature, and shouted about Elias Penn's 1864 forged 312 acres until Mayor Odom threw him off her porch and called dispatch",
        "A patrol witness spotted Beat 37 stairwell fugitive Ray Dillard and two armed Richmond men unloading red-vervain flares and silver wire near Old Mill Creek Bridge twenty minutes ago"
      ],
      "falsely_believes": [
        "Arthur Penn is simply losing his mind from stress and guilt over Monday's bank scandal"
      ],
      "hides": [
        "Deep protective grit knowing he is now the sole county badge backing Martin Galloway tonight"
      ],
      "must_not_know": [
        "Damian planted trg_penn_ledger_candor_vow on Penn Sunday night"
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
        "His Richmond bureau director suspended his state badge for 24 hours at 11:10 PM on Catherine Caldwell's retaliatory ethics filing",
        "Ray Dillard's crew just ignited three red-vervain flares along Halvorsen Manor's tree line five minutes before Friday midnight"
      ],
      "falsely_believes": [
        "Caldwell's extraction crew plans mainly to terrorize Clara into signing the waiver rather than storming the house immediately"
      ],
      "hides": [
        "Steely, quiet fury that drove him to drive up this gravel lane without a state badge rather than let hired mercenaries burn an honest archivist's town"
      ],
      "must_not_know": [
        "Damian planted trg_pruitt_escrow_candor_rider on Leland Pruitt past the county stone five hours ago"
      ]
    },
    "npc_clerk_hollis": {
      "knows": [
        "Richmond banker Leland Pruitt just walked into Mayor Odom's office with Catherine Caldwell carrying a voluntary Reid-Line Sanctuary Waiver and municipal freeze notices",
        "His thirty-year conscience tells him Clara Reid deserves five hours' warning before they corner her at the Archive"
      ],
      "falsely_believes": [
        "He is simply returning a decent colleague's kindness after surviving Wednesday's hearing"
      ],
      "hides": [
        "Real worry for his own county pension fund if Piedmont Heritage freezes town accounts Friday"
      ],
      "must_not_know": [
        "Damian ever planted a temporary compulsion on him Monday morning"
      ]
    },
    "npc_catherine_caldwell": {
      "knows": [
        "Her Caldwell-bloodline revocation standing is permanently forfeited on the Virginia Heritage record, and Martin Galloway holds a timestamped photo of her 9:30 PM meeting with banker Leland Pruitt",
        "Clara Reid now holds sole lawful custody of the Sanctuary Charter, making Clara the exact public target for Friday 5:00 PM's $40M municipal bond default"
      ],
      "falsely_believes": [
        "Turning Bramwell Crossing's mayor and townspeople against Clara over waterworks and school payroll will force Clara to sign a voluntary Reid-Line Sanctuary Waiver by Friday noon"
      ],
      "hides": [
        "Ice-cold fury already calculating two parallel strikes: Leland Pruitt's municipal foreclosure hammer AND an off-book extraction contract through Ray Dillard"
      ],
      "must_not_know": [
        "Damian is willing to track Leland Pruitt past the county boundary line tomorrow evening"
      ]
    },
    "npc_leland_pruitt": {
      "knows": [
        "Damian Halvorsen sat squarely across from his booth 0.6 miles east of Bramwell County and stared straight into his eyes",
        "A sudden, razor-clear Sarbanes-Oxley conviction just crystallized in his own mind: he will NOT go to Virginia federal prison covering up Caldwell's $1.4M Schedule C payout when regulators and reporters show up at 11:00 AM Town Hall tomorrow"
      ],
      "falsely_believes": [
        "His sudden resolve to dump Schedule C's beneficial owners onto the public record tomorrow is purely his own sharp Wall Street CYA instinct"
      ],
      "hides": [
        "Cold spite knowing Caldwell already wired $1.4M from Schedule C to Ray Dillard's three-man extraction team"
      ],
      "must_not_know": [
        "Damian just planted trg_pruitt_escrow_candor_rider directly into his executive judgment"
      ]
    },
    "npc_mayor_odom": {
      "knows": [
        "Piedmont Heritage's $40M bond default threatens Bramwell Crossing's municipal waterworks bond and school payroll Monday unless resolved by Friday 5:00 PM",
        "Clara Reid just caught Leland Pruitt hiding a suspicious Schedule C disbursement sheet right in front of her eyes"
      ],
      "falsely_believes": [
        "Signing Clara's sanctuary waiver is the fastest, cleanest way to protect her townspeople's water and paychecks"
      ],
      "hides": [
        "A flicker of sharp unease watching how fast Leland Pruitt snatched that Schedule C page back out of Clara's reach"
      ],
      "must_not_know": [
        "Arthur Penn is about to show up at her kitchen table tonight with a private-security timber waiver that sets off his ink compulsion in her living room"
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 47,
      "timestamp": "2026-11-05T07:50:00Z",
      "scene_title": "Morning After the Ledger",
      "player_input": "I fast-forward ten hours and ten minutes across the fade-to-black to seven-fifty Thursday morning inside Halvorsen Manor's sunlit kitchen, leaning warmly against the marble island while Clara pours two steaming mugs of real pour-over coffee in a soft slate-gray knit sweater with her throat completely clear of vervain. Smiling wryly as she hands me the dark ceramic mug without mocking my cavalry-scout brewing this time, I glance cleanly toward the terrace doors as Henrik strides in holding Thursday morning's fresh Blue Ridge Chronicle front page right as Clara's phone rings with County Clerk Walter Hollis's name flashing on the screen.",
      "clean_script": "INT. HALVORSEN MANOR KITCHEN - MORNING\n\nBright Thursday sun spills across marble. CLARA hands Damian a steaming stoneware mug in a soft slate-gray sweater, no locket at her throat, just as HENRIK lays Thursday's Blue Ridge Chronicle flat on the island.\n\nCLARA\n(warm, dry amusement curling softly as she lifts her own mug)\nThere. Real pour-over coffee, zero scorched cavalry beans, and look at Isabel's banner headline. 'Richmond Syndicate Holds Mill Creek Water Bonds Hostage.' She kept every word of her promise without doing us a single personal favor.\n\nHENRIK\nShe hit them hard, Clara, and they hit back before dawn. Also, a gray Richmond sedan crept past our timber line twice in the rain around two AM. Deputy Harlan is running the partial plate now.\n\nClara's phone vibrates briskly beside the newspaper. She taps speakerphone cleanly.\n\nCLERK HOLLIS (V.O.)\n(courteous, brisk and unhurried)\nGood morning, Clara. Walter Hollis down at the Clerk's annex. My head feels clear as mountain glass today, and thirty years of county duty says you deserve fair warning. Richmond banker Leland Pruitt walked into Mayor Genevieve Odom's office at seven-thirty beside Catherine Caldwell. They are bringing a voluntary Reid-Line Sanctuary Waiver straight to your Founders' Archive desk at one-fifteen sharp.\n\nCLARA\nThank you, Walter. Truly. What did Pruitt tell Mayor Odom?\n\nCLERK HOLLIS (V.O.)\nShowed her a bond cross-default schedule freezing Bramwell's municipal waterworks and county school payroll Friday at five PM unless you sign away Evelyn's sanctuary before tomorrow noon. Mayor Odom is white as chalk, Clara. My own pension rides on that ledger too, yet I know a Richmond shakedown when I smell one. Watch his fine print.\n\nThe call clicks off. HENRIK looks squarely across the island at Damian.\n\nHENRIK\nNotice which clause Caldwell just aimed at, Damian. Evelyn's cornerstone rider pauses if the living Reid heir revokes sanctuary voluntarily in writing. You cannot out-stare an honest small-town mayor terrified her teachers will not get paid Monday.\n\nCLARA\n(setting her mug down cleanly, steady as iron)\nGood thing I never planned on staring down Genevieve Odom. Let Leland Pruitt bring his bond schedule into my Archive at one-fifteen. If there is a single crooked line in forty million dollars of Richmond debt, we find it on my desk."
    },
    {
      "beat_id": 48,
      "timestamp": "2026-11-05T13:15:00Z",
      "scene_title": "The Town Against the Charter",
      "player_input": "I fast-forward five hours and twenty-five minutes to one-fifteen Thursday afternoon inside the Founders' Archive reading room, standing calmly near the oak map table beside Henrik with both hands tucked lightly in my coat pockets while Clara sits composed behind her restored municipal desk facing Mayor Genevieve Odom, Catherine Caldwell, and unshielded Richmond banker Leland Pruitt. Catching zero trace of bitter vervain anywhere on Pruitt's tailored cashmere collar as he slides a crisp voluntary Reid-Line Sanctuary Waiver across Clara's blotter, I let Clara dissect his municipal bond covenants cleanly and ask Pruitt mildly why a respectable Virginia bond officer seems so eager to drive back out of Bramwell County by six o'clock tonight.",
      "clean_script": "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\nAfternoon sun slants across oak tables. LELAND PRUITT (54), silver-haired in tailored cashmere, slides a crisp voluntary Reid-Line Sanctuary Waiver across CLARA's desk beside CATHERINE CALDWELL and an exhausted MAYOR GENEVIEVE ODOM (56).\n\nMAYOR ODOM\n(slapping her palm once against oak, voice raw with strain)\nLook at those numbers, Clara! You grew up on Maple Street. Your aunt taught third grade at Bramwell Elementary! Are you genuinely telling me one stone manor house is worth freezing school payroll and town water bonds for two thousand neighbors Friday at five?\n\nCLARA\nGenevieve, look past the cover sheet before you let Richmond scare you. Mr. Pruitt claims these forty million dollars sit strictly in municipal water escrow, yet his acceleration packet just flashed an unfiled Schedule C routing one point four million through a private Cayman disbursement line. Show the Mayor Schedule C, Mr. Pruitt.\n\nPruitt's manicured hand whisks the cream sheet smoothly back beneath his calfskin flap, clicking the brass latch shut without blinking.\n\nLELAND PRUITT\nInternal syndicate reserves are strictly proprietary, Miss Reid, and quite outside a small-town archivist's grade. As for your quiet friend's question about my timetable, I have zero desire to spend another evening eating lukewarm diner meatloaf inside Bramwell County. At six o'clock sharp I stop across the river bridge at the Blue Ridge County-Line Tavern for one decent scotch, and by ten tonight Richmond locks default acceleration unless your signature lands before Friday noon.\n\nCATHERINE CALDWELL\nThink carefully tonight, Clara. Eleven AM emergency Town Hall is already posted for tomorrow morning. Bring the signed waiver, or face your own neighbors empty-handed.\n\nCaldwell and Pruitt sweep cleanly out through the brass doors. MAYOR ODOM lingers two seconds at the threshold, eyeing the empty spot where Schedule C sat.\n\nMAYOR ODOM\n(voice dropping low, weary and honest)\nI do not trust that banker's smile any more than you do, Clara. Still, if those water accounts freeze tomorrow at five, trust will not pay a single mechanic or teacher. Find me real proof before eleven AM tomorrow, or I have to back the waiver.\n\nThe heavy door closes. CLARA turns straight toward Damian and HENRIK, eyes bright and razor-clear.\n\nCLARA\nOne point four million buried on an unfiled Schedule C. No vervain anywhere near Leland Pruitt's collar. And the Blue Ridge County-Line Tavern sits six-tenths of a mile east of the Bramwell County Seal. Do not say a word yet, Damian. Let us drive back to the porch and talk like adults about what crossing that line costs."
    },
    {
      "beat_id": 49,
      "timestamp": "2026-11-05T17:40:00Z",
      "scene_title": "Half a Mile Past the Seal",
      "player_input": "I fast-forward four hours and twenty-five minutes to five-forty Thursday dusk on Halvorsen Manor's cold cedar porch, weighting the yellowed eighteen sixty-four Bramwell County boundary survey across the rail with two brass keys while forty minutes tick between us and Leland Pruitt's six o'clock single-malt stop. Looking straight into Clara's clear, unshielded eyes before touching a car door in strict obedience to our Unshielded Threshold Covenant, I lay every word of my proposed clause on the rail: zero compulsion inside Bramwell County limits, zero memory erasure, and a strict fiduciary candor rule planted on unshielded Pruitt six-tenths of a mile east of the county stone at the County-Line Tavern so he reads Schedule C's hidden accounts aloud tomorrow before Galloway and Isabel, wired straight to Clara's 'Close the ledger' killswitch.",
      "clean_script": "EXT. HALVORSEN MANOR FRONT PORCH - DUSK\n\nCopper twilight chills the porch rail. HENRIK slaps his flat palm beside the yellowed 1864 county survey map, glaring straight across the brass lantern at Damian.\n\nHENRIK\nSix-tenths of a mile past a granite boundary stone, Damian? Remember Friday night's honor wager in that library? Remember Evelyn's ink we chipped out of limestone before dawn yesterday? A technical loophole half a mile east of the county seal is still your oldest parlor trick wearing a Richmond lawyer's collar.\n\nCLARA\nStop, Henrik. Do not give me a sermon unless you are holding a cleaner way to stop forty million dollars from freezing Bramwell Elementary's payroll tomorrow at five.\n\nHENRIK\n(voice dropping hard and grim)\nYou know I am not, Clara. Which is why I hate watching him reach for his eyes twenty hours after you both finally dropped the armor. Once it works cleanly once, it is always easier the second time.\n\nCLARA lifts her gaze squarely to Damian, unshielded, utterly clear, without a trace of warmth hiding the weight of her words.\n\nCLARA\nListen to me carefully, Damian. I am not pretending a county line makes this pure. If we let Leland Pruitt drive back to Richmond hiding Schedule C, two thousand neighbors pay for our clean conscience by Monday. So you have my consent under three iron rules, and not one inch wider.\n\nCLARA\nFirst: zero memory erasure. Leland Pruitt remembers every second you sat across from him. Second: his mind stays razor-sharp, zero harm, strictly fiduciary candor over Schedule C before state regulators or Virginia press, expiring Friday at six PM. Third: I ride with you, verify the granite county marker with my own eyes, and wait inside that tavern vestibule holding 'Close the ledger' live.\n\nHENRIK steps back quietly toward the dark gravel drive, grabbing his heavy coat off the bench.\n\nHENRIK\nThen I hold the ridge road here until you return. If that gray Richmond sedan comes back tonight, it finds me waiting.\n\nCLARA\n(resting two quiet fingers briefly on Damian's sleeve, voice low and honest)\nUnderstand one last thing before you turn the ignition, Damian. Even when it saves this town, watching you use your eyes again still costs something between us. Do not lie to either of us and pretend it is free."
    },
    {
      "beat_id": 50,
      "timestamp": "2026-11-05T18:25:00Z",
      "scene_title": "The County-Line Margin Audit",
      "player_input": "Forty-five minutes later at six-twenty-five Thursday evening, after idling briefly beside the rain-wet granite Bramwell County boundary marker so Clara verifies the six-tenths-of-a-mile margin with her own eyes before taking her post inside the glass vestibule of the Blue Ridge County-Line Tavern, I walk quietly across the dim mahogany barroom and slide opposite Leland Pruitt's single-malt glass. Leaving his sharp financial mind and memory completely unerased per every word of Clara's covenant, I catch his unshielded eyes cleanly over his leather portfolio and seat a surgical fiduciary candor compulsion: whenever he prepares to execute any bond acceleration, municipal lien, or private disbursement touching Mill Creek or Bramwell Crossing, he feels an urgent Sarbanes-Oxley whistle-blower duty to read every beneficial owner, hidden Schedule C payout account, and Friday margin figure aloud before any state regulator or credentialed Virginia journalist within earshot, pausing under sworn court oath or physical threat, suspending instantly if Clara says 'Close the ledger,' and expiring automatically Friday at six PM.",
      "clean_script": "INT. BLUE RIDGE COUNTY-LINE TAVERN - EVENING\n\nRain streaks the glass east of the county boundary stone. LELAND PRUITT meets Damian's steady gaze across the booth; his posture stiffens once, sharp focus locking neatly in place.\n\nLELAND PRUITT\nRemarkable audacity, following a senior vice president past a county bridge to lecture me on fiduciary liability. Though frankly, Halvorsen, you just reminded me of something my own compliance counsel ought to have hammered home Tuesday. I am not taking a federal Sarbanes-Oxley wire indictment to hide Catherine Caldwell's offshore Schedule C disbursement. Tomorrow at eleven AM Town Hall, if a state investigator or credentialed reporter sits in that room, every beneficial owner and account line goes straight onto the public record so my own license stays spotless.\n\nPruitt slaps cash beneath his glass and leans in coldly.\n\nLELAND PRUITT\nDo not congratulate yourself yet, Halvorsen. You think my bond notice or a Richmond compliance inquiry is your worst headache tomorrow? Check where that one point four million on Schedule C wired last night at nine o'clock. Catherine Caldwell did not hire appellate clerks after yesterday's hearing. She paid three off-book men who do not care one damn where Bramwell's county stone sits, and they are not waiting for eleven AM Town Hall.\n\nThe door chimes behind Pruitt. CLARA steps cleanly from the vestibule beside the booth.\n\nCLARA\nYou kept every single word of our covenant, Damian. Zero erasure, six-tenths of a mile past the county stone, and it still chilled my blood watching how effortlessly you turned a Wall Street banker's mind inside out in four seconds flat without even ruffling his arrogance. That was what you tried on my steps six nights ago when my locket held.\n\nCLARA\nWe unpack what that looked like later, once nobody is bleeding in our woods. Right now, one point four million wired last night to three off-book men means Henrik is standing alone in the dark timber beside our iron gate. Call Henrik on the drive back, and take me straight to the Chronicle newsroom. Martin Galloway and Isabel need to hear every word Pruitt just dropped before nine o'clock."
    },
    {
      "beat_id": 51,
      "timestamp": "2026-11-05T21:15:00Z",
      "scene_title": "Press Ink and Silver Wire",
      "player_input": "I fast-forward two hours and fifty minutes to nine-fifteen Thursday night inside the bright, ink-scented newsroom of the Blue Ridge Chronicle as downstairs presses hum through the floorboards, arriving cleanly beside Clara and a rain-dusted Henrik after double-locking Halvorsen Manor's iron gate. Stepping up to Isabel's cluttered layout table where Investigator Martin Galloway stands grimly beside a recalled-marshal dispatch fax, I lay Leland Pruitt's exact Schedule C one-point-four-million payout warning straight onto the table without softening a syllable, right as the glass newsroom door flies wide and Deputy Cole Harlan strides in holding an unsigned Mill Creek timberland waiver and a crackling dispatch sheet.",
      "clean_script": "INT. BLUE RIDGE CHRONICLE NEWSROOM - NIGHT\n\nDownstairs printing presses hum beneath linoleum. INVESTIGATOR GALLOWAY taps a crisp Richmond recall fax beside ISABEL's spreadsheets just as DEPUTY HARLAN pushes briskly through the glass door holding an unsigned county waiver.\n\nINVESTIGATOR GALLOWAY\nRichmond recalled Marshals Bledsoe and Kowalski at eight PM sharp on an emergency administrative complaint filed by Catherine Caldwell's managing partner. So your banker's warning about three off-book men just turned very real.\n\nDEPUTY HARLAN\n(slapping the unsigned waiver cleanly onto Isabel's layout table)\nGets worse, Investigator, and stranger too. Ten minutes ago Councilman Arthur Penn sat at Mayor Genevieve Odom's kitchen table trying to sign this private-security timberland access waiver for Mill Creek. Moment his ballpoint touched paper, Penn froze upright and started hollering about Elias Penn's forged three hundred and twelve timber acres and eleven cellar witnesses right in Mayor Odom's face.\n\nDEPUTY HARLAN\nMayor Odom threw him off her porch and called dispatch, which got my patrol car looking at Mill Creek Bridge. Witness spotted courthouse stairwell fugitive Ray Dillard and two armed Richmond men unloading red-vervain thermal flares and silver wire out of a gray sedan twenty minutes ago.\n\nISABEL turns slowly from Harlan's sheet straight onto Damian, red grease pencil steady in her hand.\n\nISABEL\nThird time Arthur Penn turned into an eighteen sixty-four town crier the instant ink hit paper, and suddenly Leland Pruitt decides outside the county line to volunteer Schedule C tomorrow? Do not look innocent, Damian. You never stop pulling invisible strings even when the roof is catching fire.\n\nISABEL\nListen cleanly, both of you. I am not running cover for Halvorsen Manor. Still, Catherine Caldwell does not get to send armed thugs into my county and blackmail two thousand voters with crooked water bonds. Tomorrow at eleven AM Town Hall, I bring two regional broadcast cameras straight into Leland Pruitt's face.\n\nINVESTIGATOR GALLOWAY\nAnd I will stand beside your cameras at eleven AM, Miss Isabel. Right now, Mr. Halvorsen, get Miss Reid and your brother home behind stone walls. I am running one check at the station, then driving straight up your ridge road before midnight."
    },
    {
      "beat_id": 52,
      "timestamp": "2026-11-05T23:55:00Z",
      "scene_title": "Five Minutes to Friday",
      "player_input": "I fast-forward two hours and forty minutes to eleven-fifty-five Thursday night, five minutes before Friday midnight, standing beside Clara on the frost-slick gravel inside Halvorsen Manor's wrought-iron front gate with zero swagger left and every sense locked onto the dark hemlock ridge. Watching Henrik stride out of the mist holding a freshly snapped brass trip-wire smeared with pungent red vervain resin just as Martin Galloway's SUV headlights sweep calmly up our drive without a single state marshal behind him, I step half a pace clear of Clara's unshielded shoulder so she sees every move I make and ask Galloway flatly whether Richmond merely pulled his marshals, or whether Catherine Caldwell just took his badge too before tomorrow's eleven o'clock reckoning.",
      "clean_script": "EXT. HALVORSEN MANOR FRONT GATE - NIGHT\n\nFreezing mist clings to wrought iron. HENRIK steps from the pines holding a snapped brass trip-wire smeared wet with red vervain resin as INVESTIGATOR GALLOWAY climbs calmly out of his SUV, leather coat buttoned high, stainless flashlight in hand.\n\nHENRIK\nFifty yards down the timber cut, fresh red vervain resin still tacky on brass wire. Ray Dillard and his two hired friends are already sitting in our hemlocks.\n\nINVESTIGATOR GALLOWAY\nNot just my marshals, Mr. Halvorsen. Richmond suspended my state badge for twenty-four hours at eleven-ten tonight on Miss Caldwell's retaliatory complaint. Zero state cavalry until Saturday morning.\n\nCLARA\nThen why drive up a dark ridge road alone at five minutes to midnight, Investigator?\n\nINVESTIGATOR GALLOWAY\nBecause a twenty-four-hour desk suspension does not revoke my right to stand witness on a county road, Miss Reid. Deputy Harlan is holding Mill Creek Bridge right now on open Channel One so nobody blocks the town road. If Catherine Caldwell thinks hired thugs and Richmond desk calls clear the board before eleven AM Town Hall, she misread both of us.\n\nCrack! Three metallic hisses split the hemlock ridge, flooding the freezing mist crimson with burning red-vervain smoke. CLARA's phone chimes in the scarlet fog; she reads aloud evenly.\n\nCLARA\nText from Catherine Caldwell. 'Eleven AM Town Hall, Miss Reid. Sign the waiver before forty million defaults at five, or watch Bramwell Crossing learn what burns faster: town water bonds or Halvorsen Manor's oak doors.'\n\nHENRIK\nFive minutes to Friday, Damian. Three armed hunters ringing our hemlocks in red vervain smoke, seventeen hours until forty million defaults, Magistrate Fletcher's probation clock ticking over every breath inside this county seal, and your banker waiting for Isabel's broadcast cameras at eleven AM.\n\nINVESTIGATOR GALLOWAY\nKeep your probation clean, Mr. Halvorsen. Self-defense against armed trespassers firing vervain stands under Virginia law; one stray mind trick inside Bramwell County still hands Caldwell the gavel.\n\nCLARA\nNo locket, no running, and nobody takes Evelyn's gate tonight. Look at who chose to stand inside this drive with us, Damian. Tell us how we break their ring in the dark so we still walk into Town Hall clean at eleven."
    }
  ]
}
```
