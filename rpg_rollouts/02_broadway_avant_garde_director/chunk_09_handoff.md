# Subagent Rollout Handoff Pack — Chunk 09

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `97` → Beat `112` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-01-12T16:40:00Z` (Tuesday, Jan 12, 2027 — 04:40 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_09_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `10`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 96)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 97,
  "current_clock_iso": "2027-01-12T16:40:00Z",
  "current_day_label": "Tuesday, Jan 12, 2027 — 04:40 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_offstage_parity_vow",
      "name": "The Offstage Parity Rule",
      "status": "active",
      "targets": [
        "npc_simone",
        "pc_julian"
      ],
      "alert": "TIMER_DUE (42.5h >= 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "healed_transatlantic_parity_and_unguarded_consensual_intimacy",
      "collision_warnings": [
        "npc_simone: collides with trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_january_bridge_cure_compact",
        "pc_julian: collides with trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_january_bridge_cure_compact"
      ]
    },
    {
      "trigger_id": "trg_london_open_door_compact",
      "name": "The Spring Floor & Open-Door London Charter",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_martha",
        "npc_daniel",
        "npc_rafael",
        "npc_simone",
        "npc_hannah",
        "npc_lindholm"
      ],
      "alert": "TIMER_TICKING (0.0h / 168.0h)",
      "condition": "Binds St. Mark to maintain >=92% weekly Broadway capacity through January without imposing coercive cast non-competes (honoring Simone's negotiated 6-week Montreal film leave via an ensemble-vetted Equity standby), while committing Julian and Daniel to pursue London's Spring 2027 Royal Court invitation strictly under an open, actor-ratified rehearsal charter witnessed by Hannah Doyle and Equity UK against Arthur Lindholm's rival West End syndicate.",
      "exceptions": [
        "Force majeure theater closures or mutual written schedule revision signed by Martha, Daniel, Simone, Rafael, and Claire"
      ],
      "hard_invariants": [
        "Prevents St. Mark's lean domestic bridge from becoming a new gilded cage for actors and requires Julian to re-enter London solely under transparent actor-ratified accountability"
      ],
      "intensity_driver": "season_2_dual_crucible_92pct_winter_floor_vs_royal_court_london_charter",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_standby_sovereignty_clause, trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_january_bridge_cure_compact",
        "npc_martha: collides with trg_standby_sovereignty_clause, trg_january_bridge_cure_compact",
        "npc_daniel: collides with trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol",
        "npc_rafael: collides with trg_standby_sovereignty_clause, trg_january_bridge_cure_compact",
        "npc_simone: collides with trg_offstage_parity_vow, trg_standby_sovereignty_clause, trg_january_bridge_cure_compact",
        "npc_hannah: collides with trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol",
        "npc_lindholm: collides with trg_royal_court_open_minutes"
      ]
    },
    {
      "trigger_id": "trg_standby_sovereignty_clause",
      "name": "The Standby Sovereignty & Tempo Protocol",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_naomi",
        "npc_rafael",
        "npc_simone",
        "npc_claire",
        "npc_martha"
      ],
      "alert": "TIMER_TICKING (42.5h / 168.0h)",
      "condition": "Grants Equity standby Naomi Delgado full artistic authorship of her own breath timing and subtext during St. Mark put-in rehearsals and her scheduled January preview showcase matinee with zero Row Ten micromanagement from Julian, bound strictly to Daniel's Guild text and Rafael's three-count porch threshold; if January showcase week drops below 92.0% capacity OR Julian slips into directive micromanagement during put-ins, Martha regains unilateral authority to recast before Simone's March Montreal leave.",
      "exceptions": [
        "Medical vocal emergencies",
        "Claire's safety-stop booth calls",
        "Unanimous written adjustment signed by Rafael, Naomi, Simone, and Daniel"
      ],
      "hard_invariants": [
        "Forbids treating a standby actress as a carbon-copy puppet while holding St. Mark's lean 92% winter floor strictly accountable to live audience response"
      ],
      "intensity_driver": "emergency_blizzard_matinee_debut_three_weeks_early",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_january_bridge_cure_compact",
        "npc_naomi: collides with trg_january_bridge_cure_compact",
        "npc_rafael: collides with trg_london_open_door_compact, trg_january_bridge_cure_compact",
        "npc_simone: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_january_bridge_cure_compact",
        "npc_claire: collides with trg_january_bridge_cure_compact",
        "npc_martha: collides with trg_london_open_door_compact, trg_january_bridge_cure_compact"
      ]
    },
    {
      "trigger_id": "trg_royal_court_open_minutes",
      "name": "The Sloane Square Open-Minutes Charter",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_daniel",
        "npc_tessa",
        "npc_hannah",
        "npc_alistair",
        "npc_lindholm"
      ],
      "alert": "TIMER_TICKING (0.0h / 240.0h)",
      "condition": "Binds Julian and Daniel's Royal Court Spring 2027 transfer to an actor-ratified rehearsal charter overseen by Tessa Byrne, Hannah Doyle (independent actors' charter observer), and Equity UK: every London rehearsal note and cut must be logged openly on daily call-sheet minutes accessible to the full cast, zero private one-on-one closed-door sessions with actors, and Julian's signed 2023 Donmar disclosure memorandum plus Equity File 44-B Exhibit A sit in the permanent board record; Alistair Finch and Arthur Lindholm hold a 10-day commercial window to capture London press and the Duke of York's spring slot unless Royal Court countersigns first.",
      "exceptions": [
        "Private medical or union welfare consultations requested voluntarily by an actor in writing with an Equity UK deputy present"
      ],
      "hard_invariants": [
        "Prevents Julian from buying London prestige via private backroom deals or erasing 2023 history; breaking open-minutes protocol voids Royal Court's option immediately and hands the spring London narrative to Lindholm and Finch"
      ],
      "intensity_driver": "midpoint_reversal_entry_02b_board_mole_leak_72h_firing_ultimatum",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_winter_quarters_no_ghosts_protocol, trg_january_bridge_cure_compact",
        "npc_daniel: collides with trg_london_open_door_compact, trg_winter_quarters_no_ghosts_protocol",
        "npc_tessa: collides with trg_winter_quarters_no_ghosts_protocol",
        "npc_hannah: collides with trg_london_open_door_compact, trg_winter_quarters_no_ghosts_protocol",
        "npc_lindholm: collides with trg_london_open_door_compact"
      ]
    },
    {
      "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
      "name": "The Sloane Square Cold-Read & No-Ghosts Covenant",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_hannah",
        "npc_daniel",
        "npc_tessa",
        "npc_gareth",
        "npc_callum"
      ],
      "alert": "TIMER_TICKING (0.0h / 168.0h)",
      "condition": "Governs all London Winter Quarters rehearsals under trg_royal_court_open_minutes: Hannah Doyle holds unilateral call-stop floor veto over any directorial note invoking personal biography, emotional extraction, or coercive cadence cues; every textual cut requires simultaneous written sign-off by Daniel and Equity UK deputy Gareth Price logged on open daily call-sheet minutes; zero private off-floor sessions or press favors between Julian and cast. Violating any clause triggers immediate verbatim public logging, voids Hannah's starring contract upon breach refusal, and authorizes public release of Exhibit A File 44-B and Julian's 2023 Donmar memo to London press.",
      "exceptions": [
        "Actor-initiated written medical or union welfare consultation with Equity UK deputy Gareth Price present",
        "Emergency stage safety stops called by Royal Court stage management"
      ],
      "hard_invariants": [
        "Bars Svengali biographical mining permanently in London without granting Julian cheap absolution for 2023 Donmar; turns every rehearsal slip into a documented public accountability test"
      ],
      "intensity_driver": "live_actor_veto_invoked_on_julian_cadence_slip",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_royal_court_open_minutes, trg_january_bridge_cure_compact",
        "npc_hannah: collides with trg_london_open_door_compact, trg_royal_court_open_minutes",
        "npc_daniel: collides with trg_london_open_door_compact, trg_royal_court_open_minutes",
        "npc_tessa: collides with trg_royal_court_open_minutes"
      ]
    },
    {
      "trigger_id": "trg_january_bridge_cure_compact",
      "name": "The January 92% Cure & Dual-Front Covenant",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_martha",
        "npc_naomi",
        "npc_rafael",
        "npc_simone",
        "npc_claire",
        "npc_greg"
      ],
      "alert": "TIMER_TICKING (42.5h / 72.0h)",
      "condition": "Locks St. Mark's 72-hour lender Cure Window (through Sunday Jan 10 closing curtain + Jan 11-13 Naomi Delgado Montreal-leave run) with zero secret discount dumping, zero encroachment on Simone's Montreal film leave, full marquee billing for Naomi Delgado and Rafael, and an open post-show craft Q&A. If Week Seven closes >=92.0% cleanly, lender David Kowalski's Cure Notice clears and Martha permanently retires her trg_standby_sovereignty_clause unilateral recast hammer; if Week Seven closes <92.0%, Julian personally forfeits 100% of his Broadway director royalties through March to cover the bridge shortfall and Martha assumes sole spring scheduling control.",
      "exceptions": [
        "Severe-weather municipal MTA transit shutdowns certified by Actors' Equity and Claire's stage-management log",
        "Documented medical vocal emergency"
      ],
      "hard_invariants": [
        "Forbids transferring Broadway bridge-loan risk onto actors' union contracts, standby sovereignty, or Simone's Montreal freedom; binds Julian's own financial stake directly to ensemble solvency"
      ],
      "intensity_driver": "cure_notice_defeated_at_92_8pct_recast_hammer_retired_permanently",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol",
        "npc_martha: collides with trg_london_open_door_compact, trg_standby_sovereignty_clause",
        "npc_naomi: collides with trg_standby_sovereignty_clause",
        "npc_rafael: collides with trg_london_open_door_compact, trg_standby_sovereignty_clause",
        "npc_simone: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_standby_sovereignty_clause",
        "npc_claire: collides with trg_standby_sovereignty_clause"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "emotional": "razor_focused -> unadorned_transatlantic_commitment",
        "producer_patience": "thin",
        "knowledge_gained": "Accepted Hannah Doyle's solo Monday 2:30 PM empty-stage reading of Winter Quarters in Sloane Square with zero producer or press insulation"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "simone_apartment",
        "age": 28,
        "role": "lead_actress",
        "emotional": "sharp_wounded_dignity -> deeply_healed_sensual_trust",
        "artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "fully_repaired_transatlantic_parity_during_36h_overlap",
        "knowledge_gained": "Learned Julian owned his Dec 22 triage error cleanly and countersigned Beat 90's Entry 02-B slip aloud in London without hiding it from her",
        "physiological": "healthy -> acute_winter_vocal_fatigue"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "fierce_visionary_clarity -> steady_protective_authorship",
        "knowledge_gained": "Realized Clause 14 applies solely to The Glass Porch while his 22-page draft of Winter Quarters carries zero Lindholm encumbrance",
        "cognitive_beliefs": "Realized Dramatists Guild approval protects registered stage pauses and timing beats, not merely spoken lines",
        "social_relational": "begun_co_equal_next_play_collaboration_with_julian"
      }
    },
    "npc_claire": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "lighting_booth",
        "age": 31,
        "role": "stage_manager_witness",
        "emotional": "fierce_vindicated_respect -> deep_settled_command",
        "knowledge_gained": "Scheduled four final Equity standby callbacks for Tuesday 10 AM including Chicago stage veteran Naomi Delgado",
        "social_relational": "signed_permanent_resident_broadway_psm_contract"
      }
    },
    "npc_rafael": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "green_room",
        "age": 29,
        "role": "co_star_rival",
        "emotional": "steady_all_in_grit -> galvanized_unshakeable_solidarity",
        "social_relational": "negotiated_original_diagonal_blocking_directly_with_naomi",
        "knowledge_gained": "Learned Julian intends to stake his own Broadway director royalties under Greg Okafor's witness to stop Martha's flash codes and protect Simone's Montreal flight",
        "psychological_defense": "refuses_guilt_trip",
        "cognitive_beliefs": "False belief shattered: Greg Okafor was in Brooklyn last night, meaning Martha met a private lawyer at Sardi's, not Equity"
      }
    },
    "obj_brass_lighter": {
      "entity_type": "object",
      "state": {
        "spatial_location": "actors_equity_archive_vault",
        "association": "rehearsal_anchor_cue",
        "physical_condition": "sealed_retired_forever",
        "ownership_possession": "deeded_permanently_to_actors_equity"
      }
    },
    "loc_rehearsal_stage": {
      "entity_type": "location",
      "state": {
        "atmosphere": "electric_blizzard_matinee_standing_ovation",
        "lighting": "chandelier_dim_to_curtain -> warm_single_ghost_light",
        "access_security": "open_equity_observer_protocol -> live_producer_and_equity_inspection"
      }
    },
    "grp_production_equity": {
      "entity_type": "group_or_faction",
      "state": {
        "alert_level": "season_2_midpoint_72h_board_ultimatum_fire_julian_or_lose_spring_slot",
        "external_stance": "lindholm_zurich_trust_acquired_royal_court_380k_guarantee_and_leaked_entry_02b_72h_ultimatum",
        "resources": "week_7_closed_92_8pct_cure_notice_defeated_cleanly_zero_discounts"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "cornered_lender_cure_crisis -> galvanized_accountable_grit",
        "social_relational": "severed_financial_dependence_on_lindholm_via_lean_domestic_bridge",
        "cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright",
        "knowledge_gained": "Accepted Julian's binding January Cure Compact staking his Q1 Broadway director royalties against Kowalski's Cure Notice"
      }
    },
    "npc_greg": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "green_room",
        "age": 44,
        "role": "equity_deputy",
        "emotional": "grave_unshakeable_backing -> warm_off_duty_respect",
        "knowledge_gained": "Delivered certified Equity verification of File 44-B for Royal Court's London board packet alongside Naomi Delgado's clean standby certification",
        "social_relational": "attending_opening_night_as_honored_guest_with_wife_denise"
      }
    },
    "npc_halvorsen": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "exiting_broadway_to_chicago_permanently",
        "age": 49,
        "role": "visiting_director_consultant",
        "emotional": "poised_predatory_curiosity -> dry_respectful_concession",
        "social_relational": "conceded_defeat_cleanly_and_withdrew_from_st_mark",
        "cognitive_beliefs": "Realized Julian and Daniel built an airtight legal wall protecting Act Two pauses"
      }
    },
    "npc_lindholm": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "exiting_st_mark_permanently_for_london",
        "age": 62,
        "role": "lead_investor",
        "emotional": "cool_cornered_defiance -> glacial_long_game_exit",
        "knowledge_gained": "Heard Julian spoke to Nadia Osei at noon and realized Martha discovered Halvorsen's row-six comps",
        "social_relational": "permanently_terminated_west_end_co_financing_and_exited_st_mark_board"
      }
    },
    "npc_nadia": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mezzanine_lounge",
        "age": 34,
        "role": "nyt_arts_reporter",
        "emotional": "electrified_investigative_respect -> sharp_verified_conviction",
        "knowledge_gained": "Witnessed Naomi Delgado and Rafael command Act Two live under zero embargo with Julian wholly hands-off, verifying St. Mark's sovereign ensemble craft",
        "cognitive_beliefs": "False belief shattered: Julian is not running a secret Svengali trance; he admitted vanity openly and buried the lighter while Lindholm tried to buy the myth"
      }
    },
    "npc_hannah": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "exacting_guarded_consent -> fierce_respectful_alliance",
        "knowledge_gained": "Witnessed Julian accept her live No-Ghosts veto and countersign Entry 02-B verbatim on Gareth Price's Open Daily Minutes sheet",
        "social_relational": "refused_cheap_absolution_while_demanding_binding_london_charter",
        "cognitive_beliefs": "False belief shattered: zero trace of Julian's 2023 conditioning exists onstage; Simone and Rafael hold genuine sovereign flow",
        "location": "royal_court_downstairs"
      }
    },
    "npc_gallagher": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mezzanine_lounge",
        "age": 58,
        "role": "senior_theater_critic",
        "emotional": "sharply_intrigued_scrutiny -> profoundly_moved_critical_conviction",
        "knowledge_gained": "Witnessed Simone and Rafael command seven seconds of stunned blackout silence on Cue Forty-Two without a trace of directorial coercion"
      }
    },
    "npc_naomi": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 31,
        "role": "st_mark_equity_standby",
        "emotional": "fierce_protective_clarity -> radiant_unshakeable_command",
        "social_relational": "permanently_retired_martha_recast_hammer_via_96_2pct_cure_matinee_triumph",
        "knowledge_gained": "Discovered Martha staged a 40% flash discount blast and quietly emailed Simone's agent seeking a 48-hour Montreal delay"
      }
    },
    "npc_tessa": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 46,
        "role": "royal_court_artistic_director",
        "emotional": "taut_transatlantic_vigilance -> devastated_embattled_crisis",
        "knowledge_gained": "Learned Lindholm's Zurich trust bought Royal Court's £380K spring guarantee and a board mole leaked Entry 02-B to Finch, triggering a 72-hour ultimatum to fire Julian"
      }
    },
    "npc_alistair": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "sloane_square_hotel_lounge",
        "age": 54,
        "role": "west_end_commercial_producer",
        "emotional": "sharp_pragmatic_pressure -> glacial_tactical_precision",
        "knowledge_gained": "Confirmed Julian ratified Royal Court's open-minutes charter with Gareth Price and intends to counter Clause 14 via Daniel's dated Guild notebooks"
      }
    },
    "obj_stitched_notebook": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "gifted_by_simone_to_julian",
        "spatial_location": "julian_wool_coat_pocket",
        "physical_condition": "blank_plain_stitched_pages",
        "association": "unarmed_craft_counterweight_to_vaulted_brass_lighter"
      }
    },
    "npc_gareth": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "royal_court_boardroom",
        "age": 45,
        "role": "equity_uk_deputy",
        "emotional": "crisp_unsentimental_union_authority -> cold_protective_fury",
        "knowledge_gained": "Identified the Royal Court trustee-portal watermark proving an internal board mole leaked Entry 02-B to Alistair Finch"
      }
    },
    "npc_callum": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "royal_court_rehearsal_room",
        "age": 32,
        "role": "winter_quarters_co_star",
        "emotional": "sharp_unsentimental_scrutiny -> earned_collaborative_trust",
        "knowledge_gained": "Heard Exhibit A File 44-B and Julian's 2023 Donmar disclosure read aloud verbatim on Day One under trg_royal_court_open_minutes",
        "social_relational": "dropped_skepticism_after_watching_julian_countersign_his_own_logged_slip"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Martha staged a 40% flash discount blast for 10 AM and emailed her agent asking to delay Montreal 48 hours",
        "Julian immediately blocked both and offered to put his own Broadway director royalties through March on the hook under Greg Okafor's witness"
      ],
      "falsely_believes": [
        "Once Sunday's Cure Notice clears cleanly, both New York and London will have breathing room through February"
      ],
      "hides": [
        "Deep quiet joy watching Julian defend her freedom without blinking when real money is on the line"
      ],
      "must_not_know": [
        "That Arthur Lindholm's Zurich syndicate just closed on Royal Court's £380,000 spring guarantee fund in London"
      ],
      "nested_tom": [
        "Simone believes Martha will immediately drop the flash-code panic once Julian puts real skin in the Cure Compact"
      ]
    },
    "npc_daniel": {
      "knows": [
        "Lindholm bought Royal Court's £380K spring guarantee and someone on the board leaked Entry 02-B",
        "He committed publicly to pulling his Dramatists Guild rights to Winter Quarters at 5:01 PM Friday if Julian is fired under coercion"
      ],
      "falsely_believes": [
        "Pulling Guild rights gives them enough leverage alone to freeze Finch's move"
      ],
      "hides": [
        "Cold quiet fear realizing his best new play in five years is seventy-two hours from going dark"
      ],
      "must_not_know": [
        "What alternative UK or transatlantic financing bridge could replace £380,000 in 72 hours"
      ],
      "nested_tom": [
        "Daniel believes Hannah Doyle just stepped fully onto their side of the trench even while holding Julian to the hardest standard imaginable"
      ]
    },
    "npc_claire": {
      "knows": [
        "Naomi Delgado refused comp tickets so she could audition cold opposite Rafael without copying Simone's phrasing",
        "Simone volunteered to sit silently in Row Four during Tuesday callbacks"
      ],
      "falsely_believes": [
        "Tuesday morning callbacks will finish cleanly by noon with minimal friction"
      ],
      "hides": [
        "Dry professional curiosity about an Equity standby bold enough to turn down free balcony seats"
      ],
      "must_not_know": [
        "How sharply Rafael will bristle when Naomi breaks his ingrained porch rhythm"
      ],
      "nested_tom": [
        "Claire believes Julian will instantly respect Naomi Delgado's refusal to play a copycat"
      ]
    },
    "npc_rafael": {
      "knows": [
        "Playing Simone's warm stillness at night and Naomi's frostier diagonal in afternoon put-ins takes serious mental discipline",
        "Naomi respects direct craft bluntness with zero sugarcoating"
      ],
      "falsely_believes": [
        "He has plenty of weeks to separate both rhythms cleanly before late March"
      ],
      "hides": [
        "Real physical fatigue creeping into his knees from eight shows plus afternoon put-ins"
      ],
      "must_not_know": [
        "That Simone's Montreal camera tests are about to shift ten days earlier"
      ],
      "nested_tom": [
        "Rafael believes Martha is one bad snowstorm away from panicking over her 92% line"
      ]
    },
    "npc_martha": {
      "knows": [
        "Naomi Delgado's Sunday matinee hit 96.2%, closing Week Seven at 92.8% cleanly with zero discount codes",
        "David Kowalski's Cure Notice cleared green at 5:10 PM and her standby recast hammer is permanently retired"
      ],
      "falsely_believes": [
        "Arthur Lindholm's winter squeeze just broke permanently across both cities"
      ],
      "hides": [
        "Pure, dizzy exhilaration realizing her halved-royalty gamble just survived January's ugliest week intact"
      ],
      "must_not_know": [
        "That Lindholm's Zurich syndicate just bought Royal Court's £380,000 spring guarantee fund in London"
      ],
      "nested_tom": [
        "Martha believes Julian is flying back to London tonight with unstoppable momentum"
      ]
    },
    "npc_greg": {
      "knows": [
        "Julian staked 100% of his Q1 Broadway director royalties to stop Martha's 40% flash codes and protect Simone's Montreal shoot",
        "Martha agreed to permanently retire her standby recast hammer if Week Seven closes >=92.0% tomorrow"
      ],
      "falsely_believes": [
        "His UK counterpart Gareth Price is having a calm, orderly January table week in London"
      ],
      "hides": [
        "Warm, unsentimental admiration for how completely Julian outgrew Season One's cage"
      ],
      "must_not_know": [
        "That Gareth Price's Beat 90 Entry 02-B open-minutes sheet has already been leaked out of Royal Court's board packet"
      ],
      "nested_tom": [
        "Greg believes St. Mark's ensemble unity will easily push tomorrow's Sunday matinee past 93.6%"
      ]
    },
    "npc_halvorsen": {
      "knows": [
        "Julian surrendered the brass lighter permanently and his actors breathed clean through the double pen-click",
        "His Broadway transfer angle at St. Mark is over"
      ],
      "falsely_believes": [
        "Julian might still get bruised badly by whoever Lindholm flew in from London"
      ],
      "hides": [
        "Genuine parting respect for a younger director who actually outgrew his own cage"
      ],
      "must_not_know": [
        "That Lindholm's London guest is Hannah Doyle"
      ],
      "nested_tom": [
        "Halvorsen believes Julian's real test begins now that the myth is gone"
      ]
    },
    "npc_lindholm": {
      "knows": [
        "Martha slashed her own producing royalty in half to close a $480K domestic arts bridge without him",
        "Advance box office crossed $910,000 by 10:30 AM",
        "His domestic Paragraph 7 escrow is legally bound while his $2.2M London capital stays permanently withdrawn"
      ],
      "falsely_believes": [
        "Julian has zero viable independent path into London past his Mayfair leases"
      ],
      "hides": [
        "Cold, grudging recognition that Martha Rosen just outplayed his squeeze"
      ],
      "must_not_know": [
        "That Hannah Doyle already handed Julian Tessa Byrne's Royal Court card last night"
      ],
      "nested_tom": [
        "Lindholm believes February winter snow will test Martha's 92% floor harder than critics ever could"
      ]
    },
    "npc_nadia": {
      "knows": [
        "Naomi Delgado and Rafael built an original, sovereign diagonal doorframe scene with Julian completely hands-off",
        "Her morning NYT dispatch exposing Finch's $300K freight-elevator offer cost Finch two Mayfair charity trustees",
        "Lindholm's Zurich counsel cited 'derivative intellectual property and domestic lender compliance' in reply"
      ],
      "falsely_believes": [
        "Julian is flying to London purely to contest Clause 14 on The Glass Porch rather than read Winter Quarters alone with Hannah Doyle"
      ],
      "hides": [
        "Crisp admiration for how cleanly Julian outgrew his Beat 35 press-room reflex"
      ],
      "must_not_know": [
        "That Royal Court's actual Monday target is a world premiere of Winter Quarters starring Hannah Doyle"
      ],
      "nested_tom": [
        "Nadia believes Lindholm's Zurich lawyer chose those exact two phrases as a direct shot across Martha's bow"
      ]
    },
    "npc_hannah": {
      "knows": [
        "Someone on Royal Court's own board leaked Gareth's internal Entry 02-B log to smear Julian and break Winter Quarters",
        "Lindholm's Zurich trust bought Royal Court's £380,000 spring guarantee fund",
        "She placed a stark 72-hour ultimatum squarely on Julian: unmask the mole cleanly alongside her and Gareth without spin, or step off Friday at 5 PM"
      ],
      "falsely_believes": [
        "Exposing the board mole will automatically force Royal Court's chair to reject Lindholm's £380,000 leverage"
      ],
      "hides": [
        "Fierce unexpected protective anger—nobody steals her own union floor veto and twists it into Alistair Finch's tabloid club"
      ],
      "must_not_know": [
        "How Nadia Osei in New York and Robert Gallagher in London might respond once Gareth's Equity UK watermark trail surfaces in Chunk 09"
      ],
      "nested_tom": [
        "Hannah believes Julian asking openly whether to step off Daniel's play proved he finally values the work above his own ego"
      ]
    },
    "npc_gallagher": {
      "knows": [
        "Simone and Rafael held seven seconds of stunned blackout silence with zero directorial tricks",
        "Hannah Doyle confirmed onstage freedom directly beside him",
        "Lindholm is still trying to undercut the victory with London finances"
      ],
      "falsely_believes": [
        "Martha and Lindholm will probably patch up financing once his rave prints"
      ],
      "hides": [
        "Deep artistic gratitude—nights like this are the only reason he still sits in Row Four after thirty years"
      ],
      "must_not_know": [
        "That Simone's raw catch on the final line came from an unplanned winter rasp rather than rehearsal scoring"
      ],
      "nested_tom": [
        "Gallagher believes his review will launch Simone and Rafael into the top tier of Broadway actors overnight"
      ]
    },
    "npc_naomi": {
      "knows": [
        "She carried Sunday's marquee Cure Matinee at 96.2% and permanently retired Martha's recast hammer",
        "Simone texted from Montreal celebrating her and Rafael cleanly"
      ],
      "falsely_believes": [
        "Her biggest remaining winter challenge is simply holding Monday through Wednesday cleanly while Simone shoots snow tests"
      ],
      "hides": [
        "Quiet awe standing in a Broadway lobby where patrons are lining up down the aisle to hear her talk about craft"
      ],
      "must_not_know": [
        "That Julian is about to walk into a 72-hour firing ultimatum in Sloane Square Tuesday afternoon"
      ],
      "nested_tom": [
        "Naomi believes Julian's Q1 royalty pledge permanently bonded St. Mark into an unbreakable company"
      ]
    },
    "npc_tessa": {
      "knows": [
        "Arthur Lindholm's Zurich arts syndicate quietly acquired Royal Court's £380,000 spring co-production guarantee fund",
        "A watermarked photocopy of Gareth Price's Beat 90 Entry 02-B leaked out of Royal Court's 6 PM trustee portal to Alistair Finch and the London Sunday Times",
        "Her board chair gave her 72 hours (until Friday Jan 15 at 5 PM) to remove Julian or lose Spring 2027",
        "Daniel swore to pull Dramatists Guild rights at 5:01 PM if Julian is fired over a stolen union log"
      ],
      "falsely_believes": [
        "Only one single junior trustee could have downloaded the 6 PM board packet improperly"
      ],
      "hides": [
        "Cold fury realizing her own board chair's Brooks's Club circle may be deeper inside Finch's pocket than she ever suspected"
      ],
      "must_not_know": [
        "The exact identity of the board mole until Chunk 09's 72-hour portal audit and Brooks's Club trail unfold"
      ],
      "nested_tom": [
        "Tessa believes Gareth Price's discovery of the trustee-portal watermark gives them one real forensic spear to fight back in Chunk 09"
      ]
    },
    "npc_alistair": {
      "knows": [
        "St. Mark's post-holiday January advance dipped to 91.8% on Arthur Lindholm's Paragraph 7 accounting feed",
        "Royal Court ratified Winter Quarters under Gareth Price's Equity UK stamp and Hannah Doyle's covenant",
        "Daniel intends to clear underwriters via dated Brooklyn notebooks on January 4"
      ],
      "falsely_believes": [
        "Julian will crack under dual-city stress and abandon either Martha's winter floor or Hannah's strict London rules"
      ],
      "hides": [
        "That Arthur Lindholm's Zurich arts-trust syndicate is quietly moving to acquire Royal Court's £380,000 spring co-production guarantee fund behind Tessa Byrne's back"
      ],
      "must_not_know": [
        "That Julian will later forge a personal royalty-forfeiture cure compact to rescue St. Mark in Beat 94"
      ],
      "nested_tom": [
        "Alistair believes dropping 91.8% plus Simone's Montreal rumor tonight will make Julian overplay his hand on tomorrow's transatlantic call"
      ]
    },
    "npc_gareth": {
      "knows": [
        "The leaked press proof carries the exact encrypted 6 PM trustee-portal watermark from Tuesday Jan 5",
        "Equity UK's open-minutes process was actively sabotaged from inside Royal Court's boardroom"
      ],
      "falsely_believes": [
        "Royal Court's IT portal logs will immediately hand over the leaker's name without board resistance"
      ],
      "hides": [
        "Blazing trade-union indignation—sabotaging an Equity UK minutes log crosses an unforgivable institutional line"
      ],
      "must_not_know": [
        "Whether Alistair Finch also leaked copies to West End insurers before Friday"
      ],
      "nested_tom": [
        "Gareth believes Equity UK and Actors' Equity US (Greg Okafor) will back Sloane Square hard once the trustee watermark is documented"
      ]
    },
    "npc_callum": {
      "knows": [
        "Julian slipped into a physical cadence note, got called out by Hannah, and signed his own union breach without blaming anyone"
      ],
      "falsely_believes": [
        "Entry 02-B stays strictly an internal Equity UK and Royal Court rehearsal safeguard"
      ],
      "hides": [
        "Genuine artistic excitement now that he trusts the room completely"
      ],
      "must_not_know": [
        "That Entry 02-B will hit the London Sunday press out of context next week"
      ],
      "nested_tom": [
        "Callum believes Hannah just unlocked the exact creative fire Scene Two needed"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk_index": 3,
      "beat_range": "17-28",
      "time_span": "2026-11-09T20:08:00Z -> 2026-11-11T23:18:00Z (51h 10m across 4 strategic time-skips)",
      "summary": "At Monday meal break, Julian helps Daniel arm a stamped Dramatists Guild timing rider (trg_guild_comma_firewall) locking Act Two's porch silence and wins Rafael's blunt craft commitment; at 9:00 PM Julian logs the transparent Three-Count Porch Threshold Pact (trg_three_count_porch_silence) aloud, sparking electric ensemble flow. Tuesday afternoon Peter Halvorsen arrives from Chicago with Martha's leaked yellow pages and tries a two-beat trim, blocked by Daniel's Guild wall and Rafael's solidarity before probing Julian with London brass-lighter intel. At Simone's Grove Street walk-up, Julian honors trg_offstage_parity_vow, deepening unmasked closeness as Simone shares her Boston wedding truth. Wednesday at 6:00 PM, Greg Okafor grants full Equity clearance after Simone and Rafael hold silence through Halvorsen's chair scrape, dismissing Halvorsen home. Following a sold-out final dress, Martha delivers a New York Times 'director and muse' pitch, and Julian permanently retires trg_lighter_candor under the ghost light."
    },
    {
      "chunk_index": 4,
      "beat_range": "29-40",
      "time_span": "2026-11-12T18:45:00Z -> 2026-11-14T17:10:00Z (46h 25m across 4 strategic time-skips)",
      "summary": "Before Thursday's First Preview, Claire seals Julian's retired brass lighter while Julian and Simone lock Martha into the Four-Chair Press Compact (trg_ensemble_press_parity). At 8:00 PM curtain, trg_martha_probation_leash expires cleanly even as Claire reveals Peter Halvorsen delayed his Chicago flight to brief lead investor Arthur Lindholm and tip NYT writer Nadia Osei. Simone and Rafael hold live Cue Forty-Two through a row-four phone chime, sparking a standing ovation and an unmasked night off 44th Street. Friday at Nadia's four-chair table, Julian's strategist reflex recycles Simone's private Boston vestibule truth with a knuckle-tap cue, shattering trg_offstage_parity_vow into strict formality, fueling Nadia's viral Architect of Silence profile, and cracking Friday's porch silence. Saturday, Lindholm drops a 48-hour $1.8M Myth-or-Pullback Rider (trg_lindholm_extension_rider) demoting Rafael; Julian refuses and exposes it openly as Nadia seeks a Sunday follow-up and Halvorsen claims row-six comps."
    },
    {
      "chunk_index": 5,
      "beat_range": "41-52",
      "time_span": "2026-11-14T19:15:00Z -> 2026-11-17T18:45:00Z (71h 30m across 5 strategic time-skips)",
      "summary": "Before Saturday evening curtain, Rafael repairs onstage trust with Simone while Julian honors her strict offstage boundary and delivers legal drafts. Sunday morning, Julian deeds his retired brass lighter permanently into Actors' Equity custody and signs the Equal-Billing & Zero-Relic Covenant (trg_billing_parity_lock) before Greg Okafor. At noon, Nadia Osei replays Friday's knuckle-tap waveform; Julian publicly confesses his vanity on record, restoring Four-Chair Press Parity while Rafael exposes Lindholm's $150K bribe and Halvorsen's secret row-six comps. At Sunday's sold-out matinee, Simone and Rafael breathe clean through Halvorsen's double pen-click on Cue Forty-Two, voiding Lindholm's rider under Paragraph 7 as Halvorsen exits and Lindholm yanks $2.2M West End funding while seating Robert Gallagher beside Hannah Doyle. Monday, Julian unplugs the god-mic (trg_critics_freeze_silence_oath), earns Simone's free return to Offstage Parity, faces Hannah unadorned at noon, and enters Tuesday Critics' Preview hands-off."
    },
    {
      "chunk_index": 6,
      "beat_range": "53-64",
      "time_span": "2026-11-17T19:52:00Z -> 2026-11-22T21:15:00Z (121h 23m across 5 strategic time-skips)",
      "summary": "At Tuesday's sold-out Critics' Preview, Julian holds hands-off discipline at the back rail under trg_critics_freeze_silence_oath as Arthur Lindholm tries to turn Hannah Doyle against him beside senior critic Robert Gallagher. Hannah refuses both Lindholm's smear script and cheap absolution for 2023 London. When Dimmer Four hums and Simone catches a winter rasp before Act Two, Julian refuses Martha's plea to intervene; Claire re-patches Circuit Seven independently and Simone and Rafael turn Cue Forty-Two into seven seconds of stunned silence. Gallagher publishes a landmark rave, yet Lindholm keeps $2.2M in London permanently pulled, forcing Martha to halve her royalty for a lean 92%-floor domestic bridge. After Opening Night bows retire every preview trigger, Julian and Simone heal Grove Street, block Martha's non-compete, launch Season 2's Royal Court charter (trg_london_open_door_compact), and close Opening Week at 9:15 PM with Simone placing her Grove Street spare key in Julian's empty palm."
    },
    {
      "chunk_index": 7,
      "beat_range": "65-80",
      "time_span": "2026-12-06T19:40:00Z -> 2026-12-16T17:15:00Z (9d 21h 35m across 16 sequential beats)",
      "summary": "Two weeks after Opening Week, December sleet squeezes St. Mark toward Martha's 92.0% bridge floor (93.4% to 92.3%) while Arthur Lindholm's West End partner Alistair Finch books the Duke of York's for The Harbour Lease. At Tuesday Equity callbacks on Beat 1's worn white spike tape, Chicago veteran Naomi Delgado refuses to imitate Simone, jolts Rafael awake, and signs trg_standby_sovereignty_clause before forging a frostier diagonal doorframe block. Julian rejects Finch's $300K freight-elevator bribe openly, attaches Equity File 44-B and an unvarnished 2023 Donmar memo to ratify Royal Court's trg_royal_court_open_minutes with Tessa Byrne and Hannah Doyle, honors Simone's Grove Street parity despite early-March Montreal acceleration, and exposes Lindholm's 9:01 AM Zurich audit leak to Nadia Osei. During a 90.9% nor'easter matinee, Naomi debuts early to a 475-seat ovation before an incognito Tessa Byrne; when Finch's Clause 14 filing blocks The Glass Porch in London, Daniel's Winter Quarters pages trigger Hannah Doyle's solo Monday empty-stage ultimatum."
    },
    {
      "chunk_index": 8,
      "beat_range": "81-96",
      "time_span": "2026-12-16T17:22:00Z -> 2027-01-12T16:40:00Z (26d 23h 18m across 16 sequential beats)",
      "summary": "Julian answers Hannah Doyle cleanly without lawyer shields as Nadia Osei's Thursday Times expose of Alistair Finch's $300K freight-elevator bribe costs Finch two Mayfair trustees while Naomi Delgado conquers Beat 1's white spike tape under zero embargo. After Grove Street's unmasked farewell and Simone's blank stitched notebook gift, Julian flies solo to Sloane Square, refuses Hannah's deliberate Donmar bait, and signs trg_winter_quarters_no_ghosts_protocol under Equity UK deputy Gareth Price. Rattled by Finch's 91.8% Broadway warning, Julian slips on Simone's January Montreal test before Daniel's Beat 64 notebooks kill Finch's Clause 14 smear and Julian countersigns his Beat 90 blink slip (Entry 02-B) before Hannah and Callum Reid. When St. Mark hits a 91.4% lender Cure Notice, Julian flies 36 hours home, heals Grove Street, stakes Q1 royalties under trg_january_bridge_cure_compact, and watches Naomi hit 92.8%, only to return to London's devastating Midpoint Reversal as Lindholm buys Royal Court's £380K guarantee and a board mole leaks watermarked Entry 02-B into a 72-hour ultimatum."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 91,
      "timestamp": "2027-01-07T19:20:00Z",
      "scene_title": "The Ninety-One Point Four Cure Notice",
      "player_input": "I jump ahead two days and three hours forty minutes past two scorching days of Scene Two breakthroughs to Thursday evening, January 7, at 7:20 PM GMT (2:20 PM New York time) in Royal Court's quiet corridor just outside the rehearsal door, putting Martha Rosen and Claire on speaker right in front of Tessa Byrne and Hannah Doyle so London hears every number in broad daylight. When Martha snaps that freezing ice and a malicious StageWire syndicate piece claiming I abandoned Broadway just dropped Week Seven advance to ninety-one-point-four percent, triggering lender David Kowalski's formal Cure Notice expiring Sunday evening, and demands I call Simone's agent to cancel her January eleventh Montreal snow test OR let Martha invoke her standby recast hammer, I refuse outright to touch Simone's film contract and lock a surgical thirty-six-hour transatlantic turn right in front of both cities: \"Nobody is calling Simone's agent, Martha, and nobody is touching her January eleventh Montreal flight or Naomi Delgado's standby chair. I already made that mistake once across five time zones and I am not making it twice. Tessa, Hannah, listen straight: if I take tomorrow morning's Heathrow flight after ten AM warmups, stand beside Martha, Rafael, Naomi, and Claire through Sunday afternoon's Cure Matinee, and fly overnight Sunday straight back into Monday's ten-thirty London call without missing one single rehearsal hour, Daniel and Gareth hold Saturday's table clean. Give me thirty-six hours to save Forty-Fourth Street without breaking either compact.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - CORRIDOR - EVENING\n\nJulian holds his phone flat on speaker beside a brick pillar as Tessa Byrne and Hannah Doyle listen unblinking from the open rehearsal doorway. Martha Rosen's sharp New York voice cuts briskly through transatlantic static.\n\nMARTHA (V.O.)\nNinety-one-point-four percent, Julian! Freezing rain on Forty-Fourth Street plus that dirty StageWire syndicate piece claiming you abandoned Broadway for Chelsea just dropped Week Seven six-tenths below my bridge line! David Kowalski served a formal Cure Notice at one PM: we close Sunday at ninety-two-point-zero or better, or my loan defaults! Call Simone's agent right now and beg Katrin to delay Montreal forty-eight hours, or I am exercising my standby recast override and dumping forty-percent flash codes tonight!\n\nCLAIRE (V.O.)\nMartha, breathe. Naomi Delgado and Rafael already told you face-to-face they will walk off any flash-code fire sale that turns our lobby into bargain-bin theater, and Simone's Montreal flight is contractually protected.\n\nJULIAN\nNobody is calling Simone's agent, Martha, and nobody is touching her January eleventh Montreal flight or Naomi Delgado's standby chair. I already made that mistake once across five time zones and I am not making it twice. Tessa, Hannah, listen straight: if I take tomorrow morning's Heathrow flight after ten AM warmups, stand beside Martha, Rafael, Naomi, and Claire through Sunday afternoon's Cure Matinee, and fly overnight Sunday straight back into Monday's ten-thirty London call without missing one single rehearsal hour, Daniel and Gareth hold Saturday's table clean. Give me thirty-six hours to save Forty-Fourth Street without breaking either compact.\n\nTessa checks her slim wristwatch once, glancing sideways at Hannah Doyle with crisp, unsentimental realism.\n\nTESSA\nYou can have Friday afternoon through Sunday night, Julian, strictly because Daniel and Gareth Price are already scheduled for Saturday script cuts with Hannah and Callum anyway. Be back on this floor Monday at ten-thirty sharp, or my board chair will notice the empty chair before noon.\n\nHANNAH\nGo hold your Broadway line, Julian, and do not touch Simone's Montreal shoot to do it. Tell Martha from me that panic flash codes smell like blood to Arthur Lindholm. Monday ten-thirty sharp.\n\nMARTHA (V.O.)\nFine! Get on the morning plane, Julian, because Kowalski's clock stops Sunday at five-ten PM sharp, and I am out of miracles on Forty-Fourth Street!"
    },
    {
      "beat_id": 92,
      "timestamp": "2027-01-08T23:30:00Z",
      "scene_title": "Thirty-Six Hours Without Armor",
      "player_input": "I jump ahead twenty-eight hours and ten minutes across the Atlantic straight from Heathrow and Friday afternoon JFK sleet to Friday evening, January 8, at 6:30 PM EST inside Simone's warm Grove Street living room, setting my damp travel bag beside her packed Montreal parka near the radiator without reaching for a single piece of charm or haste. Before crossing the narrow oak floorboards to touch her, I look straight into her clear, watchful eyes to settle December twenty-second and every honest hour of London clean on the table: \"First, December twenty-second was dead wrong, Simone. Alistair Finch waved ninety-one-point-eight across a Chelsea bar and I let my old scheduler reflex try to move your Montreal crew while leaving my own London calendar untouched. You were right to cut the screen, and I told Martha on speaker yesterday nobody is touching one hour of your Quebec shoot. Second, since you deserve the whole truth about London with zero polish: Tuesday afternoon I slipped mid-scene and told Hannah Doyle to hold her blink across a comma, she pulled her No-Ghosts veto in front of the cast, and I countersigned my own mistake on Gareth Price's open minutes. It stung like hell, it made the room real, and walking back through this door is the only place I have wanted to be all week.\"",
      "clean_script": "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT\n\nWinter sleet blurs West Village streetlamps outside. Julian sets his wet wool bag beside Simone's packed Montreal parka near the hissing radiator and stops three feet clear of her in warm lamplight.\n\nJULIAN\nFirst, December twenty-second was dead wrong, Simone. Alistair Finch waved ninety-one-point-eight across a Chelsea bar and I let my old scheduler reflex try to move your Montreal crew while leaving my own London calendar untouched. You were right to cut the screen, and I told Martha on speaker yesterday nobody is touching one hour of your Quebec shoot. Second, since you deserve the whole truth about London with zero polish: Tuesday afternoon I slipped mid-scene and told Hannah Doyle to hold her blink across a comma, she pulled her No-Ghosts veto in front of the cast, and I countersigned my own mistake on Gareth Price's open minutes. It stung like hell, it made the room real, and walking back through this door is the only place I have wanted to be all week.\n\nSimone listens without interrupting, her dark eyes reading every plain word before a slow, deep exhale softens the line of her shoulders.\n\nSIMONE\nYou did not hide December twenty-second behind an apology speech, and you did not hide Tuesday's London slip behind a hero story. Claire told me you shut Martha down flat on speaker yesterday, and hearing you own Gareth's open-minutes log straight out of your mouth tells me everything I needed to know about working beside Hannah Doyle.\nAnd notice what I am not asking you tonight, Julian: I am not asking how you are going to fix Kowalski's Cure Notice tomorrow morning, because Saturday belongs to Forty-Fourth Street and Sunday belongs to two different airplanes. Tonight belongs right here.\n\nShe crosses the three remaining feet without hurry, slipping her warm hands cleanly inside his open wool coat to rest steady against his ribs as she lifts her face to his.\n\nSIMONE\nThirty-six hours across an ocean, and you still smell like London rain. Come here and stop talking for five minutes.\n\nTheir mouths meet warm and unhurried in the quiet room, her lips parting easily beneath his as Julian's coat slips silently onto the chair behind him. His palms trace slowly along the warm curve of her waist and up across her shoulder blades while his mouth moves unhurriedly along her jawline to the pulse warm beneath her collarbone.\n\nSIMONE\nStay close. No five time zones tonight.\n\nHer fingers lace through the back of his hair, drawing his warmth flush against her breath as the low lamp throws long shadows across the bedroom threshold and the door swings softly shut behind them.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 93,
      "timestamp": "2027-01-09T13:15:00Z",
      "scene_title": "Coffee & Flash Codes at Dawn",
      "player_input": "I cut thirteen hours and forty-five minutes past the fade-to-black to Saturday morning, January 9, at 8:15 AM EST inside Simone's bright winter-lit Grove Street kitchen, setting two stoneware mugs of hot black coffee beside her packed Montreal parka and rolling suitcase as my phone rings on the oak counter with Naomi Delgado and Rafael calling together on speaker from St. Mark's stage door. Listening calmly as Naomi reveals Martha drafted a panicked forty-percent flash discount code overnight AND quietly emailed Simone's agent asking to push Montreal forty-eight hours without telling anyone, I meet Simone's sharp morning gaze across the sunlit table and speak dead steady into the speaker: \"Hold every marketing button down until twelve-thirty, Naomi, and thank you and Rafael for calling straight instead of letting Martha turn Forty-Fourth Street into a fire sale. Simone is boarding her nine-fifteen AM LaGuardia flight to Montreal tomorrow morning with zero agent interference, and not one forty-percent code is touching our box office. Tell Martha and Claire to meet us in St. Mark's mezzanine at twelve-thirty sharp before matinee, and I am calling Actors' Equity deputy Greg Okafor myself right now to witness a binding January Cure Compact that puts my own royalties on the hook instead of your contracts.\"",
      "clean_script": "INT. SIMONE'S GROVE STREET WALK-UP - MORNING\n\nFADE IN.\n\n8:15 AM. Pale January sunlight crosses the oak kitchen table over two steaming coffee mugs and Simone's packed Montreal suitcase by the radiator. On speakerphone between them, Naomi Delgado's crisp voice cuts clean beside Rafael.\n\nNAOMI (V.O.)\nSorry to interrupt your one calm morning in New York, Julian, Simone, but Martha panicked overnight. She loaded a forty-percent 'Winter Flash Forty' discount blast scheduled to send at ten AM, and Rafael just caught her assistant copying Simone's agent on an email begging Katrin Lindstrom for a forty-eight-hour Montreal delay.\n\nRAFAEL (V.O.)\nWe told Martha straight that forty-percent dumping violates the whole spirit of our Standby Sovereignty Clause and screams weakness to Arthur Lindholm. She said nobody else is signing David Kowalski's Cure Notice tomorrow at five-ten.\n\nSimone wraps both hands around her warm mug, her dark eyes steady and wry across the morning sunlight toward Julian.\n\nSIMONE\nMy agent knows nobody touches my Quebec flight without my signature, Naomi, so breathe easy on that half. Still, Martha trying to go behind our backs at eight AM means Kowalski's clock has her genuinely scared.\n\nJULIAN\nHold every marketing button down until twelve-thirty, Naomi, and thank you and Rafael for calling straight instead of letting Martha turn Forty-Fourth Street into a fire sale. Simone is boarding her nine-fifteen AM LaGuardia flight to Montreal tomorrow morning with zero agent interference, and not one forty-percent code is touching our box office. Tell Martha and Claire to meet us in St. Mark's mezzanine at twelve-thirty sharp before matinee, and I am calling Actors' Equity deputy Greg Okafor myself right now to witness a binding January Cure Compact that puts my own royalties on the hook instead of your contracts.\n\nA startled, sharp laugh bursts cleanly out of Rafael over the speaker.\n\nRAFAEL (V.O.)\nYour own Broadway director royalties against Kowalski's shortfall? Now that shuts Martha's flash-code blast down in ten seconds flat. Twelve-thirty in the mezzanine, Julian; Naomi and I will bring Claire's advance log.\n\nThe line clicks off cleanly. Simone tilts her head once, brushing her fingertips briefly across the back of Julian's wrist beside his steaming mug.\n\nSIMONE\nLook at you putting your own checkbook under Martha's nose instead of touching my flight or Naomi's billing. Drink your coffee; let us go save Forty-Fourth Street properly at twelve-thirty."
    },
    {
      "beat_id": 94,
      "timestamp": "2027-01-09T17:30:00Z",
      "scene_title": "Royalties on the Walnut Table",
      "player_input": "I step forward four hours and fifteen minutes to Saturday at 12:30 PM EST around St. Mark's walnut mezzanine table with Martha Rosen, Naomi Delgado, Rafael, Claire, Simone, and Actors' Equity deputy Greg Okafor seated cleanly beside the printed Cure Notice from bridge officer David Kowalski. Setting my handwritten royalty pledge directly over Martha's killed forty-percent flash-code printout, I meet Martha's razor-taut stare without raising my voice and lay down the binding January Cure Compact: \"Delete that forty-percent blast permanently, Martha, and send Simone's agent a two-line retraction right now before Greg stamps this page. Here is our January Ninety-Two Percent Cure Compact: zero discount dumping, zero encroachment on Simone's Montreal shoot, full marquee billing on Naomi Delgado and Rafael for tomorrow's Cure Matinee, plus a twenty-minute open post-show talk on Daniel's text with Nadia Osei's Times column posted straight at the box office. If Week Seven closes below ninety-two-point-zero tomorrow at five-ten PM, I personally forfeit one hundred percent of my Broadway director royalties through March to cover your lender shortfall. If Naomi and Rafael clear ninety-two percent cleanly, Kowalski's Cure Notice dies and your unilateral recast hammer under our Standby Sovereignty Clause retires forever. Sign it, Martha.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - AFTERNOON\n\nWinter glare fills the mezzanine. Around the walnut table sit Martha Rosen, Naomi Delgado, Rafael, Claire, Simone, and Equity deputy Greg Okafor. Julian sets a single signed sheet directly atop Martha's discarded flash-code proof.\n\nJULIAN\nDelete that forty-percent blast permanently, Martha, and send Simone's agent a two-line retraction right now before Greg stamps this page. Here is our January Ninety-Two Percent Cure Compact: zero discount dumping, zero encroachment on Simone's Montreal shoot, full marquee billing on Naomi Delgado and Rafael for tomorrow's Cure Matinee, plus a twenty-minute open post-show talk on Daniel's text with Nadia Osei's Times column posted straight at the box office. If Week Seven closes below ninety-two-point-zero tomorrow at five-ten PM, I personally forfeit one hundred percent of my Broadway director royalties through March to cover your lender shortfall. If Naomi and Rafael clear ninety-two percent cleanly, Kowalski's Cure Notice dies and your unilateral recast hammer under our Standby Sovereignty Clause retires forever. Sign it, Martha.\n\nMartha stares hard at Julian's handwritten royalty assignment for two sharp beats, her stiff defensive posture breaking into a blunt, incredulous laugh.\n\nMARTHA\nYou are actually putting your entire Q1 Broadway director stream in escrow to keep me from pushing a forty-percent button? Fine. I was out of line emailing Simone's agent at midnight, Simone, and I will retract it in two minutes. Kowalski told me one hour ago we need ninety-three-point-six across today and tomorrow to clear ninety-two-point-zero for the week. Give me that signed royalty backstop, Julian, and I retire my recast hammer forever the second we cross the line.\n\nGreg Okafor pulls his fountain pen neatly from his breast pocket, scanning Julian's clauses with dry union approval.\n\nGREG\nExceptions logged clean in Equity ink: municipal MTA severe-weather shutdowns certified by Claire's prompt-book or documented medical vocal emergency suspend default penalties automatically. Zero actor contract rollbacks, zero off-book coercion, full billing for Naomi Delgado. Witnessed and stamped at twelve-thirty-six PM, Julian.\n\nNaomi Delgado signs cleanly beside Martha's name, lifting a sharp, quiet grin straight toward Rafael.\n\nNAOMI\nNinety-three-point-six across Saturday and Sunday with Nadia's column taped to the lobby glass? Keep your royalties in your own bank account, Julian. Rafael and I are not letting Kowalski touch a dime.\n\nCLAIRE\nMartha's flash-code campaign deleted at twelve-thirty-eight PM. Half-hour call for Simone's Saturday matinee in fifty-two minutes, everybody. Let us go sell out Forty-Fourth Street the honest way."
    },
    {
      "beat_id": 95,
      "timestamp": "2027-01-10T22:10:00Z",
      "scene_title": "Ninety-Two Point Eight at Five-Ten",
      "player_input": "I jump ahead twenty-eight hours and forty minutes past two roaring Saturday performances and Simone's clean nine-fifteen AM departure for Montreal to Sunday afternoon, January 10, at 5:10 PM EST inside St. Mark's brass-railed lobby outside the glass box-office terminal right as thunderous curtain applause fades from Naomi Delgado and Rafael's sold-out Cure Matinee and David Kowalski's five-ten PM lender clock hits zero. Watching Martha refresh the audited Week Seven ledger beside Claire, Rafael, and Naomi with my wool carry-on already resting beside my boots for tonight's Heathrow red-eye, I read Simone's warm arrival text from snow-dusted Montreal aloud once cleanly as ninety-two-point-eight percent locks green on Martha's monitor: \"Ninety-two-point-eight percent audited clean with zero flash codes, zero touched contracts, and Simone already landed safely in Montreal texting that she knew Naomi and Rafael would blow the roof off Sunday matinee. David Kowalski's Cure Notice is dead, Martha, your recast hammer under our Standby Sovereignty Clause is officially retired, and my Q1 royalties stay right where they belong. Naomi, Rafael, Claire, hold Forty-Fourth Street through Montreal snow; my cab to JFK leaves in ten minutes so I hit Sloane Square Monday at ten-thirty sharp without breaking a single promise to either city.\"",
      "clean_script": "INT. ST. MARK REPERTORY - LOBBY & BOX OFFICE - LATE AFTERNOON\n\n5:10 PM. Patrons stream out into crisp twilight buzzing over Naomi Delgado's framed New York Times review taped beside the glass. Behind the brass box-office grille, Martha Rosen refreshes David Kowalski's live lender terminal as a crisp green 92.8% locks across the screen.\n\nMARTHA\nNinety-six-point-two today on Naomi's marquee matinee! Ninety-two-point-eight percent audited Week Seven close, eight-tenths clear of default with zero discount codes! Kowalski's compliance receipt just flipped green at five-ten sharp!\nAnd a deal is a deal in front of witnesses: my unilateral standby recast hammer is officially dead and buried, Naomi. This porch belongs to you and Rafael through Simone's Montreal run and beyond.\n\nRafael still wears his stage shirt under an open wool coat, grinning wide as he claps Naomi's shoulder beside Claire's glowing clipboard.\n\nRAFAEL\nTell Arthur Lindholm in Zurich that ninety-six-point-two in January slush sends its warm regards. You should have heard that balcony on Cue Forty-Two, Martha: dead silent for four full seconds until Naomi stepped off the doorframe. Oh, and Naomi, four dozen people are already lining up down the aisle for our post-show text Q&A.\n\nNAOMI\nNot one apology slip, not one bargain code, and zero refunds. Ten years of Chicago storefronts taught me audiences can smell honest heat through six inches of snow. Go catch your Heathrow red-eye cleanly, Julian; Forty-Fourth Street is locked solid while Simone shoots in Quebec.\n\nJulian lifts his lit phone briefly beside his packed wool carry-on, reading Simone's clean Montreal arrival note aloud with quiet steadiness.\n\nJULIAN\nNinety-two-point-eight percent audited clean with zero flash codes, zero touched contracts, and Simone already landed safely in Montreal texting that she knew Naomi and Rafael would blow the roof off Sunday matinee. David Kowalski's Cure Notice is dead, Martha, your recast hammer under our Standby Sovereignty Clause is officially retired, and my Q1 royalties stay right where they belong. Naomi, Rafael, Claire, hold Forty-Fourth Street through Montreal snow; my cab to JFK leaves in ten minutes so I hit Sloane Square Monday at ten-thirty sharp without breaking a single promise to either city.\n\nCLAIRE\nCab is idling at the marquee awning, Julian, and Equity deputy Greg Okafor just texted congratulations from Brooklyn. Fly safe, tell Daniel his Broadway house just held ninety-two-point-eight without blinking, and watch your back in London."
    },
    {
      "beat_id": 96,
      "timestamp": "2027-01-12T16:40:00Z",
      "scene_title": "The Watermark & Seventy-Two Hours",
      "player_input": "I jump ahead forty-two hours and thirty minutes past hitting Monday's ten-thirty AM Sloane Square call sharp off the Heathrow red-eye to Tuesday afternoon, January 12, at 4:40 PM GMT on Royal Court's warm downstairs rehearsal floor right as Hannah Doyle and Callum Reid finish a blistering Act One run-through beside Daniel and Equity UK deputy Gareth Price. When Tessa Byrne walks swiftly down the dark center aisle grim-faced carrying two heavy envelopes and breaks the room dead cold by revealing that Clause Fourteen was a smokescreen while Arthur Lindholm's Zurich trust quietly bought out Royal Court's three-hundred-eighty-thousand-pound spring guarantee AND a mole inside Royal Court's own board leaked Gareth's confidential Entry Zero-Two-B open-minutes sheet straight to Alistair Finch and the London press, triggering a seventy-two-hour board ultimatum to fire me from Winter Quarters or lose the spring slot to The Harbour Lease, I do not reach for lawyers or panic, step calmly onto the boards facing Tessa, Gareth, Daniel, Callum, and Hannah, and ask the only two questions that matter: \"Lay both pages flat under the lamp, Tessa. Gareth logged Entry Zero-Two-B strictly inside Royal Court's six PM trustee portal last Tuesday, so somebody on your own board handed Alistair Finch our internal union minutes while I was saving Broadway. Arthur Lindholm bought three hundred eighty thousand pounds of your spring guarantee to kill Daniel's play for The Harbour Lease. Tell me straight, Hannah, Daniel, Tessa: we have seventy-two hours before Friday at five. Do we unmask that board mole in broad daylight, or do you want me off Winter Quarters right now so this play lives without my name on it?\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - LATE AFTERNOON\n\nTessa Byrne climbs the wooden stage steps pale and taut, laying two sheets onto the taped probate table beneath the work lamp: a Zurich arts-trust guarantee notice and a Sunday Times press proof printing Gareth Price's Entry 02-B under 'Same Director, Same Cage.'\n\nTESSA\nClause Fourteen was theatre, Julian. While you flew to New York Friday to save Broadway, Arthur Lindholm's Zurich syndicate quietly bought our private three-hundred-eighty-thousand-pound spring guarantee fund outright. An hour ago a Sunday Times editor rang quoting Gareth's Entry Zero-Two-B verbatim, leaked straight out of our board portal to Alistair Finch.\nMy board chair just gave me seventy-two hours until Friday at five PM: fire you from Winter Quarters and install a safe house director to keep the guarantee intact, or lose our spring downstairs slot straight to Finch at the Duke of York's.\n\nGareth Price lifts the leaked press proof sharply, his weathered face hardening into cold union fury beside Daniel and Callum.\n\nGARETH\nThat photocopy carries the exact trustee-portal watermark from last Tuesday at six PM! Some coward on Royal Court's own board weaponized an honest Equity UK minutes log to smear an actor-ratified room!\n\nJULIAN\nLay both pages flat under the lamp, Tessa. Gareth logged Entry Zero-Two-B strictly inside Royal Court's six PM trustee portal last Tuesday, so somebody on your own board handed Alistair Finch our internal union minutes while I was saving Broadway. Arthur Lindholm bought three hundred eighty thousand pounds of your spring guarantee to kill Daniel's play for The Harbour Lease. Tell me straight, Hannah, Daniel, Tessa: we have seventy-two hours before Friday at five. Do we unmask that board mole in broad daylight, or do you want me off Winter Quarters right now so this play lives without my name on it?\n\nDaniel steps flat beside the table, resting one steady hand on Callum's shoulder without blinking.\n\nDANIEL\nIf Royal Court fires my director over a stolen union page while Lindholm holds the checkbook, I pull my Dramatists Guild rights to Winter Quarters at five-oh-one PM Friday.\n\nHannah Doyle steps squarely between Julian and Tessa under the work lamp, gripping the leaked Entry 02-B sheet with fierce clarity.\n\nHANNAH\nRead my terms carefully, because seventy-two hours starts right now. Someone on Sloane Square's board sold our rehearsal room to Alistair Finch and Arthur Lindholm. If you fight this with press spin or lawyer tricks, Julian, I walk. You have seventy-two hours with Gareth and me to pull that trustee's name into daylight and break Lindholm's choke-hold clean, or you step off this stage Friday at five yourself so Daniel's play lives without your pride. Your move, Julian."
    }
  ]
}
```

