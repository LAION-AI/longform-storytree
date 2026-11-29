# Subagent Rollout Handoff Pack — Chunk 20

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `273` → Beat `288` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2028-03-13T21:15:00Z` (Monday, Mar 13, 2028 — 09:15 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_20_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `21`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 272)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 273,
  "current_clock_iso": "2028-03-13T21:15:00Z",
  "current_day_label": "Monday, Mar 13, 2028 — 09:15 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_offstage_parity_vow",
      "name": "The Offstage Parity Rule",
      "status": "active",
      "targets": [
        "npc_simone",
        "pc_julian"
      ],
      "alert": "TIMER_DUE (137.92h >= 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "eve_of_oct_28_southwark_unarmored_adult_parity",
      "collision_warnings": [
        "npc_simone: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "pc_julian: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window"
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_martha: collides with trg_broadway_clean_glass_homecoming_pact, trg_broadway_five_lead_tony_eligibility_gate",
        "npc_tessa: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_daniel: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_open_house_peer_director_trial_window",
        "npc_gareth: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible",
        "npc_greg: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window"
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_imogen: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_simone: collides with trg_offstage_parity_vow, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_rafael: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_hannah: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_callum: collides with trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_claire: collides with trg_coop_founder_succession_crucible, trg_open_house_peer_director_trial_window",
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_broadway_five_lead_tony_eligibility_gate",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_coop_founder_succession_crucible, trg_open_house_peer_director_trial_window"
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_open_house_peer_director_trial_window",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window",
        "npc_nadia_patel: collides with trg_open_house_peer_director_trial_window",
        "npc_claire: collides with trg_five_seat_repertory_equal_cast_pact, trg_open_house_peer_director_trial_window",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_broadway_five_lead_tony_eligibility_gate, trg_open_house_peer_director_trial_window"
      ]
    },
    {
      "trigger_id": "trg_broadway_five_lead_tony_eligibility_gate",
      "name": "The Broadway Five-Lead Equal Billing & Clean-Glass Ratification Gate",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_imogen",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_martha",
        "npc_greg",
        "npc_helen_brennan",
        "npc_diane_kessler"
      ],
      "alert": "TIMER_TICKING (0.0h / 504.0h)",
      "condition": "Locks a 21-day public Broadway preview and audit gate (Mar 1 - Mar 22) defending five equal above-the-title leads via audited stage-time parity logs before Helen Brennan's Mar 24 Tony Eligibility ruling while holding Equity US Clean-Glass perpetual residuals and Clause Four's 90.0% floor opposite Finch's West 45th Street transfer.",
      "exceptions": [
        "Unanimous five-lead written waiver logged before Equity US",
        "Certified force majeure Broadway house closure"
      ],
      "hard_invariants": [
        "Forbids demoting any co-lead to Featured or signing a flat streaming buyout to secure commercial capitalization or Tony slots"
      ],
      "intensity_driver": "helen_brennan_mar_24_tony_split_warning_and_league_pressure",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_open_house_peer_director_trial_window",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_open_house_peer_director_trial_window",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_open_house_peer_director_trial_window",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_open_house_peer_director_trial_window",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_open_house_peer_director_trial_window",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_open_house_peer_director_trial_window",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_open_house_peer_director_trial_window"
      ]
    },
    {
      "trigger_id": "trg_open_house_peer_director_trial_window",
      "name": "The Open House Blind-Floor Director Trial & Row Four Silence Bar",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_daniel",
        "npc_simone",
        "npc_imogen",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_devon_brooks",
        "npc_nadia_patel",
        "npc_claire",
        "npc_greg"
      ],
      "alert": "TIMER_TICKING (0.0h / 102.0h)",
      "condition": "Governs Devon Brooks's Wed Mar 8 and Nadia Patel's Thu Mar 9 live blind-floor directing trials on pages 40-51 of The Open House through Saturday Mar 11's open ensemble ballot: enforces an absolute Row Four Silence Bar forbidding Julian Kaczmarek from any verbal note, midnight text reply, eye-signal, hallway sidebar, or debrief steering, with automatic permanent forfeiture of his Co-Op voting seat on The Open House upon a single breach.",
      "exceptions": [
        "Formal physical stage safety hold invoked by Production Stage Manager Claire"
      ],
      "hard_invariants": [
        "Guarantees the ensemble elects The Open House's peer director wholly free of founder coercion or lineage favoritism"
      ],
      "intensity_driver": "daniel_midnight_text_confession_and_two_finalist_blind_trials",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate",
        "npc_nadia_patel: collides with trg_coop_founder_succession_crucible",
        "npc_claire: collides with trg_five_seat_repertory_equal_cast_pact, trg_coop_founder_succession_crucible",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clean_glass_homecoming_pact, trg_coop_founder_succession_crucible, trg_broadway_five_lead_tony_eligibility_gate"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_st_mark_stage",
        "emotional": "sovereign_founder_abstention_liberation -> incandescent_season_5_act_1_cliffhanger_resolve",
        "producer_patience": "thin",
        "knowledge_gained": "Realized Martha Rosen's audited Week 8 Broadway surplus plus subordinated author/director advances and Robert Gallagher's patron backing can close Royal Court's £190K gap",
        "financial_state": "35k_savings_returned_and_broadway_director_fees_thawed_clean_week_42_91_6pct"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_st_mark_mezzanine",
        "age": 28,
        "role": "lead_actress",
        "emotional": "fierce_unhurried_devotion -> razor_honest_ensemble_independence",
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
        "knowledge_gained": "Formally declined Halvorsen's contingent August King's Theatre offer on open Equity record",
        "social_relational": "signed_permanent_resident_broadway_psm_contract"
      }
    },
    "npc_rafael": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_lyttelton_stage",
        "age": 29,
        "role": "co_star_rival",
        "emotional": "bristling_physical_friction -> sharp_defensive_pride_flare",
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
        "alert_level": "helen_brennan_10_day_provisional_split_notice_and_32_theatre_league_streaming_lockout",
        "external_stance": "triumphant_bare_boards_twin_bill_opening_four_blocks_north_of_kings_theatre",
        "resources": "nordic_standalone_210k_zero_advance_vs_dual_house_360k_with_90k_immediate_barclays_deposit",
        "cohesion": "transatlantic_coop_guild_charter_renewed_spotless_into_year_two"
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
        "knowledge_gained": "Verified Season 1 Beat 42 permanent deed of Equity File 44-B on live London Sunday Times tape",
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
        "emotional": "incandescent_principled_revulsion -> razor_anti_mayfair_fury",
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
        "emotional": "urbane_predatory_calm -> razor_shubert_alley_wager",
        "knowledge_gained": "Declined Victor Chen's flat buyout privately while watching the Broadway League test St. Mark's 5-lead Tony billing",
        "social_relational": "rejected_thames_160k_exit_and_joined_equity_chancery_labor_exemption_defense"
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
        "location": "loc_lyttelton_stage",
        "emotional": "unshakeable_craft_sovereignty -> humble_solidarity_with_daniel"
      }
    },
    "npc_priya": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 38,
        "role": "equity_uk_broadcast_negotiator",
        "location": "loc_rcj_court_71",
        "emotional": "electric_pre_appellate_command -> historic_appellate_triumph",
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
        "location": "loc_st_mark_stage",
        "emotional": "transcendent_ensemble_synthesis -> fearless_co_directing_alliance",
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
        "emotional": "cool_institutional_precision -> razor_statutory_warning"
      }
    },
    "npc_victor_chen": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_st_mark_mezzanine",
        "age": 47,
        "role": "hudson_stream_evp",
        "emotional": "sharp_commercial_gambit -> sleek_sunset_compromise"
      }
    },
    "npc_helen_brennan": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_st_mark_mezzanine",
        "age": 62,
        "role": "tony_eligibility_chair",
        "emotional": "austere_procedural_rigor -> stark_march_24_ultimatum"
      }
    },
    "npc_devon_brooks": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_st_mark_stage",
        "age": 37,
        "role": "independent_peer_director_candidate",
        "emotional": "sharp_creative_fire -> blistering_kinetic_command"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "The six-artist vote deadlocked 3-3 (Hannah/Imogen/Callum for Nadia; Rafael/Daniel/Simone for Devon)",
        "Julian voluntarily abstained from using his lawful 7th vote",
        "Both candidates will be told the exact 3-3 split in daylight today"
      ],
      "falsely_believes": [
        "Either Devon or Nadia will step aside politely once they hear about a 3-3 tie"
      ],
      "hides": [
        "Fierce, breathless love watching Julian refuse to crown his own heir even when the room handed him the gavel"
      ],
      "must_not_know": [
        "That Nadia Patel and Devon Brooks are going to meet over Sunday coffee and walk onto St. Mark's stage Monday together with a radical shared-floor co-directing proposal"
      ],
      "nested_tom": [
        "Simone believes Julian's abstention just turned Beat 253's Southwark promise into permanent living history"
      ]
    },
    "npc_daniel": {
      "knows": [
        "Julian never answered his 11:48 PM text",
        "Both Devon and Nadia receive the exact same 12-page packet (pages 40-51)"
      ],
      "falsely_believes": [
        "Both directors will ask his permission before rearranging his stage rhythms"
      ],
      "hides": [
        "Sheepish gratitude that Julian did not humiliate him over the midnight text"
      ],
      "must_not_know": [
        "That Devon Brooks is going to shove Callum's chair two feet off-axis tomorrow morning within five minutes"
      ],
      "nested_tom": [
        "Daniel believes Hannah's sharp blast reminded the whole room how serious Saturday's ballot actually is"
      ]
    },
    "npc_claire": {
      "knows": [
        "Equity UK physio cleared Rafael for tomorrow's Opening Night strictly under a level 86-second zero-lateral-pivot rule",
        "Ewan MacAllister is planing a flush Sitka spruce wedge ramp for 3:30 PM final dress"
      ],
      "falsely_believes": [
        "Rafael will calm down once he sees Ewan's spruce ramp leveled flush onstage"
      ],
      "hides": [
        "Quiet admiration that Rafael reported his swelling honestly at 8:00 AM instead of concealing it"
      ],
      "must_not_know": [
        "That Rafael is going to snap sharp at her and Simone during 3:30 PM final dress before Imogen cuts through his pride"
      ],
      "nested_tom": [
        "Claire believes Julian handing 3:30 PM final dress cleanly to Imogen and Ewan shows complete faith in the ensemble"
      ]
    },
    "npc_rafael": {
      "knows": [
        "Five equal leads stay locked above the title through the 21-day gate",
        "Callum called out his self-interest bluntly without destroying their peer bond"
      ],
      "falsely_believes": [
        "Voting five equal leads ends his personal friction for the rest of March"
      ],
      "hides": [
        "Quiet relief that Julian let him voice his ambition aloud without treating him like a traitor"
      ],
      "must_not_know": [
        "That Devon Brooks's Friday interview is going to electrify him and put him on the opposite side of a 3-3 succession vote from Callum"
      ],
      "nested_tom": [
        "Rafael believes Callum respected him more after he signed equal parity in ink"
      ]
    },
    "npc_martha": {
      "knows": [
        "St. Mark sits at 90.7% against Finch's 94.8%",
        "70% of stage streaming revenue arrives after month 36",
        "Julian announced an open-ledger March 8 Charter Anniversary press push"
      ],
      "falsely_believes": [
        "Nadia Osei's column will lift St. Mark comfortably past 93% by Sunday"
      ],
      "hides": [
        "Dry relief after Priya exposed the year-four profit cliff inside Victor's contract"
      ],
      "must_not_know": [
        "That Homecoming Preview Week One will scrape 90.2% against Finch's 96.1% next Monday"
      ],
      "nested_tom": [
        "Martha believes Diane Kessler looked genuinely rattled hearing Alistair Finch rejected Victor Chen"
      ]
    },
    "npc_greg": {
      "knows": [
        "Both blind trials finished with zero Row Four infractions",
        "Helen Brennan moved the Joint Hearing eleven days earlier to Monday March 13"
      ],
      "falsely_believes": [
        "Saturday's ensemble ballot will produce a clear 4-2 or 5-1 winner cleanly"
      ],
      "hides": [
        "Sharp vigilance preparing Equity US's antitrust brief against Diane Kessler before Monday"
      ],
      "must_not_know": [
        "That Diane Kessler is already circulating a 32-theatre Commercial Streaming Lockout Pledge ahead of Monday"
      ],
      "nested_tom": [
        "Greg believes Julian earned every ounce of respect from Hannah Doyle across the past 48 hours"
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
        "Julian kept absolute Row Four silence AND abstained from breaking the 3-3 tie",
        "Nadia and Devon receive the exact tally today"
      ],
      "falsely_believes": [
        "Monday's biggest fight will strictly be Helen Brennan's Tony Eligibility ruling"
      ],
      "hides": [
        "Deep, unsentimental awe knowing the Beat 1 director is genuinely gone forever"
      ],
      "must_not_know": [
        "That Alistair Finch will walk into St. Mark's rear lobby Monday holding Diane Kessler's 32-theatre Lockout Pledge unsigned"
      ],
      "nested_tom": [
        "Hannah believes Naomi Delgado is going to laugh out loud in Chicago when she hears Julian abstained"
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
        "Julian admitted his thumbs locked on the notebook and committed to locking a Row Four Silence Bar Tuesday",
        "Diane Kessler served a Multi-Employer Notice threatening Tony voter screenings",
        "She is boarding her flight home to Chicago on schedule"
      ],
      "falsely_believes": [
        "Daniel will strictly respect Julian's silence without texting him late at night"
      ],
      "hides": [
        "Deep, unsentimental affection knowing St. Mark grew up enough to take a Chicago mirror without flinching"
      ],
      "must_not_know": [
        "That Saturday's ensemble ballot will split 3-3 leaving Julian holding the tie-breaker"
      ],
      "nested_tom": [
        "Naomi believes Julian's instant candor proves he is genuinely ready to let go"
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
        "Cortlandt Theatre hit 96.1% vs. St. Mark's 90.2%",
        "He holds Diane Kessler's 32-theatre Lockout Pledge unsigned as live leverage",
        "Nadia Patel just walked onto St. Mark's stage beside Devon Brooks while Julian laid down his director's office key"
      ],
      "falsely_believes": [
        "Two strong-willed directors sharing one rehearsal floor will tear Daniel's third play apart before April"
      ],
      "hides": [
        "Genuine sporting thrill watching Julian surrender his own office key without blinking"
      ],
      "must_not_know": [
        "How St. Mark's five leads will answer the 32-theatre lockout and audited parity previews across the next 10 days in Chunk 20"
      ],
      "nested_tom": [
        "Alistair believes keeping his Lockout Pledge blank forces both Diane Kessler and Julian to play at maximum altitude"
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
        "Clean-Glass perpetual residuals are now 3-0 binding UK appellate precedent",
        "Rule 52 stay is refused so £160K clears Barclays Monday",
        "Thames Broadcast's £90K youth grant remains legally cancelled"
      ],
      "falsely_believes": [
        "Her transatlantic work with Greg Okafor is finished once Monday's Barclays receipts clear"
      ],
      "hides": [
        "Fierce career-defining joy knowing working actors across Britain will cite today's judgment for thirty years"
      ],
      "must_not_know": [
        "That the Broadway League is already preparing to challenge Clean-Glass in New York next spring"
      ],
      "nested_tom": [
        "Priya believes Owen Pritchard and Nadia Osei's dispatches will shake Broadway producers by Monday breakfast"
      ]
    },
    "npc_imogen": {
      "knows": [
        "Naomi watched Nov 11 from Row Seven of Chicago's Music Box Theatre",
        "Naomi has zero interest in reclaiming her old Broadway chair"
      ],
      "falsely_believes": [
        "Both Friday candidates will share roughly similar bare-boards instincts"
      ],
      "hides": [
        "Genuine thrill finally shaking hands with the actress whose Chicago stride she admired from afar"
      ],
      "must_not_know": [
        "That Devon Brooks is going to dismantle Julian's entire pause aesthetic tomorrow morning"
      ],
      "nested_tom": [
        "Imogen believes Naomi's blunt Chicago lens will cut straight through any polite interview polish"
      ]
    },
    "npc_nadia_patel": {
      "knows": [
        "Imogen, Callum, and Hannah responded fiercely to her Trial Two kitchen synthesis",
        "Alistair Finch summoned her back to Cortlandt Theatre at 12:30 PM",
        "Saturday 11:30 AM is the ensemble's open ballot"
      ],
      "falsely_believes": [
        "Alistair Finch is only going to lecture her about Shubert Alley etiquette at 12:30 PM"
      ],
      "hides": [
        "Bright exhilaration feeling all five actors drop dead silent right on her cue"
      ],
      "must_not_know": [
        "That Saturday's ballot will split 3-3 between her and Devon Brooks"
      ],
      "nested_tom": [
        "Nadia believes Julian's zero-breach silence across both days proves the vote will be 100% clean"
      ]
    },
    "npc_diane_kessler": {
      "knows": [
        "St. Mark rejected Victor Chen's $400K 36-month sunset compromise",
        "Equity US prepared a federal Sherman Act inquiry over Tony voter screening exclusion",
        "Alistair Finch privately turned down Victor Chen's flat buyout last week without telling the League"
      ],
      "falsely_believes": [
        "She can pressure Alistair Finch into signing a formal 32-theatre Commercial Streaming Lockout Pledge by Monday"
      ],
      "hides": [
        "Sharp alarm realizing London's Clean-Glass profit math already infected a major West 45th Street producer"
      ],
      "must_not_know": [
        "That Alistair Finch will hold her Lockout Pledge unsigned as his own commercial leverage over both sides"
      ],
      "nested_tom": [
        "Diane believes accelerating Helen Brennan's joint hearing to Monday March 13 will hit St. Mark while box office stays razor-thin"
      ]
    },
    "npc_victor_chen": {
      "knows": [
        "Julian and Simone refused to elevate Simone solo above the title for $150,000",
        "Priya flagged his four-camera plan as breaching Ewan's brass pins"
      ],
      "falsely_believes": [
        "St. Mark will soften once spring preview box office meets Finch's West 45th Street competition"
      ],
      "hides": [
        "Quiet annoyance that neither Finch nor Julian took his opening flat buyout"
      ],
      "must_not_know": [
        "That Julian will invite public open-ledger comparison across Shubert Alley next week"
      ],
      "nested_tom": [
        "Victor believes Martha is the one realist at St. Mark who will eventually call him back for a 36-month compromise"
      ]
    },
    "npc_helen_brennan": {
      "knows": [
        "All five leads signed behind equal above-the-title parity despite Rafael's honest hesitation",
        "Claire submitted audited stage-time sheets showing all five roles within 4 minutes of equal stage weight"
      ],
      "falsely_believes": [
        "St. Mark's preview grosses will drop enough to force Martha to petition for a 2/3 split before March 24"
      ],
      "hides": [
        "Grudging procedural respect for Claire's forensic stopwatch evidence"
      ],
      "must_not_know": [
        "That Diane Kessler is already drafting a Broadway League commercial lockout pledge targeting St. Mark's Tony voter screenings"
      ],
      "nested_tom": [
        "Helen believes Julian's refusal to shame Rafael kept the room from splitting right in front of Diane Kessler"
      ]
    },
    "npc_devon_brooks": {
      "knows": [
        "Julian voluntarily abstained Saturday and just laid his physical director's office key flat onto Claire's desk",
        "Nadia Patel and he are proposing a Shared-Floor Co-Directing Compact tomorrow morning"
      ],
      "falsely_believes": [
        "Splitting kinetic tempo and structural silence with Nadia will stay clean once Act One rehearsals heat up"
      ],
      "hides": [
        "Startled genuine respect realizing Julian Kaczmarek actually walked away from his own desk in broad daylight"
      ],
      "must_not_know": [
        "What fierce creative collisions co-directing with Nadia Patel will ignite inside Chunk 20"
      ],
      "nested_tom": [
        "Devon believes Daniel and the five leads are about to test whether co-direction is genius or madness"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk_index": 12,
      "beat_range": "145-160",
      "time_span": "2027-04-27T14:45:00Z -> 2027-05-16T20:45:00Z (19d 6h 00m across 16 sequential beats)",
      "summary": "Facing an 18-day £42,000 May 15 shortfall and Royal Court's September recoupment demand, Julian gives Daniel a guilt-free exit on his June mortgage and co-drafts trg_september_lockup_reciprocity_deed with fiduciary trustee Graham Whitaker, locking £75,000 until September 15 with an anti-leak snapback to release Edinburgh's indemnity. St. Mark smashes Week 23 at 93.2%, thawing Clause Four and adding £4,500 surplus. After Rafael solves an 82-second modular deck shift with Callum, a jammed timber pin triggers Julian's off-mic slip before Caledonian Chair Dr. Fiona Campbell, firing his 72-hour floor suspension live. Watching May 11's director-free £15,500 showcase behind gallery glass wins Fiona's £26,500 First-Tranche grant, clearing £94,500 at Barclays to lock the Royal Lyceum and NT's £60K on May 15. Hours after Grove Street's celebration, Alistair Finch legally books King's Theatre four blocks away with Peter Halvorsen and locks Lothian Stage Freight, spiking June 15's 30-day wall to £113,500 as St. Mark hits 90.3%, prompting trg_june_15_dual_stage_solvency_covenant and Rafael's and Naomi's stark outside-offer disclosures."
    },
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 267,
      "timestamp": "2028-03-07T15:30:00Z",
      "scene_title": "The Row Four Silence Bar",
      "player_input": "Twenty-three hours and thirty minutes later on Tuesday morning, March 7, at ten-thirty AM EST on St. Mark's Sitka spruce deck over Beat One's worn white spike tape, I stand beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, and Equity US deputy Greg Okafor to lock the rules for our two blind-floor directing trials on pages forty through fifty-one of The Open House, Devon Brooks tomorrow morning right after our Co-Op Charter one-year anniversary check and Nadia Patel Thursday morning, ahead of Saturday's open ballot. When Daniel admits sheepishly aloud that old habit got the better of him at eleven-forty-eight last night and he texted me privately asking whether Devon's two-line cut on page forty-two was dead weight, and Hannah Doyle explodes across the spruce warning that one midnight text between playwright and founder poisons the entire succession, I lift my unlocked phone screen straight toward Greg, Hannah, and Claire showing zero reply sent and plant our iron Row Four Silence Bar straight into Equity US ink: \"Check the timestamp yourself, Hannah and Greg: Daniel's eleven-forty-eight text sits untouched with zero reply, zero read-receipt games, and zero midnight coaching. Thank you for admitting you sent it in daylight instead of hiding it, Daniel; sixteen months of building plays together makes old habits loud, which is why Naomi Delgado warned me Saturday that good intentions are not enough. Stamp our Open House Blind-Floor Trial and Row Four Silence Bar into Equity US minutes right now, Greg: across Devon Brooks's Wednesday trial, Nadia Patel's Thursday trial, and straight through Saturday's open ensemble ballot, I am barred completely from verbal notes, midnight texts, hallway sidebars, or debrief steering. One single covert nudge forfeits my Co-Op voting seat on The Open House automatically and permanently. Put both directors on the exact same twelve yellow pages and let the floor speak.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - MORNING\n\n10:30 AM EST / 3:30 PM GMT. Twelve clipped yellow pages (40-51 of 'THE OPEN HOUSE') sit on Claire's lectern over Ewan's Sitka spruce. Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, and Greg circle Beat 1's white spike tape.\n\nCLAIRE\nBlind-floor trial schedule confirmed clean: identical twelve-page kitchen scene, pages forty through fifty-one, zero pre-trial briefing. Devon Brooks runs tomorrow Wednesday March eighth at ten-fifteen right after our Charter one-year check; Nadia Patel runs Thursday at ten AM sharp; open ballot Saturday morning.\n\nDaniel rubs the back of his neck beneath his glasses, glancing reluctantly from Hannah straight to Greg Okafor.\n\nDANIEL\nWait a second before you stamp that sheet, Greg; owe everybody a clean confession. At eleven-forty-eight last night I texted Julian asking whether two lines Devon flagged on page forty-two really were dead weight. Old habit. Did not think until I hit send.\n\nHannah spins sharp on her heel across the spruce, voice cutting like cold wire.\n\nHANNAH\nEleven-forty-eight at night?! Are you out of your mind, Daniel?! One back-channel text between playwright and founder turns our entire succession into polite theatre! What did you text him back, Julian?!\n\nJulian holds his unlocked phone screen calmly out toward Hannah, Greg, and Claire: Daniel's 11:48 PM bubble sitting completely unanswered.\n\nGREG\nVerified on screen at ten-thirty-four AM: zero reply sent, zero calls logged. Clean boundary held by the founder, Hannah.\n\nJULIAN\nCheck the timestamp yourself, Hannah and Greg: Daniel's eleven-forty-eight text sits untouched with zero reply, zero read-receipt games, and zero midnight coaching. Thank you for admitting you sent it in daylight instead of hiding it, Daniel; sixteen months of building plays together makes old habits loud, which is why Naomi Delgado warned me Saturday that good intentions are not enough. Stamp our Open House Blind-Floor Trial and Row Four Silence Bar into Equity US minutes right now, Greg: across Devon Brooks's Wednesday trial, Nadia Patel's Thursday trial, and straight through Saturday's open ensemble ballot, I am barred completely from verbal notes, midnight texts, hallway sidebars, or debrief steering. One single covert nudge forfeits my Co-Op voting seat on The Open House automatically and permanently. Put both directors on the exact same twelve yellow pages and let the floor speak.\n\nHannah exhales slowly, the fierce flash in her blue eyes easing into dry, unmistakable respect.\n\nHANNAH\nFair play, Julian; you actually left him on read and bolted the lock yourself. Keep your thumbs off your phone tonight, Daniel!\n\nSIMONE\nTomorrow marks one exact year since we signed the Co-Op Charter, everybody. Ten AM sharp, then Devon Brooks takes the wood."
    },
    {
      "beat_id": 268,
      "timestamp": "2028-03-08T03:20:00Z",
      "scene_title": "Grove Street Before the Charter Anniversary",
      "player_input": "Eleven hours and fifty minutes later on Tuesday night, March 7, at ten-twenty PM EST inside Simone's quiet fourth-floor Grove Street walk-up, twelve hours before our Co-Op Charter's exact one-year anniversary and Devon Brooks stepping onto Beat One's white spike tape while I sit legally muted under the Row Four Silence Bar, I set both powered-off phones cleanly beside Beat Sixty-Four's brass key in the stoneware dish under one low amber lamp. Crossing worn oak floorboards toward the tall window where Simone waits in a soft ivory silk slip dress with her dark hair unpinned across her shoulder, I let the deepest Season One through Five armor drop completely away under our Offstage Parity Rule: \"Both phones dark beside Beat Sixty-Four's key, zero scripts past that deadbolt, and one full year tomorrow since we signed our Charter in Sloane Square. Take the deepest truth left in my chest before I kiss you, Simone: fighting Arthur Lindholm, Alistair Finch, and Martin Cavendish was strangely simple because a battle always tells a man where to stand. Sitting muted in Row Four tomorrow watching Devon Brooks direct you on Beat One's white spike tape strips away the last disguise I ever wore: finding out whether I am still someone worth loving when nobody in the room needs me at the center of the floor. Step out of that window light and stay close to me all night.\"",
      "clean_script": "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT\n\n10:20 PM EST / 3:20 AM GMT (Wed Mar 8). Cold March rain beads tall West Village panes. One amber lamp warms Beat 64's brass key in the stoneware dish beside two dark phones. Simone turns from the sill in a soft ivory silk slip dress.\n\nJULIAN\nBoth phones dark beside Beat Sixty-Four's key, zero scripts past that deadbolt, and one full year tomorrow since we signed our Charter in Sloane Square. Take the deepest truth left in my chest before I kiss you, Simone: fighting Arthur Lindholm, Alistair Finch, and Martin Cavendish was strangely simple because a battle always tells a man where to stand. Sitting muted in Row Four tomorrow watching Devon Brooks direct you on Beat One's white spike tape strips away the last disguise I ever wore: finding out whether I am still someone worth loving when nobody in the room needs me at the center of the floor. Step out of that window light and stay close to me all night.\n\nSimone crosses the warm oak floorboards straight into his reach, dark eyes luminous as both warm palms rest gently along his cheekbones.\n\nSIMONE\nLook straight at me and hear the answer you never have to test again, Julian: I did not fall in love with the man standing at the center of the floor holding brass! I fell in love with the man who left Daniel's midnight text unanswered, locked his own microphone away, and walked into my kitchen telling the whole unadorned truth. Nobody in New York needs you to be indispensable to belong right here beside me. Kiss me slow.\n\nHer lips part warm beneath his deep, unhurried kiss as Julian's palms glide gently down smooth ivory silk along her waist and lower back, drawing her flush against his chest.\n\nSIMONE\nStay slow right here, Julian. Let me feel your mouth warm along my neck and your hands steady on me while March rain taps the glass. Zero hurry tonight.\n\nHis lips trace softly from the corner of her mouth along her heated jaw to the quiet pulse below her ear and across her smooth collarbone. Her fingertips slip open the buttons of his dark linen shirt, gliding warm over his chest as unhurried breath mingles close in the amber hush.\n\nSIMONE\nRight there. Keep your mouth warm along my throat and leave every trial and rulebook outside on Grove Street until sunrise wakes up. Come inside with me now.\n\nWarm palms ease the slender ivory silk strap softly off her shoulder, skin meeting heated skin without rush as she kisses him deep once more beside the bedroom arch and clicks the amber lamp dark.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 269,
      "timestamp": "2028-03-08T15:00:00Z",
      "scene_title": "One Year of Open Ink & Trial One",
      "player_input": "Cutting eleven hours and forty minutes past the fade-to-black into bright Wednesday morning, March 8, 2028 at ten o'clock EST, one exact year to the day since we signed our Transatlantic Co-Op Guild Charter in Sloane Square, I stand briefly beside Claire's lectern on Ewan MacAllister's Sitka spruce as Tessa Byrne, Sir Malcolm Aldridge, and Gareth Price appear live on screen from London beside Greg Okafor to certify Year One completed spotless with Schedule B intact, zero missed payroll, and Year Two renewed in daylight. Signing the Year Two renewal sheet cleanly right before Claire activates the Row Four Silence Bar at ten-fifteen sharp for Trial One under Devon Brooks, I speak my only words of the morning before taking my completely muted seat in Row Four: \"One full year since March eighth twenty-twenty-seven, Sir Malcolm, Tessa, and Gareth: open books across two oceans, zero billionaire buyouts, Schedule B intact, and Year Two of our Transatlantic Co-Op Guild Charter renewed cleanly in broad daylight. Now kill the monitor, Claire, and stamp my Row Four Silence Bar active at ten-fifteen sharp: zero notes, zero gestures, zero words from me until Saturday's ballot closes. The white spike tape and Daniel's twelve yellow pages belong completely to Devon Brooks and the five of you.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - MORNING\n\nFADE IN.\n\n10:00 AM EST / 3:00 PM GMT. Exact 1-year anniversary of Beat 126's Co-Op Charter. Sir Malcolm Aldridge, Tessa Byrne, and Gareth Price appear crisp on monitor from Royal Court as Julian signs beside Greg Okafor before Devon Brooks waits offstage with the cast.\n\nSIR MALCOLM (ON SCREEN)\nMarch eighth, twenty-twenty-eight: Year One of our Transatlantic Co-Op Guild Charter audited spotless! Schedule B zero-cross-subsidy walls held through the Court of Appeal, zero cast payroll ever lapsed, and Royal Court hereby renews Year Two cleanly!\n\nJULIAN\nOne full year since March eighth twenty-twenty-seven, Sir Malcolm, Tessa, and Gareth: open books across two oceans, zero billionaire buyouts, Schedule B intact, and Year Two of our Transatlantic Co-Op Guild Charter renewed cleanly in broad daylight. Now kill the monitor, Claire, and stamp my Row Four Silence Bar active at ten-fifteen sharp: zero notes, zero gestures, zero words from me until Saturday's ballot closes. The white spike tape and Daniel's twelve yellow pages belong completely to Devon Brooks and the five of you.\n\nThe monitor goes dark. Julian takes Row Four completely silent, hands flat on his knees. Claire clicks her stopwatch as Devon Brooks strides onto Ewan's spruce and shoves Callum's felt-padded chair two full feet off-axis.\n\nDEVON\nTen-fifteen, clock running! Toss the museum stillness, everybody! Callum, angle that chair off center so nobody has a clean sightline! Rafael, hit Imogen's syllable BEFORE she finishes 'kitchen'! Drive page forty-two like the house is actually flooding! Go!\n\nRafael and Imogen tear into rapid-fire overlapping dialogue across the displaced chair. Mid-turn, Simone hesitates half a beat, eyes flicking involuntarily toward Row Four. Devon claps once sharply, stopping the floor cold.\n\nDEVON\nStop! Freeze right there, Simone! You just glanced down at Row Four checking whether the old rhythm still worked! Stop checking Row Four, Simone! He is NOT directing this play! Look at Rafael's mouth, cut across his breath, and own the messy noise yourself! Again!\n\nSimone exhales one startled, bright laugh, shoulders dropping loose as she throws the next line dead across Rafael's shoulder with ferocious new speed. In Row Four, Julian sits wholly motionless, zero flicker, zero sound.\n\nDANIEL\nMy God, Claire... Simone did not pause once, and page forty-two just caught fire like dry timber!\n\nCLAIRE\nEleven o'clock sharp! Trial One complete, zero Row Four Silence Bar infractions logged! Nadia Patel takes the exact same twelve pages tomorrow morning at ten!"
    },
    {
      "beat_id": 270,
      "timestamp": "2028-03-09T15:00:00Z",
      "scene_title": "Trial Two: Nadia Patel on White Spike Tape",
      "player_input": "Twenty-four hours later on Thursday morning, March 9, at ten o'clock EST back on St. Mark's Sitka spruce deck, I confirm briefly to Greg Okafor and Claire before the stopwatch clicks that zero overnight messages crossed my Row Four Silence Bar, then take my completely silent seat in Row Four as Nadia Patel steps onto Beat One's worn white spike tape on her cleared Hargrave morning off to run the exact same twelve yellow pages of The Open House. Keeping my hands flat and still while Nadia refuses to imitate either my stillness or Devon Brooks's unbroken speed, splitting the kitchen floor so Simone and Hannah tear into fast overlapping domestic heat along the table right until Imogen Adeyemi and Callum Reid glide Callum's felt-padded chair dead still into four sudden, breathtaking seconds ONLY after the argument breaks open, I watch Imogen, Callum, and Hannah lock onto Nadia's precision with electric grit while Daniel stares stunned at his own pages. Right before taking my silent Row Four seat at ten sharp, I put only the clean governance stamp on open Equity US minutes: \"Zero overnight messages, zero debrief comments, and zero Row Four breaches logged since yesterday morning, Greg. Trial Two runs on the exact same twelve yellow pages under the exact same silence bar: my mouth stays shut until Saturday's ballot closes. Beat One's white spike tape is completely yours, Nadia; Claire, start the clock.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - MORNING\n\n10:00 AM EST / 3:00 PM GMT. Bright work-lamps wash Ewan's spruce. Nadia Patel holds her green-penciled pages 40-51 beside Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, and Greg as Julian pauses once at Row Four.\n\nJULIAN\nZero overnight messages, zero debrief comments, and zero Row Four breaches logged since yesterday morning, Greg. Trial Two runs on the exact same twelve yellow pages under the exact same silence bar: my mouth stays shut until Saturday's ballot closes. Beat One's white spike tape is completely yours, Nadia; Claire, start the clock.\n\nJulian sits wholly silent in Row Four. Claire clicks her stopwatch. Nadia steps clean between the table and Callum's chair, dividing the spruce with calm command.\n\nNADIA PATEL\nTen sharp! Zero imitation of yesterday's sprint and zero borrowed stillness! Simone and Hannah, overlap fast along the table edge until the kitchen boils over! Imogen and Callum, do NOT wait politely: the exact second Hannah's plate hits wood, glide that felt chair two feet left and drop the entire room into four sudden seconds of cold quiet! Run page forty-two!\n\nSimone and Hannah collide in blistering overlapping fury. The plate hits wood; Imogen and Callum glide the chair dead silent into four devastating seconds that stop Daniel's red pen cold.\n\nIMOGEN\nBloody hell, Nadia! Breaking straight out of boiling noise into four seconds of bare truth... my chest nearly stopped!\n\nHANNAH\nZero echo of Julian, zero chaos for chaos's sake! That was pure surgical theatre, Nadia!\n\nCLAIRE\nTen-forty-five sharp! Trial Two complete, ZERO Row Four Silence Bar infractions across both days! Wait a second, everybody: two urgent alerts just hit my console at the exact same minute!\n\nClaire reads her vibrating tablet sharp across the quiet house as Nadia checks her own buzzing phone beside the apron.\n\nNADIA PATEL\nAlistair Finch just caught wind of my trial from a Shubert Alley stagehand and summoned me back to Cortlandt Theatre at twelve-thirty sharp! Not worried, April tenth ink is airtight, yet I have to run!\n\nGREG\nAnd read the second summons straight off Equity's fax, everybody: Helen Brennan just accelerated our Joint Tony Eligibility and Broadway League Hearing by eleven full days straight to MONDAY AFTERNOON MARCH THIRTEENTH! Saturday at eleven-thirty AM we cast our open director ballot, and Monday we fight for five equal leads in Midtown!"
    },
    {
      "beat_id": 271,
      "timestamp": "2028-03-11T16:30:00Z",
      "scene_title": "The Open Ballot & The Empty Chair",
      "player_input": "Forty-nine hours and thirty minutes later on Saturday morning, March 11, at eleven-thirty AM EST around St. Mark's walnut mezzanine table, I sit completely quiet beside the far oak wall after Equity US deputy Greg Okafor certifies zero Row Four Silence Bar infractions across both blind-floor trials, preserving my lawful seventh Co-Op tie-breaking vote intact while Naomi Delgado offers five crisp minutes of non-voting Chicago peer counsel over speaker before heading back into her Lakeview matinee prep. Holding wholly still as Greg calls the open six-artist roll on The Open House and the room splits dead even three to three, Hannah Doyle, Callum Reid, and Imogen Adeyemi voting firmly for Nadia Patel's collision-to-silence precision while Rafael, Daniel, and Simone vote for Devon Brooks, with Simone stating with raw, luminous honesty that Devon calling out her unconscious glance toward Row Four on Wednesday snapped a tether she did not even know remained, I feel every pair of eyes in the mezzanine swing straight onto my silent chair as Greg asks whether the founder casts the lawful seventh tie-breaking ballot. Rising calmly beside the oak wall without touching a pen, I make the cleanest surrender of all five seasons straight into Equity US ink: \"Log my Row Four Silence Bar fulfilled spotless and formally closed at eleven-thirty-eight AM, Greg, and record my seventh founder's ballot as a permanent, voluntary ABSTENTION. Listen to why before anybody groans at a three-to-three tie: Simone just told the bravest truth in this room, that Devon broke an invisible Row Four tether she did not even know she carried, while Imogen, Hannah, and Callum saw Nadia Patel turn noise into four seconds of brand-new stillness. If I step forward right now and pick Nadia OR pick Devon by one founder's vote, I handpick my own heir and prove this Co-Op still waits on Row Four to break a tie! Tell both Devon Brooks and Nadia Patel the exact three-to-three split in daylight today; either the six of you break your own deadlock by Monday afternoon, or let both directors tell you straight whether two sharp visions can share one floor.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING\n\n11:30 AM EST / 4:30 PM GMT / 10:30 AM CST. Six voting artists (Simone, Imogen, Rafael, Hannah, Callum, Daniel) sit around walnut with Claire and Greg Okafor; Naomi Delgado speaks crisp on Chicago speaker as Julian sits quiet by the far wall.\n\nNAOMI (V.O.)\nZero Row Four breaches across both trials, Julian: Chicago salutes you! Both directors earned this stage, zero safe picks left. Good luck, six equals; my Lakeview tech calls!\n\nThe line clicks off. Greg uncorks his black union pen over the open ballot ledger.\n\nGREG\nRow Four Silence Bar stands unbroken, so Julian keeps his lawful seventh tie-breaking vote. Calling the open roll on The Open House!\n\nHANNAH\nNadia Patel. Zero imitation of Julian, surgical trust.\n\nIMOGEN\nNadia Patel! Four seconds beside Callum's chair proved everything!\n\nCALLUM\nNadia Patel. Three votes on walnut.\n\nRAFAEL\nDevon Brooks! Page forty-two woke up like live wire!\n\nDANIEL\nDevon Brooks. He terrified my old habits cleanly. Three to two.\n\nEvery eye turns to Simone. She meets Julian's calm gaze across the room with luminous candor.\n\nSIMONE\nDevon Brooks. Three to three. Wednesday I glanced instinctively toward Row Four without realizing it, and Devon snapped that invisible wire flat. Nadia was extraordinary Thursday, yet part of me knows we need an outside voice who never knew Julian's old room.\n\nHush clamps the mezzanine. Greg turns slowly toward the far wall.\n\nGREG\nThree to three deadlocked! Julian holds the lawful seventh tie-breaker. How does the founder vote?\n\nJULIAN\nLog my Row Four Silence Bar fulfilled spotless and formally closed at eleven-thirty-eight AM, Greg, and record my seventh founder's ballot as a permanent, voluntary ABSTENTION. Listen to why before anybody groans at a three-to-three tie: Simone just told the bravest truth in this room, that Devon broke an invisible Row Four tether she did not even know she carried, while Imogen, Hannah, and Callum saw Nadia Patel turn noise into four seconds of brand-new stillness. If I step forward right now and pick Nadia OR pick Devon by one founder's vote, I handpick my own heir and prove this Co-Op still waits on Row Four to break a tie! Tell both Devon Brooks and Nadia Patel the exact three-to-three split in daylight today; either the six of you break your own deadlock by Monday afternoon, or let both directors tell you straight whether two sharp visions can share one floor.\n\nDaniel lets out a stunned whistle while Simone's dark eyes shine bright.\n\nGREG\nVoluntary founder abstention logged permanently at eleven-thirty-nine AM! Clocks spring forward tonight for Daylight Saving; Monday afternoon we face Helen Brennan, Diane Kessler, AND a three-to-three director deadlock!"
    },
    {
      "beat_id": 272,
      "timestamp": "2028-03-13T21:15:00Z",
      "scene_title": "Season 5 Act I Cliffhanger: Forty-Fourth vs. Forty-Fifth",
      "player_input": "Fifty-two hours and forty-five minutes later past Sunday's spring-forward clock change, on Monday late afternoon March 13 at five-fifteen PM EDT, nine-fifteen London time, back on Ewan MacAllister's Sitka spruce over Beat One's worn white spike tape straight after our bruising Midtown Joint Hearing, I stand beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Martha Rosen, and Greg Okafor as three converging Season Five storms slam onto our stage at once. First, Greg lays down Helen Brennan's formal ten-day Provisional Split Notice threatening involuntary two-above, three-below reclassification on March twenty-fourth unless audited live previews prove exact five-lead parity, alongside Diane Kessler's newly circulated thirty-two-theatre Broadway League Commercial Streaming Lockout Pledge; second, Martha stamps Homecoming Preview Week One at a terrifying ninety-point-two percent, two-tenths above Clause Four's fee freeze opposite Alistair Finch's ninety-six-point-one percent roar across Shubert Alley. Then the rear auditorium doors swing open twice in sixty seconds: Alistair Finch pauses coolly under our lobby lamp holding Diane Kessler's thirty-two-theatre Lockout Pledge conspicuously UNSIGNED, challenging our five-lead republic to beat his ninety-six-point-one before March twenty-fourth while Nadia Patel and Devon Brooks walk side by side straight onto Beat One's white spike tape answering Saturday's three-to-three tie with an unprecedented Shared-Floor Co-Directing Proposal for The Open House, asking me plainly to place my West Forty-Fourth Street director's office key onto Claire's desk tonight! Pulling my plain steel director's office key off my ring beside Beat Sixty-Four's untouched Grove Street brass key and laying it squarely onto Claire's open ledger without a flicker of hesitation, I answer all three fronts straight across West Forty-Fourth Street: \"Ten days to March twenty-fourth, ninety-point-two percent against ninety-six-point-one across Shubert Alley, thirty-two Broadway houses circulating a Clean-Glass lockout, and Helen Brennan holding her billing scissors open: hear me clean, Alistair, keep Diane Kessler's Lockout Pledge unsigned if Mayfair still loves honest math, because five equal leads are NOT demoting one name and NOT signing one flat buyout! And look at what refusing to break a three-to-three tie just built on Beat One's white spike tape: Nadia Patel and Devon Brooks walking onto Scottish spruce side by side with zero founder thumb on the scale! There sits my director's office key flat on Claire's ledger, Nadia and Devon: put your Shared-Floor Co-Directing terms in front of our six voting artists tomorrow morning while St. Mark fights the Broadway League in broad daylight!\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - LATE AFTERNOON\n\n5:15 PM EDT / 9:15 PM GMT. Daylight Saving dusk hits West 44th Street. Ewan's spruce, white spike tape, Callum's chair, and the flush ramp gleam before Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Claire, Martha, and Greg.\n\nGREG\nBoth knives from Midtown verbatim: Helen Brennan just issued a ten-day Provisional Split Notice splitting St. Mark two Leading and three Featured on March twenty-fourth unless audited previews prove parity! And Diane Kessler confirmed the Broadway League is circulating a thirty-two-theatre Commercial Streaming Lockout Pledge tonight to starve Clean-Glass off Broadway!\n\nMARTHA\nAnd Preview Week One closed ninety-point-two percent, two-tenths clear of Clause Four, while Alistair Finch's Hargrave roared to ninety-six-point-one percent across Shubert Alley!\n\nThe rear lobby door opens wide. ALISTAIR FINCH pauses beneath the exit lamp lifting a folded cream League document.\n\nALISTAIR\nNinety-six-point-one percent on Forty-Fifth Street, Julian, and look closely: Diane Kessler couriered her thirty-two-theatre Streaming Lockout Pledge at four PM, and my signature line is STILL BLANK! Beat my gross on equal billing before March twenty-fourth and Mayfair breaks the League's lock beside you; stumble under Clause Four, and I sign Diane's ink gladly.\n\nThe steel stage door opens wide: NADIA PATEL and DEVON BROOKS step side by side onto Beat 1's white spike tape.\n\nDEVON\nWait before calling a recount! Nadia and I spent three hours over Brooklyn coffee dissecting Saturday's tie!\n\nNADIA PATEL\nNeither of us wants a fractured room by one vote! We propose an unprecedented Shared-Floor Co-Directing Compact for The Open House: Devon leads kinetic tempo, I lead structural silence, zero founder veto! One test tonight, Julian: lay your director's office key flat on Claire's desk right now!\n\nJulian slides his plain steel director's office key off his ring beside Beat 64's Grove Street key and sets it flat onto Claire's open ledger.\n\nJULIAN\nTen days to March twenty-fourth, ninety-point-two percent against ninety-six-point-one across Shubert Alley, thirty-two Broadway houses circulating a Clean-Glass lockout, and Helen Brennan holding her billing scissors open: hear me clean, Alistair, keep Diane Kessler's Lockout Pledge unsigned if Mayfair still loves honest math, because five equal leads are NOT demoting one name and NOT signing one flat buyout! And look at what refusing to break a three-to-three tie just built on Beat One's white spike tape: Nadia Patel and Devon Brooks walking onto Scottish spruce side by side with zero founder thumb on the scale! There sits my director's office key flat on Claire's ledger, Nadia and Devon: put your Shared-Floor Co-Directing terms in front of our six voting artists tomorrow morning while St. Mark fights the Broadway League in broad daylight!\n\nSIMONE\nTen days to March twenty-fourth, ninety-point-two against ninety-six-point-one, an unsigned lockout in Alistair's hand, and two brand-new directors standing on Beat One's tape. Welcome to Broadway!\n\nFADE OUT."
    }
  ]
}
```

