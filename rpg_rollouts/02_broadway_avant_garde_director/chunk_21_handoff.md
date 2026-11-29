# Subagent Rollout Handoff Pack — Chunk 21

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `289` → Beat `304` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2028-04-08T21:15:00Z` (Saturday, Apr 08, 2028 — 09:15 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_21_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `22`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 288)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 289,
  "current_clock_iso": "2028-04-08T21:15:00Z",
  "current_day_label": "Saturday, Apr 08, 2028 — 09:15 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_offstage_parity_vow",
      "name": "The Offstage Parity Rule",
      "status": "active",
      "targets": [
        "npc_simone",
        "pc_julian"
      ],
      "alert": "TIMER_DUE (355.0h >= 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "eve_of_oct_28_southwark_unarmored_adult_parity",
      "collision_warnings": [
        "npc_simone: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "pc_julian: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown"
      ]
    },
    {
      "trigger_id": "trg_transatlantic_coop_guild_charter",
      "name": "The St. Mark & Sloane Square Open-Ledger Co-Op Charter",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_martha",
        "npc_tessa",
        "npc_daniel",
        "npc_gareth",
        "npc_greg",
        "npc_sir_malcolm"
      ],
      "alert": "TIMER_TICKING (0.0h / 2160.0h)",
      "condition": "Binds St. Mark (Broadway) and Royal Court (London) for 12 months under a joint open-ledger Co-Op Guild model co-witnessed by Equity US (Greg Okafor) and Equity UK (Gareth Price): open-book profit sharing across cast, playwrights, and stage management; zero commercial billionaire buyouts without unanimous Ensemble & Guild Council ratification; and automatic suspension of producer and director front-end fees whenever either house falls below 90.0% capacity for two consecutive weeks.",
      "exceptions": [
        "Certified force majeure theater closures",
        "Unanimous emergency liquidity bridge ratified jointly by Equity US, Equity UK, Dramatists Guild, and both boards"
      ],
      "hard_invariants": [
        "Forbids shifting commercial box-office risk onto actors' payroll or open rehearsal minutes while making independent survival brutally accountable to real ticket demand"
      ],
      "intensity_driver": "week_42_91_6pct_clause_four_fee_freeze_officially_thawed_mon_oct_25",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_martha: collides with trg_broadway_clean_glass_homecoming_pact, trg_shubert_alley_clean_glass_showdown",
        "npc_tessa: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_shubert_alley_clean_glass_showdown",
        "npc_daniel: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_gareth: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible",
        "npc_greg: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown"
      ]
    },
    {
      "trigger_id": "trg_five_seat_repertory_equal_cast_pact",
      "name": "The Five-Seat South Bank Rotating Repertory & Peer-Ratification Compact",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_imogen",
        "npc_simone",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_claire",
        "npc_tessa",
        "npc_harriet",
        "npc_gareth"
      ],
      "alert": "TIMER_TICKING (0.0h / 240.0h)",
      "condition": "Ratifies Imogen Adeyemi as full equal fifth co-lead matching Beat 190's 40% equal profit-share parity with zero probation tier; enforces a 10-day director-free peer integration window (Sep 23 - Oct 3) on Ewan's Sitka spruce; and grants Imogen an immediate equal fifth actor vote and single-veto right on trg_live_capture_broadcast_rights_dilemma.",
      "exceptions": [
        "Certified Equity UK medical substitution",
        "Joint transatlantic emergency bridge if St. Mark dips below 90.5%"
      ],
      "hard_invariants": [
        "Forbids treating Naomi's successor as a junior understudy, revoking her equal broadcast residual vote, or overriding peer casting with a celebrity TV name"
      ],
      "intensity_driver": "day_10_peer_integration_completed_cleanly_equal_vote_active",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_imogen: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_simone: collides with trg_offstage_parity_vow, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_rafael: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_hannah: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_callum: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_claire: collides with trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_coop_founder_succession_crucible, trg_shubert_alley_clean_glass_showdown",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible"
      ]
    },
    {
      "trigger_id": "trg_broadway_clean_glass_homecoming_pact",
      "name": "The Spring 2028 St. Mark Homecoming & Broadway Clean-Glass Union Reckoning",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_martha",
        "npc_greg",
        "npc_gareth",
        "npc_priya",
        "npc_simone",
        "npc_imogen",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_daniel",
        "npc_alistair"
      ],
      "alert": "TIMER_TICKING (0.0h / 2160.0h)",
      "condition": "Governs the Co-Op's Spring 2028 Broadway Homecoming twin-bill on West 44th Street opposite Alistair Finch's West 45th Street Hargrave transfer: requires defending Equity US Clean-Glass perpetual streaming residuals and equal five-lead Tony billing against Broadway League & US commercial streaming syndicates with zero flat buyouts or star-hierarchy concessions.",
      "exceptions": [
        "Unanimous five-lead, playwright, and dual-union statutory amendment signed in daylight"
      ],
      "hard_invariants": [
        "Forbids trading Broadway perpetual residuals or demoting any of the five equal leads for Tony nomination eligibility or commercial capitalization"
      ],
      "intensity_driver": "broadway_league_warning_and_finch_45th_street_spring_2028_collision",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_shubert_alley_clean_glass_showdown",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_priya: collides with trg_shubert_alley_clean_glass_showdown",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_alistair: collides with trg_shubert_alley_clean_glass_showdown"
      ]
    },
    {
      "trigger_id": "trg_coop_founder_succession_crucible",
      "name": "The 2028 Ensemble Succession & New-Work Founder-Exit Crucible",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_hannah",
        "npc_tessa",
        "npc_daniel",
        "npc_imogen",
        "npc_rafael",
        "npc_callum",
        "npc_nadia_patel",
        "npc_naomi",
        "npc_claire",
        "npc_gareth",
        "npc_greg"
      ],
      "alert": "TIMER_TICKING (0.0h / 1440.0h)",
      "condition": "Commits Julian Kaczmarek to step back from the director's chair on Daniel's culminating third play (The Open House) in 2028 so the ensemble openly auditions and elects an independent peer director (with Nadia Patel and Naomi Delgado's Chicago lens in the open pool) under Equity minutes; forbids Julian from covertly steering casting, blocking, or tempo from Row Four.",
      "exceptions": [
        "Formal written peer invitation logged in open Equity minutes by the elected director"
      ],
      "hard_invariants": [
        "Proves the Transatlantic Co-Op Guild outlives its founder rather than remaining dependent on Julian Kaczmarek's personal command"
      ],
      "intensity_driver": "daniel_twenty_yellow_pages_open_house_founder_exit_covenant_planted",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_shubert_alley_clean_glass_showdown",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_nadia_patel: collides with trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown",
        "npc_naomi: collides with trg_shubert_alley_clean_glass_showdown",
        "npc_claire: collides with trg_five_seat_repertory_equal_cast_pact, trg_shared_floor_co_directing_compact",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_shubert_alley_clean_glass_showdown"
      ]
    },
    {
      "trigger_id": "trg_shared_floor_co_directing_compact",
      "name": "The Open House Shared-Floor Co-Directing Compact",
      "status": "active",
      "targets": [
        "npc_nadia_patel",
        "npc_devon_brooks",
        "npc_daniel",
        "npc_simone",
        "npc_imogen",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_claire",
        "npc_greg",
        "pc_julian"
      ],
      "alert": "TIMER_TICKING (0.0h / 576.0h)",
      "condition": "Binds Nadia Patel (physical geometry, chair pivots, structural silences) and Devon Brooks (vocal velocity, domestic overlap) as permanent equal co-directors of Daniel's The Open House launching April 10 under Equity US minutes, governed by a strict 5-minute two-take actor tie-breaker rule with Julian's steel office key permanently transferred and zero founder override permitted.",
      "exceptions": [
        "Formal physical stage safety hold invoked by Production Stage Manager Claire"
      ],
      "hard_invariants": [
        "Forbids appealing co-director stalemates back to founder Julian Kaczmarek or breaking the ensemble's 6-0 unanimous compact"
      ],
      "intensity_driver": "unanimous_6_to_0_ratification_and_april_10_rehearsal_launch",
      "collision_warnings": [
        "npc_nadia_patel: collides with trg_coop_founder_succession_crucible, trg_shubert_alley_clean_glass_showdown",
        "npc_devon_brooks: collides with trg_shubert_alley_clean_glass_showdown",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shubert_alley_clean_glass_showdown",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shubert_alley_clean_glass_showdown",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shubert_alley_clean_glass_showdown",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shubert_alley_clean_glass_showdown",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shubert_alley_clean_glass_showdown",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shubert_alley_clean_glass_showdown",
        "npc_claire: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shubert_alley_clean_glass_showdown",
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shubert_alley_clean_glass_showdown"
      ]
    },
    {
      "trigger_id": "trg_shubert_alley_clean_glass_showdown",
      "name": "The April 10 Shubert Alley Clean-Glass Federal Mediation & Voter-Screen Showdown",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_martha",
        "npc_greg",
        "npc_priya",
        "npc_alistair",
        "npc_diane_kessler",
        "npc_victor_chen",
        "npc_simone",
        "npc_imogen",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_daniel",
        "npc_nadia_patel",
        "npc_devon_brooks",
        "npc_tessa",
        "npc_naomi"
      ],
      "alert": "TIMER_TICKING (0.0h / 144.0h)",
      "condition": "Locks the Monday, April 10, 2028 triple convergence: (1) 10:00 AM FMCS Federal Mediation Hearing where St. Mark, Cortlandt Theatre (Alistair Finch + 14 Equity actors), Equity US (Greg Okafor), and Equity UK counsel (Priya Subramanian) confront Diane Kessler's 29-house Multi-Employer standstill petition with Sherman Act boycott evidence; (2) countering Victor Chen's 29-house Hudson Stream voter-screen monopoly via independent live & brass-pinned Clean-Glass voter screenings across New York, Chicago (Naomi Delgado), and London (Tessa Byrne); and (3) protecting Nadia Patel & Devon Brooks's exact April 10 launch of The Open House without founder override.",
      "exceptions": [
        "Signed federal consent decree guaranteeing uncapped Broadway Clean-Glass perpetual residuals across all 32 houses"
      ],
      "hard_invariants": [
        "Forbids trading perpetual US residuals, demoting five equal leads, or delaying Nadia Patel's April 10 launch to settle the FMCS petition"
      ],
      "intensity_driver": "diane_kessler_april_10_fmcs_standstill_and_victor_chen_29_house_voter_monopoly",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact",
        "npc_priya: collides with trg_broadway_clean_glass_homecoming_pact",
        "npc_alistair: collides with trg_broadway_clean_glass_homecoming_pact",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact",
        "npc_nadia_patel: collides with trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact",
        "npc_devon_brooks: collides with trg_shared_floor_co_directing_compact",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_naomi: collides with trg_coop_founder_succession_crucible"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_st_mark_stage",
        "emotional": "razor_endgame_command -> incandescent_season_5_act_2_cliffhanger_poise",
        "producer_patience": "thin",
        "knowledge_gained": "Realized Martha Rosen's audited Week 8 Broadway surplus plus subordinated author/director advances and Robert Gallagher's patron backing can close Royal Court's £190K gap",
        "financial_state": "35k_savings_returned_and_broadway_director_fees_thawed_clean_week_42_91_6pct"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_simone_apartment",
        "age": 28,
        "role": "lead_actress",
        "emotional": "radiant_unhurried_devotion -> unguarded_post_midtown_closeness",
        "artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "deepened_post_strand_parity_and_shared_future",
        "knowledge_gained": "Heard Thames Broadcast's halfway residual concession and framed the lens directly against Beat 12 and Beat 90's Entry 02-B",
        "physiological": "healthy -> acute_winter_vocal_fatigue",
        "cognitive_beliefs": "Realized a physically locked wide 35mm single-perspective frame preserves whole-room honesty without stealing an actor's face"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_st_mark_stage",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "quiet_earned_hardware_trust -> profound_unarmored_artistic_peace",
        "knowledge_gained": "Completed 65-page Act One draft of The Open House ready for peer-director interviews",
        "cognitive_beliefs": "Committed to lifting his single veto only if Opening Night Oct 14 stays strictly unrecorded for three live weeks",
        "social_relational": "deepened_peer_trust_after_julian_gave_him_clean_veto_without_guilt"
      }
    },
    "npc_claire": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "lighting_booth",
        "age": 31,
        "role": "stage_manager_witness",
        "emotional": "deep_settled_command -> crisp_unsentimental_steadiness",
        "knowledge_gained": "Certified 39-second live stage-time parity across all five leads during Helen Brennan's anonymous Fri-Sun audits",
        "social_relational": "signed_permanent_resident_broadway_psm_contract"
      }
    },
    "npc_rafael": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_lyttelton_stage",
        "age": 29,
        "role": "co_star_rival",
        "emotional": "sharp_defensive_pride_flare -> sober_eyes_open_solidarity",
        "social_relational": "assumed_week_eight_rotating_lead_deputy_gavel_from_hannah_doyle",
        "knowledge_gained": "Exposed Schedule Six live in daylight directly to Peter Halvorsen and Equity counsel",
        "psychological_defense": "refuses_guilt_trip",
        "cognitive_beliefs": "False belief shattered: Alistair Finch buried a Beat 39-style unilateral billing-reorder clause and 9-month exclusivity blackout inside Schedule Six of the Duke of York's contract",
        "physiological": "right_knee_strain_warning_from_76_second_pivot -> medically_cleared_with_mandatory_no_pivot_86s_protocol"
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
        "access_security": "open_equity_observer_protocol -> live_producer_and_equity_inspection",
        "physical_condition": "stripped_permanently_to_raw_wooden_boards_and_house_work_lamps"
      }
    },
    "grp_production_equity": {
      "entity_type": "group_or_faction",
      "state": {
        "alert_level": "fmcs_april_10_federal_standstill_petition_filed_by_29_house_broadway_league",
        "external_stance": "dual_broadway_clean_glass_front_st_mark_44th_and_cortlandt_45th_signed_in_equity_us_ink",
        "resources": "week_five_96_8pct_and_three_city_nyc_chicago_london_independent_tony_voter_screening_network_live",
        "cohesion": "21_day_forensic_42_second_parity_binder_sealed_for_march_24_hearing"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "razor_blunt_cross_thames_hostility -> stark_winter_closing_ultimatum",
        "social_relational": "co_founded_permanent_transatlantic_coop_guild_charter_with_tessa_and_both_unions",
        "cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright",
        "knowledge_gained": "Week 40 closed at 89.8% firing Clause Four's automatic fee freeze"
      }
    },
    "npc_greg": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "green_room",
        "age": 44,
        "role": "equity_deputy",
        "emotional": "grave_unshakeable_backing -> warm_off_duty_respect",
        "knowledge_gained": "Served formal Sherman Act preservation notice on Broadway League counsel Diane Kessler",
        "social_relational": "attending_opening_night_as_honored_guest_with_wife_denise"
      }
    },
    "npc_halvorsen": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_lyttelton_stage",
        "age": 49,
        "role": "kings_theatre_hargrave_director",
        "emotional": "razor_cold_betrayed_resolve -> fierce_historic_trans_thames_solidarity",
        "social_relational": "defied_finch_nda_memo_to_bring_six_adult_apprentices_into_sloane_square",
        "cognitive_beliefs": "Realized Julian and Daniel built an airtight legal wall protecting Act Two pauses",
        "knowledge_gained": "Walked directly onto Lyttelton's stage at 4:48 PM with his unsigned Duke of York's broadcast addendum proposing a joint cross-Thames Clean-Glass residual front"
      }
    },
    "npc_lindholm": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mayfair_connaught_room",
        "age": 62,
        "role": "lead_investor",
        "emotional": "surgical_velvet_checkmate -> frosty_strategic_concession",
        "knowledge_gained": "Conceded Royal Court's 7-2 vote and Manhattan Show-Cause Order directly to Julian while shifting battle to March commercial opening",
        "social_relational": "settled_manhattan_court_fees_and_closed_st_mark_file_permanently"
      }
    },
    "npc_nadia": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mezzanine_lounge",
        "age": 34,
        "role": "nyt_arts_reporter",
        "emotional": "sharp_verified_conviction -> energized_investigative_clarity",
        "knowledge_gained": "Learned Julian's £35K savings are locked until May and he refused Weiss's off-book personal guarantee on the record",
        "cognitive_beliefs": "False belief shattered: Julian is not running a secret Svengali trance; he admitted vanity openly and buried the lighter while Lindholm tried to buy the myth"
      }
    },
    "npc_hannah": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "razor_anti_mayfair_fury -> sharp_unsentimental_skepticism",
        "knowledge_gained": "Rejected Lindholm's resignation-for-solvency trap outright after spotting Finch's supervisory takeover clause",
        "social_relational": "assumed_week_seven_rotating_lead_deputy_gavel_from_naomi_delgado",
        "cognitive_beliefs": "False belief shattered: zero trace of Julian's 2023 conditioning exists onstage; Simone and Rafael hold genuine sovereign flow",
        "location": "loc_lyttelton_stage"
      }
    },
    "npc_gallagher": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mezzanine_lounge",
        "age": 58,
        "role": "senior_theater_critic",
        "emotional": "profoundly_moved_critical_conviction -> razor_incandescent_anticipation",
        "knowledge_gained": "Compared Finch's slick commercial Duke of York's preview directly against Winter Quarters' devastating bare-boards final preview"
      }
    },
    "npc_naomi": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_st_mark_green_room",
        "age": 32,
        "role": "st_mark_equity_standby",
        "emotional": "razor_chicago_artistic_director_command -> unsentimental_parting_candor",
        "social_relational": "visiting_st_mark_48_hours_strictly_as_independent_chicago_peer_advisor",
        "knowledge_gained": "Disclosed openly under the 72-hour pact that her Chicago artistic home offered her a fall directing-and-starring residency starting September 1",
        "cognitive_beliefs": "False belief shattered: her September 1 Chicago directing residency can coexist cleanly with four weeks of Edinburgh via an August 25 handoff"
      }
    },
    "npc_tessa": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 46,
        "role": "royal_court_artistic_director",
        "emotional": "razor_alert_focus -> electric_defiant_momentum",
        "knowledge_gained": "Learned Alistair Finch is closing an autumn West End deal with the Hargrave literary estate while selling out The Harbour Lease's March 2 gala"
      }
    },
    "npc_alistair": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_st_mark_stage",
        "age": 54,
        "role": "west_end_commercial_producer",
        "emotional": "slick_mayfair_rider_probe -> formidable_april_10_coalition_resolve",
        "knowledge_gained": "Declined Victor Chen's flat buyout privately while watching the Broadway League test St. Mark's 5-lead Tony billing",
        "social_relational": "publicly_tore_diane_kessler_32_theatre_lockout_pledge_in_half_to_pursue_broadway_clean_glass_for_hargrave"
      }
    },
    "obj_stitched_notebook": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "gifted_by_simone_to_julian",
        "spatial_location": "julian_wool_coat_pocket",
        "physical_condition": "corner_signed_by_hannah_beside_gareth_closing_minute",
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
        "emotional": "defensive_ensemble_friction -> galvanized_unsentimental_peer_respect",
        "knowledge_gained": "Heard Exhibit A File 44-B and Julian's 2023 Donmar disclosure read aloud verbatim on Day One under trg_royal_court_open_minutes",
        "social_relational": "dropped_skepticism_after_watching_julian_countersign_his_own_logged_slip",
        "physiological": "healthy -> mild_lower_back_spasm_medically_cleared_zero_lifting"
      }
    },
    "npc_sir_malcolm": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 67,
        "role": "royal_court_board_chair",
        "location": "loc_nt_river_room",
        "emotional": "profound_unsentimental_respect -> razor_statutory_command",
        "knowledge_gained": "Prepared sworn Schedule B charity affidavit countering Cavendish's UK Subsidy Control appeal",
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
        "location": "loc_waterloo_bridge_walk",
        "emotional": "electrified_watchful_patience -> razor_front_page_launch",
        "knowledge_gained": "Recorded the Cross-Thames Clean-Glass Front, 11-of-14 Covent Garden petition, and Finch's £180K breach ultimatum on the record"
      }
    },
    "npc_harriet": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 42,
        "role": "national_theatre_repertoire_producer",
        "location": "royal_court_boardroom",
        "emotional": "bruised_composed_steel -> galvanized_pragmatic_resolve",
        "knowledge_gained": "Thames Broadcast froze £90,000 in National Theatre winter education grants and her finance chair summoned her for Friday 4:00 PM"
      }
    },
    "npc_moira": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 48,
        "role": "edinburgh_festival_head_of_drama",
        "location": "royal_court_downstairs",
        "emotional": "alert_patronage_pressure -> galvanized_unsentimental_fairness",
        "knowledge_gained": "Inspected Royal Court's stripped £13K bare boards and Naomi/Simone's chalked pivot; agreed to negotiate a binding May 15 interim Lyceum gate upstairs"
      }
    },
    "npc_kenneth": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 57,
        "role": "hargrave_literary_estate_executor",
        "location": "loc_nt_river_room",
        "emotional": "dry_lincolns_inn_precision -> watchful_diplomatic_steel",
        "knowledge_gained": "Delivered Alistair Finch's 4:00 PM Duke of York's Clean-Glass settlement summons",
        "cognitive_beliefs": "False belief shattered: learned Finch may be using Hargrave estate exclusivity to block UK trusts from funding Edinburgh",
        "social_relational": "delivered_signed_hargrave_estate_clarification_letter_without_breaching_october_license"
      }
    },
    "npc_whitaker": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 61,
        "role": "royal_court_finance_trustee",
        "location": "royal_court_boardroom",
        "emotional": "brusque_fiduciary_friction -> dry_vindicated_respect",
        "knowledge_gained": "Admitted on the record that Alistair Finch's City solicitors delivered an unsolicited Monday creditor-risk memo to his chambers"
      }
    },
    "npc_fiona": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 56,
        "role": "caledonian_arts_trust_chair",
        "location": "royal_court_downstairs",
        "emotional": "crisp_statutory_partnership -> deeply_satisfied_scottish_respect",
        "knowledge_gained": "Released Caledonian's £35,000 Second Tranche lifting Barclays to £263,000 ahead of cutoff"
      }
    },
    "npc_ewan": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 54,
        "role": "scottish_union_master_carpenter",
        "location": "edinburgh_clydebank_workshop",
        "emotional": "bristling_craft_authority -> radiant_clydeside_triumph"
      }
    },
    "loc_royal_lyceum_stage": {
      "entity_type": "loc_rehearsal_stage",
      "state": {
        "physical_condition": "clydebank_sitka_spruce_modular_deck_installed_and_city_council_certified",
        "atmosphere": "electric_five_lead_physical_convergence_in_edinburgh"
      }
    },
    "loc_lyttelton_stage": {
      "entity_type": "location",
      "state": {
        "physical_condition": "double_wool_baffles_15_8db_and_dual_brass_pins_certified_for_nov_11",
        "atmosphere": "electric_450_cinema_clean_glass_capture_curtain -> luminous_season_4_closing_stillness",
        "lighting": "work_lights -> single_warm_ghost_light_season_4_curtain"
      }
    },
    "npc_clive": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 46,
        "role": "live_broadcast_film_director",
        "location": "loc_cortlandt_stalls",
        "emotional": "humble_solidarity_with_daniel -> crisp_broadway_craft_focus"
      }
    },
    "npc_priya": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 38,
        "role": "equity_uk_broadcast_negotiator",
        "location": "loc_shubert_alley",
        "emotional": "historic_appellate_triumph -> razor_transatlantic_combat_clarity",
        "knowledge_gained": "Finch's sworn 2-paragraph statement gutted Cavendish's Rule 52 stay ahead of Friday"
      }
    },
    "npc_imogen": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 33,
        "role": "fifth_equal_coop_lead",
        "location": "loc_lyttelton_stage",
        "emotional": "grounded_peer_deputy_command -> incandescent_working_class_leadership",
        "social_relational": "cemented_deep_peer_respect_with_priya_daniel_and_ensemble_refusing_residual_buyout",
        "knowledge_gained": "Learned about Clive Henshaw's £450K global live-capture bid and claimed her equal fifth actor vote immediately"
      }
    },
    "npc_nadia_patel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_cortlandt_stalls",
        "emotional": "unshakeable_peer_director_steel -> luminous_collaborative_flow",
        "knowledge_gained": "Received Alistair Finch's formal triple-salary West End Director offer contingent on clearing Saturday's zero-residual US camera load-in",
        "social_relational": "formally_applied_to_open_house_peer_director_pool_while_honoring_hargrave_notice",
        "age": 26
      }
    },
    "loc_st_mark_stage": {
      "entity_type": "loc_rehearsal_stage",
      "state": {
        "physical_condition": "ewan_sitka_spruce_86s_ramp_and_beat_1_white_spike_tape_installed",
        "atmosphere": "electric_spring_2028_broadway_homecoming_load_in"
      }
    },
    "npc_diane_kessler": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_st_mark_mezzanine",
        "age": 56,
        "role": "broadway_league_labor_counsel",
        "emotional": "surgical_committee_advocacy -> lethal_federal_mediation_counterstrike"
      }
    },
    "npc_victor_chen": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_st_mark_mezzanine",
        "age": 47,
        "role": "hudson_stream_evp",
        "emotional": "urgent_divide_and_conquer_pitch -> sleek_monopoly_checkmate"
      }
    },
    "npc_helen_brennan": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_midtown_tony_boardroom",
        "age": 62,
        "role": "tony_eligibility_chair",
        "emotional": "stark_march_24_ultimatum -> austere_empirical_command"
      }
    },
    "npc_devon_brooks": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_st_mark_stage",
        "age": 37,
        "role": "independent_peer_director_candidate",
        "emotional": "forged_respectful_co_directing_grit -> electric_ensemble_discovery"
      }
    },
    "obj_st_mark_office_key": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "shared_patel_brooks_co_directors",
        "spatial_location": "st_mark_callboard_brass_hook",
        "physical_condition": "plain_steel_key_on_shared_brass_tag"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Week Five closed 96.8%",
        "19 Broadway actors (5 St. Mark + 14 Cortlandt) enter FMCS Monday alongside Alistair Finch",
        "NYC, Chicago Music Box, and Royal Court London launch independent voter screenings",
        "Nadia and Devon lift Julian's old office key Monday at 9 AM"
      ],
      "falsely_believes": [
        "Monday's FMCS hearing will produce a single clean afternoon verdict rather than a grueling multi-day Act III showdown"
      ],
      "hides": [
        "Radiant, fierce love standing beside Julian empty-handed on Beat 1's worn white spike tape"
      ],
      "must_not_know": [
        "What final legal and artistic tests Season 5 Act III (Chunk 21) and the Series Finale (Chunk 22) hold"
      ],
      "nested_tom": [
        "Simone believes everything since Beat 1's brass click was building toward Monday morning"
      ]
    },
    "npc_daniel": {
      "knows": [
        "Devon and Nadia exploded onstage twelve minutes into page 58",
        "Julian refused Rafael's plea to step in"
      ],
      "falsely_believes": [
        "Co-directing is finished and Friday's vote will split 3-3 all over again"
      ],
      "hides": [
        "Sick playwright dread watching his Act One climax caught between two sharp blades"
      ],
      "must_not_know": [
        "That Friday's forged deadlock rule will unlock the strongest scene of his trilogy"
      ],
      "nested_tom": [
        "Daniel believes Hannah is quietly saying 'I told you so' from stage left"
      ]
    },
    "npc_claire": {
      "knows": [
        "All five equal leads clocked within 39 seconds across Helen Brennan's three audited weekend shows"
      ],
      "falsely_believes": [
        "39-second parity guarantees a painless, cost-free Tony ruling Friday"
      ],
      "hides": [
        "Quiet professional pride over the forensic cleanliness of her stopwatch sheets"
      ],
      "must_not_know": [
        "That Helen Brennan's Friday victory will still trigger a brutal Broadway League voter-screening suspension"
      ],
      "nested_tom": [
        "Claire believes Helen Brennan's anonymous auditors left Row Eight genuinely stunned Sunday afternoon"
      ]
    },
    "npc_rafael": {
      "knows": [
        "Claire's 21-day audit proves all five leads sit within 42 seconds of mean live stage time",
        "Julian is sitting silent Friday while the five leads speak for themselves",
        "Winning five Leading slots genuinely risks 5-way vote splitting"
      ],
      "falsely_believes": [
        "Helen Brennan will probably still try to force at least two of them into Featured"
      ],
      "hides": [
        "Quiet pride realizing he voiced the real fear without fracturing the ensemble"
      ],
      "must_not_know": [
        "That all five will win equal Leading eligibility Friday AND get hit immediately with Diane's League voter-screening suspension"
      ],
      "nested_tom": [
        "Rafael believes Callum and Imogen respected him twice as much for naming the ballot math straight"
      ]
    },
    "npc_martha": {
      "knows": [
        "St. Mark Week Two closed 93.4% averting Clause Four cleanly",
        "Cortlandt Theatre hit 96.3%",
        "Diane Kessler locked 29 of 32 Broadway theatres onto her Lockout Pledge",
        "Priya Subramanian lands tomorrow night"
      ],
      "falsely_believes": [
        "Alistair Finch will fold to Shubert and Nederlander landlord pressure by Tuesday"
      ],
      "hides": [
        "Fierce relief at 93.4% undercut by real dread at the 29-of-32 wall"
      ],
      "must_not_know": [
        "That Victor Chen is about to offer Finch a private British Heritage exemption Tuesday morning"
      ],
      "nested_tom": [
        "Martha believes Julian and Priya confronting Finch in Shubert Alley is their only shot to stop signature #30"
      ]
    },
    "npc_greg": {
      "knows": [
        "The 29-house Broadway League filed an FMCS Multi-Employer Impasse petition docketed for Mon Apr 10 at 10 AM",
        "Diane Kessler and Victor Chen requested a Tue Apr 4 3 PM mezzanine session"
      ],
      "falsely_believes": [
        "Tuesday's mezzanine session will strictly concern FMCS mediation procedure"
      ],
      "hides": [
        "Tight union concern over Victor Chen coming upstairs beside Diane Kessler Tuesday"
      ],
      "must_not_know": [
        "That Victor Chen just purchased exclusive North American Tony Voter Digital Screening distribution rights across all 29 League theatres"
      ],
      "nested_tom": [
        "Greg believes Priya Subramanian and Alistair Finch's joint presence Tuesday will be critical"
      ]
    },
    "npc_halvorsen": {
      "knows": [
        "He and Nadia hold paid Row Four seats tomorrow night",
        "Alistair bought a paid aisle seat in Row Nine",
        "Finch's two-paragraph affidavit protected his own £110K while helping South Bank"
      ],
      "falsely_believes": [
        "Alistair's only remaining plan for 2028 is touring Europe"
      ],
      "hides": [
        "Warm genuine pride standing on Lyttelton's apron beside Nadia Patel"
      ],
      "must_not_know": [
        "That Alistair is quietly optioning a West 45th Street Broadway house for Spring 2028"
      ],
      "nested_tom": [
        "Halvorsen believes Nadia Patel is ready to direct her own mainstage production next year"
      ]
    },
    "npc_lindholm": {
      "knows": [
        "Owen Pritchard locked a Sunday Times front page exposing Zurich's bad-faith freeze and Finch's cropped memo",
        "Manhattan court will release Martha's £110,000 plus legal fees Monday morning"
      ],
      "falsely_believes": [
        "Royal Court's stripped bare-boards austerity will look cramped and underfunded next to The Harbour Lease on March 5"
      ],
      "hides": [
        "Genuine cold respect that Julian paid £35,000 of his own money instead of folding"
      ],
      "must_not_know": [
        "That Tessa, Martha, Daniel, and Julian will soon convert this survival pact into a permanent transatlantic co-op guild model"
      ],
      "nested_tom": [
        "Lindholm believes Alistair Finch's commercial West End momentum will still prove big capital outlasts small independent houses"
      ]
    },
    "npc_nadia": {
      "knows": [
        "Julian's £35,000 personal savings remain locked in Royal Court recoupment until late May",
        "Julian refused Ronald Weiss's off-book personal guarantee on the record",
        "Naomi Delgado and Rafael lifted Wednesday matinee to 90.6% with zero discounts"
      ],
      "falsely_believes": [
        "Publishing a sharp counter-dispatch tomorrow will calm Edinburgh's patronage committee automatically"
      ],
      "hides": [
        "Genuine admiration realizing Julian's integrity actually holds even when he is broke"
      ],
      "must_not_know": [
        "That Edinburgh's patronage chair is already demanding an interim May 15 solvency gate before June 15"
      ],
      "nested_tom": [
        "Nadia believes Owen Pritchard is already digging into who fed StageWire the Clause Four draft"
      ]
    },
    "npc_hannah": {
      "knows": [
        "Nadia and Devon turned Wednesday's blowup into a concrete two-take actor deadlock rule",
        "Julian's office key is permanently retired from his belt"
      ],
      "falsely_believes": [
        "Nadia Osei's Friday column alone will force Diane Kessler to drop her Lockout Pledge"
      ],
      "hides": [
        "Deep, warm satisfaction seeing St. Mark truly outgrow one founder"
      ],
      "must_not_know": [
        "That Diane Kessler is already racing to 29 of 32 theatre signatures by Sunday evening"
      ],
      "nested_tom": [
        "Hannah believes Naomi Delgado in Chicago is going to cheer loud when she hears 6-0"
      ]
    },
    "npc_gallagher": {
      "knows": [
        "The Harbour Lease is commercially slick and tourist-proof at £145 yet emotionally sealed",
        "Hannah and Callum's sideways-chair bare-boards silence stopped 400 Chelsea patrons cold tonight"
      ],
      "falsely_believes": [
        "Julian is already financially flush again after Martha's January Manhattan court win"
      ],
      "hides": [
        "Quiet excitement knowing his March 6 review is going to shake both sides of the Atlantic"
      ],
      "must_not_know": [
        "That National Theatre's repertoire director is already quietly exploring an August Edinburgh twin-bill invitation"
      ],
      "nested_tom": [
        "Gallagher believes Martha and Tessa must turn this winter coalition into a permanent transatlantic structure"
      ]
    },
    "npc_naomi": {
      "knows": [
        "Nadia Patel and Devon Brooks won 6-0 unanimous ratification and Julian is staying strictly upstairs off the floor"
      ],
      "falsely_believes": [
        "Broadway's spring fight is winding down calmly now that St. Mark won Helen Brennan's vote"
      ],
      "hides": [
        "Fierce Chicago delight knowing St. Mark grew all the way up"
      ],
      "must_not_know": [
        "That Diane Kessler just filed an April 10 FMCS federal standstill AND Victor Chen bought 29-house Tony voter digital screening rights"
      ],
      "nested_tom": [
        "Naomi believes Julian finally sounds completely free on the phone"
      ]
    },
    "npc_tessa": {
      "knows": [
        "Julian accepted stepping back from the director's chair on Daniel's third play in open union ink",
        "St. Mark returns to Broadway Spring 2028 opposite Alistair Finch on West 45th Street"
      ],
      "falsely_believes": [
        "Julian will find stepping back from directing easier now that he mastered hands-off tech"
      ],
      "hides": [
        "Deep, fierce admiration knowing almost no director alive signs their own succession in daylight"
      ],
      "must_not_know": [
        "How hard watching another director take Daniel's final play will test Julian's deepest reflexes in Season 5"
      ],
      "nested_tom": [
        "Tessa believes Nadia Patel's name will leap immediately to the top of the ensemble's 2028 shortlist"
      ]
    },
    "npc_alistair": {
      "knows": [
        "All 14 Cortlandt actors signed Clean-Glass affidavits beside St. Mark's five leads",
        "St. Mark hit 96.8% while three cities mobilize against Victor Chen's 29-house blackout"
      ],
      "falsely_believes": [
        "Diane Kessler will blink immediately Monday morning once she sees Mayfair and Equity US standing together"
      ],
      "hides": [
        "Genuine, unvarnished thrill playing the biggest Broadway stakes of his career on West 44th and 45th Street"
      ],
      "must_not_know": [
        "What brutal concessions or industry fracture FMCS mediation will force in Chunk 21"
      ],
      "nested_tom": [
        "Alistair believes Julian stepping away from the director's key actually made him a far sharper adversary for Diane Kessler"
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
        "Equity physio cleared him strictly with zero heavy lifting",
        "Ewan is fitting wool felt glide pads under his sideways chair legs",
        "Hannah and Imogen will share the chair turn cleanly during 2 PM sound check"
      ],
      "falsely_believes": [
        "Sharing the chair turn might look clumsy on Clive's wide 35mm lens"
      ],
      "hides": [
        "Sharp embarrassment tweaking his back on the morning of 450 cinemas"
      ],
      "must_not_know": [
        "That sharing the chair turn silently will actually deepen Act Two's visual intimacy on the wide frame"
      ],
      "nested_tom": [
        "Callum believes Julian refusing to step in from Southwark shows complete trust in the five of them"
      ]
    },
    "npc_sir_malcolm": {
      "knows": [
        "Finch's £110K cleared Barclays privately at 9 AM",
        "Cavendish's Nov 12 brief targets NT public subsidy under Subsidy Control law",
        "Schedule B of Beat 126's Charter explicitly barred cross-subsidy between UK charity funds and St. Mark"
      ],
      "falsely_believes": [
        "Filing his Schedule B affidavit Wednesday will deter Cavendish from seeking an emergency stay before Friday"
      ],
      "hides": [
        "Quiet vindication that his March insistence on rigid charity accounting just saved both theatres"
      ],
      "must_not_know": [
        "That Cavendish will still file a Rule 52 emergency stay on Sunday night naming Alistair Finch as a witness"
      ],
      "nested_tom": [
        "Sir Malcolm believes Harriet's Finance Chair will recognize his City solicitor rigor immediately"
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
        "Both Lyttelton and Halvorsen signed a joint Clean-Glass Residual Front backed by Ewan's brass focus-lock pins and 11 of 14 Covent Garden actors",
        "Finch served Halvorsen a 60-minute £180K breach demand at 5:04 PM"
      ],
      "falsely_believes": [
        "National Theatre South Bank's general corporate sponsors are wholly insulated from Thames Broadcast's anger"
      ],
      "hides": [
        "Rare journalist exhilaration knowing this piece will dominate London cultural politics all week"
      ],
      "must_not_know": [
        "That Thames Broadcast's managing director is already preparing to yank £90,000 from National Theatre's winter education fund tomorrow"
      ],
      "nested_tom": [
        "Owen believes Alistair Finch will show up on South Bank himself before Wednesday dusk once this front page hits"
      ]
    },
    "npc_harriet": {
      "knows": [
        "£54,000 is verified of £90,000 after all four craft matinees",
        "Manchester HOME hit 98% sold",
        "Finch's sworn statement blunted Cavendish's Rule 52 stay"
      ],
      "falsely_believes": [
        "Tomorrow morning's uplink check will be smooth sailing"
      ],
      "hides": [
        "Quiet awe realizing twelve state schools are within one night of full funding"
      ],
      "must_not_know": [
        "That a North Sea storm will knock out the northern UK satellite dish overnight"
      ],
      "nested_tom": [
        "Harriet believes Alistair buying Row Nine shows genuine sporting respect underneath his Mayfair armor"
      ]
    },
    "npc_moira": {
      "knows": [
        "The Co-Op cleared £94,500 conflict-free ahead of May 15 5:00 PM and locked the 650-seat Royal Lyceum permanently",
        "Harriet Benton locked NT's £60,000 co-commission right beside it"
      ],
      "falsely_believes": [
        "Alistair Finch has now lost his August Edinburgh angle permanently"
      ],
      "hides": [
        "Fierce Scottish delight watching an open-ledger company beat a Mayfair commercial blockade fair and square"
      ],
      "must_not_know": [
        "That Finch's embargoed press release announcing Peter Halvorsen at King's Theatre four blocks away drops at 6:00 AM Sunday"
      ],
      "nested_tom": [
        "Moira believes Fiona Campbell's remaining £35K will lock smoothly next month once Scottish freight contracts sign"
      ]
    },
    "npc_kenneth": {
      "knows": [
        "His Schedule Nine streaming prohibition held firm as the linchpin preventing Finch from taking Thames Broadcast's exit"
      ],
      "falsely_believes": [
        "Once Monday's injunction fails, Thames Broadcast will drop litigation permanently"
      ],
      "hides": [
        "Dry Lincoln's Inn satisfaction watching a bully's own contract discipline him cleanly"
      ],
      "must_not_know": [
        "That Thames Broadcast will appeal to the Court of Appeal after Monday's ruling"
      ],
      "nested_tom": [
        "Kenneth believes Alistair is genuinely impressed by Priya Subramanian's legal precision"
      ]
    },
    "npc_whitaker": {
      "knows": [
        "Barclays verified £228,000 + £35,000 = £263,000 conflict-free ahead of June 15 5:00 PM BST",
        "Julian's £35K and Daniel's £40K remain subordinated until Edinburgh closes solvent"
      ],
      "falsely_believes": [
        "Keeping £75,000 locked through September 15 will still be necessary even if August Edinburgh sells strong"
      ],
      "hides": [
        "Rare, genuine admiration for an arts company that never once asked him to smudge a single charity statute"
      ],
      "must_not_know": [
        "That Edinburgh's 98.7% four-week sellout will generate £72,000 net surplus allowing him to execute Exception #2 early on August 29"
      ],
      "nested_tom": [
        "Whitaker believes Sir Malcolm now views this Co-Op as Royal Court's cleanest fiscal precedent in twenty years"
      ]
    },
    "npc_fiona": {
      "knows": [
        "Ewan MacAllister's Clydebank Co-Op meets her Scottish technical crew rider cleanly at £21,000",
        "Caledonian's £35,000 Second Tranche is bound for automatic release ONLY when Barclays clears £226,000 before June 15 5:00 PM BST",
        "Julian accepted the Four-Block Non-Sabotage Clause without hesitation"
      ],
      "falsely_believes": [
        "Clearing £71,500 over eighteen days with Royal Lyceum box office opening next week looks firmly within reach"
      ],
      "hides": [
        "Genuine Scottish satisfaction watching this Co-Op fight cleaner than Mayfair at every turn"
      ],
      "must_not_know": [
        "That Alistair Finch's June 4 King's Theatre gala push and a municipal rigging bond will strip £14,000 off their final margin on June 14"
      ],
      "nested_tom": [
        "Fiona believes Julian meeting Peter Halvorsen openly with Hannah Doyle two tables over proves zero backroom vanity remains"
      ]
    },
    "npc_ewan": {
      "knows": [
        "Lyttelton's bare concrete return vent is causing the 17.6 dB resonance",
        "Tessa authorized union BECTU overtime for double Scottish wool duct baffles Monday morning"
      ],
      "falsely_believes": [
        "Getting beneath 16 dB Tuesday solves every technical hurdle before Nov 11"
      ],
      "hides": [
        "Fierce Clydeside pride proving wool felt beats 1970s London concrete"
      ],
      "must_not_know": [
        "That a North Sea storm will knock out Clive's northern satellite dish on Nov 11 morning"
      ],
      "nested_tom": [
        "Ewan believes Clive snapped solely from 450-cinema nerves, not disrespect for brass"
      ]
    },
    "npc_clive": {
      "knows": [
        "15.8 dB and dual brass pins are sealed on Gareth's Chancery audit",
        "Daniel verified the wide viewfinder and accepted the taped tally LED"
      ],
      "falsely_believes": [
        "Satellite uplink check Thursday morning will be routine"
      ],
      "hides": [
        "Quiet pride standing cleanly beside Ewan and Daniel"
      ],
      "must_not_know": [
        "That a North Sea storm will knock out his primary northern Ku-band dish at dawn Thursday"
      ],
      "nested_tom": [
        "Clive believes Daniel will keep his veto pen capped Thursday night if the feed holds clean"
      ]
    },
    "npc_priya": {
      "knows": [
        "Alistair Finch broke the 32-theatre lockout publicly to film Hargrave under Clean-Glass",
        "Clive Henshaw is flying to Manhattan for Tuesday's Cortlandt meeting"
      ],
      "falsely_believes": [
        "Diane Kessler's main countermove will be limited to commercial press and landlord calls"
      ],
      "hides": [
        "Sharp legal dread predicting the Broadway League's Executive Board will invoke federal Multi-Employer Impasse before April 10"
      ],
      "must_not_know": [
        "That Victor Chen is already finalizing an exclusive 29-house Tony Voter Digital Screening deal with the League"
      ],
      "nested_tom": [
        "Priya believes Alistair's self-interest is the single sharpest wedge available to crack American commercial orthodoxy"
      ]
    },
    "npc_imogen": {
      "knows": [
        "All five equal leads are signed onto Claire's 42-second Midtown binder",
        "Nadia and Devon's April 10 schedule is already printed and clean"
      ],
      "falsely_believes": [
        "Winning Helen Brennan's vote Friday ends Diane Kessler's leverage over Tony voters"
      ],
      "hides": [
        "Fierce Manchester joy getting to walk into a Midtown Broadway boardroom as an equal lead"
      ],
      "must_not_know": [
        "That Diane Kessler's Executive Board already drafted a League Voter-Screening Suspension ready for Friday afternoon"
      ],
      "nested_tom": [
        "Imogen believes Julian stepping back from Friday's podium shows total trust in all five of them"
      ]
    },
    "npc_nadia_patel": {
      "knows": [
        "Alistair signed full Equity US Clean-Glass ink for Hargrave while conceding her April 10 exit",
        "Clive Henshaw verified 15.6 dB at Cortlandt",
        "Diane Kessler called a 5 PM League board vote"
      ],
      "falsely_believes": [
        "Her remaining twelve days at Cortlandt will run smoothly now that Alistair signed"
      ],
      "hides": [
        "Fierce satisfaction shutting down Finch's three-week delay rider right in front of Peter Halvorsen"
      ],
      "must_not_know": [
        "That Devon and she will hit a live page 58 latch deadlock during Saturday's April 1 table read"
      ],
      "nested_tom": [
        "Nadia believes Alistair genuinely respected her more for refusing to budge off April 10"
      ]
    },
    "npc_diane_kessler": {
      "knows": [
        "St. Mark won 9-3 equal Leading eligibility",
        "She suspended St. Mark from League voter screenings ahead of April 10",
        "Nadia Osei and Owen Pritchard are waiting downstairs on the sidewalk"
      ],
      "falsely_believes": [
        "Cutting off 800 out-of-town Tony voters will frighten Alistair Finch back into League discipline"
      ],
      "hides": [
        "Stinging annoyance at Priya Subramanian immediately flagging concerted antitrust boycott in front of twelve Tony governors"
      ],
      "must_not_know": [
        "That Alistair Finch is going to tear her blank Lockout Pledge straight in half on St. Mark's walnut table Sunday"
      ],
      "nested_tom": [
        "Diane believes Victor Chen's digital screening monopoly will close any gap St. Mark tries to build"
      ]
    },
    "npc_victor_chen": {
      "knows": [
        "Martha, Tessa, and Julian immediately countered his 29-house voter buyout with live Broadway seats plus Chicago Music Box and Royal Court London"
      ],
      "falsely_believes": [
        "An independent three-city screening blitz cannot reach enough out-of-town Tony voters to hurt Hudson Stream's monopoly"
      ],
      "hides": [
        "Sharp flicker of irritation hearing Naomi Delgado's Chicago Music Box and London's Royal Court named right across the walnut"
      ],
      "must_not_know": [
        "That St. Mark is about to hit 96.8% paid capacity by Saturday matinee while all 14 Cortlandt actors sign Clean-Glass affidavits"
      ],
      "nested_tom": [
        "Victor believes FMCS federal standstill Monday is still Diane's strongest lock"
      ]
    },
    "npc_helen_brennan": {
      "knows": [
        "Her committee voted 9-3 vacating the March 13 Split Notice with zero special ballot shield",
        "Diane Kessler immediately suspended St. Mark from the League's Shared Commercial Voter-Screening Pool"
      ],
      "falsely_believes": [
        "Her own job is now safely insulated from Diane Kessler's labor war"
      ],
      "hides": [
        "Cold disapproval watching Diane Kessler turn an independent awards ruling into a commercial boycott five minutes after the gavel"
      ],
      "must_not_know": [
        "That Victor Chen is about to buy exclusive Tony Voter Digital Screening rights across 29 League houses in early April"
      ],
      "nested_tom": [
        "Helen believes Diane's heavy-handed retaliation just turned St. Mark into Manhattan's biggest ticket by Sunday"
      ]
    },
    "npc_devon_brooks": {
      "knows": [
        "All six voting artists ratified Shared-Floor Co-Directing 6-0 unanimously",
        "Julian's steel office key now hangs on the PATEL / BROOKS callboard tag",
        "Full rehearsals launch April 10 when Nadia's Hargrave contract ends"
      ],
      "falsely_believes": [
        "The hardest creative clash between him and Nadia is already behind them"
      ],
      "hides": [
        "Startled pride watching Hannah Doyle vote yes without hesitation"
      ],
      "must_not_know": [
        "That page 58's exit latch will force them to actually execute their two-take actor rule live on April 1"
      ],
      "nested_tom": [
        "Devon believes Julian looks ten years lighter after handing over that steel key"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk_index": 13,
      "beat_range": "161-176",
      "time_span": "2027-05-16T21:10:00Z -> 2027-06-14T21:00:00Z (28d 23h 50m across 16 sequential beats)",
      "summary": "Rejecting coercive non-competes after Beat 160's disclosures, Julian and Week 5 Deputy Simone back Claire's crisp refusal of Peter Halvorsen, engineer an August 25 Edinburgh-to-Chicago handoff on Beat 1's white spike tape for Naomi Delgado, and sit with Rafael and Equity counsel as Schedule Six exposes Alistair Finch's Beat 39-style October billing cage; backed by a 40% equal touring profit pool, Rafael declines triple scale in daylight. When Week 25 slips to 89.6%, colliding Clause Four with Ronald Weiss's £45K Cross-Default, Julian plants trg_weiss_fourteen_day_broadway_cure while Scottish master carpenter Ewan MacAllister's Sitka spruce deck trims £7K off Lothian Freight (£261K wall) and unlocks Fiona Campbell's trg_clydebank_scottish_timber_escrow_pact (£226K gate). After Halvorsen's unclicked Beat 45 silver pen warning on Lothian Road, St. Mark smashes 92.4%, 93.8% (retiring Weiss's cure), and 94.6% alongside £24K Lyceum pre-sales and £22.5K capped subscribers (£212K), yet Finch's gala freezes £14K—colliding his £14K velvet offer against Kenneth Hargrave's £16K 1972 Trust Stipend nineteen hours before June 15."
    },
    {
      "chunk_index": 14,
      "beat_range": "177-192",
      "time_span": "2027-06-14T21:20:00Z -> 2027-08-29T20:15:00Z (75d 22h 55m across 16 sequential beats)",
      "summary": "Rejecting Alistair Finch's £14,000 first-refusal collar unanimously after Daniel's brief fatigue wavering, the Co-Op stakes June 15 on Kenneth Hargrave's £16,000 1972 Educational Matinee Public-Trust Stipend. When Finch's 7:30 AM NDA memo pins Royal Court at 19 of 20 adult postgraduate fellows, Peter Halvorsen escorts six of his own King's Theatre adult apprentices into Row Six (25 fellows), earning Lincoln's Inn certification through 90 unedited minutes of bare-boards craft. At 4:50 PM BST June 15, Barclays clears £228,000 (+£16K), firing Dr. Fiona Campbell's £35,000 to £263,000 (+£2K over £261K) and retiring June 15's covenant. In August Edinburgh, Ewan MacAllister's Sitka spruce deck and Callum's gritty Opening Night rasp win five stars and eight seconds of stillness opposite Halvorsen's four-star King's Theatre; Naomi completes her August 25 Chicago handoff, 98.7% capacity distributes £4,800 equal profit-shares and returns £75,000 via Exception Two, retiring all five Season 3 compacts while launching Season 4's South Bank transfer and £450,000 live-capture dilemma beneath Royal Lyceum's 9:15 PM ghost light."
    },
    {
      "chunk_index": 15,
      "beat_range": "193-208",
      "time_span": "2027-09-20T13:00:00Z -> 2027-10-05T15:45:00Z (15d 2h 45m across 16 sequential beats)",
      "summary": "Three weeks after Edinburgh, Ewan MacAllister's Sitka spruce rolls onto National Theatre South Bank's Lyttelton stage for October 14's twin-bill clash across Waterloo Bridge with Alistair Finch and Peter Halvorsen's 89%-sold Duke of York's Hargrave while Naomi Delgado extends her Chicago storefront residency permanently. On Beat 1's white spike tape, Manchester/RSC veteran Imogen Adeyemi rejects Naomi imitation, kills a BBC star fallback, signs trg_five_seat_repertory_equal_cast_pact on equal terms, and backs £12 regional cinema access before siding fiercely with Equity negotiator Priya Subramanian against Thames Broadcast's flat residual buyouts. During Clive Henshaw's 15.4 dB wool-baffled Blind-Lens Test, Imogen and Callum unlock Act Two while Clive's 2mm Lens Two pull triggers Daniel's Beat 90 callback yet reveals wide Lens One honesty, inspiring Ewan's brass focus-lock pins. As St. Mark hits an 89.7% Clause Four Strike and Clive splits Nordic Art-House loose for £280,000 Clean-Glass, Halvorsen walks alone onto Lyttelton ten minutes before 5 PM carrying his unsigned Finch streaming rider."
    },
    {
      "chunk_index": 16,
      "beat_range": "209-224",
      "time_span": "2027-10-05T15:51:00Z -> 2027-10-14T17:15:00Z (9d 1h 24m across 16 sequential beats)",
      "summary": "At 5:00 PM Tue Oct 5 on Lyttelton's spruce deck, the Co-Op rejects Thames Broadcast's £450K buyout (Martha logging a fiduciary protest abstention), retires trg_blind_lens_acoustic_test_protocol into permanent brass-pinned hardware law, and signs trg_cross_thames_clean_glass_union_front beside Peter Halvorsen under Daniel's three-week unrecorded Opening Night rule. Alistair Finch suspends Halvorsen under a £180K breach claim, freezes £90K of unrelated National Theatre grants via Thames Broadcast, and dangles a triple-salary West End Director contract before Beat 180 Associate Director Nadia Patel, who exposes it to Covent Garden's cast for a 13-to-1 Equity refusal paired with Kenneth Hargrave's Schedule Nine streaming veto. When St. Mark hits 89.8% firing Clause Four (trg_broadway_clause_four_winter_bridge), Finch settles in Duke of York's velvet stalls for £360K dual-house Nordic Clean-Glass (claiming equal billing and Oct 28 first-mover screens), clearing £90K at Barclays as Ewan's spruce ramp locks 86-second dress and Thames Broadcast drops a High Court antitrust writ 73 minutes before Oct 14 twin curtains."
    },
    {
      "chunk_index": 17,
      "beat_range": "225-240",
      "time_span": "2027-10-14T20:55:00Z -> 2027-10-29T16:15:00Z (14d 19h 20m across 16 sequential beats)",
      "summary": "Opening Night Oct 14 stays unrecorded on Ewan's Sitka spruce ramp (9 seconds of stillness, 93.9% -> 94.6% -> 95.1% off 5-star reviews clearing NT Finance's 94.0% floor) before Priya unseals Thames Broadcast's Chancery antitrust writ. Alistair Finch tears up Thames Broadcast's £160K private exit memo to defend his Oct 28 European cinema crown under oath and joins Julian volunteering Clive's subpoenaed Sept 29 email into six-day chronology. On Oct 18 Mr. Justice Henderson upholds Equity's TULRCA/Albany labor immunity and protects Barclays' £90K, retiring trg_live_capture_broadcast_rights_dilemma into trg_chancery_ringfence_capture_audit (separating Oct 28 £110K and Nov 11 £160K), while Thames Broadcast permanently cancels NT's £90K youth grants, prompting Imogen and Kenneth's trg_south_bank_youth_endowment_pledge. St. Mark clears 91.2% and 91.6% thawing Clause Four; Clive, Ewan (brass base dowel), and Nadia kill Finch's motorized pan-head hands-off at 16.1 dB; and Oct 28's 412-cinema broadcast clears £110K and £38K of £90K youth funds as Cavendish serves a Nov 12 Court of Appeal brief isolating Lyttelton's Nov 11 capture and Nov 15's double deadline."
    },
    {
      "chunk_index": 18,
      "beat_range": "241-256",
      "time_span": "2027-11-01T10:30:00Z -> 2027-11-15T21:15:00Z (14d 10h 45m across 16 sequential beats)",
      "summary": "Sir Malcolm's Beat 126 Schedule B wall defeats Martin Cavendish KC's UK Subsidy Control attack while Beat 242 honors Beat 1's exact one-year anniversary (Nov 4, 9:15:45 PM) closing Daniel's 21 unrecorded nights at 96.0% and shifting Nov 11's curtain to 7:20 PM GMT. Refusing a 0.5 dB concrete waiver, Ewan's doubled wool baffles lock 15.8 dB with both brass pins sealed and Clive black-taping the red tally LED, while Craft Matinees #3-#4 lift NT Youth Access to £54,000 and Alistair Finch's literal two-paragraph Oct 11 affidavit guts Cavendish's Rule 52 stay. Overcoming a Nov 11 North Sea gale via Ewan's uncompressed dark fiber and Callum's back spasm via felt chair pads, all five leads hold 10 unbroken seconds across 450 cinemas (Manchester HOME 98%, Chicago Music Box 100% with Naomi Delgado); Daniel caps his veto pen retiring trg_chancery_ringfence_capture_audit (£160K Gate Two passed). On Nov 12 Lady Justice Ashworth dismisses Cavendish 3-0 codifying Clean-Glass residuals permanently under TULRCA (retiring trg_cross_thames_clean_glass_union_front) while leaving Thames Broadcast's £90K grant cancelled and Finch optioning West 45th Street for 2028. On Nov 15 Barclays clears £160K (St. Mark 92.3%, burying closing docket) and £38,500 UK regional cinema receipts (£92,500 total, +£2,500 surplus for 13 schools), retiring all three remaining Season 4 clocks, planting Season 5's Broadway Homecoming & Founder Succession hooks before Beat 256's 9:15 PM ghost-light curtain."
    },
    {
      "chunk_index": 19,
      "beat_range": "257-272",
      "time_span": "2028-02-28T15:00:00Z -> 2028-03-13T21:15:00Z (14d 6h 15m across 16 sequential beats)",
      "summary": "Returning across the Atlantic onto West 44th Street on Feb 28, 2028, Ewan MacAllister bolts his Sitka spruce deck, flush 86-second knee ramp, and Callum's felt-padded chair right over Beat 1's white spike tape opposite Alistair Finch's West 45th Street Cortlandt Theatre transfer of Hargrave (with Halvorsen and Associate Director Nadia Patel). Broadway League counsel Diane Kessler declares UK TULRCA stops at the Atlantic while Hudson Stream's Victor Chen swings twice ($650K buyout + solo-star marquee bonus, then a $400K 36-month sunset residual trap dismantled by Priya Subramanian), yet Julian exposes Finch's private refusal of flat buyouts on Leap Day in Shubert Alley, fracturing League unity. When Tony Eligibility Chair Helen Brennan warns five equal leads risk ballot splitting, Rafael voices raw ambition before closing ranks behind Claire's audited stage-time logs, planting trg_broadway_five_lead_tony_eligibility_gate. Visiting strictly for 48 hours from her thriving Chicago storefront, Naomi Delgado meets Imogen face to face and mirrors Julian's Row Four tension ahead of fierce interviews with Brooklyn Obie-winner Devon Brooks and Nadia Patel on Daniel's 65-page Act One of The Open House. Planting trg_open_house_peer_director_trial_window (Row Four Silence Bar) after leaving Daniel's midnight text unanswered, Julian renews Year Two of Beat 126's Charter spotless on its exact March 8 anniversary and holds total silence through Devon's kinetic Trial One (snapping Simone's Row Four glance) and Nadia's surgical Trial Two. When Saturday's ballot ties 3-3 (Hannah/Imogen/Callum for Nadia; Rafael/Daniel/Simone for Devon), Julian voluntarily abstains permanently. Post-DST Mon Mar 13 closes Season 5 Act I at maximum tension: Helen Brennan's 10-day March 24 Split Notice, St. Mark scraping 90.2% vs. Finch's 96.1%, Alistair holding Diane's 32-theatre Lockout Pledge unsigned, and Nadia + Devon proposing Shared-Floor Co-Directing over Julian's surrendered director's office key."
    },
    {
      "chunk_index": 20,
      "beat_range": "273-288",
      "time_span": "2028-03-14T14:30:00Z -> 2028-04-08T21:15:00Z (25d 6h 45m across 16 sequential beats)",
      "summary": "Across Season 5 Act II (Mar 14 - Apr 8, 2028), Hannah Doyle and Daniel refuse to ratify untested co-directing chemistry, forcing Nadia Patel and Devon Brooks into a live 48-hour collision test on pages 52-65 of The Open House where they clash publicly over Callum's chair pivot and Julian refuses Rafael's plea to referee from Row Six. Forging Clause Four overnight (zero founder appeals, 5-minute two-take actor tie-breaker), Nadia and Devon win 6-0 unanimous ratification on Fri Mar 17, retiring trg_open_house_peer_director_trial_window, planting trg_shared_floor_co_directing_compact, transferring Julian's plain steel director's office key permanently onto Claire's PATEL / BROOKS hook, and later proving Clause Four live on Apr 1 by uncovering an emergent half-open latch on page 58 while Julian stays upstairs. When Diane Kessler's 32-theatre Lockout Pledge spooks two Midtown brokers and dips St. Mark to 89.6% below Clause Four, Julian and Martha expose the raw ledger beside the lockout in Nadia Osei's NYT column, surging to 93.4% with Claire's 39-second audit verified by Helen Brennan's anonymous stopwatches (42s across 16 shows). On Fri Mar 24, after Julian declines the podium and all five leads testify directly, Helen Brennan votes 9-3 vacating the Provisional Split Notice and certifying all five equally eligible in Leading categories (retiring trg_broadway_five_lead_tony_eligibility_gate) at two steep real costs: genuine 5-way Lead ballot splitting with zero Ensemble Shield, plus Diane Kessler immediately suspending St. Mark from the League's Shared Commercial Voter-Screening Pool. Off the press fire, St. Mark roars to 96.4% on Sun Mar 26 (UK BST active), beating Alistair Finch's 96.1% wager and Cortlandt's 96.2%; Finch tears Diane's blank Lockout Pledge in half strictly for Broadway Clean-Glass profit, signs Equity US ink at Cortlandt after Nadia and Halvorsen kill his three-week delay rider, and brings 14 signed Cortlandt affidavits across Shubert Alley. Counter-striking hard, Diane Kessler files an April 10 FMCS Multi-Employer Impasse freeze petition across 29 houses while Victor Chen buys exclusive 29-house Tony Voter Digital Screening rights, prompting trg_shubert_alley_clean_glass_showdown as Week Five hits 96.8%, NYC/Chicago/London unite for independent voter screenings, and Julian honors Grove Street parity discovering new creative flow forty-eight hours before April 10."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 283,
      "timestamp": "2028-03-25T02:15:00Z",
      "scene_title": "Grove Street After Midtown",
      "player_input": "Nine hours later on Friday night, March 24, at ten-fifteen PM EDT inside Simone's quiet fourth-floor Grove Street walk-up after Friday's sold-out evening curtain roared straight off Nadia Osei and Owen Pritchard's five o'clock dispatches, I set both powered-off phones cleanly beside Beat Sixty-Four's brass key in the stoneware dish under one low amber lamp while rain clears across West Village roofs. Stepping toward the shuttered window where Simone leans easy in a deep slate silk blouse over dark trousers, I drop every trace of Midtown's battleground under our Offstage Parity Rule and tell her straight what today actually left inside me: \"Both phones dark beside Beat Sixty-Four's key, zero Broadway League notices past that latch tonight, and ninety-three-point-four already feels like a year ago. Take the plainest truth I felt sitting in Helen Brennan's back row today before I touch you, Simone: listening to all five of you win nine to three without me speaking one line for you felt better than any opening-night rave I ever chased. And for the first time since I handed Claire that steel office key, my head is already humming with something new to write from scratch instead of clutching an old chair. Now tell me what is actually sitting behind your eyes tonight, and then let Midtown wait until Sunday.\"",
      "clean_script": "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT\n\n10:15 PM EDT / 2:15 AM GMT (Sat Mar 25). Rain clears to silver stars over West Village brick. One amber lamp warms Beat 64's brass key and two dark phones in the stoneware dish. Simone turns from the window in a soft slate silk blouse.\n\nJULIAN\nBoth phones dark beside Beat Sixty-Four's key, zero Broadway League notices past that latch tonight, and ninety-three-point-four already feels like a year ago. Take the plainest truth I felt sitting in Helen Brennan's back row today before I touch you, Simone: listening to all five of you win nine to three without me speaking one line for you felt better than any opening-night rave I ever chased. And for the first time since I handed Claire that steel office key, my head is already humming with something new to write from scratch instead of clutching an old chair. Now tell me what is actually sitting behind your eyes tonight, and then let Midtown wait until Sunday.\n\nSimone exhales one quiet, wry laugh, crossing warm oak boards to rest both palms gently against his linen shirt over his ribs.\n\nSIMONE\nSomething new to write from scratch? Look what happens the week you stop gripping an office key, Julian Kaczmarek. And since our rule forbids brave theatre masks inside this door: I am thrilled we won nine to three, AND part of me is genuinely rattled knowing five of us might split Tony ballots down to zero while Diane Kessler slams eight hundred voter screens shut. There. Said it out loud, zero armor. Now stop talking about committees and come here.\n\nHer mouth rises softly to meet his in an unhurried, warm kiss as Julian's hands settle steady along her waist, drawing her close against the quiet lamp glow.\n\nSIMONE\nStay right here with me, Julian. Let me feel your mouth warm along my neck and your breath quiet against my skin while the whole city sleeps.\n\nHis lips trace slowly along her jaw to the warm pulse below her ear and across her collarbone as her fingertips slide gently into his hair, low breath steadying between them in the amber hush.\n\nSIMONE\nRight there. Zero committees, zero stopwatches, just us until morning wakes up.\n\nShe takes his hand without hurry, leading him softly past the amber reading lamp into the dark bedroom as the wooden door eases silently shut behind them.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 284,
      "timestamp": "2028-03-26T15:30:00Z",
      "scene_title": "Sunday Grosses and the Shubert Crack",
      "player_input": "One day and thirteen hours and fifteen minutes later past the fade-to-black on bright Sunday morning, March 26, 2028 at eleven-thirty AM EDT, four-thirty PM London BST right after Britain's clocks sprang forward overnight, I stand around St. Mark's sunlit walnut mezzanine table beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Martha Rosen, Greg Okafor, and Priya Subramanian facing Tessa Byrne, Gareth Price, and Sir Malcolm Aldridge live from Royal Court. Barely thirty seconds after Martha stamps Preview Week Three audited at ninety-six-point-four percent with zero discounts off Friday's nine-to-three press wave, smashing Alistair Finch's ninety-six-point-one wager and edging Cortlandt Theatre's ninety-six-point-two across the alley, the mezzanine door swings calmly open without a knock and Alistair Finch walks straight to the walnut table, lifts Diane Kessler's blank thirty-two-theatre Commercial Streaming Lockout Pledge high in daylight, tears it cleanly down the center crease, and drops both halves beside Martha's sheet. Meeting Finch's unreformed Mayfair gaze squarely without cheering or trusting him an inch past arithmetic, I answer him flat across the torn cream paper: \"Ninety-six-point-four percent audited clean with zero flash codes, Sir Malcolm and Tessa, and thank you for the theatrical flair, Alistair. Nobody in this room mistakes tearing Diane Kessler's Lockout Pledge in half for sudden Mayfair charity: you walked across Shubert Alley today because nine-to-three plus ninety-six-point-four just proved Broadway buys honest Clean-Glass theatre, and you want Clive Henshaw filming Hargrave on West Forty-Fifth Street under perpetual Equity US residuals before Diane locks your ceiling. Put Peter Halvorsen, Nadia Patel, and Clive in Cortlandt's stalls Tuesday at two PM sharp: zero side exemptions, full Equity US Clean-Glass ink, and zero touching Nadia's April tenth handover.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING\n\nFADE IN.\n\n11:30 AM EDT / 4:30 PM BST (UK clocks sprang forward overnight). Bright Sunday sun crosses walnut. Martha stamps St. Mark's 96.4% Week Three sheet beside Cortlandt's 96.2% trade line before Julian, all five leads, Daniel, Claire, Greg, and Priya, with Tessa, Gareth, and Sir Malcolm live from London.\n\nMARTHA\nNinety-six-point-four percent audited Week Three capacity with ZERO discounts! Off Friday's nine-to-three ruling and Nadia Osei's boycott story, ordinary New Yorkers packed every row, beating Alistair's ninety-six-point-one wager AND edging Cortlandt's ninety-six-point-two!\n\nSIR MALCOLM (ON SCREEN)\nFour-thirty PM British Summer Time from Sloane Square: Year Two Schedule B sits rock-solid on our side too, Martha. Extraordinary Broadway rebound!\n\nThe mezzanine door swings open without a knock. ALISTAIR FINCH strolls smoothly to the walnut table, lifts Diane Kessler's unsigned 32-Theatre Lockout Pledge in crisp sunlight, tears it cleanly down the middle crease, and drops both halves beside Martha's 96.4% ledger.\n\nALISTAIR\nA Mayfair gentleman honors a wager on the exact decimal, Julian: ninety-six-point-four beats ninety-six-point-one, five equal leads survived Helen Brennan nine to three, and Diane Kessler's heavy-handed boycott just handed you the hottest house on Broadway. Consider her thirty-two-theatre wall officially broken! Now let us talk adult commerce: I am flying Clive Henshaw in to film Hargrave live at the Cortlandt in late April under your Clean-Glass perpetual residual terms. Tuesday two PM in my stalls!\n\nHANNAH\nBloody hell, Alistair actually tore Diane's ink in half strictly so he can beat Hudson Stream to West Forty-Fifth Street!\n\nPRIYA\nHold the champagne, everybody: tearing up Diane Kessler's lockout pledge just guaranteed the Broadway League strikes back ten times harder before April tenth!\n\nJULIAN\nNinety-six-point-four percent audited clean with zero flash codes, Sir Malcolm and Tessa, and thank you for the theatrical flair, Alistair. Nobody in this room mistakes tearing Diane Kessler's Lockout Pledge in half for sudden Mayfair charity: you walked across Shubert Alley today because nine-to-three plus ninety-six-point-four just proved Broadway buys honest Clean-Glass theatre, and you want Clive Henshaw filming Hargrave on West Forty-Fifth Street under perpetual Equity US residuals before Diane locks your ceiling. Put Peter Halvorsen, Nadia Patel, and Clive in Cortlandt's stalls Tuesday at two PM sharp: zero side exemptions, full Equity US Clean-Glass ink, and zero touching Nadia's April tenth handover.\n\nALISTAIR\nTuesday at two sharp, Julian and Miss Subramanian. Bring Equity US's sharpest pen, Mr. Okafor; Diane Kessler is about to lose her mind."
    },
    {
      "beat_id": 285,
      "timestamp": "2028-03-28T18:00:00Z",
      "scene_title": "Mayfair Breaks the Lock",
      "player_input": "Two days and two hours and thirty minutes later on Tuesday afternoon, March 28, at two o'clock EDT inside the crimson velvet stalls of Alistair Finch's Cortlandt Theatre on West Forty-Fifth Street, I sit calmly beside Greg Okafor, Priya Subramanian, and newly landed broadcast director Clive Henshaw holding Ewan MacAllister's machined brass pins opposite Alistair Finch, Peter Halvorsen, and Nadia Patel. Watching Alistair scan Greg's full Equity US Clean-Glass perpetual residual rider cleanly and nod strictly on European profit arithmetic before sliding one classic Mayfair hook across the velvet armrest, offering to sign today IF Nadia Patel delays launching The Open House by three weeks until May first to supervise Hargrave's camera focus, I listen as Nadia shuts Finch down flat on her own authority and Halvorsen backs her without blinking. Refusing to trade one hour of Nadia's April tenth launch for Mayfair's signature, I answer Alistair straight across the stalls: \"You heard Nadia Patel and Peter Halvorsen, Alistair: April tenth stands in ink, and nobody in this building gets to bargain away another director's launch calendar as a closing sweetener. Clive Henshaw brought Ewan MacAllister's brass focus-lock pins straight across the Atlantic to hold one unmoving wide lens clean under sixteen decibels, and Peter already ran October twenty-eighth beside him without blinking. Sign Greg Okafor's full Equity US Clean-Glass rider right here strictly because West Forty-Fifth Street wants real perpetual cinema cash before Diane Kessler answers your torn pledge, or walk away and let Hudson Stream price your ceiling.\"",
      "clean_script": "INT. CORTLANDT THEATRE, WEST 45TH STREET - STALLS - AFTERNOON\n\n2:00 PM EDT / 7:00 PM BST. Crimson velvet and gilt brass frame Hargrave's proscenium. Clive Henshaw sets Ewan's two gleaming brass focus pins atop Greg Okafor's Equity US Clean-Glass contract before Alistair Finch, Peter Halvorsen, Nadia Patel, Priya, and Julian.\n\nCLIVE\nCortlandt's rear balcony clocked fifteen-point-six decibels on my meter this morning, Alistair, and Ewan's Scottish brass pins lock my single wide thirty-five-millimeter frame dead still! Exact London Clean-Glass hardware, zero close-ups!\n\nALISTAIR\nSplendid, Clive, and Miss Subramanian's Equity US perpetual residual pool matches our lucrative October twenty-eighth European math cleanly. One modest practical condition before I sign, however: Miss Patel delays launching The Open House three weeks until May first so she oversees Hargrave's late-April camera focus. Fair commercial courtesy, surely?\n\nNADIA PATEL\nNot one day past April tenth, Mr. Finch! My Hargrave Associate contract closes clean on April tenth, Devon Brooks and six St. Mark artists ratified our calendar six to zero, and Peter and Clive can focus brass pins without borrowing my spring!\n\nHALVORSEN\nShe is dead right, Alistair. Stop trying to clip her wings on the way out the door; Clive and I can handle two brass pins without stealing Nadia's opening week.\n\nJULIAN\nYou heard Nadia Patel and Peter Halvorsen, Alistair: April tenth stands in ink, and nobody in this building gets to bargain away another director's launch calendar as a closing sweetener. Clive Henshaw brought Ewan MacAllister's brass focus-lock pins straight across the Atlantic to hold one unmoving wide lens clean under sixteen decibels, and Peter already ran October twenty-eighth beside him without blinking. Sign Greg Okafor's full Equity US Clean-Glass rider right here strictly because West Forty-Fifth Street wants real perpetual cinema cash before Diane Kessler answers your torn pledge, or walk away and let Hudson Stream price your ceiling.\n\nAlistair studies Nadia's cool chin for two amused beats, then uncorks his gold pen and signs Greg's Equity US Clean-Glass rider with one crisp stroke.\n\nALISTAIR\nReally, Miss Patel, you are positively terrifying at twenty-six. Signed, Mr. Okafor: full Equity US Clean-Glass perpetual residuals on West Forty-Fifth Street! Now brace yourselves, everybody; Diane Kessler just called an emergency Broadway League board vote at five o'clock!"
    },
    {
      "beat_id": 286,
      "timestamp": "2028-04-01T15:30:00Z",
      "scene_title": "Table Read Without a Founder",
      "player_input": "Three days and twenty-one hours and thirty minutes later on Saturday morning, April 1, at eleven-thirty AM EDT upstairs in St. Mark's mezzanine lounge, staying wholly off the mainstage floor below while Devon Brooks and Nadia Patel run the complete sixty-five-page Act One read of The Open House under their ratified Shared-Floor Co-Directing Compact, I review Equity US's federal labor brief beside Greg Okafor and Priya Subramanian as Naomi Delgado cheers six-to-zero briefly over speaker before her Chicago matinee. When the stairwell doors burst open at twelve-thirty lunch break and Devon, Nadia, Daniel, Claire, Simone, Imogen, Rafael, Hannah, and Callum troop upstairs electric with news that they hit a real live deadlock on page fifty-eight between a slammed exit and a silent close, executed their five-minute two-take actor rule without glancing once toward the stairs, and uncovered a haunting half-open latch neither director had pictured alone, I feel genuine, unforced pride right as Greg Okafor's phone buzzes sharp with an urgent Broadway League filing demanding a Tuesday three PM mezzanine summit. Saluting the room's sovereign craft first before meeting Greg's grim look, I answer both generations cleanly: \"A half-open latch on page fifty-eight solved in five minutes without one glance upstairs, Daniel, Devon, and Nadia: that right there is the sound of a theatre that outlived its founder completely. Give Chicago my love before curtain, Naomi, and keep that steel office key hanging proud on PATEL slash BROOKS, Claire. Now read the red fax that just hit Greg's screen without blinking, Priya: Diane Kessler did not sit quiet after Alistair signed Clean-Glass ink Tuesday. Put Diane Kessler, Victor Chen, Alistair, Martha, and London on speaker right around this walnut table Tuesday at three PM sharp so we see the League's whole weapon in daylight.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MIDDAY\n\n11:30 AM EDT / 4:30 PM BST / 10:30 AM CDT. Upstairs over walnut, Julian, Greg Okafor, and Priya review Equity US briefs as Naomi Delgado laughs warm on Chicago speaker before her matinee. Minutes past noon, the stairwell doors swing wide: Nadia Patel, Devon Brooks, Daniel, Claire, and all five leads climb upstairs buzzing.\n\nNAOMI (V.O.)\nSix to zero unanimous AND Julian actually sitting upstairs doing paperwork while two brand-new directors run Beat One's spike tape?! Lakeview salutes you, everybody; my half-hour call just flashed!\n\nThe Chicago line clicks off. Daniel grins wide, waving a fresh pencil note on page 58 beside Claire's open minutes.\n\nDANIEL\nWait till you hear what happened downstairs at twelve-oh-eight, Julian! Devon wanted Callum slamming the back door on page fifty-eight; Nadia wanted dead silence! Neither blinked, nobody even looked toward the stairs!\n\nDEVON\nClause Four fired live! Five minutes, zero founder rescue: we ran BOTH takes back-to-back and let all five leads call it!\n\nNADIA PATEL\nAnd between my silence and Devon's slam, Imogen and Callum found a THIRD thing neither of us planned: leaving the door latch half-clicked so a cold draft swings it open two inches after Callum walks out! Chills straight up the aisle!\n\nGreg Okafor's phone chimes sharply twice. His warm smile drops instantly into grave union alertness as he turns the glowing PDF toward Priya and Julian.\n\nGREG\nHold the lunch break one second, everybody. Diane Kessler's emergency League board just struck back HARD: formal Federal Mediation and Conciliation Service petition docketed for MONDAY APRIL TENTH at ten AM seeking a federal standstill freezing BOTH St. Mark AND Cortlandt Clean-Glass captures! Plus Diane and Victor Chen requested a formal Tuesday three PM mezzanine notice right here!\n\nJULIAN\nA half-open latch on page fifty-eight solved in five minutes without one glance upstairs, Daniel, Devon, and Nadia: that right there is the sound of a theatre that outlived its founder completely. Give Chicago my love before curtain, Naomi, and keep that steel office key hanging proud on PATEL slash BROOKS, Claire. Now read the red fax that just hit Greg's screen without blinking, Priya: Diane Kessler did not sit quiet after Alistair signed Clean-Glass ink Tuesday. Put Diane Kessler, Victor Chen, Alistair, Martha, and London on speaker right around this walnut table Tuesday at three PM sharp so we see the League's whole weapon in daylight.\n\nPRIYA\nAn April tenth Federal Mediation ambush landing on the exact morning Nadia Patel opens The Open House? Diane Kessler reads calendars very carefully indeed."
    },
    {
      "beat_id": 287,
      "timestamp": "2028-04-04T19:00:00Z",
      "scene_title": "The League's Counter-Strike",
      "player_input": "Three days and three hours and thirty minutes later on Tuesday afternoon, April 4, at three o'clock EDT around St. Mark's walnut mezzanine table, I sit beside Martha Rosen, Greg Okafor, Priya Subramanian, Alistair Finch, Daniel, Simone, and Imogen Adeyemi with Tessa Byrne and Gareth Price live at eight PM BST from London as Diane Kessler and Victor Chen deliver the twenty-nine-house Broadway League's two-pronged counter-strike. First, Diane lays down a formal Federal Mediation and Conciliation Service summons docketed for Monday, April tenth at ten AM sharp seeking a multi-employer standstill freezing BOTH St. Mark's and Cortlandt Theatre's standalone Clean-Glass captures until autumn; second, Victor Chen slides across a countersigned Hudson Stream Global contract buying exclusive North American Tony Voter Digital Screening rights across all twenty-nine locked League theatres, shutting eight hundred out-of-town voters off from West Forty-Fourth Street right before nominations close. Watching Alistair's jaw go razor-cold as his own Hargrave capture gets caught inside Diane's federal freeze, I keep my voice dead steady and plant our Shubert Alley Clean-Glass Showdown straight into both unions' books: \"Credit where due, Diane and Victor: you did not blink after Alistair tore up your lockout, and buying twenty-nine houses' digital voter screens to starve out eight hundred Tony voters while petitioning FMCS for an April tenth freeze is pure brass-knuckle Broadway warfare. Hear our answer verbatim for Equity US and Equity UK minutes, Greg and Gareth: plant our Shubert Alley Clean-Glass Showdown right now targeting Monday April tenth at ten AM sharp. Neither St. Mark nor Cortlandt signs a flat buyout, neither yields Nadia Patel's April tenth rehearsal launch, and Alistair's fourteen Cortlandt actors stand right beside our five leads in federal mediation with Greg's Sherman Act boycott dossier open in daylight. As for your eight hundred locked-out Tony voters, Victor, wait until Saturday afternoon when Martha unveils how three cities put honest glass in front of every voter without paying Hudson Stream a nickel.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - AFTERNOON\n\n3:00 PM EDT / 8:00 PM BST. Rain beads West 44th Street glass. Diane Kessler slides a Federal Mediation summons across walnut beside Victor Chen's blue Hudson Stream contract before Julian, Martha, Greg, Priya, Alistair Finch, Daniel, Simone, and Imogen, with Tessa and Gareth on London video.\n\nDIANE\nYou tore up my pledge in broad daylight, Alistair, so hear federal labor law straight: twenty-nine Broadway League houses just petitioned the Federal Mediation and Conciliation Service for a binding MONDAY APRIL TENTH ten AM hearing invoking Multi-Employer Bargaining Impasse! Until autumn's master contract settles, the League demands a federal standstill freezing EVERY standalone Clean-Glass capture, BOTH St. Mark AND your Cortlandt Theatre!\n\nVICTOR\nAnd while federal mediators weigh your standstill, Martha, Hudson Stream Global just closed exclusive North American Tony Voter Digital Screening distribution across all twenty-nine locked League theatres! Eight hundred out-of-town Tony voters get zero subsidized stream of St. Mark unless you rejoin League terms before nominations lock!\n\nALISTAIR\nFreezing my Cortlandt capture by federal petition AND handing Hudson Stream an awards-screening monopoly?! Really, Diane, you just guaranteed I walk into FMCS Monday standing shoulder to shoulder with Equity US!\n\nMARTHA\nWait one second, Victor! You think Hudson Stream owns the only screens in America?! We have four hundred live invited seats on Forty-Fourth Street, Naomi Delgado holds Chicago's Music Box, and Tessa holds Royal Court in London!\n\nTESSA (ON SCREEN)\nEight PM in London, Martha: Royal Court will host every UK and European Tony voter free on Ewan's brass-pinned fixed glass!\n\nJULIAN\nCredit where due, Diane and Victor: you did not blink after Alistair tore up your lockout, and buying twenty-nine houses' digital voter screens to starve out eight hundred Tony voters while petitioning FMCS for an April tenth freeze is pure brass-knuckle Broadway warfare. Hear our answer verbatim for Equity US and Equity UK minutes, Greg and Gareth: plant our Shubert Alley Clean-Glass Showdown right now targeting Monday April tenth at ten AM sharp. Neither St. Mark nor Cortlandt signs a flat buyout, neither yields Nadia Patel's April tenth rehearsal launch, and Alistair's fourteen Cortlandt actors stand right beside our five leads in federal mediation with Greg's Sherman Act boycott dossier open in daylight. As for your eight hundred locked-out Tony voters, Victor, wait until Saturday afternoon when Martha unveils how three cities put honest glass in front of every voter without paying Hudson Stream a nickel.\n\nDIANE\nTen AM sharp Monday April tenth at Federal Mediation, Greg and Alistair. Let us see whether three independent cities outlast twenty-nine Broadway landlords."
    },
    {
      "beat_id": 288,
      "timestamp": "2028-04-08T21:15:00Z",
      "scene_title": "Season 5 Act II Cliffhanger: Forty-Eight Hours to April Tenth",
      "player_input": "Four days and two hours and fifteen minutes later on Saturday late afternoon, April 8, 2028 at five-fifteen PM EDT, ten-fifteen PM London BST, forty-eight hours before Monday April tenth's triple collision, I stand empty-handed on Ewan MacAllister's Sitka spruce right over Beat One's worn white spike tape beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Martha Rosen, Greg Okafor, and Priya Subramanian while Nadia Patel and Devon Brooks stand beside Claire's callboard where my plain steel director's office key hangs permanently on PATEL slash BROOKS. Moments after Martha stamps Week Five at ninety-six-point-eight percent paid capacity and confirms our three-city independent Tony voter screening blitz linking four hundred live West Forty-Fourth Street seats with Naomi Delgado at Chicago's Music Box and Tessa Byrne at Royal Court London, the steel stage door opens wide as Alistair Finch, Peter Halvorsen, and Clive Henshaw cross Shubert Alley carrying fourteen signed Equity US Clean-Glass affidavits from Cortlandt Theatre's cast to stand beside our five leads at Monday ten AM Federal Mediation. Resting one warm hand lightly over Beat Sixty-Four's brass Grove Street key in my coat pocket with zero office steel left on my ring, I face every single person on Scottish spruce launching straight into Season Five's final act: \"Forty-eight hours to Monday April tenth, ninety-six-point-eight percent on five equal Leading names, and zero tricks left anywhere in this building. Tomorrow night Nadia Patel finishes Hargrave spotless so Monday morning she and Devon Brooks take that steel key off Claire's hook and launch Act One of The Open House completely free of me. At ten AM that exact morning, Greg Okafor, Priya Subramanian, Alistair Finch, fourteen Cortlandt actors, and our five leads walk into Federal Mediation carrying Greg's Sherman Act boycott dossier while New York, Chicago, and London open honest brass-pinned glass straight to eight hundred Tony voters. Let Diane Kessler and Victor Chen bring twenty-nine locked houses Monday morning; West Forty-Fourth Street is wide open.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - LATE AFTERNOON\n\n5:15 PM EDT / 10:15 PM BST. Forty-eight hours to April 10. Warm afternoon light crosses Ewan's spruce, Beat 1's worn white spike tape, Callum's felt chair, the flush 86-second ramp, and twin 15.8 dB brass pins. Julian's surrendered steel office key hangs on Claire's callboard hook stamped PATEL / BROOKS beside Nadia Patel and Devon Brooks.\n\nMARTHA\nWeek Five audited clean at NINETY-SIX-POINT-EIGHT percent on five equal Leading names! And our counter to Victor Chen's twenty-nine-house blackout is live: four hundred invited Broadway voter seats right here, Naomi Delgado hosting Midwest voters at Chicago's Music Box, and Tessa Byrne hosting European voters at Royal Court off Clive's brass-pinned fixed glass!\n\nThe steel stage door opens wide: ALISTAIR FINCH, PETER HALVORSEN, and CLIVE HENSHAW step cleanly onto Scottish spruce laying a thick bound stack beside Greg Okafor and Priya Subramanian.\n\nALISTAIR\nFourteen signed Equity US Clean-Glass affidavits from every single Cortlandt Theatre performer, Mr. Okafor! Monday at ten AM Mayfair walks into Federal Mediation squarely beside West Forty-Fourth Street to shatter Diane Kessler's standstill!\n\nNADIA PATEL\nMy final Hargrave curtain drops tomorrow night at five, Peter. Monday at nine AM Devon and I lift that steel key off Claire's hook and launch Act One of The Open House on time!\n\nDEVON\nZero founder rescue, sixty-five yellow pages ready, and a half-open latch waiting on page fifty-eight!\n\nPRIYA\nSherman Act boycott docket sealed beside nineteen sworn Broadway actor affidavits, Greg. Forty-eight hours to Monday ten AM.\n\nJULIAN\nForty-eight hours to Monday April tenth, ninety-six-point-eight percent on five equal Leading names, and zero tricks left anywhere in this building. Tomorrow night Nadia Patel finishes Hargrave spotless so Monday morning she and Devon Brooks take that steel key off Claire's hook and launch Act One of The Open House completely free of me. At ten AM that exact morning, Greg Okafor, Priya Subramanian, Alistair Finch, fourteen Cortlandt actors, and our five leads walk into Federal Mediation carrying Greg's Sherman Act boycott dossier while New York, Chicago, and London open honest brass-pinned glass straight to eight hundred Tony voters. Let Diane Kessler and Victor Chen bring twenty-nine locked houses Monday morning; West Forty-Fourth Street is wide open.\n\nSimone slips her warm fingers briefly against Julian's empty palm beside Beat 1's worn white spike tape, dark eyes bright.\n\nSIMONE\nNinety-six-point-eight, two co-directors holding your old key, nineteen actors heading into Federal Mediation, and three cities lighting up honest glass. Forty-eight hours, Julian. Let us finish this.\n\nFADE OUT."
    }
  ]
}
```

