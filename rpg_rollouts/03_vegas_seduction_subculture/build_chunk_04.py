#!/usr/bin/env python3
"""Build & Validate Chunk 4 (Beats 29-40) of 'The Velvet Routine' (03_vegas_seduction_subculture).

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 3 checkpoint (beat_count == 28)
- Auto-rebuilds via build_chunk_03.py if beat_count != 28 for 100% reproducibility
- Validates every beat (Beats 29-40) via validate_beat() asserting 0 errors, 0 warnings, and 350-500 clean words
- Applies 12 sequential beats across Tuesday dawn -> Clark County court -> Miami syndicate & Rio PI reversal -> Wednesday alumni disclosure -> Thursday/Friday San Francisco Noe Valley reckoning
- Plants 2 new complex conditional social/legal triggers (trg_perjury_sanctions_vise, trg_rio_omission_detonator)
- Appends a crisp ~120-word factual chronicle entry to engine.arc_summaries
- Saves updated world_state.json & beats.jsonl (40 cumulative beats)
- Exports FULL_SCREENPLAY.fountain (all 40 beats), benchmark_qa.jsonl, and chunk_05_handoff.md
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/mnt/nvme/emobench/humaneness-long/longform-storytree")
OUT_DIR = REPO_ROOT / "rpg_rollouts" / "03_vegas_seduction_subculture"

for p in (str(REPO_ROOT), str(OUT_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

from rpg_pipeline.rollout_runner import (
    export_benchmark_qa,
    export_human_screenplay,
    generate_subagent_handoff_pack,
)
from rpg_pipeline.state_engine import RPGStateEngine
from rpg_pipeline.validators import validate_beat


def sc(
    layer: str,
    entity_type: str,
    entity_id: str,
    magnitude: int,
    changes: dict[str, Any],
    cause: str,
    *,
    trigger_id: str | None = None,
    targets: list[str] | None = None,
) -> str:
    """Format a guaranteed-valid inline state_change JSON object for screenplay scripts."""
    payload: dict[str, Any] = {
        "layer": layer,
        "entity_type": entity_type,
        "entity_id": entity_id,
        "magnitude": magnitude,
        "changes": changes,
        "cause": cause,
    }
    if trigger_id is not None:
        payload["trigger_id"] = trigger_id
    if targets is not None:
        payload["targets"] = targets
    return json.dumps({"state_change": payload}, ensure_ascii=False)


def build_chunk_04_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return the 12 sequential (player_input, beat_json) turns for Chunk 4 (Beats 29-40)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 29: Hook — Five-Fifty Before the Gate (Time-skip #1: +7h 35m)
    # =========================================================================
    p29 = (
        "Time-skip seven hours and thirty-five minutes to Tuesday 5:50 AM in the quiet penthouse foyer as violet desert light touches the taped boxes. "
        "I stand dressed in a charcoal suit with no tie, holding a manila folder containing Tarek's perjury affidavit beside the certified October 21 Apex Social LLC filing, "
        "while Hannah's Noe Valley card sits folded cleanly inside my breast pocket. I wheel her carry-on two feet closer to the elevator door without blocking her path and speak levelly: "
        "\"Your car pulls up in six minutes, Hannah, and I am walking into Clark County Department Fourteen at eight-thirty. Not to salvage Velvet's logo and not to chase a Vegas win. "
        "Tarek froze my lease money under false oath and Dante sold Dennis's email to Miami, so I am breaking both cleanly before I turn in these keys. "
        "Tell me one straight thing before the elevator opens: while I handle Nevada, what boundary keeps your probation clean?\""
    )
    s29 = "\n".join([
        "INT. BOOTCAMP PENTHOUSE FOYER - PRE-DAWN",
        "",
        "Pale violet desert dawn outlines taped cardboard boxes along the hallway. HANNAH stands zipped into her wool coat, leather tote over one shoulder, phone lighting with a six-minute rideshare alert. Roman stands in a dark suit with a thick manila folder under one arm, wheeling her carry-on neatly beside the elevator door.",
        "",
        "ROMAN",
        f"Your car pulls up in six minutes, Hannah, and I am walking into Clark County Department Fourteen at eight-thirty. Not to salvage Velvet's logo and not to chase a Vegas win. Tarek froze my lease money under false oath and Dante sold Dennis's email to Miami, so I am breaking both cleanly before I turn in these keys. Tell me one straight thing before the elevator opens: while I handle Nevada, what boundary keeps your probation clean? {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'penthouse_foyer', 'clothing_appearance': 'charcoal_suit_no_tie_court_folder_in_hand', 'emotional': 'unguarded_present_desire -> calm_unsentimental_resolve'}, 'Roman commits to fighting Tarek perjury freeze and Dante alumni sale cleanly in court')}",
        "",
        "Hannah adjusts the strap on her shoulder, studying the certified Nevada seal peeking from his manila folder.",
        "",
        "HANNAH",
        f"Simple boundary, Halek, and zero exceptions. Once my boarding pass scans at McCarran, you do not text me off-the-record legal gossip, you do not leak me court memos, and you do not ask me to call Claire on your behalf. Everything you file in Clark County goes on the public docket like any other citizen. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'location': 'penthouse_foyer', 'emotional': 'candid_steady_resolve -> crisp_protective_clarity'}, 'Hannah draws an airtight ethics wall before flying to San Francisco')}",
        "",
        "She taps the manila folder once with two fingertips, a dry, skeptical gleam cutting through her early-morning calm.",
        "",
        "HANNAH",
        f"And be honest with yourself in that hallway at eight-thirty. You are good at walking into rooms and flipping the table when everybody thinks you are cornered. Just make sure you are fighting for Dennis's inbox and your own clean ledger, not because part of you still misses watching a rival sweat under bright lights. {sc('N', 'rule_or_effect', 'trg_status_mirror', 25, {'activation_status': 'active -> firing', 'intensity_level': 'courtroom_showdown_testing_roman_motive_between_ego_and_accountability'}, 'Hannah challenges whether Roman courtroom fight is grounded accountability or disguised Strip gamesmanship', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
        "",
        "The private elevator indicator lights up on floor twenty-four, rising steadily toward thirty.",
        "",
        "HANNAH",
        f"One more thing before the brass doors open. Valeria told us Dante's private investigator starts knocking on old Rio doors at sunrise. If there is a single unpaid tab or buried tape from March twenty twenty-four you forgot to put in Claire's folder yesterday morning, find it before Dante does. Claire will not blink twice if a missing page lands on her desk. {sc('N', 'rule_or_effect', 'trg_disclosure_firewall_pact', 25, {'activation_status': 'active -> firing', 'intensity_level': 'rio_completeness_warned_ahead_of_dante_sunrise_pi'}, 'Hannah warns that any omitted March 2024 Rio liability would immediately trigger Claire firewall', trigger_id='trg_disclosure_firewall_pact', targets=['npc_hannah', 'npc_claire', 'npc_dennis'])}",
        "",
        "Hannah steps close without rushing, sliding one warm palm against the side of Roman's neck as her thumb rests along his jaw. Her lips meet his once, unhurried and deeply warm in the quiet pre-dawn light, before she draws back cleanly.",
        "",
        "HANNAH",
        f"That was for San Francisco, not Las Vegas. Finish Nevada without cutting a single corner, Roman. My buzzer works better in the rain anyway. {sc('W', 'person_or_agent', 'npc_hannah', 50, {'location': 'mccarran_airport_bound', 'social_relational': 'departs_for_san_francisco_with_clear_ethics_boundary'}, 'Hannah boards the elevator for her 7:30 AM San Francisco flight')}",
        "",
        "The elevator doors chime open. Hannah rolls her carry-on inside, lifts two fingers in a brief, unsentimental salute, and rides down as the doors glide shut.",
    ])
    b29 = {
        "turn_metadata": {
            "beat_id": 29,
            "scene_title": "Five-Fifty Before the Gate",
            "location_id": "loc_penthouse_foyer",
            "in_world_timestamp": "2026-10-27T05:50:00Z",
            "in_world_day_label": "Tuesday, Oct 27, 2026 | 5:50 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 35 minutes",
            "calendar_check": "Advances +7h35m monotonically overnight from Monday 2026-10-26T22:15:00Z to Tuesday 2026-10-27T05:50:00Z; spatial continuity verified in penthouse foyer.",
            "why_cut_here": "Cuts as the elevator doors seal behind Hannah heading for San Francisco, leaving Roman alone with the perjury file and her sharp warning about Dante's sunrise Rio PI.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants a clean boundary that protects Hannah's probation while he fights Clark County court; Hannah wants Roman to stay disciplined and verify no March 2024 Rio piece was omitted.",
                    "what_if_they_fail": "Any back-channel tip ruins Hannah's probation, and any omitted Rio item triggers Claire's immediate feature reassignment.",
                    "why_now": "Hannah's rideshare arrives in six minutes ahead of her 7:30 AM flight, while Clark County opens at 8:30 AM and Dante's PI moves at sunrise.",
                },
                "value_charge_flip": "shared dawn calm: + -> separated under ticking legal and investigative clocks",
                "active_opposition_and_clock": "2h 40m until Clark County Department 14 emergency motion; 2h 10m until Dante's PI interviews an old Rio runner at 8:00 AM; noon penthouse lease exit deadline.",
                "someone_behaves_badly": "Hannah refuses a sentimental airport farewell, probing whether part of Roman secretly misses the rush of crushing a rival under courtroom lights.",
            },
            "core_problem": "IS: Roman is stepping back into a ruthless legal arena alone right as Hannah leaves Nevada. SHOULD: He must prove he can protect Dennis and dismantle fraud without slipping back into ego-driven Strip dominance.",
            "pressure_and_dilemma": "Keep total radio silence with Hannah while fighting three opponents alone, OR lean on her press leverage and destroy the probation firewall she accepted to shield Dennis.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Hannah explicitly flags the danger of courtroom victory sliding back into Velvet-style dominance theater.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis's real email on Dante's Miami CSV now threatens to bypass Pacific Monthly's first-name-only escrow entirely.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "active_latent",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Valeria enters her Tuesday morning gaming compliance review believing the Annex leak is sealed.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Hannah enforces strict radio silence and warns that Dante's sunrise PI could trigger Claire's missing-page reassignment clause.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman is filing pro se in Clark County at 8:30 AM with the Oct 21 Apex Social LLC filing", "Dante's PI starts on Rio at sunrise"],
                    "falsely_believes": ["Roman's Monday 7:45 AM Rio accounting folder covered every March 2024 exposure"],
                    "hides": ["Quiet dread that a single forgotten Rio receipt could cost her both the byline and her new trust in Roman"],
                    "must_not_know": ["That Roman left a drunken March 16, 2024 WhatsApp voice memo and $6,500 cash promise off the ledger with Rafael Moura"],
                    "nested_tom": ["Hannah believes Roman thinks his 2024 Rio accounting folder is airtight."],
                },
                "npc_tarek": {
                    "knows": ["Emergency hearing is on the 8:30 AM civil calendar before Judge Miriam Castellano"],
                    "falsely_believes": ["Roman has no proof contradicting paragraph twelve and will fold to make his noon penthouse lease payment"],
                    "hides": ["Nervous sweat over Owen Kowalski's unpaid second-hour billing rate"],
                    "must_not_know": ["Roman is carrying a certified Oct 21 Nevada Secretary of State Apex Social LLC record"],
                    "nested_tom": ["Tarek believes Roman thinks the freeze will tie up the $18,400 for at least thirty days."],
                },
                "npc_dante": {
                    "knows": ["Victor Delgado lands in Las Vegas mid-morning after paying $9,000 for the Velvet CSV", "His PI Greg Halvorsen has Rafael Moura confirmed for an 8:00 AM video call"],
                    "falsely_believes": ["Roman is completely blindsided by both Miami and Rio"],
                    "hides": ["Vindictive plan to file an anonymous gaming-board complaint citing ANX-ELV-04 against Valeria at 10:15 AM"],
                    "must_not_know": ["Valeria warned Roman last night about Miami and the PI"],
                    "nested_tom": ["Dante believes Valeria thinks his Scottsdale shell will absorb the Strip exclusion quietly."],
                },
                "npc_dennis": {
                    "knows": ["Sleeping before his Tuesday morning San Jose standup"],
                    "falsely_believes": ["His personal data and workplace identity are completely safe"],
                    "hides": ["Buying two tickets to a Saturday vintage audio swap meet for Maya"],
                    "must_not_know": ["His email is inside Victor Delgado's validation scraper right now"],
                    "nested_tom": ["Dennis believes Roman is peacefully closing down Velvet."],
                },
            },
            "cause_and_effect": "Beat 28 perjury discovery and Noe Valley address handoff -> Because Roman chooses Clark County court over walking away broke, Hannah sets a hard probation wall and warns him about Rio before boarding -> Roman stands alone in Nevada with three converging Tuesday clocks.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Tearful airport hug promising to text every hour and wait for Roman no matter what.",
                    "original_chosen_reaction": "Lock down an iron ethics wall before touching the elevator, challenge Roman's hidden hunger for courtroom theater, deliver one clear Rio warning, and give him a single warm unhurried kiss without melodrama.",
                    "new_light_reframe": "Establishes that real intimacy means holding each other to higher standards rather than softening reality.",
                    "voice_fingerprint_check": "Crisp journalist precision ('public docket', 'off-the-record legal gossip', 'Claire will not blink twice').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Feeling Hannah's Noe Valley card inside his breast pocket steadies his posture far more than the old silver ring ever did.",
                    "whole_life_pressure": "Fourteen-thousand-dollar penthouse lease exit clears at noon today; only four hours of sleep.",
                    "sensory_perceptions": {
                        "sight": "Violet dawn over stacked moving cartons; certified Nevada Secretary of State seal sticking half an inch out of the manila folder.",
                        "hearing": "Soft whir of the rising elevator shaft; wheels of Hannah's carry-on rolling over marble.",
                        "touch_and_kinesthetics": "Warmth of Hannah's palm along his jaw; crisp starched collar against his neck.",
                        "smell": "Cold morning coffee and wool coat fabric.",
                        "taste": "Bitter black espresso.",
                    },
                    "triggered_memories": ["Standing in a courthouse lobby six years ago watching a promoter walk away from an unpaid lawsuit without blinking."],
                    "emotions": {
                        "surface_emotion": "composed_focused_resolve",
                        "hidden_underlying_emotion": "quiet_unease_at_hannah_warning_about_forgotten_2024_rio_loose_ends",
                    },
                    "needs": ["Dissolve Tarek's freeze before noon and locate Dante's Miami buyer before Dennis's email is exploited"],
                    "intentions": "Awaiting player move for Clark County Department 14.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Protective journalistic habit forces her to audit Roman's courtroom motive even while wanting to linger two more minutes.",
                    "whole_life_pressure": "TSA PreCheck lines at McCarran spike at 6:30 AM; Claire expects her revised section-two draft by 3:00 PM Pacific.",
                    "sensory_perceptions": {
                        "sight": "Roman in a dark suit with no tie, looking sharper without his Vegas stage armor.",
                        "hearing": "Soft ding of the elevator reaching floor thirty.",
                        "touch_and_kinesthetics": "Warm skin beneath his jawline; cool plastic handle of her rolling bag.",
                        "smell": "Cedar soap and faint rain-washed leather from her tote.",
                        "taste": "Mint gum.",
                    },
                    "triggered_memories": ["Checking out of a Reno motel two years ago after a casino story feeling hollow; noticing how completely different this morning feels."],
                    "emotions": {
                        "surface_emotion": "crisp_unsentimental_clarity",
                        "hidden_underlying_emotion": "fierce_hope_that_roman_survives_nevada_without_a_single_hidden_skeleton_falling_out",
                    },
                    "needs": ["Catch her 7:30 AM flight to San Francisco and keep her ethics firewall unbreached"],
                    "intentions": "Leave Roman cleanly on his own feet and get back to her desk in Noe Valley.",
                    "internal_monologue": "Do not look back when the brass doors close. He has the Oct 21 filing, he has the address, and if he really put every Rio page in that folder, he will knock on my door clean. God help both of us if he missed one.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Convinced a legal freeze works just like a nightclub frame: hit first and watch the target fold.",
                    "whole_life_pressure": "Ironing his only navy suit on a motel ironing board with a scorched plate.",
                    "sensory_perceptions": {
                        "sight": "Steam rising off wrinkled wool sleeves.",
                        "hearing": "Traffic humming along Tropicana Avenue.",
                        "touch_and_kinesthetics": "Hot plastic iron handle.",
                        "smell": "Scorched starch and motel carpet.",
                        "taste": "Gas-station coffee.",
                    },
                    "triggered_memories": ["Signing page four in Owen Kowalski's strip-mall office yesterday afternoon without reading paragraph twelve twice."],
                    "emotions": {
                        "surface_emotion": "wired_vindictive_confidence",
                        "hidden_underlying_emotion": "gnawing_worry_over_how_fast_the_legal_bill_is_climbing",
                    },
                    "needs": ["Keep the $18,400 frozen past Roman's noon penthouse exit to force a cash buyout"],
                    "intentions": "Meet Owen Kowalski outside Department 14 at 8:15 AM.",
                    "internal_monologue": "Roman cannot cover fourteen grand out of pocket by noon. By nine o'clock he is signing over half that escrow just to keep his landlord off his neck.",
                    "offscreen_activity": "Loads his binder into his rental sedan and drives toward downtown Las Vegas to meet civil attorney Owen Kowalski.",
                },
                {
                    "character_id": "npc_dante",
                    "entity_type": "human",
                    "unconscious_effects": "Cold territorial spite over losing three Mirage tables drives him to retaliate against Valeria as well as Roman.",
                    "whole_life_pressure": "Flight confirmation alert showing Victor Delgado's Miami red-eye landing at Harry Reid Airport at 9:40 AM.",
                    "sensory_perceptions": {
                        "sight": "Red sunrise over an off-Strip condo balcony.",
                        "hearing": "Espresso machine hissing on the granite island.",
                        "touch_and_kinesthetics": "Cold glass phone screen.",
                        "smell": "Dark roast espresso.",
                        "taste": "Bitter crema.",
                    },
                    "triggered_memories": ["Listening to Rafael Moura rant in a Rio lobby back in 2024 about Roman skipping town on an off-book cash tab."],
                    "emotions": {
                        "surface_emotion": "cool_amused_precision",
                        "hidden_underlying_emotion": "sharp_resentment_over_valeria_strip_exclusion_notice",
                    },
                    "needs": ["Collect the Rio PI deliverable at 8:30 AM and hand Valeria a gaming-board headache by 10:15 AM"],
                    "intentions": "Forward his Scottsdale lawyer's draft gaming complaint once Greg Halvorsen finishes the Rio call.",
                    "internal_monologue": "Valeria wants to play compliance saint and Roman wants to play monk. By lunch both of them are going to remember who actually runs the back doors in this town.",
                    "offscreen_activity": "Confirms his private investigator's 8:00 AM Rio video link with Rafael Moura and reviews an anonymous Nevada Gaming Control complaint naming ANX-ELV-04.",
                },
            ],
        },
        "screenplay_beat": {"script": s29},
        "player_handoff": {
            "active_dilemma": "Hannah just boarded the elevator for San Francisco after drawing an airtight probation firewall and warning you that any omitted March 2024 Rio liability could trigger Claire's reassignment clause. Clark County Department 14 opens in two hours and forty minutes.",
            "prompt": "When you step inside Clark County Courtroom 14 opposite Tarek and his attorney Owen Kowalski at 8:45 AM, how do you dismantle the $18,400 freeze without turning the courtroom into ego theater?",
        },
    }
    beats.append((p29, b29))

    # =========================================================================
    # BEAT 30: Progressive Complication — Paragraph Twelve Under Oath
    # =========================================================================
    p30 = (
        "Time-skip two hours and fifty-five minutes to Tuesday 8:45 AM inside Clark County District Courtroom 14. "
        "Tarek sits rigid beside Henderson civil attorney Owen Kowalski while Judge Miriam Castellano reviews Tarek's emergency freeze petition from the bench. "
        "I step to the pro se lectern calmly with zero theatrics, hand the bailiff three certified copies of the October 21 Nevada Secretary of State filing for Apex Social LLC, "
        "and address the bench plainly: \"Your Honor, I am not asking the court to weigh bruised feelings between former partners. "
        "I am asking the court to read paragraph twelve of Mr. Haddad's sworn emergency affidavit beside Exhibit A, certified by the Nevada Secretary of State on October twenty-first. "
        "Under penalty of perjury yesterday afternoon, Mr. Haddad swore he never incorporated a competing coaching entity prior to Sunday October twenty-fifth. "
        "Exhibit A shows he formed and paid for Apex Social LLC four days earlier while still holding Velvet's client database. "
        "I move for immediate dissolution of the eighteen-thousand-four-hundred-dollar hold and a forty-eight-hour sworn accounting of every copied client record.\""
    )
    s30 = "\n".join([
        "INT. CLARK COUNTY DISTRICT COURTROOM 14 - MORNING",
        "",
        "Fluorescent courtroom light falls over pale oak tables. JUDGE MIRIAM CASTELLANO (54) sits crisp in black robes behind a stacked docket. TAREK sits beside Henderson attorney OWEN KOWALSKI (46), who checks his gold watch with bored confidence. Roman stands at the lectern as the bailiff carries three stamped sheets up to the bench and across to Kowalski.",
        "",
        "ROMAN",
        f"Your Honor, I am not asking the court to weigh bruised feelings between former partners. I am asking the court to read paragraph twelve of Mr. Haddad's sworn emergency affidavit beside Exhibit A, certified by the Nevada Secretary of State on October twenty-first. Under penalty of perjury yesterday afternoon, Mr. Haddad swore he never incorporated a competing coaching entity prior to Sunday October twenty-fifth. Exhibit A shows he formed and paid for Apex Social LLC four days earlier while still holding Velvet's client database. I move for immediate dissolution of the eighteen-thousand-four-hundred-dollar hold and a forty-eight-hour sworn accounting of every copied client record. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'clark_county_courtroom_14'}, 'Roman presents certified Oct 21 Apex Social LLC filing directly against paragraph twelve')}",
        "",
        "Kowalski flips Exhibit A over once, color draining from his ears as he leans sharply toward Tarek.",
        "",
        "KOWALSKI",
        f"Your Honor, if I could request a brief five-minute recess to confer with my client regarding the filing sequence of an inactive placeholder entity. {sc('M', 'person_or_agent', 'npc_kowalski', 50, {'location': 'clark_county_courtroom_14', 'emotional': 'bored_confidence -> alarmed_professional_mortification'}, 'Kowalski realizes Tarek lied on his sworn jurat')}",
        "",
        "Judge Castellano sets her reading glasses down onto Tarek's affidavit with a crisp tap.",
        "",
        "JUDGE CASTELLANO",
        "No recess, Mr. Kowalski. Your client swore on page four at four-forty-five yesterday that he formed no competing Nevada entity before Sunday. The Secretary of State took his credit card on Wednesday October twenty-first. Mr. Haddad, did you sign that verification under oath?",
        "",
        "Tarek rises half an inch from his oak chair, forcing a tight, combative grin.",
        "",
        "TAREK",
        f"Your Honor, Roman was locking me out of twenty percent of a company I helped build. I filed a defensive shell name in case he dumped me on the Strip. He is waving technical dates in here because he cannot cover his penthouse lease at noon! {sc('M', 'person_or_agent', 'npc_tarek', 50, {'location': 'clark_county_courtroom_14', 'emotional': 'wired_vindictive_confidence -> cornered_defensive_bluster'}, 'Tarek tries to frame perjury as Strip business gamesmanship before a district judge')}",
        "",
        "Judge Castellano picks up her heavy black pen and signs the dissolution sheet in two swift strokes.",
        "",
        "JUDGE CASTELLANO",
        f"Sit down, Mr. Haddad. Technical dates are what perjury statutes are built on. The emergency hold on Velvet Bootcamp LLC's eighteen thousand four hundred dollars is dissolved effective immediately. I am assessing two thousand five hundred dollars in bad-faith sanctions against petitioner. {sc('W', 'object', 'obj_velvet_bank_freeze', 100, {'functional_or_digital_state': '18400_escrow_released_by_court_order_plus_2500_sanctions_on_tarek'}, 'Judge Castellano dissolves the illegal hold immediately and sanctions Tarek')}",
        "",
        "She slides the stamped order to her clerk and pins Tarek with a flat judicial stare.",
        "",
        "JUDGE CASTELLANO",
        f"Further, Mr. Haddad has forty-eight hours to file a sworn notarized certificate confirming destruction or recall of every Velvet Bootcamp client record transferred off company hardware. Fail to deliver that certificate by Thursday at nine a.m., and my chambers refers paragraph twelve directly to the Clark County District Attorney. Next matter. {sc('N', 'rule_or_effect', 'trg_status_mirror', 50, {'activation_status': 'active -> firing', 'intensity_level': 'tarek_legal_coup_crushed_48h_perjury_referral_clock_armed'}, 'Tarek transactional gamble collides with criminal perjury exposure in open court', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
        "",
        "Kowalski snaps his leather briefcase shut without looking at Tarek, sliding the engagement retainer check stub back across the oak table.",
    ])
    b30 = {
        "turn_metadata": {
            "beat_id": 30,
            "scene_title": "Paragraph Twelve Under Oath",
            "location_id": "loc_clark_county_courtroom",
            "in_world_timestamp": "2026-10-27T08:45:00Z",
            "in_world_day_label": "Tuesday, Oct 27, 2026 | 8:45 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 55 minutes",
            "calendar_check": "Advances +2h55m monotonically from Tuesday 2026-10-27T05:50:00Z to Tuesday 2026-10-27T08:45:00Z; spatial shift to Clark County District Courtroom 14 verified.",
            "why_cut_here": "Cuts at the exact moment Judge Castellano arms a 48-hour felony perjury referral tied to recalling the mirrored alumni CSV, and Kowalski dumps Tarek at counsel table.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants immediate dissolution of the $18,400 freeze and a court-enforced accounting of the stolen alumni CSV; Tarek wants the hold kept past noon to break Roman's lease exit.",
                    "what_if_they_fail": "Roman defaults on his $14,000 penthouse lease exit at noon; Tarek faces bad-faith sanctions and a District Attorney perjury referral.",
                    "why_now": "Emergency ex parte review docketed at 8:45 AM with noon bank wire deadline three hours away.",
                },
                "value_charge_flip": "legal leverage: Tarek + -> sharply reversed into criminal perjury exposure",
                "active_opposition_and_clock": "48-hour sworn CSV destruction/recall deadline (Thursday 9:00 AM); noon penthouse lease wire; Dante's 8:00 AM Rio PI call already underway offscreen.",
                "someone_behaves_badly": "Tarek tries to dismiss sworn perjury as 'technical dates' in front of a district judge, triggering immediate sanctions and abandonment by his own attorney.",
            },
            "core_problem": "IS: Tarek treated Clark County court like a Vegas bluffing table. SHOULD: Sworn documents carry criminal consequences that cannot be spun away with bravado.",
            "pressure_and_dilemma": "Roman won the freeze cleanly, yet Tarek can no longer destroy a CSV that Dante already sold to Miami—forcing Tarek toward desperate exposure or betrayal in the corridor.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek's transactional Strip mindset crashes fatally into Judge Castellano's sworn-truth standard.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "The court's 48-hour CSV recall mandate creates Roman's first legal weapon to protect Dennis's leaked email.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "active_latent",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Valeria is preparing for her late-morning compliance review unaware Dante is drafting an ANX-ELV-04 tip.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Hannah is airborne to San Francisco; Dante's PI is wrapping up the 8:00 AM Rio call offscreen.",
                },
            ],
            "who_knows_what": {
                "npc_tarek": {
                    "knows": ["The $18,400 freeze is dissolved, he owes $2,500 in sanctions, and he faces a DA perjury referral Thursday at 9:00 AM unless he recalls the alumni CSV", "Kowalski is dumping him"],
                    "falsely_believes": ["Dante might still help him cover the Miami transfer if he threatens Dante back"],
                    "hides": ["Total panic because he does not hold the Miami buyer's copy of the CSV"],
                    "must_not_know": ["Whether Roman already knows Victor Delgado's name"],
                    "nested_tom": ["Tarek believes Roman thinks Tarek still controls the mirrored CSV personally."],
                },
                "npc_kowalski": {
                    "knows": ["Tarek induced him to file a materially false jurat on page four"],
                    "falsely_believes": ["Cutting ties instantly insulates his bar license completely"],
                    "hides": ["Furious embarrassment before Judge Castellano"],
                    "must_not_know": ["About Dante Morales or the Miami syndicate sale"],
                    "nested_tom": ["Kowalski believes Judge Castellano thinks he failed to vet his client's corporate filings."],
                },
                "npc_dante": {
                    "knows": ["Greg Halvorsen just obtained a genuine 16-second March 16, 2024 WhatsApp voice memo and $6,500 IOU from Rafael Moura in Rio"],
                    "falsely_believes": ["Tarek is still tying up Roman's bank account downtown"],
                    "hides": ["Preparation to email the Rio voice memo directly to Claire Bennett once Victor Delgado lands"],
                    "must_not_know": ["Judge Castellano just dissolved Tarek's hold and ordered a 48-hour CSV recall"],
                    "nested_tom": ["Dante believes Roman is busy begging a judge for rent money."],
                },
                "npc_valeria": {
                    "knows": ["Her executive compliance review starts at 10:30 AM inside the Mirage executive suite"],
                    "falsely_believes": ["Her redacted HR memo closed every loose thread from Sunday night"],
                    "hides": ["Quiet tension over Nadia Osei's meticulous reputation"],
                    "must_not_know": ["Dante's Scottsdale lawyer is submitting an anonymous ANX-ELV-04 tip in ninety minutes"],
                    "nested_tom": ["Valeria believes Dante is too busy scrambling for new tables to attack her gaming board file."],
                },
            },
            "cause_and_effect": "Beat 29 courtroom departure -> Because Roman presents the certified Oct 21 Apex Social LLC filing calmly without ego theater, Judge Castellano dissolves the freeze, sanctions Tarek, and arms a 48-hour DA perjury clock tied to recalling the alumni CSV -> Tarek is cornered outside with no attorney and a list he no longer controls.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_judge_castellano",
                    "obvious_cliche_reaction": "Deliver a long dramatic moral lecture about pickup artists and ethics.",
                    "original_chosen_reaction": "Treat the dispute strictly as cold civil procedure and sworn dates, cutting through Tarek's bluster in four brisk sentences and tying criminal referral directly to client-data recall.",
                    "new_light_reframe": "Grounds the courtroom in crisp institutional realism while creating a ticking legal lever over the stolen alumni list.",
                    "voice_fingerprint_check": "Crisp bench cadence ('No recess, Mr. Kowalski', 'bad-faith sanctions', 'Next matter').",
                },
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Break down weeping or confess everything to the judge.",
                    "original_chosen_reaction": "Double down on Vegas hustle framing ('defensive shell name', 'technical dates'), alienating both the judge and his own lawyer.",
                    "new_light_reframe": "Honors Tarek's hard invariant that transactional hustle is the only game he respects, right up until the law crushes it.",
                    "voice_fingerprint_check": "Scrappy Vegas street-defense rhythm ('twenty percent of a company I helped build', 'waving technical dates').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Noticing how effortless it feels to rely on plain verified dates instead of theatrical framing.",
                    "whole_life_pressure": "Needs to get the certified dissolution order to the bank before 11:00 AM so the $14,000 penthouse exit posts before noon.",
                    "sensory_perceptions": {
                        "sight": "Red clerk's stamp slamming down onto the dissolution order; Kowalski snapping his brass briefcase latches.",
                        "hearing": "Scratch of Judge Castellano's fountain pen; muffled scrape of Tarek's chair.",
                        "touch_and_kinesthetics": "Cool oak edge of the lectern under his palms.",
                        "smell": "Floor polish and dry paper.",
                        "taste": "Dry mouth from morning coffee.",
                    },
                    "triggered_memories": ["Hannah warning him at five-fifty not to fight for the rush of watching Tarek sweat."],
                    "emotions": {
                        "surface_emotion": "measured_unsentimental_focus",
                        "hidden_underlying_emotion": "sharp_urgency_to_extract_the_miami_buyer_name_before_tarek_bolts",
                    },
                    "needs": ["Intercept Tarek in the corridor and force out the Miami buyer's identity"],
                    "intentions": "Awaiting player move in the courthouse corridor.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Old Strip pride refuses to accept defeat even as felony exposure closes around his ribs.",
                    "whole_life_pressure": "Credit card is $400 from its limit after Kowalski's retainer; now owes $2,500 in court sanctions.",
                    "sensory_perceptions": {
                        "sight": "Kowalski sliding his retainer receipt across the oak without making eye contact.",
                        "hearing": "Bailiff calling the next docket number in a flat drone.",
                        "touch_and_kinesthetics": "Stiff wool collar scraping his heated neck.",
                        "smell": "Old courtroom varnish and stale antiperspirant.",
                        "taste": "Acidic coffee.",
                    },
                    "triggered_memories": ["Handing Dante the USB drive in the valet lane thinking Dante was the smarter shark."],
                    "emotions": {
                        "surface_emotion": "bristling_humiliated_defiance",
                        "hidden_underlying_emotion": "cold_terror_over_a_district_attorney_perjury_referral",
                    },
                    "needs": ["Keep himself out of Clark County criminal court and hit Roman back where it hurts"],
                    "intentions": "Get out of the courtroom before the bailiff stares another second.",
                    "internal_monologue": "That slimy lawyer took fifteen hundred bucks and folded in ninety seconds. And Dante already sold that list to Miami last night. How the hell do I certify destroying a file I don't even have anymore?",
                },
                {
                    "character_id": "npc_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "Professional vanity burned raw by looking sloppy in front of Judge Castellano.",
                    "whole_life_pressure": "Two more motions on his 10:00 AM Henderson calendar.",
                    "sensory_perceptions": {
                        "sight": "Judge Castellano's icy glance over her reading glasses.",
                        "hearing": "Tarek muttering curses under his breath.",
                        "touch_and_kinesthetics": "Heavy leather briefcase handle.",
                        "smell": "Sharp cologne and paper dust.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": ["His senior partner warning him never to take emergency Vegas promoter disputes without checking Nevada SilverFlume filings first."],
                    "emotions": {
                        "surface_emotion": "clipped_professional_disgust",
                        "hidden_underlying_emotion": "anxiety_over_bar_reputation",
                    },
                    "needs": ["File formal withdrawal of counsel immediately and never speak to Tarek Haddad again"],
                    "intentions": "Terminate representation in the corridor and walk straight to the parking garage.",
                    "internal_monologue": "I am filing my motion to withdraw before ten o'clock. Let this amateur explain paragraph twelve to a criminal defense attorney.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Professional focus keeps her polishing section two at thirty thousand feet while her mind checks the clock in Las Vegas.",
                    "whole_life_pressure": "Cramped window seat tray table; spotty inflight Wi-Fi.",
                    "sensory_perceptions": {
                        "sight": "Sierra Nevada peaks pale below the wing.",
                        "hearing": "Steady cabin roar and beverage cart wheels.",
                        "touch_and_kinesthetics": "Warm laptop resting across her knees.",
                        "smell": "Recycled cabin air and coffee.",
                        "taste": "Plain seltzer.",
                    },
                    "triggered_memories": ["Roman wheeling her carry-on neatly to the elevator without making a single Vegas pitch."],
                    "emotions": {
                        "surface_emotion": "focused_editorial_calm",
                        "hidden_underlying_emotion": "quiet_restless_concern_for_roman_court_hearing",
                    },
                    "needs": ["Land cleanly at SFO and turn in section two to Claire by 3:00 PM"],
                    "intentions": "Finish trimming Dennis's coffee-shop paragraph with zero identifying details.",
                    "internal_monologue": "Eight forty-five in Vegas. He is standing in Department Fourteen right now. Keep your eyes on the draft, Cole, and let him fight his own docket.",
                    "offscreen_activity": "Edits section two of the Pacific Monthly feature aboard her Las Vegas-to-San Francisco flight while observing strict radio silence.",
                },
            ],
        },
        "screenplay_beat": {"script": s30},
        "player_handoff": {
            "active_dilemma": "Judge Castellano dissolved the $18,400 hold, fined Tarek $2,500, and gave him 48 hours to produce a sworn alumni-CSV recall certificate or face the District Attorney. Kowalski just cut Tarek loose at counsel table.",
            "prompt": "As Tarek bolts into the courthouse corridor with forty-eight hours between him and a felony perjury referral, how do you press him for the Miami buyer's name without letting him spin out?",
        },
    }
    beats.append((p30, b30))

    # =========================================================================
    # BEAT 31: Pinch Point — The Miami Receipt in the Hallway (Plants Trigger #1)
    # =========================================================================
    p31 = (
        "Thirty-three minutes later at Tuesday 9:18 AM in the terrazzo courthouse corridor outside Department 14, Owen Kowalski finishes chewing Tarek out and stalks toward the elevators. "
        "I walk up beside Tarek near the tall marble window holding the clerk's certified dissolution order without gloating or raising my voice: "
        "\"Your lawyer just left you alone with a forty-eight-hour perjury clock, Tarek, and both of us know why you cannot sign a destruction certificate. "
        "You do not hold that alumni list anymore because Dante already sold it to a Miami syndicate for cash last night. "
        "Here is the only clean exit left on this floor: give me the Miami buyer's full name, company, and where he meets Dante today, and I hold back my supplemental criminal affidavit until Thursday at nine. "
        "Keep protecting Dante, and you eat a Clark County felony referral while he sits poolside in Scottsdale.\""
    )
    s31 = "\n".join([
        "INT. CLARK COUNTY COURTHOUSE CORRIDOR - MORNING",
        "",
        "Bright desert glare pours through tall terrazzo-framed windows. OWEN KOWALSKI finishes thrusting a withdrawal form into TAREK's chest and strides briskly toward the elevator bank without looking back. Tarek leans against the marble sill, crumpled suit jacket open, staring at the stamped order in his hand. Roman stops six feet away holding his certified release sheet.",
        "",
        "ROMAN",
        f"Your lawyer just left you alone with a forty-eight-hour perjury clock, Tarek, and both of us know why you cannot sign a destruction certificate. You do not hold that alumni list anymore because Dante already sold it to a Miami syndicate for cash last night. Here is the only clean exit left on this floor: give me the Miami buyer's full name, company, and where he meets Dante today, and I hold back my supplemental criminal affidavit until Thursday at nine. Keep protecting Dante, and you eat a Clark County felony referral while he sits poolside in Scottsdale. {sc('N', 'rule_or_effect', 'trg_perjury_sanctions_vise', 75, {'name': 'The Perjury & Alumni-Recall Vise', 'targets': ['npc_tarek', 'npc_dante', 'npc_dennis'], 'condition': 'Judge Castellano 48-hour sworn CSV recall order threatens Tarek with DA perjury referral unless the mirrored Velvet alumni list is purged; because Dante already sold the list to Miami broker Victor Delgado, Tarek flips on Delgado to save himself while Delgado threatens to expose Dennis real employer unless paid $16,000 or neutralized.', 'exceptions': ['Does not shield Roman from any unrecorded March 2024 Rio cash obligations', 'Suspends only when the Miami buyer signs a verified purge or the list commercial value is destroyed'], 'hard_invariants': ['Dennis refuses to let Roman pay secret hush money or sign a shill deal on his behalf', 'Tarek will sacrifice Dante before facing felony perjury charges'], 'intensity_driver': '48h_da_perjury_clock_forces_tarek_to_name_miami_buyer', 'cooldown_or_timer_hours': 24.0, 'activation_status': 'active'}, 'Roman locks Tarek into a 48-hour perjury recall vise to extract the Miami syndicate buyer', trigger_id='trg_perjury_sanctions_vise', targets=['npc_tarek', 'npc_dante', 'npc_dennis'])}",
        "",
        "Tarek stares at Roman for two tight seconds, then lets out a sharp, bitter bark of laughter against the glass.",
        "",
        "TAREK",
        "Valeria tipped you off, didn't she? Even after you handed back her little black card, she still tossed you a bone. Unbelievable.",
        "",
        "He pulls out his phone, flicks through an encrypted chat thread with quick, furious thumbs, and turns the screen half an inch toward Roman's eyes.",
        "",
        "TAREK",
        f"Fine. Take him. I am not doing probation in Nevada so Dante Morales can pocket nine grand in cash and pretend he never met me. Buyer's name is Victor Delgado, runs Biscayne Apex Media out of Brickell. Dante took nine thousand cash from Delgado's wire runner at eight last night. Delgado lands here this morning and meets Dante at the off-Strip atrium cafe across from the Wynn at one-thirty to test the alumni drip campaign. {sc('M', 'person_or_agent', 'npc_tarek', 50, {'emotional': 'cornered_defensive_bluster -> bitter_self_preserving_surrender', 'social_relational': 'flips_dante_miami_buyer_victor_delgado_to_roman'}, 'Tarek sacrifices Dante and names Miami broker Victor Delgado to avoid DA perjury referral')}",
        "",
        "Tarek pockets his phone and straightens his wrinkled lapel, a mean, cold satisfaction slipping back into his tone.",
        "",
        "TAREK",
        f"Go play courtroom hero with Delgado at one-thirty, Halek. Let's see how your honest-man speech plays with a South Beach lead broker who already paid cash for a hundred and eighty-four credit-card profiles. {sc('M', 'person_or_agent', 'pc_roman', 50, {'knowledge_gained': 'victor_delgado_biscayne_apex_media_meets_dante_130pm_and_pi_called_rafael_moura'}, 'Roman learns Victor Delgado identity, 1:30 PM meeting, and Rafael Moura PI contact')}",
        "",
        "He steps past Roman toward the corridor stairs, pausing one beat over his shoulder with a venomous smile.",
        "",
        "TAREK",
        f"Oh, and one free parting gift since you love verified dates so much. Dante's private investigator finished his eight a.m. call with Rafael Moura in Rio forty minutes ago. Tell me you remembered to drop March sixteenth into your girlfriend's Manhattan folder yesterday morning, Roman. Because if you forgot that little WhatsApp voice note, Claire Bennett is about to light your saint routine on fire. {sc('W', 'object', 'obj_rio_voice_memo', 75, {'spatial_location': 'dante_pi_inbox', 'functional_or_digital_state': 'march_16_2024_rio_voice_memo_and_6500_iou_obtained_from_rafael_moura'}, 'Dante PI obtains unlogged March 16 Rio voice memo and unpaid IOU from Rafael Moura')}",
        "",
        "Tarek pushes through the heavy stairwell door, leaving it swinging shut behind him in the sunlit corridor.",
    ])
    b31 = {
        "turn_metadata": {
            "beat_id": 31,
            "scene_title": "The Miami Receipt in the Hallway",
            "location_id": "loc_courthouse_corridor",
            "in_world_timestamp": "2026-10-27T09:18:00Z",
            "in_world_day_label": "Tuesday, Oct 27, 2026 | 9:18 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "33 minutes",
            "calendar_check": "Advances +33m monotonically from Tuesday 2026-10-27T08:45:00Z to Tuesday 2026-10-27T09:18:00Z; spatial shift from Courtroom 14 to corridor verified.",
            "why_cut_here": "Cuts on Tarek's venomous bomb about Rafael Moura and March 16, 2024 right after flipping Victor Delgado's 1:30 PM meeting location.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants the Miami buyer's identity and meeting point from Tarek; Tarek wants to dodge felony perjury while still hurting Roman.",
                    "what_if_they_fail": "Delgado launches the alumni drip campaign exposing Dennis's real identity; Tarek eats a Thursday 9:00 AM DA referral.",
                    "why_now": "Kowalski just quit and Delgado meets Dante in four hours and twelve minutes, while Dante's PI already finished the 8:00 AM Rio call.",
                },
                "value_charge_flip": "courthouse victory: + -> poisoned by Miami buyer scale and sudden March 16 Rio dread",
                "active_opposition_and_clock": "Noon penthouse lease payment; 1:30 PM Delgado/Dante meeting; Dante's PI already holding Rafael Moura's March 16 Rio voice memo.",
                "someone_behaves_badly": "Even while surrendering Delgado's name to save his own skin, Tarek gleefully drops the Rafael Moura March 16 grenade to watch Roman bleed.",
            },
            "core_problem": "IS: Beating Tarek in court did not stop the stolen alumni list or bury Roman's ugliest 2024 Rio night. SHOULD: Roman wants clean closure, yet every ghost of his old Vegas persona is arriving at once.",
            "pressure_and_dilemma": "Race to pay the $14,000 lease exit and confront Victor Delgado at 1:30 PM while knowing Dante's PI holds a real March 16, 2024 Rio voice note that could shatter Hannah's probation.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek openly mocks Roman's 'saint routine' while proving he will betray Dante instantly under criminal pressure.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "184 alumni profiles including Dennis's are now confirmed in Victor Delgado's hands.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "active_latent",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Tarek correctly guesses Valeria tipped Roman off, tightening the connection right before Valeria's 10:30 AM compliance meeting.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "The March 16 Rio WhatsApp voice note poses a direct lethal threat to Claire Bennett's completeness condition.",
                },
                {
                    "trigger_id": "trg_perjury_sanctions_vise",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "Newly planted 48-hour perjury recall vise immediately cracks Tarek into naming Victor Delgado and Biscayne Apex Media.",
                },
            ],
            "who_knows_what": {
                "npc_tarek": {
                    "knows": ["Victor Delgado paid $9,000 cash for the alumni CSV and meets Dante at 1:30 PM", "Dante's PI interviewed Rafael Moura at 8:00 AM about a March 16, 2024 WhatsApp voice note"],
                    "falsely_believes": ["Giving Roman Delgado's name buys him enough breathing room to avoid prison while Dante finishes Roman off"],
                    "hides": ["Genuine terror about where to find $2,500 in court sanctions before Thursday"],
                    "must_not_know": ["That Dante also plans to bury Valeria's gaming compliance file at 10:15 AM"],
                    "nested_tom": ["Tarek believes Roman thinks the March 2024 accounting folder already covered everything from Rio."],
                },
                "npc_dante": {
                    "knows": ["Greg Halvorsen sent over Rafael Moura's 16-second March 16 WhatsApp audio and $6,500 cash IOU screenshot"],
                    "falsely_believes": ["Tarek is loyal enough to stay quiet about Victor Delgado"],
                    "hides": ["Timing the Rio email to Claire Bennett for right after lunch so Roman gets hit from two cities at once"],
                    "must_not_know": ["Tarek already handed Roman Delgado's name, company, and 1:30 PM meeting spot"],
                    "nested_tom": ["Dante believes Delgado thinks the Velvet alumni list came from a clean partner dissolution."],
                },
                "npc_hannah": {
                    "knows": ["Touching down at San Francisco International Airport in forty minutes"],
                    "falsely_believes": ["Roman's Monday upload contained the entire March 2024 Rio paper trail"],
                    "hides": ["Checking her phone countdown until she can land and turn on cellular data"],
                    "must_not_know": ["Anything about Victor Delgado or Rafael Moura's March 16 voice memo"],
                    "nested_tom": ["Hannah believes Claire is finalizing copyedits rather than waiting for another Rio shoe to drop."],
                },
            },
            "cause_and_effect": "Beat 30 perjury sanctions order -> Because Roman offers to hold his criminal affidavit in exchange for the Miami buyer, Tarek flips on Victor Delgado while dropping the March 16 Rafael Moura bomb -> Roman now faces a converging three-front ambush across Mirage compliance, the 1:30 PM Miami meeting, and Rio.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Scream threats and refuse to talk, forcing Roman to track Delgado via hacking.",
                    "original_chosen_reaction": "Cut Dante loose with pragmatic spite to save himself from felony perjury, then twist the knife with Rafael Moura's March 16 WhatsApp note.",
                    "new_light_reframe": "Turns Roman's courtroom win immediately sour, proving Tarek understands Roman's real vulnerability better than Roman admitted.",
                    "voice_fingerprint_check": "Acid Vegas hustle dialect ('nine grand in cash', 'credit-card profiles', 'light your saint routine on fire').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing the name Rafael Moura pulls up a buried spike of shame from a drunken March 16, 2024 Rio night he genuinely tried to block out.",
                    "whole_life_pressure": "Bank wire for the $14,000 penthouse exit must clear before noon; phone battery at 62%.",
                    "sensory_perceptions": {
                        "sight": "Heavy oak stairwell door swinging closed behind Tarek; bright sun across pale terrazzo tiles.",
                        "hearing": "Echoing footsteps of attorneys passing down the courthouse hall.",
                        "touch_and_kinesthetics": "Crisp certified release paper clenched slightly in his left hand.",
                        "smell": "Floor cleaner and warm desert dust from the lobby doors.",
                        "taste": "Sharp metallic stress aftertaste.",
                    },
                    "triggered_memories": ["Standing outside a Rio club at 3 AM on March 16, 2024 sending a careless, drunken voice note to Rafael Moura to make a promoter stop texting him."],
                    "emotions": {
                        "surface_emotion": "still_calculating_control",
                        "hidden_underlying_emotion": "cold_dread_that_hannah_probation_is_about_to_be_hit_by_his_own_2024_mouth",
                    },
                    "needs": ["Clear the $14,000 lease exit, check on Valeria's compliance floor, and intercept Victor Delgado at 1:30 PM"],
                    "intentions": "Awaiting player move before noon.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Survival instinct overrides pride instantly when felony perjury enters the room, leaving only spite to salvage his ego.",
                    "whole_life_pressure": "Parking meter outside the courthouse expired ten minutes ago.",
                    "sensory_perceptions": {
                        "sight": "Roman's sudden stillness at the mention of Rafael Moura.",
                        "hearing": "Heavy stairwell door latching behind his back.",
                        "touch_and_kinesthetics": "Sweat cooling across his ribs inside the cheap suit.",
                        "smell": "Concrete stairwell dust.",
                        "taste": "Bitter coffee.",
                    },
                    "triggered_memories": ["Hearing Roman laugh off Rafael Moura's cash tab in the Rio airport lounge two years ago."],
                    "emotions": {
                        "surface_emotion": "spiteful_parting_smirk",
                        "hidden_underlying_emotion": "hollow_fear_of_thursday_9am_court_deadline",
                    },
                    "needs": ["Get a cheap criminal consult and hope Roman forces Delgado to purge the list before Thursday"],
                    "intentions": "Walk down to the street garage and call a bail/criminal attorney friend from Henderson.",
                    "internal_monologue": "Saw his face when I said March sixteenth. Oh yeah, he forgot that one. Let him chase Delgado all afternoon while Claire Bennett listens to his own voice from Rio.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Professional armor locked tight walking into her executive compliance conference room.",
                    "whole_life_pressure": "Skimmed three hours of sleep checking every Sunday Annex receipt twice.",
                    "sensory_perceptions": {
                        "sight": "Glass conference table and Nadia Osei's grey compliance binder.",
                        "hearing": "Soft hum of executive floor air conditioning.",
                        "touch_and_kinesthetics": "Cool silk blouse lining under her charcoal blazer.",
                        "smell": "Lemon polish and black tea.",
                        "taste": "Mineral water.",
                    },
                    "triggered_memories": ["Passing five straight annual gaming host reviews without a single flag."],
                    "emotions": {
                        "surface_emotion": "polished_executive_composure",
                        "hidden_underlying_emotion": "subtle_unease_waiting_for_nadia_to_open_the_binder",
                    },
                    "needs": ["Close her Tuesday review cleanly and leave Velvet behind forever"],
                    "intentions": "Walk Nadia Osei through Devon Reyes's clean termination record.",
                    "internal_monologue": "Devon is fired, the memo is redacted, and Pacific Monthly stays off our carpet. Thirty minutes and I am clear.",
                    "offscreen_activity": "Steps into the Mirage executive compliance suite unaware Dante's Scottsdale attorney is preparing an anonymous gaming-board complaint citing ANX-ELV-04.",
                },
            ],
        },
        "screenplay_beat": {"script": s31},
        "player_handoff": {
            "active_dilemma": "Tarek flipped Dante's Miami buyer (Victor Delgado, Biscayne Apex Media, meeting Dante at 1:30 PM) but dropped a lethal bomb: Dante's PI just interviewed Rio runner Rafael Moura about an unlogged March 16, 2024 WhatsApp voice note. Meanwhile, your $14,000 lease exit clears before noon and Valeria's gaming compliance review is happening right now.",
            "prompt": "After clearing the $14,000 penthouse lease exit at the bank, you spot an urgent text from an off-Strip valet warning that Mirage compliance just flagged Valeria's Annex console. Do you walk into the Mirage executive lobby at 11:30 AM before facing Delgado at 1:30 PM?",
        },
    }
    beats.append((p31, b31))

    # =========================================================================
    # BEAT 32: Progressive Complication — Compliance Carpet, Glass Teeth
    # =========================================================================
    p32 = (
        "Time-skip two hours and twelve minutes to Tuesday 11:30 AM after wiring the $14,000 penthouse lease exit cleanly from Velvet's unfrozen account, leaving only $4,400 on the company books. "
        "Inside the hushed Mirage executive compliance lobby, Valeria steps out of a frosted-glass conference room beside internal investigator Nadia Osei, her face razor-still as Nadia walks toward the elevators. "
        "I wait until the elevator doors close behind Nadia, step up without offering a single smooth Strip apology, and hand Valeria a certified copy of Judge Castellano's morning order plus Tarek's courtroom statement naming Dante's Scottsdale shell: "
        "\"Dante hit your compliance board with ANX-ELV-zero-four this morning because you excluded his tables, Valeria. "
        "That paper in my hand is Judge Castellano's stamped order from an hour ago, plus the Clark County docket number where Tarek and Dante's Scottsdale bribery trail sits under oath. "
        "Hand it to Nadia Osei with my real name as an on-the-record witness if it saves your host license. No favor owed, no card back, just paying the debt from last night's voice memo.\""
    )
    s32 = "\n".join([
        "INT. MIRAGE EXECUTIVE COMPLIANCE LOBBY - LATE MORNING",
        "",
        "Muted cream carpet and frosted conference glass. NADIA OSEI (39), crisp in a dark navy jacket with a gaming-compliance badge clipped to her hip, shakes VALERIA's hand once, murmurs a clipped goodbye, and steps into the executive elevator. The doors glide shut. Valeria turns on her heel, stopping cold when she sees Roman standing calmly near the walnut credenza with a stamped court packet.",
        "",
        "ROMAN",
        f"Dante hit your compliance board with ANX-ELV-zero-four this morning because you excluded his tables, Valeria. That paper in my hand is Judge Castellano's stamped order from an hour ago, plus the Clark County docket number where Tarek and Dante's Scottsdale bribery trail sits under oath. Hand it to Nadia Osei with my real name as an on-the-record witness if it saves your host license. No favor owed, no card back, just paying the debt from last night's voice memo. {sc('W', 'object', 'obj_penthouse_lease_exit', 50, {'spatial_location': 'roman_banking_portal', 'functional_or_digital_state': '14000_penthouse_lease_exit_settled_velvet_balance_4400'}, 'Roman settles the $14,000 penthouse lease exit cleanly before confronting Valeria compliance crisis')}",
        "",
        "Valeria snatches the stamped court packet out of his fingers, her voice dropping into a lethal, quiet hiss.",
        "",
        "VALERIA",
        f"You have unbelievable nerve walking onto this carpet after I deleted your number, Halek. Do you know what Nadia Osei just handed me at ten-thirty? An anonymous gaming-board complaint stamped ten-fifteen, citing camera ANX-ELV-zero-four by exact serial code and claiming I traded guest surveillance for a press favor with a Manhattan writer. {sc('M', 'person_or_agent', 'npc_valeria', 75, {'location': 'mirage_compliance_lobby', 'emotional': 'cool_unsentimental_closure -> furious_cornered_sharpness', 'knowledge_gained': 'anonymous_gaming_complaint_cited_anx_elv_04_causing_72h_suspension'}, 'Dante retaliatory gaming-board complaint puts Valeria on 72-hour administrative suspension')}",
        "",
        "She flips straight to page two of Judge Castellano's stamped docket, eyes scanning fast across the Clark County seal.",
        "",
        "VALERIA",
        f"Seventy-two hours of administrative suspension while Nadia pulls every console audit back to August. Six years keeping this tower spotless, blown open because I did one favor for a man who suddenly grew a conscience on Sunday night. {sc('N', 'rule_or_effect', 'trg_surveillance_chain_gambit', 75, {'activation_status': 'active -> firing', 'intensity_level': 'dante_gaming_board_retaliation_triggers_72h_host_suspension'}, 'Chain-of-custody exposure erupts as Dante files anonymous gaming complaint targeting Valeria license', trigger_id='trg_surveillance_chain_gambit', targets=['npc_valeria', 'npc_hannah', 'npc_tarek'])}",
        "",
        "Valeria stops scanning on the court clerk's witness line, glancing sharply back up at Roman's plain suit.",
        "",
        "VALERIA",
        "Wait. You actually wrote your own full name and Vegas phone number onto a gaming-enforcement witness statement? You know Nevada Gaming Control pulls your Rio LLC tax filings the second you sign a witness sheet, don't you?",
        "",
        "She folds the stamped court packet neatly into her leather portfolio, the fury cooling one razor notch into hard, unsentimental appraisal.",
        "",
        "VALERIA",
        f"Nadia is back at her desk on floor twelve right now. This docket ties Dante's Scottsdale entity straight to an outside felony bribe, which kills his anonymous tip dead by tomorrow afternoon. Keep your heroic speech, Roman, I do not want it. {sc('M', 'person_or_agent', 'npc_valeria', 25, {'social_relational': 'accepts_roman_sworn_docket_to_clear_suspension_while_maintaining_hard_wall'}, 'Valeria takes Roman sworn court packet as primary ammunition for Nadia Osei')}",
        "",
        "She steps toward the glass compliance door, pausing half a second with one hand on the brushed steel handle.",
        "",
        "VALERIA",
        "And if you are walking into Victor Delgado's cafe at one-thirty with only four thousand dollars left in your company account, stop thinking like a guy who can out-talk a room. Delgado does not care about charm or court orders. He only cares who owns the billing server.",
    ])
    b32 = {
        "turn_metadata": {
            "beat_id": 32,
            "scene_title": "Compliance Carpet, Glass Teeth",
            "location_id": "loc_mirage_compliance_lobby",
            "in_world_timestamp": "2026-10-27T11:30:00Z",
            "in_world_day_label": "Tuesday, Oct 27, 2026 | 11:30 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 12 minutes",
            "calendar_check": "Advances +2h12m monotonically from Tuesday 2026-10-27T09:18:00Z to Tuesday 2026-10-27T11:30:00Z; spatial shift via bank wire to Mirage executive compliance lobby verified.",
            "why_cut_here": "Cuts on Valeria's sharp warning that Victor Delgado cannot be charmed or out-talked right before Roman heads to the 1:30 PM cafe confrontation with only $4,400 left in Velvet's account.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to hand Valeria sworn court ammunition so Dante's retaliation doesn't destroy her license; Valeria wants her 72-hour suspension cleared without owing Roman a single favor.",
                    "what_if_they_fail": "Valeria loses her six-year gaming host license over an anonymous tip; Roman walks blind into Delgado's 1:30 PM trap.",
                    "why_now": "Nadia Osei just issued Valeria's 72-hour suspension at 11:20 AM and sits upstairs on floor twelve reviewing logs right now.",
                },
                "value_charge_flip": "Valeria's clean exit: + -> dragged into 72-hour suspension, then handed real legal counter-ammunition at Roman's own regulatory cost",
                "active_opposition_and_clock": "72-hour Mirage compliance audit; 2 hours until the 1:30 PM Delgado/Dante meeting; Dante preparing the Rio voice-memo drop to New York.",
                "someone_behaves_badly": "Valeria snaps at Roman with unfiltered anger over her suspension, refusing to thank him warmly even as she takes his court packet.",
            },
            "core_problem": "IS: Doing the right thing on Monday noon got Valeria targeted by Dante's anonymous gaming complaint. SHOULD: Valeria insists survival in Vegas belongs only to people who never expose their own flank.",
            "pressure_and_dilemma": "Put his own name onto a Nevada Gaming Control witness sheet (inviting regulatory scrutiny onto his old LLCs) to save Valeria's license, OR let Valeria absorb the hit alone after she warned him about Miami.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Roman drains Velvet down to $4,400 paying the lease cleanly and takes personal regulatory risk without asking for a VIP privilege back.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "The anonymous gaming tip specifically accused Valeria of trading surveillance for press silence, testing the diner agreement under compliance fire.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "firing",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Fires at peak tension as Dante weaponizes ANX-ELV-04 against Valeria's gaming license; Roman's sworn Clark County docket gives Valeria a counter-weapon.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Hannah has just landed in San Francisco; neither Valeria nor Hannah knows Dante is emailing Rafael Moura's voice note to Claire this afternoon.",
                },
                {
                    "trigger_id": "trg_perjury_sanctions_vise",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "The sworn Clark County order created by Tarek's perjury now doubles as Valeria's defense against Dante's compliance ambush.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Nadia Osei placed her on 72-hour suspension over an anonymous 10:15 AM complaint naming ANX-ELV-04", "Roman gave her Judge Castellano's stamped docket and put his own name on a witness sheet"],
                    "falsely_believes": ["Roman might still try to talk Victor Delgado down with smooth Vegas leverage at 1:30 PM"],
                    "hides": ["Reluctant respect that Roman put his own regulatory neck out with zero ask in return"],
                    "must_not_know": ["About Rafael Moura's March 16 Rio voice memo"],
                    "nested_tom": ["Valeria believes Nadia Osei thinks the anonymous tip might point to an inside host cover-up until she reads the Clark County bribery docket."],
                },
                "npc_nadia_osei": {
                    "knows": ["An anonymous Scottsdale-routed tip cited ANX-ELV-04 at 10:15 AM", "Valeria terminated Devon Reyes Monday morning for unauthorized export"],
                    "falsely_believes": ["The tipster might be an aggrieved internal staffer rather than the outside briber"],
                    "hides": ["Suspicion that the exact serial code implies either a leak or an outside buyer retaliating"],
                    "must_not_know": ["About Hannah Cole's Pacific Monthly draft or Dennis"],
                    "nested_tom": ["Nadia believes Valeria is holding back who the outside guest was."],
                },
                "npc_dante": {
                    "knows": ["Victor Delgado arrived at the off-Strip hotel and just ran an automated corporate email-matching scrape on the 184 Velvet alumni"],
                    "falsely_believes": ["Valeria is paralyzed by his 10:15 AM gaming complaint"],
                    "hides": ["Ready to send Rafael Moura's 16-second voice memo to Claire Bennett at 2:00 PM"],
                    "must_not_know": ["Roman just handed Nadia Osei's target a stamped Clark County court order naming Dante's Scottsdale shell"],
                    "nested_tom": ["Dante believes Roman has zero idea what Delgado's scraper pulled on Dennis."],
                },
            },
            "cause_and_effect": "Beat 31 courthouse intel -> Because Roman settles the $14,000 lease cleanly and brings the stamped perjury docket straight to Mirage compliance, Valeria gets real legal ammunition against Dante's 72-hour suspension -> Valeria warns Roman bluntly that charm will fail completely against Victor Delgado at 1:30 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Thank Roman warmly and team up with him as a loyal sidekick to ambush Delgado.",
                    "original_chosen_reaction": "Snap at him in cold anger over her 72-hour suspension, audit the real personal risk he just absorbed on the witness sheet, take the legal paper strictly for her own survival, and drop one unsentimental tactical warning before closing the door.",
                    "new_light_reframe": "Preserves Valeria's fierce hard invariant (her license comes first) while making Roman's selfless witness signature genuinely costly.",
                    "voice_fingerprint_check": "Sharp Vegas hospitality-executive cadence ('keeping this tower spotless', 'console audit back to August', 'who owns the billing server').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Registering Valeria's last line ('who owns the billing server') as a quiet clue even while the $4,400 balance sits heavy in his pocket.",
                    "whole_life_pressure": "Only $4,400 left in Velvet's account and roughly $9,700 in personal checking; penthouse keys due by 7:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Frosted glass compliance door swinging closed behind Valeria's crisp blazer.",
                        "hearing": "Soft elevator chime from the floor Nadia Osei just descended to.",
                        "touch_and_kinesthetics": "Empty hands after giving away the stamped docket; cool air conditioning against his wrists.",
                        "smell": "Fresh-cut white lilies on the executive credenza.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Sitting in Valeria's back office Saturday night when every sentence between them had a price tag attached."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_calm",
                        "hidden_underlying_emotion": "sharp_tension_heading_into_the_130pm_cafe_with_almost_no_cash_leverage",
                    },
                    "needs": ["Confront Victor Delgado and Dante at 1:30 PM and learn what Delgado plans for the alumni CSV"],
                    "intentions": "Awaiting player move for the 1:30 PM atrium cafe.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Hard invariant guarding her gaming license overrides gratitude, yet Roman signing a Nevada Gaming witness line cracks her cynicism slightly.",
                    "whole_life_pressure": "Three high-roller weekend arrivals waiting for confirmation while her host email is temporarily locked.",
                    "sensory_perceptions": {
                        "sight": "Roman's clean signature on the Clark County witness sheet.",
                        "hearing": "Soft click of the steel handle into the frosted door.",
                        "touch_and_kinesthetics": "Stiff leather portfolio pressed tight under her forearm.",
                        "smell": "Subtle citrus sanitizer and paper ink.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Watching two old Strip hosts lose their badges over far smaller camera breaches back in 2022."],
                    "emotions": {
                        "surface_emotion": "cool_unsentimental_edge",
                        "hidden_underlying_emotion": "sharp_relief_that_the_court_docket_gives_nadia_proof_of_outside_retaliation",
                    },
                    "needs": ["Put the Clark County docket on Nadia Osei's desk immediately and turn Nevada Gaming Enforcement onto Dante's Scottsdale LLC"],
                    "intentions": "Walk straight back to floor twelve and hand Nadia the stamped court packet.",
                    "internal_monologue": "Putting his own name on a gaming-board witness sheet with Rio still floating behind him is either crazy or finally honest. Either way, Dante Morales just signed his own Scottsdale death warrant.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "Treats human loneliness strictly as high-margin lead data; zero emotional stake in Vegas rivalries.",
                    "whole_life_pressure": "Evening flight back to Miami at 8:40 PM; checking Brickell office ad-spend dashboards on his iPad.",
                    "sensory_perceptions": {
                        "sight": "Green match-rate bar reading '42 Corporate Domains Verified' on his sleek tablet.",
                        "hearing": "Espresso steam hissing across the sunlit hotel atrium.",
                        "touch_and_kinesthetics": "Smooth linen blazer cuff resting on cool marble.",
                        "smell": "Roasted espresso and expensive citrus cologne.",
                        "taste": "Double macchiato.",
                    },
                    "triggered_memories": ["Buying a bankrupt crypto-seminar email list in Fort Lauderdale and tripling his return inside forty-eight hours."],
                    "emotions": {
                        "surface_emotion": "breezy_commercial_satisfaction",
                        "hidden_underlying_emotion": "mild_amusement_at_dante_petty_grudge",
                    },
                    "needs": ["Verify the Velvet alumni list's commercial yield and queue Wednesday's 9:00 AM drip launch"],
                    "intentions": "Sit down with Dante at 1:30 PM and review the high-income Silicon Valley engineering leads.",
                    "internal_monologue": "Forty-two verified tech and finance domains out of one hundred eighty-four names. Nine grand was robbery. Even if Halek shows up barking about lawyers, he is going to pay double to keep these engineers quiet.",
                    "offscreen_activity": "Finishes enriching the mirrored Velvet alumni CSV with corporate LinkedIn matches—exposing Dennis's real name and San Jose semiconductor employer—and queues a 9:00 AM Wednesday AWS SES launch.",
                },
            ],
        },
        "screenplay_beat": {"script": s32},
        "player_handoff": {
            "active_dilemma": "You settled the $14,000 lease exit cleanly (leaving $4,400 in Velvet's account) and gave Valeria sworn court proof to fight Dante's retaliatory 72-hour compliance suspension. Now it is nearly 1:30 PM and Victor Delgado sits with Dante at the off-Strip atrium cafe holding all 184 alumni profiles.",
            "prompt": "When you walk up to Victor Delgado and Dante Morales at 1:30 PM with Judge Castellano's CSV recall order in hand, how do you confront a Miami lead broker who cannot be charmed?",
        },
    }
    beats.append((p32, b32))

    # =========================================================================
    # BEAT 33: Midpoint — Nine Thousand Dollars of Strangers
    # =========================================================================
    p33 = (
        "Time-skip two hours and five minutes to Tuesday 1:35 PM inside the sunlit off-Strip atrium cafe across from the Wynn. "
        "Victor Delgado sits crisp in an oatmeal linen jacket beside Dante Morales, both men leaning over an iPad showing a green email-validation dashboard. "
        "I walk straight to their marble bistro table without theatrical swagger, lay Judge Castellano's stamped CSV recall order squarely beside Delgado's espresso cup, and keep my voice flat and precise: "
        "\"Mr. Delgado, you bought a stolen Nevada customer database for nine thousand cash from a broker facing felony bribery referral before the gaming board. "
        "That stamped Clark County order mandates sworn recall of every Velvet Bootcamp record by Thursday morning. "
        "Email a single one of those hundred and eighty-four men tomorrow and you are not running a lifestyle funnel, you are knowingly trafficking stolen commercial data across state lines. "
        "Hand over a signed purge log right now, take your nine-thousand-dollar refund out of Dante's pocket, and fly back to Brickell clean.\""
    )
    s33 = "\n".join([
        "INT. OFF-STRIP HOTEL ATRIUM CAFE - AFTERNOON",
        "",
        "Afternoon sunlight drops through soaring glass skylights onto marble café tables and potted palms. VICTOR DELGADO (41), tailored oatmeal linen blazer, scrolls calmly down a bright iPad dashboard beside DANTE MORALES (38), who nurses an iced espresso in sunglasses. Roman stops at the edge of the marble and sets Judge Castellano's stamped court order cleanly beside Delgado's saucer.",
        "",
        "ROMAN",
        f"Mr. Delgado, you bought a stolen Nevada customer database for nine thousand cash from a broker facing felony bribery referral before the gaming board. That stamped Clark County order mandates sworn recall of every Velvet Bootcamp record by Thursday morning. Email a single one of those hundred and eighty-four men tomorrow and you are not running a lifestyle funnel, you are knowingly trafficking stolen commercial data across state lines. Hand over a signed purge log right now, take your nine-thousand-dollar refund out of Dante's pocket, and fly back to Brickell clean. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'off_strip_atrium_cafe'}, 'Roman serves Judge Castellano recall order directly on Victor Delgado and Dante')}",
        "",
        "Delgado doesn't flinch or touch the paper. He sets his espresso spoon neatly beside the saucer and offers Roman an effortless, polished broker smile.",
        "",
        "DELGADO",
        f"Roman Halek. Honestly, I liked your twenty twenty-three keynote tape better than this earnest courtroom act. You know why your little Clark County order means nothing to Biscayne Apex Media? Because my entity isn't named on that sheet, and my Wyoming holding company bought an anonymized marketing lead file in good faith. {sc('M', 'person_or_agent', 'npc_delgado', 50, {'location': 'off_strip_atrium_cafe', 'emotional': 'breezy_commercial_satisfaction -> predatory_corporate_poise'}, 'Victor Delgado shrugs off Roman court order using shell-entity insulation')}",
        "",
        "He rotates the glowing iPad screen smoothly toward Roman, tapping a single highlighted row near the top of the table.",
        "",
        "DELGADO",
        f"Even better, my validation engine already ran a clean corporate-domain match at noon. Forty-two verified Silicon Valley and finance employers out of one hundred eighty-four buyers. Look at line seven: Dennis Park, senior systems engineer in San Jose, corporate LinkedIn domain confirmed. Imagine how excited his human-resources desk gets at nine a.m. tomorrow when our Velvet Alumni VIP Reboot lands right beside his work profile. {sc('W', 'object', 'obj_alumni_csv_miami', 75, {'spatial_location': 'delgado_brickell_cloud_and_ipad', 'functional_or_digital_state': 'enriched_42_corporate_domains_including_dennis_employer_queued_for_wed_9am'}, 'Delgado scraper links Dennis real full name and San Jose employer ahead of Wednesday 9 AM launch')}",
        "",
        "Delgado folds his hands smoothly over the iPad edge, eyes completely devoid of anger or heat.",
        "",
        "DELGADO",
        f"You want me to kill the nine a.m. queue and scrub Dennis plus his hundred and eighty-three friends? Simple math, Halek. Wire sixteen thousand dollars to Biscayne Apex before five p.m. today and record one clean thirty-second endorsement clip introducing my Miami coaching roster to your old list. Otherwise nine a.m. runs right on schedule. {sc('N', 'rule_or_effect', 'trg_perjury_sanctions_vise', 50, {'activation_status': 'active -> firing', 'intensity_level': 'delgado_demands_16000_plus_shill_endorsement_by_5pm_or_dennis_employer_burns_wed_9am'}, 'Delgado weaponizes Dennis real employer to extort $16,000 and an endorsement from Roman', trigger_id='trg_perjury_sanctions_vise', targets=['npc_tarek', 'npc_dante', 'npc_dennis'])}",
        "",
        "Dante tilts his sunglasses down half an inch, smiling smoothly across the marble as Roman's phone buzzes sharply inside his suit pocket.",
        "",
        "DANTE",
        f"Oh, and before you start counting your four thousand dollars left at the bank, Roman, answer your phone. My investigator just forwarded Rafael Moura's March sixteenth WhatsApp voice note from Rio straight to Claire Bennett in Manhattan. Have a great afternoon. {sc('N', 'rule_or_effect', 'trg_consent_alias_protocol', 50, {'activation_status': 'active -> firing', 'intensity_level': 'dennis_full_name_and_san_jose_employer_exposed_in_miami_queue'}, 'Delgado corporate scraper breaches the spirit of Dennis privacy shield outside Pacific Monthly', trigger_id='trg_consent_alias_protocol', targets=['npc_hannah', 'npc_dennis', 'npc_valeria'])}",
        "",
        "Roman's phone lights up on the marble with an urgent Manhattan number: CLAIRE BENNETT - PACIFIC MONTHLY.",
    ])
    b33 = {
        "turn_metadata": {
            "beat_id": 33,
            "scene_title": "Nine Thousand Dollars of Strangers",
            "location_id": "loc_wynn_esplanade_cafe",
            "in_world_timestamp": "2026-10-27T13:35:00Z",
            "in_world_day_label": "Tuesday, Oct 27, 2026 | 1:35 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 5 minutes",
            "calendar_check": "Advances +2h05m monotonically from Tuesday 2026-10-27T11:30:00Z to Tuesday 2026-10-27T13:35:00Z; spatial shift to off-Strip hotel atrium cafe verified.",
            "why_cut_here": "Cuts at the exact double-blow midpoint: Delgado reveals Dennis's real name and employer queued for 9:00 AM Wednesday while Claire Bennett's Manhattan line lights up Roman's phone over Rio.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Delgado to purge the stolen Velvet CSV under Judge Castellano's order; Delgado wants $16,000 plus a 30-second Miami endorsement by 5:00 PM.",
                    "what_if_they_fail": "At 9:00 AM Wednesday Delgado blasts 184 alumni including Dennis's real San Jose employer, while Claire Bennett invokes the Rio firewall.",
                    "why_now": "Delgado's validation scraper already ran at noon, his 5:00 PM ultimatum is ticking, and Claire Bennett is calling right now.",
                },
                "value_charge_flip": "Roman's legal initiative: + -> shattered across two fronts simultaneously (Miami extortion + Manhattan Rio call)",
                "active_opposition_and_clock": "5:00 PM Delgado extortion deadline; 9:00 AM Wednesday alumni drip launch; Claire Bennett calling immediately over Rafael Moura's voice memo.",
                "someone_behaves_badly": "Victor Delgado casually flashes Dennis's real name and semiconductor employer like an ad metric, turning human dignity into a $16,000 ransom.",
            },
            "core_problem": "IS: Roman's legal pressure and personal integrity cannot intimidate a shameless Miami broker who already scraped Dennis's employer. SHOULD: Roman thought exposing Tarek in court would close Velvet cleanly, yet his old world's machinery is far bigger than one rival.",
            "pressure_and_dilemma": "Roman does not even have $16,000 left without liquidating everything, and recording a Miami shill video destroys every ounce of integrity he rebuilt—yet refusing leaves Dennis exposed at 9:00 AM while Claire Bennett calls over Rio.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Delgado functions as the sleek corporate mirror of what Roman's old Velvet persona used to monetize.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Even with Pacific Monthly escrow locked, Delgado's corporate domain scraper exposes Dennis's real full name and employer directly.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "active_latent",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Dante remains unaware Roman already handed Valeria's compliance investigator the sworn court docket tying Dante's Scottsdale shell to the bribe.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Claire Bennett's incoming Manhattan call signals that Rafael Moura's March 16 voice memo just struck the Dual-Byline Firewall.",
                },
                {
                    "trigger_id": "trg_perjury_sanctions_vise",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "Delgado's Wyoming shell dodge blocks simple courtroom intimidation and turns Dennis's privacy into an extortion lever.",
                },
            ],
            "who_knows_what": {
                "npc_delgado": {
                    "knows": ["Matched 42 corporate domains including Dennis Park in San Jose", "Roman only has roughly $4,400 left in Velvet's account per Dante's guess"],
                    "falsely_believes": ["Roman will either cave and cut the endorsement video or stall in court long enough for Wednesday's 9:00 AM blast to convert"],
                    "hides": ["That his AWS SES mailer is running on a grey-market rented marketing relay vulnerable to coordinated NRS 603A abuse flags"],
                    "must_not_know": ["That Dennis is a senior systems engineer capable of auditing his mail headers directly"],
                    "nested_tom": ["Delgado believes Roman thinks he can keep Dennis in the dark and fix this privately like a Vegas fixer."],
                },
                "npc_dante": {
                    "knows": ["His PI sent Rafael Moura's March 16 voice memo and unpaid $6,500 IOU to Claire Bennett twenty minutes ago"],
                    "falsely_believes": ["Valeria is still pinned down by his anonymous gaming-board complaint"],
                    "hides": ["Quiet glee at watching Roman's Manhattan protection collapse in real time"],
                    "must_not_know": ["Nadia Osei is already examining Judge Castellano's docket linking Apex Hospitality Scottsdale to Devon Reyes's bribe"],
                    "nested_tom": ["Dante believes Claire will pull Hannah's byline before dinner."],
                },
                "npc_claire": {
                    "knows": ["Just received an unedited 16-second March 16, 2024 WhatsApp voice memo of Roman plus a $6,500 cash IOU from Rafael Moura"],
                    "falsely_believes": ["Roman may have deliberately scrubbed this embarrassing voice note and cash debt before Monday's 7:45 AM upload"],
                    "hides": ["Genuine frustration because she had just signed off on Hannah's probation settlement"],
                    "must_not_know": ["About Victor Delgado's $16,000 extortion demand in Vegas"],
                    "nested_tom": ["Claire believes Hannah needs to hear this audio live beside Roman so there is zero room for off-record cover."],
                },
            },
            "cause_and_effect": "Beat 32 Valeria warning -> Because Roman tries to lean on Judge Castellano's order against Victor Delgado, Delgado reveals he already scraped Dennis's real employer and demands $16,000 plus a shill endorsement while Dante confirms Claire Bennett just received Rafael Moura's Rio audio -> Roman's strategy hits a brick wall across two cities at once.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_delgado",
                    "obvious_cliche_reaction": "Growl like a movie mobster or cave immediately when threatened with federal prosecutors.",
                    "original_chosen_reaction": "Stay impeccably polite, cite Wyoming shell insulation, display Dennis's real corporate match calmly like a sales metric, and quote a cold $16,000-plus-endorsement price.",
                    "new_light_reframe": "Makes Delgado chilling precisely because he operates like a slick modern growth-hacker rather than a cartoon villain.",
                    "voice_fingerprint_check": "South Beach digital-marketer cadence ('validation engine', 'anonymized marketing lead file', 'Simple math, Halek').",
                },
                {
                    "character_id": "npc_dante",
                    "obvious_cliche_reaction": "Monologue angrily about revenge for Monday noon.",
                    "original_chosen_reaction": "Deliver two breezy sentences pointing at Roman's ringing phone and let Claire Bennett's Manhattan caller ID do the real damage.",
                    "new_light_reframe": "Maximizes sting by letting Roman's own 2024 voice carry the ambush.",
                    "voice_fingerprint_check": "Bloodless Vegas promoter economy ('answer your phone', 'Have a great afternoon').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Dennis's full name on Delgado's screen triggers an acute urge to absorb the hit secretly, colliding directly with the ringing Manhattan call.",
                    "whole_life_pressure": "Does not have $16,000 liquid anywhere; phone buzzing relentlessly on the marble.",
                    "sensory_perceptions": {
                        "sight": "Dennis's real name glowing on line seven of Delgado's iPad; 'CLAIRE BENNETT - PACIFIC MONTHLY' flashing on his phone screen.",
                        "hearing": "Bright hiss of the cafe espresso bar and Delgado's smooth spoon clink.",
                        "touch_and_kinesthetics": "Warm glass tabletop under his fingertips; sudden stillness across his shoulders.",
                        "smell": "Espresso roast and sharp citrus cologne.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Looking across a diner table Saturday night watching Dennis trust him not to treat him like a mark."],
                    "emotions": {
                        "surface_emotion": "stone_cold_self_possession",
                        "hidden_underlying_emotion": "sharp_sickening_realization_that_neither_charm_nor_court_orders_can_stop_both_fires_at_once",
                    },
                    "needs": ["Walk away from Delgado's table without making a panicked concession and answer Claire Bennett's call immediately"],
                    "intentions": "Awaiting player move for the Manhattan-San Francisco conference call.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine amusement watching a former Vegas pickup king try to play Boy Scout against basic direct-response leverage.",
                    "whole_life_pressure": "Checking his Uber to Harry Reid Airport for an evening return to Miami.",
                    "sensory_perceptions": {
                        "sight": "Roman's eyes locking onto line seven before his phone rings.",
                        "hearing": "Low vibration of Roman's phone buzzing across marble.",
                        "touch_and_kinesthetics": "Crisp cool linen across his forearms.",
                        "smell": "Fresh pastries and dark espresso.",
                        "taste": "Rich macchiato.",
                    },
                    "triggered_memories": ["Closing a $25,000 list-suppression buyout in Tampa two years ago against a panicked self-help guru."],
                    "emotions": {
                        "surface_emotion": "relaxed_amused_control",
                        "hidden_underlying_emotion": "mild_contempt_for_men_who_try_to_grow_morals_after_taking_the_money",
                    },
                    "needs": ["Collect either $16,000 plus a killer endorsement clip or launch Wednesday's 9:00 AM campaign cleanly"],
                    "intentions": "Finish his espresso and let Roman sweat through Claire Bennett's call.",
                    "internal_monologue": "Line seven landed right between his ribs. He does not have sixteen grand sitting around, which means by five o'clock he is either filming my Miami promo or watching his engineer student explain a pickup bootcamp to HR.",
                },
                {
                    "character_id": "npc_dante",
                    "entity_type": "human",
                    "unconscious_effects": "Deep vindictive pleasure watching Roman's past Rio voice detonate right when Roman thought Monday cleared him.",
                    "whole_life_pressure": "Waiting on his Scottsdale lawyer to confirm the anonymous gaming complaint triggered Valeria's suspension.",
                    "sensory_perceptions": {
                        "sight": "Claire Bennett's name glowing on Roman's phone face-up on the table.",
                        "hearing": "Quiet chime of atrium glass elevators.",
                        "touch_and_kinesthetics": "Cold glass of iced espresso in his palm.",
                        "smell": "Coffee and hotel orchids.",
                        "taste": "Sweetened cold brew.",
                    },
                    "triggered_memories": ["Valeria telling him on the Mirage terrace his Scottsdale shell was permanently banned from the Strip."],
                    "emotions": {
                        "surface_emotion": "effortless_mocking_ease",
                        "hidden_underlying_emotion": "sharp_triumph_at_striking_hannah_and_roman_together",
                    },
                    "needs": ["Watch Roman fold before dinner and keep his own Scottsdale LLC insulated"],
                    "intentions": "Toast Delgado once Roman walks out of the cafe.",
                    "internal_monologue": "Go ahead, Roman, explain sixteen seconds of your own drunk Rio voice to Manhattan. Let's see how long that Noe Valley romance survives reality.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Just dropped her suitcase inside her Noe Valley apartment when Claire's urgent three-way bridge alert hits her laptop.",
                    "whole_life_pressure": "Wet rain jacket still draped over her kitchen chair; unpacked notebook beside her phone.",
                    "sensory_perceptions": {
                        "sight": "Grey San Francisco mist outside her bay window; Claire's 'URGENT ETHICS HOLD' subject line.",
                        "hearing": "Soft click of her kitchen radiator warming up.",
                        "touch_and_kinesthetics": "Cold ceramic mug in her hands.",
                        "smell": "Damp eucalyptus from 24th Street.",
                        "taste": "Plain black tea.",
                    },
                    "triggered_memories": ["Roman looking her dead in the eye Monday at 6:52 AM swearing every ugly piece of Rio was already on that drive."],
                    "emotions": {
                        "surface_emotion": "focused_braced_alarm",
                        "hidden_underlying_emotion": "sharp_dread_that_she_trusted_a_man_who_still_kept_one_card_up_his_sleeve",
                    },
                    "needs": ["Hear the Rio file Claire just received directly with Roman on the line"],
                    "intentions": "Join Claire's three-way conference line without softening a single question.",
                    "internal_monologue": "Please let it be a forgery or an old draft from Sunday. Because if Roman actually held back an unpaid Rio receipt after Monday morning, I am going to look like the biggest fool in New York.",
                    "offscreen_activity": "Logs into Claire Bennett's Manhattan ethics conference bridge from her Noe Valley kitchen table as Claire dials Roman.",
                },
            ],
        },
        "screenplay_beat": {"script": s33},
        "player_handoff": {
            "active_dilemma": "Victor Delgado holds Dennis's real full name and San Jose employer queued for a 9:00 AM Wednesday blast unless you pay $16,000 and record a Miami endorsement by 5:00 PM—and right now Claire Bennett is calling from Manhattan with Rafael Moura's March 16, 2024 Rio voice note.",
            "prompt": "Two and a half hours later, sitting alone in the same off-Strip diner booth on speaker with Claire Bennett in Manhattan and Hannah in San Francisco as Claire plays the sixteen-second Rio voice memo, how do you face an ugly piece of your own past you genuinely failed to upload?",
        },
    }
    beats.append((p33, b33))

    # =========================================================================
    # BEAT 34: Major Act II Reversal — The Sixteen-Second Voice Note (Plants Trigger #2)
    # =========================================================================
    p34 = (
        "Time-skip two hours and thirty-five minutes to Tuesday 4:10 PM inside the quiet off-Strip diner booth where I first met Hannah's recorder on Saturday night. "
        "My phone sits flat on the pale Formica on speaker, bridged live between Claire Bennett in Manhattan and Hannah Cole in San Francisco. "
        "Claire has just finished playing Rafael Moura's sixteen-second March 16, 2024 WhatsApp voice memo—my own unmistakable drunken 2024 voice laughing about keeping lonely tech guys paying four grand a head and promising Moura sixty-five hundred cash off the books—alongside Moura's unpaid IOU screenshot. "
        "For forty brutal seconds I sit completely silent on the line, catching the old Vegas reflex to minimize it as promoter banter and crushing it dead before I speak: "
        "\"That is my voice, Claire. March sixteenth, twenty twenty-four, three in the morning outside a club in Rio, and I never logged that sixty-five-hundred-dollar cash promise inside Velvet's accounting folder because I paid half my shame off-books and walked away from the rest. "
        "I am not calling it doctored and I am not blaming Tarek or Dante. Tell me plainly what your firewall requires of me before you touch Dennis's escrow or Hannah's byline.\""
    )
    s34 = "\n".join([
        "INT. OFF-STRIP DINER BOOTH - LATE AFTERNOON",
        "",
        "Low desert sun slants across cracked vinyl and pale Formica. An untouched mug of diner coffee cools beside Roman's phone on speaker. The tinny echo of a 2024 WhatsApp voice memo fades into forty agonizing seconds of dead air across three cities before Roman leans forward, palms flat on the laminate.",
        "",
        "ROMAN",
        f"That is my voice, Claire. March sixteenth, twenty twenty-four, three in the morning outside a club in Rio, and I never logged that sixty-five-hundred-dollar cash promise inside Velvet's accounting folder because I paid half my shame off-books and walked away from the rest. I am not calling it doctored and I am not blaming Tarek or Dante. Tell me plainly what your firewall requires of me before you touch Dennis's escrow or Hannah's byline. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'vegas_diner_booth', 'emotional': 'stone_cold_self_possession -> stripped_raw_accountability'}, 'Roman admits authenticity of the March 16 Rio voice memo and unpaid $6,500 promise with zero spin')}",
        "",
        "CLAIRE (V.O.) cuts across the speaker, clipped, clinical, and completely devoid of sympathy.",
        "",
        "CLAIRE (V.O.)",
        f"Appreciate the honesty forty-eight hours too late, Mr. Halek. Under Monday morning's Dual-Byline Firewall, you certified your seven-forty-five Rio upload was complete. An unlogged six-thousand-five-hundred-dollar promoter debt plus audio of you mocking lonely engineers constitutes a material omission. Effective immediately, Hannah's co-byline is placed on thirty-six-hour suspension pending full archive transfer to metro reporter Samira Patel. {sc('M', 'person_or_agent', 'npc_claire', 75, {'emotional': 'sharp_evaluating_skepticism -> icy_institutional_enforcement', 'knowledge_gained': 'roman_authenticated_unlogged_march_16_rio_voice_memo_and_6500_debt'}, 'Claire Bennett suspends Hannah co-byline under the Dual-Byline Firewall')}",
        "",
        "Paper rustles crisply over the Manhattan line.",
        "",
        "CLAIRE (V.O.)",
        f"There is exactly one way Dennis's raw tape stays locked in escrow and Hannah keeps her credit on this feature. Tomorrow at eleven a.m., you sit for a ninety-minute unedited verification interview with Samira Patel on the record, zero topics off-limits. Second, you settle Rafael Moura's verified claim transparently with zero non-disclosure agreement. Try slipping Moura a gag clause, and Samira takes the entire raw archive at noon Thursday. {sc('N', 'rule_or_effect', 'trg_rio_omission_detonator', 100, {'name': 'The Unlogged Rio Tape Clause', 'targets': ['npc_claire', 'npc_hannah', 'npc_dante'], 'condition': 'Dante PI delivers Roman authentic March 16 2024 WhatsApp voice memo and unpaid $6,500 Rafael Moura IOU to Claire Bennett, triggering a 36-hour suspension of Hannah co-byline and threatened reassignment to Samira Patel unless Roman submits to a hostile 90-minute on-record interview and pays Moura transparently with zero NDA.', 'exceptions': ['Voids immediately if Roman attaches a gag clause or NDA to Moura settlement', 'Hannah personal trust remains frozen independently of Claire institutional ruling'], 'hard_invariants': ['Claire Bennett will never waive an ethics breach to spare Hannah feelings', 'Hannah refuses to defend Roman blindly when primary audio contradicts his Monday promise'], 'intensity_driver': '36h_byline_suspension_and_samira_patel_takeover_armed', 'cooldown_or_timer_hours': 36.0, 'activation_status': 'active'}, 'Claire invokes the Dual-Byline Firewall breach and plants the 36-hour Rio omission ultimatum', trigger_id='trg_rio_omission_detonator', targets=['npc_claire', 'npc_hannah', 'npc_dante'])}",
        "",
        "Claire clicks off the bridge with a sharp beep, leaving only San Francisco static humming across the Formica booth.",
        "",
        "HANNAH (V.O.)",
        f"Still on the line, Roman. And I am not asking as a Pacific Monthly reporter right now. You looked me in the eye Monday morning at six-fifty-two and swore not a single page of Rio was held back. Now tell me why you stayed quiet for forty full seconds just now before admitting your own voice. {sc('M', 'person_or_agent', 'npc_hannah', 75, {'location': 'noe_valley_apartment', 'emotional': 'crisp_protective_clarity -> iced_betrayed_distance', 'knowledge_gained': 'roman_had_unlogged_march_16_rio_voice_memo_mocking_lonely_engineers'}, 'Hannah trust cracks sharply hearing the 2024 Rio audio and Roman forty-second silence')}",
        "",
        "Her voice drops quieter over the wire, razor-edged and bruised beneath the composure.",
        "",
        "HANNAH (V.O.)",
        f"Did you genuinely forget a six-thousand-five-hundred-dollar cash promise, Roman, or did you look at my face Monday morning and gamble I would never find it? Don't give me a speech right now. Handle Samira Patel tomorrow, pay Moura in daylight, and do not get on a plane to San Francisco until you know whether you can answer that without blinking. {sc('N', 'rule_or_effect', 'trg_hannah_tell_tracker', 75, {'activation_status': 'suppressed -> active', 'intensity_level': 'reactivated_hard_by_march_16_rio_omission_and_forty_second_silence'}, 'Hannah routine detector snaps back online after the unlogged Rio audio hits Manhattan', trigger_id='trg_hannah_tell_tracker', targets=['npc_hannah'])}",
        "",
        "The San Francisco line disconnects cleanly. On the screen beneath it sits Victor Delgado's countdown text: FIFTY MINUTES UNTIL FIVE P.M. WIRE CUTOFF.",
    ])
    b34 = {
        "turn_metadata": {
            "beat_id": 34,
            "scene_title": "The Sixteen-Second Voice Note",
            "location_id": "loc_vegas_diner_booth",
            "in_world_timestamp": "2026-10-27T16:10:00Z",
            "in_world_day_label": "Tuesday, Oct 27, 2026 | 4:10 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances +2h35m monotonically from Tuesday 2026-10-27T13:35:00Z to Tuesday 2026-10-27T16:10:00Z; spatial shift to off-Strip diner booth verified.",
            "why_cut_here": "Cuts at the Act II nadir: Claire suspends Hannah's byline for 36 hours, Hannah hangs up with trust cracked and her tell-tracker snapped back online, and Delgado's 5:00 PM wire deadline sits fifty minutes away.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire wants institutional integrity via Samira Patel's hostile audit and a no-NDA Moura settlement; Hannah wants to know whether Roman lied to her Monday morning; Roman wants to protect Hannah's career and Dennis's escrow without retreating into spin.",
                    "what_if_they_fail": "Hannah loses the feature to Samira Patel, Dennis's raw file reopens, Roman's trust with Hannah dies permanently, and Delgado blasts Dennis's employer at 9:00 AM.",
                    "why_now": "36-hour byline suspension just started, Samira Patel's interview is set for 11:00 AM tomorrow, and Delgado's 5:00 PM cutoff is fifty minutes away.",
                },
                "value_charge_flip": "hard-won trust & editorial safety: + -> shattered on all fronts simultaneously",
                "active_opposition_and_clock": "50 minutes to Delgado's 5:00 PM extortion deadline; 18h 50m to Samira Patel's 11:00 AM hostile interrogation; 36-hour byline suspension clock.",
                "someone_behaves_badly": "Hannah refuses to let Roman soothe her over the phone, cutting the call cold after confronting his forty-second silence.",
            },
            "core_problem": "IS: Roman's genuine 2024 cynicism just collided head-on with the man he is trying to become—and his own forty-second hesitation proved how close the old Vegas reflexes still sit. SHOULD: Real redemption cannot be negotiated with cleverness; it has to be paid in cash, dignity, and daylight.",
            "pressure_and_dilemma": "Roman has roughly $9,700 in personal checking plus $4,400 in Velvet—paying Moura $6,500 with zero NDA leaves him completely unable to pay Delgado's $16,000 ransom, forcing him to choose whether to collapse or finally treat Dennis as an adult ally.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Roman's own 2024 words mocking lonely engineers collide devastatingly with Dennis's dignity.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis is now squeezed from both sides: Samira Patel's archive review in New York and Victor Delgado's 9:00 AM Miami launch.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "active_latent",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Nadia Osei is verifying Roman's sworn Clark County docket offscreen while Roman absorbs the Rio detonation.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Claire enforces the exact omitted-page penalty embedded in Monday's pact, suspending Hannah's co-byline for 36 hours.",
                },
                {
                    "trigger_id": "trg_perjury_sanctions_vise",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "Paying Moura $6,500 makes paying Delgado's $16,000 buyout mathematically impossible even if Roman wanted to.",
                },
                {
                    "trigger_id": "trg_rio_omission_detonator",
                    "status": "firing",
                    "targets": ["npc_claire", "npc_hannah", "npc_dante"],
                    "interaction_or_collision": "Newly planted 36-hour Rio omission ultimatum forbids any NDA and forces Roman into Samira Patel's hostile cross-examination.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "firing",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Snaps sharply back from suppressed to active after Hannah hears the 2024 audio and Roman's forty-second hesitation.",
                },
            ],
            "who_knows_what": {
                "npc_claire": {
                    "knows": ["Roman authenticated the March 16, 2024 WhatsApp audio and unpaid $6,500 cash debt to Rafael Moura without blaming others"],
                    "falsely_believes": ["Roman might still try to slip a quiet non-disparagement clause into Moura's settlement"],
                    "hides": ["Slight respect that Roman didn't cry deepfake, overshadowed by strict institutional duty"],
                    "must_not_know": ["That Victor Delgado is extorting Roman over Dennis's corporate email simultaneously"],
                    "nested_tom": ["Claire believes Samira Patel will expose any remaining evasions inside ninety minutes tomorrow."],
                },
                "npc_hannah": {
                    "knows": ["Roman's 2024 voice mocked lonely tech buyers and left $6,500 off-books", "Roman paused forty full seconds before answering", "Her co-byline is suspended for 36 hours"],
                    "falsely_believes": ["Roman might have intentionally gambled she would never uncover Moura's off-book debt"],
                    "hides": ["Deep personal sting at feeling foolish for kissing him goodbye at five-fifty this morning"],
                    "must_not_know": ["About Victor Delgado threatening Dennis's San Jose employer at 9:00 AM tomorrow"],
                    "nested_tom": ["Hannah believes Roman thinks surviving Samira Patel automatically restores what broke between them."],
                },
                "npc_dennis": {
                    "knows": ["Wrapping up a clean engineering code review in San Jose"],
                    "falsely_believes": ["Las Vegas is completely behind him"],
                    "hides": ["Excited to pick up Maya's favorite vinyl record after work"],
                    "must_not_know": ["Either the Miami employer blast queued for 9:00 AM or Roman's 2024 Rio voice note"],
                    "nested_tom": ["Dennis believes Roman is peacefully winding down the penthouse lease."],
                },
            },
            "cause_and_effect": "Beat 33 Dante's Rio drop -> Because Rafael Moura's genuine 16-second voice memo was missing from Roman's Monday upload, Claire enforces the Dual-Byline Firewall with a 36-hour suspension and Samira Patel's audit while Hannah's trust fractures over Roman's forty-second silence -> Roman faces total financial and personal collapse with 50 minutes until Delgado's cutoff.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Shout furiously or instantly forgive Roman because he admitted the tape was real.",
                    "original_chosen_reaction": "Focus surgically on the exact human tell—his forty-second silence—reactivate her scrutiny, and hang up calmly telling him not to fly to San Francisco until he can answer honestly.",
                    "new_light_reframe": "Makes the emotional wound feel devastatingly adult and grounded in their shared history of tells and candor.",
                    "voice_fingerprint_check": "Surgical, understated investigative sting ('forty full seconds', 'gamble I would never find it', 'answer that without blinking').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Kill the entire feature immediately out of outrage.",
                    "original_chosen_reaction": "Enforce an exact, verifiable institutional remedy—hostile verification with Samira Patel plus a zero-NDA payout—refusing both mercy and theatrics.",
                    "new_light_reframe": "Turns accountability into a brutally concrete price tag rather than a dramatic sermon.",
                    "voice_fingerprint_check": "Manhattan editor steel ('material omission', 'zero topics off-limits', 'slipping Moura a gag clause').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing his own 2024 drunken contempt for lonely engineers beside Hannah's quiet disconnect strips away the last shred of smooth Strip self-regard.",
                    "whole_life_pressure": "Must hand over penthouse keys by 7:00 PM tonight; $6,500 to Moura drains his personal savings below $3,200; Delgado's 5:00 PM clock is ticking.",
                    "sensory_perceptions": {
                        "sight": "Delgado's countdown text glowing beneath the ended San Francisco call; cracked vinyl booth across from his empty hands.",
                        "hearing": "Distant rattle of diner dishes and low hum of the neon sign outside.",
                        "touch_and_kinesthetics": "Cold ceramic rim of the untouched coffee mug.",
                        "smell": "Burnt drip coffee and warm griddle grease.",
                        "taste": "Bitter dryness.",
                    },
                    "triggered_memories": ["The exact night in Rio when he thought mocking buyers behind closed doors made him untouchable."],
                    "emotions": {
                        "surface_emotion": "bruised_unsparing_clarity",
                        "hidden_underlying_emotion": "raw_grief_that_his_2024_self_just_hurt_hannah_and_endangered_dennis_simultaneously",
                    },
                    "needs": ["Stop trying to secretly manage Dennis's crisis like a Vegas fixer and tell Dennis the full truth right now"],
                    "intentions": "Awaiting player move to face Dennis honestly before turning in the penthouse keys.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Old journalist armor snaps straight back over her chest to keep disappointment from dulling her judgment.",
                    "whole_life_pressure": "Must rewrite her ethics disclosure memo for Claire before 7:00 PM Pacific.",
                    "sensory_perceptions": {
                        "sight": "Cold rain beginning to speckle the Noe Valley bay window glass.",
                        "hearing": "Soft click of her phone setting face-down on the wood table.",
                        "touch_and_kinesthetics": "Chilled fingers folded around a lukewarm tea mug.",
                        "smell": "Wet pavement drifting through the cracked window.",
                        "taste": "Cold Earl Grey.",
                    },
                    "triggered_memories": ["The Monday 6:52 AM kitchen counter when she checked his face for any sign of holding back."],
                    "emotions": {
                        "surface_emotion": "ice_cold_controlled_distance",
                        "hidden_underlying_emotion": "deep_aching_hurt_that_his_forty_second_pause_sounded_like_hesitation",
                    },
                    "needs": ["Protect her journalism from sentimentality and wait to see what Roman actually does tomorrow in daylight"],
                    "intentions": "Forward Claire's suspension notice to her union rep and stay completely off the phone with Roman.",
                    "internal_monologue": "Forty seconds of silence while he figured out whether he could spin it. I knew the guy from twenty twenty-four was ugly, Roman. What scares me is whether he is still sitting in the booth.",
                    "offscreen_activity": "Sets her phone face-down in her Noe Valley kitchen and drafts her formal ethics log addendum for Pacific Monthly legal.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Institutional rigor keeps her completely focused on verifiable proof over personal drama.",
                    "whole_life_pressure": "December cover print lock sits seventy-two hours out.",
                    "sensory_perceptions": {
                        "sight": "Evening Manhattan skyline glowing beyond her twentieth-floor glass.",
                        "hearing": "Samira Patel knocking once on her office doorframe.",
                        "touch_and_kinesthetics": "Heavy silver pen tapping her legal pad.",
                        "smell": "Fresh printer toner.",
                        "taste": "Black espresso.",
                    },
                    "triggered_memories": ["Pulling a star writer's feature in 2019 after a hidden source payment almost triggered a libel suit."],
                    "emotions": {
                        "surface_emotion": "crisp_unflinching_command",
                        "hidden_underlying_emotion": "quiet_hope_roman_passes_samira_test_so_hannah_keeps_her_earned_piece",
                    },
                    "needs": ["Brief Samira Patel thoroughly for Wednesday's 11:00 AM hostile verification call"],
                    "intentions": "Hand Samira the 16-second Rio audio and the unredacted Monday folder.",
                    "internal_monologue": "He didn't deny his own voice. Good start. Now let's see whether he survives ninety minutes with Samira Patel and wires Rafael Moura six-five without hiding behind an NDA.",
                    "offscreen_activity": "Briefs metro reporter Samira Patel in Manhattan and sets the 11:00 AM Wednesday recording bridge.",
                },
            ],
        },
        "screenplay_beat": {"script": s34},
        "player_handoff": {
            "active_dilemma": "Everything just broke at once: Claire suspended Hannah's byline for 36 hours pending Samira Patel's hostile interview and a zero-NDA $6,500 wire to Rafael Moura, Hannah hung up frozen over your 40-second pause, and Victor Delgado's 5:00 PM cutoff expires in fifty minutes before his 9:00 AM blast exposes Dennis's real San Jose employer.",
            "prompt": "You cannot pay Delgado $16,000, you refuse to record a Miami shill clip, and you have one evening left before handing in the penthouse keys. Do you break your old Vegas fixer habit and video-call Dennis in San Jose with the raw truth?",
        },
    }
    beats.append((p34, b34))

    # =========================================================================
    # BEAT 35: Crisis & Role Reversal — No Secret Rescues
    # =========================================================================
    p35 = (
        "Time-skip two hours and ten minutes to Tuesday 6:20 PM inside the stripped, echoing bootcamp penthouse with my packed duffel bag beside the front door and the brass keys ready for the building manager. "
        "Delgado's 5:00 PM wire cutoff just passed unanswered; instead of begging or trying to secretly manage Dennis like a fragile mark, I sit on an upturned moving box, open a video call straight to Dennis in San Jose, and forward him the exact screenshot of Delgado's validation-ping header before speaking plainly: "
        "\"Dennis, I am not calling to smooth this over or play hero behind your back. "
        "Dante sold Tarek's mirrored alumni CSV to a Miami broker named Victor Delgado, and Delgado's scraper matched your real full name and semiconductor employer for a nine a.m. Velvet reboot blast tomorrow. "
        "He offered to delete your row if I wired sixteen grand I do not have and filmed a fake Miami endorsement. "
        "I said no, and I am telling you straight instead of hiding it because you are a grown man who deserves the exact truth before morning.\""
    )
    s35 = "\n".join([
        "INT. EMPTY BOOTCAMP PENTHOUSE - DUSK",
        "",
        "Dusk washes across stripped hardwood and taped cartons. The silver ring sits abandoned inside a plastic tray by the trash bag. Roman sits on an upturned moving box with his phone propped upright. On screen, DENNIS (27) sits at his cluttered San Jose desk beside a soldering iron and vintage receiver, expression hardening as he reads the forwarded screenshot.",
        "",
        "ROMAN",
        f"Dennis, I am not calling to smooth this over or play hero behind your back. Dante sold Tarek's mirrored alumni CSV to a Miami broker named Victor Delgado, and Delgado's scraper matched your real full name and semiconductor employer for a nine a.m. Velvet reboot blast tomorrow. He offered to delete your row if I wired sixteen grand I do not have and filmed a fake Miami endorsement. I said no, and I am telling you straight instead of hiding it because you are a grown man who deserves the exact truth before morning. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'empty_bootcamp_penthouse', 'emotional': 'bruised_unsparing_clarity -> grounded_vulnerable_candor'}, 'Roman breaks old fixer habit and hands Dennis unvarnished truth about the Miami leak')}",
        "",
        "Dennis leans into the webcam light, shock turning straight into real, hot anger.",
        "",
        "DENNIS",
        f"You told me Sunday morning this circus was closed, Roman! My real name and my San Jose work domain are sitting in a Miami spammer's queue for nine a.m. tomorrow?! I spent two nights feeling normal for the first time in three years, and now my manager might see a pickup blast? {sc('M', 'person_or_agent', 'npc_dennis', 75, {'location': 'san_jose_apartment', 'emotional': 'grounded_relieved_trust -> alarmed_betrayed_anger', 'knowledge_gained': 'delgado_scraped_his_full_name_and_san_jose_employer_for_9am_blast'}, 'Dennis reacts with raw anger upon learning his real employer is exposed in Delgado queue')}",
        "",
        "He pushes back from his keyboard for two seconds, then drags the screenshot onto his second monitor and zooms into the raw mail header.",
        "",
        "DENNIS",
        "Hold on. Look at the SMTP header inside that ping. Biscayne Apex isn't running private hardware. Delgado is blasting scraped lists through a rented Amazon SES relay tied straight to a Brickell Stripe checkout.",
        "",
        "Dennis types briskly, anger sharpening into crisp engineering focus.",
        "",
        "DENNIS",
        f"First, thank you for rejecting that sleazy Miami video to protect me. Trading a hundred and eighty-three other lonely guys to buy my quiet would have made me hate you. {sc('N', 'rule_or_effect', 'trg_consent_alias_protocol', 50, {'activation_status': 'active -> firing', 'intensity_level': 'dennis_refuses_secret_hush_buyout_and_asserts_full_adult_agency'}, 'Dennis hard invariant holds as he rejects secret hush money and demands collective honesty', trigger_id='trg_consent_alias_protocol', targets=['npc_hannah', 'npc_dennis', 'npc_valeria'])}",
        "",
        "He taps his screen, meeting the camera with calm, unexpected authority.",
        "",
        "DENNIS",
        f"Second, destroy his list value before nine a.m. Send an official Nevada data-breach notice from Velvet's domain tonight to all one hundred eighty-four alumni. Name Biscayne Apex Media, admit your partner stole the file, and attach the Amazon SES abuse link I am sending you now. Four engineers flag that relay before eight-thirty, Amazon freezes Delgado's mailer dead, and nobody opens his email. {sc('M', 'person_or_agent', 'npc_dennis', 50, {'emotional': 'alarmed_betrayed_anger -> fierce_clear_eyed_agency', 'social_relational': 'steps_up_as_equal_adult_strategist_guiding_roman'}, 'Dennis flips from student to equal adult ally designing the public breach counterstrike')}",
        "",
        "Dennis eyes the stark empty room behind Roman.",
        "",
        "DENNIS",
        f"Admitting a breach to every man who ever paid you hurts like hell, doesn't it? Send it anyway, Roman. That is what taking the hit in daylight looks like. {sc('N', 'rule_or_effect', 'trg_perjury_sanctions_vise', 50, {'activation_status': 'active -> firing', 'intensity_level': 'public_alumni_breach_warning_armed_to_destroy_delgado_list_value_before_9am'}, 'Dennis and Roman pivot from secret buyout to full public breach disclosure before Wednesday 9 AM', trigger_id='trg_perjury_sanctions_vise', targets=['npc_tarek', 'npc_dante', 'npc_dennis'])}",
    ])
    b35 = {
        "turn_metadata": {
            "beat_id": 35,
            "scene_title": "No Secret Rescues",
            "location_id": "loc_empty_penthouse",
            "in_world_timestamp": "2026-10-27T18:20:00Z",
            "in_world_day_label": "Tuesday, Oct 27, 2026 | 6:20 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 10 minutes",
            "calendar_check": "Advances +2h10m monotonically from Tuesday 2026-10-27T16:10:00Z to Tuesday 2026-10-27T18:20:00Z; spatial shift to stripped empty penthouse verified.",
            "why_cut_here": "Cuts on Dennis's challenge to Roman—sending a public data-breach warning to all 184 alumni blows up Delgado's list value before 9:00 AM, at the direct cost of publicly humiliating Velvet's final legacy.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to give Dennis the unvarnished truth instead of secretly rescuing him; Dennis wants real collective protection for all 184 alumni rather than a sleazy hush deal.",
                    "what_if_they_fail": "Delgado's 9:00 AM blast hits Dennis's San Jose workplace and exploits 183 other men.",
                    "why_now": "Delgado's 5:00 PM cutoff just passed, leaving fourteen hours until the 9:00 AM Wednesday campaign fires.",
                },
                "value_charge_flip": "teacher/student hierarchy: inverted cleanly -> Dennis becomes the steady adult strategist holding Roman to daylight",
                "active_opposition_and_clock": "14h 40m until Delgado's 9:00 AM AWS SES launch; 16h 40m until Samira Patel's 11:00 AM hostile interrogation; 40 minutes until penthouse key handoff.",
                "someone_behaves_badly": "Dennis explodes with completely earned anger before cooling into technical clarity, refusing to let Roman off with soft apologies.",
            },
            "core_problem": "IS: Roman's old Vegas identity thrived on looking invincible and solving messes behind closed doors. SHOULD: Treating Dennis as an equal adult means accepting public humiliation in front of 184 past clients to disarm Delgado cleanly.",
            "pressure_and_dilemma": "Send an official public breach disclosure to all 184 alumni—destroying any remaining illusion of Velvet's polish forever—OR stay quiet to save face and let Delgado burn Dennis's workplace at 9:00 AM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Dennis proves completely immune to transactional framing, turning Roman's vulnerability into genuine engineering collaboration.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Honors Dennis's hard invariant: he refuses to be a prop or a beneficiary of secret hush money.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "active_latent",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Valeria's Mirage compliance review continues overnight using Roman's Clark County witness packet.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Hannah's co-byline remains suspended ahead of tomorrow's 11:00 AM Samira Patel verification call.",
                },
                {
                    "trigger_id": "trg_perjury_sanctions_vise",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "Dennis's AWS SES abuse-report blueprint gives Roman a real non-transactional weapon to neutralize Delgado's list value.",
                },
                {
                    "trigger_id": "trg_rio_omission_detonator",
                    "status": "active_latent",
                    "targets": ["npc_claire", "npc_hannah", "npc_dante"],
                    "interaction_or_collision": "Roman still faces Samira Patel at 11:00 AM tomorrow and Rafael Moura's $6,500 no-NDA payout.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "active_latent",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Hannah remains silent in San Francisco watching strictly for concrete action rather than apologies.",
                },
            ],
            "who_knows_what": {
                "npc_dennis": {
                    "knows": ["Delgado bought the mirrored CSV and scraped 42 corporate domains including his San Jose employer", "Delgado is blasting through a rented Amazon SES relay", "Roman rejected a $16,000 + endorsement buyout"],
                    "falsely_believes": ["Roman's biggest remaining worry after 9:00 AM is just closing the Velvet LLC paperwork"],
                    "hides": ["Quiet pride realizing he no longer freezes when real pressure hits"],
                    "must_not_know": ["About Rafael Moura's March 16 Rio voice memo or Hannah's 36-hour byline suspension"],
                    "nested_tom": ["Dennis believes Roman thinks sending a public breach confession to 184 clients will ruin his reputation, when in truth it is the only thing that earns adult respect."],
                },
                "npc_delgado": {
                    "knows": ["5:00 PM passed with zero wire from Roman"],
                    "falsely_believes": ["Roman is helpless and tomorrow's 9:00 AM launch will land untouched on 184 inboxes"],
                    "hides": ["Mild annoyance at staying an extra morning in Las Vegas to close Dante's follow-up pitch"],
                    "must_not_know": ["Dennis just analyzed his Amazon SES relay header and handed Roman a public-breach abuse torpedo"],
                    "nested_tom": ["Delgado believes Roman is far too protective of his brand to email 184 clients admitting a breach."],
                },
                "npc_tarek": {
                    "knows": ["Thursday 9:00 AM perjury referral clock is ticking relentlessly", "Dante stopped answering his phone"],
                    "falsely_believes": ["He has no way to satisfy Judge Castellano without begging Dante"],
                    "hides": ["Shaking exhaustion sitting in a Henderson parking lot reviewing criminal defense retainers he cannot afford"],
                    "must_not_know": ["Roman is about to collapse the commercial value of the stolen list overnight"],
                    "nested_tom": ["Tarek believes Roman wants to see him indicted Thursday morning."],
                },
            },
            "cause_and_effect": "Beat 34 total Act II reversal -> Because Roman refuses secret hush money and calls Dennis with raw adult truth, Dennis spots Delgado's rented AWS SES relay vulnerability -> Both men agree on a costly public breach disclosure to all 184 alumni before 9:00 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Panic helplessly and beg Roman to save his job.",
                    "original_chosen_reaction": "Explode with honest anger first, immediately shift into senior-systems-engineer forensics on the SMTP header, reject any secret rescue deal, and design the public NRS 603A breach torpedo.",
                    "new_light_reframe": "Pays off Dennis's entire three-chunk arc—he is no longer a nervous student seeking approval, he is a capable adult holding his former coach to daylight.",
                    "voice_fingerprint_check": "Sharp Silicon Valley systems-engineer register ('SMTP header', 'rented Amazon SES relay', 'four engineers flag that relay before eight-thirty').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Dennis take calm command over an actual crisis feels unexpectedly liberating—real human competence replacing the hollow theater of Velvet.",
                    "whole_life_pressure": "Building manager arrives in forty minutes for the penthouse keys; must draft and send the 184-client breach notice tonight and move into a modest downtown motel.",
                    "sensory_perceptions": {
                        "sight": "Dennis's calm, focused face lit by dual monitors; hammered silver ring abandoned in a plastic trash tray across the empty hardwood.",
                        "hearing": "Sharp clack of Dennis's mechanical keyboard echoing through the speaker.",
                        "touch_and_kinesthetics": "Corrugated cardboard edge bending slightly beneath his weight.",
                        "smell": "Dusty packing tape and clean empty plaster.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Friday night on the Strip terrace when Dennis could barely hold eye contact reciting a canned opener."],
                    "emotions": {
                        "surface_emotion": "quiet_humbled_respect",
                        "hidden_underlying_emotion": "steady_resolve_to_burn_the_old_brand_cleanly_in_daylight",
                    },
                    "needs": ["Send the signed breach warning to all 184 alumni before morning and hand in the penthouse keys for good"],
                    "intentions": "Awaiting player move for Wednesday morning outside Clark County courthouse.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine self-respect forged over the weekend refuses to collapse back into shame or victimhood.",
                    "whole_life_pressure": "Dinner with Maya's record-shop tip sitting on a sticky note beside his mouse.",
                    "sensory_perceptions": {
                        "sight": "Raw DNS and AWS SES header lines scrolling bright green on his Linux terminal.",
                        "hearing": "Soft hum of his desktop cooling fans.",
                        "touch_and_kinesthetics": "Crisp tactile snap of mechanical keycaps under steady fingers.",
                        "smell": "Solder rosin and warm tea.",
                        "taste": "Green tea.",
                    },
                    "triggered_memories": ["Standing up to Gavin and Tarek in Suite 1408 Sunday morning and discovering his own voice didn't shake."],
                    "emotions": {
                        "surface_emotion": "crisp_focused_determination",
                        "hidden_underlying_emotion": "quiet_gratitude_that_roman_finally_trusted_him_like_an_equal",
                    },
                    "needs": ["Send Roman the exact AWS abuse-reporting template and Nevada NRS 603A citation in five minutes"],
                    "intentions": "Email Roman the formatted abuse-report link and alert two trusted friends from the Phoenix cohort.",
                    "internal_monologue": "Delgado thought he bought a list of desperate guys too ashamed to report spam. Wait until five senior engineers hit his Amazon SES relay with verified theft headers at seven in the morning.",
                    "offscreen_activity": "Drafts the concise AWS SES abuse-report instructions and NRS 603A breach template and emails them to Roman five minutes later.",
                },
            ],
        },
        "screenplay_beat": {"script": s35},
        "player_handoff": {
            "active_dilemma": "Dennis spotted Delgado's rented Amazon SES vulnerability and challenged you to burn the last of Velvet's polish by emailing all 184 alumni a public data-breach disclosure tonight before Delgado's 9:00 AM launch.",
            "prompt": "Time-skip to Wednesday 8:15 AM outside the Clark County courthouse steps after sending the signed breach warning to all 184 alumni overnight: Victor Delgado intercepts you furious over his suspended mailer while Tarek arrives hollow-eyed with his sworn recall affidavit. How do you hold the line before Samira Patel's 11:00 AM interrogation?",
        },
    }
    beats.append((p35, b35))

    # =========================================================================
    # BEAT 36: Reversal — Burning the List in Daylight (Time-skip #2: +13h 55m)
    # =========================================================================
    p36 = (
        "Time-skip thirteen hours and fifty-five minutes to Wednesday 8:15 AM on the bright concrete steps outside Clark County District Court after turning in the penthouse keys last night and sending my signed Nevada data-breach warning to all one hundred eighty-four Velvet alumni at 10:30 PM. "
        "Victor Delgado marches straight up the steps in wrinkled travel linen, furious phone clutched tight, while Tarek lingers twenty feet away holding a notarized recall affidavit beside a weary court-appointed consult. "
        "I stop calmly on the stone landing with my single duffel slung over one shoulder and meet Delgado's glare without backing up an inch: "
        "\"Forty-five minutes to nine a.m., Delgado, and I am guessing Amazon Trust and Safety just froze your Brickell relay after six Silicon Valley engineers filed verified theft headers before breakfast. "
        "Your nine-thousand-dollar list is worth zero cents now because every man on it already read my name admitting the breach. "
        "And Tarek, walk up here and hand that notarized affidavit to the clerk before nine. Sign over Dante's transfer receipt cleanly so Judge Castellano drops your DA referral, and both of you get off my steps.\""
    )
    s36 = "\n".join([
        "EXT. CLARK COUNTY COURTHOUSE STEPS - MORNING",
        "",
        "Crisp morning sun cuts down pale stone steps. Roman stands with a single worn duffel bag over his shoulder, no suit tie, no penthouse keys left in his pocket. VICTOR DELGADO strides hard up the concrete, linen sleeves rolled messy above his wrists, phone buzzing nonstop in his fist. Twenty feet down the rail, TAREK stands pale and dark-eyed holding a folded notarized affidavit.",
        "",
        "ROMAN",
        f"Forty-five minutes to nine a.m., Delgado, and I am guessing Amazon Trust and Safety just froze your Brickell relay after six Silicon Valley engineers filed verified theft headers before breakfast. Your nine-thousand-dollar list is worth zero cents now because every man on it already read my name admitting the breach. And Tarek, walk up here and hand that notarized affidavit to the clerk before nine. Sign over Dante's transfer receipt cleanly so Judge Castellano drops your DA referral, and both of you get off my steps. {sc('W', 'object', 'obj_alumni_breach_notice', 100, {'spatial_location': '184_velvet_alumni_inboxes', 'functional_or_digital_state': 'signed_nrs_603a_breach_notice_sent_destroying_miami_list_value'}, 'Roman sends signed data-breach disclosure to all 184 Velvet alumni ahead of 9 AM')}",
        "",
        "Delgado halts two steps below Roman, polished Brickell charm stripped entirely into raw, clipped fury.",
        "",
        "DELGADO",
        f"You actually torched your own entire client base in public just to freeze my SES gateway?! Six Stripe chargeback flags hit my Brickell merchant account at seven-forty! You cost me nine grand in cash plus a thirty-day payment hold, Halek! {sc('W', 'object', 'obj_alumni_csv_miami', 100, {'functional_or_digital_state': 'aws_mailer_suspended_stripe_held_zero_resale_value'}, 'Coordinated alumni engineering abuse reports suspend Delgado AWS mailer and render stolen CSV worthless')}",
        "",
        "Delgado jabs one sharp finger at Roman's chest without crossing the final two steps, voice dropping cold and mean.",
        "",
        "DELGADO",
        f"Think you walked out clean because nobody in San Jose got an email? Watch what happens when you try booking a twelve-person room in Phoenix or anywhere west of Denver. My syndicate feeds every venue promoter from Scottsdale to Miami, and Dante Morales is sitting down with your Manhattan magazine's metro desk this morning to make sure Rio stays glued to your forehead. {sc('M', 'person_or_agent', 'npc_delgado', 75, {'location': 'clark_county_courthouse_steps', 'emotional': 'predatory_corporate_poise -> furious_vindictive_vendetta'}, 'Delgado loses $9,000 and Stripe standing, swearing retaliation against Roman rebuild')}",
        "",
        "Delgado wheels around down the stone steps toward a waiting black sedan, barking furiously into his phone. Tarek walks slowly up the concrete until he stops four feet from Roman, eyes hollowed out by sleeplessness.",
        "",
        "TAREK",
        f"Here. Notarized recall certificate, plus screenshots of Dante's cash receipt and the Brickell wire handle. Clerk stamped my copy five minutes ago. Judge Castellano's assistant said the DA referral stays pulled as long as I pay my twenty-five-hundred-dollar fine by Friday. {sc('M', 'person_or_agent', 'npc_tarek', 75, {'location': 'clark_county_courthouse_steps', 'emotional': 'bitter_self_preserving_surrender -> hollowed_exhausted_defeat', 'social_relational': 'files_sworn_recall_affidavit_exposing_dante_transfer'}, 'Tarek files notarized recall affidavit naming Dante transfer to escape felony perjury')}",
        "",
        "Tarek looks down at his scuffed loafers, then briefly up at Roman's single duffel bag, the old Strip bravado completely drained out of him.",
        "",
        "TAREK",
        f"You blew up your own name in front of a hundred and eighty-four paying clients to protect one guy in San Jose. I still think you're an idiot, Halek. Nobody in this town gives away eighteen grand and a three-year list for free. {sc('N', 'rule_or_effect', 'trg_perjury_sanctions_vise', 100, {'activation_status': 'active -> expired', 'intensity_level': 'tarek_filed_sworn_recall_delgado_mailer_dead_dennis_protected'}, 'The Perjury and Alumni-Recall Vise resolves cleanly as Delgado list collapses and Tarek certifies recall', trigger_id='trg_perjury_sanctions_vise', targets=['npc_tarek', 'npc_dante', 'npc_dennis'])}",
        "",
        "Tarek turns quietly down the sidewalk toward the bus stop without another word. Roman's phone chimes once: SAMIRA PATEL - PACIFIC MONTHLY VERIFICATION BRIDGE OPENS AT 11:00 AM.",
    ])
    b36 = {
        "turn_metadata": {
            "beat_id": 36,
            "scene_title": "Burning the List in Daylight",
            "location_id": "loc_las_vegas_law_office_lobby",
            "in_world_timestamp": "2026-10-28T08:15:00Z",
            "in_world_day_label": "Wednesday, Oct 28, 2026 | 8:15 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 55 minutes",
            "calendar_check": "Advances +13h55m monotonically overnight from Tuesday 2026-10-27T18:20:00Z to Wednesday 2026-10-28T08:15:00Z; spatial shift to Clark County courthouse steps verified.",
            "why_cut_here": "Cuts as Delgado leaves swearing commercial retaliation across Phoenix/Scottsdale, Tarek walks away hollowed out after filing his recall affidavit, and Samira Patel's 11:00 AM verification alert chimes.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Delgado's stolen CSV neutralized before 9:00 AM and Tarek's sworn recall filed; Delgado wants revenge for his frozen Stripe/AWS accounts; Tarek wants to stay out of Clark County criminal court.",
                    "what_if_they_fail": "Dennis's San Jose workplace gets blasted at 9:00 AM; Tarek gets indicted Thursday morning.",
                    "why_now": "Forty-five minutes before 9:00 AM, and two hours forty-five minutes before Samira Patel's hostile 11:00 AM call.",
                },
                "value_charge_flip": "alumni privacy: threatened -> saved, at the steep cost of Roman's old brand and a bitter Miami syndicate vendetta",
                "active_opposition_and_clock": "2h 45m until Samira Patel's 90-minute verification interrogation; Rafael Moura's $6,500 wire due today; Delgado already plotting Phoenix/Scottsdale smear retaliation.",
                "someone_behaves_badly": "Delgado drops every ounce of Brickell polish to vow he will poison Roman's venue bookings from Scottsdale to Miami; Tarek calls Roman an idiot even while accepting his escape hatch.",
            },
            "core_problem": "IS: Protecting Dennis cleanly meant torching Velvet's reputation publicly and making a vindictive enemy out of Victor Delgado. SHOULD: Tarek still believes nobody walks away from money and leverage without being a fool—proving the gulf between Vegas game and adult integrity.",
            "pressure_and_dilemma": "Roman saved Dennis's privacy and closed Tarek's court arc cleanly, yet now stands nearly broke with a duffel bag on the courthouse steps facing Samira Patel's hostile interview and Rafael Moura's $6,500 no-NDA payout.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek's hard invariant holds to the bitter end—calling Roman an idiot for sacrificing money and a three-year list for one student.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis's employer privacy survives untouched before 9:00 AM thanks to the collective alumni warning.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "active_latent",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Nadia Osei is finalizing Valeria's Mirage compliance review this afternoon using the court record.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Samira Patel's 11:00 AM call will determine whether Hannah's co-byline and Dennis's escrow hold.",
                },
                {
                    "trigger_id": "trg_perjury_sanctions_vise",
                    "status": "expired_explicitly",
                    "targets": ["npc_tarek", "npc_dante", "npc_dennis"],
                    "interaction_or_collision": "Resolves and expires explicitly as Delgado's mailer is frozen dead and Tarek files his notarized recall affidavit.",
                },
                {
                    "trigger_id": "trg_rio_omission_detonator",
                    "status": "firing",
                    "targets": ["npc_claire", "npc_hannah", "npc_dante"],
                    "interaction_or_collision": "Delgado warns Dante is feeding Samira Patel ahead of 11:00 AM, raising the heat on Roman's unedited verification test.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "active_latent",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Hannah remains silent in San Francisco awaiting the raw transcript of Samira's 11:00 AM call.",
                },
            ],
            "who_knows_what": {
                "npc_delgado": {
                    "knows": ["Six alumni engineers triggered AWS Trust and Safety suspension plus Stripe hold", "Roman plans a small twelve-person Phoenix workshop (spotted in Marcus's alumni reply thread)"],
                    "falsely_believes": ["Poisoning Roman's Phoenix venue and letting Dante feed Samira will finish Roman off"],
                    "hides": ["Furious scramble to explain a $9,000 dead buy and Stripe reserve to his Brickell partners"],
                    "must_not_know": ["That Nevada Gaming Enforcement is already reviewing Dante's Scottsdale shell via Valeria's compliance desk"],
                    "nested_tom": ["Delgado believes Roman has no financial cushion left to survive a venue freeze in Phoenix."],
                },
                "npc_tarek": {
                    "knows": ["His notarized recall affidavit stopped the DA perjury referral", "He owes $2,500 in court sanctions by Friday"],
                    "falsely_believes": ["Roman is throwing away his own livelihood over misplaced guilt"],
                    "hides": ["Quiet realization that he is done in Las Vegas for a long time"],
                    "must_not_know": ["About Hannah's Noe Valley address or Samira Patel's 11:00 AM call"],
                    "nested_tom": ["Tarek believes Dante will burn him if they ever cross paths again."],
                },
                "npc_dennis": {
                    "knows": ["Received Roman's 10:30 PM breach disclosure and confirmed AWS suspended biscayneapex.io before 8:00 AM"],
                    "falsely_believes": ["Roman is free to take a quiet breath once the courthouse steps clear"],
                    "hides": ["Just emailed Hannah Cole an unsolicited short note praising how Roman protected all 184 alumni in daylight"],
                    "must_not_know": ["About Roman's 11:00 AM hostile interrogation with Samira Patel"],
                    "nested_tom": ["Dennis believes Hannah will want to see the public breach notice Roman actually sent."],
                },
            },
            "cause_and_effect": "Beat 35 Dennis's AWS SES blueprint -> Because Roman sends the signed breach warning to all 184 alumni overnight, six engineers freeze Delgado's mailer and Stripe account before 9:00 AM while Tarek files his sworn recall affidavit -> Dennis is protected, Tarek's perjury vise closes, yet Delgado vows Phoenix retaliation right as Samira Patel's 11:00 AM call arrives.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Apologize tearfully and thank Roman for saving him from jail.",
                    "original_chosen_reaction": "Hand over the stamped recall affidavit hollow-eyed, refuse sentimentality, call Roman an idiot for giving up money and a client list for one student, and walk quietly toward the bus stop.",
                    "new_light_reframe": "Honors Tarek's hard invariant to his final exit, making the ideological clash between transactional game and real human dignity sting cleanly.",
                    "voice_fingerprint_check": "Flat, hollowed-out Vegas cynicism ('Clerk stamped my copy', 'still think you're an idiot, Halek', 'three-year list for free').",
                },
                {
                    "character_id": "npc_delgado",
                    "obvious_cliche_reaction": "Shrug smoothly and disappear from the story forever.",
                    "original_chosen_reaction": "Lose his Brickell cool over the Stripe reserve hold and pivot immediately to real commercial retaliation against Roman's Phoenix workshop.",
                    "new_light_reframe": "Seeds the exact Act III threat organically from Roman's real choices rather than inventing a random villain later.",
                    "voice_fingerprint_check": "Furious direct-response marketer ('SES gateway', 'Stripe chargeback flags', 'thirty-day payment hold').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Carrying his entire Las Vegas life inside one shoulder duffel feels strangely lighter than thirty floors of glass ever did.",
                    "whole_life_pressure": "Samira Patel's hostile 90-minute verification call opens in two hours and forty-five minutes; bank wire of $6,500 to Rafael Moura leaves him roughly $3,200 total.",
                    "sensory_perceptions": {
                        "sight": "Tarek walking slowly toward the downtown bus stop; Delgado's black sedan pulling hard into traffic.",
                        "hearing": "Single sharp chime of Samira Patel's Manhattan calendar alert.",
                        "touch_and_kinesthetics": "Canvas duffel strap pressing steady into his right shoulder.",
                        "smell": "Warm desert asphalt and exhaust.",
                        "taste": "Clean morning water.",
                    },
                    "triggered_memories": ["Standing on the Mirage terrace Monday noon handing Valeria his VIP host card without checking who watched."],
                    "emotions": {
                        "surface_emotion": "quiet_unsentimental_steadiness",
                        "hidden_underlying_emotion": "braced_focus_for_ninety_minutes_of_unsparing_honesty_with_samira_patel",
                    },
                    "needs": ["Survive Samira Patel's 11:00 AM verification cleanly, wire Rafael Moura $6,500 with zero NDA, and learn Claire's ruling"],
                    "intentions": "Awaiting player move after Samira Patel's verification and Rafael Moura's wire.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "Ego bruised deeply by being outmaneuvered on his own email infrastructure by an ex-pickup coach and a San Jose engineer.",
                    "whole_life_pressure": "Missed his morning checkout window; Brickell partner demanding answers about the Stripe hold.",
                    "sensory_perceptions": {
                        "sight": "Red 'ACCOUNT UNDER REVIEW' Stripe banner glowing on his phone.",
                        "hearing": "Sedan door slamming heavy behind him.",
                        "touch_and_kinesthetics": "Damp collar under wrinkled linen.",
                        "smell": "Leather car interior and desert heat.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Spotting Marcus's Scottsdale/Phoenix workshop venue inquiry inside the Velvet alumni metadata yesterday."],
                    "emotions": {
                        "surface_emotion": "boiling_clipped_fury",
                        "hidden_underlying_emotion": "sharp_embarrassment_before_his_miami_partners",
                    },
                    "needs": ["Punish Roman commercially by forwarding the Rio smear packet to Marcus's Phoenix venue owner before Friday"],
                    "intentions": "Call his Scottsdale venue contact from the back seat on the ride to the airport.",
                    "internal_monologue": "You want a cozy twelve-person workshop in Phoenix after freezing my Stripe gateway? Good luck keeping a deposit once your venue owner reads what you said in Rio.",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Exhaustion strips away bluster, leaving behind stubborn disbelief that anyone would actually choose dignity over cash.",
                    "whole_life_pressure": "Needs to sell his watch or borrow $2,500 from his brother in Henderson before Friday's sanction deadline.",
                    "sensory_perceptions": {
                        "sight": "Heat shimmer lifting off downtown Las Vegas asphalt.",
                        "hearing": "City bus brakes hissing at the corner.",
                        "touch_and_kinesthetics": "Paper court receipt damp in his palm.",
                        "smell": "Diesel exhaust.",
                        "taste": "Stale mint.",
                    },
                    "triggered_memories": ["His first sold-out Velvet weekend three years ago when he thought he and Roman had cracked the whole city."],
                    "emotions": {
                        "surface_emotion": "flat_drained_cynicism",
                        "hidden_underlying_emotion": "quiet_shame_that_dante_played_him_like_a_novice",
                    },
                    "needs": ["Pay the $2,500 sanction before Friday and get out of Clark County clean"],
                    "intentions": "Catch the bus back to Henderson and leave Las Vegas coaching behind.",
                    "internal_monologue": "Twelve hours ago I thought I was going to prison. Still don't understand Halek, and I don't want to. I'm done with this strip of dirt.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s36},
        "player_handoff": {
            "active_dilemma": "Your signed breach disclosure killed Delgado's stolen list before 9:00 AM and forced Tarek to file his recall affidavit, protecting Dennis completely—but Delgado left vowing commercial retaliation in Phoenix, and Samira Patel's hostile 90-minute verification interview starts at 11:00 AM.",
            "prompt": "Time-skip to Wednesday 3:30 PM after finishing ninety unedited minutes with Samira Patel and wiring $6,500 out of your personal checking to Rafael Moura with zero NDA. When Claire Bennett calls back in the bank courtyard beside a final text from Valeria, how do you meet the verdict?",
        },
    }
    beats.append((p36, b36))

    # =========================================================================
    # BEAT 37: Crisis & Convergence — Paid Without a Gag
    # =========================================================================
    p37 = (
        "Time-skip seven hours and fifteen minutes to Wednesday 3:30 PM on a shaded concrete bench outside a downtown Las Vegas bank branch after ninety unedited minutes on speaker with Samira Patel and wiring $6,500 straight from my personal checking account to Rafael Moura with zero non-disclosure clause, leaving just under $3,200 in my name. "
        "My phone lights up with a final voice memo from Valeria beside an incoming call from Claire Bennett in Manhattan. "
        "I tap Valeria's brief message first to hear the compliance verdict, then answer Claire's line calmly with the bank wire receipt folded beside my knee: "
        "\"Bank confirmation number is in your inbox, Claire, along with Rafael Moura's signed zero-NDA acknowledgment. "
        "Samira got ninety unedited minutes with nothing cut and nothing blamed on anybody else. "
        "I am not asking you to soften a syllable of March sixteenth when December prints. Just tell me straight whether Hannah's co-byline and Dennis's first-name escrow are reinstated.\""
    )
    s37 = "\n".join([
        "EXT. DOWNTOWN LAS VEGAS BANK COURTYARD - AFTERNOON",
        "",
        "Sharp desert glare softens under concrete plaza shade. Roman sits alone beside his canvas duffel, bank wire receipt folded neatly over one knee. He taps VALERIA (V.O.) first; her voice cuts crisp and dry across the courtyard.",
        "",
        "VALERIA (V.O.)",
        f"Nadia Osei closed my audit at two-forty, Halek. Your stamped Clark County docket proved outside bribery retaliation, my suspension is lifted, and Nevada Gaming Enforcement just opened a formal file on Dante Morales's Scottsdale LLC. Consider every ledger between us permanently closed. Stay off the Strip and stay smart. {sc('N', 'rule_or_effect', 'trg_surveillance_chain_gambit', 100, {'activation_status': 'active -> expired', 'intensity_level': 'valeria_suspension_cleared_dante_scottsdale_referred_to_gaming_enforcement'}, 'Nadia Osei clears Valeria suspension using Roman sworn court packet closing the chain-of-custody gambit', trigger_id='trg_surveillance_chain_gambit', targets=['npc_valeria', 'npc_hannah', 'npc_tarek'])}",
        "",
        "The memo ends. Roman answers Manhattan immediately as CLAIRE BENNETT (V.O.) comes through crisp and unhurried.",
        "",
        "ROMAN",
        f"Bank confirmation number is in your inbox, Claire, along with Rafael Moura's signed zero-NDA acknowledgment. Samira got ninety unedited minutes with nothing cut and nothing blamed on anybody else. I am not asking you to soften a syllable of March sixteenth when December prints. Just tell me straight whether Hannah's co-byline and Dennis's first-name escrow are reinstated. {sc('W', 'object', 'obj_moura_wire_receipt', 100, {'spatial_location': 'roman_personal_checking_and_manhattan_fact_check', 'functional_or_digital_state': '6500_wired_to_rafael_moura_zero_nda_personal_savings_under_3200'}, 'Roman pays Rafael Moura $6,500 out of personal savings with zero NDA draining cash reserves')}",
        "",
        "A crisp rustle of printed pages travels down the New York line.",
        "",
        "CLAIRE (V.O.)",
        f"David Alvarez verified your wire directly with Rafael Moura twenty minutes ago, Mr. Halek, and Samira just walked out of my office with ninety minutes of tape. For the record, Samira went in expecting a smooth Vegas hustle and came out surprised you didn't duck a single question. {sc('M', 'person_or_agent', 'npc_claire', 50, {'emotional': 'icy_institutional_enforcement -> stern_grudging_verification', 'knowledge_gained': 'moura_confirmed_6500_zero_nda_wire_and_samira_found_zero_active_coverup'}, 'Claire Bennett verifies zero-NDA Moura payout and Samira Patel hostile verification transcript')}",
        "",
        "Claire's tone stays unsentimental, sharp as glass.",
        "",
        "CLAIRE (V.O.)",
        f"Therefore, effective three-thirty Eastern, Hannah's co-byline suspension is lifted under her existing six-month probation, and Dennis's first-name-only escrow remains permanently sealed inside our legal vault. You also ought to know Dante Morales cold-called Samira's desk at ten a.m. trying to pitch a hit piece, and Samira hung up on him after checking his Clark County bribery docket. {sc('N', 'rule_or_effect', 'trg_disclosure_firewall_pact', 75, {'activation_status': 'active -> firing', 'intensity_level': 'hannah_co_byline_reinstated_dennis_escrow_sealed_rio_quote_printing_unfiltered'}, 'Claire lifts Hannah byline suspension and preserves Dennis escrow after zero-NDA verification', trigger_id='trg_disclosure_firewall_pact', targets=['npc_hannah', 'npc_claire', 'npc_dennis'])}",
        "",
        "Claire pauses one brisk beat before landing the real price.",
        "",
        "CLAIRE (V.O.)",
        f"Do not mistake this for absolution, Roman. Your exact sixteen-second March sixteenth quote mocking lonely tech buyers prints verbatim in section three of our December cover feature. Our readers will weigh it right beside your VIP card surrender and last night's breach disclosure. As for Hannah? My office reinstated her credit. Whether she opens her front door to you in San Francisco is strictly between the two of you. {sc('N', 'rule_or_effect', 'trg_rio_omission_detonator', 50, {'activation_status': 'active -> firing', 'intensity_level': 'manhattan_audit_cleared_but_hannah_personal_trust_still_unresolved'}, 'Claire closes institutional audit while leaving Hannah personal breach untouched', trigger_id='trg_rio_omission_detonator', targets=['npc_claire', 'npc_hannah', 'npc_dante'])}",
        "",
        "The line clicks silent. Beside the folded wire receipt, Roman opens an airline app showing one-way economy fares from Las Vegas to San Francisco tomorrow afternoon.",
    ])
    b37 = {
        "turn_metadata": {
            "beat_id": 37,
            "scene_title": "Paid Without a Gag",
            "location_id": "loc_vegas_bank_courtyard",
            "in_world_timestamp": "2026-10-28T15:30:00Z",
            "in_world_day_label": "Wednesday, Oct 28, 2026 | 3:30 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 15 minutes",
            "calendar_check": "Advances +7h15m monotonically from Wednesday 2026-10-28T08:15:00Z to Wednesday 2026-10-28T15:30:00Z; spatial shift to downtown Las Vegas bank courtyard verified.",
            "why_cut_here": "Cuts after Valeria's clearance closes the casino arc and Claire reinstates Hannah's byline while locking Roman's ugliest March 16 quote into December print—leaving only Hannah's personal door in Noe Valley unresolved.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Claire to reinstate Hannah's co-byline and preserve Dennis's escrow after paying the full real price; Claire wants airtight institutional proof with zero cover-up.",
                    "what_if_they_fail": "Hannah loses her feature to Samira Patel and Dennis's raw tape gets reopened; Roman absorbs permanent ruin with nothing salvaged.",
                    "why_now": "Twenty minutes after Rafael Moura confirmed the zero-NDA $6,500 wire and Samira finished briefing Claire.",
                },
                "value_charge_flip": "institutional disaster: - -> salvaged at brutal personal financial and public-print cost, with Hannah's heart still closed",
                "active_opposition_and_clock": "Unfiltered March 16 Rio quote locked for December print; personal savings under $3,200; Hannah's Noe Valley silence unresolved; Delgado & Dante quietly regrouping in Scottsdale.",
                "someone_behaves_badly": "Claire refuses any warmth or moral absolution, warning Roman coldly that his ugliest 2024 words will print verbatim in December regardless of how cleanly he paid Moura.",
            },
            "core_problem": "IS: Roman passed Manhattan's brutal audit and cleared Valeria's compliance board by paying cash, dignity, and public exposure—not charm. SHOULD: Passing an institutional test still cannot force Hannah to trust him again.",
            "pressure_and_dilemma": "Stay away from San Francisco to spare himself rejection while broke and exposed in print, OR buy an economy ticket to Noe Valley tomorrow and answer Hannah's hardest question face-to-face.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Roman drains his savings below $3,200 and accepts verbatim publication of his worst 2024 quote, burying the old Strip image completely.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis's first-name-only escrow locks permanently inside Pacific Monthly's legal vault.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "expired_explicitly",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Expires cleanly as Nadia Osei lifts Valeria's 72-hour suspension and refers Dante's Scottsdale shell to Nevada Gaming Enforcement.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Hannah's co-byline is reinstated under her 6-month probation after Roman clears every verification hurdle.",
                },
                {
                    "trigger_id": "trg_rio_omission_detonator",
                    "status": "firing",
                    "targets": ["npc_claire", "npc_hannah", "npc_dante"],
                    "interaction_or_collision": "Institutional sanction lifts, leaving only Hannah's independent personal trust clause unresolved.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "active_latent",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Remains armed in San Francisco awaiting Roman's unvarnished face-to-face explanation of his 40-second pause.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Nadia Osei lifted her suspension and opened a Nevada Gaming Enforcement file on Dante's Scottsdale LLC"],
                    "falsely_believes": ["She will never cross paths with Roman or Dante's mess again"],
                    "hides": ["Quiet professional satisfaction at surviving the audit spotless"],
                    "must_not_know": ["About Rafael Moura's wire or Dante's impending Scottsdale defamation stunt"],
                    "nested_tom": ["Valeria believes Roman will leave Las Vegas quietly tonight."],
                },
                "npc_claire": {
                    "knows": ["Roman paid Rafael Moura $6,500 with zero NDA and answered Samira Patel without dodging", "Dante tried pitching a smear call to Samira at 10:00 AM and was rejected"],
                    "falsely_believes": ["Dante Morales is legally finished after Samira hung up on him"],
                    "hides": ["Genuine respect for Samira's thoroughness and reluctant surprise at Roman's grit"],
                    "must_not_know": ["That Dante's Scottsdale attorney is drafting a retaliatory defamation complaint against Pacific Monthly and Roman ahead of Friday print lock"],
                    "nested_tom": ["Claire believes Hannah is reading Samira's raw transcript in San Francisco right now."],
                },
                "npc_hannah": {
                    "knows": ["Claire just emailed her reinstating her co-byline and attaching Samira Patel's raw 90-minute transcript", "Dennis emailed her unsolicited praising Roman's 10:30 PM breach disclosure to all 184 alumni"],
                    "falsely_believes": ["Roman might be too bruised or proud to fly to Noe Valley after Tuesday's cold hang-up"],
                    "hides": ["Complex relief tangled with one stubborn unanswered question about his forty-second silence"],
                    "must_not_know": ["That Roman is booking an economy ticket to San Francisco right now"],
                    "nested_tom": ["Hannah believes Roman thinks she still hasn't forgiven him."],
                },
            },
            "cause_and_effect": "Beat 36 public breach disclosure -> Because Roman clears Samira Patel's 90-minute hostile interrogation and pays Moura $6,500 with zero NDA while his court docket clears Valeria's compliance suspension, Claire reinstates Hannah's co-byline and seals Dennis's escrow -> Las Vegas is finished, leaving Roman almost broke and flying to San Francisco to face Hannah's one unanswered question.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Soften completely and praise Roman as a changed man.",
                    "original_chosen_reaction": "Confirm exact institutional verification cleanly, reinstate Hannah's credit without warmth, and remind Roman his ugliest March 16 quote still prints verbatim.",
                    "new_light_reframe": "Ensures Roman's redemption feels hard-won and genuinely expensive rather than sanitized.",
                    "voice_fingerprint_check": "Dry Manhattan editorial discipline ('Do not mistake this for absolution', 'prints verbatim in section three').",
                },
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Meet Roman for a sentimental farewell drink.",
                    "original_chosen_reaction": "Send one clipped, unsentimental thirty-second voice memo closing every account permanently.",
                    "new_light_reframe": "Gives Valeria a crisp, dignified final closure true to her character.",
                    "voice_fingerprint_check": "Brisk Strip executive closure ('Consider every ledger between us permanently closed', 'Stay off the Strip and stay smart').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing $3,180 left in his personal account produces an odd, quiet steadiness instead of panic—for the first time in five years he owes nobody a secret.",
                    "whole_life_pressure": "One night left in a modest downtown motel before flying economy to SFO tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Folded white wire receipt resting over his charcoal trousers; economy flight rows glowing on his cracked screen.",
                        "hearing": "Distant fountain splashing across the bank courtyard.",
                        "touch_and_kinesthetics": "Dry afternoon breeze cooling his collar.",
                        "smell": "Warm desert concrete and dry mesquite.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Hannah sliding Marcus's Phoenix card across the penthouse glass Monday night telling him her buzzer works better in the rain."],
                    "emotions": {
                        "surface_emotion": "weary_clear_headed_resolve",
                        "hidden_underlying_emotion": "honest_vulnerability_heading_into_noe_valley_without_a_single_shield",
                    },
                    "needs": ["Fly to San Francisco tomorrow and answer Hannah's question about the forty-second silence without flinching"],
                    "intentions": "Awaiting player move at Hannah's Noe Valley door Thursday evening.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dante",
                    "entity_type": "human",
                    "unconscious_effects": "Cornered rage at Nevada Gaming Enforcement opening a formal file on his Scottsdale entity pushes him into scorched-earth legal harassment.",
                    "whole_life_pressure": "Two Phoenix club promoters just paused his weekend table contracts after hearing whispers of the Strip ban.",
                    "sensory_perceptions": {
                        "sight": "Red-marked draft defamation complaint glowing on his Scottsdale lawyer's monitor.",
                        "hearing": "Furious hum of freeway traffic outside his Scottsdale office window.",
                        "touch_and_kinesthetics": "Cold glass desk edge under his knuckles.",
                        "smell": "Leather upholstery and sharp cologne.",
                        "taste": "Bitter iced tea.",
                    },
                    "triggered_memories": ["Valeria's exclusion notice and Samira Patel hanging up on him at 10:00 AM."],
                    "emotions": {
                        "surface_emotion": "cold_litigious_spite",
                        "hidden_underlying_emotion": "real_alarm_over_nevada_gaming_enforcement_subpoenas",
                    },
                    "needs": ["File a retaliatory Scottsdale defamation notice against Roman and Pacific Monthly ahead of print lock while Delgado freezes Roman's Phoenix venue"],
                    "intentions": "Coordinate with Victor Delgado's Phoenix venue contact and authorize his Scottsdale civil filing for Friday morning.",
                    "internal_monologue": "Samira hung up on me and Valeria sicced gaming enforcement on my LLC? Fine. Let Pacific Monthly explain a Scottsdale defamation filing to their libel insurers before December goes to press.",
                    "offscreen_activity": "Instructs his Scottsdale attorney to prepare a retaliatory defamation claim against Roman and Pacific Monthly while passing Marcus's workshop details to Victor Delgado's venue contact.",
                },
            ],
        },
        "screenplay_beat": {"script": s37},
        "player_handoff": {
            "active_dilemma": "Valeria cleared her suspension cleanly, Claire reinstated Hannah's co-byline and locked Dennis's escrow, and your ugliest March 16 Rio quote is set to print unfiltered in December. You have $3,180 left, one duffel bag, and Hannah's Noe Valley address in your coat pocket.",
            "prompt": "Time-skip twenty-eight hours to Thursday 7:40 PM in the San Francisco rain on 24th Street: when Hannah opens her Noe Valley apartment door still bruised from Tuesday's voice note, how do you answer her forty-second silence without performing remorse?",
        },
    }
    beats.append((p37, b37))

    # =========================================================================
    # BEAT 38: Recognition — Twenty-Fourth Street in the Rain (Time-skip #3: +28h 10m)
    # =========================================================================
    p38 = (
        "Time-skip twenty-eight hours and ten minutes to Thursday 7:40 PM inside Hannah's small, book-lined Noe Valley apartment as steady Pacific rain taps the bay window glass. "
        "I set my rain-damp duffel just inside her wooden entry hall, peel off my wet wool coat without stepping deeper into her living room uninvited, and meet her steady, unsoftened gaze cleanly: "
        "\"I am not here because Claire lifted your suspension, Hannah, and I did not bring a rehearsed speech. "
        "You asked Tuesday why I stayed silent for forty full seconds after hearing my own March sixteenth Rio voice memo, and here is the ugly answer without a single spin. "
        "For forty seconds my oldest reflex tried to call it drunken promoter banter so I would not have to watch respect drain out of your face. "
        "Catching myself wanting to shade the truth to you disgusted me worse than wiring my last six-five to Moura. "
        "I have three thousand dollars left, one honest twelve-person workshop planned in Phoenix, and my worst twenty twenty-four quote printing verbatim in December. Ask me anything else you still doubt.\""
    )
    s38 = "\n".join([
        "INT. HANNAH'S NOE VALLEY APARTMENT - EVENING",
        "",
        "Soft Pacific rain streaks tall bay windows overlooking quiet 24th Street trees. Warm lamp light falls over stacked paperbacks, a wooden dining table covered in copyedit pages, and a kettle resting on a compact stove. HANNAH (29) stands in a worn charcoal cardigan and jeans, arms loosely folded near the entry archway as Roman sets his damp duffel beside the doorframe and slips off his wet coat.",
        "",
        "ROMAN",
        f"I am not here because Claire lifted your suspension, Hannah, and I did not bring a rehearsed speech. You asked Tuesday why I stayed silent for forty full seconds after hearing my own March sixteenth Rio voice memo, and here is the ugly answer without a single spin. For forty seconds my oldest reflex tried to call it drunken promoter banter so I would not have to watch respect drain out of your face. Catching myself wanting to shade the truth to you disgusted me worse than wiring my last six-five to Moura. I have three thousand dollars left, one honest twelve-person workshop planned in Phoenix, and my worst twenty twenty-four quote printing verbatim in December. Ask me anything else you still doubt. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'noe_valley_apartment', 'emotional': 'weary_clear_headed_resolve -> unguarded_stripped_honesty'}, 'Roman arrives in Noe Valley with zero defenses and admits the exact ugly impulse behind his forty-second pause')}",
        "",
        "Rain ticks softly against the glass. Hannah studies his face without hurrying, taking in his rain-damp collar and the complete absence of Vegas posture.",
        "",
        "HANNAH",
        f"That right there is the only answer I would have believed, Roman. If you had walked up my stairs swearing you never once thought about spinning that audio, I would have handed your coat right back and wished you luck in Phoenix. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'iced_betrayed_distance -> sharp_thawing_recognition'}, 'Roman unfiltered admission of his 40-second temptation disarms Hannah suspicion cleanly')}",
        "",
        "She uncrosses her arms slowly and walks back toward the wooden table, picking up two printed pages from beside her laptop.",
        "",
        "HANNAH",
        f"I read Samira Patel's entire ninety-minute transcript last night. Twice. She pushed you hard on Rio, on Velvet's margins, on whether you kept Moura off-books to look cleaner for me. You didn't dodge once, and you didn't drag my name in to buy yourself sympathy. {sc('N', 'rule_or_effect', 'trg_rio_omission_detonator', 100, {'activation_status': 'active -> expired', 'intensity_level': 'both_institutional_and_personal_rio_omission_accounts_settled_cleanly'}, 'The Unlogged Rio Tape Clause closes completely as Hannah verifies Samira transcript and Roman unvarnished candor', trigger_id='trg_rio_omission_detonator', targets=['npc_claire', 'npc_hannah', 'npc_dante'])}",
        "",
        "She lays the second sheet beside the kettle: a crisp printed copy of Dennis's forwarded email showing Roman's 10:30 PM breach disclosure to all 184 alumni.",
        "",
        "HANNAH",
        f"And Dennis forwarded me the data-breach notice you sent a hundred and eighty-four clients at ten-thirty Tuesday night. You didn't tell me a word about Victor Delgado or Dennis's employer until after you blew up your own brand to freeze a Miami spam relay. {sc('N', 'rule_or_effect', 'trg_hannah_tell_tracker', 75, {'activation_status': 'active -> suppressed', 'intensity_level': 'disarmed_by_costly_unadvertised_integrity_and_honest_confession'}, 'Hannah routine detector disarms cleanly after verifying Roman silent sacrifice and raw confession', trigger_id='trg_hannah_tell_tracker', targets=['npc_hannah'])}",
        "",
        "Hannah reaches over and clicks the kettle switch down, turning back toward Roman with a dry, genuine half-smile warming her tired eyes.",
        "",
        "HANNAH",
        "Terrible parking out front, zero bottle minimums, and the radiator clicks like an old typewriter. Hang your wet coat on the brass hook, Halek. You actually made it to Noe Valley with nothing left to sell.",
    ])
    b38 = {
        "turn_metadata": {
            "beat_id": 38,
            "scene_title": "Twenty-Fourth Street in the Rain",
            "location_id": "loc_noe_valley_apartment",
            "in_world_timestamp": "2026-10-29T19:40:00Z",
            "in_world_day_label": "Thursday, Oct 29, 2026 | 7:40 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "28 hours 10 minutes",
            "calendar_check": "Advances +28h10m monotonically from Wednesday 2026-10-28T15:30:00Z to Thursday 2026-10-29T19:40:00Z; spatial shift from Las Vegas to Hannah's Noe Valley apartment in San Francisco verified.",
            "why_cut_here": "Cuts as Hannah clicks the kettle on and invites Roman to hang his coat on the brass hook—closing the painful Rio rift honestly before evening settles in.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "reframing_reveal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to answer Hannah's forty-second question with zero armor; Hannah wants certainty that Roman did not merely perform honesty for Manhattan's tape.",
                    "what_if_they_fail": "Roman walks back down 24th Street in the rain knowing Vegas broke the only real connection he cared about.",
                    "why_now": "Twenty-eight hours after Claire lifted the suspension, meeting face-to-face for the first time since Tuesday pre-dawn.",
                },
                "value_charge_flip": "trust & distance: iced fracture -> hard-won, unsentimental recognition",
                "active_opposition_and_clock": "December print lock looms; Dante and Victor Delgado are moving quietly against Roman's Phoenix workshop and Pacific Monthly offscreen.",
                "someone_behaves_badly": "Hannah refuses to let Roman inside the living room until he stands by the doorframe and answers the exact forty-second silence without glossing over his impulse to lie.",
            },
            "core_problem": "IS: Both adults have been burned by half-truths and polished performances. SHOULD: Authentic closeness requires owning even the ugly forty-second impulse to hide—not pretending to be cured overnight.",
            "pressure_and_dilemma": "Admit the humiliating truth that he was tempted to spin the voice note for forty seconds—risking losing Hannah completely—OR present a cleaner, nobler version of himself that her sharp instincts would spot instantly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Dennis's unsolicited email to Hannah proves that dropping manipulative framing created genuine adult respect without Roman advertising it.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis's privacy stands doubly protected—both in Pacific Monthly's escrow and against Delgado's dead Miami campaign.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Hannah confirms Claire reinstated her co-byline cleanly after Samira's transcript cleared Roman of any active cover-up.",
                },
                {
                    "trigger_id": "trg_rio_omission_detonator",
                    "status": "expired_explicitly",
                    "targets": ["npc_claire", "npc_hannah", "npc_dante"],
                    "interaction_or_collision": "Expires cleanly as both Claire's verification and Hannah's personal trust test are met honestly.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Disarms back to suppressed because Roman confessed the exact tempting impulse rather than performing saintliness.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman admitted the exact 40-second temptation to spin the audio", "Samira Patel's 90-minute transcript confirmed zero dodging", "Dennis forwarded her Roman's 10:30 PM breach notice to 184 alumni that stopped Victor Delgado"],
                    "falsely_believes": ["Both Victor Delgado and Dante Morales are neutralized for good"],
                    "hides": ["Deep, steady relief that Roman actually showed up on 24th Street with nothing left to sell"],
                    "must_not_know": ["That Delgado just contacted Marcus's Phoenix venue owner and Dante filed a Scottsdale defamation claim set to hit Claire's inbox Friday morning"],
                    "nested_tom": ["Hannah believes Roman knows she meant every single word when she told him to hang his coat up."],
                },
                "npc_dennis": {
                    "knows": ["AWS permanently terminated biscayneapex.io's mail relay", "Maya said yes to Saturday's vintage hi-fi swap meet in San Jose"],
                    "falsely_believes": ["Roman is safely starting his small Phoenix workshop next month without interference"],
                    "hides": ["Quiet pride at emailing Hannah the truth about what Roman sacrificed Tuesday night"],
                    "must_not_know": ["About Roman's March 16 Rio quote printing in December"],
                    "nested_tom": ["Dennis believes Hannah and Roman have finally earned some peace."],
                },
            },
            "cause_and_effect": "Beat 37 Manhattan reinstatement and economy flight -> Because Roman owns the ugly 40-second impulse to minimize Rio without performing remorse, and Hannah already verified Samira's transcript plus Dennis's silent praise, the Rio breach resolves honestly -> Hannah clicks the kettle on and welcomes Roman inside Noe Valley.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Throw the door wide and fall into his arms crying the second he shows up wet in the rain.",
                    "original_chosen_reaction": "Hold her ground at the archway until she hears the unvarnished truth about the 40-second pause, verify his unadvertised sacrifice through Dennis's email, and invite him in with understated dry warmth.",
                    "new_light_reframe": "Turns ordinary domestic gestures—clicking a kettle, pointing at a brass coat hook—into earned emotional intimacy.",
                    "voice_fingerprint_check": "Grounded Noe Valley wit ('only answer I would have believed', 'radiator clicks like an old typewriter', 'nothing left to sell').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Standing in a cramped rain-streaked apartment with zero status props makes his shoulders drop naturally for the first time all week.",
                    "whole_life_pressure": "Shoes soaked through from walking four blocks from the J-Church streetcar; only $3,180 in checking.",
                    "sensory_perceptions": {
                        "sight": "Yellow lamp light on stacks of paperback books; Hannah's steady eyes beside the whistling kettle.",
                        "hearing": "Rain drumming softly against the bay glass; metallic click of the radiator.",
                        "touch_and_kinesthetics": "Cold damp wool slipping off his forearms as he hangs his coat.",
                        "smell": "Wet San Francisco eucalyptus, paper, and warming tea.",
                        "taste": "Cool rain air.",
                    },
                    "triggered_memories": ["Monday morning in the Mirage penthouse staring down at thirty floors of glass and realizing how completely empty it felt."],
                    "emotions": {
                        "surface_emotion": "quiet_relieved_candor",
                        "hidden_underlying_emotion": "deep_grounded_gratitude_at_being_seen_clearly_without_performance",
                    },
                    "needs": ["Share an unhurried, unperformed evening in Hannah's actual world after four days of Vegas fire"],
                    "intentions": "Awaiting player move for the quiet evening in Noe Valley.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing him confess the forty-second temptation rather than claim perfection dissolves the last barrier of professional suspicion.",
                    "whole_life_pressure": "Claire's advance galley proofs are scheduled to drop into her inbox early tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Rain droplets shining on Roman's sleeves; his single scuffed duffel sitting neatly by the baseboards.",
                        "hearing": "Low rising murmur of water heating inside the stainless kettle.",
                        "touch_and_kinesthetics": "Soft knit of her charcoal cardigan sleeves warmed by the radiator.",
                        "smell": "Rain-soaked wool and cedar soap.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing on 24th Street alone in October drizzle imagining bringing someone honest up her stairs."],
                    "emotions": {
                        "surface_emotion": "dry_warm_recognition",
                        "hidden_underlying_emotion": "deep_steady_pull_toward_the_real_man_standing_in_her_hallway",
                    },
                    "needs": ["Pour hot tea, feed him something warm, and finally let the week stop ringing between them"],
                    "intentions": "Take two mugs from the shelf and spend the evening with Roman off every clock.",
                    "internal_monologue": "He told me the exact ugly forty-second truth instead of polishing himself up. And he never even bragged about freezing Delgado's mailer for Dennis. Alright, Halek. Come inside.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s38},
        "player_handoff": {
            "active_dilemma": "Hannah verified Samira's transcript and Dennis's unsolicited email, disarmed her suspicion cleanly, and welcomed you inside her rain-lit Noe Valley apartment with nothing left to sell or hide.",
            "prompt": "Ninety-five minutes later at 9:15 PM after quiet soup and tea by the rain-streaked bay window, with zero Vegas stagecraft or false promises between you, how do you meet Hannah in the warm stillness of her apartment?",
        },
    }
    beats.append((p38, b38))

    # =========================================================================
    # BEAT 39: Denouement / Contrast Breath — Rain on the Bay Window
    # (50% non-graphic soft-erotic sensual prose / 50% crisp HBO FADE TO BLACK)
    # =========================================================================
    p39 = (
        "Time-skip one hour and thirty-five minutes to Thursday 9:15 PM after we clear soup bowls from the cramped kitchen counter and turn off the overhead fixture, leaving only a single amber table lamp glowing beside the rain-streaked bay window. "
        "Hannah stands near the windowsill holding her half-empty mug, watching streetlight shimmer through wet eucalyptus leaves. "
        "I stop two steps away without crowding her space, voice quiet and completely unperformed: "
        "\"I am starting over from three thousand dollars, a twelve-person room in Phoenix, and an unforgiving December magazine profile, Hannah. "
        "No Strip penthouse, no smooth lines, and zero illusion that Tuesday did not bruise both of us. "
        "I came up your stairs because being in a quiet room with you in daylight feels more real than anything I built in five years of Vegas. "
        "Stay right here with me tonight.\""
    )
    s39 = "\n".join([
        "INT. HANNAH'S NOE VALLEY APARTMENT - NIGHT",
        "",
        "Steady rain beads down the bay window glass. One low amber table lamp casts warm gold across stacked paperbacks and narrow hardwood planks. HANNAH sets her ceramic mug gently onto the painted sill, her charcoal cardigan unbuttoned over a soft cotton tank, turning slowly toward Roman two steps away.",
        "",
        "ROMAN",
        f"I am starting over from three thousand dollars, a twelve-person room in Phoenix, and an unforgiving December magazine profile, Hannah. No Strip penthouse, no smooth lines, and zero illusion that Tuesday did not bruise both of us. I came up your stairs because being in a quiet room with you in daylight feels more real than anything I built in five years of Vegas. Stay right here with me tonight. {sc('W', 'person_or_agent', 'pc_roman', 50, {'emotional': 'unguarded_stripped_honesty -> quiet_unperformed_presence'}, 'Roman offers plain unperformed presence in Noe Valley with zero Vegas illusion')}",
        "",
        "Hannah crosses those two steps without hurrying, setting both warm palms cleanly over his chest where his shirt collar hangs open.",
        "",
        "HANNAH",
        f"Good. Because if you had promised me easy skies tonight, Halek, I would have laughed you right back down to the streetcar. I like three thousand dollars and a quiet radiator a whole lot better than bottle minimums. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'sharp_thawing_recognition -> warm_unguarded_closeness'}, 'Hannah steps directly into Roman space with grounded adult warmth')}",
        "",
        "Her palms glide smoothly up the sides of his neck, thumbs tracing slow, deliberate warmth along his jaw as she leans in. Her lips brush his mouth softly once, testing the stillness, before parting into a slow, unhurried kiss.",
        "",
        "HANNAH",
        "Wait. Breathe with me for a second. Feel how different this is from Monday night when both of us knew a storm was knocking at midnight?",
        "",
        "Roman's palms settle steady along her waist as she eases the soft charcoal cardigan off her shoulders onto the armchair. Warmth gathers against his hands as she presses closer, guiding his mouth slowly down from her lips along the warm curve of her neck to the hollow of her collarbone, exhaling softly against his ear.",
        "",
        "HANNAH",
        "Stay right there. No clock on the dresser, nobody watching an elevator feed, nobody keeping score in the next room.",
        "",
        "Her fingers slide gently into his hair, tilting his face back up to meet her mouth again, breath warm against his cheek as his palms caress slowly down her spine. She takes his hand without rushing and leads him two quiet steps through the narrow archway toward the dim bedroom lamp.",
        "",
        "HANNAH",
        f"Close the hallway door, Roman. December prints whenever Claire locks the galleys. Tonight belongs strictly to Twenty-Fourth Street. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'warm_unguarded_closeness -> deeply_grounded_mutual_intimacy', 'social_relational': 'chooses_authentic_unperformed_closeness_in_san_francisco'}, 'Both adults share deeply grounded consensual intimacy far from Strip gamesmanship')}",
        "",
        "Warm skin meets warm skin in the soft amber glow as her lips find his again, unhurried and deeply present, while her free hand reaches across the nightstand and clicks the bedside lamp dark.",
        "",
        "FADE TO BLACK.",
    ])
    b39 = {
        "turn_metadata": {
            "beat_id": 39,
            "scene_title": "Rain on the Bay Window",
            "location_id": "loc_noe_valley_bedroom",
            "in_world_timestamp": "2026-10-29T21:15:00Z",
            "in_world_day_label": "Thursday, Oct 29, 2026 | 9:15 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances +1h35m monotonically from Thursday 2026-10-29T19:40:00Z to Thursday 2026-10-29T21:15:00Z; continuous inside Hannah's Noe Valley apartment.",
            "why_cut_here": "Cuts via crisp HBO FADE TO BLACK as Hannah turns the bedside lamp dark after an unhurried, non-graphic sensual threshold grounded in authentic mutual choice.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants authentic, unperformed closeness stripped of Vegas theater; Hannah wants real unhurried intimacy free of clocks, surveillance, and performance.",
                    "what_if_they_fail": "They stay trapped inside cautious distance shaped by Las Vegas paranoia.",
                    "why_now": "Both institutional and personal Rio reckonings just cleared, giving them one rare night in Noe Valley before Friday's advance galleys arrive.",
                },
                "value_charge_flip": "cautious thaw: guarded -> deeply grounded mutual intimacy contrasting sharply with Strip transaction",
                "active_opposition_and_clock": "Advance December galley proofs arrive Friday morning; Dante Morales and Victor Delgado are moving offscreen against Roman's Phoenix workshop and Pacific Monthly.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Las Vegas conditioned Roman to treat closeness as a conquest scored by status and compliance. SHOULD: Real intimacy exists only when both adults drop every scoreboard and choose each other in ordinary daylight and rain.",
            "pressure_and_dilemma": "Risk genuine tenderness while broke and bracing for December's unforgiving print profile, letting the quiet reality of Noe Valley replace the neon rush of the Strip.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Every piece of Velvet's transactional mirror sits miles away in Nevada; Roman's choice of ordinary grounded presence stands in quiet contrast to Strip hedonism.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis's privacy remains locked safely in escrow while Hannah takes her first off-duty breath all week.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Advance December galley proofs drop tomorrow morning under Hannah's reinstated co-byline.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman has $3,180 left, a 12-person Phoenix workshop planned, and zero Vegas armor left", "Claire's advance galley proofs arrive early Friday morning"],
                    "falsely_believes": ["Friday morning holds only ordinary copyediting on the advance proofs"],
                    "hides": ["Quiet wonder at how deeply steady she feels letting Roman into her actual home"],
                    "must_not_know": ["That Dante's Scottsdale attorney is filing a retaliatory defamation claim against Pacific Monthly and Roman overnight"],
                    "nested_tom": ["Hannah believes Roman finally understands why ordinary presence beats every VIP room on the Strip."],
                },
                "npc_claire": {
                    "knows": ["Finalized December advance galley proofs for morning distribution to Hannah and Pacific Monthly legal"],
                    "falsely_believes": ["The December cover feature is sailing cleanly into final print lock"],
                    "hides": ["Satisfaction that Dennis's escrow and Hannah's reporting survived intact"],
                    "must_not_know": ["That Dante Morales's Scottsdale legal notice hits Pacific Monthly's general counsel inbox at 6:45 AM Friday"],
                    "nested_tom": ["Claire believes Roman has already absorbed his worst public hit."],
                },
            },
            "cause_and_effect": "Beat 38 unvarnished Noe Valley confession -> Because neither hides behind performance, clocks, or Strip illusions, both adults cross into deeply grounded sensual intimacy -> Crisp HBO fade-to-black sets up the sharp Friday morning contrast when Vegas follows them to San Francisco.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Deliver melodramatic romance vows or breathless purple prose.",
                    "original_chosen_reaction": "Stay dry, tactile, and deeply human—teasing him lightly about radiators over bottle minimums while choosing slow, unhurried sensual warmth before switching the lamp dark.",
                    "new_light_reframe": "Balances non-graphic soft-erotic physical closeness with crisp HBO restraint and character-specific warmth.",
                    "voice_fingerprint_check": "Unmistakable Hannah cadence ('laughed you right back down to the streetcar', 'quiet radiator', 'belongs strictly to Twenty-Fourth Street').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "No impulse to calibrate posture, angle a shoulder, or test compliance—pure absorption in tactile closeness and honest warmth.",
                    "whole_life_pressure": "Phoenix workshop venue confirmation due from Marcus tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Amber lamp light warming Hannah's collarbones and dark hair against the rain-darkened window.",
                        "hearing": "Soft rain against glass and Hannah's quiet breath beside his ear.",
                        "touch_and_kinesthetics": "Warm palms sliding along his jawline; soft cotton and warm skin beneath his hands at her waist.",
                        "smell": "Rain air, faint Earl Grey, and warm skin.",
                        "taste": "Soft warmth of her lips.",
                    },
                    "triggered_memories": ["Friday night's loud Strip lounge bass—suddenly sounding like noise from another lifetime."],
                    "emotions": {
                        "surface_emotion": "unhurried_warm_presence",
                        "hidden_underlying_emotion": "deep_quiet_certainty_that_this_real_closeness_is_worth_every_dollar_he_lost",
                    },
                    "needs": ["Be fully present with Hannah tonight without a single hidden motive"],
                    "intentions": "Awaiting player move for Friday morning in the Noe Valley kitchen.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Completely unguarded for the first time since Friday night because nothing between them is staged or leveraged.",
                    "whole_life_pressure": "Morning coffee beans running low on the top shelf; 8:00 AM editorial galley review with Claire.",
                    "sensory_perceptions": {
                        "sight": "Soft amber reflection across Roman's eyes as she switches the bedside lamp off.",
                        "hearing": "Click of the brass lamp switch; gentle rain outside 24th Street.",
                        "touch_and_kinesthetics": "Steady warmth of his hands along her waist and spine; his lips warm against her neck.",
                        "smell": "Cedar soap and San Francisco rain.",
                        "taste": "Warm closeness.",
                    },
                    "triggered_memories": ["Monday night in the Strip penthouse when danger sat right outside the bedroom door—contrasting cleanly with the peace of her own quiet room."],
                    "emotions": {
                        "surface_emotion": "warm_unhurried_certainty",
                        "hidden_underlying_emotion": "quiet_tender_joy_at_feeling_both_completely_seen_and_completely_equal",
                    },
                    "needs": ["Share unhurried physical and emotional closeness without any scoreboard in the room"],
                    "intentions": "Switch the bedside lamp off and stay close through the rainy San Francisco night.",
                    "internal_monologue": "No velvet, no elevator cameras, no Vegas tricks. Just rain on the bay window and a man who finally learned how to stand still.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s39},
        "player_handoff": {
            "active_dilemma": "After an unhurried, unperformed night together in Noe Valley, morning light is rising over 24th Street—and both Claire Bennett's December advance galleys and Marcus's Phoenix workshop update are about to land on the kitchen table.",
            "prompt": "Fade in Friday morning at 7:15 AM in Hannah's sunlit Noe Valley kitchen as two alerts hit simultaneously—Claire's advance galley proofs with a surprise legal warning from Scottsdale, and Marcus texting that your Phoenix workshop deposit just got frozen. How do you meet the Act III storm together?",
        },
    }
    beats.append((p39, b39))

    # =========================================================================
    # BEAT 40: Cliffhanger — The Advance Galley and the Phoenix Wire
    # (FADE IN: aftermath + Act II -> Act III launchpad)
    # =========================================================================
    p40 = (
        "Fade in ten hours later at Friday 7:15 AM in Hannah's sunlit Noe Valley kitchen. "
        "Morning fog lifts past the eucalyptus trees outside while two mugs of pour-over coffee steam across the wooden table between us. "
        "My phone buzzes beside my plate with a worried text from Marcus in Phoenix—our twelve-person workshop deposit just got frozen overnight after an anonymous Miami packet hit his Scottsdale venue owner—at the exact second Claire Bennett's red-flagged email lands on Hannah's open laptop. "
        "I don't hide Marcus's message or reach for a slick Vegas counter-ploy. I slide my phone face-up across the wood straight beside Hannah's coffee mug and speak evenly: "
        "\"Vegas didn't stay in Nevada, Hannah. Marcus's venue owner in Scottsdale just froze my twelve-person workshop deposit after someone from Victor Delgado's Miami network emailed him a pre-publication Rio smear dossier overnight. "
        "Now turn your screen around and read me that red banner from Claire Bennett, because my gut says Dante Morales did not sit quietly after Nevada Gaming Enforcement opened his file.\""
    )
    s40 = "\n".join([
        "FADE IN:",
        "",
        "INT. HANNAH'S NOE VALLEY KITCHEN - MORNING",
        "",
        "Clean San Francisco morning light slants over wooden floorboards and two steaming ceramic mugs of pour-over coffee. HANNAH sits barefoot in an oversized grey T-shirt and her charcoal cardigan, hair sleep-tousled, staring sharply at a red-flagged email from Manhattan on her open laptop. Roman sits across from her in a plain dark henley, sliding his buzzing phone face-up beside her saucer.",
        "",
        "ROMAN",
        f"Vegas didn't stay in Nevada, Hannah. Marcus's venue owner in Scottsdale just froze my twelve-person workshop deposit after someone from Victor Delgado's Miami network emailed him a pre-publication Rio smear dossier overnight. Now turn your screen around and read me that red banner from Claire Bennett, because my gut says Dante Morales did not sit quietly after Nevada Gaming Enforcement opened his file. {sc('W', 'group_or_faction', 'grp_velvet_cohort', 75, {'resources': 'phoenix_12_person_workshop_deposit_frozen_by_delgado_venue_smear', 'alert_level': 'retaliatory_scottsdale_off_strip_attack_live'}, 'Victor Delgado Miami smear freezes Roman honest Phoenix workshop deposit overnight')}",
        "",
        "Hannah glances down at Marcus's worried text first, then rotates her laptop smoothly across the sunlit wood so the advance galley PDF and Claire's red legal header face Roman.",
        "",
        "HANNAH",
        f"First, the clean half so neither of us loses our footing. Claire locked the December advance galleys at six a.m. Eastern. Dennis is strictly 'Dennis, a Silicon Valley engineer' with zero traceable breadcrumbs, Valeria's casino doesn't exist anywhere on the page, and your March sixteenth Rio quote sits verbatim in section three right beside your Monday VIP card surrender and Tuesday's alumni breach warning. It is brutal, Roman, and it is completely fair. {sc('W', 'object', 'obj_advance_galley', 75, {'spatial_location': 'hannah_laptop_noe_valley_kitchen', 'functional_or_digital_state': 'december_pacific_monthly_galley_locked_dennis_safe_rio_quote_unfiltered'}, 'December Pacific Monthly advance galleys lock with Dennis protected and Roman Rio quote unfiltered')}",
        "",
        "She taps the second email tab beneath the galley PDF, her reporter focus snapping crisp and luminous in the bright morning light.",
        "",
        "HANNAH",
        f"Now here is why Claire's red flag hit ten minutes ago. At six-forty-five this morning, Dante Morales's Scottsdale attorney served Pacific Monthly's general counsel, and copied your Nevada LLC agent, with a pre-publication defamation and tortious-interference claim demanding Claire kill section four before Monday's print lock. {sc('W', 'object', 'obj_dante_defamation_claim', 100, {'spatial_location': 'pacific_monthly_legal_and_nevada_agent_inbox', 'functional_or_digital_state': 'dante_retaliatory_scottsdale_defamation_suit_targeting_roman_and_pacific_monthly'}, 'Dante Morales files retaliatory Scottsdale defamation claim targeting both Roman and Pacific Monthly')}",
        "",
        "She takes a calm sip of hot coffee, tapping Marcus's text beside her saucer with two fingertips.",
        "",
        "HANNAH",
        f"Notice the timing? Delgado poisons your Scottsdale venue at midnight, and Dante files a Scottsdale defamation stunt at sunrise to scare our libel insurers into yanking the bribery trail before Nevada Gaming Enforcement finishes pulling Dante's bank records. {sc('N', 'rule_or_effect', 'trg_disclosure_firewall_pact', 50, {'activation_status': 'active -> firing', 'intensity_level': 'dante_scottsdale_defamation_claim_tests_pacific_monthly_print_lock'}, 'Dante retaliatory Scottsdale filing puts Pacific Monthly Monday print lock under acute legal pressure', trigger_id='trg_disclosure_firewall_pact', targets=['npc_hannah', 'npc_claire', 'npc_dennis'])}",
        "",
        "Hannah sets her ceramic mug gently onto the table and looks straight across the sunlit wood at Roman with dry, formidable amusement.",
        "",
        "HANNAH",
        f"Pacific Monthly's lawyers are calling Claire at nine a.m. to decide whether they fight Dante's bluff or cut section four cleanly to avoid an Arizona court fight, which would also leave Delgado's smear hanging over your Phoenix rebuild. Tell me straight over coffee, Halek: how do you fight two sharks in Scottsdale without ever picking that old silver ring back up? {sc('N', 'rule_or_effect', 'trg_status_mirror', 50, {'activation_status': 'active -> firing', 'intensity_level': 'act_three_scottsdale_test_fighting_back_in_daylight_without_old_velvet_playbook'}, 'Act III crucible launches as Dante and Delgado attack Roman real rebuild and Hannah story simultaneously', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
    ])
    b40 = {
        "turn_metadata": {
            "beat_id": 40,
            "scene_title": "The Advance Galley and the Phoenix Wire",
            "location_id": "loc_noe_valley_kitchen",
            "in_world_timestamp": "2026-10-30T07:15:00Z",
            "in_world_day_label": "Friday, Oct 30, 2026 | 7:15 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "10 hours",
            "calendar_check": "Advances +10h00m monotonically overnight from Thursday 2026-10-29T21:15:00Z to Friday 2026-10-30T07:15:00Z; continuous inside Hannah's Noe Valley kitchen.",
            "why_cut_here": "Cuts on the crisp Act II-to-Act III cliffhanger: Dennis is safe and the galleys are fair, yet Delgado froze Roman's honest Phoenix rebuild while Dante served a Scottsdale defamation claim threatening Monday's print lock.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dante and Delgado want to kill section four's bribery trail and starve Roman's Phoenix rebuild before Nevada Gaming Enforcement closes in; Roman and Hannah want to protect Monday's print lock and Roman's honest workshop without slipping back into dirty Vegas games.",
                    "what_if_they_fail": "Pacific Monthly's libel insurers cut section four (leaving Dante untouched) and Delgado's smear kills Roman's clean Phoenix workshop before day one.",
                    "why_now": "Pacific Monthly's general counsel convenes at 9:00 AM Eastern, less than two hours from now, ahead of Monday's print lock.",
                },
                "value_charge_flip": "peaceful Noe Valley morning: + -> hit sharply by coordinated Scottsdale legal and commercial counterstrike",
                "active_opposition_and_clock": "9:00 AM Pacific Monthly libel-counsel review; Monday December print lock; Marcus's frozen Phoenix venue deposit; Dante's Scottsdale defamation filing.",
                "someone_behaves_badly": "Dante Morales weaponizes an Arizona pre-publication defamation bluff right as Victor Delgado poisons Roman's honest 12-person Phoenix workshop overnight.",
            },
            "core_problem": "IS: Leaving Vegas cleanly did not erase the enemies Roman made by burning the old playbook—now Dante and Delgado are attacking both Hannah's published truth and Roman's honest future in Scottsdale. SHOULD: Fighting back cleanly in daylight requires real courage, public proof, and alliance rather than old manipulative routines.",
            "pressure_and_dilemma": "Watch Pacific Monthly's insurers gut section four and let Delgado kill the Phoenix workshop quietly, OR step straight back into Scottsdale daylight alongside Claire's legal desk using sworn Clark County records and Nevada Gaming Enforcement's live file.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Launches Act III's ultimate test: defending an honest livelihood against Miami and Scottsdale sharks without reverting to Velvet manipulation.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Advance galleys confirm Dennis's first-name-only anonymity and Valeria's casino invisibility held 100% intact.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Dante's Scottsdale defamation filing directly threatens section four ahead of Monday's print lock, testing Claire's general counsel at 9:00 AM.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["December advance galleys protect Dennis and Valeria completely while printing Roman's March 16 Rio quote verbatim", "Dante Morales filed a pre-publication Scottsdale defamation claim at 6:45 AM targeting section four", "Delgado's Miami network froze Marcus's Phoenix workshop deposit overnight"],
                    "falsely_believes": ["Pacific Monthly's libel counsel might hesitate unless primary Nevada Gaming Enforcement corroboration arrives before Monday"],
                    "hides": ["Fierce quiet excitement realizing she and Roman now face Scottsdale side by side as equals with zero secrets left between them"],
                    "must_not_know": ["What specific evidence Nevada Gaming Enforcement already pulled from Devon Reyes's Zelle bank trail"],
                    "nested_tom": ["Hannah believes Roman knows they cannot let Dante intimidate Claire's insurers without losing everything they paid for this week."],
                },
                "npc_claire": {
                    "knows": ["Dante Morales's Scottsdale attorney served a pre-publication defamation demand at 6:45 AM", "General counsel meets at 9:00 AM Eastern"],
                    "falsely_believes": ["Roman might refuse to sign an Arizona anti-SLAPP declaration after seeing his harsh section-three Rio quote"],
                    "hides": ["Cold determination not to let a Vegas promoter bully Pacific Monthly out of a verified story"],
                    "must_not_know": ["That Roman is sitting right beside Hannah in Noe Valley reading the galley proofs over coffee"],
                    "nested_tom": ["Claire believes Dante thinks magazine insurers always fold forty-eight hours before print lock."],
                },
                "npc_dante": {
                    "knows": ["His Scottsdale defamation notice hit Manhattan legal at 6:45 AM", "Delgado's contact froze Roman's Phoenix workshop venue overnight"],
                    "falsely_believes": ["Roman is broke, humiliated by section three, and too isolated to fight an Arizona lawsuit"],
                    "hides": ["Growing panic over Nevada Gaming Enforcement's pending subpoena into Apex Hospitality Scottsdale"],
                    "must_not_know": ["That Tarek already handed Judge Castellano screenshots of Dante's $9,000 cash transfer and Brickell wire handle"],
                    "nested_tom": ["Dante believes Pacific Monthly will quietly trim section four by noon to keep their December print schedule clean."],
                },
            },
            "cause_and_effect": "Beat 39 quiet Noe Valley intimacy -> Because Delgado vowed Phoenix retaliation on Wednesday and Dante faces Nevada Gaming Enforcement scrutiny, both strike simultaneously Friday morning via a frozen Scottsdale deposit and a pre-publication defamation claim -> Roman and Hannah sit across the sunlit kitchen table facing Act III together in daylight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Panic over the defamation lawsuit or hide Roman's harsh section-three quote to spare his feelings.",
                    "original_chosen_reaction": "Tell him straight that section three is brutal and fair, lay out Dante's coordinated Scottsdale legal bluff cleanly, and ask him over coffee how they counter without the old velvet tricks.",
                    "new_light_reframe": "Establishes them as razor-sharp adult equals launching into Act III with complete transparency.",
                    "voice_fingerprint_check": "Crisp investigative clarity ('brutal, Roman, and it is completely fair', 'scare our libel insurers', 'without ever picking that old silver ring back up').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Facing a coordinated Scottsdale counterattack over quiet morning coffee feels completely different from Monday—zero panic, zero lonely performance, clear-eyed resolve.",
                    "whole_life_pressure": "Only $3,180 in checking; Marcus waiting on a reply about the frozen Scottsdale venue deposit; 9:00 AM Pacific Monthly legal review approaching.",
                    "sensory_perceptions": {
                        "sight": "Bright morning fog thinning over Noe Valley eucalyptus trees; Claire's red legal header beside Marcus's text on the warm wood table.",
                        "hearing": "Distant chime of the J-Church streetcar descending 24th Street.",
                        "touch_and_kinesthetics": "Warm ceramic coffee mug resting against his palms.",
                        "smell": "Fresh dark pour-over coffee and damp coastal pine.",
                        "taste": "Crisp black coffee.",
                    },
                    "triggered_memories": ["Leaving the hammered silver ring inside a plastic trash tray on the stripped penthouse floor Tuesday night."],
                    "emotions": {
                        "surface_emotion": "calm_formidable_clarity",
                        "hidden_underlying_emotion": "quiet_steady_determination_to_defend_both_hannah_story_and_his_honest_rebuild_in_daylight",
                    },
                    "needs": ["Decide how to defeat Dante's Scottsdale defamation bluff and unfreeze Marcus's Phoenix workshop before Monday's print lock"],
                    "intentions": "Awaiting player move for Chunk 5 (Act III Scottsdale & Print-Lock Counterstrike).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Roman lay Marcus's text face-up beside her mug without flinching confirms the old secrecy is genuinely dead.",
                    "whole_life_pressure": "9:00 AM Eastern legal huddle with Claire Bennett and Pacific Monthly general counsel in less than two hours.",
                    "sensory_perceptions": {
                        "sight": "Morning sun catching Roman's steady hands beside the laptop; red galley markups aligned neatly in section three.",
                        "hearing": "Soft hum of the refrigerator and distant San Francisco morning traffic.",
                        "touch_and_kinesthetics": "Warm wool cardigan over her shoulders; cool painted table edge.",
                        "smell": "Pour-over coffee and crisp Pacific morning air.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Monday morning at 6:52 AM when they fought side by side against the 7:00 AM clock—only now without a single secret wall left between them."],
                    "emotions": {
                        "surface_emotion": "sharp_grounded_amusement",
                        "hidden_underlying_emotion": "fierce_pride_in_how_cleanly_they_both_stand_in_daylight_now",
                    },
                    "needs": ["Prepare for Claire's 9:00 AM libel-counsel call and see what daylight countermove Roman brings to Scottsdale"],
                    "intentions": "Wait over coffee to hear Roman's clean strategic read before dialing Manhattan.",
                    "internal_monologue": "Delgado froze Phoenix at midnight and Dante served New York at six-forty-five. They still think Roman Halek only knows how to win in dark rooms. Let's see what happens when he hits back in broad daylight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s40},
        "player_handoff": {
            "active_dilemma": "The December advance galleys protect Dennis and Valeria completely while printing your March 16 Rio quote verbatim—and simultaneously Victor Delgado's Miami network froze your honest 12-person Phoenix workshop deposit overnight while Dante Morales served Pacific Monthly with a retaliatory Scottsdale defamation claim ahead of 9:00 AM legal review.",
            "prompt": "With less than two hours before Pacific Monthly's libel counsel decides whether to fight Dante's Scottsdale bluff or gut section four, how do you dismantle Dante and Delgado in broad daylight without touching the old velvet playbook?",
        },
    }
    beats.append((p40, b40))

    return beats


CHUNK_04_ARC_SUMMARY = {
    "chunk_index": 4,
    "beat_range": "29-40",
    "timespan": "2026-10-27T05:50:00Z -> 2026-10-30T07:15:00Z",
    "summary": (
        "After Hannah flew to San Francisco under strict probation Tuesday dawn, Roman exposed Tarek's page-4 perjury "
        "before Judge Castellano via the Oct 21 Apex Social LLC filing, dissolving the $18,400 freeze and arming a "
        "48-hour alumni recall order. Tarek flipped Miami buyer Victor Delgado while revealing Dante's PI obtained "
        "Roman's unlogged March 16, 2024 Rio voice note and $6,500 tab from Rafael Moura. Roman handed Valeria sworn "
        "court proof clearing her compliance suspension, then hit Act II collapse when Delgado scraped Dennis's "
        "employer and Claire suspended Hannah's byline. Confessing to Dennis, Roman sent a 184-alumni breach notice "
        "killing Delgado's mailer, cleared Samira Patel's audit, wired Moura $6,500 without an NDA, and reconciled in "
        "Noe Valley before Dante's Scottsdale defamation suit and a Phoenix venue freeze struck Friday."
    ),
}


def main() -> None:
    # Load reproducibly from Chunk 3 checkpoint (beat_count == 28).
    # If world_state.json is missing or beat_count != 28, rebuild Chunk 3 cleanly first.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 28:
            import build_chunk_03

            build_chunk_03.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_03

        build_chunk_03.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 28, f"Expected Chunk 3 checkpoint beat_count == 28, got {engine.beat_count}"

    beats = build_chunk_04_beats()
    assert len(beats) == 12, f"Expected 12 beats in Chunk 4, got {len(beats)}"

    chunk4_visible_words = 0
    chunk4_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=29):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics["clean_words"]
        print(
            f"Beat {offset:02d} ({beat_json['turn_metadata']['scene_title']}): "
            f"ok={v.ok} errors={len(v.errors)} warnings={len(v.warnings)} metrics={v.metrics}"
        )
        if v.errors:
            for err in v.errors:
                print(f"  ERROR: {err}")
        if v.warnings:
            for warn in v.warnings:
                print(f"  WARN:  {warn}")
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert len(v.warnings) == 0, f"Beat {offset} produced warnings: {v.warnings}"
        assert 350 <= clean_words <= 500, (
            f"Beat {offset} visible word count {clean_words} outside required 350-500 range"
        )

        rec = engine.apply_beat(player_input, beat_json)
        chunk4_visible_words += rec["visible_words"]
        chunk4_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            **v.metrics,
        })

    assert engine.beat_count == 40, f"Expected 40 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 40, f"Expected 40 beat_log entries, got {len(engine.beat_log)}"

    # Append factual ~120-word Chunk 4 chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_04_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=5,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_05_handoff.md",
    )

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active", "suppressed")
    ]
    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "chunk_04_beats": len(beats),
        "chunk_04_visible_words": chunk4_visible_words,
        "chunk_04_words_with_notes": chunk4_words_with_notes,
        "total_visible_words_all_40": total_visible_words,
        "total_words_with_notes_all_40": total_words_with_notes,
        "approx_visible_tokens_all_40": sp_info["approx_visible_tokens"],
        "arc_summary_word_count": len(CHUNK_04_ARC_SUMMARY["summary"].split()),
        "active_or_suppressed_triggers_count": len(active_triggers),
        "all_triggers": {tid: tr.status for tid, tr in engine.triggers.items()},
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "qa_items": qa_info["total_qa_items"],
        "per_beat_metrics": per_beat_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_04.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": str(sp_info["out_path"]),
            "benchmark_qa": str(qa_info["out_path"]),
            "chunk_05_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 04 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

