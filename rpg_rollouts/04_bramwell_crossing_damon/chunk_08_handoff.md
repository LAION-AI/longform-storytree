# Season 2 Act II Handoff — *Bramwell Crossing: The Red Vervain* (Chunk 08, Beats 81–96)

## Season 2 Act I Settled Ledger (Beats 65–80 Complete)
- **Timeline & Countdown:** Advanced cleanly across 16 sequential beats from **Monday, Nov 23, 2026 (8:10 AM)** through **Thursday, Nov 26, 2026 (9:15 PM Thanksgiving Night)** — leaving **11 days** until **Monday, December 7, 2026 midnight** (both Eleanor Marsh's formal interstate hearing AND Evelyn Reid's newly revealed 1865 sunset clause).
- **Permanent Season 1 Costs Strictly Honored:** Halvorsen Manor's **312 Mill Creek timber acres** remain irrevocably deeded to the Bramwell Municipal Waterworks & School Endowment Trust (explicitly exempted by Marsh in Beat 68); **Henrik** carries his permanent silver-vervain shoulder scar rebuilding the white-oak west portico; **Cole Harlan** leads Bramwell County cleanly as Acting Sheriff; **Martin Galloway** operates out of punitive Blue Ridge rural exile; **Clara** stays unshielded by choice with her Hargrave-foundry brass locket in Vault Two and `"Close the ledger"` armed; **Isabel** remains fiercely unbought (refusing Beat 4 Creek Tavern absolution and breaking Friday's front-page arson story strictly on her own authority); **zero coerced minds** exist anywhere across Beats 65–80.
- **Season 2 Cast & Realignments:**
  - **Dr. Vivienne Hargrave (41)** — Cambridge-trained Tidewater botanist & seventh-generation heir of Alderbrook Hall; permanently steeped in frost-hardy *Verbena sanguinea hyemalis* sap (100% compulsion-proof). Shocked by Caldwell's violent misuse of her resin and Paul Hendricks's bribe of her steward, she signed `trg_alderbrook_winter_bloom_leverage` after witnessing Damian refuse to compel Julian Brooks — and just arrived soot-streaked on Halvorsen Manor's west portico (Beat 80) after Richmond arsonists torched Alderbrook's eastern glasshouse.
  - **Eleanor Marsh (52)** — Chief Registrar of Baltimore's Chesapeake Preservation Registry; proved incorruptible in Beat 78 by suspending corrupt Deputy Registrar **Paul Hendricks** immediately on Fletcher's record and revealing Baltimore guards seven surviving 1864 Eastern Seaboard covenants against a senior Richmond federal-banking tier. Still holds Damian strictly to Vivienne's Dec 7 subpoena and Clause Six.
  - **Julian Brooks (36)** — Forensic wax/parchment examiner; flipped completely uncompelled in Beat 74 via Isabel's dusk photo and Galloway's felony statute, authenticated Vault One 100% via overnight blind XRF assay (Beat 78), exposed Paul Hendricks's $15,000 rigged brass cylinder, and detected the authentic 1865 ink trace on Baltimore's Fourth Seal jacket.
- **Uncomfortable 1864 Truth Settled + New 1865 Bomb Armed:**
  - Damian confessed December 19, 1864 openly to Clara (Beat 70): his reckless compulsion sent 29-year-old **Nathaniel Hargrave** onto an iced James River ferry where he drowned, creating Thomas Hargrave's **Clause Six** (statewide Virginia zero-compulsion reversion). Damian's uncompelled restraint in Beat 74 healed Beat 70's breach (Beat 76–77).
  - **Beat 80 Cliffhanger:** Vivienne revealed **Evelyn Reid's November 18, 1865 counter-signature** pulled from the hidden velvet lining of the Fourth Seal mahogany box — establishing a **December 7, 2026 midnight sunset clause** expiring Halvorsen Manor's sanctuary permanently unless BOTH bloodlines (Reid and Hargrave) stand united before Eleanor Marsh!