---

## 3. Season 5 (THE FINAL SEASON!) Act III Launchpad Brief (Chunk 21: Beats 289-304: *Monday April Tenth: Federal Mediation, The Open House & Three Cities of Glass*)

### Season 5 Act II Settled Ledger (Beats 273-288: Closed & Irreversible)
1. **Shared-Floor Co-Directing Forged Through Fire & Ratified 6-0 (Beats 273-274, 277, 286):** Refusing to ratify untested Brooklyn coffee chemistry, Hannah Doyle and Daniel imposed a 48-hour live collision test on pages 52-65 of *The Open House* (Beat 273). Twelve minutes into Wed Mar 15's run (Beat 274), Devon Brooks overrode Callum's chair pivot and Nadia Patel halted the floor; when Rafael begged Julian in Row Six to mediate, Julian refused flatly, pointing to his plain steel director's office key on Claire's ledger. Forging **Clause Four** overnight (Devon owns vocal velocity/overlap; Nadia owns physical geometry, chair pivots, and earned silences; ZERO appeals to Julian; any 5-minute stalemate runs BOTH takes back-to-back for the five leads to choose), they proved it live on Fri Mar 17 (Beat 277), winning **6-0 unanimous ratification**, **retiring `trg_open_house_peer_director_trial_window` to `expired`**, **planting `trg_shared_floor_co_directing_compact`**, and permanently clipping Julian's plain steel office key onto Claire's callboard brass tag stamped **`PATEL / BROOKS`**. On Sat Apr 1 (Beat 286), with Julian strictly upstairs on labor briefs, Devon and Nadia deadlocked live on page 58, executed Clause Four cleanly without glancing toward the stairs, and the cast invented an emergent third choice: a **half-clicked door latch** swinging open two inches in a draft!
2. **Fri Mar 24 Tony Eligibility Committee Victory & Real Broadway Price (Beats 275, 278, 280-282):** After Diane Kessler's 32-theatre Lockout Pledge spooked two Midtown group brokers into dropping Week Two midweek pacing to **`89.6%`** (`0.4%` below Clause Four, Beat 275), Julian and Martha refused discounts/buyouts and handed Nadia Osei St. Mark's raw `89.6%` ledger beside the Lockout Pledge for Friday's NYT front page, igniting a surge to **`93.4%`** (Sun Mar 19, Beat 278, averting Clause Four cleanly) alongside Claire's 39-second live stopwatch audit verified by Helen Brennan's anonymous auditors (42-second spread across all 16 shows closing the 21-day gate Wed Mar 22, Beat 280). At Fri Mar 24's Midtown hearing (Beats 281-282), Julian declined the podium while all five leads testified directly; Helen Brennan voted **9-3 VACATING the March 13 Provisional Split Notice** and certifying **all five actors equally eligible in Leading categories**, **retiring `trg_broadway_five_lead_tony_eligibility_gate` cleanly to `expired`** at two steep, honest Broadway costs: (a) ZERO Special Ensemble Shield (real 5-way Lead Tony ballot splitting!), and (b) Broadway League counsel Diane Kessler immediately suspending St. Mark from the **Shared Commercial Tony Voter-Screening Pool** ahead of April 10!
3. **Alistair Finch Breaks the 32-Theatre Lockout & The League's April 10 Federal Counter-Strike (Beats 279, 284-285, 287-288):** After mocking Victor Chen's private "British Heritage" carve-out in Shubert Alley on Tue Mar 21 (Beat 279), Alistair Finch walked into St. Mark's mezzanine on Sun Mar 26 (UK BST spring-forward verified: 11:30 AM EDT / 4:30 PM BST, Beat 284) after St. Mark roared to **`96.4%`** (beating Finch's `96.1%` wager AND edging Cortlandt's `96.2%`) and calmly **tore Diane Kessler's blank Lockout Pledge in half** purely to film *Hargrave* under profitable Clean-Glass residuals on West 45th Street! On Tue Mar 28 at Cortlandt Theatre (Beat 285), Clive Henshaw verified `15.6 dB` with Ewan's brass pins, Nadia Patel and Peter Halvorsen shut down Finch's sneaky three-week delay rider cold, and Finch signed full **Equity US Clean-Glass** ink. Diane Kessler and Victor Chen immediately countered hard (Beats 286-287): filing a **29-house FMCS Federal Mediation & Multi-Employer Impasse petition docketed for Monday, April 10, 2028 at 10:00 AM EDT** seeking a federal standstill freezing BOTH St. Mark AND Cortlandt captures, while Hudson Stream bought **exclusive 29-house North American Tony Voter Digital Screening rights** locking out 800 voters, prompting **`trg_shubert_alley_clean_glass_showdown`**!
4. **Earned Grove Street Parity & Post-Succession Flow (Beats 276, 283):** Two unarmored consensual adult intimate sequences under `trg_offstage_parity_vow` (50% non-graphic soft-erotic / 50% crisp HBO fade-to-black) honoring Beat 64's Grove Street brass key as Julian discovers genuine lightness and a brand-new creative impulse to write from scratch now that his steel office key is permanently surrendered.
5. **Beat 288 Season 5 Act II Cliffhanger (`2028-04-08T21:15:00Z`, Sat Apr 8, 5:15 PM EDT / 10:15 PM BST - 48 Hours to April 10!):** Week Five hits **`96.8%`**; Alistair Finch, Peter Halvorsen, and Clive Henshaw walk across Shubert Alley with **14 signed Cortlandt Equity affidavits** joining St. Mark's 5 leads (19 Broadway actors!) for Monday 10 AM FMCS mediation; Martha launches the **three-city independent Tony voter screening blitz** (400 live NYC seats + Naomi Delgado at Chicago's Music Box + Tessa Byrne at Royal Court London on Ewan's brass-pinned fixed glass); and Nadia Patel closes *Hargrave* tomorrow night to lift the steel key off `PATEL / BROOKS` Monday at 9:00 AM!

