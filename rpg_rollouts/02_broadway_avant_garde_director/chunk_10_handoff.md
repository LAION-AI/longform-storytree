# Subagent Rollout Handoff Pack — Chunk 10

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `113` → Beat `128` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-01-15T15:55:00Z` (Friday, Jan 15, 2027 — 03:55 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_10_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `11`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 112)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 113,
  "current_clock_iso": "2027-01-15T15:55:00Z",
  "current_day_label": "Friday, Jan 15, 2027 — 03:55 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_offstage_parity_vow",
      "name": "The Offstage Parity Rule",
      "status": "active",
      "targets": [
        "npc_simone",
        "pc_julian"
      ],
      "alert": "TIMER_TICKING (0.0h / 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "unguarded_chelsea_evening_total_adult_parity_before_dawn_reckoning",
      "collision_warnings": [
        "npc_simone: collides with trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_january_bridge_cure_compact",
        "pc_julian: collides with trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_january_bridge_cure_compact, trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer"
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_standby_sovereignty_clause, trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_january_bridge_cure_compact, trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_martha: collides with trg_standby_sovereignty_clause, trg_january_bridge_cure_compact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_daniel: collides with trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_rafael: collides with trg_standby_sovereignty_clause, trg_january_bridge_cure_compact",
        "npc_simone: collides with trg_offstage_parity_vow, trg_standby_sovereignty_clause, trg_january_bridge_cure_compact",
        "npc_hannah: collides with trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_lindholm: collides with trg_royal_court_open_minutes, trg_transatlantic_arts_escrow_counteroffer"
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
      "alert": "TIMER_TICKING (29.75h / 168.0h)",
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_january_bridge_cure_compact, trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_naomi: collides with trg_january_bridge_cure_compact",
        "npc_rafael: collides with trg_london_open_door_compact, trg_january_bridge_cure_compact",
        "npc_simone: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_january_bridge_cure_compact",
        "npc_claire: collides with trg_january_bridge_cure_compact",
        "npc_martha: collides with trg_london_open_door_compact, trg_january_bridge_cure_compact, trg_transatlantic_arts_escrow_counteroffer"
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
      "intensity_driver": "equity_uk_data_protection_notice_served_on_board_chair",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_winter_quarters_no_ghosts_protocol, trg_january_bridge_cure_compact, trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_daniel: collides with trg_london_open_door_compact, trg_winter_quarters_no_ghosts_protocol, trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_tessa: collides with trg_winter_quarters_no_ghosts_protocol, trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_hannah: collides with trg_london_open_door_compact, trg_winter_quarters_no_ghosts_protocol, trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_lindholm: collides with trg_london_open_door_compact, trg_transatlantic_arts_escrow_counteroffer"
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
      "intensity_driver": "sovereign_act_two_breakthrough_zero_ghosts_verified_live",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_royal_court_open_minutes, trg_january_bridge_cure_compact, trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_hannah: collides with trg_london_open_door_compact, trg_royal_court_open_minutes, trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_daniel: collides with trg_london_open_door_compact, trg_royal_court_open_minutes, trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_tessa: collides with trg_royal_court_open_minutes, trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_gareth: collides with trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer"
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
      "alert": "TIMER_TICKING (0.0h / 72.0h)",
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_boardroom_watermark_audit_pact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_martha: collides with trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_transatlantic_arts_escrow_counteroffer",
        "npc_naomi: collides with trg_standby_sovereignty_clause",
        "npc_rafael: collides with trg_london_open_door_compact, trg_standby_sovereignty_clause",
        "npc_simone: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_standby_sovereignty_clause",
        "npc_claire: collides with trg_standby_sovereignty_clause"
      ]
    },
    {
      "trigger_id": "trg_boardroom_watermark_audit_pact",
      "name": "The 72-Hour Portal & Clean-Hands Audit Pact",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_hannah",
        "npc_gareth",
        "npc_tessa",
        "npc_daniel",
        "npc_sir_malcolm",
        "npc_philippa"
      ],
      "alert": "TIMER_TICKING (0.0h / 72.0h)",
      "condition": "Binds Julian, Hannah Doyle, Gareth Price, Tessa Byrne, and Daniel for 72 hours ending Friday Jan 15 at 5:00 PM GMT: Equity UK and Tessa audit Royal Court's encrypted Jan 5 6:00 PM trustee-portal download log strictly through formal charity-governance and union channels with zero anonymous counter-leaks or press spin; exposing the board mole with documentary proof before Friday 5:00 PM forces an on-the-record trustee quorum vote on Lindholm's £380,000 takeover, whereas failing OR breaching clean-hands protocol obligates Julian to resign from Winter Quarters at 5:00 PM sharp with zero severance.",
      "exceptions": [
        "Formal on-the-record legal statements signed by Equity UK counsel and Actors' Equity US (Greg Okafor)",
        "Verifiable primary-document right-of-reply submissions to Owen Pritchard at the London Sunday Times witnessed by Gareth Price and Hannah Doyle"
      ],
      "hard_invariants": [
        "Forbids fighting Alistair Finch with anonymous smears or backroom intimidation; keeps Friday 5:00 PM as an absolute resignation guillotine if proof or clean hands fail"
      ],
      "intensity_driver": "board_mole_unmasked_and_suspended_29h_solvency_countdown_remaining",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_january_bridge_cure_compact, trg_transatlantic_arts_escrow_counteroffer",
        "npc_hannah: collides with trg_london_open_door_compact, trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_transatlantic_arts_escrow_counteroffer",
        "npc_gareth: collides with trg_winter_quarters_no_ghosts_protocol, trg_transatlantic_arts_escrow_counteroffer",
        "npc_tessa: collides with trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_transatlantic_arts_escrow_counteroffer",
        "npc_daniel: collides with trg_london_open_door_compact, trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_transatlantic_arts_escrow_counteroffer",
        "npc_sir_malcolm: collides with trg_transatlantic_arts_escrow_counteroffer"
      ]
    },
    {
      "trigger_id": "trg_transatlantic_arts_escrow_counteroffer",
      "name": "The Public-Ledger £380K Replacement Escrow",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_tessa",
        "npc_martha",
        "npc_daniel",
        "npc_sir_malcolm",
        "npc_lindholm",
        "npc_hannah",
        "npc_gareth"
      ],
      "alert": "TIMER_TICKING (0.0h / 27.5h)",
      "condition": "Requires Tessa Byrne, Martha Rosen, Daniel, and Julian to clear a fully transparent, conflict-free £380,000 replacement guarantee before Friday Jan 15 at 4:45 PM GMT (£190,000 Arts Council UK & independent Chelsea patrons backed by Robert Gallagher's open craft evening, £110,000 St. Mark audited Week 8 Broadway surplus co-production advance signed by Martha Rosen, and £80,000 Daniel & Julian subordinated first-recoupment playwright/director royalty escrow). If even £1 falls short or fails Sir Malcolm's Charity Commission conflict audit by Friday 4:45 PM, Lindholm's Zurich facility stands and Winter Quarters is cancelled at 5:00 PM.",
      "exceptions": [
        "Written 24-hour Charity Commission clearing delay certified by Royal Court's external auditors",
        "Force majeure international bank wire halt"
      ],
      "hard_invariants": [
        "Forbids replacing Lindholm's Zurich leverage with hidden Broadway cross-subsidies that endanger St. Mark's 92% winter floor or actor payroll; every pound sits in open ledger view"
      ],
      "intensity_driver": "martha_110k_wire_frozen_mid_transfer_by_lindholm_paragraph_7_ambush",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_january_bridge_cure_compact, trg_boardroom_watermark_audit_pact",
        "npc_tessa: collides with trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_boardroom_watermark_audit_pact",
        "npc_martha: collides with trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_january_bridge_cure_compact",
        "npc_daniel: collides with trg_london_open_door_compact, trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_boardroom_watermark_audit_pact",
        "npc_sir_malcolm: collides with trg_boardroom_watermark_audit_pact",
        "npc_lindholm: collides with trg_london_open_door_compact, trg_royal_court_open_minutes",
        "npc_hannah: collides with trg_london_open_door_compact, trg_royal_court_open_minutes, trg_winter_quarters_no_ghosts_protocol, trg_boardroom_watermark_audit_pact",
        "npc_gareth: collides with trg_winter_quarters_no_ghosts_protocol, trg_boardroom_watermark_audit_pact"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "emotional": "serene_unarmored_pride -> deeply_grounded_intimate_parity",
        "producer_patience": "thin",
        "knowledge_gained": "Realized Martha Rosen's audited Week 8 Broadway surplus plus subordinated author/director advances and Robert Gallagher's patron backing can close Royal Court's £190K gap"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "en_route_heathrow_to_nyc",
        "age": 28,
        "role": "lead_actress",
        "emotional": "deeply_unguarded_sensual_closeness -> razor_loyal_dawn_resolve",
        "artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "peak_unmasked_chelsea_intimacy_on_equal_terms",
        "knowledge_gained": "Learned Lindholm froze Martha's £110K wire under Paragraph 7 and summoned Julian to the Connaught at 1:20 PM",
        "physiological": "healthy -> acute_winter_vocal_fatigue"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "stark_financial_dread -> galvanized_all_in_authorship",
        "knowledge_gained": "Realized Alistair Finch already wrote off Philippa Shaw and is betting wholly on Royal Court's £380K insolvency cutoff",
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
        "atmosphere": "electric_sovereign_act_two_breakthrough_under_open_minutes",
        "lighting": "chandelier_dim_to_curtain -> warm_single_ghost_light",
        "access_security": "open_equity_observer_protocol -> live_producer_and_equity_inspection"
      }
    },
    "grp_production_equity": {
      "entity_type": "group_or_faction",
      "state": {
        "alert_level": "season_2_act_iii_cliffhanger_50m_to_445pm_escrow_65m_to_5pm_board_vote_2h_to_sunday_times_lock",
        "external_stance": "lindholm_zurich_trust_acquired_royal_court_380k_guarantee_and_leaked_entry_02b_72h_ultimatum",
        "resources": "270k_verified_vs_380k_required_after_lindholm_paragraph_7_freeze"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "fierce_transatlantic_defiance -> blazing_combat_urgency",
        "social_relational": "severed_financial_dependence_on_lindholm_via_lean_domestic_bridge",
        "cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright",
        "knowledge_gained": "Lindholm invoked Season 1 Paragraph 7 overnight to freeze St. Mark's £110K co-production wire mid-clearing"
      }
    },
    "npc_greg": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "green_room",
        "age": 44,
        "role": "equity_deputy",
        "emotional": "grave_unshakeable_backing -> warm_off_duty_respect",
        "knowledge_gained": "Verified Season 1 Beat 42 permanent deed of Equity File 44-B on live London Sunday Times tape",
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
        "location": "mayfair_connaught_room",
        "age": 62,
        "role": "lead_investor",
        "emotional": "unhurried_patrician_certainty -> surgical_velvet_checkmate",
        "knowledge_gained": "Observed Julian refuse a private meeting by bringing Tessa Byrne and Hannah Doyle openly into the Connaught",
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
        "knowledge_gained": "Cross-checked Julian's Beat 43 confession and Naomi's 94.1% Wednesday matinee with Owen Pritchard and alerted Julian that Finch received right-of-reply",
        "cognitive_beliefs": "False belief shattered: Julian is not running a secret Svengali trance; he admitted vanity openly and buried the lighter while Lindholm tried to buy the myth"
      }
    },
    "npc_hannah": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "radiant_unburdened_craft_joy -> blistering_unbreakable_defiance",
        "knowledge_gained": "Rejected Lindholm's resignation-for-solvency trap outright after spotting Finch's supervisory takeover clause",
        "social_relational": "met_simone_peer_to_peer_on_sloane_square_boards",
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
        "knowledge_gained": "Agreed to co-chair an open-ledger Chelsea patrons craft evening completing Tessa's £190K UK tranche"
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
        "emotional": "razor_alert_focus -> electric_defiant_momentum",
        "knowledge_gained": "Received Owen Pritchard's 4:00 PM Sunday Times right-of-reply deadline exposing Finch's edited 2023 Donmar excerpt"
      }
    },
    "npc_alistair": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mayfair_connaught_room",
        "age": 54,
        "role": "west_end_commercial_producer",
        "emotional": "serene_surgical_checkmate -> dry_triumphant_poise",
        "knowledge_gained": "Received Owen Pritchard's right-of-reply call and openly abandoned Philippa Shaw to rely on Lindholm's £380K solvency vise"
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
        "emotional": "disciplined_forensic_command -> electric_endgame_urgency",
        "knowledge_gained": "Presented both 50-minute endgame paths: emergency Manhattan release injunction + Charity exception vs. public Transatlantic Patron & Guild Bond"
      }
    },
    "npc_callum": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "royal_court_rehearsal_room",
        "age": 32,
        "role": "winter_quarters_co_star",
        "emotional": "fierce_ensemble_defiance -> steady_unshakeable_grit",
        "knowledge_gained": "Heard Exhibit A File 44-B and Julian's 2023 Donmar disclosure read aloud verbatim on Day One under trg_royal_court_open_minutes",
        "social_relational": "dropped_skepticism_after_watching_julian_countersign_his_own_logged_slip"
      }
    },
    "npc_sir_malcolm": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 67,
        "role": "royal_court_board_chair",
        "location": "royal_court_boardroom",
        "emotional": "shaken_rigid_institutional_duty -> solemn_unbending_countdown",
        "knowledge_gained": "Confirmed external auditors hold £270K vs £380K with 50 minutes until 4:45 PM cutoff",
        "cognitive_beliefs": "False belief shattered: Finance Vice-Chair Philippa Shaw deliberately leaked Entry 02-B while holding an undeclared £45K Finch retainer"
      }
    },
    "npc_philippa": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 53,
        "role": "royal_court_finance_vice_chair",
        "location": "royal_court_boardroom",
        "emotional": "silk_gloved_deflection -> defiant_unrepentant_pragmatism",
        "knowledge_gained": "Pressed Tessa and Julian to accept a quiet British replacement director before Friday 5 PM",
        "social_relational": "admitted_entry_02b_leak_and_undeclared_45k_retainer_before_board_chair"
      }
    },
    "npc_owen": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 41,
        "role": "sunday_times_arts_correspondent",
        "location": "london_bridge_pressroom",
        "emotional": "razor_prosecutorial_probe -> electrified_investigative_hunt",
        "knowledge_gained": "Verified uncropped 2023 Donmar text, File 44-B deed, and Jan 5 6:22 PM Curzon Street IP log; demanded Charity Commission proof by Friday 5 PM"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Julian kept his phone face-down and chose genuine unguarded closeness over rehearsing tomorrow's board vote",
        "Her Heathrow cab arrives at 7:05 AM sharp for BA117 back to JFK and Friday night Broadway curtain"
      ],
      "falsely_believes": [
        "Tomorrow morning will be a quiet, warm goodbye before London clears £380,000 smoothly at 4:45 PM"
      ],
      "hides": [
        "Deep quiet awe realizing she trusts Julian completely without needing to keep one hand on the door"
      ],
      "must_not_know": [
        "That Arthur Lindholm's New York counsel is serving an emergency Paragraph 7 freeze on Martha's £110K wire in three hours"
      ],
      "nested_tom": [
        "Simone believes Julian finally feels the difference between holding power over a room and belonging inside one"
      ]
    },
    "npc_daniel": {
      "knows": [
        "Philippa Shaw downloaded Entry 02-B from Curzon Street at 6:22 PM and matched the corporate duplex tray crop mark",
        "Philippa's consultancy billed £45,000 to Finch-linked Belgravia Cultural Holdings without declaring it",
        "Owen Pritchard wants comment by 4:00 PM on Entry 02-B and a cropped 2023 Donmar memo"
      ],
      "falsely_believes": [
        "Showing Sir Malcolm the £45,000 retainer will immediately collapse Lindholm's £380,000 leverage"
      ],
      "hides": [
        "Fierce quiet vindication watching forensic attention beat slick Mayfair spin again"
      ],
      "must_not_know": [
        "That Julian is about to feel a razor-sharp strategist impulse to slip Philippa's £45K invoice to Pritchard anonymously"
      ],
      "nested_tom": [
        "Daniel believes Hannah's cropped Donmar paragraph just turned Owen Pritchard's story into a boomerang aimed at Finch"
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
        "Philippa Shaw was suspended immediately and Royal Court needs £380K cleared by Friday 4:45 PM",
        "Greg Okafor verified St. Mark's post-floor Week 8 surplus can ring-fence £110,000 cleanly without touching actor payroll or the 92% floor",
        "She is initiating the £110,000 international wire at 3:00 PM EST today"
      ],
      "falsely_believes": [
        "Arthur Lindholm's November Paragraph 7 Broadway audit clause has zero power over post-floor co-production advances"
      ],
      "hides": [
        "Fierce delight at sticking a second sharp knife into Arthur Lindholm's smug balance sheet"
      ],
      "must_not_know": [
        "That Lindholm's New York counsel will slap an emergency overnight Paragraph 7 commercial freeze on that exact £110,000 wire at 1:30 AM EST"
      ],
      "nested_tom": [
        "Martha believes wiring £110,000 today finishes Lindholm's London campaign cleanly before Friday lunch"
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
        "Julian refused a private meeting and brought Tessa Byrne and Hannah Doyle directly into the Connaught",
        "Hannah Doyle rejected Alistair Finch's paragraph-three supervisory clause outright",
        "Royal Court still sits £110,000 short with 3 hours 25 minutes remaining before 4:45 PM"
      ],
      "falsely_believes": [
        "Martha Rosen's Broadway lawyers cannot overturn his Paragraph 7 hold in Manhattan court before London banks close at 4:45 PM"
      ],
      "hides": [
        "Brief, cold irritation that Julian spotted paragraph three instantly and refused to blink in front of Hannah"
      ],
      "must_not_know": [
        "That Equity US and Equity UK lawyers just caught his Beat 59 settlement release breach AND Martha, Simone, and Gallagher are preparing an emergency 50-minute counter-gambit"
      ],
      "nested_tom": [
        "Lindholm believes Sir Malcolm's external auditors will reject a £270,000 escrow at 4:45 PM sharp regardless of Hannah's pride"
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
        "50 minutes remain to 4:45 PM escrow cutoff, 65 minutes to the 5:00 PM Emergency Board Vote, and 2h 05m to Owen Pritchard's 6:00 PM Sunday Times print lock",
        "Both Option One (emergency Manhattan release injunction + certified 24-hour Charity clearing exception) and Option Two (public Transatlantic Guild & Patron Bond on Owen Pritchard's live press line) carry real irreversible risks"
      ],
      "falsely_believes": [
        "They can only afford to pull one of the two levers cleanly in fifty minutes"
      ],
      "hides": [
        "Electric, fierce solidarity—standing shoulder to shoulder with Julian, Tessa, Daniel, Callum, Gareth, and Simone's voice across the Atlantic feels like real theater worth fighting for"
      ],
      "must_not_know": [
        "Which exact play Julian will call at 3:56 PM to launch Chunk 10's Season 2 Finale"
      ],
      "nested_tom": [
        "Hannah believes whatever door Julian chooses right now will define both Winter Quarters and St. Mark permanently"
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
        "All £380,000 is now formally committed across UK match (£190K), Martha's Broadway surplus (£110K), and Daniel & Julian's subordinated advances (£80K)",
        "Sir Malcolm's external auditors receive the draft escrow deeds this afternoon"
      ],
      "falsely_believes": [
        "Once Martha's £110,000 wire initiates at 3:00 PM NY time, Lindholm has no legal lever left to stop clearing before Friday 4:45 PM"
      ],
      "hides": [
        "Exhausted, incandescent relief watching an actual coalition rise out of honest work"
      ],
      "must_not_know": [
        "That Lindholm is landing at Farnborough tonight ready to freeze Martha's £110,000 wire overnight"
      ],
      "nested_tom": [
        "Tessa believes Sir Malcolm will vote with genuine pride once external auditors certify all £380,000 tomorrow"
      ]
    },
    "npc_alistair": {
      "knows": [
        "Owen Pritchard called him at 5:40 PM about the 6:22 PM Curzon Street printer trail and cropped Donmar memo",
        "Nadia Osei corroborated Julian's November NYT confession to Owen Pritchard",
        "Philippa Shaw is now burned as a board asset, yet Lindholm's £380,000 facility legally binds Sir Malcolm"
      ],
      "falsely_believes": [
        "Tessa and Julian have zero viable source to assemble £380,000 cleanly across two oceans in 46 hours"
      ],
      "hides": [
        "That Arthur Lindholm is already flying from Zurich to London tomorrow night to deliver the coup de grace in person if needed"
      ],
      "must_not_know": [
        "That Simone is boarding an overnight flight to London tonight and will spark Martha Rosen's transatlantic escrow idea tomorrow"
      ],
      "nested_tom": [
        "Alistair believes watching Daniel realize £380,000 cannot be talked away will crack their unity before Thursday noon"
      ]
    },
    "npc_gareth": {
      "knows": [
        "Greg Okafor in New York is ready to confirm Equity File 44-B live on speaker for Owen Pritchard",
        "An anonymous tip would hand Alistair Finch an easy counter-narrative"
      ],
      "falsely_believes": [
        "Giving Owen Pritchard the 6:22 PM IP log and Belgravia filing today will kill 'Same Director, Same Cage' outright"
      ],
      "hides": [
        "Dry amusement watching Hannah Doyle keep Julian brutally honest in thirty seconds flat"
      ],
      "must_not_know": [
        "That Owen Pritchard will demand formal Charity Commission proof before killing Julian's side of the story"
      ],
      "nested_tom": [
        "Gareth believes joint US-UK Equity testimony on the record will impress any serious London journalist"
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
    },
    "npc_sir_malcolm": {
      "knows": [
        "External auditors sit inside the boardroom holding £270,000 against £380,000 with 50 minutes to 4:45 PM",
        "Philippa Shaw is suspended and Charity Commission filings are submitted"
      ],
      "falsely_believes": [
        "Lindholm's Paragraph 7 Broadway freeze is legally airtight through Monday"
      ],
      "hides": [
        "Quiet reluctant hope that Tessa and Julian somehow pull a lawful £110,000 miracle before 4:45 PM so he never has to sign Zurich's paper"
      ],
      "must_not_know": [
        "That Equity US & UK just proved Lindholm's freeze violates his own November 19 Broadway settlement release"
      ],
      "nested_tom": [
        "Sir Malcolm believes Julian will honor his word and step aside cleanly if 4:45 PM fails"
      ]
    },
    "npc_philippa": {
      "knows": [
        "She has been suspended immediately from Royal Court's Board and Finance Committee with Charity Commission notification pending",
        "Alistair Finch already abandoned her last night and Sir Malcolm still requires £380,000 by Friday 4:45 PM"
      ],
      "falsely_believes": [
        "Her solvency argument will still be vindicated when Tessa fails to raise £380,000 by tomorrow afternoon"
      ],
      "hides": [
        "Bitter sting realizing Alistair Finch never even warned her Owen Pritchard had the Curzon Street IP"
      ],
      "must_not_know": [
        "That Julian and Tessa are already calling Martha Rosen in New York at 1:15 PM"
      ],
      "nested_tom": [
        "Philippa believes Sir Malcolm secretly agrees with her solvency math even while suspending her under Clause Nine"
      ]
    },
    "npc_owen": {
      "knows": [
        "Philippa Shaw was suspended under Clause Nine yesterday",
        "Zurich just claimed on the record that Royal Court's replacement escrow is £110,000 short and legally insolvent as of this morning"
      ],
      "falsely_believes": [
        "Royal Court's counter-escrow has already collapsed and Friday 5:00 PM is merely a formality"
      ],
      "hides": [
        "Sharp professional anticipation—either way, tonight's 6:00 PM print lock is the biggest London arts story of the year"
      ],
      "must_not_know": [
        "That Martha Rosen, Simone, and Robert Gallagher are preparing a final 50-minute transatlantic counter-gambit"
      ],
      "nested_tom": [
        "Owen believes waiting downstairs near Sloane Square around 3:45 PM puts him first in line for the final verdict before 6:00 PM lock"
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
    },
    {
      "chunk_index": 9,
      "beat_range": "97-112",
      "time_span": "2027-01-12T16:48:00Z -> 2027-01-15T15:55:00Z (71h 07m across 16 sequential beats)",
      "summary": "Under Sloane Square's 72-hour ultimatum, Julian ratifies trg_boardroom_watermark_audit_pact with Hannah Doyle and Gareth Price, tells snowbound Montreal Simone the unvarnished truth, and forces Board Chair Sir Malcolm Aldridge to release Jan 5's portal logs via Equity UK statutory notice. Tracing a 6:22 PM Curzon Street download, corporate duplex crop mark (Beat 19 callback), and undeclared £45,000 Belgravia retainer to Finance Vice-Chair Philippa Shaw, Julian resists an anonymous-leak reflex when Hannah pins his notebook shut and faces Sunday Times correspondent Owen Pritchard on live tape alongside Greg Okafor's File 44-B deed and Nadia Osei's Beat 43 check. Sir Malcolm suspends Philippa yet enforces a Friday 4:45 PM £380,000 escrow cutoff; Simone flies overnight from Montreal to spark trg_transatlantic_arts_escrow_counteroffer with Martha Rosen's £110K Broadway surplus and Robert Gallagher's patrons. After Act Two catches uncoerced fire and one unmasked Chelsea night, Arthur Lindholm freezes Martha's £110K wire under Paragraph 7, leaving 50 minutes outside Royal Court's boardroom as two irreversible Season 2 Finale gambits ignite."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 107,
      "timestamp": "2027-01-14T13:15:00Z",
      "scene_title": "The Public-Ledger £380,000 Counter-Escrow",
      "player_input": "Ninety minutes later inside Tessa Byrne's cramped Sloane Square office, with Gareth Price's Equity UK seal beside Sir Malcolm's stamped Clause Nine suspension notice already emailed to Owen Pritchard, I connect Martha Rosen in Manhattan, senior critic Robert Gallagher, and Actors' Equity deputy Greg Okafor onto speaker alongside Tessa, Daniel, Hannah Doyle, and Simone, laying out every exact pound of a Public-Ledger Three-Hundred-Eighty-Thousand-Pound Replacement Escrow before Friday at four-forty-five: \"Philippa Shaw is out and the Charity Commission filing just hit Owen Pritchard's desk, Martha, Robert, Greg. Now we have twenty-seven hours and thirty minutes to clear three hundred eighty thousand pounds conflict-free past Sir Malcolm's external auditors. Tessa locked one hundred ninety thousand from Arts Council UK and independent Chelsea patrons, and Robert, your offer to co-chair an open-ledger craft evening seals the last twenty thousand of that UK tranche today. Martha, you beat Arthur Lindholm once on November nineteenth by cutting your royalty in half; Week Eight on Broadway just hit ninety-four-point-four with zero discounts. Put one hundred ten thousand pounds of audited St. Mark surplus into a strictly ring-fenced transatlantic co-production advance that never touches our ninety-two-percent winter payroll, and Daniel and I will place eighty thousand pounds of our own subordinated first-recoupment advances into open Charity Commission escrow right beside yours. Three tranches, zero secret side deals, every pound audited in daylight before four-forty-five tomorrow. Are we in?\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - TESSA'S OFFICE - AFTERNOON\n\n1:15 PM. Stacked playscripts crowd Tessa's desk around a glowing speakerphone. Julian, Tessa, Daniel, Hannah, Gareth, and Simone gather close as Martha Rosen, Robert Gallagher, and Greg Okafor listen live.\n\nJULIAN\nPhilippa Shaw is out and the Charity Commission filing just hit Owen Pritchard's desk, Martha, Robert, Greg. Now we have twenty-seven hours and thirty minutes to clear three hundred eighty thousand pounds conflict-free past Sir Malcolm's external auditors. Tessa locked one hundred ninety thousand from Arts Council UK and independent Chelsea patrons, and Robert, your offer to co-chair an open-ledger craft evening seals the last twenty thousand of that UK tranche today. Martha, you beat Arthur Lindholm once on November nineteenth by cutting your royalty in half; Week Eight on Broadway just hit ninety-four-point-four with zero discounts. Put one hundred ten thousand pounds of audited St. Mark surplus into a strictly ring-fenced transatlantic co-production advance that never touches our ninety-two-percent winter payroll, and Daniel and I will place eighty thousand pounds of our own subordinated first-recoupment advances into open Charity Commission escrow right beside yours. Three tranches, zero secret side deals, every pound audited in daylight before four-forty-five tomorrow. Are we in?\n\nA crisp, fierce laugh cracks across the Atlantic from Martha Rosen's speaker line.\n\nMARTHA (V.O.)\nArthur Lindholm thinks he can lose Forty-Fourth Street on Sunday and buy Chelsea behind my back on Tuesday? Not on my watch. Greg Okafor just audited our Week Eight cushion right beside my bookkeeper: one hundred ten thousand pounds moves cleanly out of post-floor Broadway surplus without touching one dime of Naomi's marquee or our ninety-two-percent reserve. I am wiring it to Royal Court's Charity Commission escrow desk at three PM New York time.\n\nRobert Gallagher's dry, gravelly critical voice follows steadily over the conference bridge.\n\nGALLAGHER (V.O.)\nCount me in for the Chelsea patrons' craft evening, Tessa, strictly because every penny sits in daylight. I sat in Row Four in November and watched honest actors outlive a billionaire's leash; London deserves the same air.\n\nDaniel signs his £40,000 subordinated advance pledge cleanly beside Julian's £40,000 sheet and slides both straight into Tessa's leather escrow folder.\n\nDANIEL\nForty thousand from my playwright advance, forty thousand from Julian's director stream, subordinated behind cast salaries. Eighty thousand locked.\n\nTESSA\nThree hundred eighty thousand pounds in open Charity Commission escrow, zero Zurich hooks, zero secret side letters. Gareth and I walk the draft deeds to Sir Malcolm's auditors right now, and Julian, get back downstairs at five-thirty because Hannah and Callum still have Act Two waiting."
    },
    {
      "beat_id": 108,
      "timestamp": "2027-01-14T17:30:00Z",
      "scene_title": "The Scene That Cannot Be Bought",
      "player_input": "I jump ahead four hours and fifteen minutes to Thursday early evening at 5:30 PM GMT on Royal Court's warm downstairs stage after Tessa delivers the escrow deeds upstairs, keeping my hands off the probate table and my plain stitched notebook shut as Hannah Doyle and Callum Reid run Daniel's devastating Act Two inheritance turn under Gareth Price's open-minutes book while Simone slips quietly into the dark back row. When Hannah drops the spoken ledger line altogether for two living seconds of unspoken grief and Callum answers her timing on pure instinct without a single directorial cue from me, I wait until the room exhales cleanly before offering one plain two-sentence craft note and nodding toward the back aisle where Simone is rising to her feet: \"Do not touch a single syllable of that silence, Hannah, Callum; you just found the whole spine of Daniel's second act without me lifting a finger, and Gareth can log that in plain ink as your invention, not mine. Take the rest of the night off, both of you, because tomorrow afternoon decides whether London gets to witness this room in spring. And Hannah, before you grab your coat, I believe you already know the actress sitting quietly in Row Ten.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - EARLY EVENING\n\n5:30 PM. Under flat work lamps, Hannah Doyle sets a tin key on the probate table without speaking. Callum Reid holds two stark seconds of living silence opposite her before answering in a low, shattered half-voice as Simone watches motionless from Row Ten.\n\nCALLUM\nBlimey. That beat right there... nobody had to push a single line. It just fell open under the table.\n\nJULIAN\nDo not touch a single syllable of that silence, Hannah, Callum; you just found the whole spine of Daniel's second act without me lifting a finger, and Gareth can log that in plain ink as your invention, not mine. Take the rest of the night off, both of you, because tomorrow afternoon decides whether London gets to witness this room in spring. And Hannah, before you grab your coat, I believe you already know the actress sitting quietly in Row Ten.\n\nGareth Price taps his open daily minutes ledger with one dry, satisfied nod, while Simone walks easily down the dark center aisle to meet Hannah Doyle at the wooden stage edge.\n\nGARETH\nLogged clean at five-thirty-four PM: zero directorial cadence cues, two sovereign actors earning every second of Daniel's ink. Good evening, Miss Baptiste.\n\nHannah steps to the apron lip, looking straight at Simone with wry, piercing peer-to-peer clarity.\n\nHANNAH\nWell. Row Ten without announcing yourself, Simone? First you send Martha Rosen's Broadway surplus across an ocean to rescue our charity board, and now you come watch whether I still flinch at Sloane Square's ghost light. What is the verdict from Forty-Fourth Street?\n\nSIMONE\nMy verdict is that Callum nearly forgot to breathe when you set that tin key down, Hannah, and neither of you glanced once toward the director's chair. That is the only review worth anything in either city.\n\nHannah laughs softly once, slinging her heavy wool scarf around her neck and glancing cleanly at Julian.\n\nHANNAH\nTake her out of this cold theater, Julian, and feed her proper dinner before tomorrow's four-forty-five bank clock eats us all alive. No talk of Sir Malcolm until morning."
    },
    {
      "beat_id": 109,
      "timestamp": "2027-01-14T23:15:00Z",
      "scene_title": "Before Heathrow & Five O'Clock",
      "player_input": "Five hours and forty-five minutes later, at 11:15 PM GMT inside my quiet Chelsea rental flat with winter rain drumming gently on the bay glass and Simone's packed Heathrow bag resting neatly by the hall door for tomorrow morning's eight-twenty-five flight back to Broadway, I turn my phone face-down on the bookshelf, pour out the last warm swallow of red wine, and step close to her beside the low amber lamp with zero directorial polish or talk of Sir Malcolm's bank clock: \"Phone stays face-down until six-forty-five, Simone, and zero talk about Royal Court or three hundred eighty thousand pounds inside this room. Watching you stand at the apron lip talking to Hannah Doyle tonight without a single flicker of armor between the two of you reminded me why leaving the brass lighter in a union vault was the best thing I ever did. You flew across an ocean in January snow just to sit across a kitchen table with me, and I have spent all week trying not to think about how quiet my pulse gets the second you are standing three inches away. Come here.\"",
      "clean_script": "INT. JULIAN'S CHELSEA RENTAL FLAT - NIGHT\n\n11:15 PM. Rain streaks softly down tall Chelsea glass. Simone's zipped Heathrow bag sits beside the hall door. Julian turns his phone face-down beside a low amber lamp and steps directly into her warmth.\n\nJULIAN\nPhone stays face-down until six-forty-five, Simone, and zero talk about Royal Court or three hundred eighty thousand pounds inside this room. Watching you stand at the apron lip talking to Hannah Doyle tonight without a single flicker of armor between the two of you reminded me why leaving the brass lighter in a union vault was the best thing I ever did. You flew across an ocean in January snow just to sit across a kitchen table with me, and I have spent all week trying not to think about how quiet my pulse gets the second you are standing three inches away. Come here.\n\nSimone sets her glass quietly onto the mantel, stepping right inside the warm reach of his arms as her palms slide slowly up his chest to rest steady against his collar.\n\nSIMONE\nGood, because I did not ride an overnight jet out of Quebec snow to listen to charity accounting at eleven-fifteen at night. Seeing Hannah and Callum own that tin key without glancing once toward your chair told me everything I wanted to know before I ever walked back through your front door. Right now you are not Broadway's problem and you are not London's problem.\n\nHer lips lift smoothly to meet his, soft and unhurried in the low amber glow, parting warm beneath his kiss as Julian's hands glide gently down the curve of her back to draw her closer against his chest.\n\nSIMONE\nNo five time zones tonight, Julian. Take your time.\n\nJulian's mouth moves slowly along the warm line of her jaw to the quiet pulse at the base of her neck and smooth collarbone, her fingers lacing softly through his hair as her breath warms against his ear and his wool shirt slips quietly onto the armchair beside them.\n\nSIMONE\nRight there. Stay right where I can feel you breathing until morning.\n\nTheir foreheads rest together in warm silence for one quiet beat before she guides him gently across the shadowed bedroom threshold and the wooden door closes softly against Chelsea rain.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 110,
      "timestamp": "2027-01-15T06:45:00Z",
      "scene_title": "Dawn Aftermath & The Zurich Injunction",
      "player_input": "I cut seven hours and thirty minutes past the fade-to-black straight into Friday dawn, January 15, at 6:45 AM GMT inside my pale-lit Chelsea kitchen, handing Simone a steaming stoneware mug beside her zipped Heathrow suitcase twenty minutes before her cab arrives for Broadway, right as my phone explodes on the table with Martha Rosen calling frantic from 1:45 AM Manhattan AND two consecutive texts landing from Owen Pritchard and Arthur Lindholm's Mayfair concierge. Reading Owen's alert that Zurich just claimed Royal Court's counter-escrow is one hundred ten thousand pounds short right as Martha shouts over speaker that Lindholm's lawyers slapped an overnight Paragraph Seven commercial freeze on St. Mark's surplus wire, I lock eyes dead steady with Simone across the dawn counter and refuse to panic or meet Lindholm in the dark: \"Get Greg Okafor and our Broadway counsel on your morning ledger immediately, Martha; Lindholm signed a November settlement release on post-floor surplus, so his Paragraph Seven freeze is a stalling weapon meant to trap us past four-forty-five London time. Owen Pritchard just texted that Zurich is feeding him our exact one-hundred-ten-thousand-pound shortfall for six o'clock print lock, and Arthur Lindholm just invited me to the Connaught drawing room in Mayfair at one-twenty today. I am going straight into that room, and I am bringing Tessa Byrne and Hannah Doyle through the front door beside me so zero backroom deals touch our open charter. Catch your Heathrow cab, Simone; hold Forty-Fourth Street tonight while I face Zurich in daylight.\"",
      "clean_script": "INT. JULIAN'S CHELSEA RENTAL FLAT - DAWN\n\nFADE IN.\n\n6:45 AM. Gray Chelsea dawn crosses two steaming coffee mugs and Simone's zipped bag by the hall door. Julian's phone buzzes sharply on speaker as Martha Rosen's urgent 1:45 AM New York voice breaks the morning quiet.\n\nMARTHA (V.O.)\nJulian, wake up! At one-thirty New York time, Arthur Lindholm's Manhattan counsel served an emergency Paragraph Seven commercial accounting freeze straight onto St. Mark's operating bank! They locked my one-hundred-ten-thousand-pound transatlantic wire mid-clearing claiming a pending Season One audit review! My lawyer says it is pure bad-faith delay, yet the freeze holds the funds past your four-forty-five London cutoff!\n\nTwo crisp text notifications flash bright across Julian's screen right beneath the active call. Simone leans calmly beside his shoulder reading both aloud without flinching.\n\nSIMONE\nRead the second alert too, Julian. Owen Pritchard at the Sunday Times says Lindholm's Zurich office just offered an on-the-record statement claiming Royal Court's counter-escrow is one hundred ten thousand pounds short and legally insolvent ahead of six PM print lock. And right beneath Owen's text: 'Connaught Drawing Room, Mayfair, 1:20 PM. Let us finish this like adults. Arthur Lindholm.'\n\nJULIAN\nGet Greg Okafor and our Broadway counsel on your morning ledger immediately, Martha; Lindholm signed a November settlement release on post-floor surplus, so his Paragraph Seven freeze is a stalling weapon meant to trap us past four-forty-five London time. Owen Pritchard just texted that Zurich is feeding him our exact one-hundred-ten-thousand-pound shortfall for six o'clock print lock, and Arthur Lindholm just invited me to the Connaught drawing room in Mayfair at one-twenty today. I am going straight into that room, and I am bringing Tessa Byrne and Hannah Doyle through the front door beside me so zero backroom deals touch our open charter. Catch your Heathrow cab, Simone; hold Forty-Fourth Street tonight while I face Zurich in daylight.\n\nMARTHA (V.O.)\nGreg and my banking counsel will be in Manhattan court chambers at nine AM sharp! And Simone, Naomi and Claire are holding the stage door for you when your plane hits JFK at ten-forty-five!\n\nA black cab horn chirps softly outside in Chelsea mist. Simone buttons her wool coat cleanly, lifts her mouth to Julian's for one brief, fierce kiss, and grips her suitcase handle.\n\nSIMONE\nDo not walk into the Connaught apologizing for a single inch of this play, Julian. I land at JFK at ten-forty-five New York time; keep me on Martha's afternoon speaker line before four-forty-five. Go burn his script down."
    },
    {
      "beat_id": 111,
      "timestamp": "2027-01-15T13:20:00Z",
      "scene_title": "Face to Face with Zurich",
      "player_input": "I jump ahead six hours and thirty-five minutes to Friday at 1:20 PM GMT inside the Connaught Hotel's quiet oak drawing room in Mayfair, walking straight past Alistair Finch's startled brow with Tessa Byrne and Hannah Doyle flanking me openly so not a single sentence transpires behind closed doors. Setting copies of Sir Malcolm's Clause Nine suspension of Philippa Shaw squarely beside Arthur Lindholm's espresso cup without sitting until he speaks, I listen flatly as Lindholm confirms his Paragraph Seven Broadway freeze holds Martha's £110,000 past four-forty-five AND slides a crisp one-page resignation deal across the marble table offering to drop the Broadway freeze and fund Winter Quarters in full if I walk away by five o'clock and hand the prompt-book to Alistair's West End supervisor, then answer him dead calm right in front of Tessa and Hannah: \"You forgot two things before booking this room, Arthur. First, I do not take private meetings behind my cast's back anymore, which is why Tessa Byrne and Hannah Doyle are standing right here listening to every syllable for Equity UK's open ledger. Second, you think offering to spare Martha's Broadway house and Daniel's play in exchange for my signature splits this room open, because you still believe this fight is about my name on a marquee. Look closely at the one line buried in paragraph three of your offer: 'West End supervisory oversight under Alistair Finch.' You are not saving Winter Quarters, Arthur; you are buying Daniel's play and Hannah's rehearsal charter with a clean smile. Keep your espresso warm; we have three hours and twenty-five minutes left before four-forty-five, and neither Broadway nor Sloane Square is signing your leash.\"",
      "clean_script": "INT. CONNAUGHT HOTEL DRAWING ROOM, MAYFAIR - EARLY AFTERNOON\n\n1:20 PM. Polished walnut and low cream armchairs. Arthur Lindholm sits serenely beside Alistair Finch over an untouched espresso, his pale eyes registering mild amusement as Julian enters flanked openly by Tessa Byrne and Hannah Doyle.\n\nLINDHOLM\nBringing witnesses to tea, Julian? How thoroughly reformed. Sit or stand, Tessa, Miss Doyle; I prefer clarity anyway. Let us dispense with Philippa Shaw, an overzealous amateur whom Sir Malcolm properly removed yesterday. Today is strictly arithmetic. My Paragraph Seven Broadway accounting review legally holds Martha Rosen's one-hundred-ten-thousand-pound transfer until Monday morning at earliest, leaving Royal Court at two hundred seventy thousand pounds against four-forty-five.\n\nLindholm slides a single crisp cream bond sheet smoothly across the low marble table toward Tessa and Hannah.\n\nLINDHOLM\nHere is my civilized exit for every adult in this room. Before five o'clock, Julian signs a voluntary resignation citing transatlantic commitments, and Winter Quarters proceeds intact at Royal Court under full three-hundred-eighty-thousand-pound funding with routine West End supervisory oversight under Alistair Finch. Simultaneously, my Manhattan counsel lifts Martha Rosen's Paragraph Seven freeze within ten minutes. One signature saves Daniel's play, saves Hannah's spring contract, and keeps St. Mark solvent. Surely a truly selfless director signs that page without blinking.\n\nJULIAN\nYou forgot two things before booking this room, Arthur. First, I do not take private meetings behind my cast's back anymore, which is why Tessa Byrne and Hannah Doyle are standing right here listening to every syllable for Equity UK's open ledger. Second, you think offering to spare Martha's Broadway house and Daniel's play in exchange for my signature splits this room open, because you still believe this fight is about my name on a marquee. Look closely at the one line buried in paragraph three of your offer: 'West End supervisory oversight under Alistair Finch.' You are not saving Winter Quarters, Arthur; you are buying Daniel's play and Hannah's rehearsal charter with a clean smile. Keep your espresso warm; we have three hours and twenty-five minutes left before four-forty-five, and neither Broadway nor Sloane Square is signing your leash.\n\nHannah Doyle lifts Lindholm's cream bond sheet by one corner, reads paragraph three aloud once with dry scorn, and drops it lightly back beside Alistair Finch's knee.\n\nHANNAH\n'Supervisory oversight under Alistair Finch,' the same man who sliced paragraph four off my 2023 Donmar record and handed it to the Sunday Times? Even if Julian stepped off at five o'clock under our own clean-hands pact, Arthur, Daniel pulls Guild rights at five-oh-one and I walk out before Alistair ever steps onto Sloane Square's stage.\n\nTESSA\nThree hours and twenty-five minutes, Arthur. Do not pack your bags for Zurich just yet."
    },
    {
      "beat_id": 112,
      "timestamp": "2027-01-15T15:55:00Z",
      "scene_title": "Sixty-Five Minutes to Five O'Clock",
      "player_input": "I jump ahead two hours and thirty-five minutes to Friday afternoon, January 15, at 3:55 PM GMT in the narrow timber-lined corridor outside Royal Court's closed boardroom, fifty minutes before Sir Malcolm's four-forty-five Charity Commission escrow cutoff, sixty-five minutes before the five o'clock Emergency Board Vote, and two hours five minutes before Owen Pritchard's six o'clock Sunday Times print lock. As Sir Malcolm steps briefly from the oak doorway confirming external auditors are seated inside holding at two hundred seventy thousand pounds, and Gareth Price hurries up the stairs with Martha Rosen, Greg Okafor, and just-landed JFK Simone live on speaker while Owen Pritchard waits downstairs in the Sloane Square cafe, I step squarely beside Tessa, Daniel, Callum, and Hannah under the ticking brass corridor clock and demand the exact irreversible numbers on the table with fifty minutes to live: \"Fifty minutes until four-forty-five, everybody, so give me both cards raw with zero wishful thinking. Sir Malcolm's external auditors are seated behind that door staring at two hundred seventy thousand pounds, Daniel's Dramatists Guild withdrawal sits stamped for five-oh-one, and Owen Pritchard is sitting downstairs waiting to lock Sunday's front page at six. Gareth, Martha, Simone, what did Equity US and Equity UK just find inside Arthur Lindholm's November settlement release, and how do we put one hundred ten thousand verified pounds across Sir Malcolm's desk in fifty minutes without breaking our Clean-Hands Pact or putting St. Mark at risk?\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - BOARDROOM CORRIDOR - LATE AFTERNOON\n\n3:55 PM. A brass corridor clock ticks sharply above narrow timber paneling. Sir Malcolm Aldridge pauses in the cracked boardroom doorway opposite Julian, Tessa, Daniel, Hannah Doyle, and Callum Reid as Gareth Price climbs the stairs phone held live on speaker.\n\nSIR MALCOLM\nExternal auditors are seated inside, Tessa and Julian. Philippa Shaw is gone, yet our escrow screen sits at two hundred seventy thousand pounds against three hundred eighty thousand. At four-forty-five sharp, charity law leaves me two lawful votes at five o'clock: honor Zurich's facility, or cancel Spring 2027. Fifty minutes.\n\nThe heavy oak door clicks shut behind Sir Malcolm. Gareth stops breathless beside Julian, turning up the speaker as Martha Rosen, Greg Okafor, and Simone, fresh off BA117 at JFK, cut through clear.\n\nJULIAN\nFifty minutes until four-forty-five, everybody, so give me both cards raw with zero wishful thinking. Sir Malcolm's external auditors are seated behind that door staring at two hundred seventy thousand pounds, Daniel's Dramatists Guild withdrawal sits stamped for five-oh-one, and Owen Pritchard is sitting downstairs waiting to lock Sunday's front page at six. Gareth, Martha, Simone, what did Equity US and Equity UK just find inside Arthur Lindholm's November settlement release, and how do we put one hundred ten thousand verified pounds across Sir Malcolm's desk in fifty minutes without breaking our Clean-Hands Pact or putting St. Mark at risk?\n\nGARETH\nTwo high-wire doors, Julian, and fifty minutes to pick one! Greg and Martha's counsel just proved Lindholm's November nineteenth Broadway release explicitly waived Paragraph Seven oversight over post-floor co-production surplus! Option One: Martha files an emergency Manhattan injunction right now while Tessa requests a certified twenty-four-hour Charity Commission clearing exception under our escrow clause, high risk if Sir Malcolm's board refuses to wait past five o'clock!\n\nSIMONE (V.O.)\nOption Two: I just touched down at JFK beside Naomi Delgado, Claire, and Robert Gallagher on speaker. If we open a public Transatlantic Guild and Patron Co-Production Bond right now on Owen Pritchard's live press line, backed by Equity UK, Equity US, Gallagher's name, and Martha's audited guarantee, we raise one hundred ten thousand clean pounds in daylight before four-forty-five, OR expose Arthur Lindholm's illegal freeze across Sunday's front page in front of every trustee inside that room!\n\nDaniel holds his stamped Dramatists Guild withdrawal envelope visible in one steady hand beside Tessa.\n\nDANIEL\nAnd remember what happens at five-oh-one if neither door clears four-forty-five: my Guild rights walk out onto Sloane Square with me.\n\nHannah Doyle steps flat beside Julian under the ticking brass clock, her blue eyes fierce and completely level.\n\nHANNAH\nOwen Pritchard is sitting downstairs in the cafe with sixty-five minutes to our board vote and two hours to print lock, and under our Clean-Hands Audit Pact, if we miss four-forty-five cleanly, your own ink commits you to stepping off Winter Quarters at five. Fifty minutes left, Julian. Which door do we kick open right now?"
    }
  ]
}
```