---

## 3. Season 5 (THE FINAL SEASON!) Act II Launchpad Brief (Chunk 20: Beats 273-288: *Ten Days to March Twenty-Fourth & Shared-Floor Fire*)

### Season 5 Act I Settled Ledger (Beats 257-272: Closed & Irreversible)
1. **Homecoming Load-In & Broadway League Wall (Beats 257-259, 265-266):** Ewan MacAllister's kiln-dried Sitka spruce deck, flush 86-second knee ramp, Callum's felt-padded sideways chair, and twin 15.8 dB brass pins sit bolted straight over Beat 1's worn white spike tape at St. Mark (West 44th Street) one block south of Alistair Finch's Cortlandt Theatre transfer of *Hargrave* (West 45th Street, directed by Peter Halvorsen with Associate Director Nadia Patel, soaring from `91%` -> `94.8%` -> **`96.1%`**!). Broadway League labor counsel **Diane Kessler (56)** declared UK TULRCA/*Albany* stops at the Atlantic while Hudson Stream EVP **Victor Chen (47)** swung twice: first a `$650,000` flat buyout (`$500K` base + `$150K` solo-star marquee bonus breaking 5-lead parity, Beat 258), then a sleek `$400,000` 36-month sunset residual compromise (Beat 266) dismantled by Priya Subramanian (70% of stage streaming revenue occurs after month 36!). Meanwhile, Julian truthfully exposed that Alistair Finch privately declined Victor Chen's flat buyout on superior European Clean-Glass cinema math (Beat 259 Leap Day in Shubert Alley), cracking League unity and provoking Diane Kessler's Sat Mar 4 Multi-Employer Bargaining Notice threatening Tony voter screenings (Beat 265) and Mon Mar 13 **32-Theatre Commercial Streaming Lockout Pledge** (Beat 272).
2. **Tony Eligibility Gate & 10-Day Split Countdown (Beats 261, 270, 272):** Tony Eligibility Chair **Helen Brennan (62)** warned five equal above-the-title leads risk ballot vote-splitting or an involuntary March 24 split costing `~$1.2M`. After raw, honest friction when Rafael voiced his desire for a Lead Tony shot and Callum swung back, all five leads locked parity behind Claire's audited stage-time sheets (all five roles within 4 minutes of equal live stage weight) and Julian planted **`trg_broadway_five_lead_tony_eligibility_gate`** (21-day gate, Mar 1 - Mar 22). Accelerating the Joint Hearing by 11 days to Mon Mar 13, Helen Brennan issued a formal **10-Day Provisional Split Notice** reclassifying St. Mark 2 Lead / 3 Featured on March 24 unless audited live previews verify exact five-lead parity!
3. **Naomi Delgado's Permanent Chicago Home & Two Extraordinary Contenders (Beats 262-265, 267, 269-271):** **Naomi Delgado (32)** flew in strictly for 48 hours on her Chicago storefront's dark-day break (refusing to abandon Chicago, meeting Imogen Adeyemi face to face on Beat 1's white spike tape after watching Nov 11 from Row Seven of Chicago's Music Box, and calling out Julian's two-second thumb lock on Beat 124's stitched notebook before flying home to O'Hare!). After **Devon Brooks (37, Obie-winning Brooklyn indie director)** dismantled Julian's silent-pause legacy and demanded an Act One building ban (Beat 263), and **Nadia Patel (26, union-consortium O-1 visa, April 10 Hargrave notice clean)** unveiled a split-kitchen collision-to-silence synthesis (Beat 264), Daniel confessed an 11:48 PM text that Julian left unanswered, prompting **`trg_open_house_peer_director_trial_window`** (iron Row Four Silence Bar, Beat 267). On **Wed Mar 8, 2028 (exact 1-year anniversary of Beat 126's Transatlantic Co-Op Guild Charter, certified spotless by Sir Malcolm & renewed into Year Two!)**, Devon electrified Simone, Rafael, and Daniel in Trial One by sharply snapping Simone's unconscious Row Four glance (Beat 269); Thursday Trial Two saw Nadia ignite Hannah, Imogen, and Callum with four sudden seconds of silence (Beat 270). Passing both trials with ZERO Row Four infractions, Julian watched Saturday's Mar 11 open ballot deadlock **3 to 3** (Hannah/Imogen/Callum -> Nadia; Rafael/Daniel/Simone -> Devon) and **permanently, voluntarily ABSTAINED** from breaking the tie (Beat 271)!
4. **Earned Grove Street Parity (Beats 260, 268):** Two unarmored consensual adult intimate sequences under `trg_offstage_parity_vow` honoring Beat 64's Grove Street brass key (`50%` non-graphic soft-erotic / `50%` crisp HBO fade-to-black), confronting Julian's deepest Season 1->5 fear of obsolescence when nobody needs him at the center of the floor.
5. **Beat 272 Season 5 Act I Cliffhanger (`2028-03-13T21:15:00Z`, Mon Mar 13 5:15 PM EDT / 9:15 PM GMT post-DST!):** St. Mark Preview Week One scrapes **`90.2%`** (`0.2%` above Clause Four!) vs. Finch's **`96.1%`**; Alistair Finch pauses in St. Mark's rear lobby holding Diane Kessler's 32-Theatre Lockout Pledge **UNSIGNED** as a high-stakes Shubert Alley wager before March 24; AND Nadia Patel + Devon Brooks step side by side onto Beat 1's white spike tape proposing a **Shared-Floor Co-Directing Compact** for *The Open House* as Julian lays his plain steel **St. Mark director's office key** flat onto Claire's Equity ledger!

### Active Triggers Entering Season 5 Act II (7 Active: 3 Core Anchors + 2 Season 5 Hooks + 2 Season 5 Act I Gates)
1. **`trg_offstage_parity_vow`** (`active`, Core Anchor #1): Julian & Simone anchored cleanly on Grove Street (Beat 64 brass key untouched on Julian's ring).
2. **`trg_transatlantic_coop_guild_charter`** (`active`, Core Anchor #2): Renewed spotless into Year Two on Wed Mar 8, 2028; Clause Four's 90.0% floor sits razor-live at `90.2%`!
3. **`trg_five_seat_repertory_equal_cast_pact`** (`active`, Core Anchor #3): Simone, Imogen, Rafael, Hannah, and Callum holding five-lead parity united against March 24's Provisional Split Notice.
4. **`trg_broadway_clean_glass_homecoming_pact`** (`active`, Season 5 Hook #1): Confronts Diane Kessler's 32-Theatre Commercial Streaming Lockout Pledge, Victor Chen's Hudson Stream syndicates, and Alistair Finch's unsigned Lockout wager across Shubert Alley.
5. **`trg_coop_founder_succession_crucible`** (`active`, Season 5 Hook #2): Julian voluntarily abstained on Saturday's 3-3 vote and surrendered his director's office key onto Claire's desk; next test is surviving *actual rehearsal friction* if Nadia Patel and Devon Brooks clash co-directing *The Open House*!
6. **`trg_broadway_five_lead_tony_eligibility_gate`** (`active`, Season 5 Act I Gate #1 - planted Beat 261): 10 days left to Helen Brennan's March 24 Tony Eligibility ruling; requires audited live preview parity + beating Clause Four's 90.0% cliff without flat buyouts or Featured demotions!
7. **`trg_open_house_peer_director_trial_window`** (`active`, Season 5 Act I Gate #2 - planted Beat 267): Governs ratification & live Shared-Floor Co-Directing launch of Nadia Patel & Devon Brooks on *The Open House* with zero covert Row Four interference from Julian!
