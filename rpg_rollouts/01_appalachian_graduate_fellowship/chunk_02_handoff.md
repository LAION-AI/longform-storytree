# Subagent Rollout Handoff Pack — Chunk 02

- **Scenario:** `appalachian_graduate_fellowship` — *The Alder Ridge Seminar*
- **Beat Window:** Beat `9` → Beat `38` (`30` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-10-16T21:52:00Z` (Friday, Oct 16, 2026 — 09:52 PM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `30` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `30` JSON beats to `chunk_02_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `03`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 8)

```json
{
  "scenario_id": "appalachian_graduate_fellowship",
  "next_beat_id": 9,
  "current_clock_iso": "2026-10-16T21:52:00Z",
  "current_day_label": "Friday, Oct 16, 2026 — 09:52 PM UTC",
  "active_triggers_preflight": [
    {
      "trigger_id": "trg_sisyphus_curiosity",
      "name": "The Unfinished Hypothesis Loop",
      "status": "active",
      "targets": [
        "npc_miriam"
      ],
      "alert": "TIMER_TICKING (0.0h / 12.0h)",
      "condition": "Whenever Miriam feels tempted to abandon her self-observation experiment or report anomalies to Professor Gert, a sharp intellectual curiosity flare makes solving the paradox herself feel irresistibly urgent—while leaving her analytical skepticism 100% intact.",
      "exceptions": [
        "Does not suppress fear if physical danger appears",
        "Does not stop her from confiding partial doubts to Tobias"
      ],
      "hard_invariants": [
        "Miriam retains full critical intellect and journals every anomaly honestly",
        "Cannot be dissolved without explicit counter-cue"
      ],
      "intensity_driver": "reignited_by_basel_trustee_override_mystery",
      "collision_warnings": [
        "npc_miriam: collides with trg_honest_counterweight"
      ]
    },
    {
      "trigger_id": "trg_nora_proxy_pride",
      "name": "Rival Prestige Escalator",
      "status": "active",
      "targets": [
        "npc_nora"
      ],
      "alert": "TIMER_TICKING (0.0h / 24.0h)",
      "condition": "When Nora sees Miriam receiving academic or social attention, Nora's pride drives her to experiment with persuasion techniques on fellow grad students while publicly dismissing them as childish.",
      "exceptions": [
        "Inactive during formal faculty evaluations"
      ],
      "hard_invariants": [
        "Nora genuinely believes the impulse is entirely her own ambition"
      ],
      "intensity_driver": "transformed_into_cold_autonomous_leverage",
      "collision_warnings": [
        "npc_nora: collides with trg_velvet_mirror_cadence"
      ]
    },
    {
      "trigger_id": "trg_velvet_mirror_cadence",
      "name": "The Double-Tap Wager",
      "status": "suppressed",
      "targets": [
        "npc_nora"
      ],
      "alert": "TIMER_TICKING (0.62h / 18.0h)",
      "condition": "Whenever Nora hears a double-tap on ceramic or glass or recalls Konrad's eighteen-hour wager, she feels an intense, self-authored drive to extract an unguarded concession or access favor from a skeptical peer and showcase the triumph to Konrad.",
      "exceptions": [
        "Suppressed immediately in the physical presence of Prof. Gert or formal faculty members",
        "Blocked if anyone asks her plainly in flat uncadenced speech whether winning the bet actually makes her happy or leaves her empty"
      ],
      "hard_invariants": [
        "Nora retains full quantitative rigor and rationalizes every gambit as empirical field research",
        "Cannot be dissolved without explicit counter-cue or direct self-recognition"
      ],
      "intensity_driver": "blocked_by_direct_happiness_probe_and_faculty_presence",
      "collision_warnings": [
        "npc_nora: collides with trg_nora_proxy_pride"
      ]
    },
    {
      "trigger_id": "trg_honest_counterweight",
      "name": "The Honest Counterweight Compact",
      "status": "active",
      "targets": [
        "npc_miriam"
      ],
      "alert": "TIMER_TICKING (0.0h / 24.0h)",
      "condition": "Whenever Miriam notices an uncharacteristic pull toward Konrad or considers escalating her suspicion to Prof. Gert within 24 hours, she feels compelled to interrogate aloud whether the draw is hollow appetite or genuine chosen meaning, withholding raw journal pages from Gert until she tests Konrad directly.",
      "exceptions": [
        "Inactive immediately if physical safety or coercive harm threatens any fellow",
        "Does not prevent sharing high-level methodological doubts with Tobias"
      ],
      "hard_invariants": [
        "Preserves Miriam's full critical skepticism and forbids uncritical compliance",
        "Intensifies authentic relational tension whenever Konrad drops performative poise"
      ],
      "intensity_driver": "deepened_into_genuine_vulnerability",
      "collision_warnings": [
        "npc_miriam: collides with trg_sisyphus_curiosity"
      ]
    }
  ],
  "entities_folded_state": {
    "pc_konrad": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "slate_balcony",
        "emotional": "composed_gravity -> unguarded_human_reckoning",
        "cover_intact": true,
        "knowledge_gained": "gert_is_actively_probing_2025_zurich_dates"
      }
    },
    "npc_miriam": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "slate_balcony",
        "age": 25,
        "role": "anthropology_phd_fellow",
        "emotional": "raw_ambivalent_intimacy -> stunned_razor_focus",
        "trust_in_konrad": "volatile_earned_closeness",
        "cognitive_beliefs": "accepts_24h_testing_compact_while_testing_konrads_own_motive",
        "knowledge_gained": "learned_gerts_2019_reprimand_and_konrads_basel_trustee_override_letter"
      }
    },
    "npc_nora": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "slate_balcony",
        "age": 24,
        "role": "economics_fellow_rival",
        "emotional": "hollow_stung_defensiveness -> icy_sovereign_fury",
        "secret_interest": "behavioral_persuasion",
        "cognitive_beliefs": "views_18h_wager_as_her_own_empirical_proof",
        "psychological_defense": "bravado_cracked_briefly",
        "knowledge_gained": "witnessed_konrad_and_miriam_intimate_alone_in_the_fog",
        "social_relational": "reclaims_active_leverage_over_konrad_and_gert"
      }
    },
    "npc_tobias": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "slate_balcony",
        "age": 26,
        "role": "law_fellow_confidant",
        "emotional": "sharp_betrayed_clarity -> cold_trial_confrontation",
        "cognitive_beliefs": "notices_unusual_intimacy_and_tension_between_miriam_and_konrad",
        "knowledge_gained": "deduced_nora_kept_keycard_and_signaled_konrad_with_double_tap"
      }
    },
    "npc_prof_gert": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "grad_lounge",
        "age": 54,
        "role": "ethics_board_chair_antagonist",
        "emotional": "dry_institutional_command -> quiet_checkmate_courtesy",
        "social_relational": "tightens_zurich_deadline_to_0600_utc_saturday"
      }
    },
    "obj_field_journal": {
      "entity_type": "object",
      "state": {
        "spatial_location": "grad_lounge_reading_table",
        "owner": "npc_miriam",
        "entries_count": 19,
        "physical_condition": "open_annotated_timestamps"
      }
    },
    "obj_index_card": {
      "entity_type": "object",
      "state": {
        "spatial_location": "miriam_coat_pocket",
        "physical_condition": "blank_crisp"
      }
    },
    "obj_zurich_dossier": {
      "entity_type": "object",
      "state": {
        "spatial_location": "prof_gert_forearm_dean_hallway",
        "owner": "npc_prof_gert",
        "functional_or_digital_state": "contains_zurich_renovation_notice_and_date_gap"
      }
    },
    "obj_archive_keycard": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_lent_unreturned",
        "spatial_location": "under_cork_coaster_spotted_by_gert",
        "functional_or_digital_state": "used_in_restricted_faculty_archive_4pm"
      }
    },
    "loc_grad_lounge": {
      "entity_type": "location",
      "state": {
        "atmosphere": "taut_three_way_standoff_interrupted_by_faculty_approach"
      }
    },
    "loc_slate_balcony": {
      "entity_type": "location",
      "state": {
        "lighting": "dim_amber_window_spill_in_thick_fog",
        "atmosphere": "hushed_exposed_intimacy"
      }
    },
    "obj_archive_printout": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_holding_copied_by_nora",
        "spatial_location": "slate_balcony_in_tobias_hand",
        "functional_or_digital_state": "contains_gert_2019_reprimand_and_konrad_mystery_sponsor_letter"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_miriam": {
      "knows": [
        "Konrad left Zurich for six months and Dr. Brunner retired",
        "Gert received a sealed 2019 ethics-board reprimand",
        "Konrad's Alder Ridge appointment carries a confidential Basel trustee override stamp",
        "Nora used Tobias's swipe card to pull both pages"
      ],
      "falsely_believes": [
        "Konrad deliberately hid the Basel override three minutes ago to keep her emotionally compliant"
      ],
      "hides": [
        "Her three suspect journal pages and the stinging disappointment beneath her composure"
      ],
      "must_not_know": [
        "Who actually signed the Basel trustee override or why"
      ],
      "nested_tom": [
        "Miriam believes Nora thinks she just shattered any real trust between Miriam and Konrad"
      ]
    },
    "npc_prof_gert": {
      "knows": [
        "It is 9:52 PM and nobody has knocked on his study door yet",
        "Zurich's full transcript arrives at 06:00 UTC"
      ],
      "falsely_believes": [
        "His 2019 ethics-board reprimand is safely locked away upstairs"
      ],
      "hides": [
        "His anxiety over whether another unvetted visiting fellow could cost him the ethics chair"
      ],
      "must_not_know": [
        "Tobias and Nora are holding copies of his 2019 reprimand on the balcony right now"
      ],
      "nested_tom": [
        "Gert believes Konrad thinks silence will stall the inquiry until Monday"
      ]
    },
    "npc_nora": {
      "knows": [
        "She pulled Gert's 2019 reprimand and Konrad's Basel override letter",
        "Gert's study closes in eight minutes and Zurich replies in eight hours",
        "Konrad and Miriam were sharing a private moment in the fog"
      ],
      "falsely_believes": [
        "She now holds decisive control over the whole hilltop board"
      ],
      "hides": [
        "The lingering bruise from Konrad's Beat 6 question about feeling empty after winning"
      ],
      "must_not_know": [
        "That Gert's 2019 reprimand involves an archive audit trail that logs every swipe card that accesses that specific folder"
      ],
      "nested_tom": [
        "Nora believes Konrad thinks she is still playing his parlor game rather than running her own"
      ]
    },
    "npc_tobias": {
      "knows": [
        "Gert has a buried 2019 ethics reprimand",
        "Konrad was backed by an undisclosed Basel trustee override",
        "Miriam and Konrad were standing close in the fog talking about burning or keeping journal pages before six"
      ],
      "falsely_believes": [
        "Konrad may have been sent to harvest Miriam's fieldwork or test fellows for an external Basel sponsor"
      ],
      "hides": [
        "His worry that using Gert's 2019 reprimand as leverage would cross his own legal ethics"
      ],
      "must_not_know": [
        "The exact contents of Miriam's three hidden journal pages",
        "The truth behind Konrad's Basel connection"
      ],
      "nested_tom": [
        "Tobias believes Nora thinks blackmailing Gert is a clean win-win game"
      ]
    }
  },
  "rolling_tic_warnings": {},
  "arc_summaries": [
    {
      "chunk_index": 1,
      "beat_range": "1-8",
      "time_span": "2026-10-15T19:30:00Z -> 2026-10-16T21:52:00Z (26h 22m, including +25h 5m strategic drift skip)",
      "summary": "Konrad's bespoke Montpelier coffee opening hooks Miriam's curiosity loop and draws Nora into a three-way status duel. Konrad plants two new layered triggers: trg_velvet_mirror_cadence (18h double-tap wager on Nora) and trg_honest_counterweight (24h candor compact on Miriam). Upstairs, Prof. Gert probes Konrad's spring 2025 Zurich gap using a closed reading room and signals his 48h Zurich registrar check. After a 25-hour strategic skip, Nora weaponizes Tobias's restricted archive keycard and double-taps her saucer in public; Konrad triggers both of Nora's scope exceptions right as Gert enters and compresses the Zurich transcript unlock to 06:00 UTC Saturday. On the foggy slate balcony, Konrad drops every parlor cue and confesses his deliberate Zurich gap, earning raw lucid intimacy from Miriam, until Tobias and Nora burst out holding Nora's restricted archive printout: Gert's sealed 2019 ethics-board reprimand and Konrad's confidential Basel trustee-override sponsorship letter."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 3,
      "timestamp": "2026-10-15T19:45:00Z",
      "scene_title": "The Marginalia Wager",
      "player_input": "I step back to the table, lay a blank index card beside her clasped journal without touching the leather, and speak plainly without any parlor tricks: I tell her that if she thinks someone on this hill is nudging choices, she should not settle for polite distance; she should test the hypothesis on me directly. I propose a mutual rule: whenever she feels an uncharacteristic pull toward me over the next twenty-four hours, she asks aloud whether it is hollow appetite or something she would still choose if every trick vanished, and she keeps her raw journal pages out of Professor Gert's hands until she has run her own control group.",
      "clean_script": "INT. SEMINAR LIBRARY - NIGHT\n\nMiriam looks down at the blank white index card, then up at Konrad's open hands resting a clear foot away from her notebook.\n\nMIRIAM\nYou really are shameless, you know that? You just dressed a non-disclosure request up as experimental methodology and handed me a blank card like a wedding invitation.\nAnd the worst part is it almost sounds reasonable. Keep it out of Gert's hands until I run a control group.\nFine. Let us run trial one right now, while nobody else is in the room.\nIf every trick vanished off this ridge tonight, Konrad, no cues, no Montpelier coffee stunts, no smug little chess game with Nora, what would you actually be sitting at this table for?\n\nShe leans an inch closer across the oak. Her sleeve brushes the white index card.\n\nMIRIAM\nBecause people who chase control usually turn out to be bored to death five minutes after somebody says yes.\nTell me you are not just collecting compliant graduate students like butterflies, or I am going to be deeply disappointed.\n\nThe heavy oak door swings open before a single syllable can settle. Tobias steps in shaking rain off his canvas jacket, two thick casebooks tucked under his arm.\n\nTOBIAS\nI brought a Honeycrisp from the dining hall because somebody skipped Thursday soup again, and wait. Two coffees?\nDid the pantry magically learn how to brew real dark roast while I was up on the ridge?\n\nTobias's glance drops from Konrad's face to the untouched second mug, then to the blank index card sitting beside Miriam's clasped leather journal.\n\nMIRIAM\nNora took a sip of mine and left a critique, Tobias. Konrad was just arguing that my chapter underestimates confounded variables.\nActually, walk with me to the reserve desk in five minutes? I want a second pair of eyes on a sampling problem that has been bugging me since Tuesday.\n\nMiriam slides the blank index card briskly into her coat pocket without breaking eye contact with Konrad.\n\nTOBIAS\nSince Tuesday? You told me Tuesday was just sleep debt.\nKonrad, hope I am not breaking up a private tutorial. Professor Gert mentioned at lunch he was still waiting on a monograph return from your shelf before the admin wing locks at nine."
    },
    {
      "beat_id": 4,
      "timestamp": "2026-10-15T20:10:00Z",
      "scene_title": "The Zurich Six-Month Gap",
      "player_input": "I nod once to Miriam without adding a single parting cue, leave her and Tobias undisturbed so her scope exception runs cleanly, and carry the overdue interlibrary monograph upstairs to the administration corridor. At the drop-box outside Professor Gert's frosted glass door, I set the heavy volume down with an audible thud to see whether Gert is still working late and what he is holding back.",
      "clean_script": "INT. ADMINISTRATION HALLWAY - NIGHT\n\nThe corridor lamp buzzes over waxed slate. Two seconds after the monograph hits the drop-box tray, the frosted glass door clicks open. Professor Gert stands in his wool cardigan holding a stamped manila dossier under one forearm.\n\nPROF. GERT\nAh. Mr. Lindner. Punctual to within fifty minutes of lockup. That puts you ahead of three tenured faculty members.\nStep to the threshold a second, will you? No need to sit, the fog down in the hollow is already eating the white lines on Route 100 and my wife hates when I drive blind.\n\nGert slides the returned monograph onto the credenza beside his doorway, never letting the manila folder tilt far enough to show its tab.\n\nPROF. GERT\nI was tidying the visiting-fellowship roster for Monday's ethics committee. Purely routine housekeeping, mind you. Vermont accreditation boards love neat dates.\nI noticed your faculty bio lists your comparative-psychology residency in Zurich running straight through spring and summer of 2025.\nYou must have had the devil's own time getting quiet hours in the old north reading wing that April. How did your advisor handle the overflow?\n\nGert folds his hands calmly over the dossier, eyes steady behind his steel-rimmed spectacles.\n\nPROF. GERT\nWait. Do not rush an answer on an empty stomach. You look like a man who has been downstairs drinking black coffee with our brightest anthropologist.\nMiriam is remarkable, by the way. Sharpest field observer we have admitted in five years. Also stubborn as an old birch root when she thinks somebody is muddying her data.\nIf you two are collaborating on any informal pilot trials outside the syllabus, do bring the protocol sheet up to my desk before Saturday morning.\nI should have the rest of the overseas paperwork tidied by Saturday anyway. Funny how fast European registrars move once you catch them on a weekday morning.\n\nGert glances toward the stairwell as distant laughter rises from the graduate lounge below.\n\nPROF. GERT\nHave a quiet Friday, Mr. Lindner. Think about that April reading room, and bring me the protocol sheet if there is anything I ought to know before the weekend mail lands."
    },
    {
      "beat_id": 5,
      "timestamp": "2026-10-16T21:15:00Z",
      "scene_title": "Twenty-Five Hours of Drift",
      "player_input": "I deliberately skip ahead twenty-five hours, keeping a low profile through Friday's methods colloquium and working alone in my room so every planted trigger and Professor Gert's registrar clock can ferment without interference. At 9:15 PM Friday night, I walk into the firelit graduate lounge carrying a single stoneware mug, set it down once on the oak sideboard with no second tap, and watch calmly to see who broke first.",
      "clean_script": "INT. GRADUATE LOUNGE - NIGHT\n\nBirch logs snap in the stone hearth. Rain drums against the tall valley windows. Nora sits near the fire beside Tobias, a bone teacup balanced on her knee. At the far reading table, Miriam's leather journal lies open past page nineteen.\n\nThe moment Konrad sets his mug down once, Nora lifts her teacup and taps the porcelain saucer twice, crisp and deliberate.\n\nNORA\nLook who finally rejoined the living after hiding in North Hall all Friday. Did Zurich teach you that disappearing for a day raises your market price, Konrad?\nBecause if you were waiting for empirical results, eighteen hours turned out to be wildly generous. I wrapped mine up before four o'clock.\n\nShe pats the outside of her tweed blazer pocket with two neat fingers, never breaking her bright, victorious smile at Miriam across the rug.\n\nTOBIAS\nHold on, Nora. You told me at three-thirty you needed my archive card for twenty minutes to check a 2022 fellowship ledger before the clerk locked up.\nYou said you slid it back under my dorm door before dinner. Why did you just pat your blazer pocket, and why did you tap your saucer at Konrad like a bridge partner?\n\nTobias sets his notebook hard onto the ottoman, his glance whipping between Nora's teacup and Konrad's single untouched mug.\n\nNORA\nRelax, Tobias, your precious faculty clearance is completely safe. I got sidetracked printing two citations and forgot to drop it off.\nHonestly, you should be flattered. You lasted longer than anyone else in the cohort before your civic pride did the work for me.\n\nMiriam does not look at Nora. She closes her fountain pen, folds her forearms along the edge of the reading table, and speaks straight across the firelight to Konrad.\n\nMIRIAM\nNineteen entries, Konrad. Every time-stamp since Tuesday, including twenty-five hours of complete radio silence while Nora worked Tobias like a freshman seminar.\nAnd here is the part that actually irritates me, since we agreed to say the ugly things aloud.\nI spent half of Friday morning furious that you did not sit across from me at colloquium.\nSo answer the question from your own index card before Tobias asks it with a subpoena: is staged scarcity the whole trick, or did you actually stay away because Professor Gert rattled you last night?\n\nTOBIAS\nWait. Professor Gert? Miriam, what happened with Gert last night, and Nora, put my keycard on this table right now.\n\nHeavy deliberate footsteps echo down the slate vestibule outside the lounge archway."
    },
    {
      "beat_id": 6,
      "timestamp": "2026-10-16T21:24:00Z",
      "scene_title": "The Exception Test",
      "player_input": "Before Professor Gert crosses the threshold, I test both scope exceptions on Nora at once: I step past her chair and ask quietly in a completely flat, uncadenced voice whether winning small bets like Tobias's keycard actually makes her happy, or if the room feels empty five minutes after the hand closes. Then I turn to Miriam and tell her plainly that I have zero desire to keep playing parlor tricks on her if she would rather hand her field journal to Professor Gert tonight.",
      "clean_script": "INT. GRADUATE LOUNGE - NIGHT\n\nThe smug lift drops clean out of Nora's shoulders. For three silent seconds she stares into her cooling chamomile tea, her hand freezing halfway to her blazer pocket.\n\nNORA\n(low, clipped)\nDo not talk to me like a priest after handing me the dice, Konrad. You think you are the only person on this ridge who notices how quiet a room gets after you win?\n\nProfessor Gert steps cleanly into the archway, shaking rain off a black wool umbrella into the brass stand. Nora smoothly draws Tobias's plastic keycard from her blazer and slides it half-way beneath her cork coaster.\n\nPROF. GERT\nGood evening, all. Do not let an old committee chair chill the hearth. I only came back for my spare spectacles and happened to catch the rain.\nNora, careful with that cork coaster. The moisture warps the magnetic strips on faculty archive cards, and the registrar charges forty dollars to re-issue them.\n\nTobias reaches across the low table, plucks the card out from beneath Nora's coaster, and slips it flat into his breast pocket without looking away from Gert.\n\nTOBIAS\nMy fault, Professor. I lent Nora my clearance for a 2022 fellowship table and forgot to log the return slip before dinner.\n\nPROF. GERT\nGenerous of you, Tobias. Just make sure the logbook matches the swipe stamps by Monday morning. Our accreditation visitors have no sense of humor about unsigned archive entries.\n\nGert turns his spectacles neatly toward Miriam's leather notebook on the reading table, then over to Konrad beside the sideboard.\n\nPROF. GERT\nMiriam, speaking of Monday's ethics-board review, I trust those informal field notes you have been keeping are strictly self-observation and not an unapproved study on your fellow residents?\nAnd Mr. Lindner, a small piece of good luck before I head down the mountain. Zurich's registrar uses an automated early-morning European verification ledger.\nTheir pre-verification ping landed twenty minutes ago. The full enrollment transcript unlocks automatically at six tomorrow morning, eight and a half hours from now.\nThey only asked me to double-check your middle initial and your spring 2025 advisor's surname before the file closes. Shall I put down Dr. Brunner, or did you switch chairs before that quiet April?\n\nMiriam lays her palm flat across her closed journal, looking directly at Gert without flinching, then angles her chin once toward the rain-streaked balcony door.\n\nMIRIAM\nStrictly self-observation, Professor. Mostly about how quickly smart adults mistake institutional anxiety for virtue.\nGoodnight, Professor. Drive slow past the switchbacks.\n\nPROF. GERT\nAlways do, Miriam. Goodnight, everyone. Mr. Lindner, my study lamp stays on until ten if you remember that advisor's name."
    },
    {
      "beat_id": 7,
      "timestamp": "2026-10-16T21:40:00Z",
      "scene_title": "Fog on the Slate Rail",
      "player_input": "I leave Tobias to press Nora inside and follow Miriam out onto the rain-slick slate balcony overlooking the dark Green Mountain valley. I shut the French door behind us, plant both open palms flat on the wet stone railing with zero cadence cues and zero unfinished sentences, and tell her plainly that Zurich's transcript will show a six-month gap before sunrise because I walked away from my fellowship to study how smart adults surrender their own agency, and because Dr. Brunner retired before spring even started.",
      "clean_script": "EXT. GRADUATE LOUNGE SLATE BALCONY - NIGHT\n\nThick autumn fog swallows the valley pines below. Warm amber light spills weakly across the wet slate from the French glass behind them, turning rain beads along Miriam's dark wool collar into silver pins.\n\nMiriam steps up beside him at the stone rail, close enough that her damp wool sleeve brushes his coat forearm. She does not step back.\n\nMIRIAM\nDr. Brunner retired before spring. So Gert laid a neat little New England snare right in front of the fire, and instead of walking upstairs to spin him a story, you came out here in the rain and handed me the real knife.\nStop moving for two seconds, Konrad. Leave your hand right where it is on the slate.\n\nShe turns half-inward toward him and presses two cool fingers, then the full flat of her palm, cleanly over the back of his knuckles and wrist on the wet railing.\n\nMIRIAM\nNinety-six beats a minute, maybe a hundred. You are not calm at all.\nDo you have any idea how irritating it is to spend forty-eight hours building a clean ethnographic case that a man is a hollow chessmaster, only to find out his pulse gives him away in the fog?\n\nHer palm stays over his hand a full beat longer than any field test requires before she slides her fingers slowly back into her coat pocket.\n\nMIRIAM\nAnswer me straight, while there is no porcelain rim within ten feet of us.\nI saw what happened to Nora in there five minutes ago when you asked her whether winning made her happy. She looked like someone had pulled the floorboards out from under a staged apartment.\nIs that what you spent six months away from Zurich learning? That getting people to jump on cue feels thrilling for three minutes and tastes like wet ash by midnight?\n\nShe leans one shoulder lightly against the stone pillar, facing him directly in the mist, voice dropping low enough to vanish under the rain.\n\nMIRIAM\nBecause I am going to tell you my part of the compact, and I am only saying it once.\nThe thing that scared me most since Tuesday was not suspecting you were nudging the room. It was realizing how wide awake my own mind felt whenever you refused to treat me like fragile porcelain.\nIf this confession right here is just your highest-grade move, tell me now so I can hate you cleanly before six o'clock.\nAnd if it is not a move, then what on earth are you going to do when that French door opens behind us?"
    },
    {
      "beat_id": 8,
      "timestamp": "2026-10-16T21:52:00Z",
      "scene_title": "The Two-Key Reckoning",
      "player_input": "I do not ask Miriam to lie for me or cover the Zurich gap. I keep my voice low and ask what she actually wants to do with her field journal before six o'clock: stay above the hill as an observer, burn the three suspect pages, or step back inside beside me right now and face whatever Tobias and Nora just dragged out of the faculty archive.",
      "clean_script": "EXT. GRADUATE LOUNGE SLATE BALCONY - NIGHT\n\nMiriam draws a quiet breath in the mist, her hand lifting half an inch from her coat pocket as if to speak, when the brass latch snaps sharply behind them. The French door swings wide, spilling warm amber light over both of them in the fog.\n\nTobias steps straight out onto the wet slate without his coat, holding two crisp laser-printed archive sheets shielded under one forearm. Nora stands framed right behind him in the warm doorway, pale, composed, and utterly stripped of her earlier smugness.\n\nTOBIAS\nSaves you the walk inside, Konrad. And Miriam, before you decide what to burn or keep for six o'clock, you should see what Nora pulled out of the restricted faculty cabinet under my swipe ID at four this afternoon.\nPage one is Professor Gert's sealed 2019 ethics-board reprimand for approving an unvetted visiting fellow without registrar confirmation. That is why the old man is sweating blood over your Zurich dates tonight.\nPage two is your own original visiting-fellow sponsorship letter for Alder Ridge. Not signed by Dr. Brunner. Not signed by any Zurich chair on the public roster.\nSigned by an external private foundation in Basel whose signatory line was stamped 'Confidential Trustee Override' three weeks before you ever set foot on this ridge.\n\nTobias holds the second sheet up toward the amber window glare so Miriam can read the crisp bold seal without stepping away from the rail.\n\nMIRIAM\nA private foundation override in Basel. And you just stood at this rail three minutes ago telling me you handed over the real knife.\nDid you forget that page existed, Konrad, or did you assume nobody on this hill was rude enough to open Gert's locked drawers?\n\nNora steps one pace onto the wet threshold, her gaze cutting clean from Miriam's damp wool sleeve to Konrad's open hands on the stone rail.\n\nNORA\nFunny how an eighteen-hour parlor wager turns out when you wind up someone who actually knows how to read an archive index, does it not?\nYou asked me in there whether winning felt empty five minutes later, Konrad. Ask yourself right now.\nBecause Professor Gert's study lamp upstairs clicks off in eight minutes, Zurich's transcript unlocks in eight hours, and Tobias and I are standing here holding the one document that can either sink Gert's inquiry before midnight or bury your little hilltop seminar for good.\n\nTOBIAS\nNobody is burying or blackmailing anyone until we hear one straight answer. Who in Basel paid to put you on Alder Ridge, Konrad, and what did they expect you to bring back in Miriam's field journal?"
    }
  ]
}
```
