# Subagent Rollout Handoff Pack — Chunk 22

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `305` → Beat `320` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2028-04-30T21:15:00Z` (Sunday, Apr 30, 2028 — 09:15 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_22_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `23`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 304)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 305,
  "current_clock_iso": "2028-04-30T21:15:00Z",
  "current_day_label": "Sunday, Apr 30, 2028 — 09:15 PM UTC",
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
      "intensity_driver": "twenty_eight_pages_aloud_unarmored_grove_street_intimacy",
      "collision_warnings": [
        "npc_simone: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "pc_julian: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible"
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_martha: collides with trg_broadway_clean_glass_homecoming_pact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_tessa: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_daniel: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_gareth: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible",
        "npc_greg: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible"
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_imogen: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_simone: collides with trg_offstage_parity_vow, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_rafael: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_hannah: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_callum: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_claire: collides with trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_open_house_tech_and_premiere_crucible",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_coop_founder_succession_crucible",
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_priya: collides with trg_broadway_clean_glass_master_ratification_window",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_alistair: collides with trg_broadway_clean_glass_master_ratification_window"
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_nadia_patel: collides with trg_shared_floor_co_directing_compact, trg_open_house_tech_and_premiere_crucible",
        "npc_claire: collides with trg_five_seat_repertory_equal_cast_pact, trg_shared_floor_co_directing_compact, trg_open_house_tech_and_premiere_crucible",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible"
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
      "intensity_driver": "april_10_day_one_launch_steel_key_in_co_directors_hands",
      "collision_warnings": [
        "npc_nadia_patel: collides with trg_coop_founder_succession_crucible, trg_open_house_tech_and_premiere_crucible",
        "npc_devon_brooks: collides with trg_open_house_tech_and_premiere_crucible",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "npc_claire: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_open_house_tech_and_premiere_crucible",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible",
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_clean_glass_master_ratification_window, trg_open_house_tech_and_premiere_crucible"
      ]
    },
    {
      "trigger_id": "trg_broadway_clean_glass_master_ratification_window",
      "name": "The May 2028 Broadway Clean-Glass Master Contract Ratification Window",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_martha",
        "npc_greg",
        "npc_priya",
        "npc_alistair",
        "npc_diane_kessler",
        "npc_victor_chen",
        "npc_evelyn_cho",
        "npc_clive",
        "npc_ewan",
        "npc_simone",
        "npc_imogen",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_daniel"
      ],
      "alert": "TIMER_TICKING (0.0h / 672.0h)",
      "condition": "Governs the federal FMCS May 2028 32-house Broadway Master Contract ratification vote (currently 10 Clean-Glass/independent houses vs. Diane Kessler's 22 locked League houses): requires BOTH St. Mark (Apr 22) and Cortlandt (Apr 25) to pass Commissioner Morales's <= 16.0 dB fixed brass-pinned hardware audit, verify Evelyn Cho's recoupment-indexed perpetual residual accounting, and maintain >= 92.0% paid capacity to win a 17-of-32 Broadway majority; failing any compliance bar lets Diane Kessler and Victor Chen lock Hudson Stream's 36-month sunset buyout into Broadway's 5-year master agreement.",
      "exceptions": [
        "Certified municipal force majeure power or venue closure verified by Equity US and FMCS"
      ],
      "hard_invariants": [
        "Forbids trading perpetual US residuals for a 36-month sunset or bypassing the 16.0 dB fixed-lens brass pin seal to settle May's 32-house vote"
      ],
      "intensity_driver": "fmcs_order_10_vs_22_broadway_houses_poised_for_apr_22_apr_25_and_may_master_vote",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_open_house_tech_and_premiere_crucible",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_open_house_tech_and_premiere_crucible",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_open_house_tech_and_premiere_crucible",
        "npc_priya: collides with trg_broadway_clean_glass_homecoming_pact",
        "npc_alistair: collides with trg_broadway_clean_glass_homecoming_pact",
        "npc_ewan: collides with trg_open_house_tech_and_premiere_crucible",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_open_house_tech_and_premiere_crucible",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_open_house_tech_and_premiere_crucible",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_open_house_tech_and_premiere_crucible",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_open_house_tech_and_premiere_crucible",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_open_house_tech_and_premiere_crucible",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_open_house_tech_and_premiere_crucible"
      ]
    },
    {
      "trigger_id": "trg_open_house_tech_and_premiere_crucible",
      "name": "The Open House Split-Deck Tech-Week & May 2028 World Premiere Crucible",
      "status": "active",
      "targets": [
        "npc_nadia_patel",
        "npc_devon_brooks",
        "npc_daniel",
        "npc_claire",
        "npc_ewan",
        "npc_simone",
        "npc_imogen",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_martha",
        "npc_greg",
        "pc_julian"
      ],
      "alert": "TIMER_TICKING (0.0h / 504.0h)",
      "condition": "Governs Nadia Patel & Devon Brooks's Split-Deck Half-Day Tech Protocol on Daniel's complete 118-page The Open House utilizing Ewan MacAllister's 22-minute brass-spline Sitka spruce channel through April 28 First Tech and May 2028 World Premiere Curtain: mandates zero Equity rest-hour breaches across the five double-duty Homecoming leads, full Clause Four 5-minute two-take actor deadlock autonomy, and absolute zero founder floor intervention from Julian Kaczmarek.",
      "exceptions": [
        "Formal physical stage safety hold invoked by Production Stage Manager Claire"
      ],
      "hard_invariants": [
        "Forbids Julian Kaczmarek from stepping back onto the directing floor or delaying The Open House past May to shield Homecoming"
      ],
      "intensity_driver": "apr_28_first_full_tech_passed_via_clause_four_zero_founder_override",
      "collision_warnings": [
        "npc_nadia_patel: collides with trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact",
        "npc_devon_brooks: collides with trg_shared_floor_co_directing_compact",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window",
        "npc_claire: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact",
        "npc_ewan: collides with trg_broadway_clean_glass_master_ratification_window",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_broadway_clean_glass_master_ratification_window",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window",
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_shared_floor_co_directing_compact, trg_broadway_clean_glass_master_ratification_window"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_st_mark_stage",
        "emotional": "radiant_dual_triumph_poise -> incandescent_series_finale_threshold_poise",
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
        "emotional": "unguarded_weary_tender_curiosity -> deeply_restored_intimate_peace",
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
        "emotional": "profound_unarmored_artistic_peace -> quiet_historic_broadway_vindication",
        "knowledge_gained": "Delivered complete 118-page Act One and Act Two draft of The Open House on April 10 launch morning",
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
        "alert_level": "victor_revoked_2_4m_from_evelyn_cho_and_diane_docketed_may_32_house_master_vote",
        "external_stance": "diane_29_house_wall_cracked_7_independent_houses_joined_st_mark_cortlandt_10_vs_22",
        "resources": "week_eight_97_6pct_and_768_of_800_tony_voters_reached_ahead_of_may_2_nominations",
        "cohesion": "21_day_forensic_42_second_parity_binder_sealed_for_march_24_hearing"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "sharp_turnaround_panic_friction -> thrilled_unsentimental_co_director_respect",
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
        "knowledge_gained": "Received Tony Administration hospitality-rule verification notice triggered by an anonymous League tip",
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
        "location": "loc_chicago_music_box",
        "age": 32,
        "role": "st_mark_equity_standby",
        "emotional": "crisp_chicago_readiness -> fierce_midwest_voter_triumph",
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
        "emotional": "cool_calculating_mayfair_attention -> razor_transatlantic_commercial_counterstrike",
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
        "emotional": "stubborn_glasgow_endurance -> sharp_double_duty_burnout_flare",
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
        "emotional": "focused_co_director_relief -> sovereign_peer_floor_command",
        "knowledge_gained": "Received Alistair Finch's formal triple-salary West End Director offer contingent on clearing Saturday's zero-residual US camera load-in",
        "social_relational": "formally_applied_to_open_house_peer_director_pool_while_honoring_hargrave_notice",
        "age": 26
      }
    },
    "loc_st_mark_stage": {
      "entity_type": "loc_rehearsal_stage",
      "state": {
        "physical_condition": "15_7db_doubled_wool_baffles_twin_brass_pins_and_22min_brass_spline_channel_certified",
        "atmosphere": "electric_spring_2028_broadway_homecoming_load_in"
      }
    },
    "npc_diane_kessler": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_st_mark_mezzanine",
        "age": 56,
        "role": "broadway_league_labor_counsel",
        "emotional": "chilled_litigator_control -> ruthless_22_house_supermajority_counterpivot"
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
        "emotional": "crisp_protective_co_director_command -> humbled_co_directing_balance"
      }
    },
    "obj_st_mark_office_key": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "actively_held_by_co_directors_nadia_patel_and_devon_brooks",
        "spatial_location": "lifted_off_patel_brooks_callboard_hook_for_day_one",
        "physical_condition": "plain_steel_key_on_shared_brass_tag"
      }
    },
    "npc_raymond_morales": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 58,
        "role": "fmcs_senior_federal_mediator",
        "location": "loc_fmcs_federal_plaza",
        "emotional": "flinty_unsentimental_federal_command -> cold_exasperated_antitrust_rebuke"
      }
    },
    "npc_evelyn_cho": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 52,
        "role": "independent_broadway_theatre_owner",
        "location": "loc_fmcs_federal_plaza",
        "emotional": "pale_unbending_siege_shock -> fiercely_vindicated_commercial_triumph",
        "knowledge_gained": "Hudson Stream formally revoked $2.4M in autumn advances from Astor and Mansfield at 5 PM Apr 25"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Week Eight hit 97.6% and 768 of 800 Tony voters verified clean",
        "39 hours remain until May 2 Tony Nominations morning",
        "Julian now has 34 handwritten pages waiting at Grove Street",
        "10 Broadway houses chase 7 flips in May"
      ],
      "falsely_believes": [
        "Tuesday morning's 5-way ballot risk might leave at most one or two of them nominated"
      ],
      "hides": [
        "Fierce, luminous love knowing every sacrifice across 18 months built a room that lasts forever"
      ],
      "must_not_know": [
        "What Helen Brennan's sealed Tony envelopes actually contain Tuesday morning or which 7 League houses break in May"
      ],
      "nested_tom": [
        "Simone believes Julian is genuinely excited for May rather than mourning the director's chair"
      ]
    },
    "npc_daniel": {
      "knows": [
        "All five leads held Act Two's silence straight through a West 44th Street fire siren",
        "Clive's unmoving wide lens passed at 15.7 dB with zero zoom"
      ],
      "falsely_believes": [
        "Once Cortlandt clears Tuesday night, May's League vote will roll cleanly in their favor"
      ],
      "hides": [
        "Deep, unsentimental gratitude toward Julian, Simone, and Clive for honoring his silence across two continents"
      ],
      "must_not_know": [
        "That his 118-page Open House Act Two lighting cue will trigger a blistering live Clause Four deadlock during Apr 28 first tech"
      ],
      "nested_tom": [
        "Daniel believes Julian looks completely at peace watching from behind the rail without an office key"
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
        "Evelyn Cho's CPA cleared St. Mark's unsubsidized books",
        "Ewan believes a flush brass spline lets two Act Two panels flip in 22 minutes",
        "Julian refused to step onto Nadia and Devon's floor"
      ],
      "falsely_believes": [
        "Once Evelyn breaks Diane's wall at 4 PM, the entire Broadway League will fold automatically"
      ],
      "hides": [
        "Embarrassment realizing she nearly panicked Julian into breaking his succession compact in front of Evelyn Cho"
      ],
      "must_not_know": [
        "That Diane Kessler will counter-maneuver Morales into imposing a binding May 32-house ratification vote"
      ],
      "nested_tom": [
        "Martha believes Evelyn respected Julian twice as much for shutting her down cleanly"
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
        "148 Midwest Tony voters filled Chicago's Music Box cleanly",
        "112 UK/European voters cleared Royal Court London",
        "392 NYC voters attend St. Mark tonight",
        "Victor Chen triggered a Tony hospitality query"
      ],
      "falsely_believes": [
        "Clearing Helen Brennan's hospitality query alone finishes Victor Chen's leverage"
      ],
      "hides": [
        "Fierce Chicago pride hearing a Minneapolis voter drove four hours to avoid Hudson Stream"
      ],
      "must_not_know": [
        "That Evelyn Cho is quietly bringing her CPA to St. Mark tomorrow at 11:15 AM to consider breaking Diane's 29-house wall"
      ],
      "nested_tom": [
        "Naomi believes Helen Brennan will despise Victor using compliance paperwork as a weapon"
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
        "Nordic and Mayfair just replaced Victor Chen's $2.4M advances for Evelyn Cho's 7 houses",
        "Two more of Diane's 22 landlords already requested the bridge term sheet"
      ],
      "falsely_believes": [
        "Diane Kessler has zero remaining legal or commercial cards left to play in May"
      ],
      "hides": [
        "Pure, wicked Mayfair satisfaction beating Hudson Stream on Broadway's own balance sheet"
      ],
      "must_not_know": [
        "How ruthlessly Diane Kessler will still fight to hold 16 of 22 commercial houses in May's ratification vote"
      ],
      "nested_tom": [
        "Alistair believes Evelyn Cho is about to become Broadway's most influential swing broker"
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
        "Nadia enforced an immediate 15-minute break and capped Act Two sprints",
        "Devon owned getting greedy on take six",
        "Ewan protected Rafael's 86-second ramp cleanly"
      ],
      "falsely_believes": [
        "His evening back fatigue is the biggest threat to The Open House's May premiere"
      ],
      "hides": [
        "Lingering irritation softened immediately by Nadia's crisp intervention"
      ],
      "must_not_know": [
        "That Martha is about to threaten delaying The Open House to late June tomorrow over union rest hours"
      ],
      "nested_tom": [
        "Callum believes Julian staying behind the glass proved their company truly belongs to its artists"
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
        "St. Mark passed 15.7 dB federal certification cleanly",
        "All five independent cinema cities (NYC, Chicago, London, LA, SF) test green on uncompressed fiber"
      ],
      "falsely_believes": [
        "Cortlandt's Tuesday Apr 25 capture will close the commercial drama smoothly"
      ],
      "hides": [
        "Fierce craft pride planting Clean-Glass permanently onto Broadway"
      ],
      "must_not_know": [
        "That Victor Chen will formally execute his $2.4M advance cancellation against Evelyn Cho on Tuesday Apr 25 right before Cortlandt bows"
      ],
      "nested_tom": [
        "Clive believes Copenhagen's Nordic board will back Evelyn Cho if Hudson Stream actually pulls the trigger"
      ]
    },
    "npc_priya": {
      "knows": [
        "trg_shubert_alley_clean_glass_showdown retired cleanly",
        "Equity US recoupment-indexed perpetual residuals stand cleared for both April captures",
        "May needs 7 more Broadway houses to reach 17 of 32"
      ],
      "falsely_believes": [
        "Morales's injunction against voter obstruction will also deter Victor Chen from hitting Evelyn Cho financially"
      ],
      "hides": [
        "Quiet exhilaration watching London's Clean-Glass template survive American federal mediation"
      ],
      "must_not_know": [
        "That Hudson Stream's finance desk is already drafting Evelyn Cho's $2.4M advance cancellation notice"
      ],
      "nested_tom": [
        "Priya believes Ewan MacAllister's brass pins hitting under 16.0 dB next week will be decisive for wavering League owners"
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
        "Five leads sit 2.5 hours from Equity's weekly maximum cap",
        "Martha tried pushing The Open House into late June",
        "Julian backed giving them until Friday 3:30 PM to build a clean Split-Deck tech plan"
      ],
      "falsely_believes": [
        "Solving the Split-Deck tech calendar before Friday solves the hardest test ahead of May previews"
      ],
      "hides": [
        "Fierce determination refusing to let The Open House slip out of May's spotlight"
      ],
      "must_not_know": [
        "That Act Two's half-clicked door lighting cue is still going to force a live Clause Four deadlock during Apr 28 first tech"
      ],
      "nested_tom": [
        "Nadia believes Devon and Claire can cut 6 redundant cue hours cleanly using Ewan's 22-minute brass spline"
      ]
    },
    "npc_diane_kessler": {
      "knows": [
        "Evelyn Cho peeled 7 of her 29 houses off the standstill petition",
        "Morales caught her Mar 25 email tying voter screening suspension to Victor Chen",
        "Helen Brennan cleared St. Mark's 3-city screenings"
      ],
      "falsely_believes": [
        "Threatening Evelyn Cho's Hudson Stream advances will frighten the remaining 22 League houses into holding solid through May"
      ],
      "hides": [
        "Furious sting realizing Evelyn Cho went straight to St. Mark's mezzanine behind her back this morning"
      ],
      "must_not_know": [
        "That Clive Henshaw and Nordic Art-House can step in later if Victor actually revokes Evelyn's $2.4M advance"
      ],
      "nested_tom": [
        "Diane believes Victor Chen will pull Evelyn's commercial streaming advances within days to make an example of Astor and Mansfield"
      ]
    },
    "npc_victor_chen": {
      "knows": [
        "Both St. Mark (15.7 dB) and Cortlandt (15.6 dB) passed federal hardware audits",
        "Evelyn Cho refused to fold in the lobby",
        "Clive Henshaw brought Copenhagen's Nordic Art-House into Broadway Friday"
      ],
      "falsely_believes": [
        "European art-house cinema cannot raise $2.4M in Manhattan advance capital inside seventy-two hours"
      ],
      "hides": [
        "Unexpected irritation hearing Alistair Finch jump straight onto Evelyn Cho's side with Copenhagen backing"
      ],
      "must_not_know": [
        "That Nordic Art-House plus Mayfair commercial cinema pre-sales will actually close Evelyn's $2.4M bridge by Friday 4:30 PM"
      ],
      "nested_tom": [
        "Victor believes Diane's 22 locked houses will hold steady as long as Astor and Mansfield stay cash-squeezed"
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
        "First Full Tech of all 118 pages locked cleanly inside Equity rest hours",
        "Clause Four solved Cue 84 in four minutes flat",
        "Julian waited outside closed lobby doors until invited in post-tech"
      ],
      "falsely_believes": [
        "The hardest technical hurdle before May's World Premiere is already conquered"
      ],
      "hides": [
        "Genuine warm respect realizing Julian truly meant every word about surrendering the chair"
      ],
      "must_not_know": [
        "What Tony Nominations morning on May 2 will do to the ensemble's emotional focus heading into May previews"
      ],
      "nested_tom": [
        "Devon believes Nadia and he now trust Clause Four completely under live fire"
      ]
    },
    "npc_raymond_morales": {
      "knows": [
        "Standstill denied, Apr 22 and Apr 25 cleared under federal hardware observation",
        "32-house Broadway Master Contract vote set for May (10 vs 22)",
        "Independent LA/SF voter screenings legally protected"
      ],
      "falsely_believes": [
        "Both sides will now keep the commercial fight strictly inside hardware audits and box-office numbers"
      ],
      "hides": [
        "Dry Bronx admiration watching a 26-year-old's union precedent and a Mayfair producer crack a 29-house wall"
      ],
      "must_not_know": [
        "That Victor Chen is quietly preparing to pull $2.4M in Hudson Stream autumn advances from Evelyn Cho's theatres"
      ],
      "nested_tom": [
        "Morales believes Diane Kessler still holds a real mathematical path to win May if either April capture slips"
      ]
    },
    "npc_evelyn_cho": {
      "knows": [
        "Her $2.4M Nordic/Mayfair Clean-Glass Cinema Bridge is signed in black ink",
        "Three of Diane's 22 landlords booked private breakfasts with her and Alistair before Thursday"
      ],
      "falsely_believes": [
        "Flipping those first three landlords will automatically tip the next four smoothly"
      ],
      "hides": [
        "Quiet exhilaration becoming the commercial pivot of Broadway's biggest labor contract in fifty years"
      ],
      "must_not_know": [
        "What last-ditch commercial counter-offer Diane Kessler and Victor Chen will drop on the floor during May's 32-house Assembly"
      ],
      "nested_tom": [
        "Evelyn believes Alistair Finch is having the best spring of his entire career"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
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
    },
    {
      "chunk_index": 21,
      "beat_range": "289-304",
      "time_span": "2028-04-10T12:55:00Z -> 2028-04-30T21:15:00Z (20d 8h 20m across 16 sequential beats)",
      "summary": "Across Season 5 Act III (Apr 10 - Apr 30, 2028), Nadia Patel closed Hargrave cleanly and lifted Julian's plain steel director's office key off Claire's PATEL / BROOKS hook beside Devon Brooks as Daniel delivered the complete 118-page script of The Open House, with Julian honoring his surrendered floor 100% across every collision while quietly writing his own first 34 raw penciled pages at Grove Street beside Simone (reading four unedited lines aloud under Offstage Parity). Downtown at 26 Federal Plaza before sharp FMCS Commissioner Raymond Morales (58), Diane Kessler's 29-house Multi-Employer standstill and Victor Chen's 4K 800-voter home portal collided against St. Mark (96.8% -> 97.6%), Cortlandt's 14 sworn Equity actors, Helen Brennan's zero-hospitality clearance of NYC/Chicago/London voter screenings, and independent 2-house League owner Evelyn Cho (52, Astor & Mansfield Theatres), who audited St. Mark's unsubsidized Schedule B books and peeled 7 of Diane's 29 houses loose onto Equity US's recoupment-indexed perpetual residual ramp (cracking Broadway 10 vs. 22). On Apr 13 Morales denied the standstill, protected LA/SF independent voter screenings (reaching 768 of 800 Tony voters), retired trg_shubert_alley_clean_glass_showdown to expired, and planted trg_broadway_clean_glass_master_ratification_window gating May's 32-house Master Contract vote on federal <= 16.0 dB audits. Both St. Mark (Apr 22 at 15.7 dB through a West 44th siren) and Cortlandt (Apr 25 at 15.6 dB) passed spotless under Ewan's twin brass pins and Clive's unmoving wide frame. When Victor Chen retaliated by revoking $2.4M in Hudson Stream advances from Evelyn Cho's houses as Diane docketed May's vote, Nordic Art-House and Alistair's European cinema partners replaced all $2.4M on Clean-Glass terms, while Nadia and Devon beat Martha's June delay via their Split-Deck Half-Day Tech Protocol (planting trg_open_house_tech_and_premiere_crucible) and solved Cue 84 via Clause Four on Apr 28, leaving May 2 Tony Nominations (39 hours out), May's 32-house vote (10 chasing 17), and The Open House World Premiere poised for the Grand Series Finale."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 299,
      "timestamp": "2028-04-19T02:25:00Z",
      "scene_title": "Twenty-Eight Pages by Lamplight",
      "player_input": "Two days and four hours and forty minutes later on Tuesday night, April 18, at ten-twenty-five PM EDT inside Simone's fourth-floor Grove Street walk-up after Tuesday's ninety-seven-point-two-percent evening curtain and a quiet dinner downstairs, I switch both our phones completely dark beside Beat Sixty-Four's lone brass key in the stoneware dish under one low amber lamp where my plain yellow legal pads now sit stacked twenty-eight penciled pages thick. When Simone leans back against the oak counter admitting honestly how bone-tired her calves and voice feel juggling Nadia and Devon's Act Two against eight Homecoming shows, and then asks softly under our Offstage Parity Rule to hear just four raw, unedited lines from page twenty-eight aloud before we leave the kitchen, I feel my pulse jump harder than it did at Federal Plaza, pick up the top yellow sheet without polishing a single syllable, and answer her completely unarmored: \"Both phones dark beside Beat Sixty-Four's key, zero Hudson Stream or Equity hour sheets crossing this latch tonight. You never have to play iron lead actress inside your own kitchen, Simone; eight shows a week on top of Act Two would drop anybody to their knees. And here are four raw lines straight off page twenty-eight, zero rewrite, zero director voice: 'Nobody locks a door because they hate the hallway. They lock it because they forgot how to sit at an empty table without counting who left first. Pull the chair out anyway. Let the cold air stay.' There it is, unedited and shaking slightly in my hand; now set the yellow pad down and come close to me.\"",
      "clean_script": "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT\n\n10:25 PM EDT / 3:25 AM BST (Wed Apr 19). Spring breeze stirs sheer curtains above quiet brick. One amber lamp warms Beat 64's brass key in the dish, two dark phones, and a twenty-eight-page stack of penciled yellow pads. Simone rests by the oak counter in cream silk.\n\nSIMONE\nTake my honest Offstage Parity line first, Julian: my calves ache straight to the bone from eight Homecoming shows on top of Act Two, and yesterday I wondered if my voice would survive Saturday. Now pay me back straight: twenty-eight penciled pages by my lamp, and you still have not read four lines aloud. Read off the top sheet unedited.\n\nJulian lifts the top yellow sheet, fingers unsteady in warm light.\n\nJULIAN\nBoth phones dark beside Beat Sixty-Four's key, zero Hudson Stream or Equity hour sheets crossing this latch tonight. You never have to play iron lead actress inside your own kitchen, Simone; eight shows a week on top of Act Two would drop anybody to their knees. And here are four raw lines straight off page twenty-eight, zero rewrite, zero director voice: 'Nobody locks a door because they hate the hallway. They lock it because they forgot how to sit at an empty table without counting who left first. Pull the chair out anyway. Let the cold air stay.' There it is, unedited and shaking slightly in my hand; now set the yellow pad down and come close to me.\n\nSimone stands still two quiet beats, gently laying his yellow sheet safe beside the lamp.\n\nSIMONE\nGod, Julian... 'Pull the chair out anyway. Let the cold air stay.' Not one director trick inside those lines, just a man who stopped counting exits. Keep writing every dawn you want. Right now let me hold you until both our shoulders drop.\n\nShe steps into his arms, lips parting warm beneath his deep, unhurried kiss as his palms glide down smooth cream silk along her waist and aching lower back.\n\nSIMONE\nStay slow right here. Let me feel your mouth warm along my neck and your hands steady over my spine.\n\nHis lips trace from the corner of her mouth along her heated jaw to the pulse below her ear and smooth collarbone as her fingers ease open his linen shirt over warm skin.\n\nSIMONE\nRight there. Zero stopwatches, just your warmth holding me straight through to morning. Come inside with me now.\n\nWarm palms ease the silk strap off her shoulder as she kisses him deep beside the bedroom arch and clicks the lamp dark.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 300,
      "timestamp": "2028-04-21T19:30:00Z",
      "scene_title": "Two Clocks on Scottish Spruce",
      "player_input": "Two days and seventeen hours and five minutes later past the fade-to-black on Friday afternoon, April 21, at three-thirty PM EDT on St. Mark's work-lit Sitka spruce, twenty-eight hours before Broadway's first Clean-Glass live capture, I stand quietly beside Martha Rosen, Greg Okafor, and Priya Subramanian as Commissioner Morales's federal observer certifies Ewan MacAllister's doubled wool baffles and Clive Henshaw's brass-pinned wide thirty-five-millimeter lens at fifteen-point-seven decibels, three-tenths cleanly beneath Morales's sixteen-point-zero federal ceiling with Clive's red tally LED black-taped dead. Moments later Nadia Patel, Devon Brooks, Daniel, and Claire step onto Beat One's worn white spike tape laying down their audited Split-Deck Half-Day Tech Protocol: splitting lighting and sound focus into actor-free morning blocks while running Ewan's twenty-two-minute flush brass-spline deck change strictly inside three-hour afternoon windows so all five double-duty leads keep five full hours of Equity rest margin AND hold May's World Premiere of The Open House on schedule without a single founder note from me. Watching Martha exhale sharp surprise before tearing up her June delay memo, I lock their May premiere crucible straight into Equity US ink without stepping a millimeter onto their floor: \"Fifteen-point-seven decibels stamped in federal ink, Ewan and Clive, three-tenths under Morales's ceiling with both brass pins locked dead still; tomorrow night at seven-thirty Broadway sees what honest glass looks like across five cities. And listen to what Nadia Patel, Devon Brooks, Daniel, and Claire just put on Martha's desk without a single suggestion from me: five full hours of union rest cushion preserved while holding May's World Premiere solid. Stamp our Open House Tech-Week and World Premiere Crucible active on Equity US minutes right now, Greg: zero founder floor override, zero cutting Homecoming's eight weekly curtains, full Clause Four co-director command straight through Friday April twenty-eighth's first full tech run and May's opening curtain. Go rest your voices tonight, all five of you; tomorrow night makes Broadway history.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - AFTERNOON\n\nFADE IN.\n\n3:30 PM EDT / 8:30 PM BST. Twenty-eight hours to Apr 22 capture. At the rear mezzanine rail, Ewan's doubled wool baffles encase Clive's brass-pinned 35mm lens as Priya checks the Equity decibel meter beside FMCS's federal observer. Below on spruce stand Nadia Patel, Devon Brooks, Daniel, Claire, Martha, Greg, Julian, and all five leads.\n\nPRIYA\nThree-thirty-two PM certified jointly with Commissioner Morales's federal acoustic observer: FIFTEEN-POINT-SEVEN decibels across empty stalls, three-tenths cleanly under sixteen-point-zero! Twin machined brass pins sealed tight, zero motorized pan-head, red tally LED black-taped dark!\n\nEWAN\nScottish wool beat London concrete in November and just beat a hundred-year-old Manhattan balcony in April! Cortlandt gets my final dowel check Monday afternoon, Clive!\n\nNadia Patel steps calmly onto Beat 1's worn white spike tape beside Devon Brooks and Claire, sliding a crisp color-coded union schedule straight onto Martha's clipboard.\n\nNADIA PATEL\nBefore you mention late June again, Martha, read our Split-Deck Half-Day Tech Protocol verified by Greg's scheduling steward ten minutes ago! Claire and Ewan run dry lighting, sound, and twenty-two-minute spline cues strictly actor-free from nine to noon; our five leads work strictly inside three-hour focused afternoon blocks!\n\nDEVON\nThat buys back FIVE FULL HOURS under Equity's weekly maximum cap without trimming one second of Homecoming's eight performances! First full tech hits Friday April twenty-eighth at three PM, locking May previews and World Premiere dead on schedule!\n\nGREG\nEquity US scheduling steward signed off at three-twenty-five PM, Martha: zero rest-hour breaches, zero actor overtime penalties, zero founder notes anywhere on the sheet!\n\nMartha scans Claire's grid twice, then rips her folded June-delay memo neatly down the center with a sharp, unsentimental grin.\n\nMARTHA\nFive full hours of union cushion AND May premiere stays alive right inside Tony season?! Damn it, Patel and Brooks, you two just earned every nickel on that callboard key!\n\nJULIAN\nFifteen-point-seven decibels stamped in federal ink, Ewan and Clive, three-tenths under Morales's ceiling with both brass pins locked dead still; tomorrow night at seven-thirty Broadway sees what honest glass looks like across five cities. And listen to what Nadia Patel, Devon Brooks, Daniel, and Claire just put on Martha's desk without a single suggestion from me: five full hours of union rest cushion preserved while holding May's World Premiere solid. Stamp our Open House Tech-Week and World Premiere Crucible active on Equity US minutes right now, Greg: zero founder floor override, zero cutting Homecoming's eight weekly curtains, full Clause Four co-director command straight through Friday April twenty-eighth's first full tech run and May's opening curtain. Go rest your voices tonight, all five of you; tomorrow night makes Broadway history.\n\nSIMONE\nFifteen-point-seven decibels, five hours of real rest, and May premiere locked. See you behind the rail tomorrow night, Julian."
    },
    {
      "beat_id": 301,
      "timestamp": "2028-04-23T01:56:00Z",
      "scene_title": "Clean-Glass on West Forty-Fourth",
      "player_input": "Thirty hours and twenty-six minutes later on Saturday night, April 22, at nine-fifty-six PM EDT at the darkened rear mezzanine rail of a sold-out St. Mark Repertory, standing motionless beside Daniel, Greg Okafor, Priya Subramanian, Clive Henshaw, Ewan MacAllister, Evelyn Cho, and Commissioner Morales's federal observer while our week hits ninety-seven-point-four percent paid capacity, I watch Broadway's first brass-pinned Clean-Glass live capture hold fifteen-point-seven decibels spotless inside Clive's single unmoving thirty-five-millimeter wide frame across five hundred seats and five independent cinema cities. Right inside Act Two's closing ten-second stillness, as Rafael glides dead level across Ewan's flush spruce ramp and Hannah and Imogen glide Callum's felt-padded chair silently onto Beat One's worn white spike tape, a fire siren wails sharp down West Forty-Fourth Street past the brick alley doors, and all five leads hold their exact breath straight through real Manhattan street noise until blackout detonates across New York, Chicago's Music Box, London's Royal Court, Silver Lake, and San Francisco. Watching Daniel cap his red veto pen calmly and Morales's federal observer stamp St. Mark's Audit One PASSED spotless, I keep my voice low beside the blackened baffle box: \"Ten unbroken seconds straight through a Forty-Fourth Street siren inside one unmoving wide lens at fifteen-point-seven decibels, Daniel: Broadway did not blink once. Thank you for keeping your red pen honest straight to blackout, and thank you for capping it on live Manhattan truth. Stamp Audit One PASSED under Commissioner Morales's federal seal, Greg and Priya: zero pan, zero zoom, zero buyouts, ninety-seven-point-four percent paid capacity, and five cities standing on their feet in real time. See you across Shubert Alley at Cortlandt Theatre Tuesday night, Alistair and Evelyn; one house cleared in glass, one more to go before May.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE & REAR MEZZANINE RAIL - NIGHT\n\n9:56 PM EDT / 2:56 AM BST (Sun Apr 23) / 8:56 PM CDT. Inside Clive's unmoving brass-pinned 35mm wide frame, Amber Nine narrows over Ewan's Sitka spruce. Rafael glides level across the flush ramp; Hannah and Imogen glide Callum's felt chair silently. An FDNY siren wails past West 44th Street right inside Act Two's final ten-second stillness. None of the five leads flinches before blackout erupts across 500 seats.\n\nCLIVE\nNine-fifty-six PM! Fifteen-point-seven decibels unbroken across two hours thirty-six minutes! Zero zoom, zero pan, both brass pins sealed spotless, and all five cities held green through blackout: Chicago Music Box, London Royal Court, Silver Lake, and San Francisco!\n\nDaniel stares two quiet beats at Clive's unmoving wide monitor as five linked actors take one flat bow, then slowly clicks the cap onto his red veto pen.\n\nDANIEL\nA fire truck screamed past West Forty-Fourth Street right on count six, and Simone and Imogen breathed straight through it without stealing one blink. Zero veto invoked, Greg. Put Broadway in the archive.\n\nPRIYA\nCommissioner Morales's federal observer just signed Audit One PASSED in ink at nine-fifty-eight PM! Zero moving glass, fifteen-point-seven decibels, full recoupment-indexed perpetual Equity US residuals certified!\n\nBeside the blackened wool baffle, Evelyn Cho lifts her phone showing glowing box-office confirmations from Los Angeles and San Francisco, genuine exhilaration breaking through her cool polish.\n\nEVELYN CHO\nSeven hundred fifty-eight of eight hundred Tony voters just verified clean, Martha, AND two of Diane Kessler's wavering Manhattan landlords sitting in Row Nine just whispered they want to see my recoupment spreadsheet Monday!\n\nEWAN\nScottish wool felt and two Clydeside brass pins beat Forty-Fourth Street sirens dead cold! Tuesday night we seal Cortlandt Theatre across the alley!\n\nJULIAN\nTen unbroken seconds straight through a Forty-Fourth Street siren inside one unmoving wide lens at fifteen-point-seven decibels, Daniel: Broadway did not blink once. Thank you for keeping your red pen honest straight to blackout, and thank you for capping it on live Manhattan truth. Stamp Audit One PASSED under Commissioner Morales's federal seal, Greg and Priya: zero pan, zero zoom, zero buyouts, ninety-seven-point-four percent paid capacity, and five cities standing on their feet in real time. See you across Shubert Alley at Cortlandt Theatre Tuesday night, Alistair and Evelyn; one house cleared in glass, one more to go before May.\n\nCLAIRE (OVER HEADSET)\nHouse lights full at nine-fifty-nine PM, zero technical faults, zero director notes! Rest up, everybody; Tuesday night belongs to West Forty-Fifth Street!"
    },
    {
      "beat_id": 302,
      "timestamp": "2028-04-26T02:15:00Z",
      "scene_title": "Shubert Alley: Two Houses in Glass",
      "player_input": "Three days and nineteen minutes later on Tuesday night, April 25, at ten-fifteen PM EDT inside the gilt marble lobby of Alistair Finch's Cortlandt Theatre on West Forty-Fifth Street, I stand beside Simone, Martha Rosen, Greg Okafor, Priya Subramanian, Alistair Finch, Peter Halvorsen, Clive Henshaw, Ewan MacAllister, and Evelyn Cho as Nadia Patel and Devon Brooks clap warmly from the aisle purely as invited guests after Hargrave cleared federal Audit Two spotless at fifteen-point-six decibels on Ewan's twin brass pins. Before the ink dries on Commissioner Morales's observer sheet certifying all fourteen Cortlandt actors under perpetual Equity US residuals, Diane Kessler and Victor Chen step cleanly out from the box-office archway delivering their hardest blow of the entire season: Victor served formal revocation of two-point-four million dollars in pre-booked Hudson Stream autumn digital advances against Evelyn Cho's Astor and Mansfield Theatres at five o'clock today, while Diane announces her twenty-two locked League houses just docketed May's Master Contract ratification vote with commercial intimidation aimed straight at every wavering landlord in Midtown. Watching Evelyn Cho's color drain half a shade without flinching an inch, I look straight from Clive Henshaw's freshly arrived Copenhagen cable onto Alistair Finch and answer Diane and Victor dead cold across the marble: \"Both federal audits just cleared spotless, Diane: St. Mark at fifteen-point-seven decibels, Cortlandt at fifteen-point-six, nineteen Broadway actors locked in perpetual Equity US residuals, zero moving glass, and zero compliance excuses left in your red briefcase. And thank you for proving Greg Okafor's Sherman Act brief in broad daylight, Victor: yanking two-point-four million dollars off Astor and Mansfield five hours before Cortlandt cleared audit is pure commercial coercion meant to terrify twenty-two landlords before May. Keep your cancelled advances, Victor; Friday afternoon at four-thirty right after Nadia and Devon finish first tech of The Open House, Clive Henshaw, Alistair Finch, Martha, and Evelyn Cho sit around St. Mark's walnut table with Copenhagen's Nordic Art-House cinema consortium to answer your two-point-four-million choke dollar for dollar without one flat buyout.\"",
      "clean_script": "INT. CORTLANDT THEATRE, WEST 45TH STREET - STALLS & MARBLE LOBBY - NIGHT\n\n10:15 PM EDT / 3:15 AM BST (Wed Apr 26). Warm chandelier light shines over gilt marble after Hargrave's final bows. Commissioner Morales's observer signs Audit Two PASSED beside Clive, Ewan, Halvorsen, Alistair, Greg, Priya, Martha, Evelyn Cho, Simone, Julian, and guests Nadia Patel and Devon Brooks.\n\nHALVORSEN\nAudit Two certified PASSED at fifteen-point-six decibels! Fourteen Cortlandt actors locked in perpetual Equity US residuals, zero motorized mounts, and thank you for sitting in Row Four strictly as a visiting director tonight, Nadia!\n\nNADIA PATEL\nMy pleasure, Peter! Friday three PM Devon and I run first full tech of The Open House on Forty-Fourth Street!\n\nHeavy brass vestibule doors swing smooth. Diane Kessler and Victor Chen step into the lobby glow, Victor sliding a stamped blue cancellation order straight into Evelyn Cho's hand.\n\nVICTOR\nSplendid fifteen-point-six decibels, Alistair. Purely so nobody mistakes federal compliance for commercial shelter, Evelyn: at five PM today Hudson Stream Global formally REVOKED two-point-four million dollars in pre-booked autumn digital advances for your Astor and Mansfield Theatres. Commercial platforms are not obligated to subsidize perpetual-residual experiments!\n\nDIANE\nAnd effective tonight, my twenty-two locked Broadway League houses officially docketed our May thirty-two-house Master Contract Ratification Vote! Ten houses against twenty-two, Julian; let us see how many commercial landlords dare flip seven seats after watching Astor and Mansfield lose two-point-four million before breakfast!\n\nEvelyn's fingers grip the blue cancellation order without trembling, though her color drops half a shade. Alistair Finch glances sharply at Clive Henshaw's glowing phone, cool Mayfair steel flashing.\n\nALISTAIR\nReally, Victor, you just handed Nordic Art-House and Mayfair two of the finest historic playhouses in Midtown out of spite! Clive's Copenhagen cable landed twenty minutes ago: European theatrical cinema loves Broadway plays!\n\nCLIVE\nNordic's board authorized preliminary Broadway Clean-Glass distribution terms tonight, Evelyn! Zero flat buyouts, global theatrical cinema plus recoupment-indexed streaming!\n\nJULIAN\nBoth federal audits just cleared spotless, Diane: St. Mark at fifteen-point-seven decibels, Cortlandt at fifteen-point-six, nineteen Broadway actors locked in perpetual Equity US residuals, zero moving glass, and zero compliance excuses left in your red briefcase. And thank you for proving Greg Okafor's Sherman Act brief in broad daylight, Victor: yanking two-point-four million dollars off Astor and Mansfield five hours before Cortlandt cleared audit is pure commercial coercion meant to terrify twenty-two landlords before May. Keep your cancelled advances, Victor; Friday afternoon at four-thirty right after Nadia and Devon finish first tech of The Open House, Clive Henshaw, Alistair Finch, Martha, and Evelyn Cho sit around St. Mark's walnut table with Copenhagen's Nordic Art-House cinema consortium to answer your two-point-four-million choke dollar for dollar without one flat buyout.\n\nEVELYN CHO\nFour-thirty Friday on Forty-Fourth Street, Clive and Alistair. Tell your twenty-two landlords, Diane: Astor and Mansfield are NOT abstaining in May."
    },
    {
      "beat_id": 303,
      "timestamp": "2028-04-28T19:00:00Z",
      "scene_title": "The Open House: First Tech Without the Founder",
      "player_input": "Two days and sixteen hours and forty-five minutes later on Friday afternoon, April 28, at three o'clock EDT inside St. Mark's lobby vestibule, keeping completely outside the closed crimson auditorium doors while Nadia Patel and Devon Brooks run first full technical rehearsal of Daniel's hundred-eighteen-page The Open House under Split-Deck rest rules, I wait quietly beside Evelyn Cho, Alistair Finch, Clive Henshaw, Greg Okafor, and Priya Subramanian clutching Nordic Art-House's freshly cabled Broadway Clean-Glass commercial term sheet. At four-twenty PM the brass auditorium doors swing wide and Claire calls me inside strictly as an invited peer guest straight to Row Ten, where Nadia, Devon, Daniel, Martha, and all five leads are buzzing off a live Act Two lighting clash on Cue Eighty-Four that triggered Clause Four's five-minute two-take actor rule without a single person glancing toward the lobby, uncovering a razor-sharp cold-draft amber silhouette across Ewan's unlatched spruce wall that locked May previews solid. Standing quietly at Row Ten without offering one single director's note before inviting Evelyn, Alistair, Clive, Martha, and Greg straight upstairs to sign Copenhagen's two-point-four-million-dollar Broadway Clean-Glass Cinema Bridge replacing Victor Chen's revoked advances, I answer both generations cleanly: \"Zero notes from Row Ten, Nadia and Devon; hearing you solved a live Cue Eighty-Four tech collision in four minutes flat without once reaching for a founder tells Daniel everything he ever needed to know about May's World Premiere. Take your Equity rest break cleanly, all five of you; The Open House stands tech-ready completely on your own legs. Now walk upstairs to the walnut table with me, Evelyn, Alistair, Clive, and Martha: Copenhagen's Nordic Art-House consortium and Mayfair theatrical cinema just wired two-point-four million dollars in Clean-Glass commercial distribution commitments for Astor, Mansfield, and your five partner houses, zero flat buyouts, zero thirty-six-month sunsets, full Equity US recoupment-indexed perpetual residuals. Sign that bridge before five o'clock, Evelyn, and watch Victor Chen's monopoly club shatter straight across Diane Kessler's twenty-two remaining houses.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE & LOBBY DOORS - AFTERNOON\n\n3:00 PM EDT / 8:00 PM BST. Inside closed auditorium doors, Ewan's brass-spline deck unlatches cleanly behind Act Two's half-clicked kitchen door. Cue Eighty-Four drops half a second late; Devon snaps for crisp blackout while Nadia calls for cold-draft amber light. Claire clicks Clause Four's five-minute timer cleanly.\n\nCLAIRE (OVER HEADSET)\nThree-forty-two PM! Live Clause Four five-minute deadlock on Cue Eighty-Four! Zero lobby calls! Running Take One blackout and Take Two cold-draft amber silhouette back-to-back right now; five leads decide!\n\nFour minutes later, Simone, Imogen, Rafael, Hannah, and Callum point unanimously at Take Two's amber shaft slicing past the half-clicked door onto bare brick. Daniel lets out one stunned laugh from Row Four.\n\nSIMONE\nTake Two unanimous, five to zero! That amber slice across Ewan's raw brick wall behind Callum's chair just turned Act Two into pure lightning!\n\nAt 4:20 PM Claire unlocks the crimson lobby doors, inviting Julian inside strictly as a peer guest beside Evelyn Cho, Alistair Finch, Clive Henshaw, Greg Okafor, and Priya.\n\nNADIA PATEL\nFirst full tech of all hundred eighteen pages locked clean inside Split-Deck union rest hours, Martha! One real Cue Eighty-Four blowup, solved via Clause Four in four minutes flat!\n\nDEVON\nZero founder rescue, Julian, and fair warning: when you sit in Row Ten for May previews, bring a sweater because Act Two's door draft cuts cold!\n\nCLIVE\nAnd Evelyn, read Copenhagen's executed wire authorization stamped three-fifty PM: Nordic Art-House joined by Alistair's European theatrical partners commits two-point-four million dollars in Clean-Glass commercial cinema advances across Astor, Mansfield, and your five independent Broadway houses! Zero flat buyouts, full Equity US recoupment-indexed perpetual residuals!\n\nEVELYN CHO\nDollar for dollar, zero flat buyouts, AND two more of Diane's twenty-two landlords already texted asking for copies of this exact bridge term sheet before Sunday! Victor Chen just burned his biggest hammer for nothing!\n\nJULIAN\nZero notes from Row Ten, Nadia and Devon; hearing you solved a live Cue Eighty-Four tech collision in four minutes flat without once reaching for a founder tells Daniel everything he ever needed to know about May's World Premiere. Take your Equity rest break cleanly, all five of you; The Open House stands tech-ready completely on your own legs. Now walk upstairs to the walnut table with me, Evelyn, Alistair, Clive, and Martha: Copenhagen's Nordic Art-House consortium and Mayfair theatrical cinema just wired two-point-four million dollars in Clean-Glass commercial distribution commitments for Astor, Mansfield, and your five partner houses, zero flat buyouts, zero thirty-six-month sunsets, full Equity US recoupment-indexed perpetual residuals. Sign that bridge before five o'clock, Evelyn, and watch Victor Chen's monopoly club shatter straight across Diane Kessler's twenty-two remaining houses."
    },
    {
      "beat_id": 304,
      "timestamp": "2028-04-30T21:15:00Z",
      "scene_title": "Season 5 Act III Cliffhanger: Eve of the Final Curtain",
      "player_input": "Two days and two hours and fifteen minutes later on Sunday late afternoon, April 30, 2028 at five-fifteen PM EDT, ten-fifteen London time, four-fifteen in Chicago, I stand empty-handed on Ewan MacAllister's Sitka spruce right over Beat One's worn white spike tape beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Martha Rosen, Greg Okafor, and Priya Subramanian as Nadia Patel and Devon Brooks stand beside Claire's PATEL slash BROOKS hook holding Daniel's locked hundred-eighteen-page tech script while Alistair Finch, Peter Halvorsen, Clive Henshaw, and Evelyn Cho step in from Shubert Alley and Naomi Delgado in Chicago joins Tessa Byrne, Gareth Price, and Sir Malcolm Aldridge live on screen from London. Hearing Martha stamp Week Eight at ninety-seven-point-six percent paid capacity with seven hundred sixty-eight of eight hundred Tony voters verified across five cities, thirty-nine hours ahead of Tuesday May second's eight-thirty AM Tony Nominations broadcast, and listening to Evelyn Cho confirm ten Broadway houses stand locked behind Clean-Glass chasing seven decisive flips out of Diane Kessler's twenty-two remaining landlords before May's thirty-two-house Master Contract vote, I rest one calm hand over Beat Sixty-Four's lone brass Grove Street key in my coat pocket knowing thirty-four handwritten pages of my own wait quietly at home, and answer every city cleanly at the threshold of our final curtain: \"Thirty-nine hours to Tony Nominations morning, ninety-seven-point-six percent on five equal Leading names, both Broadway Clean-Glass captures federally stamped at fifteen-point-seven and fifteen-point-six decibels, and seven hundred sixty-eight Tony voters reached across five cities without paying Hudson Stream a single nickel. Tuesday at eight-thirty AM we face five-way Leading ballot math with our eyes wide open and zero regrets; next week ten Broadway houses walk into May's thirty-two-house Master Contract ballot beside Evelyn Cho and Alistair Finch needing seven more flips to write perpetual Clean-Glass into American theatre law forever; and right here on Ewan's Sitka spruce, Nadia Patel and Devon Brooks take Daniel's hundred-eighteen-page The Open House straight into its May World Premiere without me touching a single cue. Eighteen months since one brass click on this exact white spike tape: let us walk into May together and finish what we started.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - LATE AFTERNOON\n\n5:15 PM EDT / 10:15 PM BST / 4:15 PM CDT. Golden late-April light crosses Ewan's spruce, Beat 1's worn white spike tape, Callum's felt chair, the flush 86-second ramp, and Claire's PATEL / BROOKS hook. Julian stands empty-handed beside Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, Martha, Greg, Priya, Nadia Patel, Devon Brooks, Alistair, Halvorsen, Clive, and Evelyn Cho, with Naomi Delgado, Tessa Byrne, Gareth Price, and Sir Malcolm live on screen.\n\nMARTHA\nWeek Eight audited clean at NINETY-SEVEN-POINT-SIX percent paid capacity, zero discounts, ahead of Cortlandt's ninety-six-point-nine! Seven hundred sixty-eight of eight hundred Tony voters verified across New York, Chicago, London, Los Angeles, and San Francisco! Thirty-nine hours until Tuesday May second eight-thirty AM Tony Nominations morning!\n\nEVELYN CHO\nOur two-point-four-million Nordic and Mayfair Clean-Glass Cinema Bridge signed clean Friday afternoon! Ten Broadway houses stand united against Diane Kessler's twenty-two; seven more commercial houses flipping in May gives perpetual Clean-Glass a seventeen-to-fifteen Broadway Master Contract majority!\n\nALISTAIR\nAnd three of Diane's twenty-two landlords already booked private breakfasts with Evelyn and me before Thursday! May's ballot is going to be delicious!\n\nNAOMI (ON SCREEN)\nFour-sixteen Chicago time: Music Box cleared every last Midwest voter, and my storefront plane ticket to New York for The Open House World Premiere is already booked! Tear May apart, Nadia and Devon!\n\nNADIA PATEL\nHundred-eighteen-page tech script locked, Ewan's twenty-two-minute brass spline ready, and five hours of union rest margin untouched! May previews open clean without a single founder cue!\n\nRAFAEL\nFive equal Leading names hitting one finite Tony ballot in thirty-nine hours! Either we make Broadway history Tuesday morning or we go down standing dead level together!\n\nJULIAN\nThirty-nine hours to Tony Nominations morning, ninety-seven-point-six percent on five equal Leading names, both Broadway Clean-Glass captures federally stamped at fifteen-point-seven and fifteen-point-six decibels, and seven hundred sixty-eight Tony voters reached across five cities without paying Hudson Stream a single nickel. Tuesday at eight-thirty AM we face five-way Leading ballot math with our eyes wide open and zero regrets; next week ten Broadway houses walk into May's thirty-two-house Master Contract ballot beside Evelyn Cho and Alistair Finch needing seven more flips to write perpetual Clean-Glass into American theatre law forever; and right here on Ewan's Sitka spruce, Nadia Patel and Devon Brooks take Daniel's hundred-eighteen-page The Open House straight into its May World Premiere without me touching a single cue. Eighteen months since one brass click on this exact white spike tape: let us walk into May together and finish what we started.\n\nSimone slips her warm fingers cleanly against Julian's empty palm beside Beat 1's worn white spike tape, dark eyes luminous.\n\nSIMONE\nThirty-four handwritten pages waiting by our lamp on Grove Street, thirty-nine hours to Tuesday morning, ten houses chasing seventeen, and two brand-new directors holding your old key. May is here, Julian. Let us take the final curtain.\n\nFADE OUT."
    }
  ]
}
```