---

## 3. Season 2 Act III Launchpad Brief (Chunk 09: Beats 97-112 — The 72-Hour Watermark Hunt)

### Season 2 Act II Settled Ledger (Beats 81-96 — Closed & Irreversible)
1. **Nadia Osei & Broadway Cure Triumph (92.8%):** On Thursday Dec 17 (Beat 82), **Nadia Osei** watched **Naomi Delgado** and **Rafael** command Beat 1's worn white spike tape live with Julian completely hands-off, publishing a glowing Sunday Times profile right after her Thursday dispatch exposing **Alistair Finch's $300K freight-elevator bribe** cost Finch two Mayfair charity trustees. When January ice and a Lindholm-planted StageWire smear dropped Week Seven advance to **91.4%**, triggering bridge officer **David Kowalski's 7-day Cure Notice** (Beat 91) and prompting **Martha Rosen** to queue 40% flash codes plus a midnight backchannel email to Simone's agent (Beat 93), Julian flew 36 hours home from London, summoned **Actors' Equity Deputy Greg Okafor**, and ratified **`trg_january_bridge_cure_compact`** (Beat 94) staking **100% of his Q1 Broadway director royalties** against default. On Sunday Jan 10 (Beat 95), while **Simone** landed safely in Montreal for her Jan 11-13 exterior snow tests, Naomi Delgado and Rafael drew **96.2%**, closing Week Seven cleanly at **92.8%**, defeating Kowalski's Cure Notice, and **permanently retiring Martha's unilateral standby recast hammer**.
2. **Transatlantic Parity & Two Grove Street Milestones:** After unmasked consensual closeness on Dec 19 and Simone's plain stitched blank notebook gift at dawn (Beats 83-84 — anti-talisman callback to Equity File 44-B), Finch rattled Julian in Chelsea with Zurich's 91.8% advance (Beat 87), triggering a real adult fracture on Dec 22 (Beat 88) when Julian reflexively asked Simone to slide her Jan 11-13 Montreal shoot. Julian corrected himself publicly on speaker before both cities (Beat 91), flew home to confess BOTH Dec 22 and his Beat 90 London slip with zero polish (Beat 92 consensual closeness + fade-to-black), and backed her flight with his own Q1 royalties (Beats 93-94).
3. **Sloane Square Empty Stage, No-Ghosts Covenant & Entry 02-B:** Alone on Royal Court's empty downstairs stage Dec 21 (Beat 85), Julian refused **Hannah Doyle's** deliberate page-four Donmar Svengali bait; Hannah planted **`trg_winter_quarters_no_ghosts_protocol`**, counter-stamped unmodified by **Equity UK Deputy Gareth Price (45)** alongside Exhibit A File 44-B and Julian's 2023 Donmar memo (Beat 86). On Day One Jan 4 (Beat 89), **Daniel's** dated Beat 64 Brooklyn notebooks defeated Finch's Clause 14 derivative-work challenge before Royal Court's underwriters as British co-star **Callum Reid (32)** challenged Julian directly. On Tuesday Jan 5 (Beat 90), Julian genuinely slipped into a blink-cadence note mid-scene; Hannah invoked Clause One floor veto live and Julian countersigned **Entry 02-B** verbatim on Gareth's Open Daily Minutes sheet — winning Callum and Hannah's real trust while uploading Entry 02-B into Royal Court's 6 PM trustee portal.
4. **THE SEASON 2 MIDPOINT REVERSAL (Beat 96 — Tue Jan 12, 4:40 PM GMT):** Clause 14 was a smokescreen! During Julian's 36-hour NYC Cure turnaround, **Arthur Lindholm's Zurich arts syndicate** quietly bought out Royal Court's **£380,000 spring co-production guarantee fund** outright, AND a hostile mole inside Royal Court's own board photocopied Gareth's **watermarked Entry 02-B** out of the 6 PM trustee portal straight to Alistair Finch and the London Sunday Times (*"Same Director, Same Cage"*). Tessa's board chair issued a **72-hour ultimatum (expiring Friday Jan 15 at 5:00 PM GMT)**: fire Julian to keep the £380,000 guarantee, or lose Spring 2027 to *The Harbour Lease*. **Daniel** vowed to pull Dramatists Guild rights at 5:01 PM if Julian is fired; **Gareth Price** spotted the **6 PM trustee-portal watermark**; and **Hannah Doyle** stepped under the work lamp giving Julian 72 hours to unmask Sloane Square's board mole and break Lindholm's £380,000 choke-hold cleanly without spin or lawyer tricks — OR step off *Winter Quarters* voluntarily Friday at 5:00 PM so Daniel's play lives without him!