## Seven Active Triggers Entering Chunk 08 (Beats 81–96)
1. `trg_vervain_immunity_gate` (Clara unshielded by choice; Vivienne permanently vervain-steeped)
2. `trg_hearth_threshold_covenant` (Healed and deepened via Goochland restraint; `"Close the ledger"` armed)
3. `trg_1864_sanctuary_reciprocity_seal` (Vault One 100% authenticated; interlocked with Clause Six & 1865 sunset clause)
4. `trg_red_vervain_cultivar_trace` (Alderbrook's eastern glasshouse torched; Vivienne holding living winter cutting & fire-rescued sales stubs)
5. `trg_chesapeake_charter_audit` (11 days to Dec 7; zero Halvorsen compulsion permitted; Vivienne subpoenaed)
6. `trg_fourth_seal_estoppel_injunction` *(NEW Beat 68)* (Summary Vault One seizure withdrawn; Dec 7 docket & mahogany Fourth Seal box active)
7. `trg_alderbrook_winter_bloom_leverage` *(NEW Beat 75)* (Symmetric glasshouse truce holding through arson & Isabel's Friday front page)

---

# Subagent Rollout Handoff Pack — Chunk 08

- **Scenario:** `bramwell_crossing_damon` — *Bramwell Crossing: The Red Vervain*
- **Beat Window:** Beat `81` → Beat `96` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-26T21:15:00Z` (Thursday, Nov 26, 2026 — 09:15 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_08_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `09`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 80)

```json
{
  "scenario_id": "bramwell_crossing_damon",
  "next_beat_id": 81,
  "current_clock_iso": "2026-11-26T21:15:00Z",
  "current_day_label": "Thursday, Nov 26, 2026 — 09:15 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_vervain_immunity_gate",
      "name": "Vervain Compulsion Hard Shield",
      "status": "active",
      "targets": [
        "npc_clara",
        "npc_sheriff_martha"
      ],
      "alert": "TIMER_DUE (36.0h >= 24.0h)",
      "condition": "Any eye-contact compulsion attempted against an adult wearing or ingesting fresh vervain fails silently—allowing a clever human to FAKE compliance while secretly gathering evidence against Damian.",
      "exceptions": [
        "Only breaks if vervain is physically removed AND leaves the bloodstream after 24 hours"
      ],
      "hard_invariants": [
        "Damian CANNOT compel Clara while obj_vervain_locket is intact; must win her trust or outmaneuver her without supernatural shortcuts"
      ],
      "intensity_driver": "caldwell_vervain_hard_shield_confirmed",
      "collision_warnings": [
        "npc_clara: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_chesapeake_charter_audit, trg_fourth_seal_estoppel_injunction"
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
      "alert": "TIMER_TICKING (22.92h / 24.0h)",
      "condition": "With Clara unshielded past 8:13 PM, Damian and Henrik swear zero compulsion on Clara, mandatory prior clause disclosure before compelling any Bramwell Crossing resident, and full transparency on 1864 records; if Clara speaks 'Close the ledger', any active non-lethal compulsion Damian deploys in town suspends immediately.",
      "exceptions": [
        "Lethal self-defense against an armed hunter firing vervain or silver suspends pre-disclosure for 15 minutes only, requiring full accounting afterward",
        "Does not bind Isabel's independent journalism or Sheriff Martha's county office"
      ],
      "hard_invariants": [
        "Clara remains completely uncompelled and sovereign with clear blood; any breach forfeits her trust permanently and sends the 1864 Coroner's Annex to State records"
      ],
      "intensity_driver": "healed_through_uncompelled_goochland_proof",
      "collision_warnings": [
        "pc_damian: collides with trg_1864_sanctuary_reciprocity_seal, trg_red_vervain_cultivar_trace, trg_chesapeake_charter_audit, trg_fourth_seal_estoppel_injunction, trg_alderbrook_winter_bloom_leverage",
        "npc_clara: collides with trg_vervain_immunity_gate, trg_1864_sanctuary_reciprocity_seal, trg_chesapeake_charter_audit, trg_fourth_seal_estoppel_injunction",
        "npc_henrik: collides with trg_1864_sanctuary_reciprocity_seal, trg_red_vervain_cultivar_trace, trg_chesapeake_charter_audit, trg_fourth_seal_estoppel_injunction"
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
      "alert": "TIMER_DUE (484.33h >= 24.0h)",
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
        "pc_damian: collides with trg_hearth_threshold_covenant, trg_red_vervain_cultivar_trace, trg_chesapeake_charter_audit, trg_fourth_seal_estoppel_injunction, trg_alderbrook_winter_bloom_leverage",
        "npc_clara: collides with trg_vervain_immunity_gate, trg_hearth_threshold_covenant, trg_chesapeake_charter_audit, trg_fourth_seal_estoppel_injunction",
        "npc_henrik: collides with trg_hearth_threshold_covenant, trg_red_vervain_cultivar_trace, trg_chesapeake_charter_audit, trg_fourth_seal_estoppel_injunction"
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
      "intensity_driver": "nov_3_courier_bill_links_alderbrook_to_caldwell_llc",
      "collision_warnings": [
        "pc_damian: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_chesapeake_charter_audit, trg_fourth_seal_estoppel_injunction, trg_alderbrook_winter_bloom_leverage",
        "npc_henrik: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_chesapeake_charter_audit, trg_fourth_seal_estoppel_injunction",
        "npc_investigator_galloway: collides with trg_chesapeake_charter_audit",
        "npc_isabel: collides with trg_alderbrook_winter_bloom_leverage"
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
      "alert": "TIMER_TICKING (60.75h / 720.0h)",
      "condition": "Catherine Caldwell's felony booking tripped an automated 30-day Continental Charter Audit filed by Eleanor Marsh of Baltimore's Chesapeake Preservation Registry, demanding formal interstate inspection of a missing fourth 1864 Halvorsen seal on December 7, 2026.",
      "exceptions": [
        "Interstate Heritage Registry cannot execute summary seizure before the 30-day statutory December 7 inspection hearing",
        "Clara Reid's permanent county stewardship holds full local standing unless the missing fourth 1864 seal supersedes Evelyn's codicil"
      ],
      "hard_invariants": [
        "Zero Halvorsen compulsion permitted during the 30-day audit window under permanent Clause Four county law"
      ],
      "intensity_driver": "vivienne_hargrave_subpoenaed_for_dec_7_hearing",
      "collision_warnings": [
        "pc_damian: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_red_vervain_cultivar_trace, trg_fourth_seal_estoppel_injunction, trg_alderbrook_winter_bloom_leverage",
        "npc_clara: collides with trg_vervain_immunity_gate, trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_fourth_seal_estoppel_injunction",
        "npc_henrik: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_red_vervain_cultivar_trace, trg_fourth_seal_estoppel_injunction",
        "npc_investigator_galloway: collides with trg_red_vervain_cultivar_trace"
      ]
    },
    {
      "trigger_id": "trg_fourth_seal_estoppel_injunction",
      "name": "The Fourth-Seal Interstate Estoppel Order",
      "status": "active",
      "targets": [
        "pc_damian",
        "npc_clara",
        "npc_henrik",
        "npc_eleanor_marsh"
      ],
      "alert": "TIMER_TICKING (8.17h / 336.0h)",
      "condition": "Invoked under Baltimore's December 19, 1864 Chesapeake Interstate Registry Protocol; freezes all 1864 Halvorsen and Reid holdings through December 7, 2026 and triggers automatic sanctuary revocation review if (1) any primary 1864 record is concealed after sworn demand, (2) any Halvorsen exercises supernatural compulsion anywhere during the 30-day audit window, or (3) Tidewater heir Dr. Vivienne Hargrave presents an authenticated unbroken fourth-seal counterpart.",
      "exceptions": [
        "Cannot touch Bramwell Crossing's permanently recorded 312-acre Municipal Waterworks & School Endowment Trust deed",
        "Requires Virginia Magistrate countersignature or sworn proof of concealment before physical Vault One seizure",
        "Narrows to formal mediation if the 1864 Tidewater blood-debt restitution ledger is produced intact"
      ],
      "hard_invariants": [
        "Zero Halvorsen compulsion permitted anywhere during the audit window",
        "Clara Reid retains lawful Vault One keys unless proven personally complicit in concealing primary 1864 records"
      ],
      "intensity_driver": "summary_seizure_withdrawn_dec_7_docket_preserved",
      "collision_warnings": [
        "pc_damian: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_red_vervain_cultivar_trace, trg_chesapeake_charter_audit, trg_alderbrook_winter_bloom_leverage",
        "npc_clara: collides with trg_vervain_immunity_gate, trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_chesapeake_charter_audit",
        "npc_henrik: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_red_vervain_cultivar_trace, trg_chesapeake_charter_audit"
      ]
    },
    {
      "trigger_id": "trg_alderbrook_winter_bloom_leverage",
      "name": "The Alderbrook Glasshouse Mutual-Exposure Pact",
      "status": "active",
      "targets": [
        "pc_damian",
        "npc_vivienne_hargrave",
        "npc_julian_brooks",
        "npc_isabel"
      ],
      "alert": "ACTIVE_MONITOR",
      "condition": "Self-enforcing botanical and forensic deterrence pact signed at Alderbrook Hall: if Dr. Vivienne Hargrave ships a single gram of hybridized red vervain west of the James River or interferes with Julian Brooks's blind XRF assay, Isabel's embargoed isotope proof and Galloway's felony accessory trace to Caldwell's Nov 3 courier release immediately; if Damian breaches zero-compulsion restraint or tampers with Alderbrook's 1864 counterpart parchment, Vivienne files Nathaniel Hargrave's red-wax confession and Clause Six immediately with Eleanor Marsh.",
      "exceptions": [
        "Does not restrict Vivienne's lawful private botanical cultivation strictly inside Alderbrook Hall's Goochland conservatory",
        "Does not bind Isabel's independent Chronicle editorial timeline past her voluntary 24-hour embargo unless new felony supply evidence surfaces",
        "Suspends immediately if federal heritage preemption supersedes Virginia interstate registry jurisdiction"
      ],
      "hard_invariants": [
        "Zero supernatural compulsion exercised on any party; Vivienne remains permanently vervain-steeped and Julian Brooks remains wholly uncompelled and clear-minded",
        "Every signatory retains full adult agency, pride, and symmetric deterrence teeth"
      ],
      "intensity_driver": "blind_xrf_authenticated_vault_one_and_exposed_hendricks",
      "collision_warnings": [
        "pc_damian: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal, trg_red_vervain_cultivar_trace, trg_chesapeake_charter_audit, trg_fourth_seal_estoppel_injunction",
        "npc_isabel: collides with trg_red_vervain_cultivar_trace"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_damian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_library",
        "emotional": "settled_stewardship_and_purpose -> deeply_anchored_chosen_intimacy",
        "blood_thirst": "managed",
        "knowledge_gained": "48h_state_ultimatum_and_1864_sanctuary_charter",
        "medical_injury": "vervain_flushed_healing_bandaged"
      }
    },
    "npc_clara": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_west_portico",
        "age": 25,
        "role": "municipal_archivist_and_sole_sanctuary_custodian",
        "emotional": "luminous_reconciled_intimacy -> electrified_eleven_day_crucible",
        "vervain_protected": false,
        "social_relational": "permanent_unshielded_chosen_partner",
        "psychological_defense": "fake_compliance_bluff_active",
        "knowledge_gained": "evelyn_reid_signed_1865_dec_7_2026_midnight_sunset_clause",
        "cognitive_beliefs": "both_brothers_share_1864_past_and_damian_risks_restraint",
        "clothing_appearance": "slate_gray_knit_sweater_no_locket"
      }
    },
    "npc_henrik": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_kitchen",
        "age": 160,
        "role": "restrained_vampire_brother",
        "emotional": "serene_fraternal_trust -> humbled_transparent_kinship",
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
        "location": "goochland_river_landing",
        "age": 27,
        "role": "independent_investigative_journalist",
        "emotional": "flinty_unbought_autonomy -> permanent_sovereign_watchdog",
        "cognitive_beliefs": "fully_autonomous_and_aware_of_killswitch",
        "knowledge_gained": "photographed_brooks_ferry_dock_brass_cylinder_handoff",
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
        "location": "halvorsen_manor_west_portico",
        "role": "acting_sheriff_bramwell_county",
        "emotional": "steady_commanding_poise -> humbled_lawful_command",
        "knowledge_gained": "alderbrook_hall_hargrave_goochland_match"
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
        "location": "founders_archive_reading_room",
        "age": 44,
        "role": "reinstated_state_investigator_ig_whistleblower",
        "vervain_protected": true,
        "emotional": "unbendable_principled_stand -> scarred_incorruptible_resolve",
        "knowledge_gained": "hargrave_foundry_linked_to_clara_locket_and_december_ledger"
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
    },
    "npc_eleanor_marsh": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "courthouse_hearing_room",
        "age": 52,
        "role": "chief_registrar_chesapeake_preservation_registry",
        "emotional": "immaculate_institutional_poise -> ice_cold_incorruptible_resolve",
        "knowledge_gained": "deputy_paul_hendricks_bribed_alderbrook_steward_and_1865_stitch_exists"
      }
    },
    "npc_julian_brooks": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "goochland_ferry_inn",
        "age": 36,
        "role": "forensic_wax_and_parchment_examiner",
        "emotional": "collegial_scholarly_precision -> sober_principled_candor",
        "functional_or_digital_state": "concealed_unnumbered_wax_vial_in_xrf_case",
        "knowledge_gained": "exposed_deputy_registrar_paul_hendricks_tampering_scheme"
      }
    },
    "npc_vivienne_hargrave": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_west_portico",
        "age": 41,
        "role": "botanist_and_alderbrook_hall_heir",
        "vervain_protected": true,
        "emotional": "wary_peer_respect -> soot_stained_unbowed_alliance_threshold",
        "knowledge_gained": "alderbrook_eastern_glasshouse_torched_by_richmond_arsonists"
      }
    },
    "obj_1864_fourth_seal_counterpart": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_vivienne_hargrave",
        "spatial_location": "alderbrook_glasshouse_display_case",
        "physical_condition": "authenticated_unbroken_dec_19_1864_counterpart"
      }
    },
    "obj_brooks_blind_assay_protocol": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_clara",
        "spatial_location": "bramwell_courthouse_annex_lab",
        "physical_condition": "completed_315am_dual_custody_blind_xrf_printout_sealed"
      }
    },
    "obj_1865_evelyn_hargrave_sunset_addendum": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_vivienne_hargrave",
        "spatial_location": "halvorsen_manor_west_portico",
        "physical_condition": "authenticated_1865_velvet_lining_sunset_clause_signed_by_evelyn_reid"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_clara": {
      "knows": [
        "Arsonists torched Alderbrook's eastern glasshouse tonight in direct retaliation for Vivienne signing yesterday's pact and exposing Paul Hendricks",
        "Her own ancestor Evelyn Reid secretly met Thomas Hargrave in 1865, knew about Nathaniel Hargrave's drowning, and co-signed a hidden December 7, 2026 midnight sunset clause requiring Reid and Hargrave unity before Eleanor Marsh"
      ],
      "falsely_believes": [
        "None; her eyes are completely wide open to the eleven-day crucible ahead"
      ],
      "hides": [
        "Stunned awe recognizing Evelyn Reid's unmistakable cursive script on the 1865 photostat under falling sleet"
      ],
      "must_not_know": [
        "Who in Richmond's banking tier ordered tonight's arson"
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
        "Seven surviving 1864 Eastern Seaboard charters exist under Baltimore's watch, and an 1865 stitch sits inside Baltimore's Fourth Seal jacket",
        "December 7 still decides Halvorsen Manor's future unless Vivienne Hargrave stands down on Clause Six"
      ],
      "falsely_believes": [
        "Evelyn Reid never touched the Fourth Seal after December 1864"
      ],
      "hides": [
        "Deep troubled curiosity trying to remember what happened in November 1865 when Evelyn Reid traveled east toward Richmond for three days"
      ],
      "must_not_know": [
        "That Evelyn Reid secretly met Thomas Hargrave in 1865 and co-signed a hidden December 7, 2026 sunset clause"
      ]
    },
    "npc_isabel": {
      "knows": [
        "Her 24-hour embargo expired at 8:00 PM tonight just as Alderbrook Hall's eastern glasshouse went up in accelerant flames, handing her the biggest interstate corruption and arson story of her career",
        "She is printing the full Goochland-Baltimore-Richmond syndicate tie-in on the Chronicle's Friday morning front page—completely on her own editorial authority"
      ],
      "falsely_believes": [
        "Vivienne Hargrave and Clara Reid are bound purely by historic property treaties rather than immortal blood oaths"
      ],
      "hides": [
        "Razor-bright journalistic adrenaline watching Clara read Evelyn Reid's 1865 signature under the porch lamp"
      ],
      "must_not_know": [
        "What Damian really is beneath the sleet"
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
        "Julian Brooks stayed locked inside the Courthouse annex lab until 3:15 AM under strict dual chain of custody with Martin Galloway and produced a sealed authentic XRF printout",
        "Eleanor Marsh petitioned Magistrate Fletcher at 7:00 AM for an emergency 1:00 PM Thanksgiving pre-audit conference"
      ],
      "falsely_believes": [
        "Today's clean lab printout will wrap up Baltimore's interference before turkey dinner"
      ],
      "hides": [
        "Mild holiday grumpiness over missing half of his sister's Thanksgiving roast to guard a granite courtroom"
      ],
      "must_not_know": [
        "Supernatural history behind the 1864 seals"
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
        "Goochland fire marshals confirmed accelerant arson at Alderbrook Hall's eastern glasshouse three hours after Eleanor Marsh fired Paul Hendricks on the record",
        "Dr. Vivienne Hargrave handed him fire-singed shipping stubs linking Hendricks's Richmond banking backers straight to Catherine Caldwell's Piedmont Heritage syndicate"
      ],
      "falsely_believes": [
        "Evelyn Reid's 1865 sunset clause is strictly a brilliant nineteenth-century real-estate trust mechanism"
      ],
      "hides": [
        "Grim satisfaction escorting Vivienne Hargrave safely into Bramwell County right under Richmond's nose"
      ],
      "must_not_know": [
        "Supernatural biology behind the crimson vervain cutting in Vivienne's gloved hand"
      ]
    },
    "npc_clerk_hollis": {
      "knows": [
        "Eleanor Marsh of Baltimore's Chesapeake Preservation Registry arrived in Bramwell Crossing fourteen days early with Virginia judicial paperwork demanding Vault One and Vault Two inspection at 8:30 AM Tuesday",
        "She specifically asked for the 1864 Sanctuary Charter, Clara's brass locket in Vault Two, and certified inspection access to Halvorsen Manor's exterior masonry"
      ],
      "falsely_believes": [
        "Marsh is simply an unusually aggressive historic-preservation auditor checking paperwork after Catherine Caldwell's arrest"
      ],
      "hides": [
        "Genuine flustered worry that his peaceful post-Caldwell autumn just vanished before Thanksgiving"
      ],
      "must_not_know": [
        "Any supernatural element behind the 1864 Charter or brass locket"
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
    },
    "npc_eleanor_marsh": {
      "knows": [
        "Paul Hendricks is terminated and federal banking investigators are tracing the Richmond consortium that routed his $15,000 wire—the exact institutional tier that underwrote Catherine Caldwell's Piedmont Heritage syndicate",
        "Her Chesapeake Registry monitors seven surviving 1864 Eastern Seaboard sanctuary charters to prevent private commercial land grabs while holding signatory families strictly to treaty reciprocity",
        "She formally subpoenaed Dr. Vivienne Hargrave to testify in Bramwell Courthouse on December 7 as living Fourth-Seal signatory"
      ],
      "falsely_believes": [
        "Dr. Vivienne Hargrave is safely behind Alderbrook's iron gates preparing her legal brief tonight"
      ],
      "hides": [
        "Quiet, formidable awareness of far more nineteenth-century history than she ever puts into public court briefs"
      ],
      "must_not_know": [
        "That Evelyn Reid's 1865 sunset clause sits inside Vivienne Hargrave's mahogany box"
      ]
    },
    "npc_julian_brooks": {
      "knows": [
        "His authentic overnight blind XRF report cleared Clara's Vault One Charter completely, exposed Paul Hendricks's tampered brass cylinder, and caught an authentic 1865 secondary ink-and-wax trace stitched into Baltimore's master copy",
        "Eleanor Marsh spared his career on the spot because he brought the clean chemistry straight to the bench instead of burying it"
      ],
      "falsely_believes": [
        "His part in the Virginia mystery is safely finished once he flies back to Baltimore"
      ],
      "hides": [
        "Enormous quiet relief standing tall as an honest conservation scientist again"
      ],
      "must_not_know": [
        "Any supernatural history behind the Halvorsen brothers"
      ]
    },
    "npc_vivienne_hargrave": {
      "knows": [
        "Three hours ago professional arsonists torched Alderbrook Hall's eastern propagation house to destroy her botanical sales ledgers after Paul Hendricks's suspension hit Richmond",
        "She rescued the locked mahogany Fourth Seal box, one living frost-hardy crimson vervain cutting, and her grandfather's hidden 1865 inner-lining addendum signed by Evelyn Reid herself",
        "Evelyn Reid's 1865 addendum sets a strict December 7, 2026 midnight sunset clause voiding Halvorsen Manor's sanctuary forever unless Reid and Hargrave bloodlines stand united before Baltimore's Registry"
      ],
      "falsely_believes": [
        "Halvorsen Manor is merely an uneasy temporary fortress until December 7 rather than a home capable of genuinely healing 1864"
      ],
      "hides": [
        "Raw grief smelling smoke from her burned 1859 eastern propagation wing—buried completely beneath razor Tidewater steel"
      ],
      "must_not_know": [
        "The exact name of the senior Richmond federal-banking chair who authorized tonight's arson"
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
    },
    {
      "chunk_index": 7,
      "beat_range": "65-80",
      "time_span": "2026-11-23T08:10:00Z -> 2026-11-26T21:15:00Z",
      "word_count": 168,
      "summary": "From Monday, Nov 23 at 8:10 AM to Thursday, Nov 26 at 9:15 PM (Beats 65-80), Season 2 Act I fused Bramwell Crossing's two winter threads beside the ceded 312 timber acres and Henrik's rebuilt west portico. Galloway traced frost-hardy red vervain sixty miles east to botanist Dr. Vivienne Hargrave at Alderbrook Hall, where Isabel verified Caldwell's Nov 3 courier bill and photographed Baltimore chemist Julian Brooks taking a rigged wax cylinder at Goochland Ferry. Arriving fourteen days early, Chief Registrar Eleanor Marsh served the Fourth-Seal Estoppel Order over Beat 41's cornerstone and Beat 15's Hargrave-foundry locket. Damian confessed his fatal 1864 ferry compulsion of Nathaniel Hargrave to Clara, refused to compel unshielded Brooks to expose corrupt Deputy Paul Hendricks, signed the symmetric Alderbrook Pact, and cleared Vault One via blind XRF assay. After Marsh fired Hendricks and subpoenaed Vivienne for December 7, Richmond arsonists torched Alderbrook's glasshouse, bringing soot-streaked Vivienne to Halvorsen Manor with the Fourth Seal and Evelyn Reid's hidden 1865 December 7 midnight sunset clause."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 75,
      "timestamp": "2026-11-25T16:45:00Z",
      "scene_title": "Symmetric Glass",
      "player_input": "Two hours and twenty-five minutes later at four-forty-five Wednesday dusk inside Alderbrook Hall's amber-lit conservatory, I step calmly back beside the crimson vervain beds with Clara, Isabel, and a clear-minded Julian Brooks as Martin Galloway listens live on speakerphone from his Blue Ridge field office. Setting Paul Hendricks's sealed brass cylinder and Brooks's signed Split-Custody Blind XRF Assay Protocol squarely onto Dr. Vivienne Hargrave's slate bench, I offer neither excuses for eighteen sixty-four nor threats today, proposing instead a clean symmetric mutual-exposure pact: zero red vervain leaves Alderbrook west of the James River and tomorrow's blind XRF assay runs untouched, balanced openly against Isabel's embargoed isotope proof and Vivienne's unbroken Fourth Seal Counterpart.",
      "clean_script": "INT. ALDERBROOK HALL CONSERVATORY - DUSK\n\nLow amber sun turns the ribbed glass walls copper above crimson vervain beds. VIVIENNE HARGRAVE inspects Paul Hendricks's sealed brass cylinder and JULIAN BROOKS's signed blind-assay sheet while INVESTIGATOR GALLOWAY speaks crisp over CLARA's phone.\n\nINVESTIGATOR GALLOWAY (V.O.)\nState evidence tag forty-four logged, Dr. Hargrave. Fifteen thousand wired from Baltimore Deputy Registrar Paul Hendricks straight to your estate steward Monday night. Acting Sheriff Harlan unlocks our Courthouse annex lab at nine tonight so Mr. Brooks can run every Vault One and cornerstone wax spectrum blind under dual custody.\n\nJULIAN BROOKS\nMy own lapse in judgment, Dr. Hargrave, and wholly mine to correct tonight. Eleanor Marsh knew nothing about Hendricks's swap, and neither did you. Tomorrow morning my authentic XRF printout goes straight onto Magistrate Fletcher's bench.\n\nVivienne rests her cool Tidewater gaze on Damian across the slate bench for three measured seconds, then lifts a heavy silver fountain pen.\n\nVIVIENNE HARGRAVE\nYou sat across a roadside booth from an unshielded man carrying your ruin in a brass cylinder, Mr. Halvorsen, and never once reached for his eyes. Credit where credit is due: perhaps eighteen sixty-four is not the whole story after all. Very well. I will sign your symmetric mutual-exposure pact right now, dismiss my bribed steward before supper, and lock every winter vervain bed strictly east of the James River.\n\nHer silver nib glides crisply across the cream rag sheet beside Damian's signature.\n\nVIVIENNE HARGRAVE\nDo not mistake symmetric glass for forgiveness, Damian. Nathaniel Hargrave's December balance still comes due before December seventh, and my Fourth Seal stays locked right here under my roof until Eleanor Marsh explains why her own deputy tried to rig a Virginia audit. Safe drive west, Miss Reid. Keep your brass locket where you please; you clearly know how to guard your own mind.\n\nISABEL\nMy twenty-four-hour embargo stays live through Thursday eight PM strictly on Clara's and Galloway's word, Doctor. If a single leaf of winter vervain crosses Route Six west before then, or if anybody touches Mr. Brooks's lab chain overnight, both your November third bill and Hendricks's ferry wire hit Friday's front page.\n\nCLARA\nFair terms on every side of the glass, Dr. Hargrave. Until tomorrow's chemistry speaks for itself. Come on, Damian; Henrik has the truck warm outside the gate, and it is a long road home."
    },
    {
      "beat_id": 76,
      "timestamp": "2026-11-25T22:20:00Z",
      "scene_title": "The Fire After the Confession",
      "player_input": "Five hours and thirty-five minutes later at ten-twenty Wednesday night back inside Halvorsen Manor's quiet firelit library, Henrik has already turned in upstairs after soaking his stiff scarred shoulder in hot cedar water, leaving two neat glasses of bourbon resting beside the stone hearth. Setting the signed Alderbrook pact neatly beside Henrik's open eighteen sixty-four cedar lockbox without a single rehearsed apology or parlor line, I step calmly within arm's reach of unshielded Clara and tell her quietly that sitting across from Julian Brooks today felt cleaner than a hundred years of clever tricks, and that I will wait as long as she needs for eighteen sixty-four's dust to settle.",
      "clean_script": "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\nWhite-oak logs burn low in the stone hearth. CLARA sets her untouched bourbon glass beside the signed Alderbrook pact, stepping cleanly within arm's reach of Damian with warm, clear eyes.\n\nCLARA\nEighteen sixty-four does not vanish overnight, Damian, and Nathaniel Hargrave still deserves an honest settlement before December seventh. Still, I stood by that inn doorway in Goochland watching you look across an espresso cup at an unshielded chemist holding our ruin in his hands. Four seconds would have solved everything. You dropped your eyes to the table and beat Paul Hendricks on straight human craft instead.\n\nShe lifts both warm palms slowly to frame his jaw, her thumb brushing gently along his cheek before her mouth meets his in an unhurried, lingering kiss.\n\nCLARA\n(murmuring softly against his lips as his hands settle warm and steady at her waist)\nThat was the only apology I needed, Damian. Not clever words, not polished charm, just watching you leave the shortcuts behind when nobody in Bramwell County could have stopped you. You stood in that Goochland booth with every old instinct wide awake and chose to beat Paul Hendricks clean instead. Come closer.\n\nAmber firelight glides across dark wool slipping softly off her shoulder. Damian's mouth moves slowly from her lips along the warm line of her jaw down to the curve of her neck and collarbone, every caress patient and held in tender restraint while her breath warms his throat and her fingers curl gently into the dark hair at his nape.\n\nCLARA\n(warm, quiet hush against his ear as he draws her slowly down onto the firelit velvet sofa)\nStay right here tonight. Slow. Let your hands stay right where they are along my ribs and throat. Tomorrow belongs to Thanksgiving frost, Baltimore's registrar, and whatever chemistry Julian Brooks pulls out of that silver box. Tonight belongs to warm skin, steady breath, and two stubborn people who finally have zero hidden corners left between them.\n\nHer lips find his again, unhurried and warm, hearthlight softening the curve of her shoulder and throat as his palm curves gently along her cheek and holds her close.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 77,
      "timestamp": "2026-11-26T07:45:00Z",
      "scene_title": "Coffee Before the Storm",
      "player_input": "Nine hours and twenty-five minutes across the fade-to-black to seven-forty-five Thanksgiving Thursday morning inside Halvorsen Manor's sunlit kitchen, I pour two steaming stoneware mugs of dark roast coffee beside unshielded Clara in her soft dark knit sweater while Henrik sits at the oak island whetting a white-oak chisel with his good right hand and flexing his stiff scarred shoulder against the window frost. Setting a third mug gently beside Henrik's whetstone without a single trace of yesterday's tension, I nod calmly when Acting Sheriff Cole Harlan's name lights up Clara's phone on the counter.",
      "clean_script": "INT. HALVORSEN MANOR KITCHEN - MORNING\n\nBright Thanksgiving sunlight slants through frosted panes. CLARA, unshielded in a soft dark knit sweater, sets steaming sourdough beside Damian's coffee mug while HENRIK whets a white-oak chisel smoothly with his good right hand, favoring his stiff scarred shoulder.\n\nHENRIK\nThank you for the coffee, Damian. And Clara, before the day gets noisy: Monday night I trimmed Nathaniel Hargrave off that December receipt because old protective habits die hard after a hundred and sixty years. It was unfair to both of you, and I will not keep another ledger drawer shut in this house again.\n\nCLARA\n(warm, easy smile resting lightly against Damian's elbow)\nAccepted cleanly, Henrik. Though if you keep whetting that chisel at seven-forty-five on Thanksgiving morning, Bramwell's waterworks board is going to think we are rebuilding the whole west wing by hand.\n\nClara's phone buzzes sharp across the oak island: 'ACTING SHERIFF COLE HARLAN'. She taps speaker.\n\nACTING SHERIFF HARLAN (V.O.)\nHappy Thanksgiving, folks, and sorry to interrupt breakfast. Julian Brooks stayed locked inside our Courthouse annex lab until three-fifteen AM with Martin Galloway witnessing every swab under dual custody. His blind XRF printout is stamped and sealed. Only hitch: Eleanor Marsh petitioned Magistrate Fletcher at seven sharp for an emergency one o'clock holiday pre-audit conference in Hearing Room One.\n\nCLARA\nOne o'clock on Thanksgiving Day? She still thinks Paul Hendricks's rigged wax cylinder went into the spectrometer overnight, Cole. Tell Walter Hollis he will make his wife's three o'clock roast with an hour to spare, and confirm Isabel is driving in from Goochland for the back row.\n\nACTING SHERIFF HARLAN (V.O.)\nIsabel already grabbed coffee at the diner two blocks over, and Martin is holding Hendricks's sealed brass cylinder in his state evidence bag. See you three at twelve-fifty sharp.\n\nClara hangs up cleanly, meeting Damian's dry gaze with luminous morning calm.\n\nHENRIK\nA registrar from Baltimore does not haul a Virginia magistrate out on Thanksgiving afternoon unless she believes she is locking Vault One shut before dinner. Let us go watch what honest chemistry does to Eleanor Marsh's timetable."
    },
    {
      "beat_id": 78,
      "timestamp": "2026-11-26T13:05:00Z",
      "scene_title": "The Blind Assay",
      "player_input": "Five hours and twenty minutes later at one-oh-five Thanksgiving afternoon inside Bramwell Courthouse Hearing Room, I sit quietly beside Henrik behind the oak spectator rail with Isabel watching from the back press bench while Clara stands composed at the custodian table flanked by Clerk Walter Hollis, Acting Sheriff Cole Harlan, and Martin Galloway. Keeping my hands open and zero compulsion anywhere in the room as Eleanor Marsh invokes her Fourth-Seal Estoppel Order before Magistrate Fletcher to demand immediate custody of Vault One, I watch clear-minded Julian Brooks step straight up to the mahogany bench holding his authentic overnight XRF printout and Paul Hendricks's sealed brass cylinder.",
      "clean_script": "INT. COURTHOUSE HEARING ROOM - EARLY AFTERNOON\n\nQuiet Thanksgiving light washes the empty spectator rows behind ISABEL's press bench. JULIAN BROOKS lays two crisp XRF spectral charts beside Paul Hendricks's sealed brass cylinder directly under MAGISTRATE FLETCHER's brass lamp as ELEANOR MARSH listens in glacial stillness.\n\nJULIAN BROOKS\nYour Honor, under split-custody blind assay witnessed by Investigator Galloway and Acting Sheriff Harlan at three-fifteen AM, Bramwell Crossing's Vault One Sanctuary Charter is one hundred percent authentic eighteen sixty-four iron-gall ink and rag parchment, completely unaltered. This sealed brass cylinder contains modern pine-resin wax handed to me off-book at Goochland Ferry on private orders from Baltimore Deputy Registrar Paul Hendricks for fifteen thousand dollars, without Registrar Marsh's knowledge.\n\nBrooks pauses one crisp scholarly beat, tapping a faint secondary wavelength spike on chart two.\n\nJULIAN BROOKS\nOne unexpected authentic finding, Registrar: the genuine crimson wax on Baltimore's December nineteenth master jacket carries a micro-trace of secondary iron-gall ink dated eighteen sixty-five along an uncatalogued inner binding stitch. Nothing altered in Bramwell, yet something was sewn into the northern counterpart a year later.\n\nELEANOR MARSH absorbs Paul Hendricks's betrayal without raising her voice half a decibel, lifting her chin cleanly toward the bench.\n\nELEANOR MARSH\nThank you for choosing honest chemistry over career bribery, Mr. Brooks; your Baltimore lab credentials remain intact. Your Honor, I am entering Deputy Registrar Paul Hendricks's immediate administrative suspension onto the interstate record and referring his Goochland wire to federal prosecutors. The Chesapeake Registry withdraws today's summary Vault One seizure motion. Miss Reid retains lawful county keys.\n\nMAGISTRATE FLETCHER\nMotion withdrawn, Vault One stays sealed under Clara Reid, and Clerk Hollis makes his wife's Thanksgiving roast on time. Court adjourned until December seventh.\n\nMarsh snaps her leather portfolio cleanly, pausing half a second beside CLARA and Damian at the oak rail.\n\nELEANOR MARSH\nDo not mistake withdrawing a tainted motion for closing the December seventh docket, Mr. Halvorsen. Someone paid both Catherine Caldwell and my own deputy to shatter Bramwell Crossing's sanctuary before winter. Meet me alone on the Founders' Archive steps at four-fifty once I finish firing Paul Hendricks."
    },
    {
      "beat_id": 79,
      "timestamp": "2026-11-26T16:50:00Z",
      "scene_title": "The Registrar's Real Ledger",
      "player_input": "Three hours and forty-five minutes later at four-fifty Thanksgiving dusk on the cold limestone steps of the Founders' Archive beneath pine holiday wreaths, I stand calmly between Clara and Henrik under the amber brass carriage lamp with both hands resting easy in my wool coat pockets. Watching Eleanor Marsh walk briskly across the quiet brick square alone after finishing her Baltimore termination call with zero security detail and zero bureaucratic bluster, I meet her cool appellate gaze cleanly and ask without irony who inside Richmond's banking tier she thinks paid both Catherine Caldwell and Paul Hendricks to crack Bramwell Crossing before December seventh.",
      "clean_script": "EXT. FOUNDERS' ARCHIVE STEPS - DUSK\n\nEarly sleet ticks against pine Thanksgiving wreaths framing Beat One's limestone pillars. ELEANOR MARSH steps calmly beneath the amber carriage lamp alone, snapping her silver phone shut in front of Damian, CLARA, and HENRIK.\n\nELEANOR MARSH\nPaul Hendricks is terminated, his Baltimore terminals are frozen under federal seal, and your Investigator Galloway has the preliminary routing trace. Now hear me plainly without court reporters listening, Mr. Halvorsen. The Chesapeake Registry does not covet your mountain manor. We administer seven surviving eighteen sixty-four Eastern Seaboard sanctuary covenants specifically to keep private financial syndicates from carving up historic municipal land trusts. Someone inside Richmond's senior federal-banking tier financed both Catherine Caldwell's Piedmont Heritage raid and my deputy's Goochland bribe to shatter Bramwell Crossing's precedent before winter.\n\nCLARA\n(steady, sharp gratitude beneath the brass lamp)\nThank you for telling us plainly, Registrar. Which also means whoever paid Paul Hendricks in Richmond just found out twenty minutes ago that Dr. Vivienne Hargrave cooperated with our blind assay instead of letting them rig your court.\n\nELEANOR MARSH\nPrecisely why I drove north to warn you before I fly back to Baltimore at dawn. Still, do not confuse shared enemies with clemency, Damian. The only reason I stepped onto these stairs alone is that you had an unshielded chemist across a coffee table yesterday and honored the zero-compulsion statute down to the letter. Yet December seventh stands untouched. Ten minutes ago I served Dr. Vivienne Hargrave a formal interstate subpoena to appear in Bramwell Courthouse as living Fourth-Seal signatory.\n\nHENRIK\nAnd if Nathaniel Hargrave's December eighteen sixty-four balance is not settled lawfully with her before December seventh, you enforce Clause Six to the last comma.\n\nELEANOR MARSH\nTo the last comma, Mr. Halvorsen. Seven historic sanctuaries survived a hundred and sixty-two years up this seaboard solely because Baltimore never bends a treaty for money, sentiment, or threats. If you two brothers truly changed your stripes since eighteen sixty-four, prove it to Dr. Vivienne Hargrave before eleven days run out.\n\nCLARA\nWe will be ready on December seventh, Registrar, with every primary page open on the bench. Safe flight back north tomorrow morning.\n\nELEANOR MARSH\nKeep your Vault locked, Miss Reid, and find out what was stitched into Baltimore's jacket in eighteen sixty-five before December seventh arrives. Good evening."
    },
    {
      "beat_id": 80,
      "timestamp": "2026-11-26T21:15:00Z",
      "scene_title": "The Fourth Seal Arrives",
      "player_input": "Four hours and twenty-five minutes later at nine-fifteen Thanksgiving night out on Halvorsen Manor's newly milled white-oak west portico as freezing sleet ticks across the cedar eaves, I step calmly to the top stair beside Clara and Henrik while two pairs of headlights climb Mill Creek Road past our municipal endowment signs and brake cleanly on the wet gravel. Recognizing Martin Galloway's state SUV with Isabel stepping out behind him, I go completely still as a dark Tidewater estate sedan opens behind them and Dr. Vivienne Hargrave walks straight into the yellow porch light wearing soot-streaked wool, carrying a locked black mahogany document box and a single living sprig of crimson red vervain.",
      "clean_script": "EXT. HALVORSEN MANOR WEST PORTICO - NIGHT\n\nFreezing sleet ticks against the newly milled white-oak porch rails. INVESTIGATOR GALLOWAY and ISABEL step out of the lead SUV past the municipal endowment signs as soot-streaked VIVIENNE HARGRAVE climbs the cedar stairs carrying a locked black mahogany seal box and one living sprig of winter crimson vervain.\n\nINVESTIGATOR GALLOWAY\nThree hours after Eleanor Marsh fired Paul Hendricks on the record, professional arsonists hit Alderbrook Hall's eastern propagation house with kerosene accelerant trying to incinerate Dr. Hargrave's botanical sales ledgers. Goochland fire marshals saved the main house, and I brought Dr. Hargrave and her fire-rescued shipping stubs west into Acting Sheriff Harlan's jurisdiction.\n\nISABEL\nMy twenty-four-hour embargo expired at eight o'clock sharp, Clara. Tomorrow morning's Chronicle front page names Paul Hendricks, the Goochland ferry swap, and tonight's arson together, strictly on my own authority, Damian, before anybody gets cute.\n\nVivienne lifts her living sprig of red vervain cleanly like a boundary flag, sliding a crisp certified photostat from the mahogany box's hidden inner lining straight into CLARA's fingers.\n\nVIVIENNE HARGRAVE\nDo not mistake woodsmoke on my coat for surrender, Mr. Halvorsen. Someone in Richmond just proved they will burn my family's glass to stop our pact. Still, I did not drive sixty miles through sleet looking for charity. Read the uncatalogued eighteen sixty-five ink trace Mr. Brooks detected on Baltimore's jacket, Miss Reid, pulled straight from the hidden velvet lining of my Fourth Seal box.\n\nCLARA lifts the photostat beneath the amber porch lamp, HENRIK going completely still beside her shoulder as both recognize Evelyn Reid's unmistakable upright cursive.\n\nCLARA\nThat is Evelyn Reid's own hand, Henrik, dated November eighteenth, eighteen sixty-five. She rode east to Alderbrook without telling either of you, knew every word about Nathaniel Hargrave's drowning, and co-signed a hidden sunset clause with Thomas Hargrave: at midnight on December seventh, twenty-twenty-six, Halvorsen Manor's sanctuary charter expires permanently unless both living bloodlines, Reid and Hargrave, stand united before Baltimore's Registry.\n\nVIVIENNE HARGRAVE\nEleven days until midnight, Mr. Halvorsen. My glasshouse is smoking, the men who bought Catherine Caldwell and Paul Hendricks just went hot, and Evelyn Reid chained both our houses to the exact same lock. So tell me cleanly on your rebuilt porch: is Halvorsen Manor's open gate wide enough to let a Hargrave cross the threshold?"
    }
  ]
}
```