---

## 3. Season 2 Finale Launchpad Brief (Chunk 10: Beats 113-128 — *The 4:45 PM Escrow, Five O'Clock Vote & Spring Curtain*)

### Season 2 Act III Settled Ledger (Beats 97-112 — Closed & Irreversible)
1. **The 72-Hour Clean-Hands Audit Pact & Board Mole Unmasked:** Answering Hannah Doyle's Beat 96 ultimatum under Sloane Square's lamp, Julian ratified **`trg_boardroom_watermark_audit_pact`** (Beat 97), binding the hunt to formal union and charity-governance daylight with zero anonymous counter-leaks. After telling Montreal Simone the unvarnished crisis under `trg_offstage_parity_vow` (Beat 98), Gareth Price's Equity UK statutory Data Protection notice forced Royal Court Chair **Sir Malcolm Aldridge (67)** to unlock Jan 5's IT portal logs (Beat 99). Only two logins touched Entry 02-B: Sir Malcolm's local clerk (6:14 PM) and Finance Vice-Chair **Philippa Shaw (53)** from a Curzon Street Mayfair IP (6:22 PM) — matched by Daniel to a corporate A4 duplex feeder notch (Season 1 Beat 19 callback) alongside Tessa's discovery of Philippa's undeclared £45,000 retainer from Alistair Finch's Belgravia Cultural Holdings (Beat 100).
2. **Clean Hands Tested & Fleet Street Flipped:** When Julian briefly floated an anonymous Belgravia leak before press deadline, **Hannah Doyle** pinned Simone's blank stitched notebook under her palm under `trg_winter_quarters_no_ghosts_protocol` and forced him onto the record (Beat 101). At London Bridge's *Sunday Times* Arts Desk (Beat 102), Julian owned Entry 02-B outright while **Greg Okafor** verified Actors' Equity File 44-B (Beat 42 callback) on speaker and Hannah exposed Finch's cropped 2023 Donmar paragraph—leading correspondent **Owen Pritchard (41)** to cross-check Beat 43 with **Nadia Osei** (Beat 103) and flip his sights onto Finch. In Beat 106, Philippa defended her leak unapologetically on solvency grounds; Sir Malcolm suspended her immediately under Clause Nine and notified the Charity Commission, yet locked a ruthless **Friday 4:45 PM £380,000 conflict-free replacement escrow cutoff**.
3. **Simone's Transatlantic Blueprint, Public Escrow & Chelsea Parity:** With **Naomi Delgado** and **Rafael** holding Broadway cleanly at 94.1%-94.4% through Simone's contracted recovery buffer, Simone flew overnight Montreal-Heathrow (Beat 105) and invoked Martha Rosen's Beat 59 royalty-halving defiance to unlock **`trg_transatlantic_arts_escrow_counteroffer`** (Beat 107): **£190K** Arts Council UK & independent Chelsea patrons (completed by **Robert Gallagher's** open craft evening), **£110K** ring-fenced St. Mark Week 8 Broadway surplus wired by **Martha Rosen**, and **£80K** subordinated advances from Daniel & Julian. After Hannah and Callum unlocked pure uncoerced Act Two flow before a silent Simone in Row Ten (Beat 108), Julian and Simone claimed one deeply unguarded Chelsea night (Beat 109) before Simone departed cleanly on BA117 to hold Friday's Broadway curtain.
4. **Arthur Lindholm's Dawn Kill-Shot & THE BEAT 112 CLIFFHANGER (Fri Jan 15, 3:55 PM GMT):** At 1:30 AM EST Friday (Beat 110), **Arthur Lindholm's** Manhattan counsel weaponized Season 1's Paragraph 7 accounting audit clause to freeze Martha's **£110,000 wire mid-clearing** (£270K vs. £380K) and fed insolvency straight to Owen Pritchard ahead of 6:00 PM print lock. Refusing a private Mayfair backroom, Julian walked into the Connaught Hotel openly flanked by Tessa and Hannah (Beat 111) and rejected Lindholm's velvet resignation-for-solvency offer hiding Alistair Finch's paragraph-three supervisory takeover. At **3:55 PM GMT outside Royal Court's closed boardroom (Beat 112)**—**50 minutes before 4:45 PM escrow verification, 65 minutes before Sir Malcolm's 5:00 PM Emergency Board Vote, and 2h 05m before Owen Pritchard's 6:00 PM print lock**—Gareth Price, Greg Okafor, Martha Rosen, and just-landed JFK Simone reveal Lindholm's freeze violates his own Beat 59 release, placing **two irreversible 50-minute endgame doors** directly in Julian's hands:
   - **Door 1:** Emergency Manhattan release injunction + Tessa invoking `trg_transatlantic_arts_escrow_counteroffer`'s certified 24-hour Charity Commission clearing exception (high risk if Sir Malcolm's board refuses to wait past 5:00 PM);
   - **Door 2:** Launching an immediate public **Transatlantic Guild & Patron Co-Production Bond** straight onto Owen Pritchard's live downstairs press line backed by Equity UK, Equity US, Robert Gallagher, Simone, Naomi, and Martha's audited guarantee (or fusing both!) while Daniel's 5:01 PM Guild withdrawal and Julian's 5:00 PM Clean-Hands resignation hang over Sloane Square.

