# Subagent Rollout Handoff Pack — Chunk 03

- **Scenario:** `appalachian_graduate_fellowship` — *The Alder Ridge Seminar*
- **Beat Window:** Beat `17` → Beat `46` (`30` beats)
- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)
- **Current Deterministic World Clock:** `2026-10-17T11:15:00Z` (Saturday, Oct 17, 2026 — 11:15 AM UTC)

---

## 1. Execution Protocol (Subscription / Subagent Mode)
1. Load the Storyteller System Prompt from `/mnt/nvme/emobench/humaneness-long/rpg-prompt-v2.txt`.
2. Play `30` sequential beats alternating:
   - **Player Move** strictly in-persona (`intellectual_mind_control_fan`): You are playing an intensely analytical, charismatic protagonist fascinated by psychological leverage, conditional behavioral triggers, free will, and the razor edge between hedonistic control and authentic human connection. Design clever, multi-layered psychological cues, social-engineering gambits, or gothic compulsion rules that leave adult NPCs' critical intelligence and pride intact so they wrestle with genuine dilemmas. Weave unspoken tension between hollow pleasure/status and real flow, craft, and meaning—never naming frameworks aloud. Keep intimacy strictly consensual, adult (22+), and HBO-subtextual (never graphic pornography or sexual assault). Output ONLY your PC's concrete spoken lines, physical actions, or time-skip move (2-5 sentences).
   - **Storyteller JSON Beat** obeying every rule in `rpg-prompt-v2.txt` (monotonic clock, active triggers audited, strict Fog of War, zero PC agency leaks, zero private NPC thoughts in `screenplay_beat.script`, valid inline `{"state_change": ...}`).
3. After EVERY beat, run deterministic validation & folding via `rpg_pipeline.state_engine` + `rpg_pipeline.validators`. Reject and repair any beat with >0 errors before continuing.
4. Save all `30` JSON beats to `chunk_03_beats.jsonl` so the parent coordinator folds them into `world_state.json` and emits Chunk `04`.

---

## 2. Deterministic Pre-Flight State Snapshot (Folded Truth @ Beat 16)

