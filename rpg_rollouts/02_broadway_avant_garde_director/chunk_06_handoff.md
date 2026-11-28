# Subagent Rollout Handoff Pack — Chunk 06

- **Scenario:** `broadway_avant_garde_director` — *The Fourth Wall Rehearsal*
- **Beat Window:** Beat `53` → Beat `64` (`12` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-11-17T18:45:00Z` (Tuesday, Nov 17, 2026 — 06:45 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `12` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `12` JSON beats to `chunk_06_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `07`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 52)

```json
{
  "scenario_id": "broadway_avant_garde_director",
  "next_beat_id": 53,
  "current_clock_iso": "2026-11-17T18:45:00Z",
  "current_day_label": "Tuesday, Nov 17, 2026 — 06:45 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_spike_tape_mirror",
      "name": "The Whisper-Debt Rehearsal Compact",
      "status": "suppressed",
      "targets": [
        "npc_simone",
        "npc_rafael"
      ],
      "alert": "TIMER_DUE (307.88h >= 12.0h)",
      "condition": "Whenever Rafael enters on the Act Two downstage cross before Simone finishes her breath, both actors must hold whisper volume and zero physical contact; whoever breaks silence first owes the other one unguarded biographical truth in the wings before the next entrance.",
      "exceptions": [
        "Suspended during producer walk-throughs, Equity union audits, or technical stops called by Claire"
      ],
      "hard_invariants": [
        "Both actors retain full agency to refuse publicly or step off the mark; turns private candor into live dramatic pressure without removing consent"
      ],
      "intensity_driver": "suspended_by_equity_observer_exception",
      "collision_warnings": [
        "npc_simone: collides with trg_offstage_parity_vow, trg_three_count_porch_silence, trg_ensemble_press_parity, trg_billing_parity_lock, trg_critics_freeze_silence_oath",
        "npc_rafael: collides with trg_three_count_porch_silence, trg_ensemble_press_parity, trg_billing_parity_lock, trg_critics_freeze_silence_oath"
      ]
    },
    {
      "trigger_id": "trg_offstage_parity_vow",
      "name": "The Offstage Parity Rule",
      "status": "active",
      "targets": [
        "npc_simone",
        "pc_julian"
      ],
      "alert": "TIMER_TICKING (19.42h / 24.0h)",
      "condition": "Whenever Julian and Simone are alone off theater property, neither may invoke rehearsal craft, stage cues, or the brass lighter to dodge a direct personal answer; slipping back into director/instrument games immediately ends the evening and locks them back to strict rehearsal-room formality.",
      "exceptions": [
        "Emergency company crises requiring urgent stage-management coordination"
      ],
      "hard_invariants": [
        "Protects full adult parity and genuine connection over manipulative ego-control; breaks instantly if Julian reaches for a cue or status trick"
      ],
      "intensity_driver": "rebuilt_on_irreversible_costly_parity_no_third_door",
      "collision_warnings": [
        "npc_simone: collides with trg_spike_tape_mirror, trg_three_count_porch_silence, trg_ensemble_press_parity, trg_billing_parity_lock, trg_critics_freeze_silence_oath",
        "pc_julian: collides with trg_three_count_porch_silence, trg_ensemble_press_parity, trg_billing_parity_lock, trg_critics_freeze_silence_oath"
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
      "alert": "TIMER_DUE (171.02h >= 48.0h)",
      "condition": "Whenever Peter Halvorsen proposes or imposes any blocking, pause, or timing change that alters Daniel's registered Act Two beats without Daniel's written counter-signature, Daniel invokes formal Dramatists Guild approval rights on the record, freezing tech until Martha withdraws the note.",
      "exceptions": [
        "Pure electrical, rigging, or physical safety stops called by stage manager Claire"
      ],
      "hard_invariants": [
        "Daniel enforces this strictly to protect the authored play, never to shelter Julian; if Julian'smuggles an unapproved textual cut or offstage compulsion game, Daniel drops the shield immediately"
      ],
      "intensity_driver": "formal_guild_freeze_invoked_against_halvorsen",
      "collision_warnings": [
        "npc_daniel: collides with trg_ensemble_press_parity, trg_billing_parity_lock, trg_critics_freeze_silence_oath",
        "npc_martha: collides with trg_ensemble_press_parity, trg_billing_parity_lock"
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
      "alert": "TIMER_DUE (49.95h >= 12.0h)",
      "condition": "On Cue Forty-Two, once Rafael delivers the porch-light line, neither actor may look toward the tech table, cross the wooden porch sill, or speak for three full silent counts measured purely by shared breath; whoever breaks early surrenders tempo control of Daniel's final four words ('You knew I would') to the other actor onstage.",
      "exceptions": [
        "Voided immediately if Claire calls a technical or safety hold, an Equity deputy interrupts, or an outsider disrupts the house mid-count"
      ],
      "hard_invariants": [
        "Logged openly in Claire's stage-management book with explicit actor consent, ensuring zero coercion under Martha's probation leash while transferring live rhythmic authorship from Julian to the actors"
      ],
      "intensity_driver": "healed_sunday_matinee_flow_through_halvorsen_pen_click",
      "collision_warnings": [
        "npc_simone: collides with trg_spike_tape_mirror, trg_offstage_parity_vow, trg_ensemble_press_parity, trg_billing_parity_lock, trg_critics_freeze_silence_oath",
        "npc_rafael: collides with trg_spike_tape_mirror, trg_ensemble_press_parity, trg_billing_parity_lock, trg_critics_freeze_silence_oath",
        "pc_julian: collides with trg_offstage_parity_vow, trg_ensemble_press_parity, trg_billing_parity_lock, trg_critics_freeze_silence_oath"
      ]
    },
    {
      "trigger_id": "trg_ensemble_press_parity",
      "name": "The Four-Chair Press Compact",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_rafael",
        "npc_daniel",
        "npc_martha"
      ],
      "alert": "TIMER_DUE (54.5h >= 24.0h)",
      "condition": "Whenever press interviews the company during previews, Julian, Simone, Rafael, and Daniel sit at one shared table on the record and no participant may answer for another member's private biography or artistic motive; if Martha or a journalist forces a two-person director-and-muse sidebar or exploits off-clock personal disclosures, any single member may trigger an immediate walkout freezing all company press access for 48 hours.",
      "exceptions": [
        "Brief red-carpet photo calls strictly under two minutes with zero verbal Q-and-A"
      ],
      "hard_invariants": [
        "Binds Julian equally with Martha and the press; if Julian himself breaks parity by weaponizing a colleague's private truth onstage or at the table, the compact boomerangs directly onto him"
      ],
      "intensity_driver": "restored_by_public_on_record_ego_dismantling",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_three_count_porch_silence, trg_billing_parity_lock, trg_critics_freeze_silence_oath",
        "npc_simone: collides with trg_spike_tape_mirror, trg_offstage_parity_vow, trg_three_count_porch_silence, trg_billing_parity_lock, trg_critics_freeze_silence_oath",
        "npc_rafael: collides with trg_spike_tape_mirror, trg_three_count_porch_silence, trg_billing_parity_lock, trg_critics_freeze_silence_oath",
        "npc_daniel: collides with trg_guild_comma_firewall, trg_billing_parity_lock, trg_critics_freeze_silence_oath",
        "npc_martha: collides with trg_guild_comma_firewall, trg_billing_parity_lock"
      ]
    },
    {
      "trigger_id": "trg_billing_parity_lock",
      "name": "The Equal-Billing & Zero-Relic Covenant",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_rafael",
        "npc_daniel",
        "npc_greg",
        "npc_martha"
      ],
      "alert": "TIMER_DUE (56.25h >= 48.0h)",
      "condition": "Irrevocably binds above-the-title co-lead billing parity between Simone and Rafael and permanently seals the tarnished brass lighter into Actors' Equity archived custody, barring any velvet lobby display, solo-muse key art, or private prop cues for press leverage; any breach by Julian or a producer automatically triggers a unified Dramatists Guild and Actors' Equity work-stoppage notice.",
      "exceptions": [
        "Modifiable only by unanimous written consent of Simone, Rafael, Daniel, and Actors' Equity Deputy Greg Okafor"
      ],
      "hard_invariants": [
        "Removes the tarnished brass lighter permanently from Julian's possession and Lindholm's commercial reach while converting billing parity into an enforceable union firewall"
      ],
      "intensity_driver": "Direct legal counter-weapon colliding with Lindholm's $1.8M Myth-or-Pullback Rider",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_three_count_porch_silence, trg_ensemble_press_parity, trg_critics_freeze_silence_oath",
        "npc_simone: collides with trg_spike_tape_mirror, trg_offstage_parity_vow, trg_three_count_porch_silence, trg_ensemble_press_parity, trg_critics_freeze_silence_oath",
        "npc_rafael: collides with trg_spike_tape_mirror, trg_three_count_porch_silence, trg_ensemble_press_parity, trg_critics_freeze_silence_oath",
        "npc_daniel: collides with trg_guild_comma_firewall, trg_ensemble_press_parity, trg_critics_freeze_silence_oath",
        "npc_martha: collides with trg_guild_comma_firewall, trg_ensemble_press_parity"
      ]
    },
    {
      "trigger_id": "trg_critics_freeze_silence_oath",
      "name": "The Critics' Freeze No-Note Moratorium",
      "status": "active",
      "targets": [
        "pc_julian",
        "npc_simone",
        "npc_rafael",
        "npc_daniel",
        "npc_claire"
      ],
      "alert": "TIMER_TICKING (0.0h / 36.0h)",
      "condition": "From Monday 6:00 PM Critics' Freeze until Opening Night curtain falls, Julian surrenders all directorial veto, backstage notes, and row-ten microphone overrides over Act Two's porch climax, transferring full live rhythmic sovereignty on Cue Forty-Two exclusively to Simone, Rafael, and Claire's stamped book; any verbal adjustment or onstage intrusion by Julian immediately dissolves Daniel's Guild Comma Firewall and locks Simone's offstage boundary permanently beyond Opening Night.",
      "exceptions": [
        "Physical stage safety, electrical, or rigging emergencies called exclusively by stage manager Claire"
      ],
      "hard_invariants": [
        "Strips Julian of every last vestige of directorial control during the highest-stakes nights of the run, proving genuine trust in unassisted ensemble flow over Svengali mastery"
      ],
      "intensity_driver": "live_critics_preview_countdown_hands_off_curtain",
      "collision_warnings": [
        "pc_julian: collides with trg_offstage_parity_vow, trg_three_count_porch_silence, trg_ensemble_press_parity, trg_billing_parity_lock",
        "npc_simone: collides with trg_spike_tape_mirror, trg_offstage_parity_vow, trg_three_count_porch_silence, trg_ensemble_press_parity, trg_billing_parity_lock",
        "npc_rafael: collides with trg_spike_tape_mirror, trg_three_count_porch_silence, trg_ensemble_press_parity, trg_billing_parity_lock",
        "npc_daniel: collides with trg_guild_comma_firewall, trg_ensemble_press_parity, trg_billing_parity_lock"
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
        "location": "rehearsal_stage",
        "age": 28,
        "role": "lead_actress",
        "emotional": "deeply_charged_unmasked_intimacy -> lucid_grounded_partnership",
        "artistic_flow": "brittle_weaponized_precision -> luminous_shared_ensemble_flow",
        "psychological_defense": "polished_stage_mask -> stripped_by_cue",
        "social_relational": "rebuilt_earned_adult_parity_choosing_julian_freely",
        "knowledge_gained": "Read Hannah Doyle's 7:48 AM JFK text requesting noon coffee on Ninth Avenue before sitting beside Robert Gallagher tonight"
      }
    },
    "npc_daniel": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "row_four_auditorium",
        "age": 39,
        "role": "playwright_antagonist_foil",
        "emotional": "quiet_grounded_pride -> genuine_unsentimental_kinship",
        "knowledge_gained": "Learned Hannah Doyle is sitting beside Robert Gallagher in Row Four tomorrow night",
        "cognitive_beliefs": "Realized Dramatists Guild approval protects registered stage pauses and timing beats, not merely spoken lines",
        "social_relational": "fully_reconciled_creative_partnership_entering_critics_week"
      }
    },
    "npc_claire": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "lighting_booth",
        "age": 31,
        "role": "stage_manager_witness",
        "emotional": "steady_wry_warmth -> razor_opening_night_command",
        "knowledge_gained": "Verified Robert Gallagher, Hannah Doyle, Arthur Lindholm, and Nadia Osei all checked in for Tuesday 8:00 PM Critics' Preview",
        "social_relational": "frank_neutral_warning_to_julian"
      }
    },
    "npc_rafael": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "green_room",
        "age": 29,
        "role": "co_star_rival",
        "emotional": "bright_unshakeable_command -> grounded_brotherhood_trust",
        "social_relational": "forged_unconditional_craft_brotherhood_with_julian",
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
        "emotional": "grave_steady_resolve -> fierce_all_in_solidarity",
        "social_relational": "fully_aligned_with_company_entering_critics_preview",
        "cognitive_beliefs": "False belief shattered: Daniel legally locked stage silence under Guild copyright",
        "knowledge_gained": "Confirmed Lindholm's Row Four guest beside Robert Gallagher is Julian's 2023 London lead actress Hannah Doyle"
      }
    },
    "npc_greg": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "rehearsal_stage",
        "age": 44,
        "role": "equity_deputy",
        "emotional": "unmistakably_convinced_respect -> grave_unshakeable_backing",
        "knowledge_gained": "Took permanent Equity custody of Julian's brass lighter and witnessed the Equal-Billing Covenant alongside Paragraph 7's solidarity requirements"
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
        "location": "row_four_auditorium",
        "age": 62,
        "role": "lead_investor",
        "emotional": "cool_cutting_displeasure -> glacial_vindictive_precision",
        "knowledge_gained": "Heard Julian spoke to Nadia Osei at noon and realized Martha discovered Halvorsen's row-six comps",
        "social_relational": "withdrew_london_west_end_co_financing_escalating_critics_preview_stakes"
      }
    },
    "npc_nadia": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "mezzanine_lounge",
        "age": 34,
        "role": "nyt_arts_reporter",
        "emotional": "electrified_journalistic_clarity -> stunned_investigative_pivot",
        "knowledge_gained": "Learned Julian permanently surrendered the brass lighter to Equity archive, confessed Friday's knuckle-tap vanity on record, and refused Lindholm's $150K billing-demotion rider",
        "cognitive_beliefs": "False belief shattered: Julian is not running a secret Svengali trance; he admitted vanity openly and buried the lighter while Lindholm tried to buy the myth"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_simone": {
      "knows": [
        "Julian met Hannah Doyle honestly at noon without buying cheap forgiveness",
        "Robert Gallagher, Hannah Doyle, Arthur Lindholm, and Nadia Osei are all checked in for 8:00 PM curtain"
      ],
      "falsely_believes": [
        "Arthur Lindholm will sit quietly through the show once Gallagher is beside him"
      ],
      "hides": [
        "Electric, transcendent calm ready to give the defining performance of her career"
      ],
      "must_not_know": [
        "What unexpected intermission or post-curtain confrontation Hannah Doyle and Lindholm may spark in Chunk 6"
      ],
      "nested_tom": [
        "Simone believes Hannah Doyle will know within sixty seconds of Act Two that nobody onstage is performing under a leash"
      ]
    },
    "npc_daniel": {
      "knows": [
        "His frozen script, four restored words, and three-count silence are going live in front of Robert Gallagher at 8:00 PM"
      ],
      "falsely_believes": [
        "Gallagher will focus purely on the play's text and stillness"
      ],
      "hides": [
        "Quiet awe watching the whole company stand together without a single fracture left"
      ],
      "must_not_know": [
        "What Hannah Doyle actually whispers to Robert Gallagher at intermission"
      ],
      "nested_tom": [
        "Daniel believes this company just earned every single second of whatever comes next"
      ]
    },
    "npc_claire": {
      "knows": [
        "All 516 seats are scanned sold out and Gallagher, Hannah Doyle, Lindholm, and Nadia Osei are verified for 8:00 PM",
        "The god-mic stays locked inside her flight case under trg_critics_freeze_silence_oath"
      ],
      "falsely_believes": [
        "Pre-show check-in will proceed without a single lobby incident"
      ],
      "hides": [
        "Sharp, exhilarating focus calling the biggest night of her stage-management career"
      ],
      "must_not_know": [
        "What live curveball awaits during Act One, intermission, or Act Two in Chunk 6"
      ],
      "nested_tom": [
        "Claire believes nobody in New York has ever walked into a Critics' Preview cleaner than this room"
      ]
    },
    "npc_rafael": {
      "knows": [
        "Robert Gallagher, Hannah Doyle, and Lindholm are in Row Four",
        "His equal co-lead billing is printed cleanly on every Playbill in the house"
      ],
      "falsely_believes": [
        "Once tonight's curtain falls, the war with Lindholm is over"
      ],
      "hides": [
        "Pure, fearless joy standing beside Simone on Broadway's biggest night"
      ],
      "must_not_know": [
        "Whether Gallagher's review will be a historic rave or a razor-edged debate"
      ],
      "nested_tom": [
        "Rafael believes Julian sitting hands-off in the back row is the clearest answer London could ever ask for"
      ]
    },
    "npc_martha": {
      "knows": [
        "Without Lindholm's $2.2M West End floor, St. Mark's spring survival rides squarely on tonight's Critics' Preview reviews",
        "Julian gave Hannah Doyle an unvarnished noon meeting with zero spin"
      ],
      "falsely_believes": [
        "Hannah Doyle is still leaning heavily toward Lindholm's camp before curtain"
      ],
      "hides": [
        "Fierce, unexpected pride standing with Julian, Daniel, Simone, and Rafael all-in"
      ],
      "must_not_know": [
        "That Hannah Doyle was deeply shaken by seeing Greg Okafor's stamped Equity lighter receipt at noon"
      ],
      "nested_tom": [
        "Martha believes tonight's Critics' Preview will either make Broadway history or break her heart cleanly"
      ]
    },
    "npc_greg": {
      "knows": [
        "Paragraph 7 legally voided Lindholm's coercive terms on the record at 5:22 PM"
      ],
      "falsely_believes": [
        "Union work here is safely finished until opening week"
      ],
      "hides": [
        "Deep satisfaction closing a messy Broadway power grab cleanly inside the rules"
      ],
      "must_not_know": [
        "The identity of Lindholm's London guest"
      ],
      "nested_tom": [
        "Greg believes this company has the spine to survive Robert Gallagher too"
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
        "Domestic escrow is bound under Paragraph 7 and Halvorsen has withdrawn gracefully",
        "Pulling West End co-financing puts maximum pressure directly onto Tuesday night's Critics' Preview"
      ],
      "falsely_believes": [
        "Putting Hannah Doyle beside Robert Gallagher in Row Four will push Julian back into his old controlling panic before Tuesday freeze"
      ],
      "hides": [
        "Quiet satisfaction that he forced Julian to prove his purity in the harshest critical arena in New York"
      ],
      "must_not_know": [
        "That Nadia Osei is already filing a Monday column dismantling Halvorsen's St. Regis campaign and praising the company's honesty"
      ],
      "nested_tom": [
        "Lindholm believes Julian cannot sit through Monday freeze without grabbing the god-mic once Hannah Doyle's name surfaces"
      ]
    },
    "npc_nadia": {
      "knows": [
        "Julian confessed Friday's two knuckle-taps were cheap ego rather than a hypnotic cue",
        "Julian permanently deeded his tarnished brass lighter into Actors' Equity archive custody",
        "Arthur Lindholm offered $150,000 to demote Rafael and display the lighter under glass",
        "Peter Halvorsen claimed row-six comps for today's 3:00 PM matinee without Martha's knowledge"
      ],
      "falsely_believes": [
        "Martha Rosen may try to pull the interview quotes through her publicist before evening"
      ],
      "hides": [
        "Genuine editorial respect for a director who dismantled his own lucrative myth straight into a live mic"
      ],
      "must_not_know": [
        "Simone's private Boston wedding history behind Friday's vestibule phrasing"
      ],
      "nested_tom": [
        "Nadia believes Martha is about to explode at Arthur Lindholm before three o'clock curtain"
      ]
    },
    "npc_hannah": {
      "knows": [
        "Julian met her unadorned at noon, owned 2023 London cleanly, and showed her Actors' Equity's permanent archive receipt for the brass lighter",
        "She sits in Row Four Seat Two beside senior critic Robert Gallagher and Arthur Lindholm at 8:00 PM"
      ],
      "falsely_believes": [
        "There might still be a subtle trace of Julian's old conditioning hidden inside Simone's Act Two stillness"
      ],
      "hides": [
        "Startled, reluctant admiration that Julian did not beg her for a single favorable word at noon"
      ],
      "must_not_know": [
        "That Julian unplugged his own god-mic and surrendered Cue Forty-Two sovereignty thirty hours ago"
      ],
      "nested_tom": [
        "Hannah believes watching Simone and Rafael live from Row Four will tell her in ten seconds whether Julian truly changed"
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
    }
  ],
  "recent_beats": [
    {
      "beat_id": 47,
      "timestamp": "2026-11-16T11:10:00Z",
      "scene_title": "The Lighter Leaves the Room",
      "player_input": "I fast-forward seventeen hours and forty-eight minutes to Monday morning at 11:10 AM in St. Mark's mezzanine lounge as rain clears off West 44th Street and Nadia Osei's front-page Arts follow-up, 'The Lighter Leaves the Room,' sits open beside Martha Rosen's steaming coffee cup with Daniel and Claire across the walnut table. Looking straight at the printed seating chart Martha just slammed face-up beside the newspaper without flinching, I say evenly: \"Save the suspense, Martha. Arthur Lindholm did not fly a random London investor across the Atlantic to sit beside Robert Gallagher in row four tomorrow night. Read the name in seat four-oh-two out loud so Daniel and Claire hear it plain, and tell me right now whether you are asking me to fix a play that just stopped five hundred sixteen people dead, or whether you are panicking because my 2023 ghost just bought a plane ticket.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MEZZANINE LOUNGE - MORNING\n\nCrisp Monday sunlight cuts across the walnut table. A folded New York Times Arts section reading 'The Lighter Leaves the Room' lies beside a printed Tuesday seating manifest. Martha Rosen faces Julian across the wood with Daniel and Claire seated beside them.\n\nJULIAN\nSave the suspense, Martha. Arthur Lindholm did not fly a random London investor across the Atlantic to sit beside Robert Gallagher in row four tomorrow night. Read the name in seat four-oh-two out loud so Daniel and Claire hear it plain, and tell me right now whether you are asking me to fix a play that just stopped five hundred sixteen people dead, or whether you are panicking because my 2023 ghost just bought a plane ticket.\n\nMartha taps one sharp manicured nail straight onto seat 402 on the seating manifest.\n\nMARTHA\nHannah Doyle. British Airways overnight out of Heathrow, landing JFK six AM tomorrow, staying at the Carlyle on Arthur Lindholm's corporate card, seated in row four, seat two, right beside Robert Gallagher for Critics' Preview.\nYes, Nadia Osei's column this morning is a gift from heaven: advance sales jumped four hundred thousand dollars since eight AM and Peter Halvorsen looks like a back-alley gossip.\nNone of that saves our spring capitalization if Robert Gallagher leans over at intermission, asks Hannah Doyle whether Julian Kaczmarek's famous silence is hollow cruelty dressed up as high art, and files a pan Wednesday morning.\nWe have one final brush-up at three-thirty before six o'clock Critics' Freeze. I want you on the tech-table god-mic tightening Act Two's pacing by ten percent so Gallagher cannot call that three-count pause pretentious.\n\nDaniel uncapps his red pen slowly, laying it straight across Martha's seating chart.\n\nDANIEL\nTouch one tenth of a second on Cue Forty-Two without my signature, Martha, and my Dramatists Guild Comma Firewall freezes Tuesday's curtain myself.\nAnd listen to yourself: Arthur Lindholm spent fifteen thousand dollars flying Hannah Doyle across an ocean specifically hoping Julian panics, grabs that microphone at three-thirty, and starts barking adjustments like the old Svengali right before Critics' Freeze.\n\nCLAIRE\nDaniel is right, Martha. Simone and Rafael already read Nadia's column downstairs ten minutes ago, and box office already told Simone about seat four-oh-two.\nSimone is walking onto the mainstage at three-thirty waiting to see whether you reach for the god-mic the minute Hannah Doyle's name hits the room, Julian. You might want to decide before afternoon call who actually owns this porch."
    },
    {
      "beat_id": 48,
      "timestamp": "2026-11-16T15:30:00Z",
      "scene_title": "Surrender of the God-Mic",
      "player_input": "I jump forward four hours and twenty minutes to Monday afternoon at 3:30 PM on the St. Mark mainstage under crisp pre-freeze work-lights, with Martha Rosen sitting tight-lipped in row six beside her alligator folio, Daniel in row seven, and Simone and Rafael standing squarely beside the wooden porch sill. Walking calmly to row ten's tech console without touching a script page, I reach down in full view of the entire house, unplug the heavy XLR cable of the director's god-mic cleanly from Claire's desk, coil it neatly beside her open master logbook, and speak clearly across the open house without amplification: \"Log one final binding rule into your book before six o'clock Critics' Freeze, Claire. From six PM tonight until Opening Night curtain falls, I surrender every directorial veto, backstage note, and row-ten override over Act Two's porch climax. Live rhythmic sovereignty on Cue Forty-Two belongs exclusively to Simone, Rafael, and your stamped cue book. If I step onto that apron or speak a single adjustment to page sixty-four or sixty-five during Critics' Previews, Daniel immediately dissolves his Guild Comma Firewall and Simone locks her offstage boundary permanently past Opening Night. Only a physical safety hold from Claire overrides it. Martha, keep your folio closed; Hannah Doyle and Robert Gallagher can watch a play that nobody behind a desk is steering.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - AFTERNOON\n\nBright work-lights illuminate the wooden porch. Martha Rosen sits taut in row six with her alligator folio closed across her lap; Daniel watches from row seven. At row ten, Julian unplugs the god-mic XLR cable cleanly from Claire's console and coils it neatly beside her open book.\n\nJULIAN\nLog one final binding rule into your book before six o'clock Critics' Freeze, Claire. From six PM tonight until Opening Night curtain falls, I surrender every directorial veto, backstage note, and row-ten override over Act Two's porch climax. Live rhythmic sovereignty on Cue Forty-Two belongs exclusively to Simone, Rafael, and your stamped cue book. If I step onto that apron or speak a single adjustment to page sixty-four or sixty-five during Critics' Previews, Daniel immediately dissolves his Guild Comma Firewall and Simone locks her offstage boundary permanently past Opening Night. Only a physical safety hold from Claire overrides it. Martha, keep your folio closed; Hannah Doyle and Robert Gallagher can watch a play that nobody behind a desk is steering.\n\nDead quiet hangs over five hundred empty crimson seats. Claire picks up the coiled black cable, drops it neatly into her lockable flight case, and stamps the margin of her master logbook.\n\nCLAIRE\nUnplugged, stowed, and witnessed at three-thirty-two PM. Zero directorial mic, zero Cue Forty-Two notes through Opening Night.\n\nIn row six, Martha Rosen stares at the empty socket on Claire's desk for three long beats before letting out a short, rough exhale.\n\nMARTHA\nYou are either the bravest fool on Forty-Fourth Street or you finally learned something I spent twenty years missing, Julian. Fine. My folio stays shut. Just pray Robert Gallagher respects silence more than fireworks.\n\nOn the wooden apron, Rafael lets out a low whistle, glancing straight across at Simone with bright, unguarded grit.\n\nRAFAEL\nUnplugged the god-mic in front of Martha and handed us the whole porch before Critics' Night. All right, Kaczmarek. Put your feet up in row ten and watch us run your freeze clean.\n\nSimone stands motionless beside the porch sill, looking straight down the aisle at Julian. For the first time since Friday morning, the cold polish leaves her eyes entirely, replaced by quiet, unmistakable depth.\n\nSIMONE\nTen days ago I walked away from a streaming deal that would have bought my mother a house in Vermont because I wanted one room in New York where nobody pulls wires behind the glass.\nYou buried the lighter, you ate Friday's tape alive in the Times, and you just cut your own microphone thirty hours before Hannah Doyle walks into row four. Call places for freeze run, Claire. Let us show them what lives on this wood."
    },
    {
      "beat_id": 49,
      "timestamp": "2026-11-16T18:10:00Z",
      "scene_title": "Six O'Clock Freeze",
      "player_input": "I step forward two hours and forty minutes to Monday evening at 6:10 PM in the warm backstage green room ten minutes after Claire stamped Critics' Freeze across her master book following a spotless, zero-note Act Two run. Pulling on my wool overcoat beside the corkboard without hovering near Simone's chair or fishing for a single private glance from her, I set my house keys cleanly in my pocket and speak briefly to the entire room before turning toward the stage door: \"Freeze is stamped, the god-mic stays locked in Claire's flight case, and neither of you needs a single syllable from me between now and tomorrow night's eight o'clock curtain. Daniel, thank you for holding the ink steady; Rafael, get real sleep tonight; Claire, see you at five-thirty tomorrow for half-hour prep. Goodnight, everybody.\"",
      "clean_script": "INT. ST. MARK REPERTORY - GREEN ROOM - EVENING\n\nSoft yellow lamps warm the cluttered green room. Claire clips her stamped Critics' Freeze call sheet onto the corkboard as Daniel slips his locked script into a Guild courier pouch. Julian buttons his dark wool overcoat neatly by the doorway without crossing toward Simone.\n\nJULIAN\nFreeze is stamped, the god-mic stays locked in Claire's flight case, and neither of you needs a single syllable from me between now and tomorrow night's eight o'clock curtain. Daniel, thank you for holding the ink steady; Rafael, get real sleep tonight; Claire, see you at five-thirty tomorrow for half-hour prep. Goodnight, everybody.\n\nRafael steps over from the kettle, catching Julian's forearm once in a brief, solid grip with dry, unsentimental warmth.\n\nRAFAEL\nHold up one second before you hit the alley, Kaczmarek. Ten days ago I thought you only knew how to rig a room from behind glass. You stood between my name and a hundred-fifty grand, put my billing in Equity ink, and just sat through freeze without grabbing the mic once.\nTomorrow night Robert Gallagher and Arthur Lindholm can bring the whole West End into row four. Simone and I are holding that porch clean.\n\nDaniel seals the heavy Guild envelope and lifts two fingers in a crisp, dry salute from beside the coffee counter.\n\nDANIEL\nNot a comma moves between now and Tuesday blackout, Julian. Guild courier takes the master copy in ten minutes. Go home, eat a real dinner, and leave your phone off until sunrise.\n\nCLAIRE\nCallboard locked for Tuesday: company call six-thirty, Critics' Preview curtain eight sharp, zero backstage visitors permitted until after bows. Goodnight, Julian.\n\nJulian opens the heavy steel alley door and steps cleanly out into the cold November dusk without looking back once. The latch clicks shut behind him.\n\nAcross the room by the mirror, Simone slowly lifts her dark wool coat off the hook, pausing two quiet seconds as she watches the closed steel door before speaking softly to Claire.\n\nSIMONE\nDid you see that, Claire? Not one lingering look in the doorway, not one clever line asking if Friday is forgiven. He just locked his mic in your case and walked straight out into the cold.\nTell Rafael I am skipping diner dumplings tonight, Claire. I need a long walk down West Forty-Fourth to clear my head before I decide where I am knocking at eleven."
    },
    {
      "beat_id": 50,
      "timestamp": "2026-11-16T23:20:00Z",
      "scene_title": "The Threshold Unlocked",
      "player_input": "I fast-forward five hours and ten minutes to Monday night at 11:20 PM in my quiet Hell's Kitchen loft, tall factory windows streaked with cold November wind while one low amber lamp lights the scarred oak table holding only two glasses of cold water and zero scripts, zero brass lighter, and zero stage notes. When the street buzzer chimes once and Simone steps off the landing in her dark wool coat, I leave two clean paces of open floor between us without presuming a single thing and say softly: \"You do not owe me a word inside this door, Simone. No lighter on the oak table, no god-mic in the theater, no clever speech waiting to disarm you. If you walked up four flights to tell me Friday stays closed for good, say it straight and I will walk you to a cab. If you came back on your own terms, tell me the exact rule standing between us tonight.\"",
      "clean_script": "INT. JULIAN'S HELL'S KITCHEN LOFT - NIGHT\n\nAmber streetlamp glow slants across tall factory glass and the scarred oak dining table, empty save for two glasses of cold water. Simone steps inside, slipping her chilled wool scarf off her shoulders as Julian holds two quiet paces back.\n\nJULIAN\nYou do not owe me a word inside this door, Simone. No lighter on the oak table, no god-mic in the theater, no clever speech waiting to disarm you. If you walked up four flights to tell me Friday stays closed for good, say it straight and I will walk you to a cab. If you came back on your own terms, tell me the exact rule standing between us tonight.\n\nSimone sets her coat neatly over an oak chair, pausing beside the table where the tarnished lighter once sat ten nights ago. Her gaze stays dry, luminous, and completely unguarded.\n\nSIMONE\nTen nights ago I stood beside this wood and told you to keep the man who did not try to win the room. Friday you forgot him in front of Lindholm, and I slammed the door hard because I will never be somebody's trophy.\nZero cheap forgiveness on discount, Julian. You buried that lighter in Equity ink, took Nadia Osei's tape straight in the chest, protected Rafael at a hundred-fifty-thousand-dollar loss, unplugged your god-mic before Hannah Doyle arrives, and walked out at six without asking for grace.\nSo Offstage Parity stands back on this oak table strictly on my clock: zero director armor, zero hidden cues, and break this table twice and there is no third door. Clear?\nNow stop standing six feet away like you are waiting for Claire to call places. Come here.\n\nSimone closes the remaining floor herself, catching the collar of his dark wool shirt with warm, unhurried certainty and drawing his mouth down onto hers. Her lips part softly against his in a slow, deep kiss filled with quiet heat and equal command.\n\nWarm palms glide upward along his jawline and into his hair as his hands settle steadily at her waist, pulling her flush against his chest beside the amber-lit window. Breath mingles warm and unhurried between them while his lips trace slowly from the corner of her mouth along the delicate warmth beneath her ear and down the smooth line of her throat and collarbone.\n\nSIMONE\nNot a single wire left in the dark tonight. Just your pulse, my breath, and nobody keeping score until sunrise. Stay right there and let me feel you without the armor.\n\nSilk slips smoothly off her shoulder beneath warm fingertips caressing skin heated by close proximity, kissing slow and deep as she guides him backward across the quiet oak floor into the darkened bedroom doorway.\n\nFADE TO BLACK."
    },
    {
      "beat_id": 51,
      "timestamp": "2026-11-17T07:50:00Z",
      "scene_title": "Seven-Fifty Before Critics' Freeze",
      "player_input": "I cut eight hours and thirty minutes forward past the fade-to-black to Tuesday morning at 7:50 AM in the pale November daylight of my Hell's Kitchen loft, sitting across the scarred oak table from Simone over two steaming mugs of black coffee while city traffic wakes four floors below. When my phone chimes twice beside the sugar bowl, first Claire confirming box office is locked at one hundred percent with Robert Gallagher's press tickets cleared, and second a direct message from an unfamiliar UK number signed Hannah Doyle, I turn the screen face-up smoothly across the oak grain toward Simone without withholding a single word: \"No secrets on this table, Simone. Claire confirmed Gallagher's press seats cleared box office for eight sharp. And read the second message straight off the glass: Hannah Doyle landed at JFK at six, knows Arthur Lindholm put her in row four beside Robert Gallagher tonight, and wants black coffee on Ninth Avenue at noon before she decides what she tells the critics after curtain. Tell me straight what you think of that trap before I answer a single letter.\"",
      "clean_script": "INT. JULIAN'S HELL'S KITCHEN LOFT - MORNING\n\nFADE IN.\n\n7:50 AM. Pale Tuesday sun warms two stoneware coffee mugs across the scarred oak table. Simone sits opposite Julian in a dark knit sweater, hair tucked loosely behind one ear, reading the glowing phone he slides face-up across the wood.\n\nJULIAN\nNo secrets on this table, Simone. Claire confirmed Gallagher's press seats cleared box office for eight sharp. And read the second message straight off the glass: Hannah Doyle landed at JFK at six, knows Arthur Lindholm put her in row four beside Robert Gallagher tonight, and wants black coffee on Ninth Avenue at noon before she decides what she tells the critics after curtain. Tell me straight what you think of that trap before I answer a single letter.\n\nSimone lifts her mug with steady calm, takes one slow swallow of hot coffee, and sets it down beside his glowing screen without a flicker of jealousy or panic.\n\nSIMONE\nFirst, thank you for sliding the phone face-up before touching the keyboard. That right there is the difference between last week and this morning, Julian.\nSecond, read how she phrased it: 'before I decide what she tells the critics after curtain.' An actress flying across the Atlantic strictly to execute Arthur Lindholm's hit job does not text you at seven-forty-eight asking for black coffee on Ninth Avenue.\nShe read Nadia Osei's column on the plane, Julian. She saw that you locked your famous lighter in an Equity vault, and she cannot believe the man who drove her out of a London loft in twenty-twenty-three actually put the whip down.\n\nSimone leans one forearm casually along the sunlit oak grain, eyes sharp, warm, and completely clear.\n\nSIMONE\nGo meet her at noon in plain daylight, Julian. Not to charm her, not to sell our play, and definitely not to ask her for mercy with Robert Gallagher.\nBring Greg Okafor's stamped Equity archive receipt in your pocket only if she asks for proof, own whatever you broke in London without decorating it, and let her watch tonight's Act Two from row four with her own eyes.\nAnd remember one thing before we both walk into St. Mark tonight: last night on this floor worked because neither of us was trying to own the other. Keep that quiet inside your chest at noon, and London cannot touch you.\n\nAcross the counter, Simone's own phone buzzes once with a text from Rafael showing a photo of St. Mark's marquee gleaming under crisp Tuesday sun.\n\nSIMONE\nLook at Rafael's caption: 'Twelve hours to Critics' Night. Even the sidewalk looks awake.' Text Hannah Doyle back yes for twelve sharp, Julian, and I will see you onstage at six-forty-five before half-hour call."
    },
    {
      "beat_id": 52,
      "timestamp": "2026-11-17T18:45:00Z",
      "scene_title": "Row Four, Seat One",
      "player_input": "I fast-forward ten hours and fifty-five minutes to Tuesday evening at 6:45 PM on the amber-lit St. Mark mainstage apron, seventy-five minutes before Critics' Preview curtain, where Simone, Rafael, Daniel, Claire, and Martha stand quietly around the wooden porch sill before half-hour call clears the deck. Keeping both hands resting easily at my sides with the row-ten god-mic still locked inside Claire's flight case behind us, I give the whole company the plain truth of my noon coffee with Hannah Doyle without softening a single edge: \"No notes, Claire, my moratorium holds to the letter. Just one plain fact before half-hour call so nobody walks out blind. I sat across from Hannah Doyle on Ninth Avenue at noon, owned what I broke in London in twenty-twenty-three without defending myself, and laid Greg Okafor's Equity lighter receipt on the saucer. She did not forgive London and she refused to promise a single word about what she tells Robert Gallagher after curtain. She said she is sitting in row four, seat two tonight strictly to watch whether the silence onstage belongs to the actors or to me. At eight o'clock I am sitting in the back row with my hands off every switch. The porch is yours.\"",
      "clean_script": "INT. ST. MARK REPERTORY - MAINSTAGE - EVENING\n\nLow amber pre-show glow warms the clapboard porch. Behind row ten, Claire's locked black flight case rests shut over the unplugged god-mic. Simone, Rafael, Daniel, Claire, and Martha gather cleanly beside the wooden sill facing Julian.\n\nJULIAN\nNo notes, Claire, my moratorium holds to the letter. Just one plain fact before half-hour call so nobody walks out blind. I sat across from Hannah Doyle on Ninth Avenue at noon, owned what I broke in London in twenty-twenty-three without defending myself, and laid Greg Okafor's Equity lighter receipt on the saucer. She did not forgive London and she refused to promise a single word about what she tells Robert Gallagher after curtain. She said she is sitting in row four, seat two tonight strictly to watch whether the silence onstage belongs to the actors or to me. At eight o'clock I am sitting in the back row with my hands off every switch. The porch is yours.\n\nClaire glances once down at her glowing box-office tablet, then lifts crisp, steady eyes across the company.\n\nCLAIRE\nPress desk just verified all four VIP check-ins for row four at eight sharp: senior critic Robert Gallagher in seat one, Hannah Doyle in seat two, Arthur Lindholm in seat three, and Nadia Osei confirmed in row nine covering Critics' Preview for the Times.\nZero backstage visitors, zero directorial mic, five hundred sixteen tickets scanned and sold out. Fifteen minutes to half-hour call.\n\nMartha Rosen adjusts her charcoal coat collar beside the steps, studying Julian for two sharp seconds before nodding once with fierce, unsentimental grit.\n\nMARTHA\nArthur Lindholm's two-point-two-million West End cushion is gone, Robert Gallagher's pen is uncapped in row four, and London is sitting right beside him waiting to see whether your repentance is real or just better PR.\nEverything we built over fourteen brutal days comes down to two live hours starting at eight sharp. Show them something money cannot stage-manage, Julian.\n\nDaniel rests one steady hand briefly against the wooden porch doorframe, glancing across at Rafael and Simone.\n\nDANIEL\nFour words on page sixty-five, three silent counts in ink, and nobody pulling a wire behind the glass. Let Robert Gallagher listen to that.\n\nRafael touches his knuckles once against the painted wooden sill, grinning cleanly at Simone before nodding toward Julian.\n\nRAFAEL\nGo take your back-row seat, Kaczmarek. Tonight we show London who owns Forty-Fourth Street.\n\nSimone steps quietly onto her center mark under Amber Nine, meeting Julian's eyes across the open apron with luminous, completely unmasked stillness.\n\nSIMONE\nNo lighter, no god-mic, no armor. Sit in the dark and watch us fly, Julian.\n\nCLAIRE (OVER HEADSET)\nDeck clear for pre-show sweep! Places for Critics' Preview half-hour in fifteen minutes, company. House doors open at seven-thirty sharp."
    }
  ]
}
```

