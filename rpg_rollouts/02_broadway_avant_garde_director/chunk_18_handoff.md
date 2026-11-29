# Subagent Rollout Handoff Pack — Chunk 18

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `241` → Beat `256` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-10-29T16:15:00Z` (Friday, Oct 29, 2027 — 04:15 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_18_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `19`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 240)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 241,
  "current_clock_iso": "2027-10-29T16:15:00Z",
  "current_day_label": "Friday, Oct 29, 2027 — 04:15 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_offstage_parity_vow",
      "name": "The Offstage Parity Rule",
      "status": "active",
      "targets": [
        "npc_simone",
        "pc_julian"
      ],
      "alert": "TIMER_DUE (42.92h >= 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "eve_of_oct_28_southwark_unarmored_adult_parity",
      "collision_warnings": [
        "npc_simone: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "pc_julian: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge"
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_martha: collides with trg_south_bank_autumn_repertory_transfer, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit",
        "npc_tessa: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge, trg_south_bank_youth_endowment_pledge",
        "npc_daniel: collides with trg_south_bank_autumn_repertory_transfer, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_gareth: collides with trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_south_bank_youth_endowment_pledge",
        "npc_greg: collides with trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge"
      ]
    },
    {
      "trigger_id": "trg_south_bank_autumn_repertory_transfer",
      "name": "The National Theatre South Bank Autumn Repertory Transfer",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_rafael",
        "npc_hannah",
        "npc_callum",
        "npc_daniel",
        "npc_tessa",
        "npc_martha",
        "npc_harriet",
        "npc_alistair",
        "npc_halvorsen"
      ],
      "alert": "TIMER_TICKING (0.0h / 1080.0h)",
      "condition": "Commits the Co-Op to mount Winter Quarters and The Glass Porch in repertory at National Theatre South Bank's Lyttelton stage October-December 2027 directly across the Thames from Alistair Finch & Peter Halvorsen's October Duke of York's Hargrave opening; requires the quartet (Simone, Rafael, Hannah, Callum) to openly audition and ratify Naomi Delgado's peer co-lead successor under Equity minutes with zero commercial star-hierarchy override while St. Mark holds >=90.0% capacity.",
      "exceptions": [
        "Unanimous quartet and dual-board scheduling amendment signed in daylight"
      ],
      "hard_invariants": [
        "Forbids bypassing ensemble peer-ratification to plug a celebrity film name into Naomi Delgado's vacated seat to beat Alistair Finch across the Thames"
      ],
      "intensity_driver": "lyttelton_cleared_94_6pct_past_nt_finance_94_0pct_floor_off_five_star_reviews",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_simone: collides with trg_offstage_parity_vow, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_rafael: collides with trg_five_seat_repertory_equal_cast_pact, trg_south_bank_youth_endowment_pledge",
        "npc_hannah: collides with trg_five_seat_repertory_equal_cast_pact, trg_south_bank_youth_endowment_pledge",
        "npc_callum: collides with trg_five_seat_repertory_equal_cast_pact, trg_south_bank_youth_endowment_pledge",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge, trg_south_bank_youth_endowment_pledge",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit",
        "npc_harriet: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_alistair: collides with trg_cross_thames_clean_glass_union_front, trg_chancery_ringfence_capture_audit",
        "npc_halvorsen: collides with trg_cross_thames_clean_glass_union_front, trg_chancery_ringfence_capture_audit"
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_imogen: collides with trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_simone: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_rafael: collides with trg_south_bank_autumn_repertory_transfer, trg_south_bank_youth_endowment_pledge",
        "npc_hannah: collides with trg_south_bank_autumn_repertory_transfer, trg_south_bank_youth_endowment_pledge",
        "npc_callum: collides with trg_south_bank_autumn_repertory_transfer, trg_south_bank_youth_endowment_pledge",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_broadway_clause_four_winter_bridge, trg_south_bank_youth_endowment_pledge",
        "npc_harriet: collides with trg_south_bank_autumn_repertory_transfer, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_south_bank_youth_endowment_pledge"
      ]
    },
    {
      "trigger_id": "trg_cross_thames_clean_glass_union_front",
      "name": "The Cross-Thames Clean-Glass Perpetual Residual Front",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_halvorsen",
        "npc_nadia_patel",
        "npc_priya",
        "npc_gareth",
        "npc_greg",
        "npc_daniel",
        "npc_simone",
        "npc_imogen",
        "npc_clive",
        "npc_ewan",
        "npc_alistair"
      ],
      "alert": "TIMER_TICKING (0.0h / 216.0h)",
      "condition": "Unites National Theatre South Bank and Duke of York's Covent Garden under Equity UK/US Clean-Glass standards: zero flat buyouts, physical brass focus-lock pins machined by Ewan MacAllister under <=18.0 dB wool baffles, Daniel's three-week unrecorded Opening Night live-first rule, full perpetual equal-pool residuals, and an automatic two-house Equity broadcast equipment refusal if Alistair Finch or Thames Broadcast attempts unauthorized filming.",
      "exceptions": [
        "Unanimous open-minutes written amendment across both companies, Dramatists Guild, and Equity UK/US",
        "Certified theatre structural emergency"
      ],
      "hard_invariants": [
        "Forbids trading perpetual global streaming residuals or Opening Night live unrecorded intimacy for emergency commercial bridge cash"
      ],
      "intensity_driver": "thames_broadcast_court_of_appeal_docketed_nov_12_24h_after_lyttelton_capture",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_halvorsen: collides with trg_south_bank_autumn_repertory_transfer, trg_chancery_ringfence_capture_audit",
        "npc_nadia_patel: collides with trg_chancery_ringfence_capture_audit",
        "npc_priya: collides with trg_chancery_ringfence_capture_audit",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge, trg_south_bank_youth_endowment_pledge",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_broadway_clause_four_winter_bridge",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_simone: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_clive: collides with trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit",
        "npc_ewan: collides with trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_alistair: collides with trg_south_bank_autumn_repertory_transfer, trg_chancery_ringfence_capture_audit"
      ]
    },
    {
      "trigger_id": "trg_broadway_clause_four_winter_bridge",
      "name": "The St. Mark Winter Solvency & Resident Bridge Compact",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_martha",
        "npc_greg",
        "npc_gareth",
        "npc_tessa",
        "npc_harriet",
        "npc_daniel",
        "npc_simone",
        "npc_imogen",
        "npc_clive"
      ],
      "alert": "TIMER_TICKING (0.0h / 720.0h)",
      "condition": "Governs St. Mark Broadway's 30-day winter survival past Martha's Nov 15 closing notice after Week 39 (89.7%) and Week 40 (89.8%) fired Clause Four's automatic zero-fee freeze: bars fee waivers, flash discounts, and billionaire buyouts; keeps St. Mark open strictly contingent on (1) Lyttelton clearing NT Finance's 94.0% Opening-Week floor, (2) a verified Clean-Glass execution deposit clearing Barclays before Oct 14 without violating Daniel's three-week unrecorded live-first rule, and (3) St. Mark holding >=88.5% floor while rebuilding two consecutive >=90.0% weeks to thaw Clause Four.",
      "exceptions": [
        "Certified municipal transit or venue force majeure",
        "Unanimous Ensemble, Playwright, and Dual-Union solvency amendment"
      ],
      "hard_invariants": [
        "Forbids waiving Julian's or Martha's Clause Four fee freeze, cutting resident Broadway wages, or trading perpetual streaming residuals for winter bridge cash"
      ],
      "intensity_driver": "condition_one_95_1pct_cleared_condition_two_90k_faces_monday_chancery_week_41_91_2pct",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_chancery_ringfence_capture_audit",
        "npc_greg: collides with trg_transatlantic_coop_guild_charter, trg_cross_thames_clean_glass_union_front",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_south_bank_youth_endowment_pledge",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_south_bank_youth_endowment_pledge",
        "npc_harriet: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_cross_thames_clean_glass_union_front, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_simone: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_chancery_ringfence_capture_audit, trg_south_bank_youth_endowment_pledge",
        "npc_clive: collides with trg_cross_thames_clean_glass_union_front, trg_chancery_ringfence_capture_audit"
      ]
    },
    {
      "trigger_id": "trg_chancery_ringfence_capture_audit",
      "name": "The High Court Ring-Fence & Dual-House Independent Capture Audit",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_alistair",
        "npc_halvorsen",
        "npc_nadia_patel",
        "npc_priya",
        "npc_clive",
        "npc_ewan",
        "npc_daniel",
        "npc_simone",
        "npc_imogen",
        "npc_harriet",
        "npc_martha"
      ],
      "alert": "TIMER_TICKING (0.0h / 576.0h)",
      "condition": "Enforces Mr. Justice Henderson's binding Chancery Ring-Fence Undertaking: Duke of York's (Oct 28, £110K balance) and National Theatre Lyttelton (Nov 11, £160K balance) must each pass strictly independent, non-cross-conditioned Clean-Glass acoustic (<=18.0 dB), physical brass-lock, and Equity UK/US residual audits with zero producer-tying communications across the Thames; failure or actor/playwright single veto on either night forfeits that house's remaining Nordic balance independently without clawing back Barclays' cleared £90,000.",
      "exceptions": [
        "Certified technical hardware failure rescheduled within 72 hours under Equity UK/US and Chancery notice",
        "Appellate court modification"
      ],
      "hard_invariants": [
        "Forbids South Bank producers from directing Covent Garden's commercial capture choices or trading Daniel's and the five leads' single-veto rights to secure Nov 11's £160K balance"
      ],
      "intensity_driver": "oct_28_duke_of_yorks_110k_audit_passed_clean_nov_11_lyttelton_160k_next",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_south_bank_youth_endowment_pledge",
        "npc_alistair: collides with trg_south_bank_autumn_repertory_transfer, trg_cross_thames_clean_glass_union_front",
        "npc_halvorsen: collides with trg_south_bank_autumn_repertory_transfer, trg_cross_thames_clean_glass_union_front",
        "npc_nadia_patel: collides with trg_cross_thames_clean_glass_union_front",
        "npc_priya: collides with trg_cross_thames_clean_glass_union_front",
        "npc_clive: collides with trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge",
        "npc_ewan: collides with trg_cross_thames_clean_glass_union_front, trg_south_bank_youth_endowment_pledge",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_south_bank_youth_endowment_pledge",
        "npc_simone: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_south_bank_youth_endowment_pledge",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_south_bank_youth_endowment_pledge",
        "npc_harriet: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge, trg_south_bank_youth_endowment_pledge",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_broadway_clause_four_winter_bridge"
      ]
    },
    {
      "trigger_id": "trg_south_bank_youth_endowment_pledge",
      "name": "The Open-Ledger Youth-Education & Regional Access Endowment Compact",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_imogen",
        "npc_harriet",
        "npc_tessa",
        "npc_daniel",
        "npc_hannah",
        "npc_simone",
        "npc_rafael",
        "npc_callum",
        "npc_ewan",
        "npc_kenneth",
        "npc_gareth"
      ],
      "alert": "TIMER_TICKING (0.0h / 648.0h)",
      "condition": "Replaces Thames Broadcast's permanently cancelled £90,000 National Theatre winter youth-education grant cleanly before 5:00 PM Nov 15 to lock South Bank's December repertory extension: earmarks 100% of Co-Op producer-share UK regional cinema receipts from Oct 28 and Nov 11 (£12 tickets across Manchester, Leeds, Glasgow, Belfast, and London) plus four open-ledger £15 South Bank public craft matinees with zero cuts to Equity perpetual residuals or St. Mark Broadway payroll.",
      "exceptions": [
        "Certified venue structural emergency",
        "Unanimous Co-Op and NT Finance Committee extension"
      ],
      "hard_invariants": [
        "Forbids replacing Thames Broadcast's £90,000 youth grant with secret billionaire sponsorship, residual reductions, or Broadway payroll cuts"
      ],
      "intensity_driver": "38k_verified_of_90k_52k_remaining_before_nov_15_cutoff",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit",
        "npc_imogen: collides with trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit",
        "npc_harriet: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_broadway_clause_four_winter_bridge",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter, trg_south_bank_autumn_repertory_transfer, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit",
        "npc_hannah: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact",
        "npc_simone: collides with trg_offstage_parity_vow, trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge, trg_chancery_ringfence_capture_audit",
        "npc_rafael: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact",
        "npc_callum: collides with trg_south_bank_autumn_repertory_transfer, trg_five_seat_repertory_equal_cast_pact",
        "npc_ewan: collides with trg_cross_thames_clean_glass_union_front, trg_chancery_ringfence_capture_audit",
        "npc_gareth: collides with trg_transatlantic_coop_guild_charter, trg_five_seat_repertory_equal_cast_pact, trg_cross_thames_clean_glass_union_front, trg_broadway_clause_four_winter_bridge"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_lyttelton_stage",
        "emotional": "poised_finale_runway_command -> razor_season_4_finale_runway_resolve",
        "producer_patience": "thin",
        "knowledge_gained": "Realized Martha Rosen's audited Week 8 Broadway surplus plus subordinated author/director advances and Robert Gallagher's patron backing can close Royal Court's £190K gap",
        "financial_state": "35k_savings_returned_and_broadway_director_fees_thawed_clean_week_42_91_6pct"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "loc_southwark_flat",
        "age": 28,
        "role": "lead_actress",
        "emotional": "deeply_grounded_post_opening_warmth -> radiant_unhurried_devotion",
        "artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "deepened_southwark_adult_parity_eve_of_oct_28",
        "knowledge_gained": "Heard Thames Broadcast's halfway residual concession and framed the lens directly against Beat 12 and Beat 90's Entry 02-B",
        "physiological": "healthy -> acute_winter_vocal_fatigue",
        "cognitive_beliefs": "Realized a physically locked wide 35mm single-perspective frame preserves whole-room honesty without stealing an actor's face"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "austere_silent_reckoning -> deeply_moved_yet_watchful_candor",
        "knowledge_gained": "Caught Clive Henshaw subtly nudging Lens Two's focus ring 2mm tighter onto Simone's eyes during the 8-second silence",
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
        "alert_level": "chancery_antitrust_dismissed_barclays_90k_saved_but_thames_permanently_cancelled_90k_nt_youth_grant",
        "external_stance": "triumphant_bare_boards_twin_bill_opening_four_blocks_north_of_kings_theatre",
        "resources": "nordic_standalone_210k_zero_advance_vs_dual_house_360k_with_90k_immediate_barclays_deposit"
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
        "location": "rehearsal_stage",
        "age": 31,
        "role": "st_mark_equity_standby",
        "emotional": "sharp_territorial_heat -> luminous_earned_sovereign_farewell",
        "social_relational": "completed_august_25_edinburgh_to_chicago_handoff_cleanly_as_incoming_chicago_director",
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
        "location": "loc_duke_of_yorks_stalls",
        "age": 54,
        "role": "west_end_commercial_producer",
        "emotional": "cold_chancery_coalition_resolve -> surgical_disclosure_command",
        "knowledge_gained": "Formally suspended Peter Halvorsen at 9:00 AM and delivered Thames Broadcast's £90K South Bank sponsorship freeze",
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
        "physiological": "healthy -> mild_summer_fever_and_raw_vocal_rasp_medically_cleared"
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
        "physical_condition": "ewan_sitka_spruce_deck_with_flush_knee_ramp_and_15_4db_baffles_final_dress_locked",
        "atmosphere": "electric_86_second_amber_nine_stillness -> transcendent_unrecorded_oct_14_opening_night_ovation"
      }
    },
    "npc_clive": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 46,
        "role": "live_broadcast_film_director",
        "location": "loc_nt_river_room",
        "emotional": "chastened_steady_accountability -> unshakeable_craft_sovereignty"
      }
    },
    "npc_priya": {
      "entity_type": "person_or_agent",
      "state": {
        "age": 38,
        "role": "equity_uk_broadcast_negotiator",
        "location": "loc_nt_river_room",
        "emotional": "razor_forensic_command -> steel_chancery_readiness",
        "knowledge_gained": "Exposed Paragraph 11 algorithmic clip-slicing and Schedule Four £1,500 flat residual buyout live before the Co-Op"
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
        "location": "loc_lyttelton_stage",
        "emotional": "fierce_unshakeable_ensemble_authority -> effortless_west_end_command",
        "knowledge_gained": "Received Alistair Finch's formal triple-salary West End Director offer contingent on clearing Saturday's zero-residual US camera load-in",
        "social_relational": "refused_finch_triple_salary_director_bribe_and_led_13_to_1_covent_garden_equity_ballot"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Duke of York's passed 16.1 dB seal across 412 cinemas at 88% northern regional advance",
        "Thames Broadcast filed a Nov 12 Court of Appeal challenge 24 hours after Lyttelton films",
        "Daniel stood alone on empty Lyttelton spruce at 8:30 AM facing his expiring unrecorded sanctuary"
      ],
      "falsely_believes": [
        "Seeing Duke of York's clean wide frame tonight will instantly erase all of Daniel's hesitation"
      ],
      "hides": [
        "Fierce adrenaline realizing November 11, 12, and 15 now form one unbroken four-day crucible"
      ],
      "must_not_know": [
        "That Cavendish's Nov 12 Court of Appeal brief explicitly targets South Bank's public-subsidy & youth-endowment structure even if Covent Garden passes clean"
      ],
      "nested_tom": [
        "Simone believes Imogen's Manchester mother attending Manchester HOME tonight will hit Daniel harder than any argument"
      ]
    },
    "npc_daniel": {
      "knows": [
        "Clive kept wide glass completely immobile at 16.1 dB across 412 cinemas",
        "Imogen's mother watched live at Manchester HOME for £12",
        "Cavendish's Nov 12 appeal aims straight at Lyttelton's Nov 11 £160K wire"
      ],
      "falsely_believes": [
        "He can wait until Nov 10 final tech to make his final inner peace with Nov 11's camera"
      ],
      "hides": [
        "Deep, startled emotion seeing Imogen's mother beaming in Manchester rain without a single close-up theft"
      ],
      "must_not_know": [
        "What exact technical or legal crucible will test his single veto during Season 4 Finale"
      ],
      "nested_tom": [
        "Daniel believes Clive finally earned his trust when he pulled that motorized pan-head cable Monday"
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
        "Ewan's flush spruce ramp and Imogen's 86-second reset eliminated his right-knee twist while deepening Amber Nine's stillness",
        "St. Mark rebounded to 90.4% in Week 41"
      ],
      "falsely_believes": [
        "Tomorrow evening's only remaining battle is stepping onstage at 7:30 PM to win Robert Gallagher's review and Harriet's 94.0% floor"
      ],
      "hides": [
        "Warm relief knowing his mother from Newark will watch him walk clean across Ewan's spruce without limping"
      ],
      "must_not_know": [
        "That Thames Broadcast's corporate parent is filing an emergency High Court antitrust motion that Priya Subramanian will carry through the stage door seventy-five minutes before curtain tomorrow"
      ],
      "nested_tom": [
        "Rafael believes Imogen Adeyemi earned the whole company's lifelong loyalty over the past twenty-two days"
      ]
    },
    "npc_martha": {
      "knows": [
        "St. Mark closed Week 42 at 91.6%, officially thawing Clause Four Monday morning",
        "Nov 15 closing notice remains tethered to Lyttelton's Nov 11 £160K balance"
      ],
      "falsely_believes": [
        "Winning Chancery ended Thames Broadcast's legal attacks on Nov 11"
      ],
      "hides": [
        "Deep, unsentimental relief finally seeing her own producer paycheque thaw after two grueling zero-fee weeks"
      ],
      "must_not_know": [
        "That Thames Broadcast is preparing a formal Court of Appeal notice targeting Nov 12"
      ],
      "nested_tom": [
        "Martha believes Julian staying hands-off inside Covent Garden tomorrow shows how much sharper his legal discipline has grown"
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
        "Duke of York's opens in seventy-five minutes at 95.2% with Kenneth Hargrave in Row Four and fourteen actors under Equity UK perpetual residuals",
        "Lyttelton opens simultaneously at 93.8% across Waterloo Bridge with zero cameras inside"
      ],
      "falsely_believes": [
        "The legal battle over streaming residuals is completely settled for the autumn"
      ],
      "hides": [
        "Profound quiet joy standing backstage beside Associate Director Nadia Patel on Opening Night"
      ],
      "must_not_know": [
        "That Priya Subramanian just carried Thames Broadcast's emergency High Court antitrust writ onto Lyttelton's spruce minutes after his call ended"
      ],
      "nested_tom": [
        "Halvorsen believes tonight's reviews from Robert Gallagher will pit two genuinely great, uncompromised London productions against each other at last"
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
        "Alistair Finch refused to use Clive's email as an exit hatch because he wants Oct 28 intact",
        "Clive signed his unvarnished affidavit honestly"
      ],
      "falsely_believes": [
        "National Theatre's upper management stands solidly behind Monday's joint defense"
      ],
      "hides": [
        "Grudging, unsentimental respect for Finch's cold nerve under legal fire"
      ],
      "must_not_know": [
        "That Thames Broadcast will email National Theatre tomorrow evening offering to unfreeze £90K of youth grants in exchange for a Monday 'non-alignment' filing"
      ],
      "nested_tom": [
        "Hannah believes Finch only stayed because his commercial math leaves him no better door"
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
        "Chicago's Music Box booked a transatlantic November 11 Clean-Glass screening",
        "St. Mark thawed Clause Four cleanly and holds 91.4%"
      ],
      "falsely_believes": [
        "Her transatlantic connection to the Co-Op is purely celebratory from Chicago now"
      ],
      "hides": [
        "Warm fierce pride seeing her old white spike tape reach 450 screens across two continents"
      ],
      "must_not_know": [
        "How directly Chicago's transatlantic night will echo Beat 1's anniversary in Season 4 Finale"
      ],
      "nested_tom": [
        "Naomi believes Imogen Adeyemi has made the fifth seat entirely her own without a trace of imitation"
      ]
    },
    "npc_tessa": {
      "knows": [
        "Ronald Weiss's Cross-Default clawback is permanently buried after Week 27 closed at 93.8%",
        "Barclays verified funds stand at £208,000, leaving £18,000 to reach £226,000 and unlock Fiona's £35,000"
      ],
      "falsely_believes": [
        "Two tentative Scottish matched-funders (£14,000) plus Week 28 Broadway surplus (£4,000) will close £18,000 cleanly by next Sunday"
      ],
      "hides": [
        "Immense quiet joy believing Edinburgh's funding wall is finally about to break"
      ],
      "must_not_know": [
        "That Monday morning brings both Edinburgh City Council's £14,000 non-Lothian rigging bond AND those two Scottish matched-funders freezing their wires over Finch's gala"
      ],
      "nested_tom": [
        "Tessa believes Alistair Finch's sleeper train failed to dent the Co-Op's momentum"
      ]
    },
    "npc_alistair": {
      "knows": [
        "Duke of York's cleared £110K across 412 cinemas at 16.1 dB with triumphant European press",
        "Cavendish's Nov 12 Court of Appeal brief bypasses Covent Garden to attack South Bank's Nov 11 £160K capture directly"
      ],
      "falsely_believes": [
        "South Bank will have to fight Nov 12 entirely without Covent Garden's commercial exposure"
      ],
      "hides": [
        "Genuine, unsentimental respect for Nadia Patel and Clive Henshaw delivering a historic unmoving wide broadcast"
      ],
      "must_not_know": [
        "How Priya and Kenneth will counter Cavendish's public-subsidy argument in the Season 4 Finale"
      ],
      "nested_tom": [
        "Alistair believes handing Priya the brief tonight instead of waiting till Monday keeps his clean sporting balance with Julian intact"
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
        "Imogen Adeyemi refuses to copy Naomi Delgado and stands her ground without blinking"
      ],
      "falsely_believes": [
        "Ten days of reworking the seam with a brand-new rhythm might weaken their Oct 14 opening against Duke of York's"
      ],
      "hides": [
        "Grudging admiration watching Imogen push straight back at him without a trace of audition sycophancy"
      ],
      "must_not_know": [
        "That Imogen's faster attack is about to unlock his sharpest Act Two beat since Chelsea"
      ],
      "nested_tom": [
        "Callum believes Rafael is already secretly voting yes on Imogen after laughing onstage"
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
        "£38,000 is verified of £90,000 toward NT's Youth Access Fund with £52,000 remaining before Nov 15",
        "450 cinemas including Chicago's Music Box are booked for Nov 11"
      ],
      "falsely_believes": [
        "Clearing Nov 11 and Nov 12 cleanly will guarantee smooth sailing through December's final bows"
      ],
      "hides": [
        "Deep quiet gratitude that she refused Thames Broadcast's Sunday night bribe when it mattered most"
      ],
      "must_not_know": [
        "What unexpected human or live-stage crucible awaits on November 11 capture night"
      ],
      "nested_tom": [
        "Harriet believes her Finance Chair has quietly started admiring Imogen Adeyemi's regional ticket arithmetic"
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
        "Finch's contractor bolted a 16.2 dB motorized horizontal pan-head under Clive's tripod mount",
        "Julian must stay silent behind the glass rail tomorrow under Justice Henderson's Ring-Fence"
      ],
      "falsely_believes": [
        "Finch will back down immediately the second he sees a machined brass base-lock dowel"
      ],
      "hides": [
        "Fierce Clydeside indignation at a West End lighting firm trying to outsmart Scottish brass"
      ],
      "must_not_know": [
        "That Finch is prepared to argue literal contract wording hard until Clive and Nadia both threaten to pull the plug"
      ],
      "nested_tom": [
        "Ewan believes Clive Henshaw will stand rock-solid beside his brass dowel tomorrow afternoon"
      ]
    },
    "npc_clive": {
      "knows": [
        "He just proved to Ewan, Priya, Nadia, and Daniel that his Clean-Glass pledge is bone-deep",
        "Both brass focus pin and base-lock dowel are sealed at 16.1 dB for Thursday"
      ],
      "falsely_believes": [
        "Passing Oct 28 cleanly guarantees smooth sailing into Lyttelton's Nov 11 capture"
      ],
      "hides": [
        "Deep personal relief knowing he stood completely clean against Finch's temptation"
      ],
      "must_not_know": [
        "That Thames Broadcast's Nov 12 Court of Appeal brief will target Lyttelton's Nov 11 capture directly"
      ],
      "nested_tom": [
        "Clive believes Daniel will finally breathe easier once he hears about the unplugged pan-head"
      ]
    },
    "npc_priya": {
      "knows": [
        "Equity UK's respondent skeleton is filed for Nov 12 Court of Appeal",
        "Kenneth Hargrave and Sir Malcolm are signing public-trust affidavits backing the Co-Op's non-cartel structure Monday"
      ],
      "falsely_believes": [
        "Cavendish's appellate brief relies purely on legal policy arguments already previewed in Chancery"
      ],
      "hides": [
        "Fierce solicitor's determination to turn Nov 12 into permanent binding UK appellate precedent for every working performer"
      ],
      "must_not_know": [
        "What final last-week commercial or technical curveball will hit between Nov 4 and Nov 12 in Season 4 Finale"
      ],
      "nested_tom": [
        "Priya believes Alistair Finch handing over the brief last night proves Mayfair secretly hopes TULRCA holds for Europe's sake too"
      ]
    },
    "npc_imogen": {
      "knows": [
        "NT Finance set a Nov 15 £90K replacement deadline for December's extension",
        "Her £12 regional cinema + £15 craft matinee proposal is now binding South Bank and Equity UK ink"
      ],
      "falsely_believes": [
        "Duke of York's Oct 28 capture will roll smoothly into 400 cinemas with zero hardware friction"
      ],
      "hides": [
        "Fierce northern joy seeing working-class Manchester and Leeds tickets step directly into a corporate broadcaster's shoes"
      ],
      "must_not_know": [
        "That Alistair Finch's contractor is about to sneak a motorized pan-head beneath Duke of York's baffle before Oct 28"
      ],
      "nested_tom": [
        "Imogen believes Daniel is starting to soften toward wide brass-pinned cinema now that twelve schools depend on it"
      ]
    },
    "npc_nadia_patel": {
      "knows": [
        "Her 13-to-1 Equity ballot just stopped Alistair Finch from walking away from Clean-Glass for £160K",
        "Hargrave earned 4.5 stars across London press"
      ],
      "falsely_believes": [
        "Tearing up Thames Broadcast's exit memo means Monday's High Court hearing is now mostly formality"
      ],
      "hides": [
        "Quiet, startled realization that her 25-year-old signature just steered a veteran West End producer"
      ],
      "must_not_know": [
        "That Clive's Sept 29 email will nearly blow up the defense tomorrow morning"
      ],
      "nested_tom": [
        "Nadia believes Peter Halvorsen looks more alive at Duke of York's than she has ever seen him"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 235,
      "timestamp": "2027-10-24T21:30:00Z",
      "scene_title": "Week Forty-Two: Clause Four Thaws",
      "player_input": "Five days and six and a half hours later on Sunday night, October 24, at ten-thirty PM inside Lyttelton's green room four days before Duke of York's October twenty-eighth Clean-Glass broadcast, I sit beside Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Tessa Byrne, Harriet Benton, and Gareth Price facing Martha Rosen and Greg Okafor live from Manhattan. Watching Greg stamp St. Mark Week Forty-Two cleanly at ninety-one-point-six percent following Week Forty-One's ninety-one-point-two, officially thawing Clause Four's automatic fee freeze Monday morning so Martha's and my Broadway fees resume honestly while Lyttelton holds ninety-five-point-four percent across Week Two, Martha cuts straight through applause reminding everyone St. Mark's November fifteenth closing notice STILL stays legally on the docket until Lyttelton's November eleventh one-hundred-sixty-thousand wire clears. Seconds later Ewan MacAllister, Peter Halvorsen, and Nadia Patel crackle urgent on Claire's Covent Garden speaker from Duke of York's rear dress circle: Ewan's Sunday rig inspection just uncovered a silent motorized horizontal pan-head bolted beneath Clive's camera mount by Alistair Finch's commercial lighting contractor, leaving Ewan's brass focus pin untouched while sneaking remote camera movement past the letter of the spec. Catching Daniel's instant flare and remembering Mr. Justice Henderson's Chancery Ring-Fence barring South Bank from dictating Covent Garden's commercial choices, I hold the room razor-disciplined: \"Ninety-one-point-two last Sunday, ninety-one-point-six tonight with zero flash codes: stamp Clause Four thawed cleanly for nine AM tomorrow, Greg, and thank every resident artist on Forty-Fourth Street for dragging St. Mark back into daylight. Martha is dead right not to pop corks yet: November fifteenth still stands until November eleventh clears one hundred sixty thousand AND we close ninety thousand for South Bank's schools. Now hear me dead clear on Covent Garden's pan-head before anyone crosses Waterloo Bridge swinging punches: under Justice Henderson's Chancery Ring-Fence, South Bank producers CANNOT dictate Alistair Finch's commercial rig or Cavendish gets his antitrust appeal handed to him on a platter. Tomorrow at three PM I will stand strictly silent as a witness behind Covent Garden's glass rail while Ewan, Clive Henshaw, Priya Subramanian, Peter Halvorsen, and Nadia Patel enforce Equity UK's fixed-glass hardware spec on their own authority.\"",
      "clean_script": "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON GREEN ROOM - NIGHT\n\n10:30 PM BST / 5:30 PM EDT. Four days to Duke of York's Oct 28 broadcast. On Manhattan video, Greg Okafor stamps St. Mark's Week 42 sheet beside Martha Rosen while Julian, Simone, Imogen, Rafael, Hannah, Callum, Daniel, Tessa, Harriet, and Gareth watch from South Bank.\n\nGREG (ON SCREEN)\nAudited Week Forty-Two close at St. Mark, New York: ninety-one-point-six percent paid capacity with zero discount codes! Following Week Forty-One's ninety-one-point-two, two consecutive qualifying weeks above ninety-point-zero are verified at five-thirty-one PM! Clause Four's automatic fee suspension officially thaws at nine AM Monday!\n\nMARTHA (ON SCREEN)\nThank God for our resident cast: Julian's and my fees resume tomorrow morning, and Lyttelton held ninety-five-point-four percent across Week Two! Still, keep your champagne corked: St. Mark's November fifteenth winter closing notice stays legally on our Co-Op docket until Lyttelton's November eleventh one-hundred-sixty-thousand Nordic wire clears Barclays!\n\nClaire's second speaker snaps sharp from across Waterloo Bridge. Ewan MacAllister's furious Glasgow brogue fills the green room beside Peter Halvorsen and Nadia Patel.\n\nEWAN (V.O.)\nStop your Sunday supper, everybody! Just took my calipers up to Duke of York's rear dress-circle rail ahead of Thursday's broadcast! Alistair Finch's West End lighting contractor bolted a whisper-quiet motorized horizontal pan-head straight under Clive's tripod base! Sixteen-point-two decibels, leaving my brass focus pin untouched inside the barrel while sneaking remote panning movement straight past the letter of the spec!\n\nDANIEL\nRemote motorized panning?! Three days before four hundred cinemas?! That slick Mayfair bastard tried to smuggle a moving camera under Ewan's brass pin! Walk across that bridge tomorrow and tear the rig out!\n\nNADIA PATEL (V.O.)\nWait, Daniel: Alistair is already claiming his Oct 11 paper only locked optical focus, not tripod pan! Priya and Clive are meeting us in the dress circle tomorrow at three PM!\n\nJULIAN\nNinety-one-point-two last Sunday, ninety-one-point-six tonight with zero flash codes: stamp Clause Four thawed cleanly for nine AM tomorrow, Greg, and thank every resident artist on Forty-Fourth Street for dragging St. Mark back into daylight. Martha is dead right not to pop corks yet: November fifteenth still stands until November eleventh clears one hundred sixty thousand AND we close ninety thousand for South Bank's schools. Now hear me dead clear on Covent Garden's pan-head before anyone crosses Waterloo Bridge swinging punches: under Justice Henderson's Chancery Ring-Fence, South Bank producers CANNOT dictate Alistair Finch's commercial rig or Cavendish gets his antitrust appeal handed to him on a platter. Tomorrow at three PM I will stand strictly silent as a witness behind Covent Garden's glass rail while Ewan, Clive Henshaw, Priya Subramanian, Peter Halvorsen, and Nadia Patel enforce Equity UK's fixed-glass hardware spec on their own authority.\n\nEWAN (V.O.)\nStand silent all you like, Julian! I am already machining a solid brass base-lock dowel at dawn. See you at three in Covent Garden!"
    },
    {
      "beat_id": 236,
      "timestamp": "2027-10-25T14:00:00Z",
      "scene_title": "The Pan-Head Under Velvet",
      "player_input": "Sixteen and a half hours later on Monday afternoon, October 25, at three o'clock inside the sunlit rear dress circle of Duke of York's Theatre three days before Covent Garden's October twenty-eighth broadcast, I stand two full paces behind the brass glass rail with both hands tucked quietly inside my wool coat pockets so not a single syllable crosses Justice Henderson's Chancery Ring-Fence. Below bright house work-lights, Alistair Finch stands immaculate beside Ewan MacAllister's wool-lined acoustic baffle, arguing with crisp Mayfair literalism that sixteen-point-two decibels clears eighteen decibels and Ewan's brass pin locks only optical focus, leaving a silent horizontal pan-head wholly legal. Watching Clive Henshaw refuse outright to touch a motorized head, Ewan drop a freshly turned brass base-lock dowel onto the velvet rail beside Priya Subramanian, and Nadia Patel remind Finch evenly beside Peter Halvorsen that Covent Garden's thirteen-to-one ballot covers fixed single-perspective glass, I speak only when Alistair glances sharply back across the rail inviting me to overstep Justice Henderson's order: \"Nice try baiting a South Bank producer into giving Covent Garden orders, Alistair; Martin Cavendish would love claiming I breached Justice Henderson's Ring-Fence. My hands stay inside my wool coat and off your contract. Look at the four people beside your tripod: Peter Halvorsen, Nadia Patel holding thirteen Equity ballots, Clive Henshaw refusing a moving mount, and a Clydeside carpenter holding a brass base-lock dowel. Settle your hardware with your own house; South Bank watches Thursday strictly across the river.\"",
      "clean_script": "INT. DUKE OF YORK'S THEATRE, COVENT GARDEN - REAR DRESS CIRCLE - AFTERNOON\n\n3:00 PM BST / 10:00 AM EDT. House lamps hit Clive's wool-baffled 35mm camera atop a motorized pan-head. Julian stands behind the glass rail, hands pocketed, facing Alistair, Clive, Ewan, Priya, Halvorsen, and Nadia.\n\nALISTAIR\nRead Clause Four line by line, Miss Subramanian: brass focus-lock pin inside the barrel, noise under eighteen decibels. Our meter reads sixteen-point-two, and Mr. MacAllister's focus pin has not budged. Tracking gently across a wider Victorian proscenium breaches zero written words of Clean-Glass!\n\nClive steps forward with a silver hex wrench and unplugs the motorized head's power lead cleanly.\n\nCLIVE\nPut your literalist contract away, Alistair. I threw Lens Two in the Thames on September twenty-eighth because my thumb stole an actor's breath, and Copenhagen signed MY name onto fixed wide thirty-five-millimeter glass. I will NOT run a motorized pan-head Thursday, period.\n\nEwan clanks a gleaming machined brass base-lock dowel onto the velvet rail.\n\nEWAN\nSixteen-point-two decibels or not, Mr. Finch, your lighting firm tried slipping a mechanical collar under Clydeside brass! Drop this base-lock dowel through the tripod plate beside my focus pin, and neither barrel nor mount moves a hair!\n\nNADIA PATEL\nAnd read our certified October eighth Equity ballot, Mr. Finch: thirteen of fourteen actors authorized fixed single-perspective Clean-Glass ONLY. Leave a motorized head bolted here and Priya files equipment refusal at four PM, killing Thursday's four hundred screens and your one hundred ten thousand stone dead.\n\nAlistair glances sharply back across the rail at Julian.\n\nALISTAIR\nRemarkably silent behind glass today, Julian. Not lecturing Mayfair on theatrical purity?\n\nJULIAN\nNice try baiting a South Bank producer into giving Covent Garden orders, Alistair; Martin Cavendish would love claiming I breached Justice Henderson's Ring-Fence. My hands stay inside my wool coat and off your contract. Look at the four people beside your tripod: Peter Halvorsen, Nadia Patel holding thirteen Equity ballots, Clive Henshaw refusing a moving mount, and a Clydeside carpenter holding a brass base-lock dowel. Settle your hardware with your own house; South Bank watches Thursday strictly across the river.\n\nAlistair eyes Clive's unplugged lead and Ewan's brass dowel, then exhales dryly.\n\nALISTAIR\nRemove the motorized head, bolt Mr. MacAllister's brass base dowel through the plate, and log sixteen-point-one decibels, Miss Subramanian. Well guarded. Thursday at seven-thirty, Peter; let Europe see unmoving glass.\n\nHALVORSEN\nPure wide frame, zero ghost hands on the mount. See you after bows Thursday, Julian."
    },
    {
      "beat_id": 237,
      "timestamp": "2027-10-27T21:20:00Z",
      "scene_title": "Two Keys Before October Twenty-Eight",
      "player_input": "Two days and seven hours later on Wednesday night, October 27, at ten-twenty PM inside our quiet brick flat near Borough Market, hours after our first two sold-out fifteen-pound South Bank public craft matinees banked fourteen thousand clean pounds toward National Theatre's youth fund and twelve hours before Duke of York's October twenty-eighth broadcast goes live across four hundred twelve cinemas, I switch both our phones completely dark beside Beat Sixty-Four's Grove Street brass key and our plain London latch key on the narrow oak table. Crossing worn floorboards toward the shuttered brick window where Simone waits in a soft pearl silk slip dress with her dark hair unpinned over one shoulder, I answer her quiet, unblinking gaze cleanly under our Offstage Parity Rule before taking a single step closer: \"Both phones dark beside our two keys, Simone, and zero Covent Garden uplinks allowed past that latch until sunrise. Take one unvarnished truth under our rule before I touch you: Monday afternoon standing two paces behind Alistair Finch's glass rail with my hands inside my wool coat while Clive Henshaw pulled a hex wrench out of his own pocket and Nadia Patel held thirteen Equity ballots steady felt like the cleanest exhale of my life. A year ago keeping silent ten feet from a fight would have felt like drowning; watching a twenty-five-year-old director and a Scottish carpenter carry that room without me made me realize I never needed armor to belong anywhere. Leave tomorrow's four hundred twelve screens outside in the rain and stay close to me.\"",
      "clean_script": "INT. SOUTHWARK BRICK FLAT - LONDON - NIGHT\n\n10:20 PM BST. Cool Thames mist curls past shuttered Borough panes. One amber reading lamp glows over Beat 64's Grove Street brass key, their London latch key, and two dark phones. Simone turns from the casement in a soft pearl silk slip dress.\n\nJULIAN\nBoth phones dark beside our two keys, Simone, and zero Covent Garden uplinks allowed past that latch until sunrise. Take one unvarnished truth under our rule before I touch you: Monday afternoon standing two paces behind Alistair Finch's glass rail with my hands inside my wool coat while Clive Henshaw pulled a hex wrench out of his own pocket and Nadia Patel held thirteen Equity ballots steady felt like the cleanest exhale of my life. A year ago keeping silent ten feet from a fight would have felt like drowning; watching a twenty-five-year-old director and a Scottish carpenter carry that room without me made me realize I never needed armor to belong anywhere. Leave tomorrow's four hundred twelve screens outside in the rain and stay close to me.\n\nSimone smiles slow and unguarded, crossing worn oak boards straight into his warmth as both hands cup the chilled sides of his face.\n\nSIMONE\nFourteen thousand clean pounds already banked from two fifteen-pound craft matinees, Clause Four finally thawed on Broadway, and you kept your coat pockets zipped straight through Alistair Finch's best bait. Look at the distance between Beat One's white spike tape and tonight, Julian: you stopped needing to steer the room, and the room started building itself. Now leave Waterloo Bridge out on the cobblestones and kiss me slow.\n\nHer mouth rises unhurriedly to meet his, lips parting warm beneath his deep, steady kiss as Julian's palms glide gently down smooth pearl silk along her waist and lower back, drawing her flush against his chest.\n\nSIMONE\nStay slow right here, Julian. Let me feel your mouth warm along my neck and your hands steady on me while rain brushes the roof. Nobody owns a single minute of tonight.\n\nHis lips trace softly from the corner of her mouth along her heated jawline to the quiet pulse below her ear and across her smooth collarbone. Her fingertips slip open the buttons of his dark linen shirt, gliding warm across his chest as unhurried breath mingles close in the amber hush.\n\nSIMONE\nRight there, Julian. No four hundred screens, no November clocks, just warm skin and quiet breath until dawn wakes up. Come inside with me now.\n\nWarm palms ease the slender pearl strap softly off her shoulder, warm skin meeting heated skin without rush as she kisses him deep once more beside the bedroom doorway and clicks the amber lamp dark.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 238,
      "timestamp": "2027-10-28T07:45:00Z",
      "scene_title": "Dawn of First-Mover Glass",
      "player_input": "Cutting ten hours and twenty-five minutes past the fade-to-black into crisp Thursday morning light, October 28, at eight-forty-five AM inside our sunlit Southwark kitchen beside two steaming coffee mugs and both brass house keys, I power my phone back on straight into three colliding morning dispatches. First, Clive Henshaw and Gareth Price text from Covent Garden confirming Ewan's brass focus pin AND base-lock dowel passed final sixteen-point-one-decibel seal with four hundred twelve UK and European cinemas linked for tonight's seven-thirty live broadcast at eighty-eight percent northern regional advance; second, Sunday Times correspondent Owen Pritchard flashes an eight-thirty breaking legal alert reporting Thames Broadcast Holdings just filed a formal Court of Appeal notice challenging Mr. Justice Henderson's Chancery dismissal, docketed urgently for Friday, November twelfth, twenty-four hours after Lyttelton films; third, Claire cuts in low on speaker from Lyttelton reporting Rafael's knee held spotless across two full weeks, YET Daniel walked onto our empty Sitka spruce at eight-thirty AM staring silently up at the dark rear circle rail where Ewan's wool baffles bolt in fourteen days. Setting the coffee pot down cleanly beside Simone without flinching, I answer Claire straight: \"Tell Owen Pritchard on the record that Equity UK's TULRCA labor immunity beat Martin Cavendish once and will meet him again in the Court of Appeal on November twelfth; Priya already expected an appellate strike the second Cavendish lost in the Rolls Building. Do NOT rush Daniel off our empty spruce, Claire, and do NOT tell him tonight's four hundred twelve cinemas make his November eleventh single veto disappear. Let him breathe in that empty room until ten o'clock, then tell him Simone, Imogen, Hannah, Harriet, and I are walking across Waterloo Bridge straight after our own unrecorded bows tonight to watch four hundred twelve cinemas report back to St. Martin's Lane with our own eyes.\"",
      "clean_script": "INT. SOUTHWARK BRICK FLAT - KITCHEN - MORNING\n\nFADE IN.\n\n8:45 AM BST / 3:45 AM EDT. Crisp October sun strikes two steaming mugs and both brass keys on the oak counter. Simone reads Clive's and Owen's morning alerts in her charcoal cardigan as Claire speaks low on speaker from Lyttelton.\n\nSIMONE\nFirst-mover morning update first, Julian: Clive and Gareth just stamped Covent Garden's final hardware check at sixteen-point-one decibels with Ewan's focus pin AND base dowel sealed tight. Four hundred twelve UK and European cinemas go live at seven-thirty tonight, with Manchester, Leeds, Glasgow, and Belfast already at eighty-eight percent capacity at twelve pounds a seat.\n\nSimone scrolls one screen lower, her calm dark eyes sharpening instantly onto Owen Pritchard's 8:30 AM alert.\n\nSIMONE\nNow read Owen Pritchard's breaking legal alert from eight-thirty AM: Thames Broadcast Holdings just filed an expedited Court of Appeal notice challenging Mr. Justice Henderson's Chancery dismissal! Worse, look at the hearing date the Court of Appeal clerk just docketed: Friday morning, November twelfth, literally twenty-four hours AFTER Lyttelton's November eleventh capture!\n\nCLAIRE (V.O.)\nQuick Lyttelton deck check too, you two: Rafael's knee cleared two full weeks of eighty-six-second runs without a single twinge, zero swelling! Yet Daniel let himself onto our empty spruce at eight-thirty AM and has been standing dead still staring up at the dark rear circle rail where Ewan's wool baffles bolt in two weeks. He knows tonight Covent Garden goes on four hundred twelve screens first, and his three-week unrecorded sanctuary expires next Thursday.\n\nJULIAN\nTell Owen Pritchard on the record that Equity UK's TULRCA labor immunity beat Martin Cavendish once and will meet him again in the Court of Appeal on November twelfth; Priya already expected an appellate strike the second Cavendish lost in the Rolls Building. Do NOT rush Daniel off our empty spruce, Claire, and do NOT tell him tonight's four hundred twelve cinemas make his November eleventh single veto disappear. Let him breathe in that empty room until ten o'clock, then tell him Simone, Imogen, Hannah, Harriet, and I are walking across Waterloo Bridge straight after our own unrecorded bows tonight to watch four hundred twelve cinemas report back to St. Martin's Lane with our own eyes.\n\nCLAIRE (V.O.)\nCopy that! Giving Daniel quiet room till ten. See you both at Lyttelton; fourteen days until our own glass bolts in.\n\nSimone wraps both hands around her stoneware mug, nodding once with dry, fierce clarity.\n\nSIMONE\nNovember eleventh we film, November twelfth Martin Cavendish walks into the Court of Appeal, and November fifteenth both Broadway and South Bank's schools come due. Tonight we see what four hundred twelve screens actually feel like."
    },
    {
      "beat_id": 239,
      "timestamp": "2027-10-28T21:40:00Z",
      "scene_title": "Four Hundred Twelve Screens From St. Martin's Lane",
      "player_input": "Thirteen hours and fifty-five minutes later on Thursday night, October 28, at ten-forty PM beneath the blazing marquee of Duke of York's Theatre on St. Martin's Lane, moments after Covent Garden's brass-pinned Clean-Glass broadcast wraps across four hundred twelve UK and European cinemas and twenty minutes after our own unrecorded Lyttelton curtain falls across Waterloo Bridge, I walk up beside Simone, Imogen Adeyemi, Daniel, Hannah Doyle, and Harriet Benton to meet Peter Halvorsen, Nadia Patel, Clive Henshaw, Ewan MacAllister, Priya Subramanian, Kenneth Hargrave, and Alistair Finch. Listening as Clive reports sixteen-point-one decibels held spotless across two and a half hours with ninety-four percent capacity across Manchester, Leeds, Glasgow, and Belfast at twelve pounds a seat, certifying Duke of York's independent Chancery audit for Alistair's one-hundred-ten-thousand balance AND wiring twenty-four thousand pounds of Co-Op regional producer share into National Theatre's Youth Access Fund to lift Harriet's tally to thirty-eight thousand of ninety thousand, I watch Imogen tilt a glowing photo of her Manchester mother beaming outside HOME cinema straight toward Daniel. Then Alistair Finch steps cleanly from the lobby lights savoring his European triumph and slides Martin Cavendish's newly served November twelfth Court of Appeal brief into Priya's hand, pointing out dryly that Thames Broadcast is targeting South Bank's November eleventh capture specifically over our public-subsidy and Broadway ties. Facing Alistair under his own blazing lights without flinching or grudging his night, I answer both men straight: \"Take your bow cleanly under these lights, Peter, Nadia, Clive, and Alistair: four hundred twelve cinemas sat dead still inside one unmoving brass-pinned frame, ninety-four percent across northern Britain at twelve pounds just put twenty-four thousand clean pounds behind twelve schools, and your Chancery audit clears one hundred ten thousand spotless. Thank you for handing Priya Cavendish's brief tonight instead of Monday, Alistair: Thames Broadcast admitted they cannot touch Covent Garden, so they are aiming straight at Lyttelton on November twelfth. Tomorrow at five-fifteen on Ewan's spruce, our entire Co-Op locks the final thirteen-day count to November eleventh, twelfth, and fifteenth.\"",
      "clean_script": "EXT. DUKE OF YORK'S THEATRE, ST. MARTIN'S LANE - NIGHT\n\n10:40 PM BST / 5:40 PM EDT. Marquee bulbs gleam over wet paving. Clive, Ewan, Halvorsen, Nadia, Priya, Kenneth, and Alistair greet Julian, Simone, Imogen, Daniel, Hannah, and Harriet off Waterloo Bridge.\n\nCLIVE\nFour hundred twelve cinemas wrapped ten minutes ago! Sixteen-point-one decibels unbroken, zero zoom, zero pan, Ewan's focus pin and base dowel sealed spotless! Manchester, Leeds, Glasgow, and Belfast hit ninety-four percent capacity at twelve pounds a ticket!\n\nHARRIET\nCopenhagen's regional ledger just confirmed twenty-four thousand Co-Op producer pounds straight into National Theatre's Youth Access Fund! Add fourteen thousand from our first two craft matinees and we stand at thirty-eight thousand verified of ninety thousand, fifty-two thousand left before November fifteenth!\n\nImogen tilts her glowing phone toward Daniel: her smiling mother holding a £12 stub outside Manchester HOME cinema. Daniel stares two quiet beats.\n\nDANIEL\nTwelve pounds in Manchester rain, and nobody zoomed an inch into an actor's face. Damn it, Clive... thank you for unplugging that motorized head Monday. Still keeping my veto live, mind you.\n\nAlistair steps calmly from the lobby, cool Mayfair triumph gleaming as he slides a blue-backed Court of Appeal brief into Priya's hand.\n\nALISTAIR\nFour hundred twelve screens cleared cleanly on my own legs, Miss Doyle, and European press is hailing Hargrave already. Before you celebrate too warmly, Priya and Julian, Martin Cavendish served his November twelfth Court of Appeal skeleton thirty minutes ago. Since Covent Garden cleared strictly private, Cavendish aims straight at Lyttelton's November eleventh capture, arguing your public National Theatre subsidy plus Broadway winter bridge prove unlawful commercial tying!\n\nPRIYA\nCavendish gave up attacking Covent Garden and aimed his entire appeal at freezing Lyttelton's final one hundred sixty thousand twenty-four hours after you film!\n\nJULIAN\nTake your bow cleanly under these lights, Peter, Nadia, Clive, and Alistair: four hundred twelve cinemas sat dead still inside one unmoving brass-pinned frame, ninety-four percent across northern Britain at twelve pounds just put twenty-four thousand clean pounds behind twelve schools, and your Chancery audit clears one hundred ten thousand spotless. Thank you for handing Priya Cavendish's brief tonight instead of Monday, Alistair: Thames Broadcast admitted they cannot touch Covent Garden, so they are aiming straight at Lyttelton on November twelfth. Tomorrow at five-fifteen on Ewan's spruce, our entire Co-Op locks the final thirteen-day count to November eleventh, twelfth, and fifteenth.\n\nNADIA PATEL\nFourteen Covent Garden actors locked perpetual residuals tonight across four hundred twelve screens, Julian. Stand steady November eleventh; Covent Garden is sitting in Row Four cheering you on."
    },
    {
      "beat_id": 240,
      "timestamp": "2027-10-29T16:15:00Z",
      "scene_title": "Thirteen Days to Both Clocks",
      "player_input": "Eighteen hours and thirty-five minutes later on Friday afternoon, October 29, at five-fifteen PM on Ewan MacAllister's Sitka spruce deck at Lyttelton beside Beat One's worn white spike tape, Callum's sideways chair, Ewan's flush eighty-six-second knee ramp, and Ewan's twin machined brass focus-lock pin and base-lock dowel resting cleanly atop Gareth Price's open Equity ledger, I stand empty-handed facing Simone, Imogen Adeyemi, Rafael, Hannah Doyle, Callum Reid, Daniel, Claire, Tessa Byrne, Harriet Benton, Ewan, Clive Henshaw, Priya Subramanian, and Kenneth Hargrave while Martha Rosen and Greg Okafor connect live from St. Mark beside Naomi Delgado calling briefly from her sold-out Chicago storefront. Listening as Martha confirms Broadway holds ninety-one-point-four percent post-Clause-Four thaw yet keeps November fifteenth live until our final wire clears, Harriet reports thirty-eight thousand verified with fifty-two thousand left for South Bank's schools and December extension, Priya outlines our November twelfth Court of Appeal brief, and Daniel lays his open palm straight onto Beat One's white spike tape keeping his November eleventh single veto razor-live, I lock all three continents and every ticking clock cleanly onto the Season Four Finale runway: \"Read every clock standing on Ewan's spruce at five-fifteen PM with zero illusions left. Six days until November fourth completes Daniel's three unrecorded weeks; thirteen days until November eleventh puts five sovereign leads inside one unmoving brass-pinned wide frame across four hundred fifty cinemas to clear our one-hundred-sixty-thousand Chancery audit, with Daniel's and all five actors' single vetoes staying live straight to blackout. Fourteen days until November twelfth when Priya meets Cavendish in the Court of Appeal to lock Equity residuals into British law. And seventeen days until November fifteenth when we bury St. Mark's closing docket AND close the last fifty-two thousand pounds for South Bank's schools and December's extension. Zero tricks, zero buyouts, two brass pins holding glass still: Claire, call half-hour, and let us finish what started on white spike tape a year ago.\"",
      "clean_script": "INT. NATIONAL THEATRE SOUTH BANK - LYTTELTON STAGE - LATE AFTERNOON\n\n5:15 PM BST / 12:15 PM EDT. Work-lamps warm Ewan's Sitka spruce, Beat 1's white spike tape, Callum's chair, the flush 86-second ramp, and both machined brass pins atop Gareth's ledger. The London company faces Martha, Greg, and Naomi live on screen.\n\nMARTHA (ON SCREEN)\nWeek Forty-Three at St. Mark holds ninety-one-point-four percent with Clause Four thawed! Still, my November fifteenth closing docket stays on my desk until Lyttelton clears its independent one-hundred-sixty-thousand wire on November eleventh!\n\nHARRIET\nAnd South Bank's Youth Access Fund sits at thirty-eight thousand verified of ninety thousand, leaving fifty-two thousand across our final two craft matinees and November eleventh's four hundred fifty cinemas before November fifteenth five PM!\n\nPRIYA\nEquity UK's respondent skeleton is filed for Friday November twelfth at the Court of Appeal! Kenneth Hargrave and Sir Malcolm sign sworn public-trust affidavits backing our open-ledger guild model Monday!\n\nNAOMI (ON SCREEN)\nFour hundred fifty screens, including Chicago's Music Box booking November eleventh! Hold that spruce ramp smooth, Rafael, and tear it up, Imogen!\n\nDaniel lays his open palm flat against Beat 1's white spike tape beside Ewan's brass pins.\n\nDANIEL\nSix days until my three unrecorded weeks finish clean. Seeing Imogen's mother outside Manchester HOME shook me, Clive. Still, if one decibel breaks eighteen or one appellate lawyer tries softening a pause, my veto pen kills the broadcast dead.\n\nIMOGEN\nFair steel, Daniel! Fifty-two thousand left for twelve schools and four hundred fifty screens waiting!\n\nJULIAN\nRead every clock standing on Ewan's spruce at five-fifteen PM with zero illusions left. Six days until November fourth completes Daniel's three unrecorded weeks; thirteen days until November eleventh puts five sovereign leads inside one unmoving brass-pinned wide frame across four hundred fifty cinemas to clear our one-hundred-sixty-thousand Chancery audit, with Daniel's and all five actors' single vetoes staying live straight to blackout. Fourteen days until November twelfth when Priya meets Cavendish in the Court of Appeal to lock Equity residuals into British law. And seventeen days until November fifteenth when we bury St. Mark's closing docket AND close the last fifty-two thousand pounds for South Bank's schools and December's extension. Zero tricks, zero buyouts, two brass pins holding glass still: Claire, call half-hour, and let us finish what started on white spike tape a year ago.\n\nCLAIRE (OVER HEADSET)\nFive-twenty-two PM! Thirteen days to November eleventh, fourteen to the Court of Appeal, seventeen to November fifteenth! Places for Week Three on live Scottish spruce, company!\n\nFADE OUT."
    }
  ]
}
```

