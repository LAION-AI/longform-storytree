# Subagent Rollout Handoff Pack — Chunk 13

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `161` → Beat `176` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-05-16T20:45:00Z` (Sunday, May 16, 2027 — 08:45 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_13_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `14`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 160)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 161,
  "current_clock_iso": "2027-05-16T20:45:00Z",
  "current_day_label": "Sunday, May 16, 2027 — 08:45 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_offstage_parity_vow",
      "name": "The Offstage Parity Rule",
      "status": "active",
      "targets": [
        "npc_simone",
        "pc_julian"
      ],
      "alert": "TIMER_TICKING (6.5h / 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "unguarded_chelsea_evening_total_adult_parity_before_dawn_reckoning",
      "collision_warnings": [
        "npc_simone: collides with trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant",
        "pc_julian: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant"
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
      "intensity_driver": "clause_four_fee_freeze_thawed_cleanly_after_91_8pct_and_93_2pct_consecutive_weeks",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant",
        "npc_martha: collides with trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant",
        "npc_tessa: collides with trg_edinburgh_national_repertoire_crucible, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant",
        "npc_daniel: collides with trg_edinburgh_national_repertoire_crucible, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant",
        "npc_gareth: collides with trg_five_lead_deputy_rotation_compact, trg_september_lockup_reciprocity_deed",
        "npc_greg: collides with trg_five_lead_deputy_rotation_compact",
        "npc_sir_malcolm: collides with trg_september_lockup_reciprocity_deed"
      ]
    },
    {
      "trigger_id": "trg_edinburgh_national_repertoire_crucible",
      "name": "The August Edinburgh & National Theatre Repertoire Crucible",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_hannah",
        "npc_naomi",
        "npc_rafael",
        "npc_callum",
        "npc_tessa",
        "npc_martha",
        "npc_daniel",
        "npc_alistair"
      ],
      "alert": "TIMER_TICKING (0.0h / 2256.0h)",
      "condition": "Commits the Broadway-London Co-Op to mount an August 2027 Edinburgh International Festival & National Theatre Twin-Bill pairing Winter Quarters (Hannah Doyle & Callum Reid) and The Glass Porch (Simone, Naomi Delgado, & Rafael) on one shared rotating stage: requires rotating actor-led rehearsal deputies under permanent open Equity minutes with zero autocratic director reversion, and enforces a hard June 15 £240,000 self-financed Co-Op touring solvency cutoff with zero billionaire rescue capital while Alistair Finch prepares his autumn Hargrave estate West End push.",
      "exceptions": [
        "Unanimous five-actor and dual-board scheduling revision signed in daylight"
      ],
      "hard_invariants": [
        "Tests whether shared ensemble authority and open-ledger Co-Op economics can scale across two overlapping repertory companies without surrendering to central autocracy or billionaire capital"
      ],
      "intensity_driver": "season_3_june_15_240k_self_financed_edinburgh_twin_bill_gate",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_lead_deputy_rotation_compact, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant",
        "npc_hannah: collides with trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant",
        "npc_naomi: collides with trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant",
        "npc_rafael: collides with trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant",
        "npc_callum: collides with trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_june_15_dual_stage_solvency_covenant",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant",
        "npc_alistair: collides with trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant"
      ]
    },
    {
      "trigger_id": "trg_five_lead_deputy_rotation_compact",
      "name": "The Five-Lead Rotating Deputy & Split-Bill Compact",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_naomi",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_claire",
        "npc_greg",
        "npc_gareth"
      ],
      "alert": "TIMER_TICKING (0.0h / 1512.0h)",
      "condition": "Governs St. Mark's post-Montreal 4/4 alternating co-lead split between Simone and Naomi Delgado with equal prime evenings AND Edinburgh's shared rotating stage across all five leads: each week rotates one Lead Actor Deputy (starting with Naomi Delgado) who chairs timing, diagonal, and chair adjustments under open Equity US/UK minutes; Julian is strictly barred from private back-channel coaching, breaking co-lead ties privately, or altering marquee billing to escape Clause Four, with any breach automatically suspending his Edinburgh rehearsal-floor credentials for 72 hours.",
      "exceptions": [
        "Certified medical vocal absence verified by Claire or Gareth Price",
        "Unanimous five-actor written revision logged in open Equity minutes"
      ],
      "hard_invariants": [
        "Protects Naomi Delgado's permanent above-the-title co-lead sovereignty and Hannah/Callum's Chelsea authorship so Clause Four's financial pressure never reverts the Co-Op into star-hierarchy favoritism or Svengali control"
      ],
      "intensity_driver": "72h_rehearsal_floor_suspension_fired_live_barring_julian_from_may_11_showcase",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_september_lockup_reciprocity_deed, trg_june_15_dual_stage_solvency_covenant",
        "npc_simone: collides with trg_offstage_parity_vow, trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant",
        "npc_naomi: collides with trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant",
        "npc_rafael: collides with trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant",
        "npc_hannah: collides with trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant",
        "npc_callum: collides with trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant",
        "npc_claire: collides with trg_june_15_dual_stage_solvency_covenant",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_september_lockup_reciprocity_deed"
      ]
    },
    {
      "trigger_id": "trg_september_lockup_reciprocity_deed",
      "name": "The September Lock-Up & Open-Stage Reciprocity Deed",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_daniel",
        "npc_whitaker",
        "npc_sir_malcolm",
        "npc_tessa",
        "npc_gareth",
        "npc_moira",
        "npc_alistair"
      ],
      "alert": "TIMER_TICKING (122.25h / 3312.0h)",
      "condition": "Defers Julian's £35,000 and Daniel's £40,000 Royal Court recoupment from late May until September 15, 2027 to clear Edinburgh's charity touring indemnity on three binding reciprocal terms: (1) activates strictly contingent on St. Mark clearing Week 23 >=90.0% Sunday May 2 to thaw Clause Four fees, (2) binds Royal Court to execute Edinburgh's indemnity immediately and host the audited May 11 Open-Stage Transatlantic Craft Showcase for Dr. Fiona Campbell with 100% of net proceeds wired into Barclays escrow, and (3) any trustee leaking confidential Co-Op financials outside registered board minutes automatically voids the September deferral back to late May with mandatory Charity Commission filing.",
      "exceptions": [
        "Certified Royal Court structural force majeure closure",
        "Unanimous written release signed by Julian, Daniel, and Royal Court's Audit Chair"
      ],
      "hard_invariants": [
        "Forbids any secret third-party commercial buyout of Julian's or Daniel's subordinated recoupment notes, preventing Mayfair capital from laundering their sacrifice"
      ],
      "intensity_driver": "condition_one_satisfied_75k_locked_through_september_15_edinburgh_indemnity_ironclad",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_june_15_dual_stage_solvency_covenant",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant",
        "npc_sir_malcolm: collides with trg_transatlantic_coop_guild_charter",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_lead_deputy_rotation_compact",
        "npc_moira: collides with trg_june_15_dual_stage_solvency_covenant",
        "npc_alistair: collides with trg_edinburgh_national_repertoire_crucible, trg_june_15_dual_stage_solvency_covenant"
      ]
    },
    {
      "trigger_id": "trg_june_15_dual_stage_solvency_covenant",
      "name": "The June Fifteenth Dual-Stage Solvency & Anti-Poaching Covenant",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_naomi",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_claire",
        "npc_tessa",
        "npc_martha",
        "npc_daniel",
        "npc_harriet",
        "npc_moira",
        "npc_halvorsen",
        "npc_alistair"
      ],
      "alert": "TIMER_TICKING (0.0h / 720.0h)",
      "condition": "Governs the final 30-day sprint to June 15, 5:00 PM: (a) requires closing £113,500 conflict-free cash/grants (£85,500 base gap + £28,000 local Scottish timber rebuild bypassing Lothian Stage Freight) with zero secret credit lines while St. Mark holds >=90.0% weekly capacity to prevent Clause Four re-freeze and Ronald Weiss cross-default, and (b) enforces a mandatory 72-hour open-ledger disclosure pact across all five leads, stage management, and producers for ANY competing commercial offer from Alistair Finch, Peter Halvorsen, or outside theaters; concealing an outside approach forfeits National Theatre's £60,000 co-commission automatically.",
      "exceptions": [
        "Certified medical withdrawal verified by Equity US or Equity UK",
        "Unanimous five-actor and dual-board written amendment logged in open Equity minutes"
      ],
      "hard_invariants": [
        "Strictly forbids coercive non-competes or guilt-tripping any ensemble member who transparently discloses an outside offer in daylight, testing whether genuine craft and belonging can outlast commercial scale"
      ],
      "intensity_driver": "30_day_113500_wall_vs_halvorsen_triple_scale_kings_theatre_poaching_and_90_3pct_floor",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact, trg_september_lockup_reciprocity_deed",
        "npc_simone: collides with trg_offstage_parity_vow, trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact",
        "npc_naomi: collides with trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact",
        "npc_rafael: collides with trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact",
        "npc_hannah: collides with trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact",
        "npc_callum: collides with trg_edinburgh_national_repertoire_crucible, trg_five_lead_deputy_rotation_compact",
        "npc_claire: collides with trg_five_lead_deputy_rotation_compact",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_september_lockup_reciprocity_deed",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible, trg_september_lockup_reciprocity_deed",
        "npc_moira: collides with trg_september_lockup_reciprocity_deed",
        "npc_alistair: collides with trg_edinburgh_national_repertoire_crucible, trg_september_lockup_reciprocity_deed"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "simone_apartment",
        "emotional": "deeply_settled_unguarded_closeness -> radiant_unarmored_belonging",
        "producer_patience": "thin",
        "knowledge_gained": "Realized Martha Rosen's audited Week 8 Broadway surplus plus subordinated author/director advances and Robert Gallagher's patron backing can close Royal Court's £190K gap",
        "financial_state": "wired_35k_personal_savings_locked_until_may_AND_broadway_director_fees_frozen_to_zero_under_clause_four"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "simone_apartment",
        "age": 28,
        "role": "lead_actress",
        "emotional": "razor_lucid_morning_focus -> deeply_unguarded_luminous_intimacy",
        "artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "celebrated_may_15_lyceum_victory_with_total_adult_parity_on_grove_street",
        "knowledge_gained": "Read Fiona Campbell's strict May 11 zero-director-intervention working-rehearsal condition and Ronald Weiss's refusal to lift his £45K cap",
        "physiological": "healthy -> acute_winter_vocal_fatigue"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "sharp_cornered_financial_anger -> grounded_unsentimental_resolve",
        "knowledge_gained": "Confronted the transatlantic Co-Op openly over his June 10 mortgage colliding with Royal Court's September lock-up demand",
        "cognitive_beliefs": "Realized Dramatists Guild approval protects registered stage pauses and timing beats, not merely spoken lines",
        "social_relational": "deepened_peer_trust_after_julian_gave_him_clean_veto_without_guilt"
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
        "emotional": "sharp_focused_ownership -> stark_conflicted_candor",
        "social_relational": "assumed_week_three_rotating_lead_deputy_gavel_from_hannah_doyle",
        "knowledge_gained": "Disclosed openly under the 72-hour pact that Peter Halvorsen offered him co-lead at King's Theatre plus autumn West End at triple Broadway scale",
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
        "access_security": "open_equity_observer_protocol -> live_producer_and_equity_inspection",
        "physical_condition": "stripped_permanently_to_raw_wooden_boards_and_house_work_lamps"
      }
    },
    "grp_production_equity": {
      "entity_type": "group_or_faction",
      "state": {
        "alert_level": "season_3_midpoint_reversal_113500_30_day_wall_and_halvorsen_return",
        "external_stance": "finch_and_peter_halvorsen_open_kings_theatre_aug_4_four_blocks_from_lyceum_with_lothian_freight_exclusive",
        "resources": "113500_needed_in_30_days_by_june_15_after_28k_lothian_freight_lockout_shock"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "fierce_relieved_focus -> vigilant_margin_alertness",
        "social_relational": "co_founded_permanent_transatlantic_coop_guild_charter_with_tessa_and_both_unions",
        "cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright",
        "knowledge_gained": "Confirmed Barclays cleared £94,500 while flagging St. Mark Week 24 tightening to 90.4%"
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
        "location": "mayfair_london_and_edinburgh",
        "age": 49,
        "role": "kings_theatre_hargrave_director",
        "emotional": "dry_respectful_concession -> razor_analytical_reentry",
        "social_relational": "hired_by_alistair_finch_to_direct_rival_august_edinburgh_premiere",
        "cognitive_beliefs": "Realized Julian and Daniel built an airtight legal wall protecting Act Two pauses"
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
        "emotional": "serene_unsentimental_peer_peace -> crisp_watchful_stewardship",
        "knowledge_gained": "Rejected Lindholm's resignation-for-solvency trap outright after spotting Finch's supervisory takeover clause",
        "social_relational": "reached_hard_won_unsentimental_artistic_peace_with_julian_without_erasing_2023",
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
        "emotional": "profoundly_moved_critical_conviction -> razor_incandescent_anticipation",
        "knowledge_gained": "Compared Finch's slick commercial Duke of York's preview directly against Winter Quarters' devastating bare-boards final preview"
      }
    },
    "npc_naomi": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 31,
        "role": "st_mark_equity_standby",
        "emotional": "sharp_generous_deputy_command -> candid_crossroads_poise",
        "social_relational": "elected_week_one_rotating_lead_deputy_with_locked_4_4_co_lead_parity",
        "knowledge_gained": "Disclosed openly under the 72-hour pact that her Chicago artistic home offered her a fall directing-and-starring residency starting September 1"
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
        "location": "mayfair_connaught_room",
        "age": 54,
        "role": "west_end_commercial_producer",
        "emotional": "dry_triumphant_poise -> sharply_stung_tactical_acceleration",
        "knowledge_gained": "Learned Kenneth Hargrave attended Winter Quarters incognito and knows about the Caledonian Trust exclusion clause"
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
        "emotional": "galvanized_sovereign_ownership -> bristling_territorial_pride",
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
        "emotional": "austere_vindicated_stewardship -> profound_unsentimental_respect",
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
        "emotional": "electrified_investigative_hunt -> razor_unsentimental_prosecution",
        "knowledge_gained": "Received Julian's signed 5 PM resignation contingency and Equity US/UK proof of Lindholm's Beat 59 settlement waiver"
      }
    },
    "npc_harriet": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 42,
        "role": "national_theatre_repertoire_producer",
        "location": "royal_court_boardroom",
        "emotional": "guarded_institutional_scrutiny -> crisp_allied_urgency",
        "knowledge_gained": "Received Daniel's modular deck blueprint and stamped Five-Lead Deputy Compact; confirmed Moira MacLeod flies to London next Friday"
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
        "location": "chelsea_bookshop_cafe",
        "emotional": "firm_principled_restraint -> starkly_shaken_solicitor_candor",
        "knowledge_gained": "Discovered Schedule Four of Finch's executed October license legally permits an August 4-29 King's Theatre Edinburgh preview",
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
        "emotional": "rigid_fiduciary_caution -> crisp_defensive_integrity",
        "knowledge_gained": "Admitted on the record that Alistair Finch's City solicitors delivered an unsolicited Monday creditor-risk memo to his chambers"
      }
    },
    "npc_fiona": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 56,
        "role": "caledonian_arts_trust_chair",
        "location": "royal_court_downstairs",
        "emotional": "cool_forensic_skepticism -> startled_unsentimental_respect",
        "knowledge_gained": "Witnessed Callum, Hannah, and Gareth enforce Julian's automatic 72-hour floor suspension live with zero defensive spin"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Alistair Finch legally booked King's Theatre four blocks from the Lyceum for Aug 4-29 under Schedule Four",
        "Peter Halvorsen is flying in from Chicago to direct it",
        "Lothian Stage Freight's exclusive lock spiked the June 15 gap to £113,500"
      ],
      "falsely_believes": [
        "Peter Halvorsen's threat is strictly press and box-office competition in Scotland"
      ],
      "hides": [
        "Cold, fierce anger hearing Peter Halvorsen's name back in their lives six months after Beat 45"
      ],
      "must_not_know": [
        "That Peter Halvorsen already emailed Claire's Equity desk AND offered Rafael triple Broadway scale to co-lead King's Theatre"
      ],
      "nested_tom": [
        "Simone believes the five leads will lock arms tighter than ever at 4:45 PM"
      ]
    },
    "npc_daniel": {
      "knows": [
        "Barclays cleared £94,500 conflict-free, beating May 15's £90,000 gate by £4,500",
        "St. Mark Week 24 advance sits tight at 90.4% heading into Saturday"
      ],
      "falsely_believes": [
        "The remaining £85,500 before June 15 will stay fixed at £85,500 with no sudden Edinburgh cost spikes"
      ],
      "hides": [
        "Immense quiet relief knowing his $3,500 Brooklyn mortgage bridge actually paid off"
      ],
      "must_not_know": [
        "That Finch's Lothian Stage Freight exclusivity is about to slap £28,000 in sudden Scottish build/haulage costs onto his modular deck Sunday morning"
      ],
      "nested_tom": [
        "Daniel believes Alistair Finch finally lost Edinburgh cleanly"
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
        "He disclosed Peter Halvorsen's triple-scale King's Theatre and autumn Duke of York's offer transparently under the new 72-hour covenant",
        "Nobody is legally allowed to guilt-trip or trap him with a non-compete"
      ],
      "falsely_believes": [
        "Julian might secretly resent him for even reading Halvorsen's agency PDF"
      ],
      "hides": [
        "Deep torn loyalty: triple scale would clear his family's debts in one autumn, yet leaving Simone, Naomi, and this bare-boards brotherhood feels hollow"
      ],
      "must_not_know": [
        "Whether Alistair Finch actually intends to cut his West End billing down behind Halvorsen's back once October opens"
      ],
      "nested_tom": [
        "Rafael believes Simone and Julian's response over the next 72 hours will prove whether their no-cage promise is real"
      ]
    },
    "npc_martha": {
      "knows": [
        "St. Mark closed Week 23 at 93.2%, thawing Clause Four Monday 9:00 AM",
        "Barclays escrow now holds £52,500 vs £90,000 with 13 days left"
      ],
      "falsely_believes": [
        "Ronald Weiss might soften his £45,000 cap once he sees two straight weeks over 91%"
      ],
      "hides": [
        "Huge personal relief knowing her office landlord gets paid Tuesday without touching reserves"
      ],
      "must_not_know": [
        "That Weiss will stay completely rigid at £45,000 tomorrow morning"
      ],
      "nested_tom": [
        "Martha believes Naomi and Simone just proved 4/4 parity is Broadway gold"
      ]
    },
    "npc_greg": {
      "knows": [
        "Every clause of the January Bridge Cure Compact was honored cleanly without discounting or non-competes"
      ],
      "falsely_believes": [
        "His cross-Atlantic coordination with Gareth Price is finished for the winter"
      ],
      "hides": [
        "Deep professional satisfaction watching both Equity unions shut down a billionaire's freeze together"
      ],
      "must_not_know": [
        "That Martha and Tessa will soon invite both unions to co-sign a permanent Transatlantic Co-Op Charter"
      ],
      "nested_tom": [
        "Greg believes Julian proved he can lead without ever needing a private trick again"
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
        "Moira confirmed Fiona Campbell is coming south for May 11 demanding zero director polish",
        "Julian and Daniel are drafting a three-tooth reciprocal deed for Graham Whitaker tomorrow"
      ],
      "falsely_believes": [
        "Julian will have zero trouble keeping his hands completely off the rehearsal floor in front of Fiona Campbell"
      ],
      "hides": [
        "Sharp excitement knowing a Glasgow solicitor will appreciate five actors running a bare stage cleanly"
      ],
      "must_not_know": [
        "That May 10's modular-deck jam will provoke an instinctive human slip from Julian right in front of Fiona Campbell"
      ],
      "nested_tom": [
        "Hannah believes Daniel just built the exact legal trap Whitaker cannot refuse"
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
        "She disclosed her September 1 Chicago directing-and-starring residency cleanly alongside Rafael's disclosure",
        "St. Mark is clinging to 90.3% under Weiss's 30-day Cross-Default Covenant"
      ],
      "falsely_believes": [
        "Her Chicago residency automatically conflicts with August Edinburgh's closing week"
      ],
      "hides": [
        "Fierce pride in being offered artistic leadership in Chicago—paired with genuine love for this Co-Op"
      ],
      "must_not_know": [
        "Whether Simone and Hannah will find a clean schedule bridge letting her finish Edinburgh August 29 and still open Chicago September 1"
      ],
      "nested_tom": [
        "Naomi believes Julian's refusal to build non-compete cages just put the entire theme of this Co-Op on trial"
      ]
    },
    "npc_tessa": {
      "knows": [
        "Winter Quarters closes ten straight sold-out weeks on bare boards tonight",
        "Royal Lyceum and NT's £60K are legally secured"
      ],
      "falsely_believes": [
        "She can finally draw a clean breath Sunday morning before raising the final £85,500"
      ],
      "hides": [
        "Deep quiet joy watching Julian walk out toward Heathrow carrying zero armor"
      ],
      "must_not_know": [
        "That Kenneth Hargrave is about to wake up to Finch's Sunday morning King's Theatre announcement"
      ],
      "nested_tom": [
        "Tessa believes Alistair Finch will now retreat quietly to October West End rehearsals"
      ]
    },
    "npc_alistair": {
      "knows": [
        "Kenneth Hargrave visited Winter Quarters incognito Friday night and heard about Caledonian Arts Trust's exclusion clause",
        "Daniel drafted a modular bare-timber twin-bill deck and all five leads signed an Equity-stamped deputy compact"
      ],
      "falsely_believes": [
        "He can smooth things over with Kenneth Hargrave before Kenneth inspects the Caledonian sponsorship addendum"
      ],
      "hides": [
        "Real alarm that Kenneth could issue a public estate clarification voiding his Scottish sponsor exclusions"
      ],
      "must_not_know": [
        "That Kenneth's Lincoln's Inn solicitor already requested the Caledonian donor schedule directly from the trust"
      ],
      "nested_tom": [
        "Alistair believes leaking St. Mark's Clause Four fee freeze to London trades next week will spook Martha's New York bridge investors fast enough to kill Edinburgh before Kenneth reacts"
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
        "Julian respected his Week 4 Deputy authority immediately and took his 72-hour exile cleanly",
        "He now chairs tomorrow night's live showcase entirely without a director on the floor"
      ],
      "falsely_believes": [
        "Fiona Campbell only stayed because she enjoys watching London drama"
      ],
      "hides": [
        "Fierce pride mixed with sharp responsibility knowing the whole £37,500 race rides on his Week 4 gavel tomorrow"
      ],
      "must_not_know": [
        "That his refusal to flinch today just won half of Fiona Campbell's panel before Tuesday even starts"
      ],
      "nested_tom": [
        "Callum believes Hannah, Simone, Naomi, and Rafael have his back completely for tomorrow night"
      ]
    },
    "npc_sir_malcolm": {
      "knows": [
        "Both Finance and the Co-Op ratified trg_september_lockup_reciprocity_deed cleanly",
        "St. Mark sits at 93.0% cumulative entering the weekend"
      ],
      "falsely_believes": [
        "Clearing £90,000 on May 15 will end Alistair Finch's Edinburgh interference permanently"
      ],
      "hides": [
        "Quiet pride watching his fractured January board vote unite around clean charity law"
      ],
      "must_not_know": [
        "That Finch is about to book King's Theatre four blocks from the Royal Lyceum"
      ],
      "nested_tom": [
        "Sir Malcolm believes Moira MacLeod and Fiona Campbell will be deeply impressed by today's indemnity execution"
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
        "Alistair Finch's Mayfair PR stringer shopped the Clause Four freeze around Fleet Street at lunch",
        "Moira MacLeod's patronage chair forwarded the StageWire link straight to Sir Malcolm Aldridge"
      ],
      "falsely_believes": [
        "Kenneth Hargrave has stayed completely out of London's Edinburgh patronage fight"
      ],
      "hides": [
        "Quiet journalist's itch to investigate Finch's Caledonian Arts Trust exclusivity clauses"
      ],
      "must_not_know": [
        "That Kenneth Hargrave's solicitor just obtained the unauthorized Caledonian sponsorship addendum"
      ],
      "nested_tom": [
        "Owen believes Finch is playing far harder for August Edinburgh than any normal October West End producer should"
      ]
    },
    "npc_harriet": {
      "knows": [
        "National Theatre's £60,000 technical co-commission locks permanently onto the Royal Lyceum once Barclays stamps £94,500 tomorrow"
      ],
      "falsely_believes": [
        "Closing the remaining £85,500 before June 15 will be straightforward once Caledonian's £35K second tranche unlocks"
      ],
      "hides": [
        "Bright relief knowing her South Bank board can no longer pull her £60,000 co-commission"
      ],
      "must_not_know": [
        "That Alistair Finch is about to add £28,000 in unplanned Scottish haulage/build costs while dropping Peter Halvorsen four blocks away"
      ],
      "nested_tom": [
        "Harriet believes Alistair Finch finally ran out of legal road in Scotland"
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
        "His clerk missed Schedule Four's 60-day regional preview clause, making Finch's August Edinburgh run legal",
        "Julian did not blame him or demand he break contract law"
      ],
      "falsely_believes": [
        "He has zero lawful lever left to help the Co-Op against Finch's freight monopoly"
      ],
      "hides": [
        "Deep quiet determination to review every remaining Scottish licensing line with his solicitor Monday morning"
      ],
      "must_not_know": [
        "That Halvorsen is simultaneously trying to poach St. Mark's own cast and stage management"
      ],
      "nested_tom": [
        "Kenneth believes Julian's refusal to scapegoat him today proves who the true adult in London theater is"
      ]
    },
    "npc_whitaker": {
      "knows": [
        "External audit certified £94,500 conflict-free at 4:45 PM bank cutoff"
      ],
      "falsely_believes": [
        "Royal Court's summer Edinburgh risk profile is now stably contained"
      ],
      "hides": [
        "Genuine warmth offering Julian a Threadneedle Street Scotch"
      ],
      "must_not_know": [
        "That Alistair Finch already locked King's Theatre four blocks from the Royal Lyceum"
      ],
      "nested_tom": [
        "Whitaker believes Julian Kaczmarek earned every inch of Sir Malcolm's trust"
      ]
    },
    "npc_fiona": {
      "knows": [
        "Caledonian's £26,500 First-Tranche grant clears Barclays tomorrow pushing escrow to £94,500",
        "Her second £35,000 tranche requires full June 15 solvency plus Scottish technical crew in Edinburgh"
      ],
      "falsely_believes": [
        "Lothian Stage Freight and standard Edinburgh deck contractors will be freely available to hire next week"
      ],
      "hides": [
        "Warm satisfaction watching Julian treat her tough Scottish-crew rider with instant respect instead of haggling"
      ],
      "must_not_know": [
        "That Alistair Finch already signed an exclusive August lock-up with Lothian Stage Freight"
      ],
      "nested_tom": [
        "Fiona believes this Co-Op has a genuine fighting chance to take August Edinburgh cleanly"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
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
    },
    {
      "chunk_index": 10,
      "beat_range": "113-128",
      "time_span": "2027-01-15T16:02:00Z -> 2027-03-14T21:15:00Z (58d 5h 13m across 16 sequential beats)",
      "summary": "With fifty minutes until Royal Court's 4:45 PM escrow cutoff, Julian fuses Martha's Manhattan motion with an open Co-Op Bond before Sunday Times reporter Owen Pritchard, emptying £35,000 of his own savings; when court clearing delays until Monday, Tessa permanently slashes £13,000 of scenic design to raw boards and Hannah Doyle stakes £15,000 under Equity UK escrow to clear 4:43 PM verification and win a tense 7-2 roll call rejecting Zurich permanently. Judge Halpern lifts Lindholm's bad-faith freeze Monday as Greg Okafor certifies St. Mark's 95.3% January close. Through bare-boards tech friction, Hannah and Callum invent Winter Quarters' sideways-chair staging hands-off; Naomi Delgado claims permanent Broadway co-lead billing at 94.8% advance as Simone departs for Montreal after a Grove Street dawn reckoning. Winter Quarters opens March 5 to five-star sellouts and unsentimental peer peace with Hannah, retiring all seven Season 2 operational triggers while launching Season 3's Transatlantic Co-Op Charter and Edinburgh Twin-Bill Crucible beneath twin 9:15 PM ghost lights."
    },
    {
      "chunk_index": 11,
      "beat_range": "129-144",
      "time_span": "2027-04-05T14:30:00Z -> 2027-04-27T14:00:00Z (21d 23h 30m across 16 sequential beats)",
      "summary": "Three weeks after Season 2's twin ghost lights, post-Easter softness drops St. Mark to 89.4% and 89.1%, firing Clause Four live to freeze Julian's and Martha's fees while Julian's £35,000 savings stay locked in Chelsea until May. On Beat 1's worn white spike tape, Hannah checks Julian via his corner-signed notebook as all five leads ratify trg_five_lead_deputy_rotation_compact locking a 4/4 split and rotating deputies. After Simone wraps Montreal, Grove Street homecoming parity kills Martha's midnight six-evening blitz, and Naomi and Simone forge a shared six-inch Edinburgh pivot hands-off. When Alistair Finch pulls £85,000 in Hargrave grants and bids £150,000 for Edinburgh's Royal Lyceum, Julian co-drafts trg_lyceum_slot_solvency_escrow_gate with Moira MacLeod and Harriet Benton. Kenneth Hargrave's estate letter suspends Finch's Caledonian veto as St. Mark hits 91.8%, yet Finch mobilizes Royal Court's dissenting Finance trustees into a September lock-up demand, stranding escrow £42,000 short with 18 days to May 15."
    },
    {
      "chunk_index": 12,
      "beat_range": "145-160",
      "time_span": "2027-04-27T14:45:00Z -> 2027-05-16T20:45:00Z (19d 6h 00m across 16 sequential beats)",
      "summary": "Facing an 18-day £42,000 May 15 shortfall and Royal Court's September recoupment demand, Julian gives Daniel a guilt-free exit on his June mortgage and co-drafts trg_september_lockup_reciprocity_deed with fiduciary trustee Graham Whitaker, locking £75,000 until September 15 with an anti-leak snapback to release Edinburgh's indemnity. St. Mark smashes Week 23 at 93.2%, thawing Clause Four and adding £4,500 surplus. After Rafael solves an 82-second modular deck shift with Callum, a jammed timber pin triggers Julian's off-mic slip before Caledonian Chair Dr. Fiona Campbell, firing his 72-hour floor suspension live. Watching May 11's director-free £15,500 showcase behind gallery glass wins Fiona's £26,500 First-Tranche grant, clearing £94,500 at Barclays to lock the Royal Lyceum and NT's £60K on May 15. Hours after Grove Street's celebration, Alistair Finch legally books King's Theatre four blocks away with Peter Halvorsen and locks Lothian Stage Freight, spiking June 15's 30-day wall to £113,500 as St. Mark hits 90.3%, prompting trg_june_15_dual_stage_solvency_covenant and Rafael's and Naomi's stark outside-offer disclosures."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 155,
      "timestamp": "2027-05-13T10:00:00Z",
      "scene_title": "Caledonian's First Tranche: Twenty-Six Five",
      "player_input": "Thirty-nine hours later on Thursday morning, May 13, at 11:00 AM BST inside Royal Court's upstairs boardroom, keeping cleanly off the downstairs rehearsal stage with five hours still left on my seventy-two-hour floor suspension, I sit beside Tessa Byrne, Daniel, Hannah Doyle, Callum Reid, Gareth Price, Moira MacLeod, and Harriet Benton as Caledonian Arts Trust chair Dr. Fiona Campbell opens her leather folio across the oak. When Fiona bluntly informs us she is NOT restoring Alistair Finch's blocked eighty-five thousand pounds in one sentimental lump sum, yet awards a verified twenty-six-thousand-five-hundred-pound First-Tranche Scottish Repertory Grant wired immediately into Barclays ahead of tomorrow's clearing, specifically citing Monday's honest floor suspension and Tuesday's director-free showcase, while gating her remaining thirty-five thousand pounds strictly on June fifteenth's full two hundred forty thousand AND hiring Scottish local technical crew in Edinburgh, I meet her cool Glasgow gaze without asking for one extra penny: \"Twenty-six thousand five hundred pounds wired cleanly before Friday clearing puts Barclays at ninety-four thousand five hundred against May fifteenth's ninety-thousand-pound Lyceum gate, Dr. Campbell, with zero secret loans and zero deferred cast wages. Thank you for not giving us easy charity money, because gating your second thirty-five-thousand-pound tranche on June fifteenth's full two hundred forty thousand AND union Scottish technical crew keeps our Co-Op honest in Edinburgh. Tessa, send Barclays' clearing wire instructions right now, and Callum, at four-thirty-two PM today when my seventy-two hours run out cleanly, you decide whether I earn my floor pass back for Saturday's final Chelsea curtain.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - LATE MORNING\n\n11:00 AM BST. Bright London daylight fills the oak table. Dr. Fiona Campbell opens a crisp navy folio opposite Julian, Tessa, Daniel, Hannah Doyle, Callum Reid, Gareth Price, Moira MacLeod, and Harriet Benton.\n\nFIONA\nLet us dispense with suspense, Tessa and Julian. Alistair Finch's unauthorized Clause Seven-C addendum disgusted our trustees, yet Caledonian Arts Trust does not write eighty-five-thousand-pound sympathy cheques to punish West End producers. My sub-committee voted at nine AM strictly on what I witnessed in your stalls Monday afternoon and Tuesday evening: an ensemble bold enough to suspend its own director for seventy-two hours, a director honest enough to walk upstairs without hiring lawyers, and eighty-two seconds of raw stagecraft that did not need a single velvet drape.\n\nFiona slides a stamped Scottish grant authorization squarely across the oak to Tessa Byrne.\n\nFIONA\nCaledonian Arts Trust authorizes a verified twenty-six-thousand-five-hundred-pound First-Tranche Scottish Repertory Touring Grant, wiring directly to Royal Court's Barclays escrow desk today so it clears before Friday's bank cutoff. Our remaining thirty-five thousand pounds stays locked strictly contingent on two hard June fifteenth proofs: full two-hundred-forty-thousand-pound Co-Op solvency, AND contracted Scottish local technical crew on the Royal Lyceum deck.\n\nHARRIET\nSixty-eight thousand plus twenty-six thousand five hundred equals ninety-four thousand five hundred pounds! Clear that wire at Barclays tomorrow afternoon, Tessa, and National Theatre's sixty thousand locks permanently onto the Royal Lyceum!\n\nJULIAN\nTwenty-six thousand five hundred pounds wired cleanly before Friday clearing puts Barclays at ninety-four thousand five hundred against May fifteenth's ninety-thousand-pound Lyceum gate, Dr. Campbell, with zero secret loans and zero deferred cast wages. Thank you for not giving us easy charity money, because gating your second thirty-five-thousand-pound tranche on June fifteenth's full two hundred forty thousand AND union Scottish technical crew keeps our Co-Op honest in Edinburgh. Tessa, send Barclays' clearing wire instructions right now, and Callum, at four-thirty-two PM today when my seventy-two hours run out cleanly, you decide whether I earn my floor pass back for Saturday's final Chelsea curtain.\n\nCallum Reid grins dryly across the oak, pulling Julian's red floor lanyard halfway out of his jacket pocket.\n\nCALLUM\nFour-thirty-two PM sharp, Julian, not four-thirty-one. And bring biscuits for the carpenter who planed our locking pin.\n\nMOIRA\nWait until Barclays stamps ninety-four thousand five hundred Friday afternoon, everybody. Saturday at five PM sharp I sign the Royal Lyceum lock in permanent Edinburgh ink."
    },
    {
      "beat_id": 156,
      "timestamp": "2027-05-14T15:45:00Z",
      "scene_title": "Ninety-Four Thousand Five Hundred Cleared",
      "player_input": "Thirty hours later on Friday afternoon, May 14, at 4:45 PM BST back in Royal Court's oak boardroom with my returned floor pass resting cleanly on my lapel after Callum lifted my seventy-two-hour exile yesterday afternoon, I stand beside Tessa Byrne, Daniel, Hannah Doyle, Callum Reid, Gareth Price, Sir Malcolm Aldridge, and Graham Whitaker as Royal Court's external auditor refreshes the Barclays escrow ledger at UK banking cutoff while Martha Rosen and Greg Okafor watch live from Manhattan. Seeing ninety-four thousand five hundred conflict-free pounds stamp cleared in black ink ahead of tomorrow's five PM Edinburgh deadline, even as Martha warns quietly from New York that Week Twenty-Four Broadway advance tightened to ninety-point-four percent ahead of summer competition, I keep both feet planted on the exact math ahead: \"Ninety-four thousand five hundred pounds cleared at Barclays before banking cutoff, Graham and Sir Malcolm, every single pound verified conflict-free with zero secret loans, zero deferred wages, and zero billionaire bailouts. Tomorrow at four-fifty PM Moira MacLeod and Harriet Benton certify the May fifteenth gate closed, locking the Royal Lyceum and sixty thousand pounds of National Theatre co-commission so our tally hits one hundred fifty-four thousand five hundred. Nobody gets drunk tonight: we still owe eighty-five thousand five hundred clean pounds by June fifteenth, and Martha just told us Week Twenty-Four on Broadway sits at ninety-point-four percent. Close Winter Quarters' final Chelsea matinee and evening tomorrow with everything you own, Hannah and Callum; after five PM certification I catch the seven o'clock Heathrow jet straight back to Simone and St. Mark.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - LATE AFTERNOON\n\n4:45 PM BST. Rain clears off Chelsea roofs. Royal Court's senior auditor refreshes the Barclays escrow ledger reading £94,500.00 CLEARED beside Sir Malcolm, Graham Whitaker, Tessa, Daniel, Hannah Doyle, Callum Reid, Gareth Price, and Julian while Martha and Greg Okafor watch from Manhattan.\n\nWHITAKER\nFour-forty-five PM bank cutoff. Forty-eight thousand opening escrow, four thousand five hundred Broadway Week Twenty-Three surplus, fifteen thousand five hundred May eleventh showcase receipts, and twenty-six thousand five hundred Caledonian Arts Trust First-Tranche grant: ninety-four thousand five hundred pounds cleared conflict-free. External audit certifies May fifteenth satisfied four thousand five hundred pounds to the good, Sir Malcolm.\n\nGraham Whitaker caps his fountain pen cleanly and slides one dry nod across the oak directly at Julian.\n\nWHITAKER\nI owe you a proper Scotch next time you pass Threadneedle Street, Mr. Kaczmarek. Not one charity rule bent, and not one leak out of this room.\n\nMARTHA (ON SCREEN)\nCelebrate for ninety seconds, London, then hear New York's weather report: St. Mark Week Twenty-Four advance tightened to ninety-point-four percent heading into tomorrow's two-show day as summer revivals open down Forty-Fifth Street. Ronald Weiss rang at ten AM reminding me Clause Four snaps straight back shut if Broadway slips under ninety again!\n\nJULIAN\nNinety-four thousand five hundred pounds cleared at Barclays before banking cutoff, Graham and Sir Malcolm, every single pound verified conflict-free with zero secret loans, zero deferred wages, and zero billionaire bailouts. Tomorrow at four-fifty PM Moira MacLeod and Harriet Benton certify the May fifteenth gate closed, locking the Royal Lyceum and sixty thousand pounds of National Theatre co-commission so our tally hits one hundred fifty-four thousand five hundred. Nobody gets drunk tonight: we still owe eighty-five thousand five hundred clean pounds by June fifteenth, and Martha just told us Week Twenty-Four on Broadway sits at ninety-point-four percent. Close Winter Quarters' final Chelsea matinee and evening tomorrow with everything you own, Hannah and Callum; after five PM certification I catch the seven o'clock Heathrow jet straight back to Simone and St. Mark.\n\nHANNAH\nTen straight weeks sold one hundred percent solid on bare timber, and tomorrow night Sloane Square bows out clean. Go catch your plane tomorrow, Julian; we will bring the sideways chair north to Edinburgh.\n\nDANIEL\nEighty-five thousand five hundred left in thirty-one days, plus Fiona Campbell's thirty-five-thousand-pound second tranche waiting on June fifteenth. For the first time since April, the math actually breathes."
    },
    {
      "beat_id": 157,
      "timestamp": "2027-05-15T15:50:00Z",
      "scene_title": "Ten Minutes to Five: The Lyceum Locks",
      "player_input": "Twenty-four hours later on Saturday afternoon, May 15, at 4:50 PM BST inside Royal Court's sunlit boardroom ten minutes ahead of our five o'clock cutoff, duffel packed by the oak doorway for my seven PM Heathrow jet back to New York, I stand beside Tessa Byrne, Daniel, Hannah Doyle, Callum Reid, Gareth Price, Sir Malcolm Aldridge, and Graham Whitaker as Moira MacLeod in Edinburgh and Harriet Benton at South Bank join St. Mark's company live on screen to certify ninety-four thousand five hundred cleared Barclays pounds against May fifteenth's ninety-thousand-pound Lyceum gate. Watching Moira stamp our Royal Lyceum August slot permanent, Harriet lock National Theatre's sixty thousand pounds alongside it, and Callum Reid pass the rotating deputy gavel to Simone Baptiste for Week Five, I let one quiet, unhurried smile cross my face before heading for the Heathrow cab: \"Ten minutes to five on May fifteenth, Moira and Harriet: ninety-four thousand five hundred pounds verified conflict-free in Barclays escrow, zero secret debt, zero deferred cast payroll, and zero billionaire equity. Stamp the May Fifteenth Lyceum Gate fulfilled and retired on open union minutes, Gareth and Greg. The six-hundred-fifty-seat Royal Lyceum is locked for August, Harriet's sixty-thousand-pound National Theatre co-commission stands permanent, and one hundred fifty-four thousand five hundred pounds sit audited toward June fifteenth's two-hundred-forty-thousand wall, leaving eighty-five thousand five hundred clean pounds in thirty-one days. Week Four closes cleanly, Callum; Monday morning Simone Baptiste takes the Week Five gavel completing our first full five-lead rotation. Break legs on your closing Chelsea night, London; Simone, leave the hall lamp low on Grove Street, my plane touches JFK at nine-fifty tonight.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - LATE AFTERNOON\n\n4:50 PM BST. Golden May sunlight crosses dark oak and Julian's packed canvas duffel by the door. Julian, Tessa, Daniel, Hannah, Callum, Gareth, Sir Malcolm, and Graham Whitaker face Moira MacLeod, Harriet Benton, and St. Mark's cast live on screen.\n\nMOIRA (ON SCREEN)\nFour-fifty-one PM, May fifteenth. Barclays escrow verified at ninety-four thousand five hundred pounds conflict-free against ninety thousand required, plus our patronage audit closed with Kenneth Hargrave's clarification letter on permanent file. I hereby certify the May Fifteenth Lyceum Gate fulfilled cleanly and retired! The Royal Lyceum prime evening slot belongs to your Co-Op twin-bill for August twenty-twenty-seven!\n\nHARRIET (ON SCREEN)\nAnd South Bank countersigns at four-fifty-two PM! National Theatre's sixty-thousand-pound technical co-commission is permanently locked onto the Royal Lyceum deck! One hundred fifty-four thousand five hundred secured, eighty-five thousand five hundred remaining before June fifteenth!\n\nJULIAN\nTen minutes to five on May fifteenth, Moira and Harriet: ninety-four thousand five hundred pounds verified conflict-free in Barclays escrow, zero secret debt, zero deferred cast payroll, and zero billionaire equity. Stamp the May Fifteenth Lyceum Gate fulfilled and retired on open union minutes, Gareth and Greg. The six-hundred-fifty-seat Royal Lyceum is locked for August, Harriet's sixty-thousand-pound National Theatre co-commission stands permanent, and one hundred fifty-four thousand five hundred pounds sit audited toward June fifteenth's two-hundred-forty-thousand wall, leaving eighty-five thousand five hundred clean pounds in thirty-one days. Week Four closes cleanly, Callum; Monday morning Simone Baptiste takes the Week Five gavel completing our first full five-lead rotation. Break legs on your closing Chelsea night, London; Simone, leave the hall lamp low on Grove Street, my plane touches JFK at nine-fifty tonight.\n\nCALLUM\nWeek Four Deputy closed clean, Simone! Your gavel Monday morning, and not one sticking timber pin left on my conscience!\n\nSIMONE (ON SCREEN)\nGavel accepted, Callum! Naomi takes tonight's St. Mark curtain, I finish Saturday evening bows at ten-twenty, and the amber lamp stays low on Grove Street, Julian. Fly safe.\n\nTESSA\nEighteen days ago we stood forty-two thousand pounds short staring down Mayfair. Tonight Royal Court closes Winter Quarters sold out to the last seat, and Scotland is real. Go catch your plane, Julian."
    },
    {
      "beat_id": 158,
      "timestamp": "2027-05-16T03:15:00Z",
      "scene_title": "Midnight Off Terminal Five",
      "player_input": "Eleven and a half hours later on Saturday night, May 15, at 11:15 PM EDT inside Simone's quiet fourth-floor Grove Street walk-up, straight off the Heathrow jet from JFK twenty minutes after Simone returned from her Saturday night curtain at St. Mark, I drop my canvas duffel beside the radiator, switch my phone completely off inside my coat pocket, and set her Beat Sixty-Four spare brass key neatly on the sill beside one low amber lamp. Crossing into the warm hush where Simone leans against the doorframe in a dark silk robe with her hair pinned loosely off her neck, I leave every London bank sheet outside the deadbolt and answer her bright, unhurried smile straight: \"Phone powered completely off, ninety-four thousand five hundred stamped in Edinburgh ink, and Callum swearing Monday morning belongs strictly to Deputy Baptiste. Still, none of that is why I sprinted across Terminal Five to catch the seven o'clock plane instead of sleeping in Chelsea. Spending six days watching you shine on a stage monitor from five time zones away reminded me how loud a quiet room feels without you in it. Come out of that doorway and let me hold you properly, Simone.\"",
      "clean_script": "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT\n\n11:15 PM EDT. Warm May air stirs sheer curtains above quiet West Village brick. One low amber lamp glows beside Simone's brass key on the wooden sill. Julian switches his phone completely dark inside his coat as Simone steps smoothly out of the bedroom doorway in a deep plum silk robe.\n\nJULIAN\nPhone powered completely off, ninety-four thousand five hundred stamped in Edinburgh ink, and Callum swearing Monday morning belongs strictly to Deputy Baptiste. Still, none of that is why I sprinted across Terminal Five to catch the seven o'clock plane instead of sleeping in Chelsea. Spending six days watching you shine on a stage monitor from five time zones away reminded me how loud a quiet room feels without you in it. Come out of that doorway and let me hold you properly, Simone.\n\nSimone laughs softly, warm and unmasked, crossing the wood floor straight into his chest as both hands slide gently behind his neck.\n\nSIMONE\nLook at you flying straight off Heathrow into my living room without a single ledger in your coat, after accepting a seventy-two-hour suspension in front of Scotland's toughest solicitor without blinking once. You really did bury that brass lighter for keeps, Julian. Tonight belongs to nobody on Forty-Fourth Street and nobody in Edinburgh.\n\nShe tilts her face slowly to his, lips parting warm beneath his unhurried kiss. Julian's palms glide down the smooth silk along her back and waist, drawing her flush against him as warm breath mingles slow and quiet between them.\n\nSIMONE\nStay slow right here. Let me feel your mouth on my throat instead of watching you across an ocean.\n\nHis lips move softly along her jawline to the heated hollow below her ear and down across her smooth collarbone as her fingers ease his wool overshirt gently off his shoulders, warm skin meeting warm skin without rush or performance.\n\nSIMONE\nRight there, Julian. Just your hands warm on me until Sunday wakes up. Come to bed with me.\n\nShe slips the plum silk tie loose with unhurried ease, kissing him deep once more in the warm amber glow before guiding him quietly past the wooden doorframe and clicking the lamp dark.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 159,
      "timestamp": "2027-05-16T14:15:00Z",
      "scene_title": "Sunday Morning: King's Theatre and Peter Halvorsen",
      "player_input": "Cutting eleven hours past the fade-to-black into bright Sunday morning light, May 16, at 10:15 AM EDT inside Simone's Grove Street kitchen, the instant I power my phone back on beside two stoneware mugs of black coffee, Sunday's front page detonates across both continents: Owen Pritchard's London Sunday Times lead and Nadia Osei's New York Times alert arrive straight beneath Tessa Byrne, Moira MacLeod, and a deeply shaken Kenneth Hargrave calling live on speaker. Listening coldly as Kenneth admits his clerk missed a sixty-day regional out-of-town preview rider making Alistair Finch's August fourth King's Theatre Edinburgh premiere four blocks from our Royal Lyceum one hundred percent legal, Tessa confirms Finch hired Peter Halvorsen out of Chicago to direct it, and Moira warns Finch's exclusive retainer with Lothian Stage Freight just added twenty-eight thousand pounds to our Scottish build and freight bill, pushing our thirty-day June fifteenth wall from eighty-five thousand five hundred straight up to one hundred thirteen thousand five hundred, I set my mug down flat beside Simone's steady hand without blaming Kenneth for one second: \"Stop apologizing, Kenneth; you told us three weeks ago you honor executed black ink, and Alistair Finch just proved he reads contracts better than he runs donor trusts. Hear the whole Midpoint board cleanly across London and Edinburgh: Peter Halvorsen flying in from Chicago to open Martin Hargrave four blocks from our Royal Lyceum on August fourth is not a vanity stunt, it is a thirty-day capital siege. Locking Lothian Stage Freight exclusive slams twenty-eight thousand pounds onto Daniel's modular deck, turning eighty-five thousand five hundred into one hundred thirteen thousand five hundred due June fifteenth while risking Fiona Campbell's Scottish-crew tranche. Convene all five leads, Martha, Harriet, and both Equity unions in St. Mark's mezzanine at four-forty-five right after today's Week Twenty-Four matinee, Tessa; we answer Halvorsen and Finch on one open ledger before six o'clock.\"",
      "clean_script": "INT. SIMONE'S GROVE STREET WALK-UP - KITCHEN - MORNING\n\nFADE IN.\n\n10:15 AM EDT. Harsh Sunday sun crosses two steaming coffee mugs. Julian's newly powered phone explodes with Owen Pritchard's Sunday Times front page and Nadia Osei's alert as Tessa, Moira MacLeod, and Kenneth Hargrave cut in live on speaker beside Simone.\n\nKENNETH (V.O.)\nI owe you the unvarnished legal truth before noon, Julian and Tessa. My clerk just verified Schedule Four of Alistair Finch's executed October license: a sixty-day regional out-of-town preview clause I missed entirely. Opening his Hargrave Centenary Premiere at Edinburgh's thirteen-hundred-seat King's Theatre on August fourth, four blocks from your Royal Lyceum, is completely legal. I cannot enjoin him.\n\nTESSA (V.O.)\nAnd read Owen Pritchard's second paragraph, Julian: Alistair Finch just flew Peter Halvorsen in from Chicago to direct it! Your old November Broadway shadow is staging a thirteen-hundred-seat West End spectacle four blocks down Lothian Road against our bare boards!\n\nMOIRA (V.O.)\nWorse than Halvorsen's headline, Julian: Finch signed an exclusive August haulage and rigging lock with Lothian Stage Freight Friday afternoon! Losing Edinburgh's primary theatrical haulier slaps twenty-eight thousand pounds in unplanned local Scottish timber-build and rigging costs straight onto Daniel's modular deck, jumping your thirty-day June fifteenth gap from eighty-five thousand five hundred to one hundred thirteen thousand five hundred AND threatening Fiona Campbell's Scottish-crew grant condition!\n\nSimone sets her mug quietly beside Julian's hand, her dark eyes icy, clear, and wholly steady.\n\nSIMONE\nPeter Halvorsen at King's Theatre, Lothian Stage Freight locked out, and twenty-eight thousand slammed onto our deck twelve hours after May fifteenth cleared. Alistair Finch really waited for us to exhale.\n\nJULIAN\nStop apologizing, Kenneth; you told us three weeks ago you honor executed black ink, and Alistair Finch just proved he reads contracts better than he runs donor trusts. Hear the whole Midpoint board cleanly across London and Edinburgh: Peter Halvorsen flying in from Chicago to open Martin Hargrave four blocks from our Royal Lyceum on August fourth is not a vanity stunt, it is a thirty-day capital siege. Locking Lothian Stage Freight exclusive slams twenty-eight thousand pounds onto Daniel's modular deck, turning eighty-five thousand five hundred into one hundred thirteen thousand five hundred due June fifteenth while risking Fiona Campbell's Scottish-crew tranche. Convene all five leads, Martha, Harriet, and both Equity unions in St. Mark's mezzanine at four-forty-five right after today's Week Twenty-Four matinee, Tessa; we answer Halvorsen and Finch on one open ledger before six o'clock.\n\nTESSA (V.O.)\nFour-forty-five New York, nine-forty-five London. Brace yourself, Julian: Martha just texted that Ronald Weiss already read the Sunday Times."
    },
    {
      "beat_id": 160,
      "timestamp": "2027-05-16T20:45:00Z",
      "scene_title": "Triple Scale in Daylight",
      "player_input": "Six and a half hours later on Sunday afternoon, May 16, at 4:45 PM EDT around St. Mark's walnut mezzanine table right after Broadway's matinee bows, sitting beside Simone, Naomi Delgado, Rafael, Martha Rosen, Claire, and Greg Okafor linked live to Tessa Byrne, Hannah Doyle, Callum Reid, Daniel, Gareth Price, Sir Malcolm, Moira MacLeod, and Harriet Benton, I absorb the second half of Alistair Finch's Midpoint pincer without flinching: Greg certifies Week Twenty-Four at a razor-thin ninety-point-three percent just three-tenths above Clause Four as Ronald Weiss slaps a thirty-day June fifteenth Cross-Default Covenant onto Martha's desk, and Claire reads aloud an ice-polite, completely legal open email from Peter Halvorsen offering double West End scale for August Edinburgh stage management if our Co-Op misses June fifteenth. Refusing both panic and coercive non-competes, I lay our June Fifteenth Dual-Stage Solvency and Anti-Poaching Covenant squarely into both union books across all four cities: \"Nobody panics, and nobody writes a single non-compete cage, because cages are how Arthur Lindholm and Alistair Finch think. Stamp this June Fifteenth Dual-Stage Solvency and Anti-Poaching Covenant across both unions right now. One: thirty days to close one hundred thirteen thousand five hundred conflict-free pounds, covering our eighty-five thousand five hundred gap plus Daniel's twenty-eight-thousand-pound local Scottish timber rebuild bypassing Lothian Stage Freight, while St. Mark holds ninety-point-zero weekly so Clause Four never re-freezes my fees while my savings sit locked until September. Two: every lead, stage manager, and producer logs ANY competing offer from Alistair Finch, Peter Halvorsen, or outside venues inside seventy-two hours in open daylight; hiding a competing offer voids Harriet's sixty-thousand-pound co-commission automatically, while zero member gets guilt-tripped for telling the truth. Countersign with Simone stepping into Week Five Deputy tomorrow, and put every card on this table right now.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - LATE AFTERNOON\n\n4:45 PM EDT. Low amber glare fills the mezzanine. Julian, Simone, Naomi Delgado, Rafael, Martha, Claire, and Greg Okafor face Royal Court, Edinburgh, and South Bank across the wide screen.\n\nGREG\nWeek Twenty-Four audited close: ninety-point-three percent. Three-tenths clear of Clause Four as summer competition opens. Martha also logged a formal thirty-day Cross-Default Covenant from Ronald Weiss warning his forty-five-thousand escrow pulls if St. Mark slips below ninety again.\n\nClaire slides a printed email neatly across the walnut, voice cool and crisp.\n\nCLAIRE\nAnd read what landed cleanly on my official Equity desk at two PM from Peter Halvorsen himself, zero secrecy, totally legal: double West End scale for August Edinburgh production stage management at King's Theatre if our Co-Op misses June fifteenth. He is not sneaking behind curtains anymore, Julian; he is pricing our loyalty in daylight.\n\nJULIAN\nNobody panics, and nobody writes a single non-compete cage, because cages are how Arthur Lindholm and Alistair Finch think. Stamp this June Fifteenth Dual-Stage Solvency and Anti-Poaching Covenant across both unions right now. One: thirty days to close one hundred thirteen thousand five hundred conflict-free pounds, covering our eighty-five thousand five hundred gap plus Daniel's twenty-eight-thousand-pound local Scottish timber rebuild bypassing Lothian Stage Freight, while St. Mark holds ninety-point-zero weekly so Clause Four never re-freezes my fees while my savings sit locked until September. Two: every lead, stage manager, and producer logs ANY competing offer from Alistair Finch, Peter Halvorsen, or outside venues inside seventy-two hours in open daylight; hiding a competing offer voids Harriet's sixty-thousand-pound co-commission automatically, while zero member gets guilt-tripped for telling the truth. Countersign with Simone stepping into Week Five Deputy tomorrow, and put every card on this table right now.\n\nHarriet Benton and Gareth Price countersign cleanly on screen as Simone signs beside Greg Okafor.\n\nHARRIET (ON SCREEN)\nNational Theatre countersigns at nine-fifty-one London time. Exceptions strictly certified medical withdrawal or unanimous five-actor and dual-board written amendment. One hidden side-deal voids our sixty thousand automatically.\n\nBefore the ink dries, Rafael lifts one steady hand off the walnut table, meeting Julian's and Simone's eyes with stark, unblinking candor.\n\nRAFAEL\nThen take my seventy-two-hour disclosure right now in daylight, everybody. Peter Halvorsen did not stop at Claire. At eleven AM his London office offered me the co-lead at King's Theatre plus an autumn Duke of York's West End transfer at triple Broadway scale.\n\nDead stillness settles over all four rooms. Beside Rafael, Naomi Delgado sets her folded envelope cleanly onto the walnut grain without looking away.\n\nNAOMI\nAnd since we are putting every card in daylight before six o'clock, Julian: my old Chicago storefront home just offered me their fall directing-and-starring residency starting September first. Thirty days, one hundred thirteen thousand five hundred pounds, ninety-point-three percent on Broadway, and Peter Halvorsen sitting four blocks away in Scotland. Your move, Deputy Baptiste. Your move, Julian.\n\nFADE OUT."
    }
  ]
}
```

