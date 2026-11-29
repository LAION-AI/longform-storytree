# Subagent Rollout Handoff Pack — Chunk 11

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `129` → Beat `144` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2027-03-14T21:15:00Z` (Sunday, Mar 14, 2027 — 09:15 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `16` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `16` JSON beats to `chunk_11_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `12`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 128)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 129,
  "current_clock_iso": "2027-03-14T21:15:00Z",
  "current_day_label": "Sunday, Mar 14, 2027 — 09:15 PM UTC",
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
        "npc_simone: collides with trg_edinburgh_national_repertoire_crucible",
        "pc_julian: collides with trg_transatlantic_coop_guild_charter, trg_edinburgh_national_repertoire_crucible"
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
      "intensity_driver": "season_3_permanent_co_op_model_under_90pct_automatic_fee_freeze_friction",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_edinburgh_national_repertoire_crucible",
        "npc_martha: collides with trg_edinburgh_national_repertoire_crucible",
        "npc_tessa: collides with trg_edinburgh_national_repertoire_crucible",
        "npc_daniel: collides with trg_edinburgh_national_repertoire_crucible"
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_transatlantic_coop_guild_charter",
        "npc_simone: collides with trg_offstage_parity_vow",
        "npc_tessa: collides with trg_transatlantic_coop_guild_charter",
        "npc_martha: collides with trg_transatlantic_coop_guild_charter",
        "npc_daniel: collides with trg_transatlantic_coop_guild_charter"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "royal_court_downstairs",
        "emotional": "warm_unguarded_ease -> serene_sovereign_season_2_completion",
        "producer_patience": "thin",
        "knowledge_gained": "Realized Martha Rosen's audited Week 8 Broadway surplus plus subordinated author/director advances and Robert Gallagher's patron backing can close Royal Court's £190K gap",
        "financial_state": "wired_35k_personal_savings_depleting_cushion"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "en_route_heathrow_to_nyc",
        "age": 28,
        "role": "lead_actress",
        "emotional": "grounded_fierce_partnership -> luminous_unguarded_sensual_joy",
        "artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "celebrated_march_12_promise_kept_in_montreal_with_full_adult_parity",
        "knowledge_gained": "Locked Julian to a concrete March 12 Montreal overlap to negotiate post-April life face to face",
        "physiological": "healthy -> acute_winter_vocal_fatigue"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "galvanized_all_in_authorship -> incandescent_earned_triumph",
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
        "emotional": "galvanized_unshakeable_solidarity -> easy_veteran_command",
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
        "access_security": "open_equity_observer_protocol -> live_producer_and_equity_inspection",
        "physical_condition": "stripped_permanently_to_raw_wooden_boards_and_house_work_lamps"
      }
    },
    "grp_production_equity": {
      "entity_type": "group_or_faction",
      "state": {
        "alert_level": "season_2_settled_season_3_edinburgh_and_coop_launchpad_active",
        "external_stance": "dual_city_open_ledger_coop_operating_cleanly_toward_june_15_edinburgh_gate",
        "resources": "270k_verified_vs_380k_required_after_lindholm_paragraph_7_freeze"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "fiercely_vindicated_resolve -> taut_pioneering_grit",
        "social_relational": "co_founded_permanent_transatlantic_coop_guild_charter_with_tessa_and_both_unions",
        "cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright",
        "knowledge_gained": "Judge Halpern lifted Lindholm's bad-faith freeze with legal fees, releasing £110K to repay Hannah and Chelsea bridge patrons cleanly"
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
        "emotional": "electrified_investigative_respect -> sharp_verified_conviction",
        "knowledge_gained": "Cross-checked Julian's Beat 43 confession and Naomi's 94.1% Wednesday matinee with Owen Pritchard and alerted Julian that Finch received right-of-reply",
        "cognitive_beliefs": "False belief shattered: Julian is not running a secret Svengali trance; he admitted vanity openly and buried the lighter while Lindholm tried to buy the myth"
      }
    },
    "npc_hannah": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "electric_collaborative_flow -> serene_unsentimental_peer_peace",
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
        "emotional": "radiant_unshakeable_command -> serene_earned_broadway_sovereignty",
        "social_relational": "signed_permanent_above_the_title_principal_contract_at_st_mark",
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
        "knowledge_gained": "Learned Alistair Finch is closing an autumn West End deal with the Hargrave literary estate while selling out The Harbour Lease's March 2 gala"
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
        "emotional": "exhausted_combative_frustration -> galvanized_sovereign_ownership",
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
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Both ghost lights are burning cleanly at 9:15 PM London / 5:15 PM New York with St. Mark at 95.1% and Royal Court sold solid",
        "Her spare Grove Street brass key and corner-signed notebook rest warm in Julian's coat pocket while Edinburgh awaits in August"
      ],
      "falsely_believes": [
        "Her remaining four weeks in Montreal will stay peacefully insulated from London's Co-Op fundraising race"
      ],
      "hides": [
        "Deep quiet awe remembering Beat 1 on white spike tape eighteen weeks ago and hearing two free houses tonight"
      ],
      "must_not_know": [
        "That Alistair Finch is already quietly moving against the Co-Op's UK touring grant sponsors ahead of June 15"
      ],
      "nested_tom": [
        "Simone believes Julian finally owns the quietest, strongest craft of his entire life without needing a single prop trick"
      ]
    },
    "npc_daniel": {
      "knows": [
        "Winter Quarters opens March 5 on bare wooden boards with his Guild rights intact",
        "His £40,000 advance and Julian's £35,000 savings remain locked until spring box-office recoupment"
      ],
      "falsely_believes": [
        "Owen Pritchard's Sunday Times front page will be an unvarnished triumphal piece praising Julian"
      ],
      "hides": [
        "Quiet awe realizing he never once regretted betting his play on this room"
      ],
      "must_not_know": [
        "That Owen Pritchard is still printing Beat 90's Entry 02-B and Beat 43's confession verbatim inside the Sunday lead"
      ],
      "nested_tom": [
        "Daniel believes Tessa's bare-boards cut actually fits Winter Quarters' stark inheritance drama better than period paneling"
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
        "All seven principals just signed the 12-month Transatlantic Co-Op Guild Charter with Clause Four's 90% automatic fee suspension intact",
        "A formal letter from the National Theatre's repertoire desk just reached Tessa ten minutes ago"
      ],
      "falsely_believes": [
        "The National Theatre letter is only a standard autumn transfer inquiry for Winter Quarters alone"
      ],
      "hides": [
        "Quiet awe watching Sir Malcolm Aldridge actually sign onto a union-backed open-ledger Broadway-London Co-Op"
      ],
      "must_not_know": [
        "That the invitation actually proposes a massive August Edinburgh & National Theatre Twin-Bill pairing BOTH Winter Quarters AND The Glass Porch with a £240K self-financed June 15 solvency gate"
      ],
      "nested_tom": [
        "Martha believes Julian will carry this Co-Op discipline cleanly into whatever Tessa opens next"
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
        "Winter Quarters just delivered one of London's sharpest bare-stage openings in a decade",
        "The National Theatre's repertoire producer sat two rows behind Robert Gallagher whispering intensely to Tessa"
      ],
      "falsely_believes": [
        "Julian's financial gamble is already completely paid back by tonight's sellout buzz"
      ],
      "hides": [
        "Thrilled journalistic vindication seeing her November NYT story arc pay off across two oceans"
      ],
      "must_not_know": [
        "That Julian's £35,000 personal savings stays locked until May recoupment"
      ],
      "nested_tom": [
        "Nadia believes Robert Gallagher and Owen Pritchard are both writing five-star notices tonight"
      ]
    },
    "npc_hannah": {
      "knows": [
        "Winter Quarters sold out ten weeks on bare timber and Edinburgh's August Twin-Bill invites her to share one rotating stage with Simone, Naomi, Rafael, and Callum",
        "She and Julian stand peer to peer with 2023 Donmar preserved honestly in ink and zero ghosts left between them"
      ],
      "falsely_believes": [
        "Sharing one rotating Edinburgh festival stage with five fiercely independent leads will settle cleanly inside one week of August tech"
      ],
      "hides": [
        "Rare, luminous artistic joy stepping out into Chelsea night air eager for summer"
      ],
      "must_not_know": [
        "What creative and financial collisions five rotating actor-deputies will trigger in Season 3 before June 15"
      ],
      "nested_tom": [
        "Hannah believes Naomi Delgado is going to be the sharpest stage partner she has met in years"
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
        "She holds permanent above-the-title principal and co-lead alternate billing at St. Mark with 94.8% March advance",
        "Her mother and brother arrive from Chicago tomorrow for her marquee debut"
      ],
      "falsely_believes": [
        "Her biggest career leap of 2027 ends here on Forty-Fourth Street"
      ],
      "hides": [
        "Quiet breathless awe signing an above-the-title Broadway principal contract she built strictly on her own craft"
      ],
      "must_not_know": [
        "That Edinburgh International Festival & National Theatre will soon invite both Broadway and London companies into an August twin-bill repertory"
      ],
      "nested_tom": [
        "Naomi believes Simone leaving freely without jealousy proved this company's culture is real"
      ]
    },
    "npc_tessa": {
      "knows": [
        "Julian and Simone both ratified the Edinburgh August Twin-Bill under strict Co-Op rotating-deputy rules",
        "The formal contract arrives on Royal Court's probate table for Sunday night's dual-city wrap"
      ],
      "falsely_believes": [
        "Raising £240,000 self-financed before June 15 will feel easier now that Winter Quarters sold out ten weeks"
      ],
      "hides": [
        "Thrilled anticipation waiting to watch Hannah Doyle and Naomi Delgado share a rehearsal room in Scotland"
      ],
      "must_not_know": [
        "Which specific regional arts sponsors Alistair Finch will quietly try to block before June 15"
      ],
      "nested_tom": [
        "Tessa believes Martha Rosen is going to grin like a shark when she sees Edinburgh's box-office projection Sunday night"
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
        "Julian absorbed his angry pushback without pulling rank, and turning the chair sideways into half-shadow unlocked Act Two completely"
      ],
      "falsely_believes": [
        "That harsh lighting moment was just a lucky accidental fix rather than the whole visual signature that will stun critics on March 5"
      ],
      "hides": [
        "Fierce quiet respect realizing he can lose his temper honestly in Julian's room and come out stronger"
      ],
      "must_not_know": [
        "That Alistair Finch's The Harbour Lease is already drawing £145 corporate sellouts down the road at Duke of York's"
      ],
      "nested_tom": [
        "Callum believes Hannah Doyle now completely trusts Julian's hands-off Row Four discipline"
      ]
    },
    "npc_sir_malcolm": {
      "knows": [
        "Winter Quarters sold out its entire ten-week run in two hours, securing May recoupment",
        "Royal Court still lacks any commercial autumn transfer cushion"
      ],
      "falsely_believes": [
        "Martha Rosen's Monday draft will be a mild marketing alliance rather than a binding joint open-ledger Co-Op charter"
      ],
      "hides": [
        "Respectful curiosity about what Martha Rosen puts on the table Monday at 2:00 PM"
      ],
      "must_not_know": [
        "That Edinburgh International Festival is about to knock on Tessa's door"
      ],
      "nested_tom": [
        "Sir Malcolm believes Julian has earned the right to help shape Royal Court's institutional next chapter"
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
        "Sunday's front page is locked with both Zurich's freeze and Julian's full Entry 02-B/Beat 43 record intact"
      ],
      "falsely_believes": [
        "His professional intersection with Julian and Hannah is mostly over until March 5 reviews"
      ],
      "hides": [
        "Quiet journalist's satisfaction watching a genuinely rare public accountability story go to press cleanly"
      ],
      "must_not_know": [
        "That he will find himself standing beside Robert Gallagher outside Sloane Square in late February comparing both rival openings"
      ],
      "nested_tom": [
        "Owen believes Julian respected him more for refusing to scrub Entry 02-B out of column three"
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
    },
    {
      "chunk_index": 10,
      "beat_range": "113-128",
      "time_span": "2027-01-15T16:02:00Z -> 2027-03-14T21:15:00Z (58d 5h 13m across 16 sequential beats)",
      "summary": "With fifty minutes until Royal Court's 4:45 PM escrow cutoff, Julian fuses Martha's Manhattan motion with an open Co-Op Bond before Sunday Times reporter Owen Pritchard, emptying £35,000 of his own savings; when court clearing delays until Monday, Tessa permanently slashes £13,000 of scenic design to raw boards and Hannah Doyle stakes £15,000 under Equity UK escrow to clear 4:43 PM verification and win a tense 7-2 roll call rejecting Zurich permanently. Judge Halpern lifts Lindholm's bad-faith freeze Monday as Greg Okafor certifies St. Mark's 95.3% January close. Through bare-boards tech friction, Hannah and Callum invent Winter Quarters' sideways-chair staging hands-off; Naomi Delgado claims permanent Broadway co-lead billing at 94.8% advance as Simone departs for Montreal after a Grove Street dawn reckoning. Winter Quarters opens March 5 to five-star sellouts and unsentimental peer peace with Hannah, retiring all seven Season 2 operational triggers while launching Season 3's Transatlantic Co-Op Charter and Edinburgh Twin-Bill Crucible beneath twin 9:15 PM ghost lights."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 123,
      "timestamp": "2027-03-05T21:45:00Z",
      "scene_title": "Opening Curtain at Sloane Square",
      "player_input": "Three days and ten hours later on Friday night, March 5, at 9:45 PM GMT at the shadowed back sound rail of Royal Court's packed downstairs house, with zero director's intercom near my coat and Simone's blank stitched notebook resting closed inside my pocket, I watch completely hands-off as Callum Reid swings his plain wooden chair sideways into half-shadow under Tessa's harsh overhead work-lamp and Hannah Doyle sets the tin probate key onto raw timber across four breathless seconds of sovereign Chelsea silence in front of Robert Gallagher, Owen Pritchard, Nadia Osei, Sir Malcolm Aldridge, Tessa Byrne, Daniel, and Gareth Price. When the final blackout snaps and four hundred Londoners erupt onto their feet while Gareth closes the rehearsal ledger cleanly, I step down the side aisle toward Tessa, Daniel, and Gareth once the curtain calls settle and honor the company's triumph without claiming a single bow: \"Four full seconds of dead silence on bare wooden boards, Daniel, and not one whisper from the back rail. Look at Row Four: Robert Gallagher is standing, Owen Pritchard stopped taking notes ten minutes ago, Nadia Osei is grinning straight across the aisle, and even Sir Malcolm's two dissenting Finance trustees are clapping on their feet. Gareth, stamp tonight's final entry closed so we formally retire both the No-Ghosts Covenant and the Sloane Square Open-Minutes transfer trigger into permanent house bylaws. Daniel, go take your author's bow beside Hannah and Callum; I am waiting right here on the side aisle.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS AUDITORIUM - NIGHT\n\n9:45 PM GMT. Packed four-hundred-seat house dead silent. Under one harsh work-lamp on raw timber, Callum sits sideways in half-shadow as Hannah lays the tin key gently down for four breathless seconds before the final line. Blackout. Four hundred Londoners erupt standing as Julian walks down the side aisle to Daniel, Tessa, Gareth, and Sir Malcolm.\n\nJULIAN\nFour full seconds of dead silence on bare wooden boards, Daniel, and not one whisper from the back rail. Look at Row Four: Robert Gallagher is standing, Owen Pritchard stopped taking notes ten minutes ago, Nadia Osei is grinning straight across the aisle, and even Sir Malcolm's two dissenting Finance trustees are clapping on their feet. Gareth, stamp tonight's final entry closed so we formally retire both the No-Ghosts Covenant and the Sloane Square Open-Minutes transfer trigger into permanent house bylaws. Daniel, go take your author's bow beside Hannah and Callum; I am waiting right here on the side aisle.\n\nGareth Price stamps the final open page of Royal Court's rehearsal binder firmly beneath the house exit light with deep, unsentimental union pride.\n\nGARETH\nOpening Night logged and closed at nine-forty-eight PM: zero biographical extraction, zero closed-door notes, and every actor discovery credited openly in ink. The Winter Quarters No-Ghosts Covenant and the Sloane Square Open-Minutes transfer charter are fulfilled in full and embedded permanently into Royal Court governance.\n\nDaniel steps briskly toward the stage stairs, clapping Julian's shoulder once with fierce, quiet joy.\n\nDANIEL\nSixteen weeks ago I wanted to punch you in Row Four, Julian. Tonight four hundred Chelsea strangers forgot to breathe on raw timber. Wait right here.\n\nNadia Osei leans past Robert Gallagher from Row Four, holding her notebook aloft over the applause.\n\nNADIA\nWait until New York reads this tomorrow morning, Julian! And look two rows behind Robert: the National Theatre's repertoire producer has not stopped whispering to Tessa since Act One!\n\nTessa laughs once in the aisle glow as Sir Malcolm Aldridge extends one dry, firm City handshake to Julian.\n\nSIR MALCOLM\nThose two finance trustees just whispered that they owe you an apology, Julian, and I told them not to bother; the box office tomorrow morning will speak louder. Well done.\n\nTESSA\nGive the press twenty minutes in the bar, Julian, then come back onstage. Hannah asked for five quiet minutes on the boards once the house clears."
    },
    {
      "beat_id": 124,
      "timestamp": "2027-03-05T23:20:00Z",
      "scene_title": "Unsentimental Peace in the Wings",
      "player_input": "Ninety-five minutes later at 11:20 PM GMT, once the press bar empties and Gareth Price and Tessa Byrne finish locking the lobby glass at the top of the stairs, I walk back down onto Royal Court's quiet bare wooden stage where Hannah Doyle stands alone beside the probate table and the angled wooden chair, right where she first tested me empty-handed in December. Drawing Simone's plain stitched notebook from my wool coat and laying it flat beside the tin key without asking for absolution or rewriting history, I meet her eyes squarely as an equal: \"Ten weeks ago on this exact timber, Hannah, you told me not to ask you to forgive 2023 Donmar, and I am still not asking tonight. Whatever happened in that room four years ago stays on the record right beside Entry Zero-Two-B in Equity's binder; tonight does not erase one line of it. I only wanted to stand on these raw boards once after the crowd went home and thank you straight for pinning my notebook shut in January when my old reflex reached for a dirty leak, and for trusting Callum's chair tonight. Tell me plainly where you and I stand now that the curtain is up.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - LATE NIGHT\n\n11:20 PM GMT. Empty stalls fade into soft shadow behind one warm stage lamp. Hannah Doyle stands in her heavy wool coat beside the probate table and Callum's angled wooden chair as Julian steps onto the raw timber and sets his plain stitched notebook beside the tin key.\n\nJULIAN\nTen weeks ago on this exact timber, Hannah, you told me not to ask you to forgive 2023 Donmar, and I am still not asking tonight. Whatever happened in that room four years ago stays on the record right beside Entry Zero-Two-B in Equity's binder; tonight does not erase one line of it. I only wanted to stand on these raw boards once after the crowd went home and thank you straight for pinning my notebook shut in January when my old reflex reached for a dirty leak, and for trusting Callum's chair tonight. Tell me plainly where you and I stand now that the curtain is up.\n\nHannah looks down at the plain stitched notebook beside the tin key, a dry, unguarded half-smile softening the sharp corner of her mouth.\n\nHANNAH\nYou finally learned how to stand in an empty theater without auditioning for grace, Julian. No, 2023 Donmar does not vanish, and neither does Entry Zero-Two-B. Both stay in ink so neither of us ever lies about where we came from. What died tonight is the ghost between us. You emptied your own New York savings without asking for applause, you stayed quiet in Row Four when Callum lost his temper, and you let four hundred people hear two actors breathe without your thumb on the pulse.\n\nHannah lifts a plain black biro from her coat pocket, opens the stitched notebook's first blank corner, writes one crisp date and her initials right below Gareth's closing minute stamp, and slides it smoothly back across the timber.\n\nHANNAH\nPeer to peer, Julian. Neither of us owes the other a ghost anymore, and if Daniel ever writes a third play half as sharp as this one under open Equity minutes, send it to my agent first, not Alistair Finch.\n\nFrom the top of the aisle steps, Tessa calls softly down beside Gareth Price holding her brass theater keys.\n\nTESSA\nMorning papers hit the desk at ten-thirty sharp tomorrow, you two, along with Martha Rosen on speaker from New York and Sir Malcolm's real balance sheet. Go sleep before London wakes up.\n\nHannah slings her scarf neatly over one shoulder and touches the wooden chair back once in passing.\n\nHANNAH\nGoodnight, Julian. Tell Simone in Montreal she picked the right notebook for your coat pocket."
    },
    {
      "beat_id": 125,
      "timestamp": "2027-03-06T10:30:00Z",
      "scene_title": "Morning Papers and the Real Ledger",
      "player_input": "Eleven hours and ten minutes later on Saturday morning, March 6, at 10:30 AM GMT inside Royal Court's sunlit boardroom, with Robert Gallagher's five-star notice, Owen Pritchard's early digital rave, and Nadia Osei's New York Times dispatch spread across the oak beside Tessa's box-office printout showing all ten weeks sold out in two hours, I listen steadily beside Tessa, Daniel, and Sir Malcolm Aldridge as Martha Rosen connects live on speaker from Manhattan holding Arthur Lindholm's final Zurich cable, refusing to let five-star reviews mask the permanent financial cost sitting on our books: \"Ten sold-out weeks on Sloane Square and ninety-four-point-six percent winter average at St. Mark close every promise we signed in November, Martha and Sir Malcolm, so let us retire the Spring Floor and Open-Door London Charter cleanly right now. Now drop the victory champagne and read the real ledger aloud without blinking. My thirty-five thousand pounds of savings and Daniel's forty thousand stay locked in recoupment escrow until late May, neither house holds a corporate cash cushion anymore, and Arthur Lindholm just sent his final Zurich cable settling Manhattan's court fees. Read us his last paragraph verbatim, Martha, because if he is right about autumn commercial venues pricing independent houses out, five stars will not save us in October.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - MORNING\n\n10:30 AM GMT. Crisp spring sun crosses morning reviews from Robert Gallagher, Owen Pritchard, and Nadia Osei beside a stamped ten-week sellout report. Julian, Tessa, Daniel, and Sir Malcolm sit around the oak table as Martha Rosen speaks live from New York.\n\nJULIAN\nTen sold-out weeks on Sloane Square and ninety-four-point-six percent winter average at St. Mark close every promise we signed in November, Martha and Sir Malcolm, so let us retire the Spring Floor and Open-Door London Charter cleanly right now. Now drop the victory champagne and read the real ledger aloud without blinking. My thirty-five thousand pounds of savings and Daniel's forty thousand stay locked in recoupment escrow until late May, neither house holds a corporate cash cushion anymore, and Arthur Lindholm just sent his final Zurich cable settling Manhattan's court fees. Read us his last paragraph verbatim, Martha, because if he is right about autumn commercial venues pricing independent houses out, five stars will not save us in October.\n\nMartha's sharp New York voice crackles evenly across the oak table, unsentimental and dead focused.\n\nMARTHA (V.O.)\nHere is Lindholm's closing paragraph word for word: 'Legal costs settled in full. My theatrical division closes its ledger on St. Mark permanently. Enjoy your spring notices, Martha; independent open-charter houses still lack institutional scale, and commercial syndicates will price you off every major autumn touring stage before November.' Cold bastard, and he is half-right. St. Mark closed ninety-four-point-six percent without touching a dime of non-competes, yet without his two-point-two-million war chest, both our houses run razor-thin.\n\nSir Malcolm adjusts his tortoiseshell spectacles, tapping the ten-week sellout sheet beside Royal Court's cash-flow column.\n\nSIR MALCOLM\nOur ten-week sellout clears eighty-eight percent cleanly and guarantees recoupment by late May, Julian, yet you remain personally illiquid until then and Royal Court holds zero commercial transfer reserve. Still, credit due: both halves of your November charter, Broadway above ninety-two percent without non-competes and an actor-ratified London opening, are fulfilled in full. Consider that compact retired with honour.\n\nTessa glances across the table at Daniel and Julian, tapping a fresh folder stamped with Equity UK and US letterhead.\n\nTESSA\nMeanwhile The Harbour Lease already dropped twenty percent in secondary bookings after Owen's morning piece, which only means Alistair Finch will push twice as hard with his Hargrave literary estate this autumn. Martha, you hinted at a structural answer last night.\n\nMARTHA (V.O.)\nI am sending Tessa and Gareth a draft charter before Monday noon. If single independent theaters get crushed alone by commercial syndicates, stop acting like single theaters. Convene both boards and both unions Monday at two PM London time.\n\nDANIEL\nA permanent Broadway-London co-op guild model? Careful what you wish for, Martha; Sir Malcolm's finance committee is going to read every clause with a magnifying glass."
    },
    {
      "beat_id": 126,
      "timestamp": "2027-03-08T14:00:00Z",
      "scene_title": "The Transatlantic Co-Op Charter",
      "player_input": "Two days later on Monday afternoon, March 8, at 2:00 PM GMT inside Royal Court's boardroom with Martha Rosen and Greg Okafor live on the transatlantic screen from St. Mark alongside Tessa Byrne, Daniel, Gareth Price, and Sir Malcolm Aldridge, reading Martha's unsparing twelve-month Broadway-London Co-Op Guild Charter clause by clause as she bluntly warns Tessa and Daniel that its ninety-percent automatic fee-suspension floor could wipe both theaters out in one bad autumn season without billionaire rescue money, I pick up Sir Malcolm's pen cleanly and bind myself to the exact hard teeth of the charter: \"Martha is right not to sugarcoat a single line of Clause Four, Daniel and Tessa. If we turn this winter's survival coalition into a permanent Broadway-London Co-Op Guild Charter, it cannot be a warm press release; it has to carry real risk. No billionaire equity buyouts without unanimous Ensemble and Guild Council ratification, open-book profit sharing with actors, writers, and stage managers on every co-production, and if either St. Mark or Royal Court drops below ninety-point-zero percent paid capacity for two straight weeks, producer and director front-end fees freeze automatically so cast payroll never bleeds first. Put my signature right under Martha's and Tessa's; we live by the exact standard we fought for.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - AFTERNOON\n\n2:00 PM GMT. Thick blue-bound charter drafts sit open across the oak table before Julian, Tessa, Daniel, Gareth Price, and Sir Malcolm as Martha Rosen and Greg Okafor join live on video from Manhattan.\n\nMARTHA (ON SCREEN)\nStop smiling like we just invented theater utopia, Tessa and Daniel, and read Clause Four twice! If you sign this Transatlantic Co-Op Guild Charter today, you lock out every billionaire rescue buyout unless actors, writers, and both Equity unions vote yes unanimously. Worse: if either St. Mark or Royal Court slips below ninety percent paid capacity for two straight weeks, my producer fees and Julian's director fees freeze to zero automatically while cast payroll keeps running! One bad autumn storm without an institutional anchor transfer could bankrupt both houses together. Tell me you actually understand that before anybody touches ink!\n\nSilence settles cool over the oak table. Julian lifts Sir Malcolm's pen calmly and meets Martha's glare squarely on screen.\n\nJULIAN\nMartha is right not to sugarcoat a single line of Clause Four, Daniel and Tessa. If we turn this winter's survival coalition into a permanent Broadway-London Co-Op Guild Charter, it cannot be a warm press release; it has to carry real risk. No billionaire equity buyouts without unanimous Ensemble and Guild Council ratification, open-book profit sharing with actors, writers, and stage managers on every co-production, and if either St. Mark or Royal Court drops below ninety-point-zero percent paid capacity for two straight weeks, producer and director front-end fees freeze automatically so cast payroll never bleeds first. Put my signature right under Martha's and Tessa's; we live by the exact standard we fought for.\n\nSir Malcolm studies Clause Four for two silent seconds, then signs squarely as Royal Court Chair beside Tessa's clean ink.\n\nSIR MALCOLM\nAudited quarterly solvency review written into Schedule B, zero hidden cross-subsidies, and creators absorbing downside risk ahead of staff payroll. For the first time in thirty years of charity law, a theatrical charter makes fiscal sense. Signed.\n\nDaniel signs cleanly below Julian's name, glancing up toward Greg Okafor and Gareth Price.\n\nDANIEL\nDramatists Guild riders locked straight into the Co-Op template too, Martha. Every pause, every profit point, in daylight.\n\nGREG (ON SCREEN)\nEquity US countersigns beside Gareth Price right now. Two cities, one open-ledger guild standard.\n\nGARETH\nAnd Martha, since you mentioned needing an anchor institutional transfer before autumn, ask Tessa what letter just landed from the National Theatre's repertoire desk ten minutes ago."
    },
    {
      "beat_id": 127,
      "timestamp": "2027-03-13T02:15:00Z",
      "scene_title": "Edinburgh Calling and Quebec Snow",
      "player_input": "Four days and twelve hours later on Friday night, March 12, at 9:15 PM EST inside Simone's snowbound Montreal hotel loft, honoring my Beat 122 dawn promise on my own dime while Quebec snow falls thick past tall amber-lit windows, I read Tessa Byrne's forwarded Edinburgh International Festival and National Theatre Twin-Bill invitation straight beside Simone on the open laptop as Tessa speaks briefly from late-night London, accept the August repertory crucible on strict Co-Op rotating-deputy terms with a hard June fifteenth two-hundred-forty-thousand-pound self-financed solvency gate, and then snap the laptop completely shut across the room under the Offstage Parity Rule to meet Simone cleanly without a single schedule left between us: \"Tell the National Theatre and Edinburgh yes in principle tonight, Tessa, strictly under our new Co-Op Charter and zero billionaire money: Winter Quarters and The Glass Porch sharing one August festival stage, with Hannah, Simone, Naomi, Rafael, and Callum rotating ensemble rehearsal leadership under open Equity minutes and a hard June fifteenth cutoff to clear two hundred forty thousand pounds self-financed against Alistair Finch's autumn Hargrave push. Send the contract to Sloane Square for Sunday night, and goodnight, London. Laptop shut, Simone. March twelfth as promised, snow outside the glass, and zero theater clocks left in this room until sunrise.\"",
      "clean_script": "INT. SIMONE'S MONTREAL HOTEL LOFT - NIGHT\n\n9:15 PM EST. Thick Quebec snow drifts past tall dark glass. Julian sits close beside Simone on the low sofa reading Tessa Byrne's official Edinburgh International Festival and National Theatre Twin-Bill PDF while Tessa speaks briefly from London.\n\nTESSA (ON SCREEN)\nAlistair Finch just signed the Hargrave literary estate for October West End press, Julian, and the National Theatre answered three hours ago: an August 2027 Edinburgh International Festival Twin-Bill pairing Winter Quarters with Hannah and Callum right beside The Glass Porch with Simone, Naomi, and Rafael on one rotating festival stage. The catch is brutal: zero billionaire rescue equity, rotating actor rehearsal deputies, and two hundred forty thousand pounds self-financed by our new Co-Op before June fifteenth or the slot dies.\n\nSimone glances from the glowing contract straight into Julian's eyes with a quick, fearless spark of recognition.\n\nSIMONE\nAll five of us rotating one August stage in Scotland, Naomi and Hannah and Rafael and Callum under open minutes, while Finch buys velvet drapes for October? Tell Tessa yes right now, Julian, and then close that laptop before I throw it into Quebec snow.\n\nJULIAN\nTell the National Theatre and Edinburgh yes in principle tonight, Tessa, strictly under our new Co-Op Charter and zero billionaire money: Winter Quarters and The Glass Porch sharing one August festival stage, with Hannah, Simone, Naomi, Rafael, and Callum rotating ensemble rehearsal leadership under open Equity minutes and a hard June fifteenth cutoff to clear two hundred forty thousand pounds self-financed against Alistair Finch's autumn Hargrave push. Send the contract to Sloane Square for Sunday night, and goodnight, London. Laptop shut, Simone. March twelfth as promised, snow outside the glass, and zero theater clocks left in this room until sunrise.\n\nTessa laughs softly as Julian clicks the screen dark and sets the closed laptop cleanly across the room.\n\nTESSA (ON SCREEN)\nEdinburgh Crucible logged and sent for Sunday night, you two. Enjoy Montreal snow!\n\nJulian returns smoothly to the amber-lit sofa. Simone leans straight into his warmth, lifting her hands to cup the cold-reddened line of his jaw with an unhurried, quiet smile.\n\nSIMONE\nMarch twelfth, on your own dime, and you even brought Scotland in your coat pocket. Now stop thinking about June fifteenth and kiss me properly, Julian.\n\nHis mouth finds hers slow and warm against the hush of falling snow, lips parting easily as her fingers slip beneath his open flannel collar and his palms trace the soft curve of her waist and warm shoulder.\n\nSIMONE\nStay right here where I can feel your breath on my neck. No five time zones tonight.\n\nJulian's lips brush gently along her jaw to the warm pulse below her ear and smooth collarbone, soft unhurried laughter mingling with quiet breath as she draws him down into the warm glow beside the snowy window and reaches lightly to click the brass lamp dark.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 128,
      "timestamp": "2027-03-14T21:15:00Z",
      "scene_title": "Two Ghost Lights, Zero Leashes",
      "player_input": "Fading in across the Atlantic on Sunday night, March 14, at 9:15 PM GMT back on Royal Court's quiet raw wooden stage beneath one warm ghost light, with Hannah Doyle, Daniel, Tessa Byrne, Callum Reid, and Gareth Price closing Sunday night beside the open August Edinburgh contract and the unlocked Equity minutes binder while my phone rests on the probate table linking Claire, Naomi Delgado, and Rafael beneath St. Mark's ghost light right after Broadway's ninety-five-point-one percent Sunday matinee bows alongside Simone calling in from Montreal, I rest one hand lightly over Simone's brass house key and corner-signed notebook inside my coat pocket and answer Beat One's nine-fifteen question across both oceans cleanly: \"Nine-fifteen London time, five-fifteen on West Forty-Fourth Street, and two warm ghost lights burning over two stages nobody owns behind closed doors. Naomi and Rafael just closed Sunday matinee at ninety-five-point-one percent, Hannah and Callum sold out ten straight weeks on raw timber, and that brass lighter stays locked in Equity's vault forever. Eighteen weeks ago on white spike tape at nine-fifteen, Simone asked whether I clicked a cue to save a scene or just prove I still could. Listen to both empty houses tonight: zero cues, zero leashes, an open Co-Op Charter, and two hundred forty thousand pounds to raise cleanly before June fifteenth so all five of you share one Scottish stage in August. Goodnight, Broadway; goodnight, Montreal; goodnight, Sloane Square.\"",
      "clean_script": "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - NIGHT\n\nFADE IN.\n\n9:15 PM GMT. One warm ghost light glows over raw unpainted timber, the probate table, and Callum's sideways wooden chair. Gareth Price sets the unlocked open-minutes ledger beside the printed Edinburgh Twin-Bill contract and Julian's speakerphone linking St. Mark's stage in New York and Simone in Montreal. Hannah, Daniel, Tessa, and Callum stand easy in winter coats beside Julian.\n\nJULIAN\nNine-fifteen London time, five-fifteen on West Forty-Fourth Street, and two warm ghost lights burning over two stages nobody owns behind closed doors. Naomi and Rafael just closed Sunday matinee at ninety-five-point-one percent, Hannah and Callum sold out ten straight weeks on raw timber, and that brass lighter stays locked in Equity's vault forever. Eighteen weeks ago on white spike tape at nine-fifteen, Simone asked whether I clicked a cue to save a scene or just prove I still could. Listen to both empty houses tonight: zero cues, zero leashes, an open Co-Op Charter, and two hundred forty thousand pounds to raise cleanly before June fifteenth so all five of you share one Scottish stage in August. Goodnight, Broadway; goodnight, Montreal; goodnight, Sloane Square.\n\nStatic clicks warmly across the Atlantic from St. Mark's stage-management desk as Claire sets Broadway's ghost light on Beat One's worn white spike tape.\n\nCLAIRE (V.O.)\nNine-fifteen London, five-sixteen New York: St. Mark ghost light set cleanly at ninety-five-point-one percent, zero notes called, and both unions holding open books.\n\nNAOMI (V.O.)\nTell Hannah Doyle to keep that wooden chair warm for August, Julian. Rafael and I are already sharpening our diagonals for Scotland.\n\nHannah laughs softly beside Callum under Royal Court's warm halo, tapping the open Edinburgh contract once with two gloved fingers.\n\nHANNAH\nJune fifteenth, two hundred forty thousand pounds in daylight, zero billionaire shortcuts, and Alistair Finch sharpening his autumn knives in Mayfair. Tell Naomi we will meet her on the boards in Edinburgh, peer to peer.\n\nDaniel closes his coat collar, nodding once at Tessa and Julian with quiet, unhurried satisfaction.\n\nDANIEL\nTwo cities breathing on their own, Julian. No red pen needed tonight.\n\nSimone's clear, warm voice arrives last from Montreal snow, calm and completely unmasked.\n\nSIMONE (V.O.)\nLeave the open-minutes book right under the ghost light, Julian, keep my Grove Street key warm in your pocket, and let both fourth walls breathe until August. Goodnight, everyone.\n\nThe speaker line clicks softly off. Side by side in winter coats, Julian, Hannah, Daniel, Tessa, Callum, and Gareth step quietly off Royal Court's raw timber toward Chelsea night air, leaving one warm ghost light burning steady beside the unlocked minutes book and the open Edinburgh contract.\n\nFADE OUT."
    }
  ]
}
```

---

## 3. Season 3 Launchpad Brief (Chunk 11: Beats 129-144 — *The Co-Op Test & Road to Edinburgh*)

### Season 2 Finale Settled Ledger (Beats 113-128 — Closed & Irreversible)
1. **The 4:43 PM Escrow Miracle & Real Permanent Costs:** Refusing a false binary in Royal Court's cafe (Beat 113), Julian fused Martha's Manhattan motion with a public Co-Op Bond—liquidating **£35,000 of his own personal New York savings** (wiping his liquid cushion to zero until May recoupment), subordinating 100% of Year-1 London royalties beside Daniel's £40K advance, and laying his signed 5:00 PM resignation sheet beside **Owen Pritchard's** recorder. Because Manhattan Judge Halpern granted only an expedited Monday release, **Tessa Byrne** permanently slashed **£13,000** off *Winter Quarters'* scenic design (stripping the show to raw wooden boards and house work-lamps) while **Hannah Doyle** staked **£15,000** of her own BBC residuals strictly under Equity UK escrow to clear external audit at **4:43 PM GMT** (Beat 114, retiring `trg_transatlantic_arts_escrow_counteroffer`). At 5:04 PM, Royal Court passed a tense **7-2 split roll call** (two Finance trustees dissenting over zero commercial safety net), permanently removing Philippa Shaw, rejecting Zurich, and retiring `trg_boardroom_watermark_audit_pact` (Beat 115).
2. **Unvarnished Press, Manhattan Release & Bare-Boards Tech Crucible:** At 6:00 PM print lock (Beat 116), Owen Pritchard ran *"How a Billionaire's Freeze and a Cropped Memo Failed to Buy Sloane Square"*—printing Julian's Entry 02-B and Beat 43 confession verbatim in column three with zero hero wash. Monday Jan 18 (Beat 117), Judge Halpern lifted Lindholm's freeze with legal fees, repaying Hannah's £15K and Chelsea bridge pledges while **Greg Okafor** certified St. Mark's **95.3%** January close, retiring `trg_january_bridge_cure_compact`. In brutal February bare-boards tech (Beat 118), exhausted **Callum Reid** snapped at Daniel and Julian over overhead glare; Julian stayed hands-off in Row Four while Hannah and Callum invented the devastating **sideways-chair half-shadow staging** logged openly by Gareth.
3. **Naomi's Broadway Sovereignty, Rival West End Verdict & Adult Parity:** **Robert Gallagher** and Owen confirmed Alistair Finch's *The Harbour Lease* at Duke of York's was commercially slick at £145 corporate tickets yet emotionally vacuum-sealed next to Chelsea's timber (Beat 119). On March 1 (Beat 120), Julian flew 48 hours to New York as **Naomi Delgado** signed a permanent above-the-title Broadway principal/co-lead alternate contract opposite **Rafael** (**94.8%** March advance), retiring `trg_standby_sovereignty_clause` cleanly as Simone departed for Montreal. After an unmasked Grove Street night (Beat 121), Simone's sharp dawn aftermath reckoning (Beat 122) locked Julian to a concrete **March 12 Montreal overlap** on his own dime.
4. **March 5 Opening Curtain, Unsentimental Peace & Dual-City 9:15 PM Curtain:** Standing hands-off at Royal Court's back rail (Beat 123), Julian watched Hannah and Callum's four-second bare-boards silence bring 400 Londoners to their feet—selling out all 10 weeks in two hours, dropping *The Harbour Lease*'s secondary bookings 20%, and retiring `trg_winter_quarters_no_ghosts_protocol` & `trg_royal_court_open_minutes` into permanent house bylaws. On Beat 85's empty stage (Beat 124), Hannah explicitly kept 2023 Donmar and Entry 02-B truthfully in ink while burying the ghost peer to peer and corner-signing Simone's stitched notebook. After **Arthur Lindholm** settled Manhattan fees and exited St. Mark's ledger warning independent houses lack autumn scale (Beat 125, retiring `trg_london_open_door_compact`), Season 2 closed at **9:15 PM Sunday March 14 (Beat 128)** echoing Beat 1 and Beat 64 across twin warm ghost lights in London and Broadway (95.1% Sunday matinee) plus Simone in Montreal.

### Active Triggers Launching Season 3 (Exactly 3 Active — 7 Season 2 Triggers Cleanly Retired)
1. **`trg_offstage_parity_vow`** (`active` — Julian & Simone): Peak healed adult parity carried cleanly forward after Julian kept his March 12 Montreal promise in person (Beat 127); Simone wraps her Montreal film in late April before returning to St. Mark and preparing for August Edinburgh.
2. **`trg_transatlantic_coop_guild_charter`** (`active` — Planted Beat 126: Julian, Martha, Tessa, Daniel, Gareth, Greg, Sir Malcolm): 12-month permanent Broadway-London open-ledger Co-Op Guild Charter featuring open-book profit sharing, unanimous Ensemble & Guild Council veto over billionaire buyouts, and **Clause Four's brutal automatic suspension of director and producer front-end fees whenever either house dips below 90.0% capacity for two consecutive weeks**—making autumn solvency perilously real.
3. **`trg_edinburgh_national_repertoire_crucible`** (`active` — Planted Beat 127: Julian, Simone, Hannah, Naomi, Rafael, Callum, Tessa, Martha, Daniel, Alistair): Official August 2027 **Edinburgh International Festival & National Theatre Twin-Bill Repertory** invitation pairing *Winter Quarters* (Hannah & Callum) and *The Glass Porch* (Simone, Naomi & Rafael) on one rotating stage with rotating actor-led rehearsal deputies, zero central autocratic reversion, and a hard **June 15 £240,000 self-financed Co-Op touring solvency gate** directly opposed by **Alistair Finch's October Hargrave Literary Estate West End transfer** and UK sponsor squeeze.
