# Subagent Rollout Handoff Pack — Chunk 05

- **Scenario:** `bramwell_crossing_damon` — *Bramwell Crossing: The Red Vervain*
- **Beat Window:** Beat `41` → Beat `52` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-04T04:45:00Z` (Wednesday, Nov 04, 2026 — 04:45 AM UTC)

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
  "scenario_id": "bramwell_crossing_damon",
  "next_beat_id": 41,
  "current_clock_iso": "2026-11-04T04:45:00Z",
  "current_day_label": "Wednesday, Nov 04, 2026 — 04:45 AM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_vervain_immunity_gate",
      "name": "Vervain Compulsion Hard Shield",
      "status": "active",
      "targets": [
        "npc_clara",
        "npc_sheriff_martha"
      ],
      "alert": "TIMER_DUE (35.5h >= 24.0h)",
      "condition": "Any eye-contact compulsion attempted against an adult wearing or ingesting fresh vervain fails silently—allowing a clever human to FAKE compliance while secretly gathering evidence against Damian.",
      "exceptions": [
        "Only breaks if vervain is physically removed AND leaves the bloodstream after 24 hours"
      ],
      "hard_invariants": [
        "Damian CANNOT compel Clara while obj_vervain_locket is intact; must win her trust or outmaneuver her without supernatural shortcuts"
      ],
      "intensity_driver": "caldwell_vervain_hard_shield_confirmed",
      "collision_warnings": [
        "npc_clara: collides with trg_hearth_threshold_covenant, trg_1864_sanctuary_reciprocity_seal"
      ]
    },
    {
      "trigger_id": "trg_isabel_silver_cufflink_tell",
      "name": "Isabel's Silver-Glass Confession Loop",
      "status": "suppressed",
      "targets": [
        "npc_isabel"
      ],
      "alert": "TIMER_DUE (80.58h >= 6.0h)",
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
      "alert": "TIMER_DUE (17.22h >= 12.0h)",
      "condition": "Whenever Sheriff Martha orders Deputy Cole Harlan to deploy off-book Council weapons or conduct warrantless raids against unarmed citizens, he feels an urgent professional duty to radio every weapon serial number and order onto the open county dispatch channel first.",
      "exceptions": [
        "Pauses automatically if an actual violent crime occurs in front of him",
        "Does not impair Harlan's tactical judgment, lawful policing, or loyalty to Bramwell Crossing"
      ],
      "hard_invariants": [
        "Harlan retains full sharp intelligence and professional pride, experiencing the protocol strictly as principled Virginia police academy discipline"
      ],
      "intensity_driver": "felony_assault_channel_one_arrest_of_martha"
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
      "alert": "TIMER_TICKING (0.0h / 24.0h)",
      "condition": "With Clara unshielded past 8:13 PM, Damian and Henrik swear zero compulsion on Clara, mandatory prior clause disclosure before compelling any Bramwell Crossing resident, and full transparency on 1864 records; if Clara speaks 'Close the ledger', any active non-lethal compulsion Damian deploys in town suspends immediately.",
      "exceptions": [
        "Lethal self-defense against an armed hunter firing vervain or silver suspends pre-disclosure for 15 minutes only, requiring full accounting afterward",
        "Does not bind Isabel's independent journalism or Sheriff Martha's county office"
      ],
      "hard_invariants": [
        "Clara remains completely uncompelled and sovereign with clear blood; any breach forfeits her trust permanently and sends the 1864 Coroner's Annex to State records"
      ],
      "intensity_driver": "henrik_1864_transparency_clause_challenged",
      "collision_warnings": [
        "pc_damian: collides with trg_1864_sanctuary_reciprocity_seal",
        "npc_clara: collides with trg_vervain_immunity_gate, trg_1864_sanctuary_reciprocity_seal",
        "npc_henrik: collides with trg_1864_sanctuary_reciprocity_seal"
      ]
    },
    {
      "trigger_id": "trg_penn_ledger_candor_vow",
      "name": "The Signed-Ink Restitution Compulsion",
      "status": "active",
      "targets": [
        "npc_councilman_penn"
      ],
      "alert": "TIMER_DUE (55.7h >= 12.0h)",
      "condition": "Whenever Councilman Arthur Penn puts pen to any municipal warrant, demolition order, bank loan, or Founders' Council charter touching Bramwell Crossing property, he feels an urgent patrician duty to recite aloud loud enough for every witness to hear the exact 1864 Elias Penn forged 312 timber acres and the eleven cellar witnesses before ink touches paper, rationalizing it as brilliant aristocratic transparency ahead of Monday's Chronicle.",
      "exceptions": [
        "Pauses automatically under sworn oath in a formal state courtroom",
        "Pauses immediately if an unarmed bystander faces imminent physical danger in the same room"
      ],
      "hard_invariants": [
        "Penn retains full sharp legal intelligence, patrician pride, and political ambition; cannot be forced to harm himself or reveal supernatural secrets"
      ],
      "intensity_driver": "bridge_warrant_public_confession"
    },
    {
      "trigger_id": "trg_hollis_chain_of_custody_tell",
      "name": "The Red-Ink Provenance Scruple",
      "status": "active",
      "targets": [
        "npc_clerk_hollis"
      ],
      "alert": "TIMER_DUE (35.12h >= 12.0h)",
      "condition": "Whenever any out-of-county attorney, suspended official, or private courier attempts to transfer, backdate, or suppress an 1864 Bramwell Crossing deed or charter without declaring its exact physical vault shelf, lockbox number, and chain-of-custody seal aloud, County Clerk Walter Hollis feels an urgent thirty-year civil-service duty to announce every exact digit and handoff address aloud over the recorded clerk's intercom and hand a signed carbon receipt to Clara Reid, rationalizing it as airtight pension-protecting archival liability compliance.",
      "exceptions": [
        "Pauses automatically if Hollis faces physical threat or a formal sworn courtroom gag order",
        "Expires automatically after Wednesday 7:15 AM statutory adjudication; never forces Hollis to lie or endanger his county pension"
      ],
      "hard_invariants": [
        "Hollis retains full professional dignity, sharp memory, and thirty-year bureaucratic pride; experiences the scruple strictly as textbook Virginia clerk discipline"
      ],
      "intensity_driver": "live_intercom_box_19_disclosure"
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
      "alert": "TIMER_TICKING (0.0h / 24.0h)",
      "condition": "Entered into live Virginia Special Heritage jurisdiction upon unsealing the original 1864 parchment: Halvorsen Manor holds lawful sanctuary solely while (1) the original sealed charter remains intact under verified custody, (2) no Halvorsen exercises proven non-consensual compulsion within Bramwell Crossing under Clause Four ('No Forced Mind Within the County Seal'), and (3) both living human signatory bloodlines (Reid and Caldwell) uphold good-faith reciprocity without private commercial self-dealing.",
      "exceptions": [
        "Clause Four forfeiture requires sworn evidentiary proof or live courtroom demonstration of unlawful coercion",
        "Evelyn Reid's newly photographed lower-margin codicil voids any signatory heir's revocation standing if that heir acts for concealed private commercial profit over Mill Creek land"
      ],
      "hard_invariants": [
        "Any compulsion used by Damian or Henrik inside the Courthouse immediately voids sanctuary and exposes Clara Reid to felony accessory custody",
        "Investigator Galloway enforces every clause strictly under Virginia statutory evidence rules regardless of personal sympathy"
      ],
      "intensity_driver": "Unsealed live in County Court; Clause Four currently aimed straight at Isabel's Tuesday-night memory",
      "collision_warnings": [
        "pc_damian: collides with trg_hearth_threshold_covenant",
        "npc_clara: collides with trg_vervain_immunity_gate, trg_hearth_threshold_covenant",
        "npc_henrik: collides with trg_hearth_threshold_covenant"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_damian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_kitchen",
        "emotional": "steely_bleeding_restraint -> wry_grounded_warmth",
        "blood_thirst": "managed",
        "knowledge_gained": "48h_state_ultimatum_and_1864_sanctuary_charter",
        "medical_injury": "vervain_flushed_healing_bandaged"
      }
    },
    "npc_clara": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "halvorsen_manor_kitchen",
        "age": 25,
        "role": "suspended_municipal_archivist_town_limits_order",
        "emotional": "ice_clear_dignified_fury -> razor_bright_breakthrough",
        "vervain_protected": false,
        "social_relational": "unshielded_chosen_partner",
        "psychological_defense": "fake_compliance_bluff_active",
        "knowledge_gained": "evelyn_fidei_commissum_clause_and_caldwell_40m_bond_conflict",
        "cognitive_beliefs": "both_brothers_share_1864_past_and_damian_risks_restraint",
        "clothing_appearance": "charcoal_wool_court_blazer_no_locket"
      }
    },
    "npc_henrik": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "courthouse_front_steps",
        "age": 160,
        "role": "restrained_vampire_brother",
        "emotional": "austere_alarmed_candor -> stricken_cornerstone_reckoning",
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
        "location": "halvorsen_manor_kitchen",
        "age": 27,
        "role": "journalist_compelled_informant",
        "emotional": "sharp_autonomous_briefing -> fierce_cornered_independence",
        "cognitive_beliefs": "fully_autonomous_and_aware_of_killswitch",
        "knowledge_gained": "subpoenaed_with_garrett_boone_for_1130_clause_four_hearing",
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
        "alert_level": "state_charter_revocation_clock_48h -> final_19h_dawn_forfeiture_docket"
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
        "location": "courthouse_east_corridor",
        "role": "county_deputy_procedural_check",
        "emotional": "iron_channel_one_integrity -> dry_procedural_alertness"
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
        "location": "courthouse_front_steps",
        "age": 44,
        "role": "virginia_state_hunter_liaison",
        "vervain_protected": true,
        "emotional": "wintry_distrust_of_caldwell_and_martha -> iron_lawful_alignment",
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
        "location": "courthouse_law_library",
        "age": 58,
        "role": "county_clerk_of_records",
        "emotional": "rattled_intimidated -> crisp_pension_proud_poise"
      }
    },
    "npc_catherine_caldwell": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "courthouse_clerks_counter",
        "age": 38,
        "role": "richmond_appellate_litigator_caldwell_heir",
        "vervain_protected": true,
        "emotional": "razor_politeness -> icy_clause_four_pivot"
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
    }
  },
  "fog_of_war_knowledge": {
    "npc_clara": {
      "knows": [
        "Galloway caught Caldwell meeting Penn's Richmond banker at midnight, confirmed Evelyn's `fidei commissum` codicil is genuine on the impounded original, and warned that armed State Marshals roll in at 7:00 AM ahead of Arthur Penn's sworn 7:15 AM testimony",
        "Arrested Sheriff Martha slipped a tarnished 1864 brass portrait tin to Clara warning that the third page of Evelyn Reid's 1864 diary sits sealed inside Halvorsen Manor's northeast cornerstone—and Henrik's sudden granite silence proves Henrik knew about it all along"
      ],
      "falsely_believes": [
        "She has no idea yet what exact sacrifice Evelyn Reid made to bind Halvorsen Manor's cornerstone in 1864"
      ],
      "hides": [
        "A sharp bolt of hurt and fierce determination turning straight toward Henrik with 150 minutes left on the clock"
      ],
      "must_not_know": [
        "What exact sentence awaits inside Evelyn Reid's third diary page behind the northeast cornerstone mortar"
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
        "Martha's parting tin just exposed the one remaining 1864 secret he swore he would carry silently: Evelyn Reid's third diary page sealed inside Halvorsen Manor's northeast cornerstone",
        "Both Damian and Clara are staring straight at him in the pre-dawn mist with trg_hearth_threshold_covenant's 1864 transparency vow hanging live in the cold air"
      ],
      "falsely_believes": [
        "Reading Evelyn Reid's final sealed page before 7:15 AM might shatter Clara's willingness to stand beside Halvorsen Manor"
      ],
      "hides": [
        "The exact personal sacrifice Evelyn Reid sealed inside that cornerstone in November 1864 so the sanctuary charter would hold for generations"
      ],
      "must_not_know": [
        "Whether Catherine Caldwell already obtained a partial copy of that third page from Martha before Martha's arrest"
      ]
    },
    "npc_isabel": {
      "knows": [
        "Piedmont Heritage Holdings holds a $40 million leveraged mineral-and-water bond on Mill Creek collateral that defaults Friday if Halvorsen Manor's sanctuary stands",
        "Clara's enlarged photograph of Evelyn Reid's bottom margin turns that financial conflict into a fatal legal kill-shot against Catherine Caldwell"
      ],
      "falsely_believes": [
        "Martin Galloway will strictly refuse to meet off the record before 7:15 AM"
      ],
      "hides": [
        "Genuine admiration seeing Damian's bandaged arm and realizing he took Martha's blade quietly to protect Clara without turning the stairwell into a slaughterhouse"
      ],
      "must_not_know": [
        "Damian's wound was slowed specifically by red vervain silver rather than ordinary steel"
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
        "Off-duty Sheriff Martha and a Richmond private process escort named Ray Dillard walked Catherine Caldwell out of Bramwell First National Bank with Box 19 at 7:30 AM—ninety minutes ahead of schedule",
        "Magistrate Boyd Fletcher moved the preliminary charter inspection up to 11:30 AM sharp and Martin Galloway is already inside the Hearing Room checking the wax seal"
      ],
      "falsely_believes": [
        "Ray Dillard is simply a licensed Richmond courier carrying routine civil detainers"
      ],
      "hides": [
        "Sharp protective unease seeing suspended Sheriff Martha hanging around the courthouse rear corridor like a hawk"
      ],
      "must_not_know": [
        "Martha slipped a silver-tipped vervain injector into Ray Dillard's coat pocket thirty minutes ago"
      ]
    },
    "npc_councilman_penn": {
      "knows": [
        "Damian and Clara just walked in and quoted the Virginia notary verification statute, ruining his rushed oral proxy",
        "Catherine Caldwell arrives at dusk and will still need his courthouse cooperation"
      ],
      "falsely_believes": [
        "Storming out without touching a pen kept him safely ahead of whatever nerve spell rattled him at the bridge and bank"
      ],
      "hides": [
        "Blistering humiliation realizing he cannot even sign his own name inside Bramwell County without risking financial ruin"
      ],
      "must_not_know": [
        "Damian is about to plant trg_hollis_chain_of_custody_tell on Walter Hollis the moment the oak door shuts"
      ]
    },
    "npc_investigator_galloway": {
      "knows": [
        "Catherine Caldwell met Arthur Penn's Richmond banker behind the Bramwell Inn last night—and Isabel's certified $40M Piedmont Heritage bond ledger matches Clara's genuine `fidei commissum` margin clause on the impounded 1864 Charter",
        "Two armed Virginia State Heritage Marshals arrive at 7:00 AM under Caldwell's expedited Richmond writ, and Arthur Penn takes the witness stand under sworn oath at 7:15 AM",
        "He just delivered arrested Sheriff Martha's sealed 1864 brass portrait tin and cornerstone note straight into Clara Reid's hands"
      ],
      "falsely_believes": [
        "The third page of Evelyn Reid's 1864 diary sealed in Halvorsen Manor's cornerstone is simply an extra notarized codicil rather than a deeply personal supernatural bloodline sacrifice"
      ],
      "hides": [
        "Quiet, iron-hard decision to authenticate Clara's `fidei commissum` challenge on the record at 7:15 AM—provided the Halvorsens bring clean truth and zero bloodshed into that courtroom"
      ],
      "must_not_know": [
        "Damian planted trg_penn_ledger_candor_vow on Arthur Penn Sunday night (he merely suspects Penn has been acting oddly outside formal courtrooms)"
      ]
    },
    "npc_clerk_hollis": {
      "knows": [
        "He just read Requisition Form 4, the 6:18 AM timestamp, and Bramwell First National Bank Safe-Deposit Box 19 straight onto the county's official recorded counter log and handed Clara her pink carbon",
        "Investigator Galloway nodded in crisp approval of his lawful recordkeeping"
      ],
      "falsely_believes": [
        "Speaking over the public intercom just saved his thirty-year county pension from Richmond appellate fraud"
      ],
      "hides": [
        "A burst of genuine pride seeing a Richmond Supreme Court lawyer momentarily speechless across his brass grille"
      ],
      "must_not_know": [
        "Damian planted trg_hollis_chain_of_custody_tell on him in the Law Library eight hours ago"
      ]
    },
    "npc_catherine_caldwell": {
      "knows": [
        "Isabel held Shield Law like steel, stalling forfeiture for nineteen hours—yet Magistrate Fletcher just gave Caldwell almost everything else: state impoundment of the charter, Clara's archival suspension, and Arthur Penn's sworn courtroom testimony at Wednesday 7:15 AM",
        "Disavowing Martha coldly protected Caldwell's bar standing cleanly in front of Martin Galloway"
      ],
      "falsely_believes": [
        "Stripping Clara's vault keys and keeping the original 1864 Charter locked inside Martin Galloway's case prevents the Halvorsens from finding any textual counter-weapon before sunrise"
      ],
      "hides": [
        "She has a midnight back-room meeting scheduled tonight with Councilman Arthur Penn's Richmond banker to guarantee Penn's testimony tomorrow morning"
      ],
      "must_not_know": [
        "Clara already holds a high-resolution photograph of Evelyn Reid's overlooked bottom-margin self-dealing clause inside her blazer pocket"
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 35,
      "timestamp": "2026-11-03T10:00:00Z",
      "scene_title": "Ninety Minutes Early",
      "player_input": "I fast-forward eleven hours and fifty minutes across the fade-to-black to bright Tuesday morning at ten o'clock in Halvorsen Manor's sunlit kitchen, setting a warm mug of fresh black coffee smoothly beside Clara's elbow as she buttons the cuffs of her charcoal court blazer without a hint of hurry. When Henrik strides in from the hallway holding the sunroom door open for a breathless Isabel who already has Deputy Cole Harlan live on speakerphone, I lean calmly against the marble island and ask Isabel dryly whether Catherine Caldwell decided noon was too polite an hour for Richmond.",
      "clean_script": "INT. HALVORSEN MANOR KITCHEN - MORNING\n\nBright November sun slants across white marble and steaming porcelain coffee mugs. CLARA fastens the wool cuff of her charcoal court blazer calmly as HENRIK opens the terrace door for ISABEL, who slaps a crisp white county subpoena squarely beside Damian's mug with DEPUTY HARLAN live on speakerphone.\n\nISABEL\nForget noon, Damian. Catherine Caldwell convinced Magistrate Boyd Fletcher to move the emergency charter hearing up to eleven-thirty sharp. And look who just got served alongside Clara and Arthur Penn: Creek Tavern bartender Garrett Boone, and me.\n\nDEPUTY HARLAN (V.O.)\n(through speaker, crisp and urgent)\nMiss Reid, Mr. Halvorsen, Clerk Hollis logged it properly so dispatch saw the stamp. Off-duty Sheriff Martha and a Richmond private process escort named Ray Dillard walked Miss Caldwell out of Bramwell First National Bank with Box Nineteen at seven-thirty sharp. Ninety minutes early. Investigator Galloway is already guarding the parchment in the Hearing Room, and Martha is hanging around the rear courthouse stair looking far too pleased with herself.\n\nISABEL\n(clicking speakerphone off, eyes blazing squarely at Damian)\nGarrett Boone saw us talking at Creek Tavern last week, Damian. Caldwell knows about Tuesday night, and she is putting me under sworn penalty of perjury in ninety minutes to trigger Clause Four. I am not perjuring myself for Halvorsen Manor, and I am not handing that Richmond shark my press notebooks either. You owe me straight truth before we walk in there: did you leave any other loose ends at that bar?\n\nCLARA\n(setting her coffee mug cleanly beside the subpoena, voice steady)\nIsabel is right, Damian. She owes none of us a lie on that witness stand. And look at the footer on that paper: Ray Dillard is carrying a signed state material-witness detainer with my name on it. Why is Catherine Caldwell sprinting ninety minutes ahead of her own schedule?\n\nISABEL\n(a sharp, dry flash crossing her face as she pockets her phone)\nBecause my Richmond courthouse source just texted me ten minutes ago. She hit something massive inside Piedmont Heritage Holdings' tax-lien ledger and needs until tonight to pull certified copies. Caldwell knows someone is digging.\n\nHENRIK\n(lifting his car keys from the marble edge, calm and iron-steady)\nThen eleven-thirty is Caldwell's kill shot before tonight's records land. Grab your Box Fourteen binder, Clara. If Sheriff Martha is loitering near the back courthouse stairs with a hired Richmond escort, none of us walks a single hallway alone."
    },
    {
      "beat_id": 36,
      "timestamp": "2026-11-03T11:20:00Z",
      "scene_title": "The Wax of Sixty-Four",
      "player_input": "Taking my seat calmly at eleven-twenty Tuesday morning inside the oak-paneled Bramwell Courthouse Hearing Room beside Clara and Henrik as Magistrate Boyd Fletcher bangs his gavel early, I watch Catherine Caldwell unroll the yellowed, burgundy-waxed original eighteen sixty-four Mill Creek Sanctuary Charter beneath Investigator Martin Galloway's cotton-gloved supervision while Isabel slides onto the front press bench beside a pale, sweating Garrett Boone. Leaning slightly toward Clara only enough to let my voice carry past her collar without interrupting the bench, I tell her quietly to ask Investigator Galloway for an official archival verification photograph of the full parchment right now so we have every single word of Evelyn Reid's dense lower-margin script before Catherine Caldwell seals that glass frame shut.",
      "clean_script": "INT. COURTHOUSE HEARING ROOM - MORNING\n\nOak benches gleam under tall November windows. CATHERINE CALDWELL unrolls the yellowed, burgundy-waxed 1864 Mill Creek Sanctuary Charter inside a glass evidence frame as INVESTIGATOR GALLOWAY verifies the seal in white cotton gloves. MAGISTRATE BOYD FLETCHER (61) frowns sharply when CLARA requests a verification photograph, until Galloway raises one calm hand.\n\nMAGISTRATE FLETCHER\n(frowning irritably across his spectacles as Clara lifts her phone)\nWe do not run an afternoon museum tour on an emergency state docket, Miss Reid. Sit back down.\n\nINVESTIGATOR GALLOWAY\nUnder Virginia Heritage Code, Your Honor, the county archivist is entitled to one clear verification frame before I lock the evidence case. Take your photograph cleanly, Miss Reid.\n\nClara frames the entire linen sheet carefully, capturing three dense lines of tiny script along the bottom border before stepping back cleanly. Caldwell smoothly summons Creek Tavern bartender GARRETT BOONE (41) to the witness mic.\n\nCATHERINE CALDWELL\nMr. Boone, you swore earlier that on Tuesday night last week, Mr. Damian Halvorsen sat across from reporter Isabel inside your tavern. Describe what happened to Isabel's demeanor when he held her eyes.\n\nGARRETT BOONE\n(squinting awkwardly away from ISABEL's fierce glare on the press bench)\nLook, ma'am, the jukebox was loud, I never heard a word they said. All I saw was him leaning close, staring straight at her, and next second she went flat quiet like somebody unplugged her radio, paid double, and walked out leaving half a bourbon untouched.\n\nCATHERINE CALDWELL\nThank you, Mr. Boone. Your Honor, Clause Four of the eighteen sixty-four Charter voids sanctuary upon proven forced mind within the county seal. Next, I call Isabel to testify under penalty of perjury regarding what happened to her memory that night.\n\nMAGISTRATE FLETCHER\n(banging his gavel sharply)\nPress counsel requested ten minutes before Miss Isabel takes the stand. Ten-minute recess, eleven-thirty-eight sharp. Nobody leaves the courthouse.\n\nBenches scrape across oak. CLARA lifts her glowing phone screen toward the bright rear corridor window, turning softly toward Damian and Henrik.\n\nCLARA\nCaldwell never even read below the wax crest. Evelyn stitched three tiny lines right along the bottom hem. Give me two minutes by the rear stair window where the sun hits clean so I can read it before Isabel goes up."
    },
    {
      "beat_id": 37,
      "timestamp": "2026-11-03T11:32:00Z",
      "scene_title": "Red Vervain on Marble",
      "player_input": "Rounding the limestone corridor corner at eleven-thirty-two beside Henrik and catching sight of suspended Sheriff Martha pressing a vervain-dipped silver letter-opener beside Clara's coat while unshielded Richmond enforcer Ray Dillard aims a spring-loaded red vervain injector two inches from Clara's unshielded throat, I lock every lethal hundred-and-sixty-year-old impulse down cold and refuse to compel Dillard or kill a single soul inside Bramwell Courthouse. Keeping my eyes straight on Clara for half a heartbeat so she knows my word holds even with silver at her throat, I drive cleanly straight into the narrow gap between Martha's wrist and Clara's collarbone—taking the burning slash of Martha's vervain-silver blade squarely across my own left forearm while slamming Dillard's injector wrist cleanly against the limestone wall so Clara slips free straight behind Henrik just as Deputy Cole Harlan's boots thunder up the back stairwell.",
      "clean_script": "INT. COURTHOUSE REAR STAIR ALCOVE - MORNING\n\nSunlight cuts across gray limestone. SHERIFF MARTHA's vervain-dipped silver letter-opener flashes straight across Damian's left forearm as he steps cleanly into the gap between her blade and CLARA's throat, slamming RAY DILLARD's spring-loaded injector wrist hard against the wall so the glass vial shatters in red oil. Clara drops cleanly behind HENRIK as DEPUTY HARLAN sprints up the back steps, shoulder mic already keyed live.\n\nDEPUTY HARLAN\n(tackling Martha smoothly onto the landing and snapping steel cuffs cleanly behind her wrists)\nDispatch, Unit Four, rear courthouse landing! Logging felony armed assault by suspended Sheriff Martha against county archivist Clara Reid using one off-book silver blade and one unmarked spring injector! Accomplice Ray Dillard fleeing south fire exit! Send Unit Two immediately!\n\nCLARA\n(whipping a crisp white linen handkerchief from her pocket and binding Damian's steaming, blood-soaked cuff tightly)\nHold still, Damian. Do not pull back. Henrik, keep between them and the door. You did not touch Dillard's mind, and nobody died. Look at me, I am fine!\n\nThe stairwell fire door swings wide. INVESTIGATOR GALLOWAY and CATHERINE CALDWELL halt sharply on the threshold, eyes locking immediately onto the dark blood soaking Clara's linen wrap and the pungent red oil pooling on marble.\n\nSHERIFF MARTHA\n(spitting venomously as Harlan hauls her upright in steel cuffs)\nGo ahead, Cole, lock me up! Look at his torn sleeve smoking against red vervain, Martin! Ask reporter Isabel right now why Damian Halvorsen wiped two hours of her memory behind Creek Tavern last Tuesday! Put her under oath, Catherine! Burn that house to ash at sunrise!\n\nCATHERINE CALDWELL\n(voice ice-smooth, staring straight down at the crimson linen around Damian's cuff)\nHow tragic that former Sheriff Martha lost her composure. Yet you heard her words aloud, Investigator, and nobody bleeds smoke over ordinary kitchen steel.\n\nHENRIK\n(voice granite-calm as Harlan marches Martha down the steps)\nShe brought a concealed silver weapon into a county courthouse to attack an unarmed clerk, Investigator. My brother stepped between that blade and Clara so nobody died on your marble floor. Notice who drew blood and who kept both hands empty.\n\nINVESTIGATOR GALLOWAY\n(gaze shifting dryly from Damian's tightly bound forearm up to Caldwell's suddenly gleaming eyes)\nI saw who bled and who held the knife, Henrik. I also just heard a sworn law officer shout felony coercion into a corridor full of witnesses. Everybody back inside the Hearing Room right now. Magistrate Fletcher is calling Isabel."
    },
    {
      "beat_id": 38,
      "timestamp": "2026-11-03T11:45:00Z",
      "scene_title": "Impounded Until Sunrise",
      "player_input": "Returning quietly to the oak counsel bench at eleven-forty-five with my torn left wool cuff buttoned neatly over Clara's tightly knotted linen bandage so neither Magistrate Fletcher nor Catherine Caldwell can catch the faint sting of vervain eating at my skin, I sit completely motionless beside Clara and Henrik as Isabel takes the witness chair. Offering Isabel zero pleading glances and zero pressure, I meet Investigator Galloway's watchful gaze squarely across the glass evidence frame while Catherine Caldwell moves to turn Tuesday night's tavern rumors and the stairwell blood into a courtroom hammer.",
      "clean_script": "INT. COURTHOUSE HEARING ROOM - MIDDAY\n\nISABEL sits straight-backed in the oak witness chair, eyes blazing coolly at CATHERINE CALDWELL. Across the aisle, CLARA rests one quiet hand beside Damian's uninjured right wrist while his bloodstained linen wrap stays hidden beneath his wool sleeve.\n\nCATHERINE CALDWELL\nSimple yes or no under penalty of perjury, Miss Isabel. Last Tuesday night behind Creek Tavern, did Damian Halvorsen unlawfully coerce your mind and erase your recollection?\n\nISABEL\n(voice ringing sharp and unmistakable across the quiet room)\nUnder Virginia Code Section Nineteen Point Two, I invoke Journalist Shield Law over every source encounter, notebook, and unpublished interview tied to my Bramwell Crossing reporting. You do not get to hijack a local newspaper to run interference for a Richmond land trust, Miss Caldwell.\n\nCATHERINE CALDWELL\n(never blinking, pivoting smoothly toward the bench with chilly grace)\nJournalistic privilege noted, Your Honor. And let the record also reflect that I utterly disavow suspended Sheriff Martha's reckless stairwell conduct. Yet we now have Garrett Boone's sworn tavern account, blood on courthouse marble, and Councilman Arthur Penn's formal notice to testify under full courtroom oath tomorrow morning. Until then, the Commonwealth cannot leave an eighteen sixty-four charter or municipal vault keys in compromised hands.\n\nMAGISTRATE FLETCHER\n(bringing his gavel down with a sharp, heavy crack)\nAgreed! Investigator Galloway, impound the original eighteen sixty-four Sanctuary Charter inside your locked State Evidence Case until seven-fifteen Wednesday morning. Miss Clara Reid, surrender your county Archive keys to the clerk immediately under twenty-four-hour administrative suspension and town-limits restriction. Final Statutory Forfeiture Adjudication convenes tomorrow at sunrise, seven-fifteen sharp, beginning with Councilman Arthur Penn's sworn courtroom testimony!\n\nGalloway clicks both steel latches shut over the framed parchment. CLARA steps cleanly to the rail, lays her brass Archive keyring onto the tray without flinching, and turns back to Damian and HENRIK.\n\nCLARA\n(low, steady, tapping her blazer pocket once where her phone rests)\nNineteen hours, no vault keys, Arthur Penn under formal courtroom oath where your ink rule pauses, and they locked away Evelyn's parchment. Come on, Damian. Let us get you home, wash that vervain out of your arm, and read what Caldwell forgot to check."
    },
    {
      "beat_id": 39,
      "timestamp": "2026-11-03T22:00:00Z",
      "scene_title": "Fidei Commissum",
      "player_input": "I fast-forward ten hours and fifteen minutes to ten o'clock Tuesday night inside Halvorsen Manor's lamplit kitchen, sitting quietly at the heavy oak table with my rolled left linen sleeve resting on a folded towel while Clara flushes the last traces of red vervain oil from my silver-scored forearm with cold saline and wraps fresh white gauze smoothly around my wrist. Holding her unshielded gaze warmly as Henrik carries enlarged prints of her courthouse photograph down from the library scanner right before Isabel's hatchback crunches up the gravel with certified Richmond lien files, I tell Clara dryly that taking a silver slash was honestly a bargain if it meant watching her face stay steady across this table without reaching once for that brass locket upstairs.",
      "clean_script": "INT. HALVORSEN MANOR KITCHEN - NIGHT\n\nWarm brass lamp glow pools across the oak table. CLARA rinses the last red vervain oil from Damian's forearm with cold saline, secures fresh white gauze smoothly around his wrist, and leans in once to press a soft, unhurried kiss along the warm line of his jaw.\n\nCLARA\n(voice low, wry tenderness warming his ear)\nDo not call taking silver a bargain, Damian. Next time dodge two inches faster. Still, my locket is staying right where it is upstairs, and look what Henrik just enlarged off my courthouse phone.\n\nHENRIK lays three sharp magnified prints beside the saline bowl right as ISABEL strides briskly through the sunroom doors and slaps a thick certified Virginia Corporation Commission bond stack straight onto the oak.\n\nISABEL\nHold the victory champagne, Damian. I pulled these for Clara and for Wednesday's front page, not to clear your Tuesday tab. Piedmont Heritage Holdings quietly mortgaged forty million dollars in Mill Creek water and timber development bonds maturing this Friday. If your eighteen sixty-four Sanctuary Charter survives sunrise tomorrow, Catherine Caldwell's Richmond syndicate defaults by the weekend.\n\nCLARA\n(sliding her magnified print right beside Isabel's bond sheet, voice electric)\nIsabel, you just handed us the second half of the lock! Read Evelyn Reid's three tiny lines stitched along the bottom hem of the original charter. 'Fidei commissum: should any Caldwell signatory heir seek revocation for concealed private commercial profit over Mill Creek land, Caldwell bloodline standing forfeits permanently and passes solely to the Reid line.'\n\nISABEL\n(whistling low, scanning both pages side by side)\nForty million in hidden development bonds plus an eighteen sixty-four anti-profit forfeiture clause? Catherine Caldwell does not just lose the hearing; she loses her standing before the Virginia Supreme Court.\n\nHENRIK's phone pings once on the oak table. He lifts the glowing screen, his face turning sober and alert.\n\nHENRIK\nDirect text from Special Investigator Martin Galloway. 'Courthouse front steps, four-forty-five AM sharp. Alone with Miss Reid and Damian. Bring whatever Isabel pulled from Richmond.'\n\nCLARA\n(gathering both certified folders cleanly against her sweater)\nFour-forty-five AM. Two hours and thirty minutes before Arthur Penn swears his courtroom oath. Whatever Martin Galloway saw tonight, he is ready to listen before the sun comes up."
    },
    {
      "beat_id": 40,
      "timestamp": "2026-11-04T04:45:00Z",
      "scene_title": "Two Hours to Sunrise",
      "player_input": "I fast-forward six hours and forty-five minutes to four-forty-five Wednesday pre-dawn on the mist-slick granite steps of Bramwell Courthouse, walking cleanly up out of the freezing November fog beside Clara and Henrik with my newly mended left forearm tucked neatly inside my wool coat sleeve and two hours and thirty minutes left before seven-fifteen sunrise. Meeting Special Investigator Martin Galloway's sleepless, vervain-shielded gaze without a single parlor quip as he sets his stainless-steel thermos visibly onto the stone balustrade, I nod politely toward the certified forty-million-dollar Richmond bond ledger and enlarged eighteen sixty-four margin photograph in Clara's hands and ask him plainly whether he dragged us out into pre-dawn frost to enforce Catherine Caldwell's land grab, or because he finally saw who is paying for the marshals driving in from Richmond.",
      "clean_script": "EXT. BRAMWELL COURTHOUSE FRONT STEPS - PRE-DAWN\n\nFreezing November fog curls across wet granite steps beneath pale streetlamps. INVESTIGATOR GALLOWAY sets his stainless-steel vervain thermos visibly onto the stone rail beside his locked State Evidence Case, flips carefully through CLARA's magnified margin photograph and ISABEL's certified forty-million-dollar bond filings, and exhales a thin white plume of frost.\n\nINVESTIGATOR GALLOWAY\nI stayed awake in the inn alley tonight, Mr. Halvorsen. Photographed Miss Caldwell climbing into Arthur Penn's Richmond banker's Mercedes at nine-thirty. And I already checked your archivist's Latin line under my desk lamp against the original sealed inside this case. Evelyn Reid's anti-profit clause is genuine.\n\nCLARA\nThen you can stop her before seven-fifteen, Investigator!\n\nINVESTIGATOR GALLOWAY\n(voice bone-dry, tapping the steel evidence case once)\nNot on a sidewalk in the fog, Miss Reid. I serve Virginia law, not favors. Two armed State Heritage Marshals cross the county line at seven AM under Caldwell's Richmond writ. At seven-fifteen sharp, Councilman Arthur Penn takes the witness chair under formal courtroom oath, where whatever little ink hesitation rattled him on Sunday will not save you. Bring these certified filings cleanly onto my exhibit table at seven-fifteen, and I will put Catherine Caldwell's forty-million-dollar conflict straight under Magistrate Fletcher's nose.\n\nGalloway reaches into his wool overcoat and places a tarnished 1864 brass portrait tin wrapped in folded jail stationery neatly into Clara's palm.\n\nINVESTIGATOR GALLOWAY\nLast piece of county business. Arrested Sheriff Martha slid that under cell two addressed straight to you after Caldwell walked past her in cuffs without looking down. See you both in court at seven-fifteen sharp.\n\nGalloway turns calmly and climbs into the lit courthouse vestibule. CLARA unfolds the cramped pencil note beneath the pale streetlamp, reading aloud as HENRIK goes utterly stone-still beside the granite pillar.\n\nCLARA\n'Caldwell thinks the third page of Evelyn Reid's eighteen sixty-four diary burned in the cellar. It did not. It is sealed inside Halvorsen Manor's northeast cornerstone, and Henrik Halvorsen never told either of you what Evelyn gave up to bind that house.'\n\nDead silence wraps the foggy steps. Clara turns her razor-clear, unshielded gaze straight onto Henrik.\n\nHENRIK\n(voice low, raw with a century of held weight)\nTwo hours and thirty minutes until sunrise. Get in the car, both of you. I will break the cornerstone mortar myself, and you will read Evelyn's own hand before we walk back through those doors."
    }
  ]
}
```