### Active Triggers Entering Chunk 10 Season 2 Finale (8 Active)
1. **`trg_offstage_parity_vow`** (`active` — Julian & Simone): Peak healed adult parity across both oceans; Simone lands at JFK 10:45 AM EST for Friday St. Mark curtain.
2. **`trg_london_open_door_compact`** (`active` — St. Mark Company, Hannah, Lindholm): Faces its climactic Season 2 verdict at 5:00 PM GMT.
3. **`trg_standby_sovereignty_clause`** (`active` — Julian, Naomi, Rafael, Simone, Claire, Martha): Recast hammer retired; Naomi hands Friday curtain cleanly back to Simone after 94.4% triumph.
4. **`trg_royal_court_open_minutes`** (`active` — Julian, Daniel, Tessa, Hannah, Alistair, Lindholm): Vindicated via Philippa's Clause Nine suspension; governs the final boardroom vote.
5. **`trg_winter_quarters_no_ghosts_protocol`** (`active` — Julian, Hannah, Daniel, Tessa, Gareth, Callum): Act Two flow proved live; guards clean-hands discipline through Finale verdict and opening previews.
6. **`trg_january_bridge_cure_compact`** (`active` — Julian, Martha, Naomi, Rafael, Simone, Claire, Greg): St. Mark's 92% winter floor strictly ring-fenced against Lindholm's Broadway freeze.
7. **`trg_boardroom_watermark_audit_pact`** (`active` — Julian, Hannah, Gareth, Tessa, Daniel, Sir Malcolm, Philippa): 65 minutes left on Friday 5:00 PM resignation guillotine.
8. **`trg_transatlantic_arts_escrow_counteroffer`** (`active` — Julian, Tessa, Martha, Daniel, Sir Malcolm, Lindholm, Hannah, Gareth): 50 minutes left at £270K vs. £380K with certified 24-hour clearing exception live.