---

## 3. Season 4 Finale Launchpad Brief (Chunk 18: Beats 241-256: *White Spike Tape One Year On: Nov 11 Capture, Nov 12 Court of Appeal & Nov 15 Double Reckoning*)

### Season 4 Act III Settled Ledger (Beats 225-240: Closed & Irreversible)
1. **Unrecorded Opening Night Triumph & NT Finance 94.0% Clearance (Beats 225, 227, 231):** On Thu Oct 14 Opening Night, zero cameras entered Lyttelton; Rafael glided dead level across Ewan MacAllister's flush Sitka spruce ramp through Claire's 86-second Amber Nine crossfade as all five equal leads held 890 patrons through 9 unbroken seconds of unrecorded stillness (edging Opening Week to `93.9%`). Morning 5-star reviews from Robert Gallagher (and 4.5 stars for Halvorsen & Nadia Patel's Duke of York's *Hargrave*) propelled Lyttelton to **`94.6%`** Friday and **`95.1%`** Sunday close, permanently clearing NT Finance's `94.0%` floor (Condition One of `trg_broadway_clause_four_winter_bridge`).
2. **Alistair Finch's £160K Exit Calculus, Clive's Sept 29 Email & The Rolls Building Chancery Ruling (Beats 226-227, 229-233):** Unsealing Thames Broadcast Holdings' High Court Chancery Competition Act Ch. I antitrust & tortious-interference writ at 10:20 PM Oct 14 exposed UK TULRCA/*Albany* labor-exemption law vs. producer-cartel risk. On Friday Oct 15, Alistair Finch tore up Thames Broadcast's 8:00 AM `£160,000` private exit memo because Kenneth Hargrave's Schedule Nine bar and Nadia Patel's 13-to-1 ballot left him zero European cinema distribution without Nordic. When Thames Broadcast subpoenaed Clive Henshaw's frustrated Sept 29 midnight Copenhagen email, Finch and Julian volunteered the full unedited thread into their own bundle proving 6 empty calendar days separated it from Oct 5. On Mon Oct 18 before Mr. Justice Henderson, Priya Subramanian defeated Martin Cavendish KC's freeze motion and protected Barclays' cleared `£90,000` deposit; **`trg_live_capture_broadcast_rights_dilemma`** formally retired and **`trg_chancery_ringfence_capture_audit`** planted cleanly, ring-fencing Duke of York's Oct 28 (`£110K`) and Lyttelton's Nov 11 (`£160K`) into independent non-cross-conditioned audits. Immediately in the corridor, Cavendish delivered Thames Broadcast's permanent cancellation of National Theatre's **`£90,000`** winter youth-education grants.
3. **NT Youth Access Endowment, Clause Four Broadway Thaw & Covent Garden's Pan-Head Duel (Beats 234-236):** When NT Finance gave Harriet Benton until Nov 15 to replace the cancelled £90K youth grant or lose December's extension, Imogen Adeyemi and Kenneth Hargrave sparked **`trg_south_bank_youth_endowment_pledge`** (100% of Co-Op UK £12 regional cinema producer shares + four £15 public craft matinees, zero residual/payroll cuts). On Sun Oct 24, St. Mark closed Week 42 at **`91.6%`** (following Week 41's **`91.2%`**), officially **thawing Clause Four's automatic zero-fee freeze** Monday morning Oct 25 (with Week 43 holding `91.4%`, though Martha's Nov 15 closing docket remains live until Nov 11's £160K clears!). When Ewan caught Finch's contractor mounting a silent 16.2 dB motorized pan-head under Duke of York's tripod, Julian honored Justice Henderson's Chancery Ring-Fence hands-off behind the glass rail while Clive personally unplugged the pan-head, Ewan bolted a machined brass base-lock dowel through the plate at `16.1 dB`, and Nadia enforced Covent Garden's 13-to-1 Equity ballot.
4. **Oct 28 First-Mover Triumph (412 Cinemas) & The Beat 240 Season 4 Finale Runway (Beats 238-240):** On Thu Oct 28, Duke of York's unmoving wide 35mm broadcast cleared Gate One (`£110K`) spotless across **412 cinemas** (`94%` northern UK turnout at £12 a seat), wiring `£24,000` into NT's Youth Access Fund (`+£14,000` from the first two £15 craft matinees = **`£38,000` verified of `£90,000`**, leaving **`£52,000`** due Nov 15) and visibly moving Daniel via Imogen's photo of her Manchester mother outside HOME cinema. Yet Martin Cavendish KC served an expedited **Friday Nov 12 Court of Appeal brief** targeting Lyttelton's Nov 11 `£160K` capture specifically over South Bank's public-subsidy and Broadway bridge. Beat 240 closes Fri Oct 29 5:15 PM on Lyttelton's Sitka spruce facing three converging Season 4 Finale clocks: **Nov 4** (one-year anniversary of Beat 1 & completion of Daniel's 3 unrecorded weeks) -> **Thu Nov 11** (Lyttelton's single brass-pinned Clean-Glass capture across 450 cinemas including Chicago's Music Box, £160K audit, live single vetoes) -> **Fri Nov 12** (Court of Appeal showdown) -> **Mon Nov 15** (St. Mark closing docket & final £52,000 NT youth endowment cutoff)!

### Active Triggers Entering Season 4 Finale (All 8 Live & Colliding)
1. **`trg_offstage_parity_vow`** (`active`: Julian & Simone anchored in Southwark beside Beat 64's Grove Street key & London latch key, approaching Beat 1's Nov 4 one-year anniversary).
2. **`trg_transatlantic_coop_guild_charter`** (`active`: Clause Four thawed Mon Oct 25 after 91.2% + 91.6%; St. Mark holding 91.4% entering Week 43; open-ledger guild governance faces Nov 12 Court of Appeal).
3. **`trg_south_bank_autumn_repertory_transfer`** (`active`: Opening Week cleared NT Finance's 94.0% floor at 95.1% and Week 2 held 95.4%; December extension gated on Nov 15's £90K youth-grant replacement).
4. **`trg_five_seat_repertory_equal_cast_pact`** (`active`: All five leads thriving on Ewan's 86-second flush spruce ramp holding live equal single-veto and perpetual residual rights for Nov 11).
5. **`trg_cross_thames_clean_glass_union_front`** (`active`: Upheld in Chancery under UK TULRCA/*Albany* labor immunity; proven across 412 cinemas Oct 28; defended against Cavendish in Nov 12 Court of Appeal).
6. **`trg_broadway_clause_four_winter_bridge`** (`active`: Conditions 1 & 2 cleared and Clause Four thawed, yet Martha's Nov 15 closing notice stays live until Lyttelton's Nov 11 £160K clears free of appellate freeze).
7. **`trg_chancery_ringfence_capture_audit`** (`active`: Gate One Oct 28 Duke of York's £110K PASSED; Gate Two Nov 11 Lyttelton £160K independent 450-cinema audit pending in 13 days).
8. **`trg_south_bank_youth_endowment_pledge`** (`active`: £38,000 verified of £90,000; final £52,000 due before Nov 15 5:00 PM via remaining two £15 craft matinees + Nov 11's 450 regional cinemas).

### Retired in Chunk 17 (Cleanly Closed In-Scene)
- **`trg_live_capture_broadcast_rights_dilemma`** (`expired` at Beat 233: 45-day Thames Broadcast buyout dilemma permanently terminated by High Court dismissal and converted into `trg_chancery_ringfence_capture_audit`).
