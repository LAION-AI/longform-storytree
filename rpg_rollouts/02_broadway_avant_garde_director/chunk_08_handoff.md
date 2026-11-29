# Subagent Rollout Handoff Pack — Chunk 08

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `81` → Beat `96` (`16` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-12-16T17:15:00Z` (Wednesday, Dec 16, 2026 — 05:15 PM UTC)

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
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 81,
  "current_clock_iso": "2026-12-16T17:15:00Z",
  "current_day_label": "Wednesday, Dec 16, 2026 — 05:15 PM UTC",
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
      "intensity_driver": "transatlantic_calendar_reflex_caught_and_disarmed_cleanly",
      "collision_warnings": [
        "npc_simone: collides with trg_london_open_door_compact, trg_standby_sovereignty_clause",
        "pc_julian: collides with trg_london_open_door_compact, trg_standby_sovereignty_clause, trg_royal_court_open_minutes"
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_standby_sovereignty_clause, trg_royal_court_open_minutes",
        "npc_martha: collides with trg_standby_sovereignty_clause",
        "npc_daniel: collides with trg_royal_court_open_minutes",
        "npc_rafael: collides with trg_standby_sovereignty_clause",
        "npc_simone: collides with trg_offstage_parity_vow, trg_standby_sovereignty_clause",
        "npc_hannah: collides with trg_royal_court_open_minutes",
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
      "alert": "TIMER_TICKING (0.0h / 168.0h)",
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
        "pc_julian: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_royal_court_open_minutes",
        "npc_rafael: collides with trg_london_open_door_compact",
        "npc_simone: collides with trg_offstage_parity_vow, trg_london_open_door_compact",
        "npc_martha: collides with trg_london_open_door_compact"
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
      "intensity_driver": "clause_14_pivot_to_winter_quarters_and_hannah_doyle_monday_london_ultimatum",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_london_open_door_compact, trg_standby_sovereignty_clause",
        "npc_daniel: collides with trg_london_open_door_compact",
        "npc_hannah: collides with trg_london_open_door_compact",
        "npc_lindholm: collides with trg_london_open_door_compact"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_julian": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "emotional": "razor_focused",
        "producer_patience": "thin",
        "knowledge_gained": "Received Hannah Doyle's direct text from JFK requesting noon coffee on Ninth Avenue before tonight's Critics' Preview"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "simone_apartment",
        "age": 28,
        "role": "lead_actress",
        "emotional": "radiant_unthreatened_exhilaration -> clear_eyed_transatlantic_courage",
        "artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "deepened_transatlantic_trust_through_unarmed_candor",
        "knowledge_gained": "Learned Hannah Doyle demanded Julian fly alone to London Monday to read Scene One of Winter Quarters on an empty stage",
        "physiological": "healthy -> acute_winter_vocal_fatigue"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "dry_startled_focus -> fierce_visionary_clarity",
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
        "emotional": "gritty_collaborative_strain -> steady_all_in_grit",
        "social_relational": "negotiated_original_diagonal_blocking_directly_with_naomi",
        "knowledge_gained": "Learned Simone's Montreal departure moved up ten days, accelerating Naomi Delgado's live Broadway test matinee",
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
        "alert_level": "wednesday_surprise_inspection_live -> cleared_for_first_preview",
        "external_stance": "clause_14_blocks_glass_porch_uk_transfer_for_18_months",
        "resources": "week_4_capacity_92_3pct_wednesday_projected_91_4pct"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "stunned_exhilarated_vindication -> razor_combative_alarm",
        "social_relational": "severed_financial_dependence_on_lindholm_via_lean_domestic_bridge",
        "cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright",
        "knowledge_gained": "Learned Alistair Finch served Royal Court a formal UK right-of-first-refusal challenge citing Clause 14 of Arthur Lindholm's Season 1 seed-development agreement"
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
        "emotional": "sharp_unsentimental_scrutiny -> electrified_investigative_respect",
        "knowledge_gained": "Learned on the record that Alistair Finch offered Daniel $300K beside the freight elevator to kill Royal Court's open-minutes charter, and accepted an open invitation to watch Naomi Delgado's Thursday put-in",
        "cognitive_beliefs": "False belief shattered: Julian is not running a secret Svengali trance; he admitted vanity openly and buried the lighter while Lindholm tried to buy the myth"
      }
    },
    "npc_hannah": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "exacting_institutional_rigor -> stark_earned_acknowledgment",
        "knowledge_gained": "Verified Julian's unvarnished 2023 Donmar disclosure memorandum and Equity File 44-B Exhibit A live in the Royal Court packet",
        "social_relational": "refused_cheap_absolution_while_demanding_binding_london_charter",
        "cognitive_beliefs": "False belief shattered: zero trace of Julian's 2023 conditioning exists onstage; Simone and Rafael hold genuine sovereign flow"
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
        "emotional": "radiant_grounded_relief -> deep_quiet_sovereign_pride",
        "social_relational": "stepped_up_for_emergency_broadway_debut_three_weeks_early",
        "knowledge_gained": "Received unannounced eyewitness praise from Royal Court artistic director Tessa Byrne following her storm matinee debut"
      }
    },
    "npc_tessa": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 46,
        "role": "royal_court_artistic_director",
        "emotional": "profoundly_impressed_urgent_resolve -> audacious_institutional_gambit",
        "knowledge_gained": "Proposed flanking Finch's Clause 14 trap via a Spring 2027 Royal Court world premiere of Daniel's Winter Quarters starring Hannah Doyle with January London rehearsals"
      }
    },
    "npc_alistair": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "service_corridor",
        "age": 54,
        "role": "west_end_commercial_producer",
        "emotional": "sleek_commercial_seduction -> sharp_pragmatic_pressure",
        "knowledge_gained": "Watched The Glass Porch live from Row Three Thursday night and confirmed Julian's company operates without tricks"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Clause 14 legally blocks The Glass Porch from Royal Court for 18 months",
        "Tessa proposed a world premiere of Daniel's Winter Quarters starring Hannah Doyle starting January rehearsals in London",
        "Hannah Doyle just texted Julian directly demanding he fly out Monday alone to read Scene One on an empty Sloane Square stage"
      ],
      "falsely_believes": [
        "Monday's London reading with Hannah will be purely a quiet textual test before January schedules lock"
      ],
      "hides": [
        "Fierce ache mixed with profound pride—knowing saying 'get on that plane' is the purest proof of adult love she can give him"
      ],
      "must_not_know": [
        "What fierce personal conditions Hannah Doyle will lay down on Sloane Square's empty stage in Chunk 08"
      ],
      "nested_tom": [
        "Simone believes Julian will answer Hannah cleanly and fly to London without losing their Grove Street parity"
      ]
    },
    "npc_daniel": {
      "knows": [
        "His two yellow pages from Beat 64 just became Royal Court's Spring 2027 world premiere counter-strike",
        "Hannah Doyle read Scene One in five minutes and demanded a live Monday reading with Julian"
      ],
      "falsely_believes": [
        "He has plenty of quiet January weeks in Brooklyn to finish Act Two of Winter Quarters"
      ],
      "hides": [
        "Quiet awe realizing every single beat since November 4 led straight to this exact walnut table"
      ],
      "must_not_know": [
        "That Tessa will want him flying to London right behind Julian once Hannah ratifies Scene One"
      ],
      "nested_tom": [
        "Daniel believes writing that fierce Dublin cadence into Winter Quarters wasn't an accident at all"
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
        "Clause 14 stalls The Glass Porch UK rights for 18 months, while Winter Quarters carries zero Lindholm ink",
        "She, Rafael, Claire, and Naomi must hold St. Mark's 92% winter floor through January snow while Julian works in London"
      ],
      "falsely_believes": [
        "Nadia Osei's Thursday visit to watch Naomi Delgado will now be an easy victory lap"
      ],
      "hides": [
        "Fierce protective joy watching her company outmaneuver Arthur Lindholm's dirtiest legal trap"
      ],
      "must_not_know": [
        "What commercial counter-move Finch and Lindholm will launch in London once Winter Quarters leaks in Chunk 08"
      ],
      "nested_tom": [
        "Martha believes Naomi Delgado's storm triumph just handed Julian the freedom to go win London cleanly"
      ]
    },
    "npc_greg": {
      "knows": [
        "File 44-B verification is now formally attached as Exhibit A to Royal Court's London charter",
        "St. Mark's Equity standby rider for Naomi Delgado cleared smoothly"
      ],
      "falsely_believes": [
        "His union work with St. Mark is finished cleanly until spring"
      ],
      "hides": [
        "Genuine dry pride seeing a director export real union transparency across the Atlantic"
      ],
      "must_not_know": [
        "About Alistair Finch's freight-elevator bribe attempt yesterday"
      ],
      "nested_tom": [
        "Greg believes Equity UK will welcome Hannah Doyle's open-minutes standard enthusiastically"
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
        "Lindholm's 9:01 AM Monday Zurich audit feed leaked 92.3% directly into Finch's London PR push",
        "Finch offered Daniel $300K beside the freight elevator Friday to kill Hannah Doyle's Royal Court open-minutes charter",
        "Julian invited her with zero embargo to watch Equity standby Naomi Delgado run Act Two Thursday at 1:30 PM"
      ],
      "falsely_believes": [
        "Naomi Delgado's first high-stakes run will happen behind closed rehearsal doors Thursday afternoon"
      ],
      "hides": [
        "Crisp investigative relish realizing Finch just handed her a far bigger transatlantic story than a simple casting note"
      ],
      "must_not_know": [
        "That Tessa Byrne is landing at JFK tonight to see tomorrow's Wednesday snowstorm matinee unannounced"
      ],
      "nested_tom": [
        "Nadia believes Julian's willingness to open Naomi's rehearsal without an embargo proves he genuinely trusts his ensemble"
      ]
    },
    "npc_hannah": {
      "knows": [
        "Julian wrote down the exact October 2023 Donmar walkout date without excuses or lawyer edits",
        "Greg Okafor verified File 44-B remains permanently vaulted at Actors' Equity",
        "She formally countersigned the Sloane Square Open-Minutes Charter as actors' observer"
      ],
      "falsely_believes": [
        "Her role in Julian's London return will stay strictly behind an observer desk rather than onstage"
      ],
      "hides": [
        "Rare, quiet steadiness realizing she actually built an institutional guardrail out of her worst London year"
      ],
      "must_not_know": [
        "That Finch's solicitors are preparing a UK right-of-first-refusal challenge on The Glass Porch"
      ],
      "nested_tom": [
        "Hannah believes Tessa Byrne is already planning a quiet personal trip to New York before Monday's board vote"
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
        "She is making her live Broadway debut in The Glass Porch in forty-five minutes with her full name on the lobby board",
        "Rafael, Simone, Claire, and Julian all backed her instantly without flinching"
      ],
      "falsely_believes": [
        "Only a regular snowy Wednesday Broadway crowd and Martha are sitting in the auditorium"
      ],
      "hides": [
        "Sharp electric rush behind her calm steel—ten years of Chicago storefronts converging into forty-five minutes"
      ],
      "must_not_know": [
        "That Royal Court artistic director Tessa Byrne is buying a Row Ten ticket in the lobby right now"
      ],
      "nested_tom": [
        "Naomi believes Martha finally backed down because she saw zero fear in Rafael's eyes"
      ]
    },
    "npc_tessa": {
      "knows": [
        "Hannah Doyle responded within five minutes demanding an empty-stage Monday reading with Julian alone",
        "Martha and Simone both backed Julian taking the flight cleanly"
      ],
      "falsely_believes": [
        "Alistair Finch won't hear about the Winter Quarters pivot until after Monday's board vote"
      ],
      "hides": [
        "Deep artistic thrill—if Hannah and Julian make Scene One catch fire Monday, Spring 2027 London belongs to Sloane Square"
      ],
      "must_not_know": [
        "How Nadia Osei's Wednesday Times dispatch exposing Finch's $300K freight-elevator bribe is about to hit London breakfast tables tomorrow morning"
      ],
      "nested_tom": [
        "Tessa believes Hannah would never have texted back in five minutes unless Daniel's yellow pages genuinely hooked her soul"
      ]
    },
    "npc_alistair": {
      "knows": [
        "The Glass Porch live onstage is genuinely formidable with zero Svengali gimmicks",
        "Julian intends to repeat his entire $300K offer openly upstairs rather than cutting a secret deal",
        "Arthur Lindholm's original Season 1 seed-development binder contains an 18-month UK right-of-first-refusal clause on The Glass Porch"
      ],
      "falsely_believes": [
        "Martha's winter bridge panic will force Julian and Daniel to blink once $300K sits on the green-room table"
      ],
      "hides": [
        "That his London solicitors are already drafting the formal UK option challenge on The Glass Porch in case Julian rejects him"
      ],
      "must_not_know": [
        "That Simone's Montreal film tests are moving up ten days, accelerating Naomi's debut"
      ],
      "nested_tom": [
        "Alistair believes Julian's refusal to cut a secret deal actually helps him by putting the $300K temptation directly in front of Martha Rosen"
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 75,
      "timestamp": "2026-12-15T07:20:00Z",
      "scene_title": "Dawn Ledger on Grove Street",
      "player_input": "I cut nine hours and five minutes past the fade-to-black to Tuesday morning, December 15, at 7:20 AM inside Simone's bright winter-lit Grove Street kitchen, pouring two stoneware mugs of hot black coffee while pale December sunlight crosses the oak table beside a single printed scene from Katrin Lindstrom's Montreal film script that Simone slid over for my honest peer reaction. Right as both our phones light up on the wood with Nadia Osei's seven-fifteen AM pre-publication fact-check citing Alistair Finch's West End casting reveal alongside St. Mark's exact leaked ninety-two-point-three percent gross and a claim that I am quietly shopping Daniel's new play to London before Broadway stabilizes, I read Nadia's email once cleanly without flinching and meet Simone's razor-sharp morning eyes across the mugs: \"First, your Montreal scene page is devastating precisely because Katrin never lets her character ask for pity; do not let anybody soften that final line in Quebec. Second, read Nadia's second paragraph cleanly: only three places on earth had ninety-two-point-three percent yesterday morning, and one of them is Arthur Lindholm's bound Paragraph Seven accounting feed in Zurich. I am texting Martha, Daniel, and Claire right now to invite Nadia Osei straight into St. Mark's mezzanine at twelve-thirty today, no ducking, no lawyer statements, straight daylight.\"",
      "clean_script": "INT. SIMONE'S GROVE STREET WALK-UP - MORNING\n\nFADE IN.\n\n7:20 AM. Pale December sun slants across the oak kitchen table over two steaming mugs and one printed Montreal script page. Simone sits curled in a dark wool robe, hair loose over her shoulder, sliding her lit phone cleanly beside Julian's mug.\n\nSIMONE\nMorning after the calmest night we have had in a month, and Nadia Osei beats our coffee maker by five minutes. Alistair Finch just announced an Olivier winner for The Harbour Lease at the Duke of York's, and somehow Nadia has our exact ninety-two-point-three percent Sunday decimal plus an anonymous London quote claiming you are shopping Daniel's next play overseas while St. Mark wobbles.\n\nJULIAN\nFirst, your Montreal scene page is devastating precisely because Katrin never lets her character ask for pity; do not let anybody soften that final line in Quebec. Second, read Nadia's second paragraph cleanly: only three places on earth had ninety-two-point-three percent yesterday morning, and one of them is Arthur Lindholm's bound Paragraph Seven accounting feed in Zurich. I am texting Martha, Daniel, and Claire right now to invite Nadia Osei straight into St. Mark's mezzanine at twelve-thirty today, no ducking, no lawyer statements, straight daylight.\n\nSimone wraps both hands around her warm mug, letting out a quiet, sharp laugh of pure recognition.\n\nSIMONE\nLook at you answering my Montreal page first before touching Arthur Lindholm's press ambush. Five weeks ago you would have spent twenty minutes pacing my kitchen drafting a counter-leak before noticing my coffee was cold.\nAnd notice how smart Finch's timing is, Julian. He did not lie about ninety-two-point-three percent, and he did not lie about Winter Quarters existing. He just stitched two real facts together right before Nadia asks what happens to St. Mark when I fly to Montreal.\n\nJulian's phone buzzes sharply on the oak table with an immediate reply from Martha reading 'Checked audit log. Paragraph 7 feed hit Zurich 9:01 AM Monday. I will murder Arthur. Bring Nadia at 12:30.' Simone reads it sideways and shakes her head once.\n\nSIMONE\nMartha is already awake and breathing fire. Remember one thing at twelve-thirty, Julian: Nadia does not buy speeches anymore, only live proof. If she asks whether St. Mark can survive my six weeks in Quebec, do not argue with her. Let her watch Naomi Delgado work.\n\nShe reaches across the warm wood, brushing her fingertips lightly over the back of his hand once before lifting her mug.\n\nSIMONE\nDrink your coffee while it is hot. Two cities are wide awake now."
    },
    {
      "beat_id": 76,
      "timestamp": "2026-12-15T12:30:00Z",
      "scene_title": "The Audit Leak & Nadia's Tape",
      "player_input": "I jump ahead five hours and ten minutes to Tuesday noon, December 15, at 12:30 PM around the walnut table in St. Mark's mezzanine lounge with Martha, Daniel, Claire, and New York Times reporter Nadia Osei sitting with her digital recorder already green between us. Letting Martha place Monday's nine-oh-one AM Paragraph Seven Zurich accounting timestamp openly beside Daniel's signed Royal Court Open-Minutes Charter, I answer Nadia's skeptical question about how a ninety-two-point-three percent winter run survives Simone's six-week Montreal film leave without spinning a single decimal: \"Ninety-two-point-three percent in December sleet is an honest fact, Nadia, even if Arthur Lindholm leaked it out of his bound domestic escrow feed twelve hours after matinee to help Alistair Finch launch a West End rival. Daniel is not abandoning Broadway; his new pages sit right here beside a Royal Court charter built on Actors' Equity File Forty-Four-B and Hannah Doyle's oversight. And since you do not buy director speeches anymore, come back Thursday at one-thirty PM and watch our Equity standby Naomi Delgado run Act Two live opposite Rafael with zero embargo and zero spin. Print whatever you see with your own eyes.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - AFTERNOON\n\nGray winter daylight fills the mezzanine. Nadia Osei's silver digital recorder blinks steadily on the walnut table between Martha's printed Paragraph 7 audit log and Daniel's stamped Royal Court Open-Minutes Charter.\n\nMARTHA\nPut the audit timestamp right into your notebook, Nadia. Nine-oh-one AM Monday, my bound Paragraph Seven weekly gross sheet transmitted automatically to Arthur Lindholm's Zurich office. Three hours later Alistair Finch's London publicist quotes ninety-two-point-three percent to you word for word. That is not a Broadway collapse; that is a sore former investor trying to rattle my domestic bridge.\n\nNadia taps her pen cap once against her spiral pad, sharp, dry, and wholly unbought.\n\nNADIA\nArthur leaking a number is a neat sidebar, Martha, and I will check Zurich for comment. Still, ninety-two-point-three percent three-tenths above a lender default line is still a real Broadway risk, especially with Simone leaving for Montreal in early March and Daniel drafting a brand-new play while Royal Court circles. Give me facts, Julian, not indignation.\n\nJULIAN\nNinety-two-point-three percent in December sleet is an honest fact, Nadia, even if Arthur Lindholm leaked it out of his bound domestic escrow feed twelve hours after matinee to help Alistair Finch launch a West End rival. Daniel is not abandoning Broadway; his new pages sit right here beside a Royal Court charter built on Actors' Equity File Forty-Four-B and Hannah Doyle's oversight. And since you do not buy director speeches anymore, come back Thursday at one-thirty PM and watch our Equity standby Naomi Delgado run Act Two live opposite Rafael with zero embargo and zero spin. Print whatever you see with your own eyes.\n\nDaniel slides the signed Royal Court Open-Minutes Charter smoothly across the walnut grain toward Nadia's elbow.\n\nDANIEL\nRead Clause Four while you are at it, Nadia. Alistair Finch offered me three hundred thousand dollars beside our freight elevator Friday to kill that charter and lock Simone into twelve London weeks. We turned him down in public.\n\nNadia pauses half a beat, her dark eyes brightening with startled journalistic focus as she clicks her pen open.\n\nNADIA\nThree hundred thousand beside the freight elevator to kill Hannah Doyle's charter? Now that is a real New York Times story, Daniel.\nAnd I accept Thursday at one-thirty, Julian. Zero embargo. If Naomi Delgado holds that porch, Finch's London whisper campaign evaporates overnight. If she wobbles, I print that too.\n\nCLAIRE\nFair trade, Nadia. Though looking at the barometer outside Forty-Fourth Street, we have to get through tomorrow's nor'easter matinee first."
    },
    {
      "beat_id": 77,
      "timestamp": "2026-12-16T13:15:00Z",
      "scene_title": "Nor'easter at Matinee Call",
      "player_input": "I jump ahead twenty-four hours and forty-five minutes to Wednesday afternoon, December 16, at 1:15 PM inside St. Mark's bustling green room forty-five minutes before matinee curtain while a howling December nor'easter piles wet snow along Forty-Fourth Street and subway delays drop house count to ninety-point-nine percent. When Simone arrives chilled from her morning Montreal visa biometrics check with a dry rasped throat that threatens both Wednesday shows, offers the matinee straight to Naomi Delgado sitting off-book in the corner on Claire's early storm call, and Martha balks hard at throwing an unannounced standby onstage three weeks early in front of a thin snow house, I step cleanly beside Claire's callboard without hesitation and back Simone and Naomi outright: \"Cancel this matinee and your Week Five average breaks ninety-two percent tonight, Martha; run Simone ragged through two shows and we lose her voice until Sunday. Naomi is off-book, Equity-cleared, and already laced into her boots because Claire read the barometer yesterday. Put Naomi Delgado's full name on the lobby board right now without an apology slip, honor the Standby Sovereignty Clause, and let her and Rafael own the porch at two o'clock while I watch hands-off from the rear rail.\"",
      "clean_script": "INT. ST. MARK REPERTORY - GREEN ROOM - AFTERNOON\n\nWet sleet rattles the alley door. Simone sits wrapped in a heavy scarf nursing steaming lemon water, her speaking voice frayed and dry, while Naomi Delgado sits laced in black stage boots beside Rafael and Claire's stamped callboard.\n\nMARTHA\nFour hundred sixty-nine seats scanned so far, ninety-point-nine percent in a blizzard, and now you want to throw Naomi onstage three weeks ahead of her showcase without twenty-four hours' notice? Half that snowbound orchestra will walk straight to the box office demanding refunds, Julian!\n\nSimone sets her mug down carefully, her rasped voice calm and unmistakable.\n\nSIMONE\nPush me through two shows on these cords today, Martha, and I am silent through Saturday. Naomi knows Act One and Act Two cold, Rafael already trusts her diagonal, and she did not sign on to sit backstage holding coffee cups until March. Take the matinee, Naomi.\n\nNaomi rises cleanly to her feet, sliding her marked prompt-book shut with zero tremor.\n\nNAOMI\nPut my full name on the lobby board at one-twenty sharp, Martha, not a tiny white slip tucked inside a Playbill. Anyone who asks for a refund before two o'clock can have their seat back; everybody who stays is going to watch a real Broadway matinee.\n\nJULIAN\nCancel this matinee and your Week Five average breaks ninety-two percent tonight, Martha; run Simone ragged through two shows and we lose her voice until Sunday. Naomi is off-book, Equity-cleared, and already laced into her boots because Claire read the barometer yesterday. Put Naomi Delgado's full name on the lobby board right now without an apology slip, honor the Standby Sovereignty Clause, and let her and Rafael own the porch at two o'clock while I watch hands-off from the rear rail.\n\nRafael claps Naomi's shoulder once firmly, flashing a sharp, steady grin toward Martha.\n\nRAFAEL\nZero refunds are leaving that lobby after Act One, Martha. Wardrobe, get her mic pack taped cleanly; we have forty minutes to places.\n\nCLAIRE\nEquity standby notification logged at one-nineteen PM. Lobby board printing Naomi Delgado's full billing now, and Julian, your rear-rail hands-off lock is active under the Standby Sovereignty Clause. Half-hour call in eleven minutes.\n\nMARTHA\nAlright. Full letters on the lobby board. Go break their hearts in the snow, Naomi."
    },
    {
      "beat_id": 78,
      "timestamp": "2026-12-16T15:52:00Z",
      "scene_title": "Cue Forty-Two in a Snowstorm",
      "player_input": "I jump ahead two hours and thirty-seven minutes past an electric first act to Wednesday afternoon at 3:52 PM standing completely hands-off at St. Mark's brass rear rail beside Simone, Daniel, and Martha as four hundred seventy-five snow-dusted patrons sit dead silent in the dark watching Naomi Delgado and Rafael drive into Act Two's diagonal doorframe turn. Watching Naomi lock Rafael's sightline against the wooden frame with colder, drier wire than Simone's warm stillness while Claire holds Cue Forty-Two's blackout to the exact fraction of a second and the entire winter matinee house detonates into a genuine standing roar, I keep both palms calm on the brass rail and murmur softly toward Simone, Martha, and Daniel right as Daniel freezes looking down at Row Ten: \"Not a single borrowed breath, not a single apology slip, and zero refunds left in the snow. That is why you hire an equal instead of a mirror, Martha. Simone, look at Rafael pulling her forward for a shared bow; your porch is safe through Montreal. Wait a second, Daniel, why did you just stop breathing staring at Row Ten Seat Four?\"",
      "clean_script": "INT. ST. MARK REPERTORY - REAR AUDITORIUM - AFTERNOON\n\nFour hundred seventy-five winter patrons lean forward in dead hush. Down in crisp amber light, Rafael cuts sharp left along the diagonal rail, trapping Naomi Delgado's shoulder flush against the painted doorframe.\n\nNAOMI\nKeep the keys in your coat, Martin. You never meant to drive north before sunrise.\n\nThree razor-cold seconds of absolute stillness freeze the entire auditorium. Rafael's fingers slip slowly off the brass latch without a sound. Overhead, Claire drops Cue Forty-Two cleanly into black.\n\nA beat of stunned hush breaks into a sudden, roaring ovation as warm curtain lights flare up. Rafael steps immediately forward, gripping Naomi Delgado's hand to pull her dead-even beside him at center mark.\n\nJULIAN\nNot a single borrowed breath, not a single apology slip, and zero refunds left in the snow. That is why you hire an equal instead of a mirror, Martha. Simone, look at Rafael pulling her forward for a shared bow; your porch is safe through Montreal. Wait a second, Daniel, why did you just stop breathing staring at Row Ten Seat Four?\n\nSimone presses one hand lightly to her wool scarf, her dark eyes shining with bright, unguarded delight as she applauds cleanly beside Julian.\n\nSIMONE\nShe did not copy one syllable of mine, Julian, and she tore the roof off that third second anyway. Zero refunds, Martha, and four hundred seventy-five people walking out into a nor'easter telling everyone in Midtown to buy January tickets.\n\nMartha exhales a shaky, stunned laugh, tapping her folded box-office tally cleanly against the brass rail.\n\nMARTHA\nFour hundred seventy-five walked in through six inches of slush, zero refunds asked at the window, and they are still standing! Naomi Delgado just saved my entire winter bridge, Julian. I am printing her name three inches tall tomorrow morning.\n\nDaniel points two steady fingers straight down the carpeted aisle as patrons file toward the exits, revealing a poised woman in a dark navy coat closing a slim leather notebook in Row Ten Seat Four.\n\nDANIEL\nBecause Row Ten Seat Four did not walk up to the exits with the crowd, Julian. Look at the navy coat walking straight down toward the stage apron. Tessa Byrne flew in from London unannounced to watch our blizzard standby matinee with her own eyes.\n\nMARTHA\nTessa Byrne is in my house right now? Wait, look at the legal envelope tucked under her arm. She did not fly across the Atlantic in December just to applaud."
    },
    {
      "beat_id": 79,
      "timestamp": "2026-12-16T16:35:00Z",
      "scene_title": "Tessa Byrne on the Apron",
      "player_input": "I step forward forty-three minutes past the emptying snowy auditorium to Wednesday at 4:35 PM on St. Mark's warm ghost-lit apron, gathered beside Naomi Delgado, Rafael, Simone, Daniel, Claire, and Martha as Royal Court artistic director Tessa Byrne climbs the wooden stage steps in person, congratulates Naomi with sharp genuine warmth, and then slides a heavy cream London solicitors' notice out from under her arm. Listening calmly as Tessa reveals that Alistair Finch's lawyers just filed a formal UK right-of-first-refusal challenge citing Clause Fourteen of Arthur Lindholm's Season One seed-development binder to freeze The Glass Porch out of Sloane Square for Spring twenty-twenty-seven, I keep my voice dry and steady before Martha can explode: \"Thank you for flying through a nor'easter to see this company with your own eyes, Tessa, because watching Naomi and Rafael hold that room just buried Alistair's cultural smear permanently. Now hand Martha that Clause Fourteen notice straight so we read every syllable against her original Season One archive box upstairs right now. Arthur Lindholm pulled two-point-two million in November, so let us see in black and white whether his solicitors actually hold a live eighteen-month UK hook on The Glass Porch or merely enough legal smoke to stall Monday's board vote.\"",
      "clean_script": "INT. ST. MARK REPERTORY - REHEARSAL STAGE - LATE AFTERNOON\n\nOne warm ghost light glows over the painted porch. Tessa Byrne shakes Naomi Delgado's hand warmly beside Rafael, Simone, Daniel, Claire, Martha, and Julian, then pulls a thick cream solicitors' notice from her navy coat.\n\nTESSA\nFirst, Miss Delgado, let one London artistic director tell you plainly: you did not imitate Simone's breath for half a second, and you held four hundred seventy-five frozen New Yorkers in absolute stillness. Seeing that unannounced tells me more about Julian's rehearsal room than forty pages of legal copy. Alistair Finch's whisper campaign about Svengali conditioning died permanently at three-fifty-two PM.\nWhich explains why Alistair switched weapons six hours ago in London. Read the filing my legal counsel emailed me before I boarded the cab from JFK: Alistair's solicitors just served Royal Court with a formal UK right-of-first-refusal challenge citing Clause Fourteen of Arthur Lindholm's original Season One seed-development agreement on The Glass Porch.\n\nMartha's head snaps sharply up, eyes blazing with instant memory.\n\nMARTHA\nArthur pulled his two-point-two million West End financing in front of witnesses on November eighteenth! He exited our board permanently! How does a man who walked off a London deal claim a UK option tail?\n\nTESSA\nBecause Clause Fourteen sits inside his original early-seed development binder from last year, Martha, not the November co-financing letter he tore up. My solicitors say he may lose eventually in High Court, yet he holds enough eighteen-month legal smoke to tie The Glass Porch in injunctions for six months and blow straight past our Spring twenty-twenty-seven slot.\n\nJULIAN\nThank you for flying through a nor'easter to see this company with your own eyes, Tessa, because watching Naomi and Rafael hold that room just buried Alistair's cultural smear permanently. Now hand Martha that Clause Fourteen notice straight so we read every syllable against her original Season One archive box upstairs right now. Arthur Lindholm pulled two-point-two million in November, so let us see in black and white whether his solicitors actually hold a live eighteen-month UK hook on The Glass Porch or merely enough legal smoke to stall Monday's board vote.\n\nDaniel slips one hand quietly onto the strap of his worn messenger bag, lifting a sharp, unblinking gaze from Tessa's notice straight to Martha.\n\nDANIEL\nBring the archive box to the mezzanine walnut table right now, Martha. And Tessa, stay for forty minutes before you head back to your hotel. If Arthur really locked an eighteen-month tail onto The Glass Porch, I have something else sitting inside this bag that Arthur Lindholm never paid a nickel to touch.\n\nCLAIRE\nTwo hours and twenty-five minutes until Simone's evening curtain, everybody. Mezzanine table is clear and hot coffee is waiting upstairs."
    },
    {
      "beat_id": 80,
      "timestamp": "2026-12-16T17:15:00Z",
      "scene_title": "The Winter Floor & The Second Play",
      "player_input": "I step forward forty minutes to Wednesday at 5:15 PM around St. Mark's mezzanine walnut table as freezing snow beats against Forty-Fourth Street windows and Martha slams Arthur Lindholm's Season One archive binder open to Clause Fourteen, confirming his eighteen-month UK option tail gives Alistair Finch enough legal smoke to freeze The Glass Porch out of London past Spring twenty-twenty-seven. Watching Daniel lay his twenty-two fresh yellow pages of Winter Quarters squarely over the legal notice and Tessa Byrne light up proposing a Sloane Square world premiere under our Open-Minutes Charter if Hannah Doyle stars in Daniel's lead role and I fly to London in January right before Simone leaves for Montreal, I read Hannah Doyle's direct incoming text from London aloud across the silent walnut table so every person in the room hears the exact cliff-edge facing us: \"Listen to what Hannah Doyle just sent from London while Tessa read page one of Winter Quarters: Tessa told her about Daniel's yellow pages and Alistair's Clause Fourteen trap. She says if I want her onstage in Sloane Square in January, I fly out Monday alone without Martha or press and read Scene One aloud with her on an empty stage on her terms, yes or no. Martha holds ninety-two percent with Rafael and Naomi, Simone flies to Montreal right behind it, and London just asked me back into the room I broke three years ago. Tell me straight where everyone stands before I answer.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - EARLY EVENING\n\nSnow lashes dark arched glass. Martha's opened Season 1 archive binder sits splayed to Clause 14 beside Daniel's twenty-two fresh yellow pages of Winter Quarters. Tessa Byrne finishes scanning Scene One, lifting razor-bright eyes across Martha, Daniel, Simone, and Julian.\n\nMARTHA\nClause Fourteen survives termination for eighteen months on UK commercial rights to The Glass Porch. Arthur knew it when he tore up the November letter. Alistair Finch can stall The Glass Porch past spring without winning a single day in court.\n\nDANIEL\nWhich leaves Arthur Lindholm holding eighteen months of dry ink on The Glass Porch while owning zero commas on Winter Quarters. Read page three, Tessa; I wrote that lead voice without even realizing whose steel I was hearing.\n\nTessa sets the yellow pages gently down, glancing briefly at her glowing phone before fixing Julian with stark, exhilarating clarity.\n\nTESSA\nA world premiere of Winter Quarters at Royal Court downstairs under our Open-Minutes Charter leaves Alistair Finch suing thin air while The Harbour Lease opens opposite Daniel's brand-new play. One catch, Julian: my board ratifies a world premiere Monday only if Hannah Doyle steps back onstage to lead it, and only if you fly to London in January to open table work under her charter. I just texted Hannah Scene One five minutes ago.\n\nJulian's phone vibrates once sharply against the walnut table. He lifts it calmly, reads Hannah Doyle's London message in plain daylight, and speaks steady and clear across the hush.\n\nJULIAN\nListen to what Hannah Doyle just sent from London while Tessa read page one of Winter Quarters: Tessa told her about Daniel's yellow pages and Alistair's Clause Fourteen trap. She says if I want her onstage in Sloane Square in January, I fly out Monday alone without Martha or press and read Scene One aloud with her on an empty stage on her terms, yes or no. Martha holds ninety-two percent with Rafael and Naomi, Simone flies to Montreal right behind it, and London just asked me back into the room I broke three years ago. Tell me straight where everyone stands before I answer.\n\nSimone rests her hand steady on the walnut edge beside Julian's screen, eyes clear and fiercely honest.\n\nSIMONE\nNaomi proved this porch stands without us babysitting it, Julian. If Hannah Doyle will walk onto an empty Sloane Square stage with you Monday on her terms, get on that plane. Just know what January in London and March in Montreal mean for us, and never hide behind a flight grid when you answer her.\n\nMARTHA\nNaomi and Rafael hold Forty-Fourth Street above ninety-two percent through January snow. Go beat Arthur Lindholm with Daniel's new play; Hannah Doyle is waiting on your thumb.\n\nAcross the silent walnut table, Hannah's cursor blinks steadily on Julian's lit phone screen: 'My terms, Julian. Yes or no?'"
    }
  ]
}
```

---

## 3. Season 2 Act II Launchpad Brief (Chunk 08: Beats 81-96)

### Season 2 Act I Settled Ledger (Beats 65-80 — Closed & Irreversible)
1. **Broadway Winter Floor & Standby Triumph:** St. Mark survived freezing December dips (93.4% Week Three -> 92.3% Week Four -> 90.9% Wednesday nor'easter start) without imposing non-competes or hiding behind Playbill inserts. Chicago stage veteran **Naomi Delgado (31)** signed under **`trg_standby_sovereignty_clause`**, forged an original frostier diagonal doorframe block opposite **Rafael**, stepped onstage three weeks early during Wednesday's blizzard when **Simone** caught acute winter vocal fatigue, and conquered Cue Forty-Two before 475 snowstorm patrons with zero refunds and a roaring standing ovation.
2. **London Charter & Clause 14 Counterstrike:** Actors' Equity Deputy **Greg Okafor** delivered certified verification of **File 44-B** (permanent vaulting of Julian's retired brass lighter), enabling **Julian, Daniel, Tessa Byrne (46), and Hannah Doyle** to ratify **`trg_royal_court_open_minutes`** alongside Julian's unvarnished handwritten 2023 Donmar disclosure memorandum. Unbeknownst to St. Mark, **Tessa Byrne** flew to New York incognito and watched Naomi's blizzard debut from Row Ten Seat Four—permanently killing **Alistair Finch's (54)** Svengali smear. However, **Arthur Lindholm** (from Zurich) both leaked Monday's 9:01 AM Paragraph 7 gross sheet (92.3%) to Finch/Nadia Osei AND armed Finch's solicitors with **Clause 14** of Season 1's seed-development binder—an 18-month UK right-of-first-refusal tail blocking *The Glass Porch* from Spring 2027 Royal Court!
3. **Press Pivot & Nadia Osei:** Rather than ducking **Nadia Osei**, Julian, Martha, and Daniel met her in daylight, exposed Lindholm's 9:01 AM Zurich audit leak, placed Finch's rejected **$300,000 freight-elevator offer** (for *Winter Quarters* and locking Simone for 12 weeks) directly on Times tape, and opened Thursday's 1:30 PM Naomi Delgado rehearsal to Nadia with zero embargo.
4. **The Season 2 Act I Cliffhanger (Beat 80):** To outflank Clause 14 cleanly, **Daniel** laid his **22 fresh yellow Act One pages of *Winter Quarters*** (zero Lindholm ink!) onto the walnut table. **Tessa Byrne** proposed a Spring 2027 **Royal Court world premiere of *Winter Quarters*** under `trg_royal_court_open_minutes`—IF **Hannah Doyle** stars in Daniel's fierce lead role AND **Julian** flies to London in January. Five minutes after reading Scene One, **Hannah Doyle** texted Julian directly from London: *"Fly out Monday without Martha, without press, and read Scene One aloud with me on an empty stage. My terms, Julian. Yes or no?"*

### Active Triggers Entering Chunk 08 (Exactly 4 Active)
1. **`trg_offstage_parity_vow` (`active` — Julian & Simone):** Tested across Grove Street's Beat 74-75 unmasked intimacy and dawn aftermath; now stretched across January London rehearsals and Simone's accelerated early-March Montreal film departure.
2. **`trg_london_open_door_compact` (`active` — St. Mark Company, Hannah Doyle, Arthur Lindholm):** Pivoting from *The Glass Porch* transfer to premiering *Winter Quarters* at Royal Court while Martha, Rafael, Claire, and Naomi guard St. Mark's >=92% January winter floor.
3. **`trg_standby_sovereignty_clause` (`active` — Julian, Naomi, Rafael, Simone, Claire, Martha):** Proven in Wednesday's blizzard debut; now faces Thursday's zero-embargo New York Times rehearsal with Nadia Osei and January's full winter run.
4. **`trg_royal_court_open_minutes` (`active` — Julian, Daniel, Tessa, Hannah, Alistair, Lindholm):** Faces its ultimate live crucible Monday on Royal Court's empty downstairs stage with Hannah Doyle alone—followed by Monday's Sloane Square board vote against Alistair Finch and *The Harbour Lease*.