---

## 3. Season 3 Act III Launchpad Brief (Chunk 13: Beats 161-176 — *The Thirty-Day Crucible & Peter Halvorsen in Daylight*)

### Season 3 Act II Settled Ledger (Beats 145-160 — Closed & Irreversible)
1. **The September Lock-Up & Reciprocity Deed (`trg_september_lockup_reciprocity_deed`, Planted Beat 148):** Royal Court Finance Trustee **Graham Whitaker (61)** (honest, rigid Beat 115 chartered accountant nudged by Finch's City solicitors, Beat 146) agreed to clear Edinburgh's charity indemnity after Julian gave Daniel a guilt-free exit on his June 10 Brooklyn mortgage ($3,500 90-day bridge, Beat 147) and co-drafted a three-tooth reciprocal deed locking Julian's £35K and Daniel's £40K until **September 15, 2027** contingent on Week 23 thawing Clause Four, hosting May 11's showcase, and voiding back to late May if any trustee leaks Co-Op financials outside board minutes.
2. **Clause Four Thawed & May 15 Gate Cleared + Retired (`trg_lyceum_slot_solvency_escrow_gate` -> `expired`):** St. Mark smashed Week 23 at **93.2%** under 4/4 parity (Beat 149), thawing Clause Four (91.8% + 93.2%) and adding **£4,500** surplus (£52,500). When Daniel's modular deck pin jammed on May 10 before Caledonian Arts Trust Chair **Dr. Fiona Campbell (56)**, Julian slipped off-mic onto Week 4 Deputy Callum Reid's floor—firing `trg_five_lead_deputy_rotation_compact`'s **72-hour floor suspension LIVE** (Beat 153)! Julian surrendered his floor lanyard without appeal and watched the director-free May 11 showcase from behind gallery glass (**+£15,500 -> £68,000**, Beat 154). Impressed by real governance teeth, Fiona Campbell awarded a **£26,500 First-Tranche Scottish Grant** (gating her remaining £35K on June 15 solvency + Scottish technical crew, Beat 155). Barclays cleared **£94,500** Friday May 14 (Beat 156); Saturday May 15 at 4:51 PM, Moira MacLeod explicitly retired `trg_lyceum_slot_solvency_escrow_gate`, permanently locking the **650-seat Royal Lyceum** and **Harriet Benton's £60,000 NT co-commission** (£154,500 committed, Beat 157).
3. **Season 3 Midpoint Reversal & New Trigger #2 (`trg_june_15_dual_stage_solvency_covenant`, Beats 159-160):** Twelve hours after Beat 158's Grove Street celebration, Alistair Finch lawfully exercised an overlooked Schedule Four 60-day regional preview rider in Kenneth Hargrave's October license to book Edinburgh's **1,300-seat King's Theatre** (4 blocks from the Royal Lyceum, Aug 4-29), hired Season 1's **Peter Halvorsen** from Chicago to direct it, and locked **Lothian Stage Freight** exclusively—slapping **£28,000** onto the Co-Op's Scottish build and spiking the 30-day June 15 gap from £85,500 to **£113,500** (colliding with Fiona Campbell's Scottish-crew rider, Beat 159). Hours later (Beat 160), St. Mark scraped **90.3%** under Ronald Weiss's 30-day Cross-Default Covenant and Halvorsen openly emailed Claire double West End scale. Refusing non-compete cages, Julian planted `trg_june_15_dual_stage_solvency_covenant` (30-day £113,500 solvency + weekly >=90% Broadway + 72-hour open disclosure on pain of forfeiting NT's £60K)—prompting **Rafael** to immediately disclose Halvorsen's **triple-scale King's Theatre + autumn Duke of York's co-lead offer** and **Naomi Delgado** to disclose her **September 1 Chicago directing-and-starring residency**!

### Active Triggers Entering Chunk 13 (All 6 Live & Colliding)
1. **`trg_offstage_parity_vow`** (`active` — Julian & Simone): Healed Grove Street parity entering Week 5 Deputy Baptiste's command.
2. **`trg_transatlantic_coop_guild_charter`** (`active` / `firing` — St. Mark clinging to 90.3%, 0.3% above Clause Four re-freeze + Ronald Weiss 30-day Cross-Default Covenant).
3. **`trg_edinburgh_national_repertoire_crucible`** (`active` / `firing` — Hard **June 15** cutoff now spiked to **£113,500** remaining after Lothian Stage Freight's £28K lockout).
4. **`trg_five_lead_deputy_rotation_compact`** (`active` / `firing` — Full 5-lead rotation complete; **Simone Baptiste** chairs Week 5 starting May 17 after Julian survived his Beat 153 72-hour floor exile).
5. **`trg_september_lockup_reciprocity_deed`** (`active` — Planted Beat 148: Julian's £35K & Daniel's £40K locked until September 15, 2027 with anti-leak snapback).
6. **`trg_june_15_dual_stage_solvency_covenant`** (`active` / `firing` — Planted Beat 160: 30-day £113,500 wall + Scottish local timber rebuild + 72-hour daylight disclosure on Finch/Halvorsen offers with zero coercive non-competes; Rafael & Naomi's outside offers live on the table!).