---

## 3. Season 5 GRAND SERIES FINALE Launchpad Brief (Chunk 22: Beats 305-320: *May-June 2028: Tony Nominations & Ceremony, The 32-House Broadway Clean-Glass Ratification, The Open House World Premiere & The Final Ghost Light*)

### Season 5 Act III Settled Ledger (Beats 289-304: Closed & Irreversible)
1. **FMCS Federal Mediation Victory With Real Broadway Teeth (Beats 290-291, 294-296):** At 26 Federal Plaza before dry Bronx-born Senior Federal Mediator **Raymond Morales (58)**, Julian, Greg Okafor, Priya Subramanian, Martha Rosen, Alistair Finch, and 19 sworn Equity US actors (5 St. Mark + 14 Cortlandt) defeated Diane Kessler's 29-house Multi-Employer standstill petition. Independent 2-house League owner **Evelyn Cho (52, Astor & Mansfield Theatres)** brought her CPA to audit St. Mark's unsubsidized Schedule B Broadway books (Beat 294), unlocking Equity US's **recoupment-indexed perpetual residual ramp** (baseline residuals from dollar one stepping up to full equal-pool perpetual share upon recoupment, zero buyouts, zero 36-month sunset) and peeling **7 of Diane Kessler's 29 locked houses** off the petition in Room 14B (Beat 295, cracking the 32-house Broadway map to **10 Clean-Glass/independent vs. 22 hardline League houses**). On Thu Apr 13 (Beat 296), Commissioner Morales **DENIED the standstill**, cleared Apr 22 & Apr 25 captures, enjoined Hudson Stream from obstructing independent LA/SF voter screenings, **retired `trg_shubert_alley_clean_glass_showdown` cleanly to `expired`**, and **planted `trg_broadway_clean_glass_master_ratification_window`**: a binding May 32-house Master Contract ratification vote requiring both April captures to clear `<= 16.0 dB` federal hardware compliance, verified recoupment accounting, and `>= 92.0%` box office!
2. **Dual Historic Broadway Clean-Glass Live Captures & The $2.4M Cinema Bridge (Beats 293, 298, 300-303):** Countering Victor Chen's 29-house 4K home Tony voter portal and a swiftly debunked hospitality-rule smear (exonerated by Helen Brennan's signed clearance!), Martha, Naomi Delgado (Chicago Music Box), Tessa Byrne (Royal Court London), Evelyn Cho, and Clive Henshaw expanded independent voter reach across 5 cities (NYC, Chicago, London, Silver Lake LA, San Francisco) to **`768 of 800 Tony voters`**. Ewan MacAllister's doubled Scottish wool baffles and twin machined brass lock pins passed federal audits at **`15.7 dB`** at St. Mark (Sat Apr 22, Beat 301 - five leads holding 10 seconds of silence straight through a wailing West 44th Street fire siren; Daniel capping his red veto pen!) and **`15.6 dB`** at Cortlandt Theatre (Tue Apr 25, Beat 302 - 14 Cortlandt actors locked under perpetual residuals!). When Victor Chen retaliated at 5 PM Apr 25 by formally revoking **$2.4M** in Hudson Stream autumn advances from Evelyn Cho's Astor & Mansfield Theatres right as Diane docketed May's 32-house vote, Clive Henshaw's Copenhagen **Nordic Art-House consortium + Alistair Finch's European theatrical cinema partners** closed a **$2.4M Broadway Clean-Glass Cinema Bridge** on Fri Apr 28 (Beat 303), immediately pulling three more of Diane's 22 wavering landlords into private breakfast meetings!
3. **Nadia Patel & Devon Brooks Passing Real Tech-Week Fire Completely Free of Julian (Beats 289, 294, 297-298, 300, 303):** Lifting Julian's plain steel director's office key off Claire's `PATEL / BROOKS` hook on Mon Apr 10 (Beat 289) as Daniel delivered his complete **118-page script** of *The Open House*, Nadia and Devon survived every crucible without a single founder note: Devon intercepting Daniel's habitual script handoff (Beat 289), Julian refusing Martha's order to cross the stairwell and sending Ewan strictly under Patel/Brooks's command to engineer a **21m40s flush brass-spline deck channel** protecting Rafael's 86-second ramp (Beat 294), Nadia checking Devon's double-duty overdrive with Clause Four's stopwatch when Callum snapped (Beat 297), their **Split-Deck Half-Day Tech Protocol** recovering **5 full hours** of Equity rest margin so Martha tore up her June delay memo (**planting `trg_open_house_tech_and_premiere_crucible`**, Beat 300), and solving a live Cue 84 lighting/door tech deadlock in 4 minutes via Clause Four's two-take actor rule on Fri Apr 28 (Beat 303) before inviting Julian strictly as a peer guest into Row Ten!
4. **Earned Grove Street Parity & Julian's 34 Fresh Handwritten Pages (Beats 292, 299, 304):** Two deeply restorative consensual adult intimate sequences under `trg_offstage_parity_vow` (50% non-graphic soft-erotic / 50% crisp HBO fade-to-black) honoring Beat 64's lone brass Grove Street key as Julian risked raw beginner vulnerability writing from scratch (`4 pages -> 28 pages -> 34 pages` by Apr 30), reading four unedited lines aloud to Simone in Beat 299 without a scrap of old director armor.
5. **Beat 304 Season 5 Act III Cliffhanger (`2028-04-30T21:15:00Z`, Sun Apr 30, 5:15 PM EDT / 10:15 PM BST / 4:15 PM CDT):** St. Mark closes Week Eight at **`97.6%`** (Cortlandt `96.9%`) with **`768 of 800 Tony voters`** reached - **39 hours** before **Tue May 2, 2028 8:30 AM EDT Tony Nominations Morning** (real 5-way Leading ballot splitting!), **May's 32-house Broadway Master Contract Ratification Vote** (`10 vs. 22`, chasing 7 decisive commercial flips for `17 of 32`!), **May's World Premiere Curtain of *The Open House*** under Nadia Patel & Devon Brooks, and Julian's **34 handwritten pages** waiting beside Simone's lamp!