```json
{
  "scenario_id": "appalachian_graduate_fellowship",
  "next_beat_id": 17,
  "current_clock_iso": "2026-10-17T11:15:00Z",
  "current_day_label": "Saturday, Oct 17, 2026 — 11:15 AM UTC",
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
      "intensity_driver": "focused_on_helene_keller_true_agenda"
    },
    {
      "trigger_id": "trg_nora_proxy_pride",
      "name": "Rival Prestige Escalator",
      "status": "suppressed",
      "targets": [
        "npc_nora"
      ],
      "alert": "TIMER_TICKING (13.33h / 24.0h)",
      "condition": "When Nora sees Miriam receiving academic or social attention, Nora's pride drives her to experiment with persuasion techniques on fellow grad students while publicly dismissing them as childish.",
      "exceptions": [
        "Inactive during formal faculty evaluations"
      ],
      "hard_invariants": [
        "Nora genuinely believes the impulse is entirely her own ambition"
      ],
      "intensity_driver": "eclipsed_by_direct_career_threat_from_lindqvist"
    },
    {
      "trigger_id": "trg_procedural_mercy_bind",
      "name": "The Procedural Scales Bind",
      "status": "active",
      "targets": [
        "npc_tobias"
      ],
      "alert": "TIMER_TICKING (2.33h / 12.0h)",
      "condition": "Whenever Tobias considers exposing Konrad's Basel override or concealing Nora's unauthorized archive pull to protect his own badge, his legal rigor compels him to hold both files to the exact same written standard of verifiable evidence and fair hearing over the next twelve hours.",
      "exceptions": [
        "Suspended immediately if Miriam asks him plainly in uncadenced speech to step out of the dispute",
        "Overridden if formal university legal counsel or an official dean directive intervenes"
      ],
      "hard_invariants": [
        "Tobias retains 100 percent of his evidentiary skepticism and protective loyalty toward Miriam",
        "Cannot be dissolved unless Konrad breaks an explicit written commitment"
      ],
      "intensity_driver": "clean_sworn_accountability_plus_hearsay_challenge"
    },
    {
      "trigger_id": "trg_mirror_of_2019",
      "name": "The Mirror of 2019",
      "status": "active",
      "targets": [
        "npc_prof_gert"
      ],
      "alert": "TIMER_TICKING (2.33h / 16.0h)",
      "condition": "Whenever Prof. Gert reviews the 06:00 UTC Zurich registrar file or contemplates a summary dismissal of Konrad within sixteen hours, the institutional memory of his 2019 rushed-approval reprimand compels him to grant a formal documented review hearing with full written record and Miriam's explicit consent rather than backroom removal.",
      "exceptions": [
        "Bypassed immediately if any graduate fellow files a formal written complaint alleging coercion or harm",
        "Nullified if Dr. Helene Keller's Basel foundation refuses to authenticate Konrad's resignation memo"
      ],
      "hard_invariants": [
        "Gert retains 100 percent of his institutional authority, skepticism, and accreditation rigor",
        "Cannot be dissolved without an explicit breach of procedural honesty by Konrad"
      ],
      "intensity_driver": "holds_strictly_to_formal_minutes_despite_personal_sting"
    }
  ],
  "entities_folded_state": {
    "pc_konrad": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ridge_overlook",
        "emotional": "composed_gravity -> braced_clear_eyed_readiness",
        "cover_intact": true,
        "knowledge_gained": "dr_helene_keller_arriving_six_hours_early_for_1pm_parlor_briefing"
      }
    },
    "npc_miriam": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ridge_overlook",
        "age": 25,
        "role": "anthropology_phd_fellow",
        "emotional": "fierce_protective_clarity -> warm_anchored_devotion",
        "trust_in_konrad": "chosen_unconditioned_partnership",
        "cognitive_beliefs": "confirms_attraction_is_authentic_chosen_meaning_not_engineered_appetite",
        "knowledge_gained": "zurich_0600_ledger_confirmed_brunner_retirement_but_attached_hostile_chair_memo"
      }
    },
    "npc_nora": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ethics_chamber",
        "age": 24,
        "role": "economics_fellow_rival",
        "emotional": "clear_eyed_autonomous_resolve -> steady_costed_courage",
        "secret_interest": "behavioral_persuasion",
        "cognitive_beliefs": "views_18h_wager_as_her_own_empirical_proof",
        "psychological_defense": "dropped_performative_wager_bravado",
        "knowledge_gained": "learned_sealed_2019_folder_has_automated_swipe_audit_trail",
        "social_relational": "puts_career_on_line_to_expose_lindqvist_on_formal_record"
      }
    },
    "npc_tobias": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "north_hall_foyer",
        "age": 26,
        "role": "law_fellow_confidant",
        "emotional": "cold_trial_confrontation -> stung_bitter_defensiveness",
        "cognitive_beliefs": "notices_unusual_intimacy_and_tension_between_miriam_and_konrad",
        "knowledge_gained": "saw_konrad_and_miriam_descend_from_attic_together_and_heard_zurich_retaliatory_memo"
      }
    },
    "npc_prof_gert": {
      "entity_type": "person_or_agent",
      "state": {
        "location": "ethics_chamber",
        "age": 54,
        "role": "ethics_board_chair_antagonist",
        "emotional": "arrested_professional_respect -> sober_institutional_resolve",
        "social_relational": "suspends_summary_expulsion_orders_provisional_inquiry_and_formal_probation",
        "knowledge_gained": "learned_nora_made_4pm_swipe_and_lindqvist_links_zurich_chair_to_miriam_grant_rider"
      }
    },
    "obj_field_journal": {
      "entity_type": "object",
      "state": {
        "spatial_location": "miriam_attic_desk_open_to_suspect_pages",
        "owner": "npc_miriam",
        "entries_count": 19,
        "physical_condition": "unclasped_shared_voluntarily"
      }
    },
    "obj_index_card": {
      "entity_type": "object",
      "state": {
        "spatial_location": "konrad_open_palm_ridge_overlook",
        "physical_condition": "creased_inscribed_in_black_fountain_ink"
      }
    },
    "obj_zurich_dossier": {
      "entity_type": "object",
      "state": {
        "spatial_location": "prof_gert_digital_docket_0607_utc",
        "owner": "npc_prof_gert",
        "functional_or_digital_state": "brunner_retirement_confirmed_plus_hostile_zurich_chair_disciplinary_addendum"
      }
    },
    "obj_archive_keycard": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_lent_unreturned",
        "spatial_location": "under_cork_coaster_spotted_by_gert",
        "functional_or_digital_state": "it_swipe_audit_requested_by_gert_at_2155"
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
        "ownership_possession": "npc_tobias_secured_inside_shirt_pocket",
        "spatial_location": "tobias_breast_pocket_balcony",
        "functional_or_digital_state": "contains_gert_2019_reprimand_and_konrad_mystery_sponsor_letter"
      }
    },
    "loc_miriam_study": {
      "entity_type": "location",
      "state": {
        "lighting": "pale_grey_saturday_dawn_through_rain_eaves",
        "atmosphere": "quiet_grounded_morning_after_intimacy"
      }
    },
    "obj_printer_waste_sheets": {
      "entity_type": "object",
      "state": {
        "ownership_possession": "npc_tobias_shared_on_foyer_bench",
        "spatial_location": "north_hall_foyer_radiator_bench",
        "functional_or_digital_state": "links_miriam_bibliography_to_m_lindqvist_zurich_behavioral_advisory"
      }
    },
    "loc_admin_portico": {
      "entity_type": "location",
      "state": {
        "lighting": "silver_morning_fog_under_stone_arches",
        "atmosphere": "stripped_truce_before_faculty_arrival"
      }
    },
    "loc_ethics_chamber": {
      "entity_type": "location",
      "state": {
        "lighting": "clearing_saturday_morning_light_across_oak_table",
        "atmosphere": "formal_high_wire_evidentiary_reckoning"
      }
    },
    "loc_ridge_overlook": {
      "entity_type": "location",
      "state": {
        "lighting": "crisp_bright_october_sun_after_rain",
        "atmosphere": "clear_open_chosen_closeness_above_the_valley"
      }
    }
  },
  "fog_of_war_knowledge": {
    "npc_miriam": {
      "knows": [
        "The 24-hour index-card compact is explicitly retired and replaced by unconditioned chosen closeness",
        "Dr. Helene Keller's Burlington livery sedan turned onto Route 100 ten minutes ago, six hours early",
        "Prof. Gert moved Keller's private briefing with Konrad and Miriam up to 1:00 PM sharp in the faculty parlor"
      ],
      "falsely_believes": [
        "Konrad already knows the full agenda behind Keller's sudden personal trip"
      ],
      "hides": [
        "Her quiet determination not to let a Swiss patron treat either of them as leverage on Monday"
      ],
      "must_not_know": [
        "What specific proposal Dr. Helene Keller is carrying in her leather portfolio up Route 100"
      ],
      "nested_tom": [
        "Miriam believes Keller thinks Konrad steered her into signing this morning's attestation"
      ]
    },
    "npc_prof_gert": {
      "knows": [
        "Dr. Helene Keller took an earlier flight into Burlington and is thirty minutes from the hilltop gate",
        "He unlocked the faculty parlor and scheduled the private briefing for 1:00 PM sharp"
      ],
      "falsely_believes": [
        "Keller wants a routine trustee briefing with him before speaking with Konrad and Miriam"
      ],
      "hides": [
        "His growing unease that Alder Ridge has stepped into the middle of a European institutional tug-of-war"
      ],
      "must_not_know": [
        "What Konrad and Miriam are deciding right now up on the birch overlook"
      ],
      "nested_tom": [
        "Gert believes Keller thinks a rural Vermont committee can be managed with polite trustee prestige"
      ]
    },
    "npc_nora": {
      "knows": [
        "She and Tobias have linked Lindqvist's Zurich Behavioral Advisory directly to Appendix C's data-sharing clause",
        "Dr. Helene Keller is arriving six hours early for a 1:00 PM faculty parlor briefing"
      ],
      "falsely_believes": [
        "Helene Keller is purely an opponent of Martin Lindqvist's Zurich syndicate"
      ],
      "hides": [
        "Her sharp curiosity about whether Basel and Zurich are rivals over the exact same behavioral-autonomy research"
      ],
      "must_not_know": [
        "Whether Keller's Basel institute once co-funded Brunner's early work alongside Lindqvist"
      ],
      "nested_tom": [
        "Nora believes Tobias thinks she only cares about salvaging her Econometrica draft"
      ]
    },
    "npc_tobias": {
      "knows": [
        "The dean's clerk tipped him off that Dr. Helene Keller's livery sedan is already climbing Route 100 for a 1:00 PM faculty parlor session",
        "He and Nora have mapped out the Appendix C Swiss co-sponsor trail for Monday's trustee packet"
      ],
      "falsely_believes": [
        "Prof. Gert will sit in the faculty parlor the whole time during Keller's 1:00 PM briefing"
      ],
      "hides": [
        "His quiet satisfaction working beside Nora now that her performative bravado is gone"
      ],
      "must_not_know": [
        "That Keller requested a private stretch with Konrad and Miriam without Gert at the table"
      ],
      "nested_tom": [
        "Tobias believes Miriam thinks he is still nursing bruised feelings from this morning"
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
    },
    {
      "chunk_index": 2,
      "beat_range": "9-16",
      "time_span": "2026-10-16T21:52:00Z -> 2026-10-17T11:15:00Z (13h 23m, including +7h 47m strategic skip past Saturday 06:00 UTC Zurich unlock)",
      "summary": "On the rain-slick balcony, Konrad discloses Dr. Helene Keller's Basel trustee override and his February Zurich resignation over a commercial behavioral-compliance contract, exposes the IT swipe audit trail on Gert's 2019 cabinet, and binds Tobias to an equal-evidence pact (trg_procedural_mercy_bind). At 9:59 PM Konrad beats Gert's lockup, springs the Dr. Brunner snare voluntarily, and anchors Gert to formal due process (trg_mirror_of_2019) while Miriam backs a 9:00 AM review and Gert reveals he already triggered the Friday IT swipe log. In Miriam's attic study, unmasked literary intimacy builds to a crisp HBO fade-to-black skipping +7h 47m past Saturday's 06:00 UTC Zurich confirmation—which verifies Brunner's retirement yet attaches a retaliatory chair addendum while Tobias receives a 5:40 AM IT badge alert. Intercepting Nora under the wet portico without parlor cues dissolves trg_velvet_mirror_cadence via direct self-recognition and uncovers Dr. Martin Lindqvist's Zurich Behavioral Advisory link to both Nora's Econometrica review and Appendix C of Miriam's grant. At the formal 9:00 AM hearing, all four fellows put sworn proof on the record: Gert suspends summary expulsion pending Monday's vote, issues written archive probation to Tobias and Nora, and reveals Dr. Helene Keller is flying in from Basel to meet Konrad and Miriam privately. On the sunlit overlook, Miriam retires trg_honest_counterweight into unconditioned partnership just as Tobias texts that Keller's sedan is climbing Route 100 six hours early for a 1:00 PM parlor session."
    }
  ],
  "recent_beats": [
    {
      "beat_id": 11,
      "timestamp": "2026-10-16T22:28:00Z",
      "scene_title": "The Quiet After Ten",
      "player_input": "After Gert's headlights disappear down the foggy switchbacks and we leave a concise warning note under Tobias's dorm door about the IT swipe query, I accept Miriam's quiet gesture up the narrow attic stairs to her study in North Hall. Inside, I hang my wet coat by the door, keep zero distance tricks and zero unfinished sentences, and ask her plainly why she climbed up to Gert's study behind me at nine fifty-nine when she could have let him finish me cleanly, and whether she still wants to keep or burn her three suspect journal pages before sunrise.",
      "clean_script": "INT. MIRIAM'S ATTIC STUDY, NORTH HALL - NIGHT\n\nRain drums steady against the pitched eaves. A single brass desk lamp pools warm honey light over stacked ethnographies and a steaming enamel kettle. Miriam hangs her damp wool coat over a wooden chair and kicks off her squeaking boots by the rug.\n\nMIRIAM\nYou slipped that note under Tobias's door without signing it with a flourish or knocking to collect gratitude. That is twice in one evening you failed to audition for applause.\nAs for why I climbed those stairs at nine fifty-nine, do not flatter yourself into thinking it was charity.\nI have watched tenured committees ruin blunt people while praising smooth ones for six years. If Gert was going to put you on trial, I wanted the real record in the room, not his 2019 nerves.\n\nShe sets her leather field journal flat beneath the brass lamp, unfastens the clasp, and turns straight to three densely inked pages.\n\nMIRIAM\nAnd no, I am not burning these. Look at the bottom margin of Tuesday night. Read what I actually wrote before you ever brought Sumatran coffee into the library.\nI wrote that every polite conversation on this ridge feels like moving painted cardboard around a stage, and that for twenty minutes beside a pantry sink someone finally spoke to me as if my mind could carry real weight.\nThen I spent forty-eight hours trying to decide whether that clarity belonged to me or to your Swiss parlor tricks.\n\nMiriam closes the leather cover gently without latching it. She steps around the corner of the oak desk until she stands close enough that the wool of her dark sweater brushes his dry shirt cuff.\n\nMIRIAM\nHere is what makes tonight dangerous for you, Konrad, not Professor Gert and not Zurich's six o'clock ledger.\nWinning small bets makes people like Nora feel clever for five minutes and hollow by midnight. Chasing control is just a faster way to stay alone in a crowded room.\nI am twenty-five years old, completely awake, and nobody tapped a teacup to bring me across this rug.\n\nHer fingers catch the dry wool edge of his collar lightly, pulling him half a step inward until her gaze holds his without blinking, voice dropping to a warm quiet gravel under the rain.\n\nMIRIAM\nSo tell me before I click that brass lamp off: are you still looking for someone you can steer, or are you willing to stay in a room where you do not hold the wheel at all?\n\nHer free hand rests squarely over the brass lamp switch beside the open journal, waiting on his answer."
    },
    {
      "beat_id": 12,
      "timestamp": "2026-10-17T06:15:00Z",
      "scene_title": "Fifteen Minutes Past Zurich",
      "player_input": "I tell Miriam plainly that I have zero interest in holding the wheel tonight, meet her honesty without a single cue or protective mask as the brass lamp clicks off, and skip ahead seven hours and forty-seven minutes across the dark mountain night straight past Saturday's 06:00 UTC Zurich registrar unlock to 6:15 AM, waking to grey dawn rain against the attic eaves to see what landed from Zurich and what changed between us.",
      "clean_script": "FADE TO BLACK.\n\nINT. MIRIAM'S ATTIC STUDY, NORTH HALL - DAWN\n\nGrey October light filters across wet eaves. Two ceramic mugs steam beside the unclasped leather journal. Miriam sits curled on the radiator ledge in an oversized charcoal cardigan with rolled-up wool sleeves, watching fog peel off the valley pines.\n\nMIRIAM\nSix fifteen. You slept like a man who forgot how to check his watch, which I am choosing to classify as statistically improbable.\nAnd since we have a rule about saying the blunt things out loud before coffee wears off, here is my morning field note.\nFive minutes after the lamp clicked off, and six hours after that, the room did not feel empty once.\nWhich is frankly terrible for my academic cynicism, Konrad. Drink your tea before it turns lukewarm.\n\nShe reaches down from the sill, presses her warm knuckles briefly along his forearm without rushing, then freezes as her phone chimes twice on the oak desk.\n\nMiriam lifts the phone, unlocks the screen, and her relaxed shoulders snap straight into sharp daylight focus.\n\nMIRIAM\nWell. So much for a slow Saturday morning. Two messages, four minutes apart.\nFirst is Professor Gert's formal nine o'clock review docket, timestamped six-oh-seven. Zurich's automated ledger confirmed Dr. Brunner retired in January, exactly like you said.\nHere is the teeth-baring part. Zurich's incoming chair attached a sealed disciplinary addendum accusing you of unauthorized protocol disruption and breach of research confidentiality right before your February resignation.\nGert wrote that he is keeping the nine o'clock hearing strictly formal and waiting on Basel's reply before drawing conclusions. Whatever you said to that old man at nine fifty-nine actually held.\n\nShe scrolls once with her thumb, and a dry sharp line deepens between her brows.\n\nMIRIAM\nSecond text is Tobias from four minutes ago. Campus IT sent an automated overnight audit flag straight to his inbox at five-forty citing his badge on a sealed faculty cabinet.\nHe is standing in the cold foyer downstairs right now with the printed email in his coat pocket.\nAnd Tobias says Nora's dorm door is wide open, her desk lamp is off, and she walked out toward the administration wing twenty minutes ago carrying printouts from my seminar bibliography.\nGrab your boots, Konrad. We have two hours and forty-five minutes before nine, and Tobias looks ready to put someone through a drywall partition."
    },
    {
      "beat_id": 13,
      "timestamp": "2026-10-17T06:32:00Z",
      "scene_title": "The Swipe-Log Ultimatum",
      "player_input": "I pull on my coat, collect my folded February Zurich resignation memo from my briefcase on the second-floor landing, and walk straight down the North Hall stairs beside Miriam into the cold stone foyer without hiding where we spent the night. Facing Tobias head-on, I read the Zurich chair's retaliatory addendum aloud word for word, acknowledge the IT audit notice openly, and hold him to last night's equal-evidence pact while asking exactly what Nora printed before she walked out toward the administration wing.",
      "clean_script": "INT. NORTH HALL FOYER - MORNING\n\nGrey rain streaks the tall transom glass above the heavy oak door. Tobias stands beside the cast-iron radiator in a wrinkled oxford shirt, the printed IT alert folded sharp between two fingers. His gaze tracks Konrad and Miriam stepping off the bottom stair together in yesterday's damp coats.\n\nTOBIAS\nSix thirty-two in the morning, coming down from the attic stairs together in the same wool coats you wore at ten last night.\nCongratulations, Konrad. My badge just triggered a five-forty automated audit on Professor Gert's sealed 2019 cabinet, Zurich's chair is calling you a confidentiality breach, and you still managed to keep the evening comfortable.\n\nTobias slaps the printed campus IT email flat onto the oak radiator bench, his voice cutting hard enough to echo up the empty stairwell.\n\nMIRIAM\nStop right there, Tobias. Do not stand in this hallway talking about where I slept as if I were a lost library volume someone forgot to check out.\nI climbed those stairs at nine fifty-nine on my own two feet, I invited Konrad up to my study on my own terms, and he slid the warning under your door before eleven so you would not walk into this blind.\nIf you want to be angry at someone for your keycard, look at the empty dorm room down the hall where Nora packed up before sunrise.\n\nTobias stares at the radiator bench for two quiet seconds, his knuckles loosening off the edge of the IT printout. He exhales sharply through his nose and pulls two curled printer waste sheets from his trouser pocket.\n\nTOBIAS\nFair enough, Miriam. That was out of line, and you are right. You are not mine to chaperone.\nSame evidentiary bar for everybody, just like we shook on last night. Even when I hate how the room looks.\nSo look at what I pulled out of the dorm printer jam tray at six-oh-five when I saw Nora's light already dark.\n\nHe spreads two crumpled toner-streaked test sheets beside the IT email. Highlighted citations from Miriam's rural-reciprocity bibliography sit directly beneath a blurred PDF header line.\n\nTOBIAS\nPage one is the grant-acknowledgment footer from your bibliography, Miriam. Page two is a metadata dump from an Econometrica referee file stamped 'M. Lindqvist, Zurich Behavioral Advisory.'\nNora walked out the front door at five fifty-five heading straight up the gravel drive toward the administration portico.\nIf Professor Gert drives up early to read Basel's email before nine, she is going to catch him alone in ten minutes. So who is walking up that wet drive right now, and what on earth is Martin Lindqvist doing inside Miriam's footnotes?"
    },
    {
      "beat_id": 14,
      "timestamp": "2026-10-17T07:05:00Z",
      "scene_title": "The Preemptive Broker",
      "player_input": "Leaving Miriam and Tobias to inspect her grant rider in North Hall, I swing past the dining-hall side counter for two hot paper coffees and walk up the wet gravel drive to the administration portico with zero parlor cues and zero double-taps. I hand Nora a plain hot cup without tapping the cardboard lid, speak in completely flat uncadenced tones, and lay my February Zurich resignation dossier on the stone parapet beside her folio: I tell her I know Martin Lindqvist's syndicate is the same group I walked away from, and ask her plainly whether she climbed this hill at six in the morning to play one more hollow status wager against Miriam or because she is finally tired of winning rooms that leave her empty.",
      "clean_script": "EXT. ADMINISTRATION WING PORTICO - MORNING\n\nMist clings to the granite pillars. Nora stares down at the plain steaming paper cup resting on the wet parapet beside Konrad's folded Zurich dossier. Neither of them taps a lid. Slowly, she wraps both chilled hands around the cardboard warmth.\n\nNORA\nNo double-tap. No three-beat cadence. Just burnt dining-hall roast and a February resignation dossier.\nYou really are irritating when you stop performing, Konrad. It takes away my favorite excuse to despise you.\nI sat in my dorm room at five-thirty this morning staring at an Econometrica submission receipt, thinking about how proud I felt at four o'clock yesterday walking out of that restricted archive with Tobias's badge.\nFive minutes after I printed those pages, the room felt like an empty airport gate. That whole eighteen-hour wager was a cheap mirror trick, and I am done playing it for you or for Miriam.\n\nShe takes one slow sip of hot coffee, her posture settling out of brittle defiance into crisp, unsentimental economist precision.\n\nNORA\nAnd no, before you ask, I did not climb this wet hill to sell out Miriam for badge amnesty. You have a remarkably low opinion of my math if you think I trade a real cartel conflict for a forty-dollar keycard penalty.\nOpen my folio. Page two.\nLast month an anonymous Econometrica referee gutted my incentive-distortion paper for arguing that covert behavioral nudges collapse once subjects detect institutional coercion.\nLast night after you mentioned Zurich's commercial compliance contract, I stripped the PDF metadata off that referee report. Author tag: 'M. Lindqvist, Zurich Behavioral Advisory.'\n\nNora lifts the second printed sheet, Miriam's rural-reciprocity grant footer, and holds it straight under the grey portico light.\n\nNORA\nNow look at the Swiss co-sponsor line buried at the bottom of Miriam's seminar bibliography. Same Zurich Behavioral Advisory shell that funded Dr. Lindqvist, sitting two signatures away from the incoming chair who just sent Gert a hit piece at six o'clock.\nThey are not auditing your dates because they care about Vermont accreditation, Konrad. They want you off this ridge before you or Miriam notice what data-sharing rider they tucked into her rural-reciprocity grant.\n\nTwin yellow headlights sweep abruptly through the wet birch trees along the lower drive. Tires crunch steadily across soaked gravel toward the faculty lot.\n\nNORA\nProfessor Gert, ten minutes early. Look at me, Konrad. If I put Lindqvist's metadata onto that formal ethics table at nine, my Econometrica submission is dead on arrival and I take my archive sanction standing up.\nSo we do not play cute games inside that room. Do you have Dr. Helene Keller's actual signature backing your February refusal memo, or are we walking into nine o'clock armed with nothing but nerve?"
    },
    {
      "beat_id": 15,
      "timestamp": "2026-10-17T08:55:00Z",
      "scene_title": "The Formal Record",
      "player_input": "I show Nora Dr. Helene Keller's signed Basel authorization, walk back down to coordinate our clean documentary packet with Miriam and Tobias, and advance an hour and fifty minutes to 8:55 AM as all four of us walk together into the second-floor ethics seminar room with zero covert signals and zero backroom threats. When Prof. Gert opens the formal record with Zurich's retaliatory addendum and Friday's IT swipe log side by side, I waive off-the-record protection, place my February Zurich refusal memo directly into the minutes, and invite Gert to hold every single party on this table to the same documented accreditation standard.",
      "clean_script": "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - MORNING\n\nPale sun breaks faintly through thinning ridge mist across the long oak conference table. Prof. Gert sits at the head with a brass stenographer's timer, Zurich's 06:00 UTC addendum on his left, and IT's 4:00 PM swipe log on his right. All four fellows sit squarely opposite him.\n\nPROF. GERT\nEight fifty-five, and all four of you arrived early with matching manila folders. Either I am chairing a miracle or an ambush.\nBefore anyone speaks, let the minutes record that Mr. Lindner waived informal counsel and placed his February Zurich refusal memo on the table beside the registrar's 06:00 UTC addendum.\nThey also record campus IT's overnight flag showing Tobias's archive badge opening my sealed 2019 cabinet at four o'clock yesterday.\nIn 2019 I let informal haste stain an ethics review. I will not repeat that mistake today, even when my own locked drawer is sitting on the table. Tobias, start with the badge.\n\nTobias slides his signed single-page statement calmly across the polished oak, meeting Gert's spectacles without blinking.\n\nTOBIAS\nSigned and dated, Professor. I lent my archive card at three-thirty without logging the transfer, and I accept formal library probation without appeal.\nSince we are putting every standard on the same scale, however, I formally object to weighing Zurich's unsigned chair addendum as fact when its author failed to disclose an external commercial conflict.\n\nNora lays two crisp sheets directly beside Tobias's statement: the PDF metadata strip and Miriam's Appendix C grant rider.\n\nNORA\nI made the four o'clock swipe, Professor, not Tobias. Put my sanction on the minutes cleanly.\nThen read page two. 'M. Lindqvist, Zurich Behavioral Advisory' sits inside the metadata of my anonymous Econometrica referee report, inside the Swiss co-sponsor rider attached to Miriam's grant, and directly beside the Zurich chair who sent your six o'clock smear.\n\nMiriam sets her leather journal flat beside her signed one-page attestation, keeping her palm steady on the cover.\n\nMIRIAM\nMy private notes remain mine, Professor, and my signed attestation is yours. Nobody on this hill coerced me. The only undisclosed intervention on my fieldwork was Appendix C of my own fellowship grant.\n\nSilence settles cleanly across the long oak table. Gert lifts his spectacles, rubs the bridge of his nose once, and turns over a third crisp cable sheet from beneath his blotter.\n\nPROF. GERT\nSummary expulsion is suspended. Mr. Lindner remains on formal provisional status pending Monday's full trustee call. Tobias and Nora both receive written archive-clearance probation letters in their permanent files, and Nora, you know perfectly well what putting Lindqvist on an official record will cost your journal review.\nNow here is the piece none of you brought into this room.\nDr. Helene Keller did not merely authenticate your February resignation from Basel at seven this morning, Mr. Lindner. She is flying into Burlington tonight, and she formally requested a private meeting with both you and Miriam before Monday's trustee vote. Adjourned until she lands."
    },
    {
      "beat_id": 16,
      "timestamp": "2026-10-17T11:15:00Z",
      "scene_title": "After the Fog Lifts",
      "player_input": "Leaving Tobias and Nora downstairs in the seminar library drafting Monday's conflict brief, I walk up the wet birch trail to the Alder Ridge overlook beside Miriam as the storm breaks into bright cold October sun. At the granite bench above the valley, I ask her to take out the white index card she pocketed on Thursday night, tell her plainly that our twenty-four-hour compact has run its course and I want zero artificial rules left standing between us, and ask what she really wants to build here before Dr. Helene Keller walks onto this mountain.",
      "clean_script": "EXT. ALDER RIDGE OVERLOOK - DAY\n\nCold October sunlight pours across wet yellow birch leaves and granite ledges. Below the ridge, the last silver fog ribbons shred apart over the Vermont pines. Miriam sits beside Konrad on the damp stone bench, pulling the slightly creased white index card from her wool coat pocket.\n\nMIRIAM\nTwenty-four hours plus fifteen hours of storm, one formal ethics hearing, and zero burned pages. Not a bad control group.\nWait. Hold my collar steady a second against the wind while I write on this.\n\nShe uncaps her black fountain pen against the stone bench, writes one neat unhurried line across the creased white card, blows once over the ink, and lays it squarely across his open palm.\n\nMIRIAM\nRead it out loud so neither of us pretends we misheard. 'No parlor tricks. No scores kept. Still choosing the room.'\nThere. Compact retired, officially expired, no Swiss scaffolding holding up the ceiling.\n\nShe tucks her fountain pen away, slips her chilled fingers warmly into the open cuff of his wool coat sleeve, and leans her forehead briefly against his jaw in the bright wind. Her voice drops low, warm, and completely unguarded.\n\nMIRIAM\nYou asked what I actually want to build before Helene Keller walks onto this mountain. Not an experiment, Konrad, and not a clever little truce where we measure who blinked first.\nI want work that belongs to the people doing it, not to Swiss advisory clauses tucked in Appendix C. And I want a man who stays wide awake beside me when the parlor lights go out.\nWhich brings us to the part that is still itching behind my ribs like a bad footnote.\nWhy did Dr. Helene Keller put her own trustee signature on your Alder Ridge appointment three weeks before you arrived, and why is she crossing an ocean to sit across from both of us before Monday's vote?\n\nBefore the wind settles, Miriam's phone chimes sharply inside her wool pocket. She draws it out with her free hand, reads Tobias's message in two quick seconds, and lifts her gaze straight down toward the winding grey ribbon of Route 100 far below.\n\nMIRIAM\nLooks like we do not get until tonight to guess, Konrad.\nTobias just got a hallway heads-up from the dean's clerk. A black livery sedan from Burlington Airport turned onto Route 100 ten minutes ago, six hours ahead of schedule.\nProfessor Gert already unlocked the faculty parlor and moved Dr. Helene Keller's private briefing up to one o'clock sharp. Ninety minutes, Konrad. Walk me down this trail and tell me what your Basel patron really wants before she walks through that door."
    }
  ]
}
```