### Active Triggers Entering Chunk 09 (6 Active)
1. **`trg_offstage_parity_vow` (`active` — Julian & Simone):** Healed completely in Beat 92; now tested immediately as Julian must tell snowbound Montreal Simone straight about London's 72-hour ambush without hiding behind hero silence.
2. **`trg_london_open_door_compact` (`active` — St. Mark Company, Hannah Doyle, Arthur Lindholm):** Broadway floor secured at 92.8%; London half under direct £380,000 Zurich funding siege.
3. **`trg_standby_sovereignty_clause` (`active` — Julian, Naomi, Rafael, Simone, Claire, Martha):** Martha's unilateral recast hammer permanently retired; Naomi Delgado leads St. Mark cleanly through Simone's Jan 11-13 snow tests.
4. **`trg_royal_court_open_minutes` (`active` — Julian, Daniel, Tessa, Hannah, Alistair, Lindholm):** Weaponized via Beat 90's watermarked Entry 02-B board-portal leak; forensic watermark audit becomes Chunk 09's primary spearhead.
5. **`trg_winter_quarters_no_ghosts_protocol` (`active` — Julian, Hannah, Daniel, Tessa, Gareth, Callum):** Forbids press spin or dirty lawyer tricks during the 72-hour hunt; Hannah holds Julian squarely to Friday 5:00 PM accountability.
6. **`trg_january_bridge_cure_compact` (`active` — Julian, Martha, Naomi, Rafael, Simone, Claire, Greg):** Kowalski's Cure Notice defeated cleanly at 92.8%; remains active across Naomi's Jan 11-13 Montreal-test week.