### Active Triggers Entering THE GRAND SERIES FINALE (8 Active: 3 Core Anchors + 2 Season 5 Hooks + 1 Act II Clock + 2 Act III Clocks)
1. **`trg_offstage_parity_vow`** (`active`, Core Anchor #1): Julian & Simone anchored completely unarmored on Grove Street (Beat 64's lone brass key + Julian's 34 fresh handwritten pages).
2. **`trg_transatlantic_coop_guild_charter`** (`active`, Core Anchor #2): Year Two roaring at `97.6%` across NYC, Chicago, London, LA, and SF.
3. **`trg_five_seat_repertory_equal_cast_pact`** (`active`, Core Anchor #3): 39 hours to May 2 Tony Nominations morning facing genuine 5-way Leading ballot splitting!
4. **`trg_broadway_clean_glass_homecoming_pact`** (`active`, Season 5 Hook #1): Both St. Mark (`15.7 dB`) and Cortlandt (`15.6 dB`) federally certified entering May's industry-wide Broadway codification vote.
5. **`trg_coop_founder_succession_crucible`** (`active`, Season 5 Hook #2): Poised for permanent completion upon *The Open House*'s May World Premiere Curtain!
6. **`trg_shared_floor_co_directing_compact`** (`active`, Season 5 Act II Clock #1): Nadia Patel & Devon Brooks holding `PATEL / BROOKS` steel key into final dress & Opening Night.
7. **`trg_broadway_clean_glass_master_ratification_window`** (`active`, Season 5 Act III Clock #1 - planted Beat 296): May 2028 32-house Broadway Master Contract ratification vote (`10 vs. 22`, chasing 7 flips for `17 of 32`)!
8. **`trg_open_house_tech_and_premiere_crucible`** (`active`, Season 5 Act III Clock #2 - planted Beat 300): May 2028 World Premiere Curtain of Daniel's 118-page *The Open House* under Split-Deck rest rules and zero founder override!

### GRAND SERIES FINALE MANDATE (Chunk 22, Beats 305-320)
- Deliver an unforgettable, earned, HBO-prestige **Series Finale** (never cheap or saccharine - honor real 5-way Tony split math cleanly, fight Diane Kessler & Victor Chen down to the wire on the 32-house Broadway League floor, let Nadia Patel & Devon Brooks open *The Open House* to thunderous truth with Naomi Delgado flying in from Chicago and Tessa/Sir Malcolm/Gareth/Harriet/Priya/Ewan/Clive/Alistair/Halvorsen witnessing the full 5-season tapestry, retire all remaining operational Season 5 clocks cleanly while preserving the enduring core vows, and close Beat 320 at **9:15 PM EDT** beneath one warm ghost light over Beat 1's worn white spike tape echoing Beats 1, 64, 128, 192, and 256!).
