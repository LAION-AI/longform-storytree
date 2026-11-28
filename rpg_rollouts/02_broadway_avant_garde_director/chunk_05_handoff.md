# Subagent Rollout Handoff Pack — Chunk 05

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `41` → Beat `52` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-14T17:10:00Z` (Saturday, Nov 14, 2026 — 05:10 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `12` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `12` JSON beats to `chunk_05_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `06`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 40)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 41,
  "current_clock_iso": "2026-11-14T17:10:00Z",
  "current_day_label": "Saturday, Nov 14, 2026 — 05:10 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_spike_tape_mirror",
      "name": "The Whisper-Debt Rehearsal Compact",
      "status": "suppressed",
      "targets": [
        "npc_simone",
        "npc_rafael"
      ],
      "alert": "TIMER_DUE (234.3h >= 12.0h)",
      "condition": "Whenever Rafael enters on the Act Two downstage cross before Simone finishes her breath, both actors must hold whisper volume and zero physical contact; whoever breaks silence first owes the other one unguarded biographical truth in the wings before the next entrance.",
      "exceptions": [
        "Suspended during producer walk-throughs, Equity union audits, or technical stops called by Claire"
      ],
      "hard_invariants": [
        "Both actors retain full agency to refuse publicly or step off the mark; turns private candor into live dramatic pressure without removing consent"
      ],
      "intensity_driver": "suspended_by_equity_observer_exception",
      "collision_warnings": [
        "npc_simone: collides with trg_offstage_parity_vow, trg_three_count_porch_silence, trg_ensemble_press_parity",
        "npc_rafael: collides with trg_three_count_porch_silence, trg_ensemble_press_parity, trg_lindholm_extension_rider"
      ]
    },
    {
      "trigger_id": "trg_offstage_parity_vow",
      "name": "The Offstage Parity Rule",
      "status": "suppressed",
      "targets": [
        "npc_simone",
        "pc_julian"
      ],
      "alert": "TIMER_DUE (30.37h >= 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "breached_strict_rehearsal_formality_locked",
      "collision_warnings": [
        "npc_simone: collides with trg_spike_tape_mirror, trg_three_count_porch_silence, trg_ensemble_press_parity",
        "pc_julian: collides with trg_three_count_porch_silence, trg_ensemble_press_parity, trg_lindholm_extension_rider"
      ]
    },
    {
      "trigger_id": "trg_guild_comma_firewall",
      "name": "The Dramatists Guild Comma Firewall",
      "status": "active",
      "targets": [
        "npc_daniel",
        "npc_halvorsen",
        "npc_martha"
      ],
      "alert": "TIMER_DUE (97.43h >= 48.0h)",
      "condition": "Whenever Peter Halvorsen proposes or imposes any blocking, pause, or timing change that alters Daniel's registered Act Two beats without Daniel's written counter-signature, Daniel invokes formal Dramatists Guild approval rights on the record, freezing tech until Martha withdraws the note.",
      "exceptions": [
        "Pure electrical, rigging, or physical safety stops called by stage manager Claire"
      ],
      "hard_invariants": [
        "Daniel enforces this strictly to protect the authored play, never to shelter Julian; if Julian'smuggles an unapproved textual cut or offstage compulsion game, Daniel drops the shield immediately"
      ],
      "intensity_driver": "formal_guild_freeze_invoked_against_halvorsen",
      "collision_warnings": [
        "npc_daniel: collides with trg_ensemble_press_parity",
        "npc_martha: collides with trg_ensemble_press_parity, trg_lindholm_extension_rider"
      ]
    },
    {
      "trigger_id": "trg_three_count_porch_silence",
      "name": "The Three-Count Porch Threshold Pact",
      "status": "active",
      "targets": [
        "npc_simone",
        "npc_rafael",
        "pc_julian"
      ],
      "alert": "TIMER_DUE (19.3h >= 12.0h)",
      "condition": "On Cue Forty-Two, once Rafael delivers the porch-light line, neither actor may look toward the tech table, cross the wooden porch sill, or speak for three full silent counts measured purely by shared breath; whoever breaks early surrenders tempo control of Daniel's final four words ('You knew I would') to the other actor onstage.",
      "exceptions": [
        "Voided immediately if Claire calls a technical or safety hold, an Equity deputy interrupts, or an outsider disrupts the house mid-count"
      ],
      "hard_invariants": [
        "Logged openly in Claire's stage-management book with explicit actor consent, ensuring zero coercion under Martha's probation leash while transferring live rhythmic authorship from Julian to the actors"
      ],
      "intensity_driver": "pact_broken_by_rafael_early_step_triggering_icy_tempo_seizure",
      "collision_warnings": [
        "npc_simone: collides with trg_spike_tape_mirror, trg_offstage_parity_vow, trg_ensemble_press_parity",
        "npc_rafael: collides with trg_spike_tape_mirror, trg_ensemble_press_parity, trg_lindholm_extension_rider",
        "pc_julian: collides with trg_offstage_parity_vow, trg_ensemble_press_parity, trg_lindholm_extension_rider"
      ]
    },
    {
      "trigger_id": "trg_ensemble_press_parity",
      "name": "The Four-Chair Press Compact",
      "status": "suppressed",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_rafael",
        "npc_daniel",
        "npc_martha"
      ],
      "alert": "TIMER_DUE (30.58h >= 24.0h)",
      "condition": "Whenever press interviews the company during previews, Julian, Simone, Rafael, and Daniel sit at one shared table on the record and no participant may answer for another member's private biography or artistic motive; if Martha or a journalist forces a two-person director-and-muse sidebar or exploits off-clock personal disclosures, any single member may trigger an immediate walkout freezing all company press access for 48 hours.",
      "exceptions": [
        "Brief red-carpet photo calls strictly under two minutes with zero verbal Q-and-A"
      ],
      "hard_invariants": [
        "Binds Julian equally with Martha and the press; if Julian himself breaks parity by weaponizing a colleague's private truth onstage or at the table, the compact boomerangs directly onto him"
      ],
      "intensity_driver": "violated_by_julian_appropriating_simone_private_boston_truth_on_record",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_three_count_porch_silence, trg_lindholm_extension_rider",
        "npc_simone: collides with trg_spike_tape_mirror, trg_offstage_parity_vow, trg_three_count_porch_silence",
        "npc_rafael: collides with trg_spike_tape_mirror, trg_three_count_porch_silence, trg_lindholm_extension_rider",
        "npc_daniel: collides with trg_guild_comma_firewall",
        "npc_martha: collides with trg_guild_comma_firewall, trg_lindholm_extension_rider"
      ]
    },
    {
      "trigger_id": "trg_lindholm_extension_rider",
      "name": "Lindholm's Myth-or-Pullback Rider",
      "status": "active",
      "targets": [
        "npc_martha",
        "npc_lindholm",
        "pc_julian",
        "npc_rafael"
      ],
      "alert": "TIMER_TICKING (3.92h / 48.0h)",
      "condition": "Arthur Lindholm holds $1.8M in six-month extension escrow plus a $150,000 director bonus; unless Julian signs the Architect of Silence publicity rider (lobby brass-lighter display, solo-lead billing demoting Rafael, and full silence on Halvorsen/Equity) before Tuesday's Critics' Preview freeze, Lindholm pulls extension escrow and Martha reopens transfer talks with Peter Halvorsen from Chicago.",
      "exceptions": [
        "Voided if the entire ensemble signs a unified Guild/Equity solidarity stand backed by verified box office above 98 percent capacity through Sunday evening"
      ],
      "hard_invariants": [
        "Lindholm values mythic ticket-pricing leverage strictly over artistic integrity; Halvorsen is already booked on standby to fly in if Julian declines"
      ],
      "intensity_driver": "48-hour financial ultimatum colliding directly with Julian's attempt to earn back genuine ensemble parity",
      "collision_warnings": [
        "npc_martha: collides with trg_guild_comma_firewall, trg_ensemble_press_parity",
        "pc_julian: collides with trg_offstage_parity_vow, trg_three_count_porch_silence, trg_ensemble_press_parity",
        "npc_rafael: collides with trg_spike_tape_mirror, trg_three_count_porch_silence, trg_ensemble_press_parity"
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
        "knowledge_gained": "Learned Lindholm's $1.8M extension rider explicitly requires demoting Rafael's billing, exhibiting the brass lighter, and embracing the Svengali myth before Tuesday or Halvorsen returns"
      }
    },
    "npc_simone": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 28,
        "role": "lead_actress",
        "emotional": "razor_combative_dominance -> guarded_unforgiving_clarity",
        "artistic_flow": "transcendent_live_crowd_command -> brittle_weaponized_precision",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "enforced_strict_rehearsal_formality_banning_offstage_contact",
        "knowledge_gained": "Learned Julian refused a $150K bonus to protect Rafael's billing and exposed Lindholm's Tuesday Halvorsen ultimatum honestly"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "stern_conditional_watchfulness -> sharp_unsentimental_scrutiny",
        "knowledge_gained": "Discovered the exact escape clause in Lindholm's rider requiring unified Guild/Equity company solidarity backed by 98%+ Sunday box office",
        "cognitive_beliefs": "Realized Dramatists Guild approval protects registered stage pauses and timing beats, not merely spoken lines",
        "social_relational": "placed_guild_firewall_on_knife_edge_probation"
      }
    },
    "npc_claire": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "lighting_booth",
        "age": 31,
        "role": "stage_manager_witness",
        "emotional": "sober_frank_precision -> crisp_battle_readiness",
        "knowledge_gained": "Received Nadia Osei's Sunday follow-up request and discovered Peter Halvorsen's office claimed two row-six Sunday matinee comps under Lindholm's allocation",
        "social_relational": "frank_neutral_warning_to_julian"
      }
    },
    "npc_rafael": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "green_room",
        "age": 29,
        "role": "co_star_rival",
        "emotional": "raw_stung_isolation -> grim_startled_resolve",
        "social_relational": "fractured_onstage_trust_with_simone_after_breaking_pact",
        "knowledge_gained": "Learned Arthur Lindholm offered Julian $150K to demote Rafael's billing and display the brass lighter, and Julian refused and exposed the rider openly",
        "psychological_defense": "refuses_guilt_trip",
        "cognitive_beliefs": "False belief shattered: Greg Okafor was in Brooklyn last night, meaning Martha met a private lawyer at Sardi's, not Equity"
      }
    },
    "obj_brass_lighter": {
      "entity_type": "object",
      "state": {
        "spatial_location": "stage_left_prop_drawer",
        "association": "rehearsal_anchor_cue",
        "physical_condition": "closed_retired",
        "ownership_possession": "retired_to_stage_management_props"
      }
    },
    "loc_rehearsal_stage": {
      "entity_type": "location",
      "state": {
        "atmosphere": "quiet_pre_call_tension",
        "lighting": "bright_fluorescent -> dimmed_amber_70pct",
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
        "emotional": "energized_commercial_partnership -> clipped_combative_calculation",
        "social_relational": "pivoted_to_high_stakes_press_campaign",
        "cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright",
        "knowledge_gained": "Learned Julian permanently retired the brass lighter and joined Simone in demanding a four-chair NYT press table"
      }
    },
    "npc_greg": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 44,
        "role": "equity_deputy",
        "emotional": "measured_impartial_gravitas -> unmistakably_convinced_respect",
        "knowledge_gained": "Witnessed live unassisted craft and noted Halvorsen scraping his chair during an active silent beat"
      }
    },
    "npc_halvorsen": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "exiting_to_st_regis_and_chicago",
        "age": 49,
        "role": "visiting_director_consultant",
        "emotional": "stung_professional_respect_and_cold_exit_calculation -> icy_aristocratic_exit",
        "social_relational": "dismissed_cleanly_by_martha_after_equity_clearance",
        "cognitive_beliefs": "Realized Julian and Daniel built an airtight legal wall protecting Act Two pauses"
      }
    },
    "npc_lindholm": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 62,
        "role": "lead_investor",
        "emotional": "suave_evaluating_reserve -> confident_transactional_leverage",
        "knowledge_gained": "Briefed directly by Peter Halvorsen at the St. Regis on Julian's London brass-lighter history and Friday's Equity citation",
        "social_relational": "delivered_formal_48h_escrow_ultimatum_to_julian"
      }
    },
    "npc_nadia": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mezzanine_lounge",
        "age": 34,
        "role": "nyt_arts_reporter",
        "emotional": "cool_forensic_precision -> electrified_journalistic_clarity",
        "knowledge_gained": "Captured Julian's verbatim 'vestibule silence' quote and witnessed Simone go stone-cold immediately after his knuckle-tap"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Julian refused a $150,000 bonus and six-month guarantee rather than demote Rafael or display the brass lighter",
        "Nadia Osei replayed Friday's lounge tape and wants a Sunday follow-up",
        "Peter Halvorsen claimed two row-six investor comps for Sunday's 3:00 PM matinee under Lindholm's name"
      ],
      "falsely_believes": [
        "Nadia Osei is probably only chasing another sensational quote to sell Sunday papers"
      ],
      "hides": [
        "Tiny, fiercely guarded flicker of recognition that Julian put Rafael's billing ahead of $150,000—still refusing to let her heart drop its guard"
      ],
      "must_not_know": [
        "That Nadia Osei specifically heard Julian's two crisp knuckle-taps on the audio waveform"
      ],
      "nested_tom": [
        "Simone believes tomorrow's Sunday follow-up with Nadia will prove once and for all whether Julian can swallow his pride publicly"
      ]
    },
    "npc_daniel": {
      "knows": [
        "Paragraph seven of Lindholm's rider voids the Myth-or-Pullback conditions if the entire company signs a unified Guild/Equity stand with Sunday box office above 98%",
        "Nadia Osei wants a Sunday follow-up and Halvorsen will sit in row six tomorrow at 3:00 PM"
      ],
      "falsely_believes": [
        "Julian has a realistic shot at clearing Tuesday if he retracts the Svengali myth publicly and restores ensemble trust"
      ],
      "hides": [
        "Grudging respect that Julian laid Lindholm's $150K bribe face-up without spinning a single angle"
      ],
      "must_not_know": [
        "What Julian will actually confess if he sits back down with Nadia Osei Sunday"
      ],
      "nested_tom": [
        "Daniel believes Peter Halvorsen sitting in row six tomorrow is meant to spook Rafael and Simone into another onstage crack"
      ]
    },
    "npc_claire": {
      "knows": [
        "Box office is currently tracking at 100% capacity for Saturday night and Sunday matinee",
        "Nadia Osei wants a Sunday on-the-record follow-up after replaying Friday's tape",
        "Peter Halvorsen claimed two row-six seats under Arthur Lindholm's comps for Sunday at 3:00 PM"
      ],
      "falsely_believes": [
        "Martha knows Halvorsen is coming back tomorrow"
      ],
      "hides": [
        "Sharp protective loyalty seeing Julian lay the brown lighter envelope and the rider openly on the table"
      ],
      "must_not_know": [
        "Whether Martha will side with Lindholm or turn on him when she discovers Halvorsen's Sunday seats"
      ],
      "nested_tom": [
        "Claire believes Sunday afternoon is going to decide the entire Broadway future of St. Mark"
      ]
    },
    "npc_rafael": {
      "knows": [
        "Arthur Lindholm tried to pay Julian $150,000 to demote him off above-the-title billing, and Julian exposed the rider outright",
        "Peter Halvorsen is flying right back into row six tomorrow afternoon"
      ],
      "falsely_believes": [
        "Martha Rosen personally signed off on Halvorsen's Sunday matinee comps"
      ],
      "hides": [
        "Quiet shame over breaking the porch sill early last night giving way to fierce readiness to fight Lindholm"
      ],
      "must_not_know": [
        "That Lindholm gave Halvorsen those row-six seats without even warning Martha"
      ],
      "nested_tom": [
        "Rafael believes Simone is still keeping Julian on a short rope, which makes him trust the room slightly more"
      ]
    },
    "npc_martha": {
      "knows": [
        "Saturday matinee played to a full house with thunderous applause",
        "Julian has 48 hours to weigh Lindholm's extension rider"
      ],
      "falsely_believes": [
        "Julian is sitting alone in his office weighing the $150,000 bonus right now"
      ],
      "hides": [
        "Uneasy awareness that Arthur Lindholm is steering far harder than usual"
      ],
      "must_not_know": [
        "That Julian already exposed Lindholm's secret rider to the entire cast OR that Lindholm handed Halvorsen two row-six seats for Sunday without telling her"
      ],
      "nested_tom": [
        "Martha believes Sunday will be a smooth sold-out march toward Monday's signature"
      ]
    },
    "npc_greg": {
      "knows": [
        "St. Mark Repertory is fully cleared for Thursday's first preview with spotless documentation"
      ],
      "falsely_believes": [
        "Halvorsen will never bother this company again"
      ],
      "hides": [
        "Quiet intention to buy two personal tickets to see the full play next week with his wife"
      ],
      "must_not_know": [
        "Martha's New York Times press spin waiting in row nine tonight"
      ],
      "nested_tom": [
        "Greg believes Claire will keep this house running like Swiss clockwork"
      ]
    },
    "npc_halvorsen": {
      "knows": [
        "Arthur Lindholm reserved two row-six investor comps in his name for Sunday's 3:00 PM matinee and told him Friday night's five-count freeze proved the cast is tightening like wire"
      ],
      "falsely_believes": [
        "Seeing him walk down the St. Mark center aisle Sunday afternoon will push Julian back into defensive panic or force him to sign Lindholm's rider"
      ],
      "hides": [
        "Genuine curiosity over whether Julian Kaczmarek actually found a way to survive his own brilliance"
      ],
      "must_not_know": [
        "That Julian already refused Lindholm's $150K bribe and exposed paragraph seven's solidarity clause to Daniel, Rafael, and Simone"
      ],
      "nested_tom": [
        "Halvorsen believes Julian's cast is fractured beyond repair after Nadia Osei's Friday profile"
      ]
    },
    "npc_lindholm": {
      "knows": [
        "He just delivered a $1.8M extension / $150K bonus ultimatum expiring at Tuesday's Critics' Preview freeze",
        "Peter Halvorsen's office is already claiming two Sunday matinee house seats under Lindholm's investor comps"
      ],
      "falsely_believes": [
        "Julian will calculate the money over the weekend and sign Monday morning"
      ],
      "hides": [
        "That he already quietly offered Peter Halvorsen two row-six investor comps for Sunday's 3:00 PM matinee as a live reminder"
      ],
      "must_not_know": [
        "That Julian intends to lay the entire secret rider bare in front of Simone, Rafael, Daniel, and Claire right after matinee"
      ],
      "nested_tom": [
        "Lindholm believes Rafael and Simone will never find out about the billing demotion until the new poster proofs are already printed"
      ]
    },
    "npc_nadia": {
      "knows": [
        "Julian delivered an astonishingly specific 'vestibule' monologue, tapped his knuckles twice on the table, and made Simone go ice-cold on the spot",
        "Rafael openly called out Julian for shrinking the four-chair table back to one voice"
      ],
      "falsely_believes": [
        "Julian still exerts a dark, hypnotic Svengali control over his lead actress in plain sight"
      ],
      "hides": [
        "Pure journalistic triumph knowing she just captured the exact front-page portrait her editor wanted"
      ],
      "must_not_know": [
        "The literal Boston wedding origin of the 'vestibule' metaphor"
      ],
      "nested_tom": [
        "Nadia believes Martha and Arthur Lindholm are thrilled by the dramatic fireworks she just recorded"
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 35,
      "timestamp": "2026-11-13T10:48:00Z",
      "scene_title": "The Stolen Vestibule",
      "player_input": "Seeing Arthur Lindholm step halfway through the glass doors while Nadia Osei's recorder blinks red in the silence, my old strategist reflex fires before I stop myself. Instead of handing the floor to Simone, I lean forward cleanly to dismantle Nadia's Svengali frame with an unforgettable artistic thesis, tapping my knuckles twice in crisp cadence against the walnut tabletop toward Simone as I say: \"You are looking for a parlor trick where there is only human recognition, Nadia. Nobody needs a brass lighter to feel what happens on that word hallway. Every woman who has ever stood in a vestibule listening to her father lecture her about smoothing over awkward silences knows the exact second she refuses to cross back through a door and spend twenty years apologizing for taking up air. My job is not mining wounds; my job is holding the room quiet enough for an actress to walk into that recognition without flinching. Isn't that right, Simone?\"",
      "clean_script": "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING\n\nArthur Lindholm steps one quiet pace inside the glass doors beside Martha Rosen. Across the walnut table, Julian leans forward and taps his knuckles twice in crisp, measured rhythm against the polished wood toward Simone.\n\nJULIAN\nYou are looking for a parlor trick where there is only human recognition, Nadia. Nobody needs a brass lighter to feel what happens on that word hallway. Every woman who has ever stood in a vestibule listening to her father lecture her about smoothing over awkward silences knows the exact second she refuses to cross back through a door and spend twenty years apologizing for taking up air. My job is not mining wounds; my job is holding the room quiet enough for an actress to walk into that recognition without flinching. Isn't that right, Simone?\n\nDead quiet drops over the walnut table. Simone does not move a single muscle. Her hand lifts slowly off her china cup and rests flat beside her napkin, color draining clean from her cheekbones.\n\nNadia Osei stops writing halfway through the word vestibule, looking slowly from Julian's double-tapped knuckles to Simone's frozen profile.\n\nNADIA\nWhat an extraordinarily vivid image, Mr. Kaczmarek. Standing in a vestibule refusing to apologize for taking up air. Simone, is that the exact emotional recognition Julian built with you for page sixty-five?\n\nSimone's gaze lifts cleanly to Nadia's recorder, voice smooth, polished, and dead cold.\n\nSIMONE\nMr. Kaczmarek always loves the sound of his own architecture, Ms. Osei. My performance on page sixty-five belongs strictly to Daniel's script and my own craft.\nIf you will excuse me, I have a two o'clock appointment and nothing left to add for the New York Times.\n\nBeside her, Rafael stares straight at the spot on the walnut where Julian's knuckles tapped twice. Daniel's uncapped red pen drops onto his legal pad with a flat plastic clack.\n\nRAFAEL\nWait a minute. Four chairs, four voices, right? Funny how fast the room shrunk right back down to one voice tapping the table.\n\nAt the glass doors, Arthur Lindholm's mouth curves upward in slow, unmistakable approval as Martha Rosen checks her watch.\n\nNADIA\nThank you all very much. I have everything I need for tonight's early online edition."
    },
    {
      "beat_id": 36,
      "timestamp": "2026-11-13T11:05:00Z",
      "scene_title": "Strict Formality Locked",
      "player_input": "Seventeen minutes later at 11:05 AM, once Martha and Arthur Lindholm finish escorting Nadia Osei down the marble stairs, I step into the quiet brick corridor where Simone stands by the stage-door stairwell zipping her wool coat with Daniel leaning silently in the lounge doorway behind me. Stopping four full feet away without reaching for her arm or pretending it was a clever accident, I keep my voice bare and level: \"I broke it, Simone. Not by accident and not for the play. Lindholm stepped into the door, Nadia left a pocket of air, and I reached straight for the one true thing you gave me off 44th Street because my ego wanted to win the room. I am not asking you to smooth it over.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MEZZANINE CORRIDOR - MORNING\n\nHeavy brass lobby doors thud shut one floor below. Pale stairwell light falls across exposed brick. Simone finishes zipping her wool coat neatly to her collarbone as Julian stops four full feet away. Behind him in the lounge doorway, Daniel stands motionless with his legal pad tucked beneath one arm.\n\nJULIAN\nI broke it, Simone. Not by accident and not for the play. Lindholm stepped into the door, Nadia left a pocket of air, and I reached straight for the one true thing you gave me off 44th Street because my ego wanted to win the room. I am not asking you to smooth it over.\n\nSimone slips her dark scarf once around her neck, eyes clear, dry, and utterly devoid of tears.\n\nSIMONE\nGood. Because you are never smoothing anything over with me again, Julian.\nVestibule. Smoothing over awkward silences. Apologizing for taking up air. You sat in my bedroom at one-fifteen in the morning listening to the one piece of my life I never gave a single person in this industry, and forty-eight hours later you packaged it into a Times soundbite and tapped the wood twice so I would nod on cue.\nLook at how well your old habit works: Arthur Lindholm walked down those stairs smiling like he bought a racehorse, and Nadia Osei got her front-page Svengali.\nYou know the exact rule I laid down on your oak table last Friday night, Julian. Slip back into director-and-instrument games once, and the offstage door shuts permanently.\nFrom this minute through opening night, we do not meet off Forty-Fourth Street, we do not speak alone in a hallway, and every single blocking note you have for me goes strictly through Claire's headset. Clear, Mr. Kaczmarek?\n\nSimone pushes the steel stairwell bar open without waiting for an answer; the latch clicks clean behind her.\n\nFrom the lounge doorway, Daniel steps two paces into the brick hall, red pen capped tight between his fingers.\n\nDANIEL\nI do not know what happened in Boston or wherever you pulled that vestibule speech from, Julian, and I do not want to know.\nWhat I saw was two neat little knuckle-taps on walnut and my lead actress turning to glass while Rafael got shoved back into the wings.\nMy Dramatists Guild Comma Firewall stays in Claire's binder solely because I refuse to let Arthur Lindholm butcher my play. You pull one more private trick on my cast tonight, Julian, and I hand my shield straight back to Martha myself."
    },
    {
      "beat_id": 37,
      "timestamp": "2026-11-13T18:30:00Z",
      "scene_title": "The Architect of Silence",
      "player_input": "I fast-forward seven hours and twenty-five minutes to Friday evening at 6:30 PM in the backstage green room, forty-five minutes after Nadia Osei's online New York Times profile 'The Architect of Silence' hit every phone in Manhattan and pushed box-office sales out three extra weeks. Standing quietly inside the brick doorway without crossing into Simone's path or trying to soften the room, I glance at the folded printout slapping flat onto the coffee counter in front of Rafael and say evenly to the whole company: \"I read every paragraph on the walk over. My vestibule quote is at the top of column two, Hannah Doyle's brass lighter is in paragraph four, and Rafael got reduced to two lines of scenery while box office just sold out another twenty-one nights. I am not asking anyone here for absolution before eight o'clock. Tell me straight what you need from me to get through Preview Night Two clean.\"",
      "clean_script": "INT. ST. MARK REPERTORY - GREEN ROOM - EVENING\n\nHarsh yellow bulbs glare over the stained coffee counter. A folded printout of Nadia Osei's online New York Times article sits flat beside the kettle beneath Rafael's open palm. Simone stands near the costume rack fastening her silver watch without looking toward the doorway where Julian stands motionless.\n\nJULIAN\nI read every paragraph on the walk over. My vestibule quote is at the top of column two, Hannah Doyle's brass lighter is in paragraph four, and Rafael got reduced to two lines of scenery while box office just sold out another twenty-one nights. I am not asking anyone here for absolution before eight o'clock. Tell me straight what you need from me to get through Preview Night Two clean.\n\nRafael taps the folded paper once with his knuckle, voice low, flat, and razor sharp.\n\nRAFAEL\nTwo sentences, Julian. Out of two thousand words, Nadia Osei gave my entire Act Two performance two sentences and spent four paragraphs analyzing how Julian Kaczmarek sculpts a woman's vestibule silence.\nAnd read the last quote from your unnamed Chicago consultant before you walk out to row ten: four months before the mirror cracks. Tell you what I need tonight? Stay out of my wings and do not touch my tempo.\n\nWithout turning her head an inch from the wardrobe mirror, Simone speaks cleanly across the room to Claire beside the corkboard.\n\nSIMONE\nClaire, please inform Mr. Kaczmarek that my blocking at mark three is set, my vocal check is complete, and I require zero pre-curtain notes tonight.\nIf anything shifts electrically on Cue Forty-Two, relay it strictly through your stage-management headset.\n\nSimone picks up her black shawl and walks cleanly out toward the stage-left wings without sparing Julian a single glance. Rafael follows two paces behind her, letting the heavy corridor door thud shut.\n\nClaire exhales quietly, steps to the counter, and slides a sealed brown prop envelope slowly across the laminate toward Julian.\n\nCLAIRE\nYou should know what hit Martha's inbox fifteen minutes after Nadia's piece went live, Julian.\nArthur Lindholm loved the article so much he asked Martha if stage management can hand over your famous tarnished brass lighter for a velvet lobby display case beside the Playbill board before Sunday's press rush.\nI told Martha it is locked personal property until you sign a release. Your call, Julian, because tonight's house is already five hundred deep and nobody in that green room is breathing together anymore."
    },
    {
      "beat_id": 38,
      "timestamp": "2026-11-13T21:52:00Z",
      "scene_title": "A Knife Fight Called Music",
      "player_input": "I jump forward three hours and twenty-two minutes to 9:52 PM at Claire's rear lighting booth during Preview Night Two, the brown prop envelope still unopened in my coat pocket as five hundred people who just read Nadia Osei's profile lean forward for Act Two's porch climax. Watching Martha and Arthur Lindholm sit rapt in row four while Rafael approaches the wooden sill with stiff, coiled shoulders, I touch nothing on Claire's console and say quietly into the booth dark: \"Keep your hands off the lobby case, Claire; that lighter stays sealed in your drawer. Watch Rafael's feet right now on page sixty-four. He is not waiting for count three tonight.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE & BOOTH - NIGHT\n\nAmber Nine cuts crisp light across the clapboard porch. Five hundred silhouettes sit electric in the dark. In the rear booth, Julian stands beside Claire without touching the dimmer desk.\n\nJULIAN\nKeep your hands off the lobby case, Claire; that lighter stays sealed in your drawer. Watch Rafael's feet right now on page sixty-four. He is not waiting for count three tonight.\n\nDown on the apron, Rafael delivers the porch-light line louder and faster than Thursday, cutting straight toward Simone without yielding an inch of floor.\n\nRAFAEL\nYou left the porch light off on purpose. You wanted me to miss the step before you had to say goodbye.\n\nCount one drops across the house. Halfway through count two, Rafael deliberately steps half a foot over the wooden porch sill straight into Simone's light, breaking the Three-Count Pact clean in front of five hundred strangers.\n\nSimone does not blink or yield half an inch of wood. Claiming total tempo command under the pact's exact forfeit rule, she stretches the silence past three, past four, straight into an unbearable fifth count that freezes Rafael mid-step before her voice slices cold as surgical steel.\n\nSIMONE\nNo. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven. Stay out of the hallway. You knew I would.\n\nCLAIRE (OVER HEADSET)\nBlackout. Sound out.\n\nInstant thunderous applause breaks before two full seconds even pass. In row four, Arthur Lindholm leans swiftly toward Martha Rosen smiling broadly as the orchestra climbs to its feet cheering the fierce clash. In row seven, Daniel snaps his spiral notebook shut with one sharp crack and stares up toward the booth.\n\nBeside Julian, Claire lowers her headset boom off her mouth, voice flat and sober over the roaring house.\n\nCLAIRE\nListen to them roar out there, Julian. Five hundred people just paid two hundred dollars a seat to watch a knife fight and applauded because they thought it was music.\nMartha just texted my console phone: she and Arthur Lindholm want you alone onstage tomorrow afternoon at one-fifteen sharp before Saturday matinee. They are bringing contracts."
    },
    {
      "beat_id": 39,
      "timestamp": "2026-11-14T13:15:00Z",
      "scene_title": "One Point Eight Million in Velvet",
      "player_input": "I fast-forward fifteen hours and twenty-three minutes to Saturday afternoon at 1:15 PM on the empty St. Mark mainstage under stark daytime fluorescents, forty-five minutes before Saturday matinee curtain. Walking down the center aisle to Claire's deserted tech table where Arthur Lindholm stands beside Martha Rosen with a sleek navy contract binder already opened flat on the console, I keep my coat buttoned and do not pick up the gold pen waiting beside the signature line: \"Save the champagne pitch, Arthur. Claire told me you want my retired brass lighter under lobby glass, and Martha told me you brought contracts. Put every single condition on the table aloud right now, including whatever Peter Halvorsen told you over lunch at the St. Regis on Thursday.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - AFTERNOON\n\nHarsh overhead fluorescents flatten the empty wooden porch set. At row ten's tech console, Arthur Lindholm stands neatly beside Martha Rosen over an open navy leather contract folder and a heavy gold pen. Julian stops on the aisle side without touching the pen.\n\nJULIAN\nSave the champagne pitch, Arthur. Claire told me you want my retired brass lighter under lobby glass, and Martha told me you brought contracts. Put every single condition on the table aloud right now, including whatever Peter Halvorsen told you over lunch at the St. Regis on Thursday.\n\nArthur Lindholm lets out a soft, amused breath, smoothing one tailored cuff with unhurried finance-floor polish.\n\nLINDHOLM\nSharp ear, Julian. Peter Halvorsen is an old friend from Chicago who warned me your brilliance comes from dangerous edge. After watching your actress freeze a full house for five glacial seconds last night, I happen to agree with him.\nHere is my exact offer, zero fog. My syndicate has one point eight million dollars sitting in escrow for a six-month Broadway extension through May, plus a one-hundred-fifty-thousand-dollar signing bonus wired directly to you Monday morning.\nThree plain commercial terms attached before Tuesday's Critics' Preview freeze: first, you lean cleanly into Nadia Osei's Architect of Silence brand for Sunday's press cycle; second, that famous tarnished brass lighter goes into a velvet lobby vitrine tomorrow afternoon; third, we adjust key art and above-the-title billing to showcase Julian Kaczmarek and Simone alone while moving Rafael cleanly down to featured cast.\n\nMARTHA\nSign it before matinee curtain, Julian, and you walk into Critics' Week untouchable. You are not breaking a single Equity clause, Rafael still collects full Broadway scale, and you secure six months of work for forty union crew members.\nRefuse before Tuesday's freeze, and Arthur pulls escrow while I call Peter Halvorsen back from Chicago to run a clean commercial transfer without you.\n\nLindholm nudges the heavy gold pen two inches closer across the navy folder, smiling politely.\n\nLINDHOLM\nThink like a grown-up, Julian. You already gave Nadia Osei that marvelous vestibule speech yesterday morning. Why pretend now that you do not enjoy owning the room?\nForty-eight hours until Tuesday freeze. Enjoy your matinee, and try not to let sentiment cost you a career-defining run."
    },
    {
      "beat_id": 40,
      "timestamp": "2026-11-14T17:10:00Z",
      "scene_title": "Row Six Under Lindholm's Name",
      "player_input": "I jump forward three hours and fifty-five minutes to Saturday at 5:10 PM in the quiet backstage green room right after a tight, joyless matinee. Stepping cleanly inside while Simone, Rafael, and Daniel pack their coats and Claire hangs her headset on the hook, I set the sealed brown prop envelope containing the tarnished brass lighter flat onto the wooden table beside the unsigned copy of Lindholm's rider without trying to soften a single edge or look for sympathy: \"Sixty seconds, zero metaphors, zero excuses. I stole something private from Simone in that lounge yesterday for my own vanity and left Rafael erased in the Times. Four hours ago Arthur Lindholm offered me a hundred-fifty-thousand-dollar bonus with a Tuesday deadline: display that lighter under lobby glass, play the Architect of Silence, and demote Rafael off above-the-title billing, or Lindholm pulls one point eight million and Martha recalls Peter Halvorsen. I am not signing it. If you want me gone Tuesday, say the word. If you want to break Lindholm's rider together on your terms, tell me what proof you need in the next forty-eight hours.\"",
      "clean_script": "INT. ST. MARK REPERTORY - GREEN ROOM - LATE AFTERNOON\n\nGray dusk filters through the wired transom. Simone zips her tote by the mirror; Rafael slings his backpack; Daniel caps his red pen. Julian sets the sealed brown prop envelope beside a folded navy rider sheet squarely on the table.\n\nJULIAN\nSixty seconds, zero metaphors, zero excuses. I stole something private from Simone in that lounge yesterday for my own vanity and left Rafael erased in the Times. Four hours ago Arthur Lindholm offered me a hundred-fifty-thousand-dollar bonus with a Tuesday deadline: display that lighter under lobby glass, play the Architect of Silence, and demote Rafael off above-the-title billing, or Lindholm pulls one point eight million and Martha recalls Peter Halvorsen. I am not signing it. If you want me gone Tuesday, say the word. If you want to break Lindholm's rider together on your terms, tell me what proof you need in the next forty-eight hours.\n\nRafael stops cold beside the door, backpack strap slipping an inch down his coat sleeve as his gaze drops onto the navy contract sheet.\n\nRAFAEL\nDemote me off above-the-title billing. While offering you a hundred and fifty grand to put a lighter in a glass case.\nDo not expect a hug, Julian. You still burned us yesterday. You want proof? Put my equal billing in writing before Tuesday and burn that velvet lobby case in daylight.\n\nDaniel steps slowly over to the table, lifting the corner of the navy rider with two dry fingers.\n\nDANIEL\nLook at paragraph seven: Lindholm's escrow clause voids automatically if the entire company signs a unified Guild and Equity stand while box office holds above ninety-eight percent through Sunday.\nWhich means you cannot fix this with a clever monologue, Julian. You only survive Tuesday if every person in this room chooses freely to stand beside you again.\n\nSimone stands completely still beside the mirror, looking straight at Julian for the first time since Friday morning. Her voice stays quiet, clear, and wholly unyielding.\n\nSIMONE\nYou do not buy back Grove Street with one honest speech, Julian. My offstage boundary stays locked through opening night, zero exceptions.\nI am not giving Peter Halvorsen this porch either. Forty-eight hours, zero tricks. Show us who you are when your own neck is on the block.\n\nFootsteps hurry down the brick hall. Claire steps cleanly through the doorway holding a printed box-office sheet and her glowing phone.\n\nCLAIRE\nThen your forty-eight-hour test just moved up to tomorrow afternoon.\nNadia Osei just emailed asking for a Sunday follow-up on the record after replaying Friday's lounge tape. And box office just flagged two house comps claimed five minutes ago in row six for tomorrow's three o'clock matinee under Arthur Lindholm's investor allocation. Name on the envelope: Peter Halvorsen."
    }
  ]
}
```