### Active Triggers Entering Season 5 Act III (7 Active: 3 Core Anchors + 2 Season 5 Hooks + 2 Season 5 Act II Clocks)
1. **`trg_offstage_parity_vow`** (`active`, Core Anchor #1): Julian & Simone anchored cleanly on Grove Street (Beat 64 brass key warm in Julian's coat; steel office key gone for good).
2. **`trg_transatlantic_coop_guild_charter`** (`active`, Core Anchor #2): Year Two thriving at `96.8%` with Schedule B spotless across NYC, Chicago, and London.
3. **`trg_five_seat_repertory_equal_cast_pact`** (`active`, Core Anchor #3): All five certified Leading actors facing real 5-way Tony ballot math while fighting Victor Chen's 800-voter blackout.
4. **`trg_broadway_clean_glass_homecoming_pact`** (`active`, Season 5 Hook #1): Two-house Shubert Alley coalition (St. Mark + Cortlandt) entering Monday April 10 FMCS Federal Mediation against 29 locked Broadway League theatres.
5. **`trg_coop_founder_succession_crucible`** (`active`, Season 5 Hook #2): Entering its final test in Act III as Nadia Patel and Devon Brooks launch full rehearsals of Daniel's *The Open House* starting April 10 while Julian discovers his own next chapter.
6. **`trg_shared_floor_co_directing_compact`** (`active`, Season 5 Act II Clock #1 - planted Beat 277): Governs Nadia Patel & Devon Brooks's permanent April 10 launch of *The Open House* (Clause Four 5-minute two-take actor deadlock rule, zero founder override, `PATEL / BROOKS` key tag).
7. **`trg_shubert_alley_clean_glass_showdown`** (`active`, Season 5 Act II Clock #2 - planted Beat 287): Governs Monday April 10 10:00 AM FMCS Federal Mediation against Diane Kessler's 29-house standstill + the NYC/Chicago/London independent Tony voter screening blitz against Victor Chen's Hudson Stream monopoly!