---

## 3. Season 1 Finale Dramatic & Mechanical Brief (Chunk 6: Beats 53-64)

- **Threshold Entry State (Beat 52 -> Beat 53):** Tuesday, Nov 17, 2026 at 6:45 PM, 75 minutes before **Critics' Preview Curtain** (8:00 PM), advancing through Critics' Preview live Act One/Intermission/Act Two, late-night review drop, Wednesday morning fallout, and **Opening Night Finale** (Beats 53-64).
- **Locked High-Stakes Convergences to Pay Off:**
  1. **Row Four Crucible:** Senior theater critic **Robert Gallagher** (Seat 401), Julian's 2023 London actress **Hannah Doyle** (Seat 402, unsettled after noon coffee yet making zero promises), **Arthur Lindholm** (Seat 403, having yanked $2.2M in West End co-financing), and **Nadia Osei** (Row 9 covering Critics' Night).
  2. **Live `trg_critics_freeze_silence_oath` Test:** Julian is legally and morally bound hands-off in the back row with the god-mic locked inside Claire's flight case; any single verbal adjustment or onstage intrusion during Critics' Preview dissolves Daniel's `trg_guild_comma_firewall` and permanently re-locks Simone's rebuilt `trg_offstage_parity_vow` (zero-third-door rule).
  3. **Live `trg_three_count_porch_silence` Peak Climax:** Simone and Rafael own Cue Forty-Two completely onstage before Gallagher and Hannah Doyle—delivering the definitive artistic verdict on hollow Svengali control vs. genuine uncoerced artistic flow, belonging, and earned meaning (never naming frameworks aloud).
  4. **Intermission / Post-Curtain Reckoning:** Hannah Doyle's live reaction to seeing unconditioned stillness onstage, Arthur Lindholm's final financial calculation when Gallagher's review drops, Martha's capitalization outcome, Greg Okafor attending Opening Week with his wife (from Beat 42 callback), and Julian & Simone's adult parity crossing cleanly into Opening Night without illusions.
- **Validation Gates:** Maintain `0 errors / 0 warnings`, `350-500` visible words per beat, `>=80%` dialogue ratio, `0` em-dashes, `0` stock cliches/rolling lexicon tics, strict PC-agency firewall, and explicit auditing of all 6 active triggers (`trg_guild_comma_firewall`, `trg_three_count_porch_silence`, `trg_billing_parity_lock`, `trg_ensemble_press_parity`, `trg_critics_freeze_silence_oath`, `trg_offstage_parity_vow`).
