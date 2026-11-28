# Subagent Rollout Handoff Pack — Chunk 07

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `65` → Beat `76` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-22T21:15:00Z` (Sunday, Nov 22, 2026 — 09:15 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `12` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `12` JSON beats to `chunk_07_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `08`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 64)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 65,
  "current_clock_iso": "2026-11-22T21:15:00Z",
  "current_day_label": "Sunday, Nov 22, 2026 — 09:15 PM UTC",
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
      "intensity_driver": "adult_parity_tested_by_real_competing_careers",
      "collision_warnings": [
        "npc_simone: collides with trg_london_open_door_compact",
        "pc_julian: collides with trg_london_open_door_compact"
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
      "alert": "TIMER_TICKING (28.58h / 168.0h)",
      "condition": "Binds St. Mark to maintain >=92% weekly Broadway capacity through January without imposing coercive cast non-competes (honoring Simone's negotiated 6-week Montreal film leave via an ensemble-vetted Equity standby), while committing Julian and Daniel to pursue London's Spring 2027 Royal Court invitation strictly under an open, actor-ratified rehearsal charter witnessed by Hannah Doyle and Equity UK against Arthur Lindholm's rival West End syndicate.",
      "exceptions": [
        "Force majeure theater closures or mutual written schedule revision signed by Martha, Daniel, Simone, Rafael, and Claire"
      ],
      "hard_invariants": [
        "Prevents St. Mark's lean domestic bridge from becoming a new gilded cage for actors and requires Julian to re-enter London solely under transparent actor-ratified accountability"
      ],
      "intensity_driver": "season_2_dual_crucible_92pct_winter_floor_vs_royal_court_london_charter",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow",
        "npc_simone: collides with trg_offstage_parity_vow"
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
        "emotional": "clear_eyed_ambitious_candor -> serene_luminous_sovereignty",
        "artistic_flow": "luminous_shared_ensemble_flow -> career_defining_sovereign_triumph",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "offered_grove_street_spare_key_on_uncoerced_adult_parity",
        "knowledge_gained": "Received a six-week Berlin/Montreal independent film lead offer starting late March colliding directly with St. Mark's spring Broadway extension"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "sharp_visionary_partnership -> deep_settled_creative_kinship",
        "knowledge_gained": "Received formal Royal Court London inquiry from Tessa Byrne backed by Hannah Doyle's actor-ratified charter standard",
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
        "knowledge_gained": "Verified Robert Gallagher, Hannah Doyle, Arthur Lindholm, and Nadia Osei all checked in for Tuesday 8:00 PM Critics' Preview",
        "social_relational": "signed_permanent_resident_broadway_psm_contract"
      }
    },
    "npc_rafael": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "green_room",
        "age": 29,
        "role": "co_star_rival",
        "emotional": "radiant_earned_autonomy -> fierce_generous_leadership",
        "social_relational": "standing_fully_sovereign_as_broadway_co_lead",
        "knowledge_gained": "Learned Arthur Lindholm offered Julian $150K to demote Rafael's billing and display the brass lighter, and Julian refused and exposed the rider openly",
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
        "atmosphere": "quiet_earned_opening_week_stillness",
        "lighting": "chandelier_dim_to_curtain -> warm_single_ghost_light",
        "access_security": "open_equity_observer_protocol -> live_producer_and_equity_inspection"
      }
    },
    "grp_production_equity": {
      "entity_type": "group_or_faction",
      "state": {
        "alert_level": "wednesday_surprise_inspection_live -> cleared_for_first_preview",
        "external_stance": "full_equity_clearance_signed_wednesday_1822"
      }
    },
    "npc_martha": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 51,
        "role": "lead_producer",
        "emotional": "sharp_protective_backslide -> wry_accountable_resolve",
        "social_relational": "severed_financial_dependence_on_lindholm_via_lean_domestic_bridge",
        "cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright",
        "knowledge_gained": "Confirmed Lindholm's Row Four guest beside Robert Gallagher is Julian's 2023 London lead actress Hannah Doyle"
      }
    },
    "npc_greg": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "green_room",
        "age": 44,
        "role": "equity_deputy",
        "emotional": "grave_unshakeable_backing -> warm_off_duty_respect",
        "knowledge_gained": "Took permanent Equity custody of Julian's brass lighter and witnessed the Equal-Billing Covenant alongside Paragraph 7's solidarity requirements",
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
        "emotional": "stunned_investigative_pivot -> crisp_closing_clarity",
        "knowledge_gained": "Witnessed Hannah Doyle reject Arthur Lindholm's waiting town car and hand Julian a Royal Court card on her own strict terms",
        "cognitive_beliefs": "False belief shattered: Julian is not running a secret Svengali trance; he admitted vanity openly and buried the lighter while Lindholm tried to buy the myth"
      }
    },
    "npc_hannah": {
      "entity_type": "person_or_agent",
      "state": {
        "emotional": "deep_unsentimental_recognition -> clear_settled_dignity",
        "knowledge_gained": "Observed equal above-the-title billing for Simone and Rafael on the Critics' Preview Playbill while seated beside Robert Gallagher",
        "social_relational": "honored_simone_as_sovereign_peer_while_holding_julian_accountable_for_2023",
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
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Opening Week closed at 99.4% capacity with Martha having torn up her non-compete",
        "Her six-week Montreal shoot is protected, Tessa Byrne's Royal Court charter awaits, and Julian's pockets are empty of every parlor trick"
      ],
      "falsely_believes": [
        "Monday dark day will stay completely quiet before Tuesday standby auditions begin"
      ],
      "hides": [
        "Full, unclouded peace placing her Grove Street spare key in Julian's palm on the exact tape where they first collided"
      ],
      "must_not_know": [
        "What competing West End move Arthur Lindholm will announce once Royal Court makes its Spring 2027 charter public in Season 2"
      ],
      "nested_tom": [
        "Simone believes Julian finally understands that genuine creative flow and human parity outlast every Svengali myth ever printed"
      ]
    },
    "npc_daniel": {
      "knows": [
        "His two fresh yellow pages sit cleanly on Row Four Seat One for Julian to read Monday morning",
        "Royal Court London is live on an open actor-ratified charter"
      ],
      "falsely_believes": [
        "He can ease slowly into drafts before winter ends"
      ],
      "hides": [
        "Deep quiet joy watching the director he nearly shut down on November 4 become his truest creative partner"
      ],
      "must_not_know": [
        "What fierce demands Hannah Doyle and Tessa Byrne will bring to the London table in Season 2"
      ],
      "nested_tom": [
        "Daniel believes leaving those two yellow pages in Row Four closes Beat 1's old war forever"
      ]
    },
    "npc_claire": {
      "knows": [
        "Opening Week closed spotless at 9:16 PM under one warm ghost light with zero brass relics on her stage"
      ],
      "falsely_believes": [
        "Her locked flight case will never need to be opened again"
      ],
      "hides": [
        "Profound quiet affection watching Julian and Simone step off the spike tape together as equals"
      ],
      "must_not_know": [
        "What technical and political storms await in London during Season 2"
      ],
      "nested_tom": [
        "Claire believes the fourth wall finally belongs to everyone who earns it"
      ]
    },
    "npc_rafael": {
      "knows": [
        "Opening Week hit 99.4% and Tuesday morning standby auditions launch his stewardship of St. Mark's spring floor"
      ],
      "falsely_believes": [
        "Holding 92% through January snow will be purely a test of stamina"
      ],
      "hides": [
        "Quiet, soaring pride touching the painted porch sill as an undisputed Broadway co-lead"
      ],
      "must_not_know": [
        "Which formidable stage actress is walking into Tuesday's standby call in Season 2"
      ],
      "nested_tom": [
        "Rafael believes this room changed all five of their lives permanently"
      ]
    },
    "npc_martha": {
      "knows": [
        "Arthur Lindholm took a 20% stake in a rival West End spring drama",
        "Tessa Byrne at London's Royal Court formally emailed Daniel proposing an independent London transfer reviewed by Hannah Doyle",
        "Rafael is ready to carry St. Mark's porch for six weeks beside an ensemble-vetted Equity standby"
      ],
      "falsely_believes": [
        "Finding an Equity standby strong enough to hold 92% beside Rafael will be a routine audition process"
      ],
      "hides": [
        "Quiet gratitude that her company kept her honest before she turned into another Arthur Lindholm"
      ],
      "must_not_know": [
        "What unexpected audition spark or West End counter-move Lindholm will deploy in Season 2"
      ],
      "nested_tom": [
        "Martha believes Arthur Lindholm will be stunned when Royal Court announces Julian and Daniel's independent London charter"
      ]
    },
    "npc_greg": {
      "knows": [
        "The tarnished brass lighter remains permanently archived under File 44-B",
        "This company earned Opening Night cleanly inside every Equity and Guild rule"
      ],
      "falsely_believes": [
        "Tonight will be purely a quiet night at the theater with zero future union complications"
      ],
      "hides": [
        "Genuine personal warmth proud to bring his wife Denise to a play he actually respects"
      ],
      "must_not_know": [
        "About Hannah Doyle's Royal Court charter or Simone's upcoming spring film inquiry"
      ],
      "nested_tom": [
        "Greg believes Julian Kaczmarek is the rarest case on Broadway—a director who learned from a citation instead of resenting it"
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
        "Hannah Doyle paid for her own yellow cab rather than riding back in Lindholm's waiting town car"
      ],
      "falsely_believes": [
        "Lindholm will quietly disappear from St. Mark's story after tonight"
      ],
      "hides": [
        "Crisp satisfaction filing one of the cleanest theater dispatches of her year"
      ],
      "must_not_know": [
        "The exact terms written on Tessa Byrne's Royal Court card"
      ],
      "nested_tom": [
        "Nadia believes Lindholm's empty idling town car is the single best closing image for her Wednesday column"
      ]
    },
    "npc_hannah": {
      "knows": [
        "Julian accepted 2023 London without begging for forgiveness",
        "Simone respected her scar while owning Cue Forty-Two completely",
        "Arthur Lindholm is already working his West End contacts to lock Julian out of London"
      ],
      "falsely_believes": [
        "Julian may hesitate a full year before daring to send a script to Tessa Byrne under her oversight"
      ],
      "hides": [
        "Quiet peace riding back to her hotel in a cab she paid for herself"
      ],
      "must_not_know": [
        "How fiercely Martha is about to confront Arthur Lindholm over the $480,000 spring bridge tomorrow morning"
      ],
      "nested_tom": [
        "Hannah believes Julian will actually honor an actor-ratified Royal Court charter if he decides to return to London"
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 59,
      "timestamp": "2026-11-19T18:50:00Z",
      "scene_title": "Opening Night Callboard",
      "player_input": "I fast-forward thirty-one hours and twenty minutes to Thursday Opening Night at 6:50 PM in St. Mark's warm backstage green room, seventy minutes before curtain, where yellow flowers sit beside Claire's stamped callboard, Rafael adjusts his cuff beside Simone, Daniel sets the bound Dramatists Guild run script onto the table, and Actors' Equity Deputy Greg Okafor steps quietly to the doorway off-duty in a dark wool blazer beside his wife Denise on their way to row six. Greeting Greg and Denise warmly without crossing into a single backstage note while my moratorium holds through curtain, I smile once and say evenly: \"Welcome to Opening Night, Denise, and thank you for coming off the clock, Greg. Tell me our brass relic is still locked tight in File Forty-Four-B before you take row six, because Daniel just brought down the permanent Guild run copy and Claire is finally making her desk here official.\"",
      "clean_script": "INT. ST. MARK REPERTORY - GREEN ROOM - EVENING\n\nOpening Night flowers line the green-room counter. Daniel sets a heavy Guild-bound master script beside Claire's desk as Rafael straightens his collar next to Simone. At the doorway, Greg Okafor stands off-duty in a neat dark blazer beside his wife Denise.\n\nJULIAN\nWelcome to Opening Night, Denise, and thank you for coming off the clock, Greg. Tell me our brass relic is still locked tight in File Forty-Four-B before you take row six, because Daniel just brought down the permanent Guild run copy and Claire is finally making her desk here official.\n\nDenise laughs softly, shaking Julian's hand while Greg lifts two crisp house tickets in a dry, genuine salute.\n\nGREG\nFile Forty-Four-B is double-keyed in our West Forty-Sixth Street vault forever, Julian, and my wife made me promise zero union shop talk tonight.\nStill, let one deputy say this before curtain: two weeks ago I walked into your loft expecting a disciplinary mess. Tonight I paid face value for two orchestra seats to watch honest work. Break legs, Simone and Rafael.\n\nRafael steps forward cleanly, shaking Greg's hand with bright, grounded pride.\n\nRAFAEL\nMy mother and two cousins are already sitting in row eight staring at my name above the title next to Simone's, Greg. Thanks for locking that ink down tight.\n\nGreg and Denise step out toward the lobby as Daniel slides the heavy bound master copy cleanly onto Claire's desk and signs the inside cover.\n\nDANIEL\nPermanent Dramatists Guild run copy stamped and locked for the Broadway run and spring publication, Claire. Halvorsen is back in Chicago, Arthur Lindholm is out of our boardroom, and nobody touched a comma without my hand. My Guild Comma Firewall has finished its tour of duty; retire it cleanly from your active watch sheet.\n\nClaire slides a crisp two-page contract signed by Martha across her desk, tapping her black pen neatly onto the signature line with wry, unmistakable pride.\n\nCLAIRE\nRetired and logged in permanent ink, Daniel. And Martha just signed my resident Broadway production stage manager contract through next summer, so nobody is stealing my headset anytime soon.\n\nSimone touches her fingers briefly against the bound script cover, voice completely clear and warm again, meeting Julian's eyes across the bright room.\n\nSIMONE\nVoice is clear as glass, Julian. Seventy minutes until our moratorium runs out and I take you straight past Sardi's back to Grove Street. Go take your back-row seat one last time."
    },
    {
      "beat_id": 60,
      "timestamp": "2026-11-19T22:25:00Z",
      "scene_title": "Opening Night Curtain",
      "player_input": "I jump forward three hours and thirty-five minutes past a radiant, sold-out Opening Night performance to Thursday at 10:25 PM on St. Mark's warm amber apron right after the final curtain call empties the orchestra, standing beside Simone, Rafael, Daniel, Martha, and Claire as Claire unlocks her black flight case and holds out the coiled XLR cable of my unplugged god-mic with a dry grin. Pushing the black case lid gently shut with two fingers without touching the cable, I look across the entire company and say quietly: \"Keep the cable in your booth, Claire. Opening Night curtain is down, my freeze moratorium is finished unbroken, and that porch belongs permanently to Simone, Rafael, Daniel's book, and your headset. Log our preview compacts closed on the record: equal billing is permanent Equity run ink, our press embargo lifts cleanly in thirty-five minutes, and the three-count silence is no longer a wager between us; it is simply the play.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - NIGHT\n\nHouse lights glow softly over empty crimson seats scattered with Opening Night Playbills. On the wooden apron, Claire pops the latches on her black flight case and extends the coiled XLR mic cable toward Julian beside Simone, Rafael, Daniel, and Martha.\n\nJulian presses the case lid softly shut with two fingertips, leaving the cable coiled inside.\n\nJULIAN\nKeep the cable in your booth, Claire. Opening Night curtain is down, my freeze moratorium is finished unbroken, and that porch belongs permanently to Simone, Rafael, Daniel's book, and your headset.\nLog our preview compacts closed on the record: equal billing is permanent Equity run ink, our press embargo lifts cleanly in thirty-five minutes, and the three-count silence is no longer a wager between us; it is simply the play.\n\nClaire snaps both silver latches shut cleanly, slipping her headset around her neck with wry, glowing warmth.\n\nCLAIRE\nFlight case locked for keeps, moratorium fulfilled unbroken at ten-twenty-five PM, and Cue Forty-Two entered permanently into the Broadway prompt-book. And Greg Okafor stopped by the wing with Denise before leaving to confirm your equal-billing covenant just converted into the permanent executed run-of-show contract.\n\nMartha steps onto the clapboard edge holding a crisp folded print proof of Robert Gallagher's Opening Night review, shaking her head once with bright, fierce affection.\n\nMARTHA\nPreview press embargo lifts online at eleven sharp, Nadia Osei just texted her closing piece is live on the wire, and Robert Gallagher's rave prints front-and-center tomorrow morning. Four-Chair Press Parity did its job cleanly; close that preview folder too.\nSardi's upstairs room is open until two AM, everybody. Rafael, go toast your mother. Daniel, hold court with your family. And Julian, Simone, if you two want to duck out after one quick glass of champagne, nobody on Forty-Fourth Street is going to fault you.\n\nRafael clasps Julian's shoulder once firmly before draping an arm lightly around Daniel toward the stage-left stairs.\n\nRAFAEL\nOne toast at Sardi's, then we leave you two alone, Kaczmarek. Best opening night of my life.\n\nDANIEL\nCome Saturday afternoon we talk real business over coffee, Julian. Tonight, just breathe.\n\nSimone slips her bare fingers lightly through Julian's beside the wooden porch sill, her dark eyes warm, steady, and utterly unmasked.\n\nSIMONE\nOne fast glass for Martha and Rafael's mom, then a quiet cab straight downtown to Grove Street. No gala mask tonight, Julian. Just home."
    },
    {
      "beat_id": 61,
      "timestamp": "2026-11-19T23:50:00Z",
      "scene_title": "Grove Street, Unarmed",
      "player_input": "I step forward one hour and twenty-five minutes past one brief champagne toast at Sardi's to Thursday night at 11:50 PM inside Simone's warm fourth-floor Grove Street walk-up as cold November rain taps softly against West Village brick and the cast-iron radiator hums beneath one low amber reading lamp. Slipping my dark wool overcoat off over the hallway chair and leaving my phone silent inside the pocket without bringing a single Playbill or review proof across her threshold, I meet Simone's unguarded eyes under trg_offstage_parity_vow and say quietly: \"No champagne flash, no review proofs, no ghost of Friday standing between us in this room, Simone. The last time you let me up these four flights, you trusted me with Boston and I broke it in front of a recorder. Tonight every curtain is down, every rule from Forty-Fourth Street is closed, and I am only here because you asked me home. Tell me straight if there is a single shadow left in this hallway.\"",
      "clean_script": "INT. SIMONE'S GROVE STREET WALK-UP - NIGHT\n\nRain beads along tall West Village glass. One warm amber reading lamp glows beside the hissing cast-iron radiator. Julian drapes his dark wool coat across a wooden chair, leaving his phone silenced inside the pocket, facing Simone in her deep green silk Opening Night dress.\n\nJULIAN\nNo champagne flash, no review proofs, no ghost of Friday standing between us in this room, Simone. The last time you let me up these four flights, you trusted me with Boston and I broke it in front of a recorder. Tonight every curtain is down, every rule from Forty-Fourth Street is closed, and I am only here because you asked me home. Tell me straight if there is a single shadow left in this hallway.\n\nSimone slips her dark heels neatly beside the doorway, stepping unhurriedly across the warm floorboards until only inches separate them. Her dark eyes shine clear, dry, and completely unguarded.\n\nSIMONE\nZero shadows, Julian. Look around my kitchen. Two weeks ago I guarded every inch of this apartment like a hospital hallway waiting for somebody to turn off the porch light.\nYou left the god-mic locked in Claire's case even after Opening Night ended. You stood beside me in the rain while Hannah Doyle told you the truth without begging for mercy. There is no director left in this room, and there is no armor left on me either.\nNow stop talking about Forty-Fourth Street, Julian, and kiss me like nobody is watching from row four.\n\nSimone lifts both warm hands along his jawline, drawing his mouth down gently onto hers. Her lips part softly against his in an unhurried, deeply felt kiss rich with quiet heat and equal steadiness.\n\nHis palms settle warmly against the smooth curve of her waist as she leans flush into his chest, breath mingling warm and slow between them. Soft lips trace slowly from the corner of her mouth along the flushed hollow beneath her ear, gliding gently across the heated line of her neck and smooth collarbone while her fingertips tangle lightly into the dark hair at his nape.\n\nSIMONE\nStay right there. No hurry, no scorekeeping, just the warmth of your hands and the rain on the brick. Help me with this clasp, Julian.\n\nWarm fingertips ease the slender silk strap smoothly off her shoulder, caressing heated skin as she kisses him again slow and deep, guiding him unhurriedly out of the amber lamplight into the quiet darkened bedroom.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 62,
      "timestamp": "2026-11-20T07:35:00Z",
      "scene_title": "Morning After the Marquee",
      "player_input": "I cut seven hours and forty-five minutes past the fade-to-black to Friday morning at 7:35 AM in Simone's pale sunlit Grove Street kitchen, pouring two stoneware mugs of hot black coffee while rain clears off West Village fire escapes and both our phones light up across the wooden counter with Robert Gallagher's front-page print review, Martha's overnight advance report crossing one-point-three-five million, and a six-forty AM email from Simone's agent. Setting Tessa Byrne's plain Royal Court London card face-up beside my mug so zero secrets sit between us before reading Simone's glowing screen, I speak easily with zero possessiveness or directorial reflex: \"Before we read Martha's accounting spreadsheets, put everything on the counter clean, Simone. Here is Tessa Byrne's Royal Court card Hannah handed me Tuesday; I have not called London yet and I am not making a single spring plan behind your back. Now tell me straight what your agent just sent at six-forty AM, because your eyebrows went up two inches over that toast.\"",
      "clean_script": "INT. SIMONE'S GROVE STREET WALK-UP - MORNING\n\nFADE IN.\n\n7:35 AM. Pale Friday sunlight slants across the small wooden kitchen counter over toast and two steaming coffee mugs. Simone sits on a stool in an oversized slate sweater, hair tousled loosely over one shoulder, scrolling her phone beside Julian's placed Royal Court card.\n\nJULIAN\nBefore we read Martha's accounting spreadsheets, put everything on the counter clean, Simone. Here is Tessa Byrne's Royal Court card Hannah handed me Tuesday; I have not called London yet and I am not making a single spring plan behind your back. Now tell me straight what your agent just sent at six-forty AM, because your eyebrows went up two inches over that toast.\n\nSimone smiles warmly, sliding her glowing phone face-up right beside the Royal Court card without a flicker of hesitation.\n\nSIMONE\nFirst, morning after Opening Night and Robert Gallagher just called us the cleanest ensemble work on Broadway in a decade, and Martha says overnight advance sales hit one-point-three-five million before seven AM.\nSecond, read six-forty AM from my agent. Katrin Lindstrom's independent drama shooting six weeks in Montreal and Berlin starting late March just offered me the female lead outright, no audition, straight off Gallagher's buzz.\nI am not asking your permission, Julian, and I am not abandoning St. Mark or Rafael either. If I take it, Martha has to grant a six-week Equity leave right in the teeth of her ninety-two-percent domestic bridge floor.\n\nSimone wraps both palms around her warm stoneware mug, studying Julian with quiet, affectionate clarity.\n\nSIMONE\nLast month I turned down a streaming deal in Vermont because I wanted real work. This film is real work, Julian, and Martha is going to hit the ceiling tomorrow afternoon when my agent calls her office.\nAnd look at your Royal Court card sitting right beside my mug. Two real careers, two real cities, and zero theater crisis gluing us together anymore. Tell me honest: does your chest tighten thinking about me flying to Montreal for six weeks, or are you actually ready to back me in front of Martha tomorrow?\n\nJulian's phone chimes once with a terse text from Martha reading 'Mezzanine tomorrow 4:30 PM. Bring Daniel, Rafael, and Claire. Arthur just made a London move.' Simone reads it upside-down and lets out a bright, dry laugh.\n\nSIMONE\nWell, so much for a sleepy weekend. Eat your toast before it gets cold, Julian. Tomorrow afternoon is going to be very educational for Martha Rosen."
    },
    {
      "beat_id": 63,
      "timestamp": "2026-11-21T16:40:00Z",
      "scene_title": "The London Ledger",
      "player_input": "I fast-forward thirty-three hours and five minutes past a ninety-nine-point-four percent Saturday matinee to Saturday afternoon at 4:40 PM around the walnut table in St. Mark's mezzanine lounge with Martha, Daniel, Rafael, and Claire while Simone rests downstairs before evening call. When Martha slams a strict six-month cast non-compete onto the wood trying to block Simone's six-week Montreal film leave because Arthur Lindholm just bought a stake in a rival West End spring transfer and her domestic bridge needs ninety-two percent weekly capacity, I slide Martha's non-compete smoothly back across the grain without raising my voice and lay down our Season Two covenant cleanly on the table: \"Take the cage off the table, Martha. We did not beat Arthur Lindholm by locking Simone inside a six-month non-compete the morning after Opening Night. Here is the clean counter-compact Claire can log for spring: first, Simone gets her honest six-week Montreal leave in late March backed by a top-flight Equity standby Rafael and Claire personally rehearse so St. Mark holds ninety-two percent weekly capacity through January and spring on ensemble depth, not handcuffs. Second, Daniel and I answer Tessa Byrne's Royal Court London email strictly under an open, actor-ratified rehearsal charter witnessed by Hannah Doyle and Equity UK so Arthur's rival West End play meets real competition in daylight. Nobody gets caged here again.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - AFTERNOON\n\nLate Saturday sunlight slants across the walnut table. A crisp six-month Broadway exclusivity rider lies beside Daniel's open laptop and Martha's 99.4% matinee ledger. Martha faces Julian, Rafael, Daniel, and Claire.\n\nMARTHA\nDo not lecture me about liberty after I cut my own royalty in half Wednesday, Julian! Arthur Lindholm just bought a twenty-percent stake in a rival West End spring transfer to freeze us out of London, and Simone's agent wants six weeks off in late March! Drop below ninety-two percent while she shoots in Montreal and my independent bridge bleeds out! Sign the exclusivity rider!\n\nJulian slides the unsigned exclusivity rider smoothly back across the walnut grain toward Martha.\n\nJULIAN\nTake the cage off the table, Martha. We did not beat Arthur Lindholm by locking Simone inside a six-month non-compete the morning after Opening Night. Here is the clean counter-compact Claire can log for spring: first, Simone gets her honest six-week Montreal leave in late March backed by a top-flight Equity standby Rafael and Claire personally rehearse so St. Mark holds ninety-two percent weekly capacity through January and spring on ensemble depth, not handcuffs. Second, Daniel and I answer Tessa Byrne's Royal Court London email strictly under an open, actor-ratified rehearsal charter witnessed by Hannah Doyle and Equity UK so Arthur's rival West End play meets real competition in daylight. Nobody gets caged here again.\n\nRafael leans forward onto his forearms beside Daniel, eyes bright and completely unyielding.\n\nRAFAEL\nHe is dead right, Martha. You put my name above the title beside Simone's for a reason. I can carry St. Mark's porch for six weeks alongside a killer standby we vet ourselves, and nobody in this company is signing a gilded leash after fighting Arthur Lindholm off our necks.\n\nDaniel turns his open laptop smoothly toward Martha, displaying Tessa Byrne's formal Royal Court London letterhead.\n\nDANIEL\nRead Tessa Byrne's email from eleven AM, Martha. Royal Court wants to co-produce our independent London transfer next spring outside Lindholm's Mayfair leases, with Hannah Doyle reviewing our open rehearsal charter. Cage Simone here and you kill the exact reputation that just opened London's back door.\n\nClaire clicks her pen cleanly once, opening a fresh page in her permanent resident prompt-book.\n\nCLAIRE\nLogged cleanly for Season Two: ninety-two percent winter floor, vetted spring standby audition calls starting next Tuesday, and zero non-competes on my callboard.\n\nMartha stares at Tessa Byrne's email for three quiet beats, then slowly tears her own exclusivity rider cleanly down the center and drops both halves beside her cup.\n\nMARTHA\nAll right. Caught myself slipping into Arthur's shoes for five minutes, and thank God you four did not let me wear them. Hold ninety-two percent through January snow, Rafael, and let us go take London right under Arthur Lindholm's nose on our own rules."
    },
    {
      "beat_id": 64,
      "timestamp": "2026-11-22T21:15:00Z",
      "scene_title": "The Fourth Wall Breathes",
      "player_input": "I fast-forward twenty-eight hours and thirty-five minutes to Sunday night at 9:15 PM, eighteen days to the minute after our first night on white spike tape, standing empty-handed on the quiet St. Mark apron after Opening Week closes at ninety-nine-point-four percent capacity while Claire wheels the single warm ghost light onto center mark, Rafael slings his duffel over his shoulder, Daniel sets two fresh yellow pages of a brand-new play on the table beside row four, and Simone steps onto the scuffed white tape in her dark wool coat. Looking out across five hundred sixteen quiet crimson seats with nothing metallic left in my pockets and zero lights to dim, I speak quietly to the room before turning to Simone: \"Ninety-nine-point-four percent across Opening Week, zero notes called, and not one wire left behind the glass. Daniel, leave those two yellow pages right in row four and I will read them Monday morning from the house where I belong. Rafael, get some rest before Tuesday standbys; Claire, thank you for holding the deck straight. And Simone, eighteen nights ago at nine-fifteen you asked why I clicked that lighter on this tape. My pockets are empty tonight, and I finally know the real answer.\"",
      "clean_script": "INT. ST. MARK REPERTORY - REHEARSAL STAGE - NIGHT\n\n9:15 PM. Eighteen nights after the brass click. One warm ghost light glows steadily over scuffed white spike tape and five hundred sixteen quiet crimson seats. Behind row ten, Claire's black flight case rests locked shut. Julian stands empty-handed on the apron beside Simone, Daniel, Rafael, and Claire.\n\nJULIAN\nNinety-nine-point-four percent across Opening Week, zero notes called, and not one wire left behind the glass. Daniel, leave those two yellow pages right in row four and I will read them Monday morning from the house where I belong. Rafael, get some rest before Tuesday standbys; Claire, thank you for holding the deck straight. And Simone, eighteen nights ago at nine-fifteen you asked why I clicked that lighter on this tape. My pockets are empty tonight, and I finally know the real answer.\n\nDaniel sets two crisp yellow opening pages squarely on the armrest of Row Four, Seat One, lifting two fingers in a dry, affectionate salute.\n\nDANIEL\nNo red pen attached, Julian. Just a clean first scene whenever you and Tessa Byrne are ready to test London on an open charter. Goodnight, everyone.\n\nRafael touches his knuckles once against the painted wooden porch sill, slinging his canvas duffel smoothly over one shoulder with easy, earned command.\n\nRAFAEL\nNinety-nine-point-four percent, Kaczmarek. Enjoy your Monday dark day. Tuesday morning we audition a standby who can survive winter snow without blinking.\n\nClaire hangs her master deck keys neatly on the wing hook beside the locked flight case, smiling once beneath the warm ghost-light halo.\n\nCLAIRE\nHouse clear, ghost light set at nine-sixteen sharp, zero brass relics on my stage. Lock the alley latch behind you two. Goodnight, Julian; goodnight, Simone.\n\nFootsteps fade cleanly out the stage door, leaving only the soft hum of the ghost light above the scuffed white tape. Simone steps evenly onto her mark beside Julian in her dark wool coat, looking out across the quiet crimson house.\n\nSIMONE\nEighteen nights ago I stood on this exact tape and asked whether you clicked that brass lighter to save Act Two or just prove you still could.\nThat lighter is buried in an Equity vault forever, London is waiting on an open charter, Montreal is four months away, and nobody in this building is performing grief for critics anymore.\n\nSimone draws one ordinary, smooth brass house key from her wool pocket and sets it gently into Julian's open palm.\n\nSIMONE\nNo trick cue, Julian, and no third door. Just a spare key to Grove Street because I want you coming home whenever you choose. Come on. Let the fourth wall breathe on its own tonight.\n\nSide by side in winter coats, Julian and Simone step off the white spike tape past the warm ghost light toward the cold air of West Forty-Fourth Street as the stage door clicks softly shut."
    }
  ]
}
```

---

## 3. Season 2 Launchpad Brief (Chunk 7+: Beats 65-76)

### Season 1 Settled 5-Axis Ledger (Beats 1-64 — Closed & Irreversible)
1. **Plot & Financial Verdict:** *The Glass Porch* opened on Broadway to a landmark, nuanced front-page rave from senior critic **Robert Gallagher** (praising equal co-lead mastery, Daniel's three-count silence, and Julian's dismantled Svengali apparatus while noting austere fragility). Opening Week closed at **99.4% capacity** with advance sales past **$1.35M**. However, **Arthur Lindholm's $2.2M London West End withdrawal remained permanent**; he exited St. Mark cleanly after honoring only Paragraph 7's bound domestic floor and acquired a **20% stake in a rival West End spring transfer**. **Martha Rosen** achieved full producing independence only by slashing her own royalty in half to close a lean **$480,000 domestic arts bridge** requiring **>=92% weekly capacity through January**.
2. **Thematic Reckoning:** Julian Kaczmarek permanently graduated from Svengali compulsion and hedonic applause to quiet ensemble stewardship: his tarnished brass lighter remains permanently sealed in Actors' Equity vault **File 44-B**, his unplugged god-mic cable stayed locked in Claire's booth even after Opening Night ended, and he held his Critics' Freeze moratorium unbroken even when Simone caught a vocal rasp three minutes before Act Two.
3. **Relational Truths:** **Julian & Simone** healed Grove Street completely in unmasked adult parity, crowned on Beat 64 by Simone handing Julian her ordinary brass Grove Street spare house key; **Rafael** stands sovereign as equal Broadway co-lead anchoring St. Mark's spring floor; **Daniel** holds full playwright sovereignty and placed two fresh yellow opening pages of a new play on Row Four Seat One; **Claire** signed as resident Broadway production stage manager; **Greg Okafor** attended Opening Night off-duty with his wife Denise; **Hannah Doyle** refused cheap absolution for 2023 London while rejecting Lindholm's town car and opening a strict Royal Court door.
4. **Completed Season 1 Triggers (Cleanly Retired -> `expired`):** `trg_lighter_candor`, `trg_daniel_equity_clock`, `trg_spike_tape_mirror`, `trg_lighter_custody_wager`, `trg_martha_probation_leash`, `trg_lindholm_extension_rider`, `trg_guild_comma_firewall`, `trg_three_count_porch_silence`, `trg_ensemble_press_parity`, `trg_billing_parity_lock`, `trg_critics_freeze_silence_oath`.

### Active Season 2 Hooks & Live Triggers (Exactly 2 Active)
1. **`trg_offstage_parity_vow` (`active` — Julian & Simone):** Enduring zero-third-door adult parity now tested outside the St. Mark crisis bubble by ordinary competing careers — specifically **Simone's negotiated six-week Montreal/Berlin independent film lead starting late March** and **Julian's Royal Court London return**.
2. **`trg_london_open_door_compact` (`active` — St. Mark Company, Hannah Doyle, Arthur Lindholm):** Season 2's twin institutional crucible:
   - **Broadway Winter Floor:** Hold St. Mark **>=92% weekly capacity through January snow** without coercive cast non-competes, launching **Tuesday morning Equity standby auditions** led by Rafael and Claire to cover Simone's six-week Montreal shoot.
   - **Independent London Return:** Answer **Tessa Byrne's Royal Court London** Spring 2027 inquiry (alongside Daniel's two fresh yellow Act One pages) strictly under an **open, actor-ratified rehearsal charter witnessed by Hannah Doyle and Equity UK** — directly challenging **Arthur Lindholm's rival West End spring transfer**.
