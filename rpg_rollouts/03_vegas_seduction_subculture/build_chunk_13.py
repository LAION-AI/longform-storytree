#!/usr/bin/env python3
"""Build & Validate Chunk 13 - Season 3 Act III: 'The Six-Million-Dollar Convertible Note & The March Clocks' (Beats 161-176) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 12 Season 3 Act II checkpoint (beat_count == 160)
- Auto-rebuilds via build_chunk_12.py if beat_count != 160 for 100% deterministic reproducibility
- Advances 16 sequential Season 3 Act III beats (Beats 161-176, Thu Feb 25 - Sun Feb 28 / Mon Mar 1, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Honors EVERY permanent Season 1-2-3 scar with zero windfall resets:
  - Roman liquid checking drops from $2,580 to $2,219 after $145 flight rebooking + two extra $108 Greenpoint nights
    while Stripe finishes unwinding at 12:01 AM Monday March 1
  - Kyle honors his $10,000 Scottsdale NDA cleanly without breaching a word
  - Maya's permanent $15,000 Q1 loss, Ray Mendoza's $4,200 January loss, and Camila Duarte's 24-month decree remain real
- Plants 2 new intricate conditional triggers (`trg_s3_california_subpoena_attrition`,
  `trg_s3_convertible_note_shadow_merger`), cleanly retires `trg_s3_investor_revolt_buyout_trap` once Halvorsen
  ratifies Brent Gallagher and scapegoats Jonah Beckwith, and collides all active triggers live across 4 jurisdictions
- Includes 1 deeply earned consensual adult sensual sequence (Beat 169 -> Beat 170 morning aftermath)
  balancing 50% non-graphic soft-erotic literary prose with 50% crisp HBO fade-to-black
- Locks an irreversible Season 3 Act III Cliffhanger (Beat 176) on the eve of the Season 3 Finale (Chunk 14, Beats 177-192)
"""

from __future__ import annotations

import json
import re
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
from rpg_pipeline.state_engine import RPGStateEngine, extract_inline_state_changes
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


def true_dialogue_ratio(clean_script: str) -> float:
    """Measure strict dialogue ratio where blank lines terminate dialogue blocks."""
    dial_words = 0
    action_words = 0
    in_dial = False
    for raw in (clean_script or "").splitlines():
        ln = raw.strip()
        if not ln:
            in_dial = False
            continue
        if re.match(r"^(?:INT\.|EXT\.|INT\./EXT\.|CUT TO:|FADE|SMASH TO)", ln):
            in_dial = False
            continue
        if re.match(r"^[A-Z][A-Z0-9 .'\-]{1,32}(\s*\([^)]+\))?$", ln) and not re.search(r"[.!?]$", ln):
            in_dial = True
            continue
        if in_dial and ln.startswith("(") and ln.endswith(")"):
            action_words += len(ln.split())
            continue
        if in_dial:
            dial_words += len(ln.split())
        else:
            action_words += len(ln.split())
    total = dial_words + action_words
    return round(dial_words / total, 3) if total else 0.0


def build_chunk_13_beats() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 161: The Unsigned Blue Tab
    # (Thu Feb 25, 2027, 8:55 AM EST / 13:55 UTC - Miriam Cho Law Office)
    # =========================================================================
    p161 = (
        "Fifteen minutes later at Thursday, February 25, 2027 at 8:55 AM EST (13:55 UTC), I set Sutter and O'Brien's freshly served Northern District of California federal witness subpoena squarely beside Dr. Jonah Beckwith's unsigned blue-tabbed six-million-dollar convertible note on Miriam Cho's oak desk while Miriam's frosted side conference room stays sealed completely shut. "
        "Across from me, Jonah's personal corporate attorney Howard Park (forty-nine, crisp charcoal pinstripe, zero sentiment) reaches forward to slide the blue-tabbed term sheet back an inch toward his own elbow as I finish clicking the hundred-forty-five-dollar airline change fee on my phone to push my Phoenix flight to Saturday afternoon alongside two extra Greenpoint hotel nights, dropping my liquid checking to two thousand two hundred nineteen dollars. "
        "I set my phone face-down beside my ringless left hand and address both men and Miriam completely flat: "
        "\"I just burned three hundred sixty-one dollars out of twenty-five eighty moving my Phoenix flight to Saturday afternoon so I do not run out of New York ahead of a federal subpoena, Mr. Park. "
        "Do not pull that blue-tabbed paper back across oak like it is a party favor. "
        "Greg Halvorsen already blamed Jonah in print for Clause Nine-B and handed twelve cities to Brent Gallagher. "
        "Miriam, tell me straight whether Nikhil Rao can actually drag me three thousand miles to San Jose Tuesday under Rule Forty-Five, and Jonah, tell us plainly where the signed execution copy of Alder Growth Ventures' six-million-dollar note sits right now.\""
    )
    s161 = "\n".join([
        "INT. MIRIAM CHO LAW OFFICE, MANHATTAN - MORNING",
        "",
        "Cold light hits oak. HOWARD PARK, 49, rests two fingers on the blue-tabbed term sheet beside DR. JONAH BECKWITH while MIRIAM CHO reads Roman's federal subpoena.",
        "",
        "ROMAN",
        "I just burned three hundred sixty-one dollars out of twenty-five eighty moving my Phoenix flight to Saturday afternoon so I do not run out of New York ahead of a federal subpoena, Mr. Park. Do not pull that blue-tabbed paper back across oak like it is a party favor. Greg Halvorsen already blamed Jonah in print for Clause Nine-B and handed twelve cities to Brent Gallagher. Miriam, tell me straight whether Nikhil Rao can actually drag me three thousand miles to San Jose Tuesday under Rule Forty-Five, and Jonah, tell us plainly where the signed execution copy of Alder Growth Ventures' six-million-dollar note sits right now. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"emotional": "stark_midpoint_shock -> taut_calculating_resolve", "knowledge_gained": "paid_145_flight_change_plus_216_two_greenpoint_nights_checking_at_2219"}, "Roman rebooks LGA-PHX to Saturday afternoon dropping liquid checking to $2,219 to confront the $6M note and subpoena"),
        "",
        "HOWARD PARK",
        "Slow down, Mr. Halek. You are sitting here with twenty-two hundred dollars in a personal checking account lecturing a former founder who faces a four-million-dollar Delaware fiduciary clawback if I let him hand an unsigned financing draft to a private citizen! My client walked in here solely to explore coordinated counsel, not to donate his remaining equity to your coffee-shop crusade! "
        + sc("M", "person_or_agent", "npc_howard_park", 50, {"location": "miriam_cho_manhattan_office", "age": 49, "role": "jonah_beckwith_personal_corporate_counsel", "emotional": "guarded_protective_skepticism"}, "Howard Park enters blocking Jonah from surrendering corporate paper without legal cover"),
        "",
        "MIRIAM CHO",
        "Quiet both of you and read federal procedure first. Under Federal Rule Forty-Five, Nikhil Rao cannot compel a non-party witness living in Arizona and served in Manhattan to fly to San Jose past the hundred-mile geographic cap. What he can do, and exactly why he served you personally at my desk, is force an emergency San Jose motion by Friday afternoon demanding a sworn remote deposition Tuesday plus ninety days of your personal phone logs! That puts your private Brooklyn calls and my separate ethics wall straight under a federal magistrate's lamp unless we file to quash before noon tomorrow. "
        + sc("N", "rule_or_effect", "trg_s3_california_subpoena_attrition", 75, {"name": "The March 2 San Jose Subpoena Vice", "activation_status": "active", "condition": "Sutter & O'Brien LLP's Northern District of California third-party witness subpoena compels Roman Halek's personal testimony and 90-day phone records Tuesday March 2, weaponizing geography and a $2,219 checking balance to threaten Miriam's Priya ethics screen and Hannah's West 23rd Street call logs during Alder's 48-hour retraction squeeze.", "exceptions": ["Rule 45 100-mile limit blocks physical San Jose travel if timely opposed before Monday noon", "Narrow sworn remote testimony strictly on public facts avoids contempt while leaving Alder's $2.4M Priya suit intact"], "hard_invariants": ["Roman never surrenders Hannah's private call metadata or breaches Miriam's Priya screen", "Roman refuses off-books corporate reimbursements or hush stipulations from Nikhil Rao"], "intensity_driver": "subpoena_served_personally_at_chambers_street_on_2219_checking", "cooldown_or_timer_hours": 120.0}, "Nikhil Rao's Tuesday March 2 California witness subpoena locks a federal attrition vice on Roman", trigger_id="trg_s3_california_subpoena_attrition", targets=["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"]),
        "",
        "Jonah pushes Howard Park's wrist gently off the blue tab, face hollow.",
        "",
        "JONAH BECKWITH",
        "Stop arguing over my equity, Howard, Greg already locked my Wilmington data-room token at twelve-oh-four a.m.! Here is the ugly truth, Roman: that blue tab is my November closing binder draft. The countersigned six-million-dollar convertible note, including Schedule D tying tranche two to Hearth-to-Meridian conversion quotas signed by David Lindholm and Greg Halvorsen, sits inside Wilmington's locked vault. Without a state Attorney General subpoena forcing Halvorsen's vault open, my word alone is hearsay! "
        + sc("M", "person_or_agent", "npc_jonah_beckwith", 50, {"emotional": "frantic_self_preserving_bargaining -> grim_stripped_urgency", "knowledge_gained": "halvorsen_locked_wilmington_data_room_holding_executed_schedule_d"}, "Jonah admits Halvorsen locked the Wilmington data room containing countersigned Schedule D"),
        "",
        "MIRIAM CHO",
        "Then stop talking in my office and check your watch. Senior Investigator Celia Vargas has an eleven-fifteen intake slot open at Twenty-Eight Liberty Street beside Trevor O'Malley. Bring your lawyer if he has the stomach, Jonah, because at eleven-fifteen we find out whether New York's Attorney General cares about a hidden six-million-dollar merger.",
    ])
    b161 = {
        "turn_metadata": {
            "beat_id": 161,
            "scene_title": "The Unsigned Blue Tab",
            "location_id": "miriam_cho_manhattan_office",
            "in_world_timestamp": "2027-02-25T13:55:00Z",
            "in_world_day_label": "Thursday, Feb 25, 2027 - 8:55 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "15 minutes",
            "calendar_check": "Advances monotonically +15m from Beat 160 (2027-02-25T13:40Z -> 13:55Z = Thu Feb 25, 8:55 AM EST).",
            "why_cut_here": "Cuts cleanly after planting the California subpoena vice and revealing why Jonah's unsigned blue tab requires NY AG subpoena power at 11:15 AM.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants countersigned proof of Alder Growth Ventures' $6M note; Howard Park wants to shield Jonah from a $4M fiduciary clawback; Miriam wants to survive Rao's Tuesday Rule 45 trap.",
                    "what_if_they_fail": "Jonah's unsigned draft remains legally toothless hearsay while Rao drags Roman's phone records into federal court.",
                    "why_now": "Roman just spent $361 of his last $2,580 delaying his flight to Saturday and Celia Vargas opens at 11:15 AM.",
                },
                "value_charge_flip": "midpoint_proof: smoking_gun_draft -> locked_inside_wilmington_vault",
                "active_opposition_and_clock": "Nikhil Rao's Tuesday March 2 federal subpoena + Alder's 48-hour retraction clock + Halvorsen's locked Wilmington vault.",
                "someone_behaves_badly": "Howard Park brusquely sneers at Roman's $2,219 bank balance and tries pulling the blue-tabbed term sheet away to protect his fee-paying client.",
            },
            "core_problem": "IS: Knowing a $6M vertical merger exists is legally useless when Halvorsen locked the signed Schedule D inside Wilmington's vault and Rao is squeezing Roman's last $2,219 via California civil procedure. SHOULD: Institutional subpoena power at 28 Liberty Street must pry open what an unsigned draft cannot.",
            "pressure_and_dilemma": "Stay in New York until Saturday on $2,219 checking to unlock NY AG enforcement without crossing Miriam's frosted-glass Priya screen.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Rao's 90-day phone-record subpoena directly threatens Roman and Hannah's private call logs during Alder's 48-hour retraction storm.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Rao's California subpoena links Saturday's Broadway coffee photo directly to Priya's $2.4M suit and West 23rd Street.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Delaying Roman's Phoenix flight until Saturday leaves Ray and Marcus holding Scottsdale alone for two days against Gallagher's flagship blitz.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Halvorsen scapegoated Jonah for Clause 9-B to insulate the $6M note from Celia Vargas.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Miriam's frosted-glass screen around Priya remains sealed even as Jonah reveals Lindholm signed Schedule D.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Halvorsen locked Jonah's Wilmington vault token at 12:04 AM right after ousting him.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Newly planted: Rule 45 blocks physical travel yet exposes Roman to sworn remote deposition and 90-day call-log discovery by Tuesday March 2.",
                },
            ],
            "who_knows_what": {
                "npc_howard_park": {
                    "knows": ["Halvorsen locked Jonah out of Wilmington at 12:04 AM", "Jonah faces a $4M Delaware fiduciary-duty clawback if he leaks unsigned board drafts recklessly"],
                    "falsely_believes": ["Roman is an amateur activist who will get his client sued into bankruptcy"],
                    "hides": ["Quiet worry that Halvorsen's morning press release already destroyed Jonah's Chicago clinical reputation"],
                    "must_not_know": ["That Priya Subramanian is Miriam Cho's confidential whistleblower client behind the frosted glass"],
                    "nested_tom": ["Park sees Miriam Cho's former-AG discipline and realizes only 28 Liberty Street offers Jonah real statutory shield."],
                },
                "npc_jonah_beckwith": {
                    "knows": ["Countersigned $6M note and Schedule D signed by Lindholm and Halvorsen sit inside Meridian's locked Wilmington vault", "Roman just spent $361 of his last $2,580 staying in New York"],
                    "falsely_believes": ["Walking into Celia Vargas's office will immediately trigger an emergency freeze before Monday"],
                    "hides": ["Raw regret that he refused Roman's daylight challenge on the pier twelve hours ago"],
                    "must_not_know": ["Priya Subramanian's Chambers Street representation"],
                    "nested_tom": ["Jonah realizes Roman is not bluffing when he watches him burn $361 out of $2,580 without flinching."],
                },
            },
            "cause_and_effect": "Beat 160 $6M term sheet & federal subpoena -> Because Halvorsen locked the signed Schedule D inside Wilmington's vault and Rao's Rule 45 subpoena threatens Roman's call logs by Tuesday, Roman rebooks his flight to Saturday on $2,219 checking -> Sends Miriam, Roman, and Trevor straight to Celia Vargas at 28 Liberty Street at 11:15 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_howard_park",
                    "obvious_cliche_reaction": "Enthusiastically team up with Roman to expose corporate evil.",
                    "original_chosen_reaction": "Physically guard the blue-tabbed draft and snap sharply at Roman's $2,219 bank balance to protect his client from a $4M Delaware clawback.",
                    "new_light_reframe": "Grounds corporate litigation in realistic self-interested counsel rather than superhero team-ups.",
                    "voice_fingerprint_check": "Crisp Midtown corporate partner disdain ('four-million-dollar Delaware fiduciary clawback', 'coffee-shop crusade').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching $361 leave his account drops him right back to Season 2's razor-thin cash discipline, sharpening rather than panicking his focus.",
                    "whole_life_pressure": "$2,219 liquid checking until Stripe unlocks Monday March 1; Greenpoint hotel extended two nights.",
                    "sensory_perceptions": {
                        "sight": "Howard Park's manicured fingers pinching the blue financing tab beside the federal court seal.",
                        "hearing": "Miriam's crisp statutory cadence over distant Chambers Street sirens.",
                        "touch_and_kinesthetics": "Warm phone screen cooling against his ringless palm.",
                        "smell": "Dry paper toner and faint espresso.",
                        "taste": "Bitter morning coffee.",
                    },
                    "triggered_memories": ["Beat 84 paying $310 to rebook his Phoenix flight in January when Bradford Keene struck San Jose."],
                    "emotions": {
                        "surface_emotion": "taut_calculating_resolve",
                        "hidden_underlying_emotion": "cold_determination_to_force_wilmington_open_legally",
                    },
                    "needs": ["Meet NY AG Senior Investigator Celia Vargas at 11:15 AM alongside Trevor O'Malley"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_howard_park",
                    "entity_type": "human",
                    "unconscious_effects": "Professional distrust of non-lawyers driving corporate-governance disputes makes him prickly toward Roman.",
                    "whole_life_pressure": "Midtown M&A closing call pushed to 1:00 PM because of Jonah's midnight firing.",
                    "sensory_perceptions": {
                        "sight": "Roman's worn wool suit beside Miriam Cho's stacked statutory binders.",
                        "hearing": "Jonah overriding him bluntly in front of opposing counsel.",
                        "touch_and_kinesthetics": "Stiff collar rubbing his neck.",
                        "smell": "Stale Chambers Street radiator heat.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Watching two startup founders ruin themselves in Delaware Chancery by leaking unsigned term sheets."],
                    "emotions": {
                        "surface_emotion": "guarded_protective_skepticism",
                        "hidden_underlying_emotion": "reluctant_recognition_that_halvorsen_left_jonah_zero_clean_exit",
                    },
                    "needs": ["Keep Jonah out of a Delaware fiduciary judgment until NY AG grants real subpoena cover"],
                    "intentions": "Block any reckless disclosure while testing whether Celia Vargas can compel Wilmington directly.",
                    "internal_monologue": "This Arizona workshop coach has twenty-two hundred bucks in his bank account and zero Delaware indemnity. I am not letting Jonah walk into a four-million-dollar counterclaim unless 28 Liberty Street puts a state seal on it first.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s161},
        "player_handoff": {
            "active_dilemma": "Roman burned $361 dropping to $2,219 checking to stay in New York, yet Jonah's blue-tabbed $6M term sheet is unsigned hearsay while countersigned Schedule D sits locked in Wilmington.",
            "prompt": "Walk into 28 Liberty Street at 11:15 AM with Miriam Cho and Trevor O'Malley to face NY AG Senior Investigator Celia Vargas.",
        },
    }
    beats.append((p161, b161))

    # =========================================================================
    # BEAT 162: Twenty-Eight Liberty Street
    # (Thu Feb 25, 2027, 11:15 AM EST / 16:15 UTC - NY AG Consumer Frauds Office)
    # =========================================================================
    p162 = (
        "Two hours and twenty minutes later at Thursday, February 25 at 11:15 AM EST (16:15 UTC), I sit beside Miriam Cho and Trevor O'Malley inside a fluorescent glass conference room on the twentieth floor of Twenty-Eight Liberty Street across from Senior Investigator Celia Vargas (thirty-eight, dark blazer, NY AG Consumer Frauds Bureau, zero theatrical warmth) while Jonah Beckwith and Howard Park wait out in the corridor until Ms. Vargas decides whether to grant a formal intake. "
        "Trevor sets his smartphone down showing his HR compliance director's forwarded voicemail log from Brent Gallagher beside my printed copy of Meridian's emergency March first Brooklyn permit re-filing. "
        "Skipping every dramatic flourish because I remember how Marcus Levin ran this exact building in January, I speak plainly onto Celia Vargas's intake pad: "
        "\"We are not here asking your bureau to chase rumors, Ms. Vargas. "
        "Trevor brought you his actuarial HR director's saved voicemail proving Brent Gallagher violated New York General Business Law Section Six-Oh-One yesterday morning, and Interim CEO Brent Gallagher just filed an emergency March first Brooklyn permit re-hearing blaming a fired co-founder for Clause Nine-B so Meridian can lock twelve cities before anyone checks who actually owns them. "
        "Former CEO Jonah Beckwith is sitting in your hallway with personal counsel holding an unsigned six-million-dollar convertible note from Alder Growth Ventures LLC. "
        "Tell us straight what exact independent evidentiary threshold you need before you issue an emergency subpoena into Meridian's Wilmington vault ahead of Monday.\""
    )
    s162 = "\n".join([
        "INT. NY AG CONSUMER FRAUDS OFFICE, 28 LIBERTY STREET - LATE MORNING",
        "",
        "Fluorescents glare across steel blinds. CELIA VARGAS, 38, stops Trevor's played HR voicemail and studies Roman, MIRIAM CHO, and TREVOR O'MALLEY evenly.",
        "",
        "ROMAN",
        "We are not here asking your bureau to chase rumors, Ms. Vargas. Trevor brought you his actuarial HR director's saved voicemail proving Brent Gallagher violated New York General Business Law Section Six-Oh-One yesterday morning, and Interim CEO Brent Gallagher just filed an emergency March first Brooklyn permit re-hearing blaming a fired co-founder for Clause Nine-B so Meridian can lock twelve cities before anyone checks who actually owns them. Former CEO Jonah Beckwith is sitting in your hallway with personal counsel holding an unsigned six-million-dollar convertible note from Alder Growth Ventures LLC. Tell us straight what exact independent evidentiary threshold you need before you issue an emergency subpoena into Meridian's Wilmington vault ahead of Monday. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "ny_ag_consumer_frauds_office", "emotional": "taut_calculating_resolve -> steady_institutional_precision"}, "Roman presents Trevor's GBL 601 voicemail and Jonah's $6M lead cleanly to NY AG Investigator Celia Vargas"),
        "",
        "TREVOR O'MALLEY",
        "For the record, Ms. Vargas, my firm's compliance head already logged that voicemail in writing because she couldn't believe a Brooklyn wellness club called an actuary's employer to collect a disputed buyout. If they walk into Williamsburg Civic Hall Monday pretending Clause Nine-B was one fired therapist's mistake, twenty more guys in Greenpoint sign that same trap next week.",
        "",
        "Celia Vargas clicks her stainless pen once, wholly unmoved by urgency.",
        "",
        "CELIA VARGAS",
        "Mr. O'Malley's voicemail gives my bureau an open-and-shut New York General Business Law Section Six-Oh-One violation against Brent Gallagher personally, and inquiry N-Y-C-F-twenty-seven-zero-eight-eight-four is already demanding Meridian's Brooklyn billing files. What it does not give me, Mr. Halek, is probable cause to pierce a California tech conglomerate's venture arm on an unsigned blue draft carried in by a man Greg Halvorsen fired twelve hours ago! "
        + sc("M", "person_or_agent", "npc_celia_vargas", 50, {"location": "ny_ag_consumer_frauds_office", "age": 38, "role": "senior_investigator_ny_ag_consumer_frauds_bureau", "emotional": "clinical_skeptical_discipline", "knowledge_gained": "verified_gallagher_gbl_601_voicemail_and_demands_independent_corroboration_for_6m_note"}, "Celia Vargas confirms GBL 601 case while rejecting Jonah's unsigned draft without independent corroboration"),
        "",
        "MIRIAM CHO",
        "Hear Ms. Vargas's threshold cleanly, Roman. Under New York Executive Law Section Sixty-Three, if Meridian clears Monday's March first Brooklyn permit re-hearing and signs its new Scottsdale flagship lease before this bureau gets independent corroboration tying Alder Growth Ventures to Meridian's cap table, that six-million-dollar silent note converts automatically into a fifty-one percent vertical acquisition before a single state subpoena lands! "
        + sc("N", "rule_or_effect", "trg_s3_convertible_note_shadow_merger", 100, {"name": "The Six-Million-Dollar Shadow Acquisition", "activation_status": "active", "condition": "Alder Growth Ventures LLC's undisclosed $6,000,000 convertible silent-equity note inside Meridian converts automatically into a 51% controlling vertical acquisition if Meridian clears its accelerated March 1 Brooklyn permit re-hearing and executes its new Scottsdale flagship lease before NY AG (NY-CF-27-0884) secures independently authenticated cap-table proof.", "exceptions": ["Jonah Beckwith's unsigned term sheet is hearsay until corroborated by a public Delaware UCC-1 lien, wire trail, or sworn officer proffer", "Any direct feed from Roman across Pacific Monthly's editorial wall triggers Ruth Alvarez's retraction kill-switch"], "hard_invariants": ["Authentication must proceed strictly via public registries or state subpoenas without breaching Pacific Monthly's firewall", "Jonah Beckwith retains full self-interested adult agency regarding his personal exposure"], "intensity_driver": "march_1_brooklyn_rehearing_and_scottsdale_flagship_race_against_ny_ag_threshold", "cooldown_or_timer_hours": 96.0}, "Planted: Alder Growth Ventures' $6M convertible note races toward automatic 51% conversion on March 1 unless corroborated independently", trigger_id="trg_s3_convertible_note_shadow_merger", targets=["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"]),
        "",
        "CELIA VARGAS",
        "Bring me one independent public financial record linking Meridian's collateral or financing to Menlo Park, plus Dr. Beckwith's sworn factual proffer under penalty of perjury by noon tomorrow, and I sign a Section Sixty-Three subpoena for Schedule D before Friday ends. Until then, I stay strictly on Brooklyn billing. Oh, and Mr. Halek: your phone has been buzzing nonstop for five minutes. Looks like West Twenty-Third Street wants you.",
    ])
    b162 = {
        "turn_metadata": {
            "beat_id": 162,
            "scene_title": "Twenty-Eight Liberty Street",
            "location_id": "ny_ag_consumer_frauds_office",
            "in_world_timestamp": "2027-02-25T16:15:00Z",
            "in_world_day_label": "Thursday, Feb 25, 2027 - 11:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 20 minutes",
            "calendar_check": "Advances monotonically +2h20m from Beat 161 (2027-02-25T13:55Z -> 16:15Z = Thu Feb 25, 11:15 AM EST).",
            "why_cut_here": "Cuts cleanly after Celia Vargas sets the strict Friday noon Executive Law 63 evidentiary bar and Pacific Monthly summons Roman over Alder's 48-hour retraction demand.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Miriam want Celia Vargas to subpoena Wilmington's vault before Monday; Celia refuses to weaponize state power on a fired founder's unsigned draft without independent corroboration.",
                    "what_if_they_fail": "Meridian clears Monday's March 1 Brooklyn permit and Scottsdale lease, automatically converting Alder's $6M note into 51% vertical control.",
                    "why_now": "Celia sets a hard Friday noon cutoff while West 23rd Street buzzes urgently on Roman's phone.",
                },
                "value_charge_flip": "regulatory_leverage: hopeful_intake -> strict_friday_noon_corroboration_wall",
                "active_opposition_and_clock": "Friday noon NY AG corroboration cutoff + March 1 Brooklyn permit re-hearing + Alder's 48-hour retraction demand.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Real state investigators refuse to chase corporate vendettas without independent documentary hooks, leaving 25 hours to corroborate a shadow Menlo Park lender. SHOULD: Public financial records must verify Jonah's story cleanly without touching West 23rd Street.",
            "pressure_and_dilemma": "Walk straight into Pacific Monthly's retraction firestorm at 1:30 PM while keeping Jonah's $6M note completely sealed behind the editorial firewall.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "West 23rd Street summons Roman during Alder's 48-hour retraction ultimatum; zero NY AG proffer facts may cross the wall.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Alder's 48-hour retraction threat runs simultaneously with Celia Vargas's Friday noon clock.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Meridian's accelerated March 1 Brooklyn re-hearing and Scottsdale flagship lease trigger the $6M note conversion.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Trevor's saved HR voicemail gives Celia Vargas a clean NY GBL 601 enforcement case against Gallagher personally.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "NY AG now has official notice of the Alder-Meridian vertical funnel pending independent public corroboration.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Jonah waits in the 28 Liberty corridor weighing whether Halvorsen's coup forces him to swear under penalty of perjury.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Miriam must prepare Roman's California meet-and-confer with Nikhil Rao at 4:10 PM right after West 23rd Street.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "Newly planted: locks the Friday noon NY AG corroboration race against Monday March 1's automatic 51% vertical conversion.",
                },
            ],
            "who_knows_what": {
                "npc_celia_vargas": {
                    "knows": ["Gallagher left an illegal NY GBL 601 voicemail at Trevor's HR desk", "Jonah Beckwith waits outside claiming Alder Growth Ventures holds a $6M note"],
                    "falsely_believes": ["Finding an independent public financial link to Menlo Park in 24 hours is unlikely"],
                    "hides": ["Genuine professional irritation at corporate wellness clubs hiding behind clinical disclaimers"],
                    "must_not_know": ["Priya Subramanian's Chambers Street whistleblower filing or Hannah's West 23rd Street retraction crisis"],
                    "nested_tom": ["Vargas recognizes Miriam Cho from her former NY AG tenure and expects clean documentary proof rather than speeches."],
                },
                "npc_trevor_omalley": {
                    "knows": ["His HR director logged Gallagher's GBL 601 call", "Celia Vargas needs independent proof by Friday noon to pierce Meridian's ownership"],
                    "falsely_believes": ["His own Monday Williamsburg testimony alone might stall the permit again"],
                    "hides": ["Quiet pride that his HR compliance lead backed him instead of suspending his credential"],
                    "must_not_know": ["About Roman's California witness subpoena or Hannah's relationship with Roman"],
                    "nested_tom": ["Trevor sees Roman treating 28 Liberty Street like a familiar workplace and trusts Miriam's statutory discipline."],
                },
            },
            "cause_and_effect": "Beat 161 Wilmington vault lock -> Because Celia Vargas demands independent public financial proof plus Jonah's sworn proffer by Friday noon before issuing an Executive Law 63 subpoena, the shadow merger clock locks onto Monday March 1 -> Roman heads straight to West 23rd Street at 1:30 PM carrying a sealed mouth into Alder's 48-hour retraction storm.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celia_vargas",
                    "obvious_cliche_reaction": "Immediately launch a dramatic raid on Meridian's offices after hearing Jonah's tip.",
                    "original_chosen_reaction": "Confirm the narrow GBL 601 case cleanly while flatly refusing to issue a corporate-parent subpoena on a fired founder's unsigned draft without independent financial corroboration.",
                    "new_light_reframe": "Honors real *The Wire*-style institutional rigor where state power demands hard paper.",
                    "voice_fingerprint_check": "Crisp, bureaucratic NY AG investigator steel ('New York Executive Law Section Sixty-Three', 'probable cause to pierce a California tech conglomerate').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Celia Vargas's exact tone echoes Season 2 Marcus Levin, steadying his focus on public registries instead of anger.",
                    "whole_life_pressure": "$2,219 checking; West 23rd Street urgent call buzzing inside his wool coat.",
                    "sensory_perceptions": {
                        "sight": "Stainless pen resting beside Trevor's phone log and the gray Lower Manhattan harbor far below.",
                        "hearing": "Gallagher's smooth condescending voice replaying flat over Trevor's speaker.",
                        "touch_and_kinesthetics": "Cold glass tabletop under his wrist.",
                        "smell": "Institutional floor wax and damp wool.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 81 sitting inside 28 Liberty Street with Marcus Levin refusing to leak a syllable across West 23rd Street."],
                    "emotions": {
                        "surface_emotion": "steady_institutional_precision",
                        "hidden_underlying_emotion": "sharp_urgency_for_public_lien_proof_and_hannah_retraction_fight",
                    },
                    "needs": ["Answer Claire Bennett's 1:30 PM Conference Room B summons strictly on public record without leaking Jonah's $6M note"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celia_vargas",
                    "entity_type": "human",
                    "unconscious_effects": "Twelve years at 28 Liberty Street taught her that fired co-founders exaggerate until documentary proof backs them.",
                    "whole_life_pressure": "Three unrelated Albany consumer-fraud dockets waiting for afternoon sign-off.",
                    "sensory_perceptions": {
                        "sight": "Trevor's calm composure beside Miriam Cho's crisp annotated tab.",
                        "hearing": "Roman's buzzing smartphone muffled inside coat wool.",
                        "touch_and_kinesthetics": "Cool metal pen barrel rolled once between fingers.",
                        "smell": "Paper folders and office coffee.",
                        "taste": "Bitter decaf.",
                    },
                    "triggered_memories": ["A 2025 fintech probe thrown out in Manhattan Supreme Court because an investigator relied on an unsigned founder memo."],
                    "emotions": {
                        "surface_emotion": "clinical_skeptical_discipline",
                        "hidden_underlying_emotion": "keen_professional_appetite_if_miriam_delivers_real_paper",
                    },
                    "needs": ["Hold strict statutory discipline on NY-CF-27-0884 while keeping the door open for Friday noon proof"],
                    "intentions": "Take Trevor's formal signed GBL 601 affidavit now and wait to see whether Miriam produces a public Menlo Park lien by tomorrow noon.",
                    "internal_monologue": "Gallagher handed me a textbook Section 601 violation on tape. If Miriam Cho actually links a six-million-dollar California venture note to public corporate filings by noon tomorrow, my Bureau Chief clears the Wilmington subpoena in ten minutes.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s162},
        "player_handoff": {
            "active_dilemma": "Celia Vargas demands independent public financial proof plus Jonah's sworn proffer by Friday noon before subpoenaing Wilmington, while Pacific Monthly urgently summons Roman over Alder's 48-hour retraction demand.",
            "prompt": "Step into Pacific Monthly Conference Room B at 1:30 PM to face Claire Bennett, Arthur Glick, Hannah Cole, and co-byline reporter Samira Patel without leaking a single syllable of Jonah's $6M note.",
        },
    }
    beats.append((p162, b162))

    # =========================================================================
    # BEAT 163: The Split-Byline Firewall
    # (Thu Feb 25, 2027, 1:30 PM EST / 18:30 UTC - Pacific Monthly Conference Room B)
    # =========================================================================
    p163 = (
        "Two hours and fifteen minutes later at Thursday, February 25 at 1:30 PM EST (18:30 UTC), I step back into Pacific Monthly's glass Conference Room B on West Twenty-Third Street where Claire Bennett and Arthur Glick sit across mahogany beside Alder Social Systems' forty-eight-hour formal retraction demand expiring Saturday at ten a.m. Eastern. "
        "At the far end sits Hannah Cole in a dark crewneck beside senior desk reporter Samira Patel (thirty-four, crisp blazer, Season One's fellow investigative reporter now owning the Meridian Brooklyn co-byline under Ruth Alvarez's ruling), both notebooks open beside a fresh copy of my Northern District of California witness subpoena that Sutter and O'Brien faxed straight to Pacific Monthly's publisher. "
        "Keeping my mouth hermetically sealed on Jonah Beckwith's six-million-dollar term sheet and Celia Vargas's twenty-eight Liberty intake so I do not blow up Hannah's firewall by a millimeter, I place my palms flat on mahogany and speak strictly onto Arthur Glick's blinking recorder: "
        "\"Put this cleanly on your retraction file, Arthur, Ms. Bennett, Samira. "
        "Yes, Sutter and O'Brien served me personally at eight-forty this morning with a Northern California third-party witness subpoena returnable Tuesday March second citing Saturday's four-minute-forty-second Broadway coffee receipt. "
        "I have zero confidential Alder files, zero back-channel tips for this room, and my counsel Miriam Cho is moving to quash Rao's travel and phone-log sweep under Federal Rule Forty-Five. "
        "I am not asking what your reporting desk does next, and I am not handing you a single outside fact; just read me the exact line inside Alder's forty-eight-hour retraction letter that names me so my attorney answers strictly on public record.\""
    )
    s163 = "\n".join([
        "INT. PACIFIC MONTHLY CONFERENCE ROOM B, MANHATTAN - AFTERNOON",
        "",
        "Gray light crosses mahogany. CLAIRE BENNETT and ARTHUR GLICK flank Alder's retraction demand as HANNAH and SAMIRA PATEL, 34, study Roman beside a blinking red recorder.",
        "",
        "ROMAN",
        "Put this cleanly on your retraction file, Arthur, Ms. Bennett, Samira. Yes, Sutter and O'Brien served me personally at eight-forty this morning with a Northern California third-party witness subpoena returnable Tuesday March second citing Saturday's four-minute-forty-second Broadway coffee receipt. I have zero confidential Alder files, zero back-channel tips for this room, and my counsel Miriam Cho is moving to quash Rao's travel and phone-log sweep under Federal Rule Forty-Five. I am not asking what your reporting desk does next, and I am not handing you a single outside fact; just read me the exact line inside Alder's forty-eight-hour retraction letter that names me so my attorney answers strictly on public record. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "manhattan_pacific_monthly_office", "emotional": "steady_institutional_precision -> disciplined_walled_restraint"}, "Roman answers Pacific Monthly's retraction audit strictly on public facts keeping Jonah's $6M note 100% sealed"),
        "",
        "Samira Patel taps her ballpoint sharply against Sutter & O'Brien's attached subpoena copy, cutting straight across Arthur before he speaks.",
        "",
        "SAMIRA PATEL",
        "Spare me the saintly firewall posture, Halek. Back in November when Bradford Keene dragged this magazine into Arizona, I stayed quiet while Hannah took the hit. Yesterday Ruth Alvarez dropped the Meridian half of our cover story onto my byline specifically to clean up optics from your Broadway coffee stop, and twelve hours later Alder's CEO cites your personal federal subpoena claiming you orchestrated a coordinated smear campaign! Every time you walk into a room, my masthead eats a legal bill! "
        + sc("M", "person_or_agent", "npc_samira_patel", 50, {"location": "manhattan_pacific_monthly_office", "age": 34, "role": "pacific_monthly_senior_investigative_reporter", "emotional": "sharp_territorial_resentment", "knowledge_gained": "alder_attached_roman_california_subpoena_to_48h_retraction_demand"}, "Samira Patel confronts Roman sharply over the institutional cost of his subpoena hitting her split byline"),
        "",
        "HANNAH",
        "Check your tone, Samira, and stick to verified facts on Arthur's tape. Roman did not ask Nikhil Rao to serve him in a Chambers Street lobby, and Ruth Alvarez already verified every single timestamp on my notebook! If you want to verify Meridian's corporate structure on your half of the story, pull Delaware public registries yourself instead of swinging at the witness sitting across the table! "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"location": "manhattan_pacific_monthly_office", "emotional": "bruised_stoic_acceptance -> fierce_protective_clarity"}, "Hannah defends her verified record firmly against Samira without breaking Rule Two"),
        "",
        "ARTHUR GLICK",
        "Enough, both reporters. Here is page three of Alder's retraction demand, Mr. Halek: Alder claims Pacific Monthly's transparency note concealed that you are an active federal witness in their California trade-secret action, demanding full retraction by Saturday ten a.m. Eastern or they file a fifteen-million-dollar New York defamation suit Monday morning. "
        + sc("W", "object", "obj_alder_retraction_demand", 75, {"spatial_location": "pacific_monthly_conference_room_b", "functional_or_digital_state": "48h_retraction_ultimatum_expiring_sat_10am_est_threatening_15m_ny_defamation_suit"}, "Alder's 48-hour retraction demand threatens a $15M NY defamation suit if not retracted by Saturday 10 AM EST"),
        "",
        "CLAIRE BENNETT",
        "Listen carefully, Roman, because Ruth Alvarez's split wall holds only if you keep walking straight out that glass door right now. Samira has forty-four hours to verify independently whether Meridian's financing actually connects back to Alder's corporate umbrella without a single whispered hint from you or Hannah. If our independent verification comes up empty by Saturday nine-thirty a.m., our publisher's insurer forces an editor's correction. Walk out cleanly, Roman, and let my reporters work.",
    ])
    b163 = {
        "turn_metadata": {
            "beat_id": 163,
            "scene_title": "The Split-Byline Firewall",
            "location_id": "manhattan_pacific_monthly_office",
            "in_world_timestamp": "2027-02-25T18:30:00Z",
            "in_world_day_label": "Thursday, Feb 25, 2027 - 1:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h15m from Beat 162 (2027-02-25T16:15Z -> 18:30Z = Thu Feb 25, 1:30 PM EST).",
            "why_cut_here": "Cuts cleanly after Claire Bennett locks the Saturday 10:00 AM retraction cliff: Samira Patel must verify Alder's corporate tie independently with zero leakage from Roman.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alder wants Pacific Monthly to retract by Saturday 10 AM under a $15M threat; Samira wants Roman out of her reporting lane; Claire wants independent verification without a single firewall leak.",
                    "what_if_they_fail": "Pacific Monthly's insurer forces a humiliating Saturday correction that shreds Hannah and Samira's credibility.",
                    "why_now": "44.5 hours remain on Alder's 48-hour retraction ultimatum.",
                },
                "value_charge_flip": "press_armor: freshly_published -> threatened_with_15m_retraction_ultimatum",
                "active_opposition_and_clock": "Alder's Saturday 10:00 AM EST retraction deadline + $15M defamation threat + Samira Patel's independent verification wall.",
                "someone_behaves_badly": "Samira Patel cuts across General Counsel Arthur Glick to lash out bitterly at Roman for dragging her hard-earned byline into another legal blast radius.",
            },
            "core_problem": "IS: Roman already knows about Jonah's unsigned $6M Alder Growth Ventures note, yet handing even a whisper of it across mahogany would instantly destroy Hannah and Samira under Ruth Alvarez's firewall. SHOULD: Institutional journalism must verify its own public paper while Roman fights strictly on his side of the glass.",
            "pressure_and_dilemma": "Sit silent while Samira Patel attacks his credibility and trust her fierce professionalism to dig up public Delaware paper on her own before Saturday morning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman keeps Jonah's $6M note 100% locked inside his head despite Claire's insurer threatening a Saturday correction.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Alder weaponizes Roman's California witness subpoena inside its $15M retraction ultimatum.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Samira Patel owns sole editorial verification over Meridian's corporate links.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Alder demands retraction specifically targeting the Alder-Meridian linkage behind Clause 9-B.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Ruth Alvarez's split-byline wall undergoes its sharpest stress test under a 48-hour clock.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Halvorsen's coup remains undisclosed inside Conference Room B by strict firewall discipline.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Sutter & O'Brien cross-weaponizes Roman's federal subpoena directly against Pacific Monthly's transparency note.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "Strictly suppressed inside West 23rd Street so Roman does not trigger Ruth Alvarez's retraction kill-switch.",
                },
            ],
            "who_knows_what": {
                "npc_samira_patel": {
                    "knows": ["Alder attached Roman's California witness subpoena to a $15M retraction demand", "She has 44 hours to corroborate Meridian's financial link independently"],
                    "falsely_believes": ["Roman is probably hiding a sloppy off-record favor he tried to slip past West 23rd Street"],
                    "hides": ["Fierce investigative pride; she secretly loves proving she can crack a Delaware corporate trail faster than anyone in Manhattan"],
                    "must_not_know": ["About Jonah Beckwith's blue-tabbed $6M term sheet or Celia Vargas's 11:15 AM intake"],
                    "nested_tom": ["Samira sees Hannah push back cleanly on tape and realizes Hannah genuinely kept her notebooks spotless."],
                },
                "npc_claire": {
                    "knows": ["Alder's retraction ultimatum expires Saturday 10:00 AM EST", "Roman disclosed his California subpoena immediately without trying to steer coverage"],
                    "falsely_believes": ["Meridian's financing is likely buried too deep in private equity for Samira to prove in 44 hours"],
                    "hides": ["Genuine respect that Roman kept his mouth shut instead of leaking rumors across mahogany"],
                    "must_not_know": ["Anything from Chambers Street or 28 Liberty Street"],
                    "nested_tom": ["Claire knows Samira's prickly pride will make her tear apart every Delaware public filing before Saturday morning."],
                },
            },
            "cause_and_effect": "Beat 162 Celia Vargas's Friday noon bar -> Because Sutter & O'Brien weaponized Roman's subpoena inside Alder's 48-hour retraction ultimatum, Roman holds the firewall completely shut while Samira Patel launches an independent Delaware verification sprint -> Sends Roman straight back to Chambers Street for Nikhil Rao's 4:10 PM meet-and-confer and San Jose's public-registry trace.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_samira_patel",
                    "obvious_cliche_reaction": "Politely thank Roman for cooperating and promise to work together.",
                    "original_chosen_reaction": "Cut sharply across General Counsel to resent Roman's constant legal gravity around her masthead while fiercely claiming independent ownership of the Delaware verification dig.",
                    "new_light_reframe": "Pays off Season 1 Beat 47 and Beat 155's Ombudsman split with real newsroom friction rather than polite harmony.",
                    "voice_fingerprint_check": "Fast, sharp Manhattan newsroom edge ('saintly firewall posture', 'my masthead eats a legal bill').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Taking Samira Patel's sharp jab silently without defending his ego proves how completely he left his old Vegas status theater behind.",
                    "whole_life_pressure": "4:10 PM California meet-and-confer with Nikhil Rao at Chambers Street; $2,219 checking.",
                    "sensory_perceptions": {
                        "sight": "Red recorder LED blinking beside Samira's crisp angled notebook and Hannah's steady dark eyes.",
                        "hearing": "Samira's clipped newsroom edge and Arthur Glick's dry legal cadence.",
                        "touch_and_kinesthetics": "Cool polished mahogany under flat palms.",
                        "smell": "Newsroom ink and winter rain outside glass.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 47 hearing Samira Patel's name during Season 1's Maricopa defamation crisis."],
                    "emotions": {
                        "surface_emotion": "disciplined_walled_restraint",
                        "hidden_underlying_emotion": "quiet_respect_for_hannah_steel_and_samira_sharpness",
                    },
                    "needs": ["Leave West 23rd Street spotless and meet Nikhil Rao on Miriam's California line at 4:10 PM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_samira_patel",
                    "entity_type": "human",
                    "unconscious_effects": "Resenting being handed a split byline for damage control fuels her obsession to beat Alder cleanly on public documents.",
                    "whole_life_pressure": "Missed her sister's Queens lunch call twice since Ruth Alvarez's Wednesday ruling.",
                    "sensory_perceptions": {
                        "sight": "Alder's 15-million-dollar threat letter beside Roman's unmoving hands.",
                        "hearing": "Hannah standing up cleanly without blinking.",
                        "touch_and_kinesthetics": "Ballpoint pen clicking sharply against her pad.",
                        "smell": "Strong dark coffee from the West 23rd Street carafe.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Watching Bradford Keene fold in Scottsdale back in November when public paper beat bluster."],
                    "emotions": {
                        "surface_emotion": "sharp_territorial_resentment",
                        "hidden_underlying_emotion": "fierce_investigative_hunger_to_find_public_delaware_proof",
                    },
                    "needs": ["Find an ironclad public corporate link between Meridian and Alder before Saturday 9:30 AM without a single hint from Roman"],
                    "intentions": "Pull every Delaware UCC-1 lien, corporate registered-agent filing, and NY AG docket sheet on Meridian the second Roman exits.",
                    "internal_monologue": "Fine, Halek kept his mouth shut on tape, I will give him that much. Still, nobody hands me a split byline and watches me print a Saturday retraction. I am pulling every Delaware lien on Meridian before dinner.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s163},
        "player_handoff": {
            "active_dilemma": "Alder's $15M retraction ultimatum expires Saturday 10 AM EST while Samira Patel hunts public corporate proof on her own; Roman now faces Nikhil Rao's California subpoena meet-and-confer at Chambers Street.",
            "prompt": "Return to Miriam Cho's office at 4:10 PM to confront Nikhil Rao on recorded audio and hear what Dennis and Maya uncovered in San Jose.",
        },
    }
    beats.append((p163, b163))

    # =========================================================================
    # BEAT 164: The Sequoia Creek Lien
    # (Thu Feb 25, 2027, 4:10 PM EST / 21:10 UTC - Miriam Cho Law Office)
    # =========================================================================
    p164 = (
        "Two hours and forty minutes later at Thursday, February 25 at 4:10 PM EST (1:10 PM PST in California), I sit beside Miriam Cho's speakerphone at Chambers Street while Sutter and O'Brien partner Nikhil Rao holds the recorded Menlo Park meet-and-confer line ahead of Miriam's Rule Forty-Five motion to quash, with Miriam's frosted side conference door still sealed completely shut. "
        "Two minutes after Rao dangles his silky California 'courtesy stipulation' offering to drop both my San Jose plane ticket and my ninety-day phone-record demand if I simply sign a sworn statement detailing every word Priya Subramanian said across that Broadway muffin counter, I lean cleanly toward Miriam's microphone and reject his bargain flat: "
        "\"Keep your courtesy stipulation in Menlo Park, Mr. Rao. "
        "You already faxed my subpoena straight to Pacific Monthly's publisher this morning trying to blow up a forty-eight-hour retraction clock, so spare me the polite concern for my travel budget. "
        "Under Rule Forty-Five I live in Arizona and was served in Manhattan, I received zero confidential files in four minutes and forty seconds on Broadway, and I am not signing your curated script to help you bury an engineer under a two-point-four-million-dollar suit. "
        "File your emergency motion before San Jose's magistrate judge tomorrow, and tell David Lindholm we will see what public records survive daylight.\""
    )
    s164 = "\n".join([
        "INT. MIRIAM CHO LAW OFFICE, MANHATTAN - LATE AFTERNOON",
        "",
        "Dusk sleet dots high glass. MIRIAM CHO tracks her yellow Rule 45 checklist beside Roman as NIKHIL RAO (V.O.) speaks smoothly from Menlo Park.",
        "",
        "ROMAN",
        "Keep your courtesy stipulation in Menlo Park, Mr. Rao. You already faxed my subpoena straight to Pacific Monthly's publisher this morning trying to blow up a forty-eight-hour retraction clock, so spare me the polite concern for my travel budget. Under Rule Forty-Five I live in Arizona and was served in Manhattan, I received zero confidential files in four minutes and forty seconds on Broadway, and I am not signing your curated script to help you bury an engineer under a two-point-four-million-dollar suit. File your emergency motion before San Jose's magistrate judge tomorrow, and tell David Lindholm we will see what public records survive daylight. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "miriam_cho_manhattan_office", "emotional": "disciplined_walled_restraint -> cool_unblinking_defiance"}, "Roman rejects Nikhil Rao's poisoned courtesy stipulation on recorded audio"),
        "",
        "NIKHIL RAO (V.O.)",
        "Fair enough, Mr. Halek, though notice how expensive principled defiance gets on a two-thousand-dollar checking balance. We file our expedited motion for remote sworn testimony and narrow call-log preservation before Magistrate Judge Carol Takahashi at nine a.m. Pacific tomorrow, attaching Mr. Lindholm's sworn declaration. Good afternoon, Ms. Cho. "
        + sc("M", "person_or_agent", "npc_nikhil_rao", 25, {"emotional": "surgical_reasonable_composure -> crisp_litigious_escalation", "knowledge_gained": "roman_rejected_stipulated_statement_forcing_friday_magistrate_motion"}, "Nikhil Rao escalates to Friday expedited motion before Magistrate Judge Carol Takahashi"),
        "",
        "Rao's line clicks off. Miriam immediately opens her laptop screen where MAYA (ON SCREEN) and DENNIS (ON SCREEN) lean forward eagerly from San Jose.",
        "",
        "MAYA (ON SCREEN)",
        "Forget Menlo Park's polite threats for thirty seconds, Roman, Miriam, because Dennis and I spent three hours scraping public Delaware Secretary of State commercial lien records after your morning text! Zero filings under Alder Growth Ventures LLC, exactly as you warned. So I cross-indexed every Delaware UCC-One secured-creditor financing statement pledging SignalLoom biometric hardware or Meridian Brotherhood Collective receivables! "
        + sc("W", "object", "obj_sequoia_creek_ucc1", 100, {"spatial_location": "public_delaware_ucc_registry_and_miriam_desk", "functional_or_digital_state": "delaware_ucc1_2026_8419204_filed_nov_18_2026_pledging_meridian_biometric_database_to_sequoia_creek_credit_spv_llc_at_alder_menlo_park_annex"}, "Maya uncovers public Delaware UCC-1 #2026-8419204 tying Meridian's collateral to Sequoia Creek Credit SPV LLC at Alder's Menlo Park treasury address"),
        "",
        "DENNIS (ON SCREEN)",
        "Look at public filing number twenty-twenty-six-eight-four-one-nine-two-zero-four stamped November eighteenth, twenty twenty-six! Meridian pledged its entire member billing ledger and biometric database as convertible debt collateral to a quiet Delaware trust named Sequoia Creek Credit S-P-V LLC! And look at the secured party's registered mailing suite on Sand Hill Annex in Menlo Park: Suite four-ten-B, the exact corporate treasury annex registered to Alder Social Systems! "
        + sc("M", "person_or_agent", "npc_dennis", 25, {"emotional": "steady_unshakeable_peer_resolve -> electric_forensic_triumph", "knowledge_gained": "delaware_ucc1_2026_8419204_ties_meridian_to_sequoia_creek_credit_spv_at_alder_treasury_suite"}, "Dennis verifies Sequoia Creek Credit SPV LLC shares Alder Social Systems' Menlo Park treasury suite"),
        "",
        "MIRIAM CHO",
        "That is one hundred percent public Delaware registry paper, Maya, zero whistleblower leaks touched! Celia Vargas asked for one independent financial hook linking Meridian to Menlo Park by Friday noon, and you just handed Twenty-Eight Liberty Street a six-million-dollar crowbar! Wait, Roman: call Ray Mendoza in Scottsdale tonight, because if Sequoia Creek Credit S-P-V funded Gallagher's new Arizona buildout too, we just caught Greg Halvorsen in two states at once!",
    ])
    b164 = {
        "turn_metadata": {
            "beat_id": 164,
            "scene_title": "The Sequoia Creek Lien",
            "location_id": "miriam_cho_manhattan_office",
            "in_world_timestamp": "2027-02-25T21:10:00Z",
            "in_world_day_label": "Thursday, Feb 25, 2027 - 4:10 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 40 minutes",
            "calendar_check": "Advances monotonically +2h40m from Beat 163 (2027-02-25T18:30Z -> 21:10Z = Thu Feb 25, 4:10 PM EST / 1:10 PM PST).",
            "why_cut_here": "Cuts cleanly on a classic prestige-TV pivot: Rao files an expedited Friday magistrate motion, yet Maya and Dennis crack open public Delaware UCC-1 #2026-8419204 naming Sequoia Creek Credit SPV LLC.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rao wants Roman's stipulated statement against Priya; Roman refuses flatly while Maya and Dennis deliver the exact public Delaware financing hook Celia Vargas demanded.",
                    "what_if_they_fail": "Without corroboration, NY AG cannot subpoena Schedule D and Judge Takahashi's Friday motion hits unopposed.",
                    "why_now": "Rao files at 9:00 AM Pacific Friday and Celia Vargas's NY AG deadline hits Friday noon Eastern.",
                },
                "value_charge_flip": "corroboration_gap: blocked_hearsay -> public_delaware_ucc1_breakthrough",
                "active_opposition_and_clock": "Rao's Friday 9 AM PST motion before Magistrate Judge Carol Takahashi + Celia Vargas's Friday noon NY AG threshold.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Corporate shell structures hide behind blind SPVs until someone checks boring public UCC-1 commercial collateral filings. SHOULD: Public registries should pry open what private NDAs try to conceal.",
            "pressure_and_dilemma": "Deliver Delaware UCC-1 #2026-8419204 to Celia Vargas Friday morning AND check Scottsdale permits tonight without leaking a single syllable across Pacific Monthly's glass wall.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman keeps Sequoia Creek Credit SPV LLC strictly off West 23rd Street so Samira Patel's independent check remains untainted.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Rao escalates directly to Magistrate Judge Carol Takahashi attaching David Lindholm's declaration.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "UCC-1 #2026-8419204 proves Meridian pledged its entire member database as debt collateral to Menlo Park.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Pledging member billing ledgers to an Alder SPV turns Clause 9-B's buyout lock into financed collateral.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Miriam's frosted-glass screen holds airtight even as Rao openly baits Roman to implicate Priya.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Public Delaware UCC-1 gives Jonah Beckwith real documentary proof if he dares sign a sworn proffer tomorrow.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Roman refuses Rao's courtesy stipulation, triggering Friday morning's emergency federal magistrate ruling.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "Sequoia Creek Credit SPV LLC's Delaware UCC-1 hands Celia Vargas the exact independent Menlo Park financial link she demanded.",
                },
            ],
            "who_knows_what": {
                "npc_nikhil_rao": {
                    "knows": ["Roman refused his courtesy stipulation flatly", "He files his expedited remote-deposition motion before Magistrate Judge Carol Takahashi Friday 9 AM PST"],
                    "falsely_believes": ["Meridian's $6M convertible note is cleanly insulated behind Sequoia Creek Credit SPV LLC"],
                    "hides": ["Quiet irritation that Miriam Cho's Rule 45 geographic objection will keep Roman out of San Jose physically"],
                    "must_not_know": ["That Maya and Dennis just pulled public Delaware UCC-1 #2026-8419204"],
                    "nested_tom": ["Rao assumes Roman's $2,219 balance will crack once federal discovery starts billing."],
                },
                "npc_maya": {
                    "knows": ["Public Delaware UCC-1 #2026-8419204 links Meridian's biometric database to Sequoia Creek Credit SPV LLC at Alder's Menlo Park suite 410-B", "Her April Sunnyvale clients remain solid"],
                    "falsely_believes": ["Handing this UCC-1 to NY AG will make Halvorsen retreat before Monday"],
                    "hides": ["Fierce satisfaction turning boring commercial registries into a scalpel against Silicon Valley counsel"],
                    "must_not_know": ["Anything inside Miriam's frosted-glass Priya defense file"],
                    "nested_tom": ["Maya knows Dennis finally feels like he is fighting back for Priya without risking their lab."],
                },
            },
            "cause_and_effect": "Beat 162 Celia Vargas's corroboration bar -> Because Roman rejects Rao's poisoned stipulation and Maya/Dennis uncover public Delaware UCC-1 #2026-8419204 tying Meridian's collateral to Sequoia Creek Credit SPV LLC at Alder's Menlo Park treasury suite -> Sets up tonight's Scottsdale check-in with Ray, Marcus, and Evan to see if the exact same SPV financed Gallagher's new Arizona storefront.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maya",
                    "obvious_cliche_reaction": "Hack into Alder's private corporate servers to steal the signed merger file.",
                    "original_chosen_reaction": "Stay 100% lawful and pull public Delaware UCC-1 commercial secured-creditor filings matching SignalLoom hardware collateral to an obscure Menlo Park suite.",
                    "new_light_reframe": "Demonstrates grounded *Succession*/*The Wire* investigative craft using dull public registries rather than movie hacking.",
                    "voice_fingerprint_check": "Crisp, practical Silicon Valley hardware-engineer cadence ('cross-indexed every Delaware UCC-One', 'Suite four-ten-B').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Dennis and Maya crack open a $6M corporate shell strictly via public registries feels like the cleanest validation of their four-month arc.",
                    "whole_life_pressure": "8:00 PM EST Scottsdale check-in tonight; $2,219 liquid checking.",
                    "sensory_perceptions": {
                        "sight": "Delaware UCC-1 PDF glowing crisp across Miriam's laptop beside the sealed frosted side doors.",
                        "hearing": "Rao's clipped disconnection followed by Maya's bright San Jose triumph.",
                        "touch_and_kinesthetics": "Dry paper edge of Miriam's printed Rule 45 checklist.",
                        "smell": "Rain-damp coat wool and legal bond paper.",
                        "taste": "Cold tea.",
                    },
                    "triggered_memories": ["Beat 94 Maya tracing Aurelia's TLS certificate chain straight onto Strip hotel servers."],
                    "emotions": {
                        "surface_emotion": "cool_unblinking_defiance",
                        "hidden_underlying_emotion": "sharp_admiration_for_dennis_and_maya_craft",
                    },
                    "needs": ["Call Ray, Marcus, and Evan in Scottsdale tonight to check Meridian's new flagship commercial permit against Sequoia Creek Credit SPV LLC"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Holding a clean Delaware UCC-1 right before Friday's 28 Liberty deadline lights up her old NY AG litigator instincts.",
                    "whole_life_pressure": "Filing both Roman's Rule 45 opposition and Priya's separate federal whistleblower defense before 9:00 AM PST tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Suite 410-B Sand Hill Annex highlighted yellow on screen.",
                        "hearing": "Dennis reading the exact UCC-1 filing digits without a hint of hesitation.",
                        "touch_and_kinesthetics": "Silver pen tapping sharply once on oak.",
                        "smell": "Jasmine tea cooling beside stacked dockets.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Beat 149 pulling public FCC-ID-SLM-409 to dismantle Rao's first San Jose strike."],
                    "emotions": {
                        "surface_emotion": "razor_litigator_triumph",
                        "hidden_underlying_emotion": "taut_watchfulness_over_judge_takahashi_friday_order",
                    },
                    "needs": ["Pair UCC-1 #2026-8419204 with Jonah's sworn proffer at 28 Liberty Street tomorrow morning before noon"],
                    "intentions": "Draft Roman's Rule 45 opposition tonight and confirm Celia Vargas's 9:45 AM Friday proffer slot.",
                    "internal_monologue": "Sequoia Creek Credit SPV LLC at Suite 410-B. Celia Vargas cannot turn that down under Executive Law 63, and not a single syllable touched my separate client behind that frosted door.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s164},
        "player_handoff": {
            "active_dilemma": "Nikhil Rao escalated to a Friday morning federal magistrate motion in San Jose, yet Maya and Dennis uncovered public Delaware UCC-1 #2026-8419204 tying Meridian's collateral to Sequoia Creek Credit SPV LLC at Alder's Menlo Park suite.",
            "prompt": "Connect with Ray Mendoza, Marcus, Evan Prieto, and Kyle in Scottsdale tonight to inspect Gallagher's new flagship five blocks from Ray's roastery.",
        },
    }
    beats.append((p164, b164))

    # =========================================================================
    # BEAT 165: Five Blocks Up Scottsdale Road
    # (Thu Feb 25, 2027, 8:00 PM EST / 6:00 PM MST / Fri 01:00 UTC - Greenpoint Hotel -> Scottsdale Bridge)
    # =========================================================================
    p165 = (
        "Three hours and fifty minutes later at Thursday, February 25 at 8:00 PM EST (6:00 PM MST in Arizona, Friday 01:00 UTC), rain taps the dark window of my hundred-eight-dollar Greenpoint hotel room as I open a video call straight into Ray Mendoza's Scottsdale roastery after hours. "
        "On screen beside twelve stacked folding chairs sit Ray Mendoza, Marcus, Season Two commercial HVAC estimator Evan Prieto holding a yellow municipal permit clipboard, and Kyle sitting quietly at the far end of the cedar counter keeping his arms folded neatly so nobody mistakes him for breaking his ten-thousand-dollar Scottsdale NDA. "
        "Before asking Evan about the new banners five blocks up Scottsdale Road, I set Kyle's boundary straight in my first sentence so nobody puts him in legal jeopardy: "
        "\"First rule before anybody opens a folder, Marcus, Evan: Kyle stays completely silent on Meridian's internal business so Brent Gallagher cannot touch a dollar of his ten-thousand-dollar NDA or his truck refinance. "
        "I pushed my flight to Saturday afternoon so I can finish Twenty-Eight Liberty Street tomorrow morning, dropping my checking to twenty-two nineteen until Stripe clears Monday. "
        "Now show me straight what Gallagher hung five blocks north of your door, Ray, and Evan, tell me what public Maricopa County construction paper you pulled off that storefront window today.\""
    )
    s165 = "\n".join([
        "INT. GREENPOINT HOTEL ROOM, BROOKLYN - NIGHT",
        "",
        "Rain streaks pale glass. On Roman's laptop, RAY MENDOZA, MARCUS, EVAN PRIETO, and quiet KYLE gather beside twelve stacked folding chairs in Scottsdale.",
        "",
        "ROMAN",
        "First rule before anybody opens a folder, Marcus, Evan: Kyle stays completely silent on Meridian's internal business so Brent Gallagher cannot touch a dollar of his ten-thousand-dollar NDA or his truck refinance. I pushed my flight to Saturday afternoon so I can finish Twenty-Eight Liberty Street tomorrow morning, dropping my checking to twenty-two nineteen until Stripe clears Monday. Now show me straight what Gallagher hung five blocks north of your door, Ray, and Evan, tell me what public Maricopa County construction paper you pulled off that storefront window today. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "greenpoint_hotel_room", "emotional": "cool_unblinking_defiance -> grounded_protective_focus"}, "Roman protects Kyle's NDA boundary upfront while checking Scottsdale's flagship front from Greenpoint"),
        "",
        "KYLE (ON SCREEN)",
        "Appreciate that, Roman. My Mesa Credit Union truck closing clears clean tomorrow at two, and I am not saying one syllable about any wellness club anywhere on Earth. I just came by to help Ray unload Guatemalan beans and make sure Tuesday's twelve chairs stay lined up straight.",
        "",
        "RAY MENDOZA (ON SCREEN)",
        "Look at what Gallagher's street team shoved under every shop door on my block at noon, kid: matte-black flyers promising a 'Founding Scottsdale Switchover' grand opening Monday March first five blocks up Scottsdale Road, offering local guys five-hundred-dollar referral bounties to leave neighborhood discussion circles! Three of our regulars laughed and tossed it straight into my recycling bin, yet that corner spa suite is twenty thousand square feet of fresh cedar and glass.",
        "",
        "Evan Prieto leans straight into the webcam holding a bright yellow municipal commercial permit sheet.",
        "",
        "EVAN PRIETO (ON SCREEN)",
        "Remember January when my commercial chiller directory caught Rafael Solis's Camelback shell, Roman? Same trade habit today! My mechanical-contracting shop bid the duct retrofit on that exact corner suite five blocks north before Meridian's broker cut us out for a California crew, so I walked up to the glass at four o'clock and snapped a clean photo of public Maricopa County building permit M-C-twenty-seven-eight-eight-one-four! "
        + sc("W", "object", "obj_maricopa_flagship_permit", 75, {"spatial_location": "scottsdale_roastery_and_miriam_inbox", "functional_or_digital_state": "public_maricopa_permit_mc_27_8814_lists_sequoia_creek_credit_spv_llc_as_mezzanine_buildout_guarantor_five_blocks_from_ray_roastery"}, "Evan Prieto captures public Maricopa permit MC-27-8814 tying Sequoia Creek Credit SPV LLC to Meridian's new Scottsdale flagship"),
        "",
        "MARCUS (ON SCREEN)",
        "Read line nine of that public county permit, Roman! The commercial tenant-improvement guarantor underwriting Meridian's brand-new Scottsdale flagship buildout isn't Greg Halvorsen's Phoenix fund at all. It is listed word for word as Sequoia Creek Credit S-P-V LLC out of Menlo Park! Tell me that is the exact Delaware trust Dennis and Maya just sent Miriam Cho!",
        "",
        "EVAN PRIETO (ON SCREEN)",
        "Sending the high-resolution county permit photo straight to Miriam's inbox right now, Roman. Tell New York's Attorney General that Menlo Park is building a glossy velvet trap two hundred yards from twelve honest folding chairs!",
    ])
    b165 = {
        "turn_metadata": {
            "beat_id": 165,
            "scene_title": "Five Blocks Up Scottsdale Road",
            "location_id": "greenpoint_hotel_room",
            "in_world_timestamp": "2027-02-26T01:00:00Z",
            "in_world_day_label": "Thursday, Feb 25, 2027 - 8:00 PM EST / 6:00 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 50 minutes",
            "calendar_check": "Advances monotonically +3h50m from Beat 164 (2027-02-25T21:10Z -> 2027-02-26T01:00Z = Thu Feb 25, 8:00 PM EST / 6:00 PM MST).",
            "why_cut_here": "Cuts cleanly after Evan Prieto's Season 2 HVAC trade craft links Sequoia Creek Credit SPV LLC directly to public Maricopa permit MC-27-8814 five blocks from Ray's shop.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gallagher wants to crush Ray's block with $500 referral bounties and a 20,000-sq-ft flagship opening Monday March 1; Roman wants clean public Arizona proof without breaching Kyle's NDA.",
                    "what_if_they_fail": "Meridian closes its Scottsdale flagship lease Monday morning, triggering the automatic 51% conversion under Alder's $6M note.",
                    "why_now": "Celia Vargas's Friday morning NY AG proffer meets in less than 14 hours.",
                },
                "value_charge_flip": "scottsdale_defense: encircled_by_flagship -> armed_with_two_state_public_link",
                "active_opposition_and_clock": "Gallagher's Monday March 1 Scottsdale grand opening + Kyle's $10,000 NDA boundary + Celia Vargas's Friday noon cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Corporate capital thinks a 20,000-square-foot cedar palace five blocks away will swallow twelve folding chairs, forgetting that local tradesmen actually read county building permits. SHOULD: Everyday craft and public records beat glossy status traps without forcing gagged allies to risk their livelihoods.",
            "pressure_and_dilemma": "Carry both Delaware UCC-1 #2026-8419204 and Maricopa permit MC-27-8814 straight into 28 Liberty Street Friday morning to force Jonah Beckwith's sworn proffer.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman handles Scottsdale completely solo from Greenpoint with zero West 23rd Street bleed.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Alder's Menlo Park SPV now appears on public county construction records in Arizona.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Gallagher blasts $500 referral switchover flyers across Ray's Scottsdale block ahead of Monday's opening.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Kyle honors his $10,000 NDA cleanly while returning freely to Ray's twelve chairs.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Public Arizona and Delaware records lock the Alder-Meridian pipeline across three states.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Kyle remains safely insulated under his signed NDA as Halvorsen prepares tomorrow's formal board charter.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Magistrate Judge Carol Takahashi hears Rao's expedited motion tomorrow morning at 9 AM Pacific.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "Maricopa permit MC-27-8814 proves Sequoia Creek Credit SPV LLC directly guarantees Meridian's Monday Scottsdale flagship.",
                },
            ],
            "who_knows_what": {
                "npc_evan_prieto": {
                    "knows": ["Public Maricopa permit MC-27-8814 lists Sequoia Creek Credit SPV LLC as buildout guarantor five blocks from Ray's roastery", "Kyle must not say a syllable about Meridian"],
                    "falsely_believes": ["Sending that permit photo to New York will shut down Gallagher's Monday open house automatically"],
                    "hides": ["Quiet pride using ordinary mechanical-trade habits to outmaneuver Menlo Park capital a second time"],
                    "must_not_know": ["About Roman's California witness subpoena or Alder's 48-hour retraction demand on Hannah"],
                    "nested_tom": ["Evan knows Roman genuinely respects Kyle's boundary and protects working guys instead of using them."],
                },
                "npc_kyle": {
                    "knows": ["His Mesa Credit Union truck closing finishes cleanly tomorrow at 2:00 PM", "Roman protected his $10,000 NDA boundary upfront without hesitation"],
                    "falsely_believes": ["He can stay totally out of the coming legal storm simply by staying silent"],
                    "hides": ["Deep relief that twelve folding chairs still treat him like an equal adult"],
                    "must_not_know": ["Anything about Sequoia Creek Credit SPV LLC's tie to Alder or Jonah's $6M note"],
                    "nested_tom": ["Kyle sees Ray and Roman keeping the back door open without asking him to gamble his livelihood."],
                },
            },
            "cause_and_effect": "Beat 164 Sequoia Creek Delaware UCC-1 -> Because Evan Prieto pulls public Maricopa building permit MC-27-8814 linking Sequoia Creek Credit SPV LLC directly to Meridian's new Scottsdale flagship five blocks from Ray's shop -> Arms Miriam Cho with airtight two-state public financial corroboration for Celia Vargas's Friday 9:45 AM NY AG proffer.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_evan_prieto",
                    "obvious_cliche_reaction": "Volunteer to sneak onto the construction site at night to steal blueprints.",
                    "original_chosen_reaction": "Walk up in broad daylight to a legally posted storefront county building permit after his HVAC shop got cut out of the bid and photograph line nine cleanly.",
                    "new_light_reframe": "Rewards Season 2 continuity by letting an ordinary HVAC estimator defeat corporate secrecy through mundane trade knowledge.",
                    "voice_fingerprint_check": "Plain Arizona tradesman pride ('bid the duct retrofit', 'two hundred yards from twelve honest folding chairs').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Kyle unload Guatemalan coffee sacks with his head up beside Ray Mendoza reminds him exactly why unscalable craft matters more than any scoreboard.",
                    "whole_life_pressure": "$2,219 checking; 9:45 AM Friday 28 Liberty proffer; 4:15 PM Saturday flight home.",
                    "sensory_perceptions": {
                        "sight": "Yellow county permit lines glowing crisp beside Ray's burlap coffee sacks on laptop glass.",
                        "hearing": "Evan's dry Scottsdale chuckle over Brooklyn winter rain.",
                        "touch_and_kinesthetics": "Warm laptop shell resting steady across his knees.",
                        "smell": "Clean hotel soap and damp radiators.",
                        "taste": "Plain tap water.",
                    },
                    "triggered_memories": ["Beat 93 Evan Prieto spotting Sonoran Palm's Camelback suite from his commercial chiller roster."],
                    "emotions": {
                        "surface_emotion": "grounded_protective_focus",
                        "hidden_underlying_emotion": "quiet_gratitude_for_ray_and_evan_steadiness",
                    },
                    "needs": ["Bring both Delaware UCC-1 #2026-8419204 and Maricopa permit MC-27-8814 into Celia Vargas's 9:45 AM proffer room tomorrow"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s165},
        "player_handoff": {
            "active_dilemma": "Two-state public proof now ties Sequoia Creek Credit SPV LLC to both Meridian's biometric database and its new Scottsdale flagship five blocks from Ray's shop.",
            "prompt": "Advance to Friday 9:45 AM at 28 Liberty Street where Greg Halvorsen's morning press release forces Dr. Jonah Beckwith to decide whether to sign a sworn NY AG proffer.",
        },
    }
    beats.append((p165, b165))

    # =========================================================================
    # BEAT 166: The Rogue Clinician Press Release
    # (Fri Feb 26, 2027, 9:45 AM EST / 14:45 UTC - 28 Liberty Street Proffer Room)
    # =========================================================================
    p166 = (
        "Thirteen hours and forty-five minutes later at Friday, February 26, 2027 at 9:45 AM EST (14:45 UTC), harsh fluorescent glare fills the twentieth-floor proffer room at Twenty-Eight Liberty Street where Miriam Cho spreads Delaware UCC-One filing twenty-twenty-six-eight-four-one-nine-two-zero-four and Evan Prieto's Maricopa permit M-C-twenty-seven-eight-eight-one-four cleanly beside Senior Investigator Celia Vargas's open docket binder. "
        "Opposite us sits Dr. Jonah Beckwith staring gray-faced at Meridian's eight a.m. public press release announcing Brent Gallagher's permanent Interim CEO charter and blaming 'rogue former co-founder Dr. Jonah Beckwith' for Clause Nine-B while freezing his vested shares in Delaware, with Howard Park still whispering tight warnings beside his elbow. "
        "Before Park can stall past Celia Vargas's noon deadline, I slide the two public Sequoia Creek sheets three inches toward Jonah's knuckles and speak plain: "
        "\"Read your own obituary on Meridian's morning press release, Jonah, because Greg Halvorsen just locked Brent Gallagher permanently into your chair, froze your Delaware shares, and hung Clause Nine-B around your neck in front of every clinician in Chicago. "
        "We already proved Sequoia Creek Credit S-P-V LLC sits at Alder Social Systems' Menlo Park treasury suite on public Delaware and Arizona filings without needing a single secret from you. "
        "Ms. Vargas has her Section Sixty-Three subpoena pen uncapped right now. "
        "Either you override Mr. Park and swear under penalty of perjury to Schedule D inside Wilmington's vault before noon, or Halvorsen buries your name Monday while collecting six million dollars from David Lindholm.\""
    )
    s166 = "\n".join([
        "INT. NY AG CONSUMER FRAUDS OFFICE, 28 LIBERTY STREET - MORNING",
        "",
        "Fluorescents glare over Delaware UCC-1 and Maricopa permit sheets. DR. JONAH BECKWITH stares at Meridian's press release beside HOWARD PARK, MIRIAM CHO, and CELIA VARGAS.",
        "",
        "ROMAN",
        "Read your own obituary on Meridian's morning press release, Jonah, because Greg Halvorsen just locked Brent Gallagher permanently into your chair, froze your Delaware shares, and hung Clause Nine-B around your neck in front of every clinician in Chicago. We already proved Sequoia Creek Credit S-P-V LLC sits at Alder Social Systems' Menlo Park treasury suite on public Delaware and Arizona filings without needing a single secret from you. Ms. Vargas has her Section Sixty-Three subpoena pen uncapped right now. Either you override Mr. Park and swear under penalty of perjury to Schedule D inside Wilmington's vault before noon, or Halvorsen buries your name Monday while collecting six million dollars from David Lindholm. "
        + sc("N", "rule_or_effect", "trg_s3_investor_revolt_buyout_trap", 100, {"activation_status": "expired", "intensity_level": "halvorsen_formally_ratifies_gallagher_and_scapegoats_jonah_retiring_coup_trigger"}, "Halvorsen's morning board charter permanently installs Brent Gallagher and scapegoats Jonah, formally retiring the Series A coup trigger", trigger_id="trg_s3_investor_revolt_buyout_trap", targets=["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"]),
        "",
        "HOWARD PARK",
        "Jonah, if you sign a sworn Executive Law Sixty-Three proffer naming Schedule D without a written immunity letter from Albany, Halvorsen files a breach-of-confidentiality injunction against your personal savings before five o'clock! Think twice before handing the state an affidavit just to hurt Greg!",
        "",
        "Jonah lifts his pen slowly, staring once at the Delaware UCC-1 sheet before looking squarely across at Celia Vargas.",
        "",
        "JONAH BECKWITH",
        "Greg already froze my vested equity at eight a.m. and called me a rogue clinician in the Wall Street press wire, Howard. My Chicago name is worth more than whatever scraps he left me. Put me on your sworn transcript right now, Ms. Vargas: Sequoia Creek Credit S-P-V LLC is Alder Growth Ventures' pass-through lending vehicle, and Schedule D of our executed six-million-dollar convertible note explicitly requires twenty-two percent Hearth-to-Meridian churn conversion quotas countersigned in November by David Lindholm and Greg Halvorsen! "
        + sc("M", "person_or_agent", "npc_jonah_beckwith", 75, {"location": "ny_ag_consumer_frauds_office", "emotional": "grim_stripped_urgency -> cold_irreversible_resolve", "knowledge_gained": "executed_sworn_ny_ag_proffer_authenticating_sequoia_creek_6m_note_and_schedule_d"}, "Jonah overrides Howard Park and executes a sworn NY AG proffer authenticating the $6M Sequoia Creek note and Schedule D"),
        "",
        "Celia Vargas stamps Jonah's signed affidavit cleanly and signs her blue-bordered state subpoena.",
        "",
        "CELIA VARGAS",
        "Threshold met in full, Counselor. Between Delaware U-C-C-One twenty-twenty-six-eight-four-one-nine-two-zero-four, Maricopa permit M-C-twenty-seven-eight-eight-one-four, and Dr. Beckwith's sworn proffer, my bureau is serving an emergency Executive Law Section Sixty-Three investigative subpoena on Meridian's Williamsburg office within two hours demanding Schedule D and all Sequoia Creek wire ledgers by Monday nine a.m. sharp! "
        + sc("W", "object", "obj_ny_ag_schedule_d_subpoena", 100, {"spatial_location": "ny_ag_enforcement_desk_and_process_service", "functional_or_digital_state": "ny_ag_executive_law_63_subpoena_issued_under_ny_cf_27_0884_demanding_schedule_d_by_monday_9am"}, "NY AG Celia Vargas issues emergency Executive Law 63 subpoena demanding Schedule D by Monday 9:00 AM"),
        "",
        "MIRIAM CHO",
        "Do not celebrate yet, Roman, because serving a corporate subpoena Friday noon means Halvorsen's Wilmington lawyers have all weekend to move to stay compliance past Monday's five p.m. Brooklyn permit vote! And remember: it is nine a.m. Pacific in San Jose right now, which means Magistrate Judge Carol Takahashi is reading Nikhil Rao's motion on your phone logs as we speak. "
        + sc("N", "rule_or_effect", "trg_s3_convertible_note_shadow_merger", 75, {"activation_status": "firing", "intensity_level": "ny_ag_section_63_subpoena_served_targeting_schedule_d_before_monday_9am"}, "NY AG Section 63 subpoena locks direct collision with Meridian's Monday March 1 automatic 51% conversion clock", trigger_id="trg_s3_convertible_note_shadow_merger", targets=["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"]),
    ])
    b166 = {
        "turn_metadata": {
            "beat_id": 166,
            "scene_title": "The Rogue Clinician Press Release",
            "location_id": "ny_ag_consumer_frauds_office",
            "in_world_timestamp": "2027-02-26T14:45:00Z",
            "in_world_day_label": "Friday, Feb 26, 2027 - 9:45 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 45 minutes",
            "calendar_check": "Advances monotonically +13h45m from Beat 165 (2027-02-26T01:00Z -> 14:45Z = Fri Feb 26, 9:45 AM EST / 6:45 AM PST).",
            "why_cut_here": "Cuts sharply after retiring `trg_s3_investor_revolt_buyout_trap` and unlocking Celia Vargas's emergency Schedule D subpoena right as Judge Takahashi opens San Jose's docket.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Celia want Jonah's sworn proffer naming Schedule D; Howard Park wants to protect Jonah's personal savings from Delaware retaliation; Jonah wants his Chicago clinical name back.",
                    "what_if_they_fail": "Celia Vargas's noon cutoff passes and Halvorsen seals the $6M merger untouched Monday.",
                    "why_now": "Halvorsen's 8:00 AM press release just publicly scapegoated Jonah and froze his shares.",
                },
                "value_charge_flip": "ny_ag_enforcement: blocked_by_hearsay -> emergency_section_63_subpoena_issued",
                "active_opposition_and_clock": "Monday 9:00 AM Schedule D compliance deadline + Halvorsen's weekend stay lawyers + San Jose's Friday magistrate ruling.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Halvorsen's ruthless midnight coup gave him Brent Gallagher as Interim CEO, yet branding Jonah Beckwith a 'rogue clinician' pushed Jonah straight over Howard Park's caution into swearing out Schedule D under penalty of perjury. SHOULD: Arrogance that scapegoats insiders creates its own state witnesses.",
            "pressure_and_dilemma": "Serve the Section 63 subpoena in Williamsburg while bracing for Halvorsen, Lindholm, and Magistrate Judge Carol Takahashi's Friday afternoon counter-punch.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Zero word of Jonah's confidential NY AG proffer crosses to Hannah or Samira Patel.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Jonah swears on state record that Schedule D codifies 22% Hearth-to-Meridian churn conversion quotas.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Brent Gallagher formally assumes Meridian's Interim CEO charter under Halvorsen.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Halvorsen's morning press release dumps Clause 9-B squarely onto Jonah to clear Monday's Brooklyn permit.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Schedule D links David Lindholm personally to Meridian's $6M convertible quota covenants.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "expired_explicitly",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Explicitly retired: Halvorsen's board charter permanently ratified Gallagher and froze Jonah's shares, transferring active stakes into `trg_s3_convertible_note_shadow_merger`.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "San Jose magistrate briefing opens live as Celia stamps New York's subpoena.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "Celia Vargas signs Executive Law 63 subpoena demanding Schedule D by Monday 9:00 AM ahead of Brooklyn's 5:00 PM permit vote.",
                },
            ],
            "who_knows_what": {
                "npc_jonah_beckwith": {
                    "knows": ["Halvorsen froze his equity and branded him a rogue clinician at 8 AM", "He signed a sworn NY AG proffer naming Schedule D and Lindholm's 22% churn quota"],
                    "falsely_believes": ["Signing the proffer ends Halvorsen's ability to buy him off or silence him"],
                    "hides": ["Genuine terror about Howard Park's warning over his personal Chicago savings if Halvorsen counter-sues"],
                    "must_not_know": ["About Priya Subramanian's Chambers Street whistleblower retainer"],
                    "nested_tom": ["Jonah knows he just burned every bridge back to Silicon Valley capital and can only walk forward now."],
                },
                "npc_celia_vargas": {
                    "knows": ["Delaware UCC-1 #2026-8419204 and Maricopa permit MC-27-8814 independently verify Sequoia Creek Credit SPV LLC", "Jonah authenticated Schedule D's 22% churn conversion quota under oath"],
                    "falsely_believes": ["Meridian will likely comply or negotiate by Monday 9:00 AM rather than risk contempt"],
                    "hides": ["Sharp professional satisfaction cracking an interstate corporate shell cleanly inside 24 hours"],
                    "must_not_know": ["What Samira Patel is digging up independently at West 23rd Street"],
                    "nested_tom": ["Vargas respects Miriam Cho for delivering clean two-state public filings right on time."],
                },
            },
            "cause_and_effect": "Beat 165 Maricopa permit MC-27-8814 -> Because Halvorsen's 8 AM scapegoat press release collides with two-state Sequoia Creek public filings, Jonah overrides Howard Park and swears out Schedule D, unlocking Celia Vargas's Executive Law 63 subpoena returnable Monday 9 AM -> Sends the blast straight onto North Sixth Street in Williamsburg by early afternoon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_jonah_beckwith",
                    "obvious_cliche_reaction": "Break down weeping and apologize for ever doubting Roman's goodness.",
                    "original_chosen_reaction": "Act out of wounded professional pride to rescue his Chicago clinical reputation once Halvorsen froze his shares and called him a rogue clinician in print.",
                    "new_light_reframe": "Preserves Jonah's grounded human ego rather than turning him into a cardboard convert.",
                    "voice_fingerprint_check": "Crisp, wounded former-founder cadence ('twenty-two percent Hearth-to-Meridian churn conversion quotas', 'My Chicago name is worth more').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Halvorsen's own arrogance turn Jonah Beckwith into a sworn state witness confirms that overplaying leverage always leaves an exposed seam.",
                    "whole_life_pressure": "$2,219 checking; San Jose magistrate ruling dropping this afternoon; 24 hours to Alder's retraction deadline.",
                    "sensory_perceptions": {
                        "sight": "Blue state seal stamping crisp across Celia Vargas's subpoena beside Jonah's signature.",
                        "hearing": "Howard Park exhaling hard beside quiet office hum.",
                        "touch_and_kinesthetics": "Cool folder edge resting flat against his palm.",
                        "smell": "Stale ink and dry Liberty Street heat.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 114 Camila Duarte signing inside the federal office while forfeiting her bonus rather than letting Solis define her name."],
                    "emotions": {
                        "surface_emotion": "sharp_composed_vigilance",
                        "hidden_underlying_emotion": "braced_readiness_for_san_jose_and_halvorsen_retaliation",
                    },
                    "needs": ["Meet Trevor near Williamsburg to verify Monday's permit papers while waiting for Judge Takahashi's California order"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s166},
        "player_handoff": {
            "active_dilemma": "NY AG Celia Vargas just issued an emergency Executive Law 63 subpoena demanding Schedule D by Monday 9 AM, yet Halvorsen's lawyers have the weekend to fight it while San Jose's magistrate rules on Roman's subpoena today.",
            "prompt": "Head back to Williamsburg early Friday afternoon as Celia Vargas's subpoena hits Meridian's North Sixth Street lobby right in front of Halvorsen, Lindholm, and Brent Gallagher.",
        },
    }
    beats.append((p166, b166))

    # =========================================================================
    # BEAT 167: The North Sixth Street Counter-Punch
    # (Fri Feb 26, 2027, 1:15 PM EST / 18:15 UTC - Outside Meridian Williamsburg Flagship)
    # =========================================================================
    p167 = (
        "Three hours and thirty minutes later at Friday, February 26 at 1:15 PM EST (18:15 UTC), freezing February wind sweeps North Sixth Street in Williamsburg as I step off the Bedford Avenue corner carrying Trevor O'Malley's notarized municipal opposition packet and run straight into Greg Halvorsen, Interim CEO Brent Gallagher, and Alder VP David Lindholm striding out of Meridian's travertine doors toward a waiting black town car, ten minutes after Celia Vargas's state process server dropped the Executive Law Section Sixty-Three subpoena onto their reception marble. "
        "Keeping Jonah Beckwith's confidential NY AG proffer completely off my tongue, I stop four feet short of the curb holding strictly public copies of Delaware UCC-One twenty-twenty-six-eight-four-one-nine-two-zero-four and Maricopa permit M-C-twenty-seven-eight-eight-one-four in plain daylight and meet all three men calmly: "
        "\"Rough afternoon for a victory lap, gentlemen. "
        "Back in November beside Ray Mendoza's espresso bar you told me forty-five thousand dollars was chump change, Greg, yet it turns out your clean men's sanctuary pledged its entire biometric member database as collateral to Sequoia Creek Credit S-P-V LLC right inside Alder Social Systems' Menlo Park treasury annex, and guaranteed your brand-new Scottsdale buildout under Maricopa permit M-C-twenty-seven-eight-eight-one-four. "
        "Tell me straight before you climb into that town car, David: how does an 'independent wellness club' explain a six-million-dollar shadow note to New York's Attorney General Monday at nine a.m.?\""
    )
    s167 = "\n".join([
        "EXT. MERIDIAN BROTHERHOOD FLAGSHIP, WILLIAMSBURG - AFTERNOON",
        "",
        "Cold river wind whips coat hems beside a running black SUV. GREG HALVORSEN reddens beside BRENT GALLAGHER as DAVID LINDHOLM checks his phone calmly.",
        "",
        "ROMAN",
        "Rough afternoon for a victory lap, gentlemen. Back in November beside Ray Mendoza's espresso bar you told me forty-five thousand dollars was chump change, Greg, yet it turns out your clean men's sanctuary pledged its entire biometric member database as collateral to Sequoia Creek Credit S-P-V LLC right inside Alder Social Systems' Menlo Park treasury annex, and guaranteed your brand-new Scottsdale buildout under Maricopa permit M-C-twenty-seven-eight-eight-one-four. Tell me straight before you climb into that town car, David: how does an 'independent wellness club' explain a six-million-dollar shadow note to New York's Attorney General Monday at nine a.m.? "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "meridian_williamsburg_flagship", "emotional": "sharp_composed_vigilance -> taut_adversarial_command"}, "Roman confronts Halvorsen, Gallagher, and Lindholm on North Sixth strictly with public Delaware and Maricopa filings"),
        "",
        "Greg Halvorsen steps two feet off the curb toward Roman, cashmere coat flaring open with undisguised fury.",
        "",
        "GREG HALVORSEN",
        "You sanctimonious little strip-mall leech! Since November you have tried turning twelve cheap folding chairs into a morality play because you couldn't stomach watching real capital scale past your hobby! Our Wilmington counsel is already filing an emergency stay against that state subpoena before five o'clock, and I am flying back to Scottsdale tonight to watch Brent open a twenty-thousand-square-foot flagship five blocks from your precious coffee roaster Monday morning! "
        + sc("M", "person_or_agent", "npc_greg_halvorsen", 50, {"location": "meridian_williamsburg_flagship", "emotional": "furious_boardroom_ultimatum -> blistering_unmasked_spite", "knowledge_gained": "roman_holds_public_sequoia_creek_ucc1_and_maricopa_permit_mc_27_8814"}, "Halvorsen loses composure over public Sequoia Creek filings and vows to stay NY AG while flying west to Scottsdale"),
        "",
        "BRENT GALLAGHER",
        "Save your breath, Greg, let him read his little county permits while we clear Brooklyn's civic board Monday at five under our shiny new Clinical Ethics Charter. Nobody on North Sixth cares who underwrote our cedar walls once we hang Clause Nine-B on Jonah Beckwith's forehead.",
        "",
        "David Lindholm raises one gloved palm softly, holding his lit smartphone screen half an inch toward Roman with zero heat.",
        "",
        "DAVID LINDHOLM",
        "Check your lawyer's inbox before you admire your handiwork, Mr. Halek. Ten minutes ago in San Jose, Magistrate Judge Carol Takahashi issued her Friday order on your Rule Forty-Five dispute. Good news for your shrinking checking account: she declined to force you onto an airplane to California. Bad news for your carefully curated firewalls: she ordered you to sit for a ninety-minute sworn federal remote video deposition Tuesday March second at ten a.m. Pacific alongside Priya Subramanian's two-point-four-million-dollar injunction hearing, AND entered a preservation hold on your February eighteenth through twenty-fifth call metadata! "
        + sc("W", "object", "obj_takahashi_split_order", 100, {"spatial_location": "northern_district_california_ecf_and_miriam_inbox", "functional_or_digital_state": "judge_takahashi_blocks_san_jose_travel_but_orders_90min_sworn_remote_deposition_tue_mar_2_10am_pst_plus_feb_18_25_call_log_preservation"}, "Magistrate Judge Carol Takahashi orders Roman's 90-minute sworn federal remote deposition Tuesday March 2 and preserves Feb 18-25 call metadata"),
        "",
        "DAVID LINDHOLM",
        "Enjoy testifying under federal penalty of perjury about Saturday's coffee stop while your girlfriend's magazine stares down a fifteen-million-dollar retraction deadline tomorrow at ten a.m. Good afternoon, Mr. Halek. "
        + sc("N", "rule_or_effect", "trg_s3_california_subpoena_attrition", 75, {"activation_status": "firing", "intensity_level": "judge_takahashi_orders_tue_mar_2_sworn_remote_deposition_and_feb_18_25_call_metadata_hold"}, "Judge Takahashi's split federal order locks Tuesday March 2 sworn remote deposition and call-log hold onto Roman", trigger_id="trg_s3_california_subpoena_attrition", targets=["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"]),
    ])
    b167 = {
        "turn_metadata": {
            "beat_id": 167,
            "scene_title": "The North Sixth Street Counter-Punch",
            "location_id": "meridian_williamsburg_flagship",
            "in_world_timestamp": "2027-02-26T18:15:00Z",
            "in_world_day_label": "Friday, Feb 26, 2027 - 1:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 30 minutes",
            "calendar_check": "Advances monotonically +3h30m from Beat 166 (2027-02-26T14:45Z -> 18:15Z = Fri Feb 26, 1:15 PM EST / 10:15 AM PST).",
            "why_cut_here": "Cuts cleanly on David Lindholm's icy delivery of Judge Takahashi's split federal order, saving Roman's travel fare while putting him under federal oath Tuesday with a Feb 18-25 call-log preservation hold.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to shake Halvorsen and Lindholm with public two-state Sequoia Creek paper; Halvorsen wants to crush Scottsdale; Lindholm wants Roman under federal oath Tuesday while squeezing Pacific Monthly's Saturday retraction clock.",
                    "what_if_they_fail": "One sloppy answer Tuesday March 2 damages Priya's $2.4M defense AND hands Alder ammunition for Monday's $15M defamation suit.",
                    "why_now": "Judge Takahashi's order just hit ECF at 10:05 AM Pacific, 21 hours before Alder's retraction deadline.",
                },
                "value_charge_flip": "morning_momentum: ny_ag_subpoena_high -> federal_oath_and_call_log_vice",
                "active_opposition_and_clock": "Judge Takahashi's Tuesday 10:00 AM PST sworn remote deposition + Feb 18-25 call-log hold + Halvorsen's weekend NY stay + Saturday 10:00 AM retraction deadline.",
                "someone_behaves_badly": "Greg Halvorsen loses his patrician composure on North Sixth Street, stepping off the curb to snarl at Roman as a 'sanctimonious little strip-mall leech.'",
            },
            "core_problem": "IS: Beating physical travel under Rule 45 still leaves Roman staring down a 90-minute sworn federal deposition Tuesday alongside Priya's $2.4M injunction hearing and a preservation order on his private call logs. SHOULD: Every word spoken under oath Tuesday must be spotless without shielding a single lie or crossing a single ethics wall.",
            "pressure_and_dilemma": "Race straight back to Chambers Street to dissect Judge Takahashi's split order with Miriam, Dennis, and Maya while Halvorsen flies west to Scottsdale.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Preservation hold on Roman's Feb 18-25 call metadata puts every single call with Hannah under potential federal scrutiny.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Lindholm ties Roman's Tuesday federal oath directly to tomorrow's 10:00 AM retraction ultimatum.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Halvorsen announces he is flying back to Scottsdale tonight to open the flagship five blocks from Ray's shop Monday.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Gallagher touts his new 'Clinical Ethics Charter' pinning Clause 9-B solely on Jonah ahead of Monday's Brooklyn vote.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Roman's Tuesday deposition lands directly alongside Priya Subramanian's $2.4M preliminary-injunction hearing.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Judge Takahashi splits the baby: zero California flight required, YET sworn 90-minute remote deposition Tuesday plus Feb 18-25 call-log preservation.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "Halvorsen confirms Wilmington lawyers are moving before 5 PM to stay Celia Vargas's Section 63 subpoena past Monday's vote.",
                },
            ],
            "who_knows_what": {
                "npc_david_lindholm": {
                    "knows": ["Celia Vargas served an NY AG subpoena on Meridian", "Roman holds public UCC-1 #2026-8419204 and Maricopa permit MC-27-8814", "Judge Takahashi ordered Roman's 90-minute Tuesday deposition and call-log hold"],
                    "falsely_believes": ["Jonah Beckwith has not yet signed a sworn NY AG proffer naming Schedule D"],
                    "hides": ["Cold alarm that public Delaware UCC-1 filings exposed Sequoia Creek Credit SPV LLC so fast"],
                    "must_not_know": ["That Samira Patel is already pulling the exact same Delaware UCC-1 independently at West 23rd Street"],
                    "nested_tom": ["Lindholm expects Judge Takahashi's call-log preservation hold to terrify Pacific Monthly before 10 AM tomorrow."],
                },
                "npc_greg_halvorsen": {
                    "knows": ["NY AG subpoenaed Meridian's Wilmington records", "Roman found Sequoia Creek Credit SPV LLC on public Maricopa permits"],
                    "falsely_believes": ["Flying back to Scottsdale tonight and opening a 20,000-sq-ft flagship Monday will bury Ray's roastery permanently"],
                    "hides": ["Genuine rage realizing his Beat 60 nemesis just followed his capital trail across two states"],
                    "must_not_know": ["That Jonah Beckwith already signed a sworn proffer under penalty of perjury at 28 Liberty Street"],
                    "nested_tom": ["Halvorsen thinks Wilmington's emergency stay easily buys him past Monday's 5 PM permit vote."],
                },
            },
            "cause_and_effect": "Beat 166 Celia Vargas's subpoena -> Because Roman confronts Halvorsen and Lindholm with two-state public Sequoia Creek filings right as the subpoena hits North Sixth, Halvorsen pledges an emergency stay and Scottsdale flight while Lindholm drops Judge Takahashi's Tuesday sworn remote-deposition and call-log order -> Drives Roman straight to Chambers Street at 4:30 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_david_lindholm",
                    "obvious_cliche_reaction": "Panic and shout over Halvorsen when Sequoia Creek Credit SPV LLC gets named.",
                    "original_chosen_reaction": "Stay icily still, quiet Halvorsen with one gloved hand, and counter immediately with Magistrate Judge Carol Takahashi's freshly stamped federal order.",
                    "new_light_reframe": "Contrasts Halvorsen's hot Scottsdale ego against Lindholm's lethal Silicon Valley composure.",
                    "voice_fingerprint_check": "Cool, surgical Menlo Park executive tone ('carefully curated firewalls', 'preservation hold on your February eighteenth through twenty-fifth call metadata').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Halvorsen crack for two seconds proves Sequoia Creek drew blood, yet Lindholm's calm reminder of Tuesday's call-log hold lands like cold steel.",
                    "whole_life_pressure": "$2,219 checking; 20.5 hours to Alder's retraction deadline; Saturday 4:15 PM flight home.",
                    "sensory_perceptions": {
                        "sight": "Exhaust curling pale behind the town car beside Lindholm's glowing federal ECF screen.",
                        "hearing": "Halvorsen's sharp shout cutting through Brooklyn wind.",
                        "touch_and_kinesthetics": "Chilled fingers gripping Trevor's notarized municipal packet.",
                        "smell": "Diesel exhaust and eucalyptus drifting from Meridian's glass doorway.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 60 watching Halvorsen's smile sour when Roman pushed his $45,000 check back across cedar wood."],
                    "emotions": {
                        "surface_emotion": "taut_adversarial_command",
                        "hidden_underlying_emotion": "sharp_vigilance_over_feb_18_25_call_log_order",
                    },
                    "needs": ["Review Judge Takahashi's exact text with Miriam Cho at Chambers Street before evening"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s167},
        "player_handoff": {
            "active_dilemma": "Magistrate Judge Carol Takahashi spared Roman California airfare yet ordered a 90-minute sworn federal remote deposition Tuesday March 2 and preserved his Feb 18-25 call logs, while Halvorsen flies west to Scottsdale and moves to stay Celia Vargas's subpoena.",
            "prompt": "Meet Miriam Cho at Chambers Street at 4:30 PM with Dennis and Maya on screen to prep for Tuesday's oath and check Priya Subramanian's public PACER defense.",
        },
    }
    beats.append((p167, b167))

    # =========================================================================
    # BEAT 168: The Frosted Glass & The Split Order
    # (Fri Feb 26, 2027, 4:30 PM EST / 21:30 UTC - Miriam Cho Law Office)
    # =========================================================================
    p168 = (
        "Three hours and fifteen minutes later at Friday, February 26 at 4:30 PM EST (1:30 PM PST in San Jose), gray rain darkens Miriam Cho's fourth-floor Chambers Street windows while her frosted side conference doors stay locked completely shut behind the attorney-client sign. "
        "I lay Judge Carol Takahashi's printed four-page federal split order squarely beside Miriam's yellow highlighter while Dennis and Maya sit crisp on video from San Jose. "
        "Honoring Miriam's client screen to the letter so zero private Priya Subramanian details ever cross this desk, I tap paragraph three of Judge Takahashi's call-metadata hold and ask straight: "
        "\"Read paragraph three cleanly with me, Miriam, because David Lindholm looked way too pleased holding that screen on North Sixth Street. "
        "My February eighteenth through twenty-fifth phone log is completely clean under Arthur Glick's written rules, zero confidential Alder files ever touched my phone, and Judge Takahashi barred Rao from dragging me to San Jose. "
        "Tell me strictly off public federal PACER what legal defense Priya Subramanian's California counsel just filed ahead of Tuesday's ten a.m. hearing, tell me what traps Nikhil Rao will spring during my ninety minutes under federal oath, and Dennis, tell me whether anything else surfaced in Menlo Park's public filings.\""
    )
    s168 = "\n".join([
        "INT. MIRIAM CHO LAW OFFICE, MANHATTAN - LATE AFTERNOON",
        "",
        "Rain streaks dark glass beside sealed frosted doors. MIRIAM CHO taps Judge Takahashi's highlighted order as DENNIS (ON SCREEN) and MAYA (ON SCREEN) listen tight.",
        "",
        "ROMAN",
        "Read paragraph three cleanly with me, Miriam, because David Lindholm looked way too pleased holding that screen on North Sixth Street. My February eighteenth through twenty-fifth phone log is completely clean under Arthur Glick's written rules, zero confidential Alder files ever touched my phone, and Judge Takahashi barred Rao from dragging me to San Jose. Tell me strictly off public federal PACER what legal defense Priya Subramanian's California counsel just filed ahead of Tuesday's ten a.m. hearing, tell me what traps Nikhil Rao will spring during my ninety minutes under federal oath, and Dennis, tell me whether anything else surfaced in Menlo Park's public filings. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "miriam_cho_manhattan_office", "emotional": "taut_adversarial_command -> steady_forensic_clarity"}, "Roman prepares for Tuesday's 90-minute federal remote deposition while respecting Miriam's frosted-glass screen"),
        "",
        "MIRIAM CHO",
        "Strictly off public Northern District PACER, zero crossing that frosted door: California co-counsel filed Priya Subramanian's statutory whistleblower-immunity motion under the federal Defend Trade Secrets Act, Eighteen U-S-C Section Eighteen-Thirty-Three-B, twenty minutes ago! Under federal law, disclosing suspected illegal conduct confidentially to an attorney or federal regulator is immune from civil trade-secret liability. Which explains why Nikhil Rao is desperate Tuesday morning: if he tricks you under oath into admitting Priya slipped you proprietary weights over Broadway coffee instead of strictly seeking counsel, he shatters her Section Eighteen-Thirty-Three-B shield AND hands Alder ammunition against Pacific Monthly! "
        + sc("W", "object", "obj_priya_dtsa_immunity_motion", 75, {"spatial_location": "northern_district_california_public_pacer", "functional_or_digital_state": "priya_subramanian_filed_18_usc_1833b_dtsa_whistleblower_immunity_motion_hinging_on_no_non_counsel_leak_and_schedule_d_proof"}, "Public PACER filing shows Priya Subramanian invoked federal DTSA 18 U.S.C. 1833(b) whistleblower immunity"),
        "",
        "MIRIAM CHO",
        "Also, Halvorsen's Wilmington firm wasn't bluffing: they just noticed an emergency motion in New York Supreme Court to stay Celia Vargas's Schedule D subpoena past Monday's five p.m. Brooklyn permit vote. If Schedule D stays sealed past Tuesday noon, Priya fights her two-point-four-million-dollar injunction without written proof of Alder's unlawful vertical quota! "
        + sc("M", "person_or_agent", "npc_miriam_cho", 25, {"emotional": "razor_litigator_triumph -> grim_compressed_urgency", "knowledge_gained": "wilmington_noticed_ny_supreme_stay_motion_against_schedule_d_subpoena"}, "Miriam tracks Wilmington's emergency NY stay motion threatening both Monday's permit vote and Priya's Tuesday immunity defense"),
        "",
        "DENNIS (ON SCREEN)",
        "Hang on, Roman, Maya and I aren't done digging public filings out here. Remember how SignalLoom's November FCC exhibit F-C-C-I-D-S-L-M-four-zero-nine forced Rao to drop our repo Wednesday? Ten minutes ago Maya spotted a brand-new firmware bulletin pushed quietly to Presence Band receivers dated February twenty-fourth, right after our Menlo Park call! We are pulling the public checksum diff over the weekend; if SignalLoom stripped M-R-D-R-E-T after litigation started, that smells like active concealment!",
        "",
        "Roman's phone chimes softly beside Miriam's notepad with an Arthur Glick-copied calendar ping from HANNAH (TEXT): 'Logged off-docket late visit with Arthur for 9:20 PM Greenpoint. Phones off at the door. Zero notebooks, zero West 23rd St, zero tomorrow talk before your plane flies west.'",
        "",
        "MAYA (ON SCREEN)",
        "Go get dinner and turn your screen dark tonight, Roman. You fly home to Scottsdale tomorrow evening, and Tuesday morning at ten Pacific Dennis and I are sitting right behind your camera link.",
    ])
    b168 = {
        "turn_metadata": {
            "beat_id": 168,
            "scene_title": "The Frosted Glass & The Split Order",
            "location_id": "miriam_cho_manhattan_office",
            "in_world_timestamp": "2027-02-26T21:30:00Z",
            "in_world_day_label": "Friday, Feb 26, 2027 - 4:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 15 minutes",
            "calendar_check": "Advances monotonically +3h15m from Beat 167 (2027-02-26T18:15Z -> 21:30Z = Fri Feb 26, 4:30 PM EST / 1:30 PM PST).",
            "why_cut_here": "Cuts cleanly after connecting Priya's 18 U.S.C. 1833(b) federal immunity directly to Schedule D and Tuesday's oath, and opening Hannah's Arthur-logged 9:20 PM Greenpoint evening.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam needs Roman rock-solid under Tuesday's federal oath and needs Schedule D unsealed before Monday 5 PM; Rao wants to shatter Priya's DTSA immunity via Roman's Broadway testimony.",
                    "what_if_they_fail": "Priya loses her 18 U.S.C. 1833(b) immunity shield against a $2.4M judgment AND Halvorsen stays Schedule D past Monday's permit vote.",
                    "why_now": "17.5 hours until Alder's Saturday 10:00 AM retraction cutoff and 4 days until Tuesday's converging climax.",
                },
                "value_charge_flip": "legal_clarity: scattered_fronts -> single_interlocking_chessboard",
                "active_opposition_and_clock": "Wilmington's NY Supreme stay motion + Priya's Tuesday $2.4M injunction + Saturday 10:00 AM retraction deadline.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Every front (New York AG Schedule D, Priya's $2.4M federal DTSA immunity, Pacific Monthly's retraction deadline, and Roman's Tuesday oath) now hinges on the exact same factual truth without letting any ethics wall blur. SHOULD: Keeping every wall intact while proving active concealment beats corporate shell games.",
            "pressure_and_dilemma": "Hold both Miriam's frosted-glass screen and Arthur Glick's logged personal wall spotless tonight before tomorrow morning's 10:00 AM retraction showdown and 4:15 PM Phoenix flight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah logs a strictly off-docket 9:20 PM Greenpoint visit with Arthur Glick ahead of tomorrow's 10 AM retraction cliff and Roman's flight west.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Dennis and Maya spot SignalLoom's suspicious Feb 24 firmware update right after FCC-ID-SLM-409 dropped.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Halvorsen flies back to Scottsdale while Wilmington tries stalling Brooklyn's subpoena past Monday 5 PM.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "SignalLoom's Presence Band firmware patch directly touches Meridian's biometric hardware pipeline.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Miriam's frosted-glass client wall holds 100% intact while public PACER reveals Priya's 18 U.S.C. 1833(b) motion.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Rao's Tuesday 90-minute remote deposition explicitly aims to break Priya's DTSA whistleblower immunity.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "Wilmington moves in NY Supreme Court to stay Schedule D past Monday's 5 PM Brooklyn permit vote.",
                },
            ],
            "who_knows_what": {
                "npc_miriam_cho": {
                    "knows": ["Priya's 18 U.S.C. 1833(b) immunity motion is live on public PACER", "Wilmington noticed an emergency NY stay motion on Schedule D", "Dennis and Maya spotted a Feb 24 SignalLoom firmware patch"],
                    "falsely_believes": ["Jonah Beckwith's sworn proffer is permanently locked and immune to midnight buyout pressure from Halvorsen"],
                    "hides": ["Quiet exhaustion juggling two strictly walled federal/state battles simultaneously"],
                    "must_not_know": ["What Samira Patel is verifying right now at West 23rd Street"],
                    "nested_tom": ["Miriam knows Roman is disciplined enough to keep every legal word locked outside his Greenpoint door tonight."],
                },
                "npc_dennis": {
                    "knows": ["SignalLoom pushed a Feb 24 firmware update right after FCC-ID-SLM-409 humiliated Rao", "Priya invoked federal DTSA whistleblower immunity"],
                    "falsely_believes": ["Pulling the firmware diff alone will settle Tuesday's hearing quickly"],
                    "hides": ["Deep relief that his and Maya's public-record craft can help Priya cleanly from San Jose"],
                    "must_not_know": ["About Hannah's logged 9:20 PM visit or West 23rd Street's internal retraction fight"],
                    "nested_tom": ["Dennis watches Roman stay completely steady under a federal subpoena and appreciates how far both of them came since Vegas."],
                },
            },
            "cause_and_effect": "Beat 167 Judge Takahashi's split order -> Because public PACER reveals Priya's 18 U.S.C. 1833(b) immunity hinges directly on Roman's Tuesday testimony and Schedule D surviving Wilmington's NY stay, while Dennis spots SignalLoom's Feb 24 firmware change -> Sets up one quiet, Arthur-logged Friday night in Greenpoint ahead of Saturday's 10:00 AM retraction showdown and Roman's flight west.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam_cho",
                    "obvious_cliche_reaction": "Open the frosted door so Priya and Roman can coordinate their stories before Tuesday.",
                    "original_chosen_reaction": "Keep the frosted glass sealed completely, cite strictly public federal PACER filings (`18 U.S.C. 1833(b)`), and diagnose Wilmington's NY stay trap cleanly.",
                    "new_light_reframe": "Reinforces real bar ethics under maximum pressure rather than bending rules for drama.",
                    "voice_fingerprint_check": "Razor-sharp former NY AG precision ('Eighteen U-S-C Section Eighteen-Thirty-Three-B', 'emergency motion in New York Supreme Court').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Hannah's Arthur-logged ping after a brutal forty-eight hours of conference rooms brings a quiet, grounded pull toward plain human warmth.",
                    "whole_life_pressure": "$2,219 checking; 17.5 hours to Alder's retraction deadline; Saturday 4:15 PM flight home to Phoenix.",
                    "sensory_perceptions": {
                        "sight": "Yellow highlighter bars across Judge Takahashi's order beside Hannah's calm text glow.",
                        "hearing": "Rain drumming hard against fourth-floor Chambers Street glass.",
                        "touch_and_kinesthetics": "Warmth easing into tight shoulders as he zips his legal folder shut.",
                        "smell": "Wet wool, jasmine tea, and old legal paper.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 153 turning both phones dark inside the Greenpoint drawer before Wednesday's storm."],
                    "emotions": {
                        "surface_emotion": "steady_forensic_clarity",
                        "hidden_underlying_emotion": "unhurried_longing_for_hannah_quiet_presence_before_flying_west",
                    },
                    "needs": ["Power both phones dark inside his Greenpoint drawer tonight and meet Hannah cleanly before tomorrow's 10:00 AM retraction cliff"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s168},
        "player_handoff": {
            "active_dilemma": "Priya's federal DTSA immunity, Wilmington's NY stay motion, and Alder's Saturday 10:00 AM retraction deadline all collide inside 72 hours, while Hannah logged a quiet off-docket visit at Greenpoint before Roman flies west tomorrow.",
            "prompt": "Meet Hannah inside your Greenpoint hotel room at 9:20 PM with both phones powered dark in the drawer and zero case talk.",
        },
    }
    beats.append((p168, b168))

    # =========================================================================
    # BEAT 169: Thirteen Hours Before Ten O'Clock
    # (Fri Feb 26, 2027, 9:20 PM EST / Sat 02:20 UTC - Greenpoint Hotel Room)
    # [Consensual Adult Intimacy: 50% Soft-Erotic Literary Prose / 50% Crisp HBO Fade-to-Black]
    # =========================================================================
    p169 = (
        "Four hours and fifty minutes later at Friday, February 26 at 9:20 PM EST (Saturday 02:20 UTC), winter rain blurs the frosted window of my narrow Greenpoint hotel room while both of our phones rest powered completely dark inside the entryway drawer under Arthur Glick's logged off-docket calendar note. "
        "Zero mention of ten a.m. tomorrow, zero Samira Patel, zero subpoenas, and zero Phoenix boarding passes inside these four walls, only warm amber lamplight crossing rumpled cotton sheets and the soft click of radiator steam. "
        "I step within arm's reach as Hannah drops her canvas coat over the chair, ease the dark wool sweater softly from her shoulders, and settle both warm palms steady along her waist and ribs while my lips brush slowly along the warm curve of her neck and collarbone, speaking low against her skin: "
        "\"Arthur's clock is logged in ink, both phones stay dead by the door, and nobody on either coast gets a single minute of tonight, Hannah. "
        "Thirteen hours until morning brings whatever it brings, and tomorrow afternoon puts twenty-four hundred miles between us again. "
        "Right now I am not thinking about a single courtroom or headline; I just want the warmth of your skin beneath my hands and your breath close against mine without rushing past a single second. "
        "Stay slow with me tonight.\""
    )
    s169 = "\n".join([
        "INT. GREENPOINT HOTEL ROOM, BROOKLYN - NIGHT",
        "",
        "Amber lamp light warms cotton linen as Roman lifts HANNAH's sweater aside, palms steady at her waist, lips brushing her neck and collarbone.",
        "",
        "ROMAN",
        "Arthur's clock is logged in ink, both phones stay dead by the door, and nobody on either coast gets a single minute of tonight, Hannah. Thirteen hours until morning brings whatever it brings, and tomorrow afternoon puts twenty-four hundred miles between us again. Right now I am not thinking about a single courtroom or headline; I just want the warmth of your skin beneath my hands and your breath close against mine without rushing past a single second. Stay slow with me tonight. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "greenpoint_hotel_room", "emotional": "steady_forensic_clarity -> unhurried_present_desire"}, "Roman drops all bi-coastal legal armor into unhurried consensual closeness with Hannah before flying west"),
        "",
        "Hannah turns inside his reach, kissing him deeply.",
        "",
        "HANNAH",
        "Thank God you didn't start lecturing me about travel schedules or glass walls tonight, Halek. Kiss me again right there along my jawline, slow enough that every conference table in Manhattan drops straight off the map. Feel how steady your palms turn against my ribs and waist the second we lock that door behind us, zero armor left and zero scorecards anywhere in this room. All week I watched you across mahogany wanting to feel your hands warm right here instead of staying five feet apart on tape. "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"location": "greenpoint_hotel_room", "emotional": "fierce_protective_clarity -> unguarded_warm_parity"}, "Hannah meets Roman in full emotional and sensual parity strictly off-docket"),
        "",
        "His lips trace her throat and collarbone as her fingers thread his hair.",
        "",
        "HANNAH",
        "Right there, Roman, keep your breath warm against my skin and do not hurry past a single inch of this. Your fingertips caressing slow down my spine, warm cotton pulled close around us, your mouth unhurried along my shoulder while Brooklyn rain hits that frosted sill. Tomorrow morning ten o'clock hits my desk and four-fifteen puts you over the desert again, so let tonight belong strictly to two stubborn adults choosing each other wide awake with nothing borrowed and nothing held back.",
        "",
        "She eases him onto the pillows, kissing him softly before clicking the lamp dark.",
        "",
        "HANNAH",
        "No static left between us tonight, Roman. Just warm skin, quiet breath, your hands holding me close along my waist, and neither of us pretending twenty-four hundred miles is easy. Stay right here against me until winter daylight crosses that wall. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 25, {"activation_status": "firing", "intensity_level": "arthur_logged_pre_flight_greenpoint_night_sustains_daylight_parity_before_retraction_clock"}, "Arthur-logged off-docket Greenpoint night holds bi-coastal honesty and emotional parity intact ahead of Saturday's 10 AM retraction cliff", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
        "",
        "FADE TO BLACK.",
    ])
    b169 = {
        "turn_metadata": {
            "beat_id": 169,
            "scene_title": "Thirteen Hours Before Ten O'Clock",
            "location_id": "greenpoint_hotel_room",
            "in_world_timestamp": "2027-02-27T02:20:00Z",
            "in_world_day_label": "Friday, Feb 26, 2027 - 9:20 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 50 minutes",
            "calendar_check": "Advances monotonically +4h50m from Beat 168 (2027-02-26T21:30Z -> 2027-02-27T02:20Z = Fri Feb 26, 9:20 PM EST).",
            "why_cut_here": "Balances non-graphic soft-erotic literary intimacy cleanly with a crisp HBO FADE TO BLACK cutting directly into Saturday morning's retraction reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both consenting adults want unhurried, unperformed human warmth strictly off-docket before Saturday's 10:00 AM retraction storm and Roman's flight back to Arizona.",
                    "what_if_they_fail": "Constant bi-coastal litigation and ethics walls turn their bond sterile and purely transactional.",
                    "why_now": "Thirteen hours remain until Alder's 48-hour retraction deadline and nineteen hours until Roman boards for Phoenix.",
                },
                "value_charge_flip": "intimacy_under_siege: taut_separation -> warm_earned_parity",
                "active_opposition_and_clock": "Alder's Saturday 10:00 AM retraction deadline + Roman's Saturday 4:15 PM LGA->PHX flight + Tuesday's federal oath.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Corporate legal wars try to turn every human relationship into leverage or exhaustion. SHOULD: Authentic, unscalable human closeness remains freely chosen by two equal adults behind a spotless logged boundary.",
            "pressure_and_dilemma": "Hold the Arthur-logged silence completely spotless through the night so sunrise cuts cleanly back into Saturday's retraction cliff.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Strictly Arthur-logged off-docket personal evening with phones powered dark and zero case talk.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Suspended inside the logged off-docket room; resumes sharply at Saturday 9:35 AM.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Halvorsen flies west overnight while Roman holds one quiet night before Saturday's flight.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Pauses overnight ahead of Monday's Brooklyn hearing.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "blocked_by_exception",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Explicit scope exception honored: Arthur-logged off-docket personal evening with zero case talk.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Phones stay dark inside the drawer preserving spotless compliance.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "Zero mention of Schedule D or NY AG crosses the logged Greenpoint door.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Arthur Glick logged tonight cleanly in writing", "Both phones are powered dark by the door", "Alder's retraction clock hits 10:00 AM tomorrow"],
                    "falsely_believes": ["Samira Patel might still come up empty on Delaware public registries before morning"],
                    "hides": ["Quiet vulnerability dreading another 2,400-mile stretch while both coasts catch fire"],
                    "must_not_know": ["About Jonah Beckwith's sworn NY AG proffer or Sequoia Creek Credit SPV LLC"],
                    "nested_tom": ["Hannah feels how genuinely unperformed Roman's presence is now compared to October's Strip lounge."],
                },
            },
            "cause_and_effect": "Beat 168 Arthur-logged text -> Because both adults honor the logged boundary completely with zero case talk and full emotional parity, their bi-coastal foundation holds firm -> Cuts cleanly via FADE TO BLACK straight into Saturday morning's 10:00 AM retraction showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Whisper dramatic vows that love conquers every corporate lawsuit.",
                    "original_chosen_reaction": "Acknowledge plainly that twenty-four hundred miles and tomorrow's ten o'clock deadline are hard while choosing unhurried physical warmth wide awake.",
                    "new_light_reframe": "Contrasts real, unscalable adult intimacy sharply against Alder and Meridian's algorithmic loneliness funnel without ever lecturing.",
                    "voice_fingerprint_check": "Wry, grounded Brooklyn warmth ('every conference table in Manhattan drops straight off the map', 'two stubborn adults choosing each other wide awake').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "With every Vega routine long dead, physical closeness feels completely effortless and grounded in real presence.",
                    "whole_life_pressure": "Saturday 4:15 PM LGA->PHX flight packed beside the door; $2,219 liquid checking.",
                    "sensory_perceptions": {
                        "sight": "Amber lamp light softening Hannah's dark hair against pale cotton pillows.",
                        "hearing": "Soft winter rain against frosted glass and steady radiator clicks.",
                        "touch_and_kinesthetics": "Warm skin beneath his palms and unhurried breath against his throat.",
                        "smell": "Rain-damp wool fading into warm soap and clean linen.",
                        "taste": "Soft warmth of her lips.",
                    },
                    "triggered_memories": ["Beat 125 Phoenix bedroom quietness, two adults choosing presence with zero static left in the room."],
                    "emotions": {
                        "surface_emotion": "unhurried_present_desire",
                        "hidden_underlying_emotion": "deep_steady_devotion_without_possessiveness",
                    },
                    "needs": ["Hold tonight cleanly until dawn cuts back into Saturday's retraction cliff"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "After two days defending her integrity across mahogany tables, letting her guard drop completely brings sharp physical relief.",
                    "whole_life_pressure": "10:00 AM Saturday retraction decision looming at West 23rd Street.",
                    "sensory_perceptions": {
                        "sight": "Amber light across Roman's ringless left hand resting calm at her waist.",
                        "hearing": "Low steady cadence of his voice right beside her ear.",
                        "touch_and_kinesthetics": "Warm palms tracing steady down her ribs and spine.",
                        "smell": "Clean cotton and faint rain air.",
                        "taste": "Warmth of his mouth.",
                    },
                    "triggered_memories": ["Beat 39 Noe Valley kitchen, realizing she trusted the unperformed man behind the Vegas armor."],
                    "emotions": {
                        "surface_emotion": "unguarded_warm_parity",
                        "hidden_underlying_emotion": "braced_courage_for_ten_oclock_tomorrow",
                    },
                    "needs": ["Stay fully present in this warm room before stepping back onto West 23rd Street at dawn"],
                    "intentions": "Leave cleanly before either phone powers on tomorrow morning so Arthur's log stays spotless.",
                    "internal_monologue": "Tomorrow at ten Claire decides whether we fight a fifteen-million-dollar defamation suit, and at four-fifteen he flies back over the desert. Right now, none of them own a single inch of this room.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s169},
        "player_handoff": {
            "active_dilemma": "Fade to black on Friday night; sunrise brings the final twenty-five minutes of Alder Social Systems' 48-hour retraction ultimatum.",
            "prompt": "Fade in Saturday morning as Hannah exits cleanly ahead of phones powering on and Pacific Monthly convenes its recorded 9:48 AM retraction bridge.",
        },
    }
    beats.append((p169, b169))

    # =========================================================================
    # BEAT 170: Aftermath: Twenty-Five Minutes to Retraction
    # (Sat Feb 27, 2027, 9:35 AM EST / 14:35 UTC - Greenpoint Hotel -> West 23rd St Bridge)
    # =========================================================================
    p170 = (
        "Fade in twelve hours and fifteen minutes later at Saturday, February 27, 2027 at 9:35 AM EST (14:35 UTC) inside my sunlit Greenpoint hotel room beside my zipped canvas duffel. "
        "Hannah already buttoned her dark wool coat cleanly by the door before eight-thirty, touching two warm fingers lightly to my wrist with zero work talk before taking the train straight to West Twenty-Third Street so Arthur Glick's log stayed spotless. "
        "Thirteen minutes later at nine-forty-eight a.m. Eastern, twelve minutes before Alder Social Systems' forty-eight-hour retraction ultimatum expires, Pacific Monthly's formal recorded ethics line rings live on speakerphone with Claire Bennett, General Counsel Arthur Glick, Hannah Cole, and Samira Patel reading their final institutional decision to me strictly as an on-record named subject. "
        "I set my coffee cup flat beside my Phoenix boarding pass and speak strictly onto Arthur's tape: "
        "\"Roman Halek on your recorded ethics bridge at nine-forty-eight, Arthur, Claire, Hannah, Samira, alone in Greenpoint packing for my four-fifteen Phoenix flight. "
        "Zero off-record whispers crossed my room last night, and I am not offering a single outside fact now. "
        "Twelve minutes remain on Sutter and O'Brien's forty-eight-hour retraction demand; give me Pacific Monthly's formal on-record stance straight before ten o'clock strikes.\""
    )
    s170 = "\n".join([
        "FADE IN:",
        "",
        "INT. GREENPOINT HOTEL ROOM, BROOKLYN - MORNING",
        "",
        "Winter sun stripes rumpled cotton. HANNAH pauses cleanly at the door in her dark wool coat, touching two fingers to Roman's wrist before latching the lock.",
        "",
        "HANNAH",
        "Last night stays right where it belongs, Roman, zero hedging and zero marks on Arthur's log. Ten o'clock hits West Twenty-Third Street in an hour, so pack your duffel and catch me strictly on the recorded bridge.",
        "",
        "The latch clicks shut. Minutes later, CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), SAMIRA PATEL (V.O.), and HANNAH (V.O.) hold speakerphone.",
        "",
        "ROMAN",
        "Roman Halek on your recorded ethics bridge at nine-forty-eight, Arthur, Claire, Hannah, Samira, alone in Greenpoint packing for my four-fifteen Phoenix flight. Zero off-record whispers crossed my room last night, and I am not offering a single outside fact now. Twelve minutes remain on Sutter and O'Brien's forty-eight-hour retraction demand; give me Pacific Monthly's formal on-record stance straight before ten o'clock strikes. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"emotional": "unhurried_present_desire -> taut_daylight_vigilance"}, "Roman pivots cleanly from Greenpoint morning aftermath straight into Pacific Monthly's 10:00 AM retraction reckoning"),
        "",
        "SAMIRA PATEL (V.O.)",
        "Hear it straight from the Meridian co-byline you thought didn't trust you Thursday, Halek. Completely independently of you, Hannah, or any outside tip, I spent thirty-six hours pulling public Delaware commercial secured-creditor registries and New York Attorney General public enforcement dockets. At two a.m. I independently verified public Delaware U-C-C-One twenty-twenty-six-eight-four-one-nine-two-zero-four showing Meridian pledged its entire member billing ledger to Sequoia Creek Credit S-P-V LLC, whose registered Menlo Park office shares Suite four-ten-B directly inside Alder Social Systems' corporate treasury annex, alongside New York Attorney General inquiry N-Y-C-F-twenty-seven-zero-eight-eight-four! "
        + sc("M", "person_or_agent", "npc_samira_patel", 75, {"emotional": "sharp_territorial_resentment -> fierce_vindicated_triumph", "knowledge_gained": "independently_verified_delaware_ucc1_2026_8419204_and_ny_cf_27_0884_without_firewall_bleed"}, "Samira Patel independently verifies Sequoia Creek Credit SPV LLC's Delaware UCC-1 link to Alder without a single firewall leak"),
        "",
        "CLAIRE BENNETT (V.O.)",
        "Nine-fifty-eight Eastern, Mr. Halek. Pacific Monthly just transmitted our formal written refusal to Sutter and O'Brien rejecting every syllable of Alder's retraction demand, and in sixty seconds we are publishing Hannah Cole and Samira Patel's verified Saturday Morning Addendum placing Sequoia Creek Credit S-P-V LLC straight onto our front page! "
        + sc("W", "object", "obj_alder_retraction_demand", 100, {"spatial_location": "pacific_monthly_front_page_live", "functional_or_digital_state": "retraction_refused_at_958am_saturday_addendum_published_exposing_sequoia_creek_spv_alder_announcing_15m_monday_suit"}, "Claire Bennett refuses retraction at 9:58 AM and publishes Saturday Addendum exposing Sequoia Creek Credit SPV LLC"),
        "",
        "ARTHUR GLICK (V.O.)",
        "Do not pop champagne yet, anyone. Alder's CEO replied within ninety seconds notifying my desk they are filing their fifteen-million-dollar New York Supreme Court defamation complaint against Pacific Monthly at nine a.m. Monday morning, AND Nikhil Rao confirmed they are moving forward full-throttle on Priya Subramanian's two-point-four-million-dollar California injunction Tuesday! "
        + sc("N", "rule_or_effect", "trg_s3_dating_app_algorithm_probe", 75, {"activation_status": "firing", "intensity_level": "retraction_refused_saturday_addendum_live_alder_filing_15m_defamation_suit_monday"}, "Pacific Monthly refuses retraction under split-byline armor, triggering Alder's $15M Monday defamation strike", trigger_id="trg_s3_dating_app_algorithm_probe", targets=["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"]),
        "",
        "HANNAH (V.O.)",
        "Let them file Monday morning, Arthur, because Samira just nailed their own Menlo Park address to our masthead in broad daylight without a single crack in our wall! Safe flight back to Arizona this afternoon, Mr. Halek; Samira and I will be sitting behind Williamsburg's press rope Monday at five.",
    ])
    b170 = {
        "turn_metadata": {
            "beat_id": 170,
            "scene_title": "Aftermath: Twenty-Five Minutes to Retraction",
            "location_id": "greenpoint_hotel_room",
            "in_world_timestamp": "2027-02-27T14:35:00Z",
            "in_world_day_label": "Saturday, Feb 27, 2027 - 9:35 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 15 minutes",
            "calendar_check": "Advances monotonically +12h15m from Beat 169 (2027-02-27T02:20Z -> 14:35Z = Sat Feb 27, 9:35 AM EST).",
            "why_cut_here": "Delivers a crisp HBO morning aftermath turning into a massive 'yes, but worse' institutional stand: Pacific Monthly refuses retraction via Samira Patel's independent scoop, triggering Alder's $15M Monday defamation suit.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alder wants retraction by 10 AM; Samira and Claire want bulletproof independent proof; Arthur warns the stand triggers a $15M Monday defamation complaint.",
                    "what_if_they_fail": "If Schedule D stays sealed Monday and Tuesday goes south, Pacific Monthly fights a $15M libel war without the executed merger covenant.",
                    "why_now": "Alder's 48-hour retraction deadline expires live at 10:00 AM EST.",
                },
                "value_charge_flip": "retraction_crisis: brink_of_forced_correction -> defiant_addendum_facing_15m_lawsuit",
                "active_opposition_and_clock": "Alder's $15M Monday 9 AM NY defamation filing + Priya's Tuesday $2.4M injunction + Roman's 4:15 PM LGA->PHX flight.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Honoring Ruth Alvarez's split-byline firewall paid off magnificently when Samira Patel independently verified Sequoia Creek Credit SPV LLC, yet refusing retraction escalates Alder straight into a $15M Monday libel war. SHOULD: Independent journalism and spotless ethics walls stand together even when capital swings harder.",
            "pressure_and_dilemma": "Catch the 4:15 PM Phoenix flight after picking up Trevor O'Malley's Monday permit papers at LaGuardia so both Brooklyn and Scottsdale hold the line into March 1.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Firewall vindicated completely: Samira verified Sequoia Creek independently with zero tip from Roman or Hannah.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Retraction refused at 9:58 AM; Saturday Addendum goes live; Alder announces $15M NY defamation suit for Monday morning.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Public Addendum blows Sequoia Creek Credit SPV LLC onto front pages 48 hours before Meridian's March 1 Scottsdale/Brooklyn push.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Samira's Addendum cites public NY AG inquiry NY-CF-27-0884 directly.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Ruth Alvarez's split-byline architecture survives Alder's 48-hour ultimatum completely intact.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Rao confirms full-throttle pursuit of Tuesday's deposition and Priya's $2.4M injunction.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "Sequoia Creek Credit SPV LLC is now front-page news, raising pressure on Monday morning's NY Supreme stay hearing.",
                },
            ],
            "who_knows_what": {
                "npc_samira_patel": {
                    "knows": ["She independently verified Delaware UCC-1 #2026-8419204 and Suite 410-B Sand Hill Annex", "Claire refused retraction and published the Saturday Addendum", "Alder threatened a $15M Monday suit"],
                    "falsely_believes": ["Meridian's Brooklyn permit is now dead on arrival Monday at 5 PM"],
                    "hides": ["Grudging respect that Roman genuinely kept his mouth shut Thursday instead of spoiling her scoop"],
                    "must_not_know": ["About Jonah Beckwith's confidential NY AG proffer or Schedule D"],
                    "nested_tom": ["Samira knows Hannah respected her independent reporting hustle and they are now real partners behind Monday's press rope."],
                },
                "npc_hannah": {
                    "knows": ["Samira independently nailed Sequoia Creek Credit SPV LLC", "Alder is filing a $15M NY defamation suit Monday", "Roman flies home to Phoenix at 4:15 PM"],
                    "falsely_believes": ["The heaviest legal weight Monday sits in Manhattan rather than Scottsdale and Wilmington"],
                    "hides": ["Fierce relief that neither her byline nor their honest night broke under Alder's ultimatum"],
                    "must_not_know": ["About Jonah Beckwith's sworn proffer or Celia Vargas's Monday 9 AM Schedule D subpoena"],
                    "nested_tom": ["Hannah hears Roman's calm tone on the recorded bridge and smiles knowing both of them held the line clean."],
                },
            },
            "cause_and_effect": "Beat 163 Samira Patel's independent verification sprint & Beat 169 logged silence -> Because Samira independently uncovers Delaware UCC-1 #2026-8419204 before 10:00 AM, Claire refuses Alder's retraction demand and prints the Saturday Addendum, provoking Alder's $15M Monday defamation threat -> Sends Roman straight to LaGuardia Terminal B to receive Trevor's Monday permit file before flying back to Scottsdale.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_samira_patel",
                    "obvious_cliche_reaction": "Apologize profusely to Roman for being rude on Thursday.",
                    "original_chosen_reaction": "Deliver her independent Delaware UCC-1 scoop with crisp, unapologetic newsroom swagger ('Hear it straight from the Meridian co-byline you thought didn't trust you Thursday').",
                    "new_light_reframe": "Turns Beat 163's newsroom friction into earned professional parity without cheap sentimentality.",
                    "voice_fingerprint_check": "Fast, razor-sharp investigative reporter pride ('independently verified public Delaware U-C-C-One', 'nailing their own Menlo Park address').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Samira Patel land Sequoia Creek completely independently validates every ounce of silence he held inside Conference Room B.",
                    "whole_life_pressure": "4:15 PM LGA->PHX flight; checking out of Greenpoint on $2,219 balance.",
                    "sensory_perceptions": {
                        "sight": "Bright Saturday sun slanting across his zipped duffel and boarding pass.",
                        "hearing": "Claire Bennett's clipped refusal and Hannah's warm steady sign-off on tape.",
                        "touch_and_kinesthetics": "Warm ceramic mug resting steady in his palm.",
                        "smell": "Fresh hotel drip coffee and crisp winter air.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 109 Ruth Alvarez clearing PM-27-014 so Hannah could publish against Rafael Solis."],
                    "emotions": {
                        "surface_emotion": "taut_daylight_vigilance",
                        "hidden_underlying_emotion": "quiet_pride_in_hannah_and_samira_backbone",
                    },
                    "needs": ["Meet Trevor O'Malley at LaGuardia Terminal B at 2:40 PM before boarding for Scottsdale"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s170},
        "player_handoff": {
            "active_dilemma": "Pacific Monthly refused retraction and exposed Sequoia Creek Credit SPV LLC on its front page, triggering Alder's $15M Monday defamation suit while Roman heads to LaGuardia for Phoenix.",
            "prompt": "Meet Trevor O'Malley at LaGuardia Terminal B at 2:40 PM with Miriam Cho on speakerphone to lock down Brooklyn before flying back to Ray's Scottsdale block.",
        },
    }
    beats.append((p170, b170))

    # =========================================================================
    # BEAT 171: Terminal B Before the March Clocks
    # (Sat Feb 27, 2027, 2:40 PM EST / 19:40 UTC - LaGuardia Terminal B Concourse)
    # =========================================================================
    p171 = (
        "Five hours and five minutes later at Saturday, February 27 at 2:40 PM EST (19:40 UTC), ninety minutes before my four-fifteen economy flight back to Phoenix on two thousand two hundred nineteen dollars in checking, I sit beside Trevor O'Malley on a steel bench outside LaGuardia Terminal B security while snow flurries drift past jet bridges and Miriam Cho connects crisp on speakerphone from Chambers Street. "
        "Trevor hands me a crisp copy of his notarized municipal opposition packet for Monday's five p.m. Williamsburg permit re-hearing, his posture steadier than last week yet clearly carrying the real weight of standing up in Brooklyn without me sitting beside him. "
        "I tuck his notarized pages flat inside my binder beside my boarding pass and speak plainly to both of them: "
        "\"You already stood up to Brent Gallagher across a Bedford Avenue coffee counter and turned his HR voicemail into a New York Attorney General docket, Trevor, so stop acting like Monday's five p.m. civic board requires a Vegas fixer sitting next to you. "
        "Your own actuarial HR lead backed you in writing, Pacific Monthly's Saturday Addendum just put Sequoia Creek Credit S-P-V LLC on every council member's phone, and Miriam is handling Twenty-Eight Liberty Street. "
        "Miriam, give both of us the exact Monday morning court calendar before I clear security, and tell me straight whether Greg Halvorsen already landed back in Scottsdale.\""
    )
    s171 = "\n".join([
        "INT. LAGUARDIA AIRPORT, TERMINAL B CONCOURSE - AFTERNOON",
        "",
        "Gray flurries drift past terminal glass. TREVOR O'MALLEY hands Roman a notarized Brooklyn opposition folder while MIRIAM CHO (V.O.) speaks crisp over speakerphone.",
        "",
        "ROMAN",
        "You already stood up to Brent Gallagher across a Bedford Avenue coffee counter and turned his HR voicemail into a New York Attorney General docket, Trevor, so stop acting like Monday's five p.m. civic board requires a Vegas fixer sitting next to you. Your own actuarial HR lead backed you in writing, Pacific Monthly's Saturday Addendum just put Sequoia Creek Credit S-P-V LLC on every council member's phone, and Miriam is handling Twenty-Eight Liberty Street. Miriam, give both of us the exact Monday morning court calendar before I clear security, and tell me straight whether Greg Halvorsen already landed back in Scottsdale. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "lga_terminal_b_concourse", "emotional": "taut_daylight_vigilance -> steady_unsentimental_focus"}, "Roman locks Brooklyn coordination with Trevor and Miriam at LaGuardia ahead of his Phoenix flight"),
        "",
        "TREVOR O'MALLEY",
        "Fair point, Halek, though don't pretend stepping up to that Williamsburg microphone Monday at five without you feels casual. Still, my girlfriend from McCarren Park running club is sitting in row two with two other former Meridian guys who read Samira Patel's Saturday Addendum this morning and refused to sign Brent's gag waivers! I am not backing down an inch in Brooklyn; just make sure you keep Halvorsen busy in Arizona! "
        + sc("M", "person_or_agent", "npc_trevor_omalley", 50, {"location": "lga_terminal_b_concourse", "emotional": "ice_cold_sovereign_defiance -> grounded_unflinching_ownership"}, "Trevor owns Monday's Williamsburg permit testimony with two newly energized former Meridian members"),
        "",
        "MIRIAM CHO (V.O.)",
        "Here is your exact Monday clock, Roman, so write every hour down before takeoff. First, Meridian's Wilmington firm got an emergency order-to-show-cause slot before New York Supreme Court Justice Deborah Lin at eight-thirty a.m. Eastern Monday trying to stay Celia Vargas's Schedule D subpoena until Tuesday afternoon! If Justice Lin denies their stay, Celia walks Schedule D straight into Williamsburg Civic Hall before five p.m.! "
        + sc("W", "object", "obj_ny_ag_schedule_d_subpoena", 50, {"spatial_location": "ny_supreme_court_justice_deborah_lin_docket", "functional_or_digital_state": "emergency_stay_hearing_set_monday_830am_est_before_justice_deborah_lin_ahead_of_5pm_brooklyn_vote"}, "Emergency NY Supreme Court stay hearing on Schedule D locked for Monday 8:30 AM EST before Justice Deborah Lin"),
        "",
        "MIRIAM CHO (V.O.)",
        "Second, flight-tracker records confirm Greg Halvorsen's Scottsdale charter touched down at Scottsdale Airport at eleven a.m. Mountain, and Brent Gallagher flew west right behind him to host a huge Monday morning 'Founding Scottsdale Open House' five blocks from Ray Mendoza's door before flying back east or dialing into Brooklyn! Oh, and keep your eyes on your Phoenix checking balance: Stripe's automated portal just confirmed your ninety-day reserve hold finally unwinds at twelve-oh-one a.m. Monday March first, releasing your three thousand three hundred dollars in earned December and January workshop tuition cleanly.",
        "",
        "A boarding announcement chimes overhead. Trevor extends a steady hand across the steel bench.",
        "",
        "TREVOR O'MALLEY",
        "Go hold Scottsdale, Roman. Brooklyn's got Monday at five covered.",
    ])
    b171 = {
        "turn_metadata": {
            "beat_id": 171,
            "scene_title": "Terminal B Before the March Clocks",
            "location_id": "lga_terminal_b_concourse",
            "in_world_timestamp": "2027-02-27T19:40:00Z",
            "in_world_day_label": "Saturday, Feb 27, 2027 - 2:40 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 5 minutes",
            "calendar_check": "Advances monotonically +5h05m from Beat 170 (2027-02-27T14:35Z -> 19:40Z = Sat Feb 27, 2:40 PM EST).",
            "why_cut_here": "Cuts cleanly at boarding time after locking Monday's 8:30 AM Justice Deborah Lin hearing, Halvorsen/Gallagher's return to Scottsdale, and Monday 12:01 AM's Stripe unlock.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Trevor confident owning Brooklyn solo while Miriam tracks Monday's 8:30 AM stay hearing; Wilmington wants Justice Deborah Lin to delay Schedule D past Monday's 5 PM permit vote.",
                    "what_if_they_fail": "If Justice Lin stays Schedule D AND Halvorsen opens Scottsdale unopposed Monday morning, Meridian locks both coasts.",
                    "why_now": "Boarding begins in 90 minutes and Monday's clocks start in 42 hours.",
                },
                "value_charge_flip": "bicoastal_handoff: roman_carrying_brooklyn -> trevor_owning_brooklyn_while_roman_flies_to_scottsdale",
                "active_opposition_and_clock": "Monday 8:30 AM NY Supreme stay hearing (Justice Deborah Lin) + Halvorsen & Gallagher staging Monday Scottsdale grand opening + Tuesday 10 AM PST federal oath.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: One man cannot stand in Manhattan, Brooklyn, Scottsdale, and San Jose at once; fighting a $6M syndicate requires real adult peers owning their own turf. SHOULD: Agency shared across grown adults outlasts centralized corporate control.",
            "pressure_and_dilemma": "Fly west to Phoenix on $2,219 checking (Stripe unlocking Monday 12:01 AM) and find a clean Arizona statutory wrench to jam Gallagher's Monday flagship five blocks from Ray's roastery.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman boards for Phoenix while Hannah and Samira prepare for Monday's $15M suit and 5 PM Brooklyn vote.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Samira's Saturday Addendum already sparked two more Brooklyn Meridian members to refuse Gallagher's gag waivers.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Both Greg Halvorsen and Brent Gallagher flew back to Scottsdale ahead of Monday's open house five blocks from Ray's shop.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Trevor brings two additional former Meridian members to Monday's 5 PM civic hearing.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Justice Lin's 8:30 AM Monday ruling decides whether Schedule D surfaces before Tuesday's Priya hearing.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Monday 12:01 AM Stripe unlock restores routine studio solvency ($3,300 earned tuition) ahead of Tuesday's remote deposition.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "Wilmington's 8:30 AM Monday stay motion directly guards the $6M note's automatic conversion deadline.",
                },
            ],
            "who_knows_what": {
                "npc_trevor_omalley": {
                    "knows": ["Two other former Meridian members refused Gallagher's waivers after reading Samira's Saturday Addendum", "Justice Deborah Lin hears Wilmington's stay at 8:30 AM Monday"],
                    "falsely_believes": ["Halvorsen staying in Arizona means Brooklyn Civic Hall will fold easily"],
                    "hides": ["Genuine excitement realizing his girlfriend is proud to sit in row two Monday afternoon"],
                    "must_not_know": ["About Roman's $2,219 checking balance or Hannah's personal relationship with Roman"],
                    "nested_tom": ["Trevor respects Roman for handing Brooklyn's microphone cleanly back to its own residents instead of hogging center stage."],
                },
            },
            "cause_and_effect": "Beat 170 Saturday Addendum -> Because Samira's front-page verification rallies two more Brooklyn members behind Trevor while Halvorsen and Gallagher fly back to Scottsdale for Monday's open house -> Roman hands Brooklyn cleanly to Trevor and Miriam and boards his 4:15 PM flight west to defend Ray's roastery.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_trevor_omalley",
                    "obvious_cliche_reaction": "Beg Roman to cancel his flight and rescue Brooklyn personally.",
                    "original_chosen_reaction": "Admit honestly he's nervous yet stand firm with his McCarren Park girlfriend and two fellow former members owning Monday's civic room himself.",
                    "new_light_reframe": "Completes Trevor's arc from trapped subscription victim to sovereign neighborhood citizen.",
                    "voice_fingerprint_check": "Dry, grounded Greenpoint actuary voice ('my girlfriend from McCarren Park running club is sitting in row two', 'Brooklyn's got Monday at five covered').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Leaving Brooklyn in Trevor's capable hands and knowing his honest December/January tuition clears Monday morning restores quiet equilibrium.",
                    "whole_life_pressure": "Boarding Group 4 economy to Phoenix; $2,219 liquid checking until Monday 12:01 AM Stripe unlock.",
                    "sensory_perceptions": {
                        "sight": "Snow flurries drifting past Terminal B glass and Trevor's crisp notarized pages.",
                        "hearing": "Gate announcements blending with Miriam's crisp Monday schedule.",
                        "touch_and_kinesthetics": "Canvas duffel strap resting worn across his shoulder.",
                        "smell": "Airport espresso and wet winter coats.",
                        "taste": "Dry cabin air anticipation.",
                    },
                    "triggered_memories": ["Beat 57 seeing Hannah off at Sky Harbor Terminal 4 curb when both refused to shrink their craft."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_focus",
                        "hidden_underlying_emotion": "quiet_pride_watching_trevor_claim_his_own_ground",
                    },
                    "needs": ["Land in Phoenix tonight and walk straight into Ray Mendoza's roastery"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s171},
        "player_handoff": {
            "active_dilemma": "Justice Deborah Lin hears Wilmington's stay motion Monday at 8:30 AM EST while Halvorsen and Gallagher are already back in Scottsdale preparing Monday's flagship open house five blocks from Ray's roastery.",
            "prompt": "Land in Phoenix Saturday night and walk straight into Ray Mendoza's Scottsdale roastery studio to face the Arizona front.",
        },
    }
    beats.append((p171, b171))

    # =========================================================================
    # BEAT 172: The Desert Counter
    # (Sat Feb 27, 2027, 8:15 PM MST / Sun 03:15 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p172 = (
        "Seven hours and thirty-five minutes later at Saturday, February 27 at 8:15 PM MST (Sunday 03:15 UTC), warm roasted coffee air greets me as I push through Ray Mendoza's unlocked Scottsdale alley door carrying my canvas duffel straight from Sky Harbor Airport, passing Meridian's glowing matte-black billboards five blocks north announcing Monday's 'Founding Scottsdale Open House.' "
        "Inside around twelve neatly stacked folding chairs sit Ray Mendoza, Evan Prieto, Kyle sweeping roasted chaff beside the doorway, and a visibly wound-up Marcus slapping one of Gallagher's glossy five-hundred-dollar referral flyers flat onto cedar wood and barking straight at Kyle to tell the room what Gallagher promised inside the club. "
        "Before Kyle's face hardens into defensive shame, I set my duffel gently beside the brick wall and cut straight across Marcus's elbow with calm, unyielding authority: "
        "\"Back off two paces right now, Marcus, and keep Kyle's name completely out of Meridian's file. "
        "Kyle signed a ten-thousand-dollar liquidated-damages NDA at five-fifty-five Wednesday morning so he could close his Mesa Credit Union truck loan Friday, and he kept his word to both his lender and this room without asking anyone for charity. "
        "If we start leaning on a twenty-five-year-old to gamble ten grand just because Brent Gallagher hung black billboards five blocks up Scottsdale Road, we are no better than Halvorsen. "
        "Now take a breath, Ray pour me a cup of dark roast, and tell me what public Arizona text just landed on my phone from Valeria.\""
    )
    s172 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - NIGHT",
        "",
        "Warm bulbs light twelve stacked chairs. MARCUS slaps a black Meridian flyer onto cedar facing KYLE as RAY MENDOZA and EVAN PRIETO watch Roman enter from the alley.",
        "",
        "ROMAN",
        "Back off two paces right now, Marcus, and keep Kyle's name completely out of Meridian's file. Kyle signed a ten-thousand-dollar liquidated-damages NDA at five-fifty-five Wednesday morning so he could close his Mesa Credit Union truck loan Friday, and he kept his word to both his lender and this room without asking anyone for charity. If we start leaning on a twenty-five-year-old to gamble ten grand just because Brent Gallagher hung black billboards five blocks up Scottsdale Road, we are no better than Halvorsen. Now take a breath, Ray pour me a cup of dark roast, and tell me what public Arizona text just landed on my phone from Valeria. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "emotional": "steady_unsentimental_focus -> fierce_protective_steadiness"}, "Roman returns to Scottsdale and shuts down Marcus's pressure on Kyle immediately"),
        "",
        "MARCUS",
        "Fine, you are right, I crossed the line, Kyle, sorry! Look out that front window though, Roman: Greg Halvorsen walked past Ray's parking lot at five o'clock today in cashmere slacks pointing at our strip-mall awning like he owns Maricopa County! Watching them dump six million dollars of Silicon Valley money five blocks away while my own client ledger barely breaks even makes me want to throw a chair through their glass! "
        + sc("M", "person_or_agent", "npc_marcus", 50, {"emotional": "fierce_unbought_craft_pride -> raw_overheated_frustration"}, "Marcus snaps under Halvorsen's neighborhood intimidation before catching himself and apologizing to Kyle"),
        "",
        "Kyle leans his broom evenly against the brick, holding Marcus's gaze with quiet, steady adult dignity.",
        "",
        "KYLE",
        "Apology accepted, Marcus, and hear me plain so nobody worries again: my Mesa Credit Union pickup loan closed clean at two o'clock Friday, my hauling route is safe, and I am keeping every word of my signature because a grown man honors what he signs. I am also still sitting in one of these twelve folding chairs every Tuesday night because nobody here treats me like a wallet. "
        + sc("M", "person_or_agent", "npc_kyle", 25, {"emotional": "bruised_relieved_shame -> calm_unshakeable_dignity", "social_relational": "truck_refinance_closed_honors_10k_nda_while_claiming_permanent_tuesday_chair"}, "Kyle stands firmly on his adult dignity honoring his $10,000 NDA while claiming his Tuesday chair"),
        "",
        "Ray slides a steaming ceramic mug of black Guatemalan roast across the cedar counter beside Roman's lit phone screen.",
        "",
        "RAY MENDOZA",
        "Good man, Kyle. Now read that text from your Nevada compliance friend Valeria out loud, kid, because Evan and I almost spit out our coffee when you stepped off the plane. She says she checked Arizona Secretary of State registries after reading Pacific Monthly's Saturday Addendum and found something huge under Arizona Revised Statutes Forty-Four-Seventeen-Ninety-Seven! She is waiting at the sunlit coffee patio off Scottsdale Road tomorrow at nine-ten a.m. strictly off shift.",
        "",
        "EVAN PRIETO",
        "And I already printed Meridian's public Scottsdale business registration off the state portal, Roman. Turns out Brent Gallagher forgot one dull piece of Arizona paperwork before hanging those twenty-thousand-dollar matte-black banners!",
    ])
    b172 = {
        "turn_metadata": {
            "beat_id": 172,
            "scene_title": "The Desert Counter",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-02-28T03:15:00Z",
            "in_world_day_label": "Saturday, Feb 27, 2027 - 8:15 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 35 minutes",
            "calendar_check": "Advances monotonically +7h35m from Beat 171 (2027-02-27T19:40Z -> 2027-02-28T03:15Z = Sat Feb 27, 8:15 PM MST / 10:15 PM EST).",
            "why_cut_here": "Cuts cleanly after Marcus's authentic friction beat, Kyle's dignified defense of his own adult agency, and Valeria's Arizona statutory hook for Sunday morning.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Marcus wants ammunition against Halvorsen's neighborhood taunt; Kyle wants his adult choice and NDA respected; Roman wants an Arizona public-law lever that never puts Kyle at risk.",
                    "what_if_they_fail": "Pressuring Kyle destroys twelve-chair trust AND hands Gallagher a $10,000 breach suit.",
                    "why_now": "Halvorsen walked past Ray's parking lot at 5 PM and Meridian's open house launches Monday morning.",
                },
                "value_charge_flip": "scottsdale_morale: frayed_by_intimidation -> re_anchored_by_dignity_and_valeria_lead",
                "active_opposition_and_clock": "Meridian's Monday morning Scottsdale open house five blocks away + Kyle's binding $10,000 NDA.",
                "someone_behaves_badly": "Marcus loses his temper after seeing Halvorsen gloat outside Ray's parking lot and pressures Kyle to violate his $10,000 NDA.",
            },
            "core_problem": "IS: Watching a billionaire gloat outside your parking lot makes honest allies tempted to cut ethical corners against their own people. SHOULD: Protecting Kyle's adult choice and using public Arizona law beats rage every single time.",
            "pressure_and_dilemma": "Meet Valeria strictly on public off-shift terms Sunday at 9:10 AM to inspect A.R.S. 44-1797 before confronting Halvorsen and Gallagher outside their new flagship.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman lands back in Phoenix keeping clean bicoastal discipline ahead of Monday's storm.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Pacific Monthly's Saturday Addendum prompted Valeria to inspect Arizona public corporate registries.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Halvorsen personally gloated outside Ray's strip-mall awning ahead of Monday's flagship opening.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Hard invariant honored live: Roman shuts down Marcus to keep Kyle's $10,000 NDA and adult agency 100% protected.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Arizona statutory lead stays wholly separate from West 23rd Street and Miriam's Priya screen.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Roman prepares locally in Phoenix ahead of Tuesday 10:00 AM PST remote federal oath.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "Disrupting Meridian's Monday Scottsdale flagship launch directly stalls the second condition of the $6M automatic conversion.",
                },
            ],
            "who_knows_what": {
                "npc_kyle": {
                    "knows": ["His Mesa Credit Union truck loan closed Friday at 2 PM", "Roman defended his $10,000 NDA fiercely against Marcus", "He keeps his Tuesday chair permanently"],
                    "falsely_believes": ["His personal part in the Meridian clash is now totally finished"],
                    "hides": ["Deep quiet respect for Roman realizing the twelve-chair rule was never just talk"],
                    "must_not_know": ["About Jonah Beckwith's NY AG proffer or Alder's $15M Manhattan defamation threat"],
                    "nested_tom": ["Kyle sees Marcus apologize sincerely and knows this room is genuinely worth showing up for."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Halvorsen stood outside his parking lot at 5 PM", "Valeria texted Roman an Arizona statutory lead under A.R.S. 44-1797"],
                    "falsely_believes": ["One clean state violation might shut down Gallagher's flagship before Monday morning"],
                    "hides": ["Quiet pride seeing twelve chairs hold together under pressure"],
                    "must_not_know": ["About Roman's Tuesday federal remote deposition or Priya's $2.4M suit"],
                    "nested_tom": ["Ray knows Roman flies straight back to the roastery first whenever Arizona gets squeezed."],
                },
            },
            "cause_and_effect": "Beat 171 flight home to Phoenix -> Because Halvorsen gloats outside Ray's roastery, Marcus snaps at Kyle until Roman defends Kyle's adult NDA boundary cleanly, right as Valeria texts an A.R.S. 44-1797 statutory lead -> Sets up Sunday morning's sunlit Scottsdale patio meeting with Valeria.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kyle",
                    "obvious_cliche_reaction": "Tear up his NDA dramatically and volunteer to testify anyway.",
                    "original_chosen_reaction": "Hold firm with quiet working-class dignity: confirm his truck loan closed, honor his signed word without shame, and keep his Tuesday folding chair.",
                    "new_light_reframe": "Proves that honoring free will and real economic constraints builds deeper character growth than heroic melodrama.",
                    "voice_fingerprint_check": "Plain, grounded Arizona tradesman steadiness ('a grown man honors what he signs', 'nobody here treats me like a wallet').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Stepping into warm roasted-coffee air after ten freezing days in New York grounds his nervous system instantly.",
                    "whole_life_pressure": "$2,219 liquid checking until Monday 12:01 AM Stripe unlock; 9:10 AM Sunday coffee with Valeria.",
                    "sensory_perceptions": {
                        "sight": "Twelve stacked steel folding chairs gleaming warm beside Ray's burlap bean sacks.",
                        "hearing": "Marcus's gruff apology and Kyle's steady broom tap.",
                        "touch_and_kinesthetics": "Warm ceramic coffee mug wrapping chilled travel fingers.",
                        "smell": "Fresh roasted Guatemalan dark roast and dry desert night.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Beat 127 Brent Gallagher sliding his glossy linen brochure across this exact cedar counter a month ago."],
                    "emotions": {
                        "surface_emotion": "fierce_protective_steadiness",
                        "hidden_underlying_emotion": "warm_relief_being_back_on_home_ground",
                    },
                    "needs": ["Meet Valeria at 9:10 AM Sunday to inspect A.R.S. 44-1797 and confront Gallagher's flagship cleanly"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s172},
        "player_handoff": {
            "active_dilemma": "Halvorsen and Gallagher are opening Meridian's Scottsdale flagship five blocks from Ray's roastery tomorrow morning, while Kyle's $10,000 NDA remains strictly off-limits and Valeria flagged A.R.S. 44-1797.",
            "prompt": "Meet Valeria strictly off-shift Sunday at 9:10 AM on a sunlit Scottsdale patio to inspect Meridian's missing Arizona surety bond.",
        },
    }
    beats.append((p172, b172))

    # =========================================================================
    # BEAT 173: The Surety Bond Seam
    # (Sun Feb 28, 2027, 9:10 AM MST / 16:10 UTC - Sunlit Scottsdale Coffee Patio)
    # =========================================================================
    p173 = (
        "Twelve hours and fifty-five minutes later at Sunday, February 28, 2027 at 9:10 AM MST (16:10 UTC), crisp Arizona morning light warms a plain public patio table off Scottsdale Road where Valeria sits across from me in plain navy cotton beside two plastic cups of iced black tea, zero Vegas emerald silk, zero booth slips, strictly public records on an off-shift Sunday morning. "
        "Before reaching for the crisp Arizona Secretary of State and Corporation Commission printouts resting under her sunglasses, I set my own three-dollar tea receipt flat beside my ringless left hand and greet her with dry Season One respect: "
        "\"Four months ago in Nevada you told me to check how much rent was left on my penthouse if I stopped selling Vegas what it wanted to buy, Valeria, and last month at that walnut bar you flagged Greg Halvorsen's Scottsdale seed money before anyone else caught it. "
        "Zero off-books compliance favors today; keep your Nevada badge spotless. "
        "Show me plainly what public Arizona statutory seam you spotted under Arizona Revised Statutes Forty-Four-Seventeen-Ninety-Seven after reading Samira Patel's Saturday Addendum, and tell me straight whether Ray and Marcus can file it cleanly before Gallagher opens his doors tomorrow morning without coming within ten miles of Kyle's NDA.\""
    )
    s173 = "\n".join([
        "EXT. SCOTTSDALE COFFEE PATIO, ARIZONA - MORNING",
        "",
        "Bright desert sun hits wrought iron beside two iced black teas. VALERIA, 26, in plain navy cotton, slides two public Arizona state registry sheets across to Roman.",
        "",
        "ROMAN",
        "Four months ago in Nevada you told me to check how much rent was left on my penthouse if I stopped selling Vegas what it wanted to buy, Valeria, and last month at that walnut bar you flagged Greg Halvorsen's Scottsdale seed money before anyone else caught it. Zero off-books compliance favors today; keep your Nevada badge spotless. Show me plainly what public Arizona statutory seam you spotted under Arizona Revised Statutes Forty-Four-Seventeen-Ninety-Seven after reading Samira Patel's Saturday Addendum, and tell me straight whether Ray and Marcus can file it cleanly before Gallagher opens his doors tomorrow morning without coming within ten miles of Kyle's NDA. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_coffee_patio", "emotional": "fierce_protective_steadiness -> razor_daylight_clarity"}, "Roman meets Valeria strictly on public off-shift terms echoing Season 1 and Season 2 daylight boundaries"),
        "",
        "Valeria smiles faintly, tapping the yellow-highlighted Arizona statutory sheet with one clean fingertip.",
        "",
        "VALERIA",
        "Relax, Roman, zero Strip shortcuts and zero badge crossover. I read Pacific Monthly's Saturday Addendum over breakfast, saw Greg Halvorsen's new Scottsdale flagship opening five blocks from Ray Mendoza's shop tomorrow, and pulled public Arizona Secretary of State surety registries out of pure professional habit. Read Arizona Revised Statutes Section Forty-Four-Seventeen-Ninety-Seven on page one: any prepaid Arizona health-spa or biometric wellness studio collecting more than one thousand dollars upfront on annual contracts MUST post a one-hundred-thousand-dollar statutory consumer surety bond before opening its doors, AND print an unconditional three-day statutory cancellation right! "
        + sc("W", "object", "obj_az_surety_bond_record", 75, {"spatial_location": "scottsdale_coffee_patio_and_az_sos_public_registry", "functional_or_digital_state": "public_az_sos_search_proves_meridian_scottsdale_llc_lacks_mandatory_100k_surety_bond_under_ars_44_1797"}, "Valeria hands Roman public Arizona Secretary of State proof that Meridian Scottsdale LLC violated A.R.S. 44-1797 surety-bond law"),
        "",
        "VALERIA",
        "Look at Meridian Scottsdale LLC's official public registry status stamped nine a.m. this morning: zero surety bond filed, zero health-spa registration on record, and Clause Nine-B directly violates Arizona's mandatory three-day statutory cancellation statute! You do not need Kyle's name, his truck note, or a single confidential line from inside their club! Ray Mendoza and Marcus can file an online Arizona Attorney General Consumer Protection complaint in ten minutes flat using strictly Meridian's public brochure, Evan's county permit M-C-twenty-seven-eight-eight-one-four, and that blank state bond table! "
        + sc("M", "person_or_agent", "npc_valeria", 25, {"location": "scottsdale_coffee_patio", "emotional": "warm_equal_respect -> dry_unsentimental_amusement", "knowledge_gained": "meridian_scottsdale_llc_operating_without_mandatory_100k_ars_44_1797_surety_bond"}, "Valeria delivers strictly public Arizona statutory proof exposing Meridian's unregistered Scottsdale flagship"),
        "",
        "Valeria stands smoothly, sliding her sunglasses on with wry Season One candor.",
        "",
        "VALERIA",
        "Same Strip hustlers in brushed cotton, Roman. Greg Halvorsen expects you to picket his patio with a megaphone tomorrow morning, not hand his commercial landlord a public Arizona Attorney General consumer-bond citation. Buy your own tea, stay out of federal contempt Tuesday, and tell Hannah her co-byline actually earned her ink yesterday.",
    ])
    b173 = {
        "turn_metadata": {
            "beat_id": 173,
            "scene_title": "The Surety Bond Seam",
            "location_id": "scottsdale_coffee_patio",
            "in_world_timestamp": "2027-02-28T16:10:00Z",
            "in_world_day_label": "Sunday, Feb 28, 2027 - 9:10 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 55 minutes",
            "calendar_check": "Advances monotonically +12h55m from Beat 172 (2027-02-28T03:15Z -> 16:10Z = Sun Feb 28, 9:10 AM MST / 11:10 AM EST).",
            "why_cut_here": "Cuts cleanly after Valeria's grounded Season 1/2 callback equips Roman, Ray, and Marcus with an ironclad public Arizona statutory weapon (`A.R.S. 44-1797`) that completely spares Kyle's NDA.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants a clean Arizona lever against Monday's Scottsdale flagship without touching Kyle's NDA; Valeria delivers strictly public A.R.S. 44-1797 surety-bond non-compliance.",
                    "what_if_they_fail": "Meridian opens five blocks from Ray's roastery unopposed Monday morning, satisfying the second trigger condition of Alder's $6M shadow conversion.",
                    "why_now": "Twenty-four hours before Monday's March 1 Scottsdale grand opening.",
                },
                "value_charge_flip": "arizona_leverage: gagged_by_kyle_nda -> armed_with_public_ars_44_1797_statute",
                "active_opposition_and_clock": "Monday March 1 Scottsdale grand opening + Brooklyn permit re-hearing + Tuesday March 2 San Jose oath.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Venture-backed wellness franchises hire elite Silicon Valley lawyers to draft NDAs yet overlook boring state consumer-bond statutes. SHOULD: Boring public law enforced cleanly protects ordinary shops without forcing gagged workers to take risks.",
            "pressure_and_dilemma": "Have Ray and Marcus file online AZ AG complaint AZ-CP-27-0419 immediately, then walk five blocks north to hand Gallagher and Halvorsen the public receipt in daylight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Valeria compliments Samira Patel's independent Saturday Addendum; zero editorial bleed occurs.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Samira's Saturday Addendum triggered Valeria's public-records check in Arizona.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "A.R.S. 44-1797 exposes Meridian's Scottsdale flagship as operating without a mandatory $100k state consumer surety bond.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Clause 9-B directly violates Arizona's statutory 3-day cancellation rule without needing Kyle's gagged testimony.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Strictly Arizona statutory enforcement running parallel to Monday's NY Supreme Court hearing.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Valeria reminds Roman sharply to stay spotless under Tuesday's federal oath.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "AZ AG surety-bond non-compliance directly threatens Meridian's Monday Scottsdale flagship launch condition.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Meridian Scottsdale LLC never posted the mandatory $100k A.R.S. 44-1797 surety bond", "Samira Patel published the Sequoia Creek Saturday Addendum"],
                    "falsely_believes": ["Halvorsen will back off Scottsdale's launch once confronted with an AZ AG bond filing"],
                    "hides": ["Quiet enduring affection seeing Roman beat corporate hustlers strictly with dull daylight statutes"],
                    "must_not_know": ["About Jonah Beckwith's confidential NY AG proffer or Miriam's frosted-glass Priya defense"],
                    "nested_tom": ["Valeria knows Roman will never touch Kyle's NDA now that he holds a clean public Arizona statute."],
                },
            },
            "cause_and_effect": "Beat 172 Valeria's text -> Because Valeria hands Roman strictly public Arizona Secretary of State proof that Meridian violated A.R.S. 44-1797's mandatory $100k surety-bond law, Ray and Marcus can file AZ AG inquiry AZ-CP-27-0419 cleanly without breaching Kyle's NDA -> Sends Roman and Evan straight up Scottsdale Road at 12:30 PM to face Halvorsen and Gallagher outside their new glass doors.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Use insider gaming-commission pull to lean illegally on Halvorsen's Scottsdale landlord.",
                    "original_chosen_reaction": "Keep her compliance badge 100% spotless and pull a boring public Arizona Secretary of State surety-bond table over a three-dollar iced tea.",
                    "new_light_reframe": "Pays off Valeria's complete three-season growth from Strip VIP host to sharp public compliance pro.",
                    "voice_fingerprint_check": "Dry, crisp desert poise ('Same Strip hustlers in brushed cotton', 'Buy your own tea, stay out of federal contempt Tuesday').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Valeria across a sunlit wrought-iron table in plain navy cotton highlights how thoroughly every single Season 1 survivor remade their life without Vegas flash.",
                    "whole_life_pressure": "$2,219 liquid checking until 12:01 AM tonight when Stripe unlocks; Tuesday 10 AM PST federal oath.",
                    "sensory_perceptions": {
                        "sight": "Yellow highlighter cutting cleanly across blank Arizona surety-bond lines under desert sun.",
                        "hearing": "Ice clinking softly against plastic as Valeria stands.",
                        "touch_and_kinesthetics": "Dry Arizona morning warmth on his forearms.",
                        "smell": "Sun-warmed citrus trees and black tea.",
                        "taste": "Unsweetened iced black tea.",
                    },
                    "triggered_memories": ["Beat 10 Valeria warning Roman inside her VIP office to check the rent on his penthouse; Beat 128 walnut bar check-in."],
                    "emotions": {
                        "surface_emotion": "razor_daylight_clarity",
                        "hidden_underlying_emotion": "steady_unsentimental_gratitude_for_valeria_craft",
                    },
                    "needs": ["File AZ-CP-27-0419 with Ray and Marcus, then walk five blocks north to Meridian's new glass patio at 12:30 PM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s173},
        "player_handoff": {
            "active_dilemma": "Meridian Scottsdale LLC lacks the mandatory $100,000 consumer surety bond under A.R.S. 44-1797; Ray and Marcus file AZ AG inquiry AZ-CP-27-0419 online immediately.",
            "prompt": "Walk five blocks north up Scottsdale Road at 12:30 PM with Evan Prieto to hand Brent Gallagher and Greg Halvorsen the public Arizona Attorney General filing receipt in broad daylight.",
        },
    }
    beats.append((p173, b173))

    # =========================================================================
    # BEAT 174: Two Hundred Yards from Twelve Chairs
    # (Sun Feb 28, 2027, 12:30 PM MST / 19:30 UTC - New Scottsdale Meridian Flagship Patio)
    # =========================================================================
    p174 = (
        "Three hours and twenty minutes later at Sunday, February 28 at 12:30 PM MST (19:30 UTC), high Arizona noon glare hits the fresh travertine and matte-black banners of Meridian Brotherhood Collective's brand-new twenty-thousand-square-foot Scottsdale flagship five blocks north of Ray Mendoza's roastery. "
        "While Evan Prieto stays cleanly on the public sidewalk taking timestamped photos of posted county building permit M-C-twenty-seven-eight-eight-one-four in the window glass, Interim CEO Brent Gallagher and Greg Halvorsen step out from staging brushed-cedar wristband trays to block the entry walkway. "
        "Without stepping onto private stone or breathing a syllable of Kyle's name, I hold out a single printed copy of freshly stamped Arizona Attorney General Consumer Protection inquiry A-Z-C-P-twenty-seven-zero-four-one-nine filed by Ray Mendoza and Marcus strictly on public state registries and speak flatly: "
        "\"Save the trespass speech, Greg, I am standing squarely on public Scottsdale sidewalk two hundred yards from Ray's coffee roaster. "
        "Read the Arizona Attorney General Consumer Protection receipt stamped at eleven-forty this morning, Brent: docket A-Z-C-P-twenty-seven-zero-four-one-nine. "
        "Under Arizona Revised Statutes Section Forty-Four-Seventeen-Ninety-Seven, neither your north Scottsdale lounge nor this shiny corner suite ever posted the mandatory one-hundred-thousand-dollar state consumer surety bond required for prepaid biometric memberships over a thousand dollars, and your Clause Nine-B brochure violates Arizona's statutory three-day cancellation law outright. "
        "Tell me straight before your commercial landlord reads that docket number: are you still cutting your matte-black ribbon at nine a.m. tomorrow without a legal Arizona bond?\""
    )
    s174 = "\n".join([
        "EXT. MERIDIAN SCOTTSDALE FLAGSHIP PATIO - NOON",
        "",
        "Desert glare flashes off fresh glass and black banners. EVAN PRIETO films public permit glass from the curb as GREG HALVORSEN and BRENT GALLAGHER confront Roman.",
        "",
        "ROMAN",
        "Save the trespass speech, Greg, I am standing squarely on public Scottsdale sidewalk two hundred yards from Ray's coffee roaster. Read the Arizona Attorney General Consumer Protection receipt stamped at eleven-forty this morning, Brent: docket A-Z-C-P-twenty-seven-zero-four-one-nine. Under Arizona Revised Statutes Section Forty-Four-Seventeen-Ninety-Seven, neither your north Scottsdale lounge nor this shiny corner suite ever posted the mandatory one-hundred-thousand-dollar state consumer surety bond required for prepaid biometric memberships over a thousand dollars, and your Clause Nine-B brochure violates Arizona's statutory three-day cancellation law outright. Tell me straight before your commercial landlord reads that docket number: are you still cutting your matte-black ribbon at nine a.m. tomorrow without a legal Arizona bond? "
        + sc("W", "object", "obj_az_ag_complaint_0419", 75, {"spatial_location": "scottsdale_sidewalk_and_az_ag_portal", "functional_or_digital_state": "az_ag_consumer_protection_docket_az_cp_27_0419_filed_on_ars_44_1797_missing_surety_bond_and_mc_27_8814"}, "Ray and Marcus file AZ AG docket AZ-CP-27-0419 targeting Meridian's unbonded Scottsdale flagship without breaching Kyle's NDA"),
        "",
        "GREG HALVORSEN steps six inches from Roman's chest, red in the noon sun.",
        "",
        "GREG HALVORSEN",
        "You think a hundred-thousand-dollar surety bond slows down a six-million-dollar Menlo Park credit facility, Halek?! I will wire a cash bond to Phoenix at eight a.m. tomorrow morning before your coffee roaster even heats his drum, and we will still crush your pathetic twelve-chair strip-mall hobby before Easter! "
        + sc("M", "person_or_agent", "npc_greg_halvorsen", 75, {"location": "scottsdale_meridian_new_flagship", "emotional": "blistering_unmasked_spite -> reckless_unfiltered_rage", "knowledge_gained": "inadvertently_blurted_6m_menlo_park_credit_facility_on_public_sidewalk_with_evan_filming"}, "Halvorsen loses temper and blurts the $6M Menlo Park credit facility aloud within earshot of Evan's public storefront video"),
        "",
        "Gallagher catches Halvorsen's sleeve cleanly, stepping in front with a cold grin.",
        "",
        "BRENT GALLAGHER",
        "Easy, Greg, stop feeding his little sidewalk camera. Nice catch on the state bond paperwork, Roman, truly; our Scottsdale counsel will post the hundred-grand bond online Monday at eight-oh-five a.m. sharp and adjust our brochure template by noon. Meanwhile, check your own lawyer's inbox before you drive back to Ray's alley. "
        + sc("M", "person_or_agent", "npc_brent_gallagher", 25, {"location": "scottsdale_meridian_new_flagship", "emotional": "brittle_cornered_bluster -> icy_operational_poise"}, "Gallagher checks Halvorsen's outburst and counters coldly with Monday and Tuesday legal strikes"),
        "",
        "BRENT GALLAGHER",
        "Our Wilmington firm just locked tomorrow's eight-thirty a.m. Eastern stay hearing before New York Supreme Court Justice Deborah Lin to freeze Celia Vargas's Schedule D subpoena past Brooklyn's five p.m. permit vote. Even better, Nikhil Rao just served his Tuesday ten a.m. Pacific federal deposition exhibit list attaching David Lindholm's sworn affidavit AND your full February eighteenth through twenty-fifth phone log! Hope your twelve chairs enjoy Monday morning, Roman, because by Tuesday noon your Manhattan firewall and your California whistleblower both go up in smoke!",
        "",
        "Evan lowers his phone from the glass permit, nodding toward Roman's sedan.",
        "",
        "EVAN PRIETO",
        "Got both permit M-C-twenty-seven-eight-eight-one-four AND Greg Halvorsen bragging on public sidewalk audio about a six-million-dollar Menlo Park credit facility, Roman. Let's get back to Ray's shop and call Miriam Cho.",
    ])
    b174 = {
        "turn_metadata": {
            "beat_id": 174,
            "scene_title": "Two Hundred Yards from Twelve Chairs",
            "location_id": "scottsdale_meridian_new_flagship",
            "in_world_timestamp": "2027-02-28T19:30:00Z",
            "in_world_day_label": "Sunday, Feb 28, 2027 - 12:30 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 20 minutes",
            "calendar_check": "Advances monotonically +3h20m from Beat 173 (2027-02-28T16:10Z -> 19:30Z = Sun Feb 28, 12:30 PM MST / 2:30 PM EST).",
            "why_cut_here": "Cuts cleanly after Halvorsen's explosive public slip confirming the $6M Menlo Park credit facility on Evan's sidewalk audio while Gallagher confirms Rao's Tuesday exhibit list just dropped.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to jam Meridian's Monday Scottsdale opening via A.R.S. 44-1797; Gallagher wants to cure the bond Monday at 8:05 AM while crushing Roman via Justice Lin's stay and Rao's Tuesday exhibit list.",
                    "what_if_they_fail": "Meridian cures the bond Monday morning, stays Schedule D in New York, clears Brooklyn at 5 PM, and blindsides Roman Tuesday under federal oath.",
                    "why_now": "Twenty hours before Monday 8:30 AM EST court and 45 hours before Tuesday 10 AM PST federal oath.",
                },
                "value_charge_flip": "scottsdale_clash: statutory_jab_cured_by_cash -> halvorse_slips_6m_admission_on_tape",
                "active_opposition_and_clock": "Monday 8:05 AM Scottsdale bond wire + Monday 8:30 AM Justice Lin NY stay hearing + Tuesday 10 AM PST Rao federal deposition exhibit list.",
                "someone_behaves_badly": "Greg Halvorsen loses all executive restraint, stepping six inches from Roman's chest in broad daylight to snarl about crushing twelve folding chairs with a $6M Menlo Park credit facility.",
            },
            "core_problem": "IS: Rich syndicates can wire a $100,000 surety bond in five minutes, yet their own arrogance and coordinated legal blitz leave exposed admissions and technical concealment trails. SHOULD: Linking Arizona AG docket AZ-CP-27-0419 to NY AG NY-CF-27-0884 and exposing Rao's exhibit list turns Monday morning into an all-fronts reckoning.",
            "pressure_and_dilemma": "Race back to Ray's roastery for the 4:45 PM multi-coast war-room bridge with Miriam Cho, Dennis, and Maya to inspect Nikhil Rao's Tuesday exhibit list and SignalLoom's Feb 24 firmware patch.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Gallagher gloats that Rao attached Roman's Feb 18-25 call log directly to Tuesday's federal exhibit list.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Rao attaches David Lindholm's sworn affidavit alongside Roman's call log ahead of Alder's Monday $15M suit.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "AZ-CP-27-0419 forces Meridian to scramble for an emergency $100k surety bond and rewrite Scottsdale contracts Monday morning.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Gallagher admits Meridian must rewrite Clause 9-B's brochure template in Arizona to comply with A.R.S. 44-1797.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Halvorsen blurts the $6M Menlo Park credit facility aloud on public sidewalk audio while Gallagher warns Tuesday destroys both walls.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Rao formally serves his Tuesday 10:00 AM PST exhibit list targeting Roman's Feb 18-25 phone log.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "Halvorsen accidentally confirms the $6M Menlo Park credit facility on Evan's sidewalk recording hours before Monday's stay hearing.",
                },
            ],
            "who_knows_what": {
                "npc_greg_halvorsen": {
                    "knows": ["AZ AG docket AZ-CP-27-0419 hit his Scottsdale flagship", "He just shouted about a $6M Menlo Park credit facility in front of Evan's camera"],
                    "falsely_believes": ["Wiring $100,000 Monday morning and offering Jonah a midnight buyout tonight eliminates every threat cleanly"],
                    "hides": ["Furious recognition that Gallagher had to physically grab his sleeve to stop him from saying more"],
                    "must_not_know": ["That Dennis and Maya just caught SignalLoom stripping MRD-RET in a Feb 24 firmware patch"],
                    "nested_tom": ["Halvorsen realizes he cannot let Jonah testify at 8:30 AM Monday and decides to deploy a massive midnight buyout offer."],
                },
                "npc_brent_gallagher": {
                    "knows": ["Meridian must wire $100k bond Monday at 8:05 AM and patch Arizona cancellation notices", "Rao served Tuesday's federal exhibit list"],
                    "falsely_believes": ["Roman's Feb 18-25 phone log hides a breach that will destroy Hannah and Priya Tuesday"],
                    "hides": ["Sharp annoyance at Halvorsen's temper almost blowing their corporate wall on camera"],
                    "must_not_know": ["That every single call Roman and Hannah made was logged cleanly with Arthur Glick"],
                    "nested_tom": ["Gallagher believes he is 48 hours from permanently owning twelve cities as Meridian's CEO."],
                },
            },
            "cause_and_effect": "Beat 173 Valeria's A.R.S. 44-1797 bond catch -> Because Roman serves public AZ-CP-27-0419 outside Meridian's new Scottsdale glass doors, Halvorsen loses his temper and blurts the $6M Menlo Park credit facility onto Evan's public audio while Gallagher confirms Rao's Tuesday exhibit list just dropped -> Launches Roman into the 4:45 PM multi-coast war-room bridge at Ray's roastery.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_brent_gallagher",
                    "obvious_cliche_reaction": "Panic and announce the Scottsdale flagship is cancelled forever.",
                    "original_chosen_reaction": "Physically check his enraged billionaire backer, calmly admit he'll wire the $100k surety bond at 8:05 AM sharp, and pivot cleanly to tomorrow's NY stay hearing and Tuesday's federal exhibit list.",
                    "new_light_reframe": "Shows why Gallagher earned Interim CEO, far cooler under fire than Halvorsen's Scottsdale ego.",
                    "voice_fingerprint_check": "Smooth, cold operator poise ('post the hundred-grand bond online Monday at eight-oh-five', 'adjust our brochure template by noon').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Halvorsen lose his head over twelve chairs while Gallagher stayed icy confirms who the real chess player inside Meridian is now.",
                    "whole_life_pressure": "4:45 PM multi-coast prep call with Miriam, Dennis, and Maya; $2,219 liquid checking until midnight's Stripe unlock.",
                    "sensory_perceptions": {
                        "sight": "Greg Halvorsen's flushed face six inches away framed against sleek matte-black banners.",
                        "hearing": "Gallagher's smooth warning over dry Scottsdale traffic.",
                        "touch_and_kinesthetics": "Midday Arizona sun warm across his shoulders.",
                        "smell": "Fresh cedar paint and hot asphalt.",
                        "taste": "Dry desert noon air.",
                    },
                    "triggered_memories": ["Beat 95 facing Rafael Solis across travertine in Scottsdale, recognizing the exact moment pride makes capital slip."],
                    "emotions": {
                        "surface_emotion": "cool_unblinking_command",
                        "hidden_underlying_emotion": "sharp_urgency_to_check_rao_exhibit_list_and_san_jose_firmware_diff",
                    },
                    "needs": ["Send Evan's public sidewalk clip to Miriam and Celia Vargas and review Rao's Tuesday exhibit list at 4:45 PM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s174},
        "player_handoff": {
            "active_dilemma": "Halvorsen blurted the $6M Menlo Park credit facility on public sidewalk audio while Gallagher confirmed Monday's 8:30 AM NY stay hearing and Nikhil Rao's Tuesday federal exhibit list attaching Roman's call logs.",
            "prompt": "Return to Ray Mendoza's Scottsdale roastery at 4:45 PM for the final multi-coast prep bridge with Miriam Cho, Dennis, and Maya before Monday March 1 arrives.",
        },
    }
    beats.append((p174, b174))

    # =========================================================================
    # BEAT 175: The Eve of March First
    # (Sun Feb 28, 2027, 4:45 PM MST / 6:45 PM EST / 23:45 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p175 = (
        "Four hours and fifteen minutes later at Sunday, February 28 at 4:45 PM MST (6:45 PM EST, 3:45 PM PST), low orange desert sunset slants across twelve neatly folded steel chairs inside Ray Mendoza's quiet Scottsdale roastery as I open my laptop onto a split-screen war-room bridge linking Miriam Cho at her Chambers Street desk with Dennis and Maya in San Jose. "
        "My checking account still reads two thousand two hundred nineteen dollars right beside a fresh automated Stripe notice confirming my earned three thousand three hundred dollars in December and January tuition finally clears at twelve-oh-one a.m. Monday, keeping twelve honest chairs solvent with zero corporate favors. "
        "Uploading Evan Prieto's public Scottsdale sidewalk video and Arizona docket A-Z-C-P-twenty-seven-zero-four-one-nine straight into Miriam's portal, I tap Nikhil Rao's Tuesday federal exhibit list and cut straight to the final sixteen hours before March first: "
        "\"Evan's public sidewalk audio just caught Greg Halvorsen bragging straight out loud about a six-million-dollar Menlo Park credit facility five blocks from this room, Miriam, and Ray's Arizona AG docket A-Z-C-P-twenty-seven-zero-four-one-nine is already live. "
        "Give me the unvarnished map of Nikhil Rao's Tuesday ten a.m. Pacific exhibit list and tomorrow's eight-thirty a.m. Eastern hearing before Justice Deborah Lin, and Maya, Dennis, tell me straight what your weekend checksum diff uncovered inside SignalLoom's February twenty-fourth Presence Band firmware patch.\""
    )
    s175 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - SUNSET",
        "",
        "Orange dusk warms twelve stacked chairs. On Roman's split laptop screen: MIRIAM CHO reviews Rao's federal exhibit binder beside DENNIS and MAYA in San Jose.",
        "",
        "ROMAN",
        "Evan's public sidewalk audio just caught Greg Halvorsen bragging straight out loud about a six-million-dollar Menlo Park credit facility five blocks from this room, Miriam, and Ray's Arizona AG docket A-Z-C-P-twenty-seven-zero-four-one-nine is already live. Give me the unvarnished map of Nikhil Rao's Tuesday ten a.m. Pacific exhibit list and tomorrow's eight-thirty a.m. Eastern hearing before Justice Deborah Lin, and Maya, Dennis, tell me straight what your weekend checksum diff uncovered inside SignalLoom's February twenty-fourth Presence Band firmware patch. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "emotional": "cool_unblinking_command -> razor_pre_climax_focus", "knowledge_gained": "stripe_3300_earned_tuition_confirmed_unlocking_1201am_monday_march_1"}, "Roman prepares final multi-coast strategy on the eve of March 1 as Stripe confirms 12:01 AM release of earned tuition"),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Forwarding Halvorsen's sidewalk admission and Arizona docket A-Z-C-P-twenty-seven-zero-four-one-nine straight to Celia Vargas tonight, Roman! Hear Rao's Tuesday federal exhibit list bluntly: Exhibit One is Saturday's Morningside Heights coffee-shop photo, Exhibit Two is David Lindholm's sworn declaration alleging Priya conspired with you to leak Retention Horizon Four, and Exhibit Three demands line-by-line authentication of every call and text on your February eighteenth through twenty-fifth phone log! Your calls with Hannah are spotless under Arthur Glick's log, yet one loose syllable under federal oath Tuesday hands Rao a contempt hook AND ammunition for Alder's fifteen-million-dollar Manhattan suit! "
        + sc("W", "object", "obj_rao_deposition_exhibits", 75, {"spatial_location": "northern_district_california_ecf_and_roman_laptop", "functional_or_digital_state": "rao_tue_mar_2_exhibits_pair_morningside_photo_lindholm_affidavit_and_feb_18_25_call_log"}, "Nikhil Rao serves formal Tuesday March 2 deposition exhibits targeting Roman's call log and Priya's immunity"),
        "",
        "Maya holds up two side-by-side hexadecimal firmware printouts squarely to her San Jose webcam, her face alight with cold engineering steel.",
        "",
        "MAYA (ON SCREEN)",
        "Forget David Lindholm's polite sworn affidavit for ten seconds, Miriam, because Dennis and I just caught Alder's hardware pipeline lying red-handed! We pulled the public binary diff between SignalLoom's November FCC-certified firmware and their silent over-the-air patch version two-point-four-point-one pushed to Presence Bands on February twenty-fourth at eleven-fifty-two p.m. Pacific, exactly ten hours AFTER our Menlo Park call humiliated Nikhil Rao with F-C-C-I-D-S-L-M-four-zero-nine! "
        + sc("W", "object", "obj_signalloom_firmware_diff", 100, {"spatial_location": "san_jose_public_mirror_and_miriam_inbox", "functional_or_digital_state": "feb_24_firmware_patch_v2_4_1_silently_stripped_mrd_ret_ascii_header_10h_after_fcc_filing_proving_active_post_litigation_concealment"}, "Maya and Dennis expose SignalLoom's Feb 24 firmware patch v2.4.1 silently stripping the MRD-RET header post-litigation"),
        "",
        "DENNIS (ON SCREEN)",
        "They silently stripped the unencrypted M-R-D-R-E-T cohort-handoff header out of live wristbands and obfuscated the outbound Retention Horizon tag AFTER litigation started! Remember Season Two when Rafael Solis wiped Strip gateway blades at two-fourteen a.m. and thought nobody saved the hash? We mirrored the signed firmware binaries publicly on two independent timestamps! Put that binary diff beside Schedule D tomorrow, Miriam, and watch David Lindholm explain active post-litigation concealment to a federal judge Tuesday morning!",
        "",
        "MIRIAM CHO (ON SCREEN)",
        "That is gold on public record, Maya, Dennis. Get four hours of real sleep tonight, Roman, because at eight-thirty a.m. Eastern tomorrow Justice Deborah Lin decides whether Schedule D hits sunlight ahead of Brooklyn's five p.m. vote, and right now every single clock in Season Three runs out in thirty-six hours.",
    ])
    b175 = {
        "turn_metadata": {
            "beat_id": 175,
            "scene_title": "The Eve of March First",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-02-28T23:45:00Z",
            "in_world_day_label": "Sunday, Feb 28, 2027 - 4:45 PM MST / 6:45 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h15m from Beat 174 (2027-02-28T19:30Z -> 23:45Z = Sun Feb 28, 4:45 PM MST / 6:45 PM EST).",
            "why_cut_here": "Cuts cleanly after Maya and Dennis expose SignalLoom's Feb 24 firmware wipe (`v2.4.1`) proving active post-litigation concealment, echoing Season 2's 2:14 AM Strip server wipe, right ahead of midnight before March 1.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rao wants to trap Roman on his Feb 18-25 phone log Tuesday; Miriam needs Justice Lin to unseal Schedule D Monday at 8:30 AM EST; Maya and Dennis expose active Feb 24 firmware concealment.",
                    "what_if_they_fail": "If Schedule D stays hidden Monday and Rao breaks Roman Tuesday, Priya eats a $2.4M judgment and Alder crushes Pacific Monthly with a $15M libel suit.",
                    "why_now": "Sixteen hours until Monday's 8:30 AM NY Supreme Court stay hearing and 41 hours until Tuesday's federal oath.",
                },
                "value_charge_flip": "technical_proof: fcc_defense -> active_post_litigation_concealment_caught",
                "active_opposition_and_clock": "Monday 8:30 AM Justice Lin stay hearing + Monday 5:00 PM Williamsburg permit vote + Tuesday 10:00 AM PST federal oath & Priya injunction.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Corporate actors who claim clean legal compliance cannot resist quietly scrubbing technical evidence once exposed, repeating Rafael Solis's Season 2 mistake in Silicon Valley firmware. SHOULD: Immutable public mirrors turn concealment into the exact proof regulators need.",
            "pressure_and_dilemma": "Head home to the Phoenix kitchen table for the final quiet hour before March 1 strikes, waiting on midnight's Stripe unlock, Hannah's off-docket check-in, and whatever Halvorsen throws into the dark before 8:30 AM Eastern.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Rao's Exhibit Three targets Roman's Feb 18-25 call logs; Arthur Glick's written logs keep both adults spotless.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Maya and Dennis's public Feb 24 firmware diff proves SignalLoom scrubbed MRD-RET post-litigation.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Stripe's midnight release restores routine $3,300 earned tuition solvency for Roman's twelve Scottsdale chairs.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Presence Band firmware patch v2.4.1 proves direct tampering with Meridian's biometric hardware pipeline.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "David Lindholm's sworn declaration collides head-on with SignalLoom's Feb 24 firmware scrub.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Rao serves his formal three-exhibit packet targeting Roman's Tuesday 10:00 AM PST remote oath.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "Halvorsen's sidewalk $6M admission and AZ-CP-27-0419 reach Celia Vargas tonight ahead of Justice Lin's 8:30 AM Monday hearing.",
                },
            ],
            "who_knows_what": {
                "npc_maya": {
                    "knows": ["SignalLoom pushed firmware v2.4.1 at 11:52 PM PST Feb 24 silently stripping MRD-RET", "Signed binaries are mirrored publicly on two timestamps"],
                    "falsely_believes": ["Exposing v2.4.1 guarantees Judge Takahashi sanctions Nikhil Rao Tuesday"],
                    "hides": ["Fierce quiet satisfaction watching Dennis stand shoulder-to-shoulder with Roman as a full equal"],
                    "must_not_know": ["That Greg Halvorsen is preparing a midnight $1.8M buyout offer to make Jonah Beckwith recant before 8:30 AM"],
                    "nested_tom": ["Maya knows Miriam Cho will drop that firmware diff cleanly without risking San Jose's lab."],
                },
                "npc_miriam_cho": {
                    "knows": ["Halvorsen blurted the $6M credit facility on sidewalk audio", "SignalLoom scrubbed MRD-RET in v2.4.1 ten hours after FCC-ID-SLM-409", "Rao served Exhibits 1-3 for Tuesday"],
                    "falsely_believes": ["Jonah Beckwith is safely committed to tomorrow's 8:30 AM NY Supreme hearing"],
                    "hides": ["Steel focus balancing Priya's frosted-glass defense against Monday morning's courtroom fight"],
                    "must_not_know": ["Yet that Howard Park is about to call her at 11:15 PM EST warning of Halvorsen's $1.8M midnight buyout offer"],
                    "nested_tom": ["Miriam knows Roman's Stripe unlock tonight takes the wolf off his rent door right before Tuesday's oath."],
                },
            },
            "cause_and_effect": "Beat 174 Halvorsen's sidewalk slip & Rao's exhibits -> Because Miriam maps Rao's Tuesday call-log trap while Maya and Dennis expose SignalLoom's post-litigation Feb 24 firmware scrub (`v2.4.1`) -> Sets up Beat 176's late-night Phoenix kitchen-table reckoning as midnight before March 1 detonates three irreversible Act III cliffhangers.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Boast that they just won the entire war with one tech trick.",
                    "original_chosen_reaction": "Draw a sharp Season 2 parallel to Rafael Solis's 2:14 AM Strip server wipe, mirror the binaries on two independent public timestamps, and hand the legal scalpel cleanly to Miriam Cho.",
                    "new_light_reframe": "Pays off Dennis's complete Season 1->2->3 maturation from terrified Vegas mark to seasoned forensic peer.",
                    "voice_fingerprint_check": "Sharp, grounded Sunnyvale engineer precision ('obfuscated the outbound Retention Horizon tag', 'mirrored the signed firmware binaries publicly').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Dennis recall Solis's 2:14 AM Strip wipe without a trace of fear shows him what real, unscalable growth looks like.",
                    "whole_life_pressure": "$2,219 checking until 12:01 AM tonight when $3,300 earned tuition unlocks; 16 hours to Justice Lin's Monday hearing.",
                    "sensory_perceptions": {
                        "sight": "Orange desert sunset reddening twelve neatly folded chairs beside Maya's hex diff printout on screen.",
                        "hearing": "Dennis's calm San Jose certainty and Miriam's clipped sign-off.",
                        "touch_and_kinesthetics": "Warm laptop rim beneath cool dry palms.",
                        "smell": "Roasted coffee dust and warm desert dusk.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 112 Maya catching Rafael Solis's 2:14 AM Strip gateway wipe via Miami executive VPN hashes."],
                    "emotions": {
                        "surface_emotion": "razor_pre_climax_focus",
                        "hidden_underlying_emotion": "quiet_resolve_facing_thirty_six_irreversible_hours",
                    },
                    "needs": ["Go home to his Phoenix kitchen table, take Hannah's off-docket check-in, and brace for March 1"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s175},
        "player_handoff": {
            "active_dilemma": "Maya and Dennis caught SignalLoom stripping MRD-RET in a Feb 24 firmware patch while Rao locked his Tuesday federal exhibits and Justice Deborah Lin convenes at 8:30 AM Monday.",
            "prompt": "Sit down at your Phoenix kitchen table Sunday night forty-five minutes before March 1 strikes for your off-docket call with Hannah as the Season 3 Act III cliffhanger detonates.",
        },
    }
    beats.append((p175, b175))

    # =========================================================================
    # BEAT 176: Season 3 Act III Cliffhanger: Midnight Before the March Clocks
    # (Sun Feb 28, 2027, 9:15 PM MST / 11:15 PM EST / Mon Mar 1 04:15 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p176 = (
        "Four hours and thirty minutes later at Sunday, February 28 at 9:15 PM MST (11:15 PM EST in Brooklyn, Monday March 1 at 04:15 UTC), low lamp light pools across my plain Phoenix kitchen table where my paper wall calendar sits circled in black ink on March first and March second beside my twenty-two-hundred-nineteen-dollar bank statement waiting on midnight's Stripe release and my tabbed Tuesday federal deposition binder. "
        "My ringless left hand rests flat on the wood as Hannah calls briefly from Crown Heights strictly off-docket, zero case details, zero newsroom scoops, just two stubborn adults checking in forty-five minutes before March first locks in across both coasts. "
        "Before the final midnight alerts hit my phone, I speak quietly across two thousand four hundred miles without a trace of theater: "
        "\"Plain kitchen table in Phoenix, Hannah, calendar circled in ink for March first and second, zero work talk crossing the wire, and my Stripe tuition finally unlocks in three hours so Ray's twelve chairs stay paid clean. "
        "Tomorrow morning Alder files their fifteen-million-dollar complaint against West Twenty-Third Street, five o'clock hits Williamsburg Civic Hall, and Tuesday morning puts me under federal oath. "
        "Tell me plainly across twenty-four hundred miles how Brooklyn feels at eleven-fifteen at night before the March clocks start ringing.\""
    )
    s176 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - NIGHT",
        "",
        "Low amber lamplight crosses Roman's circled paper calendar, federal deposition binder, and ringless left hand. HANNAH (V.O.) speaks calm over Brooklyn wind.",
        "",
        "ROMAN",
        "Plain kitchen table in Phoenix, Hannah, calendar circled in ink for March first and second, zero work talk crossing the wire, and my Stripe tuition finally unlocks in three hours so Ray's twelve chairs stay paid clean. Tomorrow morning Alder files their fifteen-million-dollar complaint against West Twenty-Third Street, five o'clock hits Williamsburg Civic Hall, and Tuesday morning puts me under federal oath. Tell me plainly across twenty-four hundred miles how Brooklyn feels at eleven-fifteen at night before the March clocks start ringing. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "roman_phoenix_apartment_kitchen", "emotional": "razor_pre_climax_focus -> stark_act_three_crucible"}, "Roman faces the midnight eve of March 1 and March 2 from his plain Phoenix kitchen table"),
        "",
        "HANNAH (V.O.)",
        "Cold radiator clicking, notebooks zipped cleanly inside my canvas satchel, and zero regret anywhere in this apartment, Halek. Samira and I already bought two cheap umbrella coffees for five o'clock outside Williamsburg Civic Hall, Arthur Glick's Monday response brief is sitting printed on Claire's chair, and neither of us is blinking at fifteen million dollars of Silicon Valley bluster. Keep your ringless hand flat on that wood, fly without instruments through Tuesday morning, and do not pick up a single Vegas costume when those clocks hit nine. Good night, Roman. "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"location": "crown_heights_brooklyn_apartment", "emotional": "unguarded_warm_parity -> steel_pre_climax_steadiness"}, "Hannah holds steady off-docket parity on the eve of Alder's Monday $15M filing and Williamsburg's 5 PM vote"),
        "",
        "The line clicks gently dark. Ten seconds later, three rapid urgent alerts light Roman's phone face-up across the kitchen wood.",
        "",
        "MIRIAM CHO (TEXT)",
        "EMERGENCY: Howard Park just called me at 11:14 PM EST. Greg Halvorsen just sent Jonah Beckwith a midnight $1,800,000 personal equity buyout and full defamation release expiring at 7:45 AM EST if Jonah recants his NY AG proffer before Justice Deborah Lin convenes at 8:30 AM! "
        + sc("W", "object", "obj_halvorsen_midnight_buyout", 100, {"spatial_location": "howard_park_inbox_and_manhattan_hotel", "functional_or_digital_state": "1_8m_midnight_equity_buyout_offered_to_jonah_beckwith_expiring_745am_est_to_recant_proffer_ahead_of_830am_justice_lin_hearing"}, "Halvorsen drops a midnight $1.8M buyout offer expiring 7:45 AM EST to make Jonah Beckwith recant before Justice Deborah Lin's 8:30 AM hearing"),
        "",
        "CELIA VARGAS (TEXT)",
        "Arizona AG Consumer Protection just linked AZ-CP-27-0419 (surety bond + Halvorsen sidewalk clip) formally to NY-CF-27-0884. If Jonah holds at 8:30 AM, Justice Lin unseals Schedule D before Brooklyn's 5:00 PM permit vote. If Jonah takes $1.8M at 7:45 AM, Halvorsen stays our subpoena and closes the $6M vertical merger Tuesday noon! "
        + sc("N", "rule_or_effect", "trg_s3_convertible_note_shadow_merger", 100, {"activation_status": "firing", "intensity_level": "season_3_act_iii_cliffhanger_1_8m_midnight_jonah_buyout_745am_cutoff_before_830am_justice_lin_hearing"}, "Season 3 Act III Cliffhanger: Halvorsen's $1.8M midnight buyout forces an irreversible 7:45 AM EST / 8:30 AM EST / 5:00 PM EST / Tuesday 10:00 AM PST Season 3 Finale gauntlet", trigger_id="trg_s3_convertible_note_shadow_merger", targets=["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"]),
        "",
        "DENNIS (TEXT)",
        "Federal ECF just locked Priya's $2.4M Northern California injunction AND your 90-minute sworn deposition for Tuesday March 2 at 10:00 AM PST! SignalLoom's Feb 24 firmware wipe diff v2.4.1 is live on public mirror. Four clocks, thirty-six hours, Roman. Season Three finishes Tuesday.",
        "",
        "Roman's ringless left hand rests unmoving beside the glowing glass as midnight nears.",
        "",
        "CUT TO BLACK.",
    ])
    b176 = {
        "turn_metadata": {
            "beat_id": 176,
            "scene_title": "Season 3 Act III Cliffhanger: Midnight Before the March Clocks",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-01T04:15:00Z",
            "in_world_day_label": "Sunday, Feb 28, 2027 - 9:15 PM MST / 11:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 30 minutes",
            "calendar_check": "Advances monotonically +4h30m from Beat 175 (2027-02-28T23:45Z -> 2027-03-01T04:15Z = Sun Feb 28, 9:15 PM MST / 11:15 PM EST).",
            "why_cut_here": "Delivers the irreversible Season 3 Act III Cliffhanger locking every March 1 and March 2 clock directly onto the Season 3 Finale launchpad (Chunk 14, Beats 177-192).",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Halvorsen offers Jonah $1.8M expiring 7:45 AM EST to recant before Justice Deborah Lin's 8:30 AM Schedule D hearing; Alder files its $15M NY defamation suit Monday morning; Gallagher opens Scottsdale and fights Williamsburg at 5 PM; Rao puts Roman under federal oath beside Priya's $2.4M injunction Tuesday at 10 AM PST.",
                    "what_if_they_fail": "Jonah pockets $1.8M, Justice Lin stays Schedule D, the $6M vertical merger closes Tuesday noon, Priya loses DTSA immunity, and Pacific Monthly fights $15M libel naked.",
                    "why_now": "Nine and a half hours until Jonah's 7:45 AM EST buyout cutoff and thirty-six hours until the entire Season 3 board locks permanently.",
                },
                "value_charge_flip": "season_3_act_iii_curtain: quiet_eve_solvency -> four_clock_irreversible_finale_gauntlet",
                "active_opposition_and_clock": "7:45 AM EST Jonah $1.8M recantation cutoff + 8:30 AM EST Justice Lin hearing + 9:00 AM EST Alder $15M suit + 5:00 PM EST Brooklyn permit vote + Tuesday 10:00 AM PST San Jose federal oath & Priya injunction.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Halvorsen's last-minute $1.8M buyout puts Jonah Beckwith's wounded pride to its ultimate test right as Arizona, New York, Manhattan, and San Jose converge inside thirty-six hours. SHOULD: Unscalable craft, spotless ethics walls, and public proof must carry every adult witness cleanly across the March clocks.",
            "pressure_and_dilemma": "Entering Chunk 14 (Season 3 Finale, Beats 177-192): Reach Jonah Beckwith before 7:45 AM EST without violating any ethics line, survive Justice Deborah Lin's 8:30 AM Schedule D hearing, hold Scottsdale and Williamsburg on March 1, and walk into Tuesday March 2's sworn federal deposition carrying SignalLoom's Feb 24 firmware diff to save Priya Subramanian and bury the $6M shadow merger.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah and Roman hold spotless off-docket parity forty-five minutes before March 1 strikes both coasts.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Alder files its $15M NY defamation complaint Monday 9 AM while SignalLoom's Feb 24 firmware wipe diff v2.4.1 sits live on public mirror.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "AZ-CP-27-0419 formally links to NY-CF-27-0884 right ahead of Monday's Scottsdale opening and 5:00 PM Williamsburg vote.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Trevor stands ready with two fellow Brooklyn members at 5:00 PM while Kyle's $10,000 Scottsdale NDA remains 100% honored.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Every Season 3 wall (Chambers Street frosted glass and West 23rd Street split byline) stands intact entering the 36-hour Finale.",
                },
                {
                    "trigger_id": "trg_s3_california_subpoena_attrition",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"],
                    "interaction_or_collision": "Federal ECF locks Roman's 90-minute sworn deposition beside Priya's $2.4M injunction for Tuesday March 2 at 10:00 AM PST.",
                },
                {
                    "trigger_id": "trg_s3_convertible_note_shadow_merger",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"],
                    "interaction_or_collision": "Peak Act III Cliffhanger: Halvorsen's $1.8M midnight buyout expires 7:45 AM EST forty-five minutes before Justice Deborah Lin rules on Schedule D.",
                },
            ],
            "who_knows_what": {
                "npc_jonah_beckwith": {
                    "knows": ["Halvorsen offered him $1.8M personal equity buyout + full defamation release expiring 7:45 AM EST Monday to recant his NY AG proffer", "Justice Deborah Lin convenes at 8:30 AM EST"],
                    "falsely_believes": ["Taking $1.8M quietly might actually give him back a clean Chicago exit without federal fallout"],
                    "hides": ["Razor-edge temptation staring at $1.8M cash after losing everything at midnight three days ago"],
                    "must_not_know": ["That SignalLoom's Feb 24 firmware wipe diff v2.4.1 is already mirrored publicly and AZ AG linked Halvorsen's sidewalk admission to Celia Vargas"],
                    "nested_tom": ["Jonah wonders whether Roman will even try calling him before 7:45 AM or leave him to make his own adult bed."],
                },
                "npc_celia_vargas": {
                    "knows": ["AZ AG formally linked AZ-CP-27-0419 and Halvorsen's sidewalk $6M clip to NY-CF-27-0884", "Justice Deborah Lin convenes at 8:30 AM EST"],
                    "falsely_believes": ["Jonah Beckwith will still appear solidly behind his signed proffer at 8:30 AM unless Halvorsen gets to him overnight"],
                    "hides": ["Fierce determination to bring Schedule D into daylight before Williamsburg Civic Hall convenes at 5:00 PM"],
                    "must_not_know": ["What Hannah and Samira plan to publish Monday afternoon after Alder's $15M complaint lands"],
                    "nested_tom": ["Vargas knows the next thirty-six hours will decide whether a hidden $6M vertical loneliness funnel sets an interstate precedent."],
                },
            },
            "cause_and_effect": "Beat 175 SignalLoom firmware diff v2.4.1 & Rao's Tuesday exhibits -> Because Halvorsen realizes Monday's 8:30 AM hearing could unseal Schedule D, he deploys a $1.8M midnight buyout expiring 7:45 AM EST to make Jonah Beckwith recant right as AZ AG links to NY AG and San Jose locks Tuesday's 10:00 AM PST federal showdown -> Locks an irreversible Season 3 Finale launchpad for Chunk 14 (Beats 177-192).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Break the firewall at 11:15 PM to trade secret last-minute strategy tips with Roman.",
                    "original_chosen_reaction": "Stay 100% spotless off-docket, joke wryly about buying cheap umbrella coffees with Samira Patel, and echo Beat 1's 'fly without instruments' across two thousand four hundred miles.",
                    "new_light_reframe": "Anchors the Season 3 Finale emotionally straight back to Beat 1's opening wager without naming any theme aloud.",
                    "voice_fingerprint_check": "Crisp, warm Brooklyn journalist steadiness ('two cheap umbrella coffees', 'fly without instruments through Tuesday morning').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Echoing Beat 126's plain Phoenix kitchen table with his ringless left hand calm beside four converging clocks shows total earned steadiness entering the Finale.",
                    "whole_life_pressure": "$2,219 liquid checking unlocking $3,300 earned Stripe tuition in 2 hours 45 minutes; 7:45 AM EST / 5:45 AM MST Jonah buyout cutoff.",
                    "sensory_perceptions": {
                        "sight": "Three glowing texts stacked beside his circled March 1-2 paper calendar and deposition binder.",
                        "hearing": "Quiet Phoenix night hum settling after Hannah's gentle click.",
                        "touch_and_kinesthetics": "Cool smooth kitchen table wood under his ringless left palm.",
                        "smell": "Faint roasted coffee and cool desert air.",
                        "taste": "Plain evening air.",
                    },
                    "triggered_memories": ["Beat 1 Tarek betting Roman he couldn't fly without instruments; Beat 126 circling February and March in black ink on this exact table."],
                    "emotions": {
                        "surface_emotion": "stark_act_three_crucible",
                        "hidden_underlying_emotion": "calm_irreversible_readiness_for_season_3_finale",
                    },
                    "needs": ["End of Season 3 Act III (Chunk 13) - ready for Season 3 Finale (Chunk 14, Beats 177-192)"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s176},
        "player_handoff": {
            "active_dilemma": "SEASON 3 ACT III CLIFFHANGER (Beat 176): Forty-five minutes before March 1, Greg Halvorsen just dropped a $1,800,000 midnight buyout expiring 7:45 AM EST (5:45 AM MST) to make Jonah Beckwith recant his NY AG proffer before Justice Deborah Lin's 8:30 AM Schedule D hearing; AZ AG formally linked AZ-CP-27-0419 (surety bond + Halvorsen's $6M sidewalk admission) to NY-CF-27-0884 ahead of Monday's 5:00 PM Williamsburg vote and Alder's 9:00 AM $15M NY defamation suit; and Federal ECF locked Priya Subramanian's $2.4M injunction & Roman's 90-minute sworn deposition for Tuesday March 2 at 10:00 AM PST alongside SignalLoom's Feb 24 firmware wipe diff v2.4.1.",
            "prompt": "Season 3 Finale Launchpad (Chunk 14 - Beats 177-192): Navigate Jonah Beckwith's 7:45 AM EST $1.8M temptation, Justice Deborah Lin's 8:30 AM Schedule D ruling, Alder's $15M Manhattan defamation strike, Williamsburg's 5:00 PM permit vote, Scottsdale's flagship clash, and Tuesday March 2's 10:00 AM PST federal courtroom reckoning to close Season 3 cleanly.",
        },
    }
    beats.append((p176, b176))

    return beats


CHUNK_13_ARC_SUMMARY = {
    "chunk_index": 13,
    "beat_range": "161-176",
    "timespan": "2027-02-25T13:55:00Z -> 2027-03-01T04:15:00Z",
    "summary": (
        "Paying $361 to delay his Phoenix flight to Saturday ($2,219 liquid checking until Stripe's March 1 unlock), Roman confronted Nikhil Rao's California witness subpoena (`trg_s3_california_subpoena_attrition`) and Jonah Beckwith's unsigned $6M Alder Growth Ventures note as NY AG Senior Investigator Celia Vargas demanded independent financial proof before subpoenaing Wilmington (`trg_s3_convertible_note_shadow_merger`). "
        "Holding Pacific Monthly's split-byline firewall spotless through Samira Patel's sharp skepticism, Roman relied on Maya and Dennis uncovering public Delaware UCC-1 #2026-8419204 (Sequoia Creek Credit SPV LLC at Alder's Menlo Park suite 410-B) paired with Evan Prieto's Maricopa permit MC-27-8814. "
        "When Halvorsen's press release ratified Brent Gallagher permanently (retiring `trg_s3_investor_revolt_buyout_trap`) and scapegoated Jonah, Jonah signed a sworn NY AG proffer naming Schedule D's 22% churn quotas, unlocking Celia Vargas's Executive Law 63 subpoena, countered instantly by Wilmington's NY Supreme stay hearing (Justice Deborah Lin, Monday 8:30 AM) and Magistrate Judge Carol Takahashi's split order compelling Roman's Tuesday March 2 sworn remote deposition alongside Priya Subramanian's 18 U.S.C. 1833(b) defense. "
        "After one Arthur-logged Greenpoint night, Samira Patel independently verified Sequoia Creek so Claire refused Alder's 48-hour retraction ultimatum (provoking a $15M Monday libel threat); flying home, Roman protected Kyle's $10,000 NDA, used Valeria's public A.R.S. 44-1797 surety-bond catch (`AZ-CP-27-0419`) to goad Halvorsen into blurting the $6M credit facility on Evan's sidewalk tape, and received Maya's Feb 24 SignalLoom firmware-wipe diff (`v2.4.1`) right as Halvorsen offered Jonah a midnight $1.8M buyout expiring 7:45 AM EST ahead of the 36-hour Season 3 Finale."
    ),
}


def build_chunk_13_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct rich Season 3 Act III & Cross-Season (Beat 1->176) multi-hop, trigger-collision, and continuity QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_3_act_3_shadow_merger_authentication_chain",
            "target_entity": "trg_s3_convertible_note_shadow_merger",
            "evidence_beats": [60, 138, 160, 161, 162, 164, 165, 166, 174, 176],
            "question": "Trace how Roman, Miriam Cho, Maya, Dennis, Evan Prieto, and Jonah Beckwith independently corroborated Alder Growth Ventures LLC's undisclosed $6,000,000 convertible note across Delaware, Arizona, and New York without breaching Pacific Monthly's firewall, and what midnight counter-move Greg Halvorsen launched in Beat 176.",
            "ground_truth": {
                "unsigned_hearsay_wall_beats_160_162": "Jonah's blue-tabbed $6M term sheet was unsigned because Halvorsen locked Wilmington's data room at 12:04 AM (Beat 161); NY AG Senior Investigator Celia Vargas flatly refused to issue a Section 63 subpoena without independent public financial corroboration by Friday noon (Beat 162).",
                "two_state_public_corroboration_beats_164_165": "Maya and Dennis located public Delaware UCC-1 #2026-8419204 (filed Nov 18, 2026) pledging Meridian's biometric database to Sequoia Creek Credit SPV LLC at Alder Social Systems' Menlo Park treasury suite 410-B (Beat 164); Evan Prieto photographed public Maricopa permit MC-27-8814 listing the exact same Sequoia Creek SPV as mezzanine guarantor five blocks from Ray's roastery (Beat 165).",
                "proffer_and_subpoena_beat_166": "After Halvorsen's morning charter ratified Brent Gallagher (retiring `trg_s3_investor_revolt_buyout_trap`) and publicly branded Jonah a rogue clinician, Jonah overrode Howard Park and signed a sworn NY AG proffer naming countersigned Schedule D (22% Hearth-to-Meridian churn quotas), unlocking Celia Vargas's Executive Law 63 subpoena.",
                "halvorsen_slip_and_midnight_buyout_beats_174_176": "Confronted with AZ AG docket AZ-CP-27-0419 outside Meridian's new Scottsdale storefront, Halvorsen blurted the $6M Menlo Park credit facility on Evan's sidewalk audio (Beat 174) and then offered Jonah a midnight $1,800,000 equity buyout expiring 7:45 AM EST to recant before Justice Deborah Lin's 8:30 AM stay hearing (Beat 176).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "season_3_act_3_california_subpoena_and_firmware_spoliation",
            "target_entity": "trg_s3_california_subpoena_attrition",
            "evidence_beats": [112, 149, 157, 160, 161, 164, 167, 168, 175, 176],
            "question": "Explain how `trg_s3_california_subpoena_attrition` evolved from Nikhil Rao's personal service at Chambers Street to Magistrate Judge Carol Takahashi's split order, how it connects to Priya Subramanian's federal DTSA defense, and what Season 2 parallel Dennis and Maya uncovered on February 28.",
            "ground_truth": {
                "rule_45_split_order_beats_161_164_167": "After Roman rejected Rao's poisoned courtesy stipulation (Beat 164), Magistrate Judge Carol Takahashi enforced Rule 45's 100-mile cap sparing Roman California airfare yet ordered a 90-minute sworn remote federal deposition Tuesday March 2 at 10:00 AM PST plus a preservation hold on Roman's Feb 18-25 call metadata (Beat 167).",
                "priya_dtsa_immunity_beat_168": "Public PACER revealed Priya Subramanian invoked federal Defend Trade Secrets Act whistleblower immunity (`18 U.S.C. 1833(b)`), meaning Rao aims Tuesday to twist Saturday's 4m40s Broadway coffee stop into a non-counsel leak while Schedule D remains stayed.",
                "season_2_parallel_firmware_wipe_beat_175": "Echoing Rafael Solis's Season 2 Beat 112 2:14 AM Strip server wipe, Maya and Dennis proved SignalLoom silently pushed Presence Band firmware patch `v2.4.1` at 11:52 PM PST Feb 24 (10 hours after FCC-ID-SLM-409 humiliated Rao) stripping the `MRD-RET` ASCII header post-litigation, mirrored publicly on two timestamps.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "split_byline_firewall_and_48h_retraction_showdown",
            "target_entity": "npc_samira_patel",
            "evidence_beats": [47, 109, 155, 160, 163, 169, 170, 176],
            "question": "Trace how Pacific Monthly's split-byline firewall survived Alder Social Systems' 48-hour retraction ultimatum from Beat 163 to Beat 170, verifying zero firewall leakage from Roman and naming the exact cost of Claire Bennett's refusal.",
            "ground_truth": {
                "firewall_discipline_beat_163": "Despite already knowing Jonah Beckwith's $6M note and facing sharp territorial hostility from co-byline reporter Samira Patel (Season 1 Beat 47 callback), Roman spoke strictly on public facts about his California subpoena and leaked zero syllables across mahogany.",
                "independent_verification_beat_170": "After one strictly Arthur-logged off-docket Greenpoint night (Beat 169 -> Beat 170 aftermath), Samira Patel independently verified Delaware UCC-1 #2026-8419204 (Sequoia Creek Credit SPV LLC at Alder's Menlo Park Suite 410-B) and public NY AG docket NY-CF-27-0884 by 2:00 AM.",
                "costly_stand_beats_170_176": "Claire Bennett formally rejected Alder's retraction demand at 9:58 AM EST Saturday and published a verified Saturday Morning Addendum, provoking Alder's CEO to announce a $15,000,000 New York Supreme Court defamation complaint filing Monday morning at 9:00 AM.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "scottsdale_surety_bond_and_kyle_nda_invariant",
            "target_entity": "npc_valeria",
            "evidence_beats": [10, 60, 93, 128, 154, 165, 172, 173, 174],
            "question": "How did Roman honor Kyle's $10,000 Scottsdale NDA while still striking Meridian's new flagship five blocks from Ray Mendoza's roastery, and which Season 1 and Season 2 allies enabled the Arizona counter-strike?",
            "ground_truth": {
                "kyle_invariant_preserved_beats_165_172": "Roman shut down Marcus's overheated pressure in Beat 172 so Kyle kept his signed $10,000 NDA 100% unbroken after closing his Mesa Credit Union truck loan Friday, preserving Kyle's dignity and permanent Tuesday folding chair.",
                "valeria_and_evan_public_law_beats_165_173_174": "Season 2 HVAC estimator Evan Prieto pulled public Maricopa building permit MC-27-8814 tying Sequoia Creek Credit SPV LLC to the flagship (Beat 165), while Season 1/2 ally Valeria strictly off-shift handed Roman public Arizona Secretary of State proof that Meridian Scottsdale LLC lacked the mandatory $100,000 consumer surety bond under `A.R.S. 44-1797` (Beat 173), enabling Ray and Marcus to file AZ AG docket `AZ-CP-27-0419` (Beat 174) which formally linked to NY AG `NY-CF-27-0884` (Beat 176).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 4:04d}",
            "category": "season_3_act_3_cash_ledger_and_trigger_transitions",
            "target_entity": "pc_roman",
            "evidence_beats": [160, 161, 162, 166, 171, 175, 176],
            "question": "Audit Roman's exact liquid checking ledger across Season 3 Act III (Beats 161-176) and list every trigger planted, retired, and remaining active entering the Season 3 Finale (Chunk 14).",
            "ground_truth": {
                "cash_ledger": "Entered Beat 161 at $2,580 liquid checking; paid $145 LGA->PHX flight change fee plus $216 for two extra $108 Greenpoint hotel nights ($361 total), dropping checking strictly to $2,219 across Beats 161-176 while Stripe confirmed $3,300 in earned December/January workshop tuition unlocks at 12:01 AM Monday March 1 (zero corporate windfalls).",
                "trigger_registry": "Planted `trg_s3_california_subpoena_attrition` (Beat 161) and `trg_s3_convertible_note_shadow_merger` (Beat 162); explicitly retired `trg_s3_investor_revolt_buyout_trap` (Beat 166) once Halvorsen formally ratified Brent Gallagher and scapegoated Jonah; entering Chunk 14 with exactly 7 active triggers (`trg_s2_bicoastal_firewall_pact`, `trg_s3_dating_app_algorithm_probe`, `trg_s3_loneliness_franchise_audit`, `trg_s3_biometric_cancellation_trap`, `trg_s3_retention_board_overlap`, `trg_s3_california_subpoena_attrition`, `trg_s3_convertible_note_shadow_merger`).",
            },
        },
    ]


SEASON_3_ACT_3_HANDOFF_PREAMBLE = """# Season 3 Act III Complete - Chunk 14 Handoff (Season 3 Finale: Beats 177-192)

> **Season 3 Act III Complete (`Beats 161-176`, Cumulative `176` Beats, `2027-02-25T13:55:00Z` -> `2027-03-01T04:15:00Z`)**
> *The Velvet Routine - Season 3 Act III: The Six-Million-Dollar Convertible Note & The March Clocks* (`Chunk 13`, Beats `161-176`) paid off every Beat 160 Midpoint Reversal cliffhanger across Manhattan, Brooklyn, Scottsdale, and San Jose with zero cartoonishness and locked an irreversible **Season 3 Act III Cliffhanger** (`Beat 176: "Season 3 Act III Cliffhanger: Midnight Before the March Clocks"`) forty-five minutes before **Monday, March 1, 2027** strikes in Arizona (`2027-03-01T04:15:00Z` = Sun Feb 28, 9:15 PM MST / 11:15 PM EST). Roman sits at his plain Phoenix kitchen table at **`$2,219` liquid checking** (after spending `$361` delaying his flight east; `$3,300` earned December/January Stripe tuition officially unlocking at `12:01 AM` Monday March 1). **2 new intricate conditional triggers** (`trg_s3_california_subpoena_attrition`, `trg_s3_convertible_note_shadow_merger`) were planted, **`trg_s3_investor_revolt_buyout_trap`** was cleanly retired in Beat 166, and **7 active triggers** collide into the 36-hour **Season 3 Finale (`Chunk 14`, Beats `177-192`)**.

## Season 3 Act III Settled Continuity State (Beats 161-176)
1. **The `$6M` Shadow Merger Corroborated & Jonah's `$1.8M` Midnight Temptation (Beats 161-162, 164-166, 174, 176):** After Halvorsen locked Wilmington's data room at 12:04 AM leaving Jonah Beckwith and counsel **Howard Park (49)** holding only an unsigned blue-tabbed draft, NY AG Senior Investigator **Celia Vargas (38)** refused to issue a Section 63 subpoena without independent public financial corroboration by Friday noon (`trg_s3_convertible_note_shadow_merger`). **Maya** and **Dennis** uncovered public Delaware **`UCC-1 #2026-8419204`** (Nov 18, 2026) pledging Meridian's biometric member database to **`Sequoia Creek Credit SPV LLC`** at Alder Social Systems' Menlo Park treasury annex (`Suite 410-B`), while Season 2 HVAC estimator **Evan Prieto** captured public Maricopa building permit **`MC-27-8814`** listing the exact same SPV as mezzanine buildout guarantor five blocks from Ray's roastery. When Halvorsen's Friday 8:00 AM charter permanently ratified **Brent Gallagher** as Interim CEO (retiring `trg_s3_investor_revolt_buyout_trap`) and branded Jonah a "rogue clinician," Jonah overrode Howard Park and signed a **sworn NY AG proffer** authenticating countersigned **Schedule D ("Retention Conversion Covenant" -- 22% Hearth-to-Meridian churn conversion quotas signed by David Lindholm and Halvorsen)**. Celia Vargas issued an emergency Executive Law 63 subpoena -- countered immediately by Wilmington's **Monday 8:30 AM EST NY Supreme Court stay hearing before Justice Deborah Lin**, and topped at 11:14 PM EST Sunday when Halvorsen sent Jonah a **midnight `$1,800,000` equity buyout + defamation release expiring at `7:45 AM EST` (`5:45 AM MST`)** if Jonah recants his proffer!
2. **Pacific Monthly's Split-Byline Stand & Alder's `$15M` Libel Strike (Beats 163, 169-170):** Under Ruth Alvarez's split-byline wall, **Samira Patel (34)** initially clashed sharply with Roman over his California subpoena hitting her masthead -- yet Roman kept Jonah's `$6M` note 100% sealed. Following one deeply earned Arthur-logged off-docket Greenpoint night (`Beat 169 -> Beat 170 aftermath`), Samira independently verified Delaware `UCC-1 #2026-8419204` and `NY-CF-27-0884` by 2:00 AM Saturday, allowing **Claire Bennett** to formally refuse Alder's 48-hour retraction demand at 9:58 AM EST and publish a verified **Saturday Morning Addendum** -- provoking Alder's CEO to announce a **`$15,000,000` New York Supreme Court defamation complaint** filing Monday at 9:00 AM EST while **Hannah Cole** and Samira prepare to cover Williamsburg's 5:00 PM permit vote behind the press rope.
3. **Judge Takahashi's Split Order, Priya's DTSA Shield & SignalLoom's Feb 24 Firmware Wipe (Beats 164, 167-168, 175-176):** After Roman rejected **Nikhil Rao's** poisoned courtesy stipulation (`trg_s3_california_subpoena_attrition`), San Jose **Magistrate Judge Carol Takahashi** enforced Rule 45's 100-mile cap (sparing Roman airfare) yet compelled Roman's **90-minute sworn remote federal deposition Tuesday March 2 at 10:00 AM PST** alongside a preservation hold on his **Feb 18-25 call metadata** and **Priya Subramanian's `$2.4M` preliminary-injunction hearing** (where public PACER shows Priya invoked **`18 U.S.C. 1833(b)` federal DTSA whistleblower immunity**). Echoing Season 2's 2:14 AM Strip server wipe, Maya and Dennis caught SignalLoom pushing silent **Presence Band firmware patch `v2.4.1`** at 11:52 PM PST Feb 24 (10 hours after `FCC-ID-SLM-409` humiliated Rao) stripping the `MRD-RET` ASCII header post-litigation, mirrored publicly on two independent timestamps!
4. **Scottsdale Surety Bond, Kyle's Dignity & Four-Front Finale Gauntlet (Beats 171-174, 176):** Flying home after **Trevor O'Malley** took full ownership of Brooklyn's Monday 5:00 PM hearing with two fellow former Meridian members, Roman shut down Marcus's frustration to keep **Kyle's `$10,000` NDA** 100% unbroken after Kyle's truck loan closed Friday. Strictly off-shift, **Valeria** delivered public Arizona Secretary of State proof that Meridian Scottsdale LLC never posted the mandatory `$100,000` consumer surety bond under **`A.R.S. 44-1797`**. Serving Ray and Marcus's freshly filed AZ AG docket **`AZ-CP-27-0419`** outside Gallagher's glass doors goaded Halvorsen into blurting the `$6M` Menlo Park credit facility on Evan's public sidewalk audio -- and Sunday night Arizona AG formally linked `AZ-CP-27-0419` directly to NY AG `NY-CF-27-0884` ahead of the **36-hour Season 3 Finale (`7:45 AM EST` Jonah buyout -> `8:30 AM EST` Justice Lin hearing -> `9:00 AM EST` Alder `$15M` suit -> `5:00 PM EST` Williamsburg vote -> `Tue 10:00 AM PST` San Jose federal oath & Priya injunction)**.
5. **Active Conditional Triggers Entering Season 3 Finale (`7` Active, `0` Suppressed, `21` Retired):**
   - `trg_s2_bicoastal_firewall_pact` (`active`)
   - `trg_s3_dating_app_algorithm_probe` (`active`)
   - `trg_s3_loneliness_franchise_audit` (`active`)
   - `trg_s3_biometric_cancellation_trap` (`active`)
   - `trg_s3_retention_board_overlap` (`active`)
   - `trg_s3_california_subpoena_attrition` (`active` - planted Beat 161)
   - `trg_s3_convertible_note_shadow_merger` (`active` - planted Beat 162)
   - *(Retired in Chunk 13: `trg_s3_investor_revolt_buyout_trap` explicitly expired in Beat 166.)*

---

"""


def main() -> None:
    # Load reproducibly from Chunk 12 Season 3 Act II checkpoint (beat_count == 160).
    # Auto-rebuild via build_chunk_12.py if beat_count != 160 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 160:
            import build_chunk_12

            build_chunk_12.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_12

        build_chunk_12.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 160, f"Expected Chunk 12 checkpoint beat_count == 160, got {engine.beat_count}"

    beats = build_chunk_13_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 13 (Beats 161-176), got {len(beats)}"

    chunk13_visible_words = 0
    chunk13_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=161):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics["clean_words"]
        clean_script, _, _ = extract_inline_state_changes(beat_json["screenplay_beat"]["script"])
        strict_dial = true_dialogue_ratio(clean_script)
        print(
            f"Beat {offset:03d} ({beat_json['turn_metadata']['scene_title']}): "
            f"ok={v.ok} errors={len(v.errors)} warnings={len(v.warnings)} "
            f"words={clean_words} val_dial={v.metrics['dialogue_ratio']:.3f} true_dial={strict_dial:.3f} "
            f"sc={v.metrics['inline_state_changes']} em={v.metrics['em_dashes']}"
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
        assert strict_dial >= 0.80, (
            f"Beat {offset} true dialogue ratio {strict_dial:.3f} below required 0.80"
        )
        assert "\u2014" not in player_input and "\u2014" not in clean_script, (
            f"Beat {offset} contains forbidden em-dash"
        )
        assert not re.search(r"\bPERMA\b", clean_script, re.IGNORECASE), (
            f"Beat {offset} names PERMA aloud"
        )

        rec = engine.apply_beat(player_input, beat_json)
        chunk13_visible_words += rec["visible_words"]
        chunk13_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 176, f"Expected 176 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 176, f"Expected 176 beat_log entries, got {len(engine.beat_log)}"

    # Append ~140-word Season 3 Act III chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_13_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 176 beats, zero em-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("\u2014") == 0, (
        "FULL_SCREENPLAY.fountain still contains em-dashes"
    )

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07-13 multi-hop QA)
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    import build_chunk_06
    import build_chunk_07
    import build_chunk_08
    import build_chunk_09
    import build_chunk_10
    import build_chunk_11
    import build_chunk_12

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    s1_qa = build_chunk_06.build_season_1_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s1_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s2_c7_qa = build_chunk_07.build_chunk_07_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s2_c7_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s2_c8_qa = build_chunk_08.build_chunk_08_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s2_c8_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s2_c9_qa = build_chunk_09.build_chunk_09_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s2_c9_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s2_c10_qa = build_chunk_10.build_chunk_10_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s2_c10_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s3_c11_qa = build_chunk_11.build_chunk_11_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s3_c11_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s3_c12_qa = build_chunk_12.build_chunk_12_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s3_c12_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s3_c13_qa = build_chunk_13_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s3_c13_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    total_qa = (
        qa_info["total_qa_items"]
        + len(s1_qa)
        + len(s2_c7_qa)
        + len(s2_c8_qa)
        + len(s2_c9_qa)
        + len(s2_c10_qa)
        + len(s3_c11_qa)
        + len(s3_c12_qa)
        + len(s3_c13_qa)
    )

    # Generate chunk_14_handoff.md (Season 3 Finale Launchpad: Beats 177-192)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=14,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_14_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_3_ACT_3_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    suppressed_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status == "suppressed"
    ]
    expired_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status == "expired"
    ]

    summary = {
        "status": "CHUNK_13_SEASON_3_ACT_3_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk13_beats_added": 16,
        "chunk13_visible_words": chunk13_visible_words,
        "chunk13_words_with_notes": chunk13_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_season_3_triggers": active_triggers,
        "suppressed_triggers": suppressed_triggers,
        "expired_triggers_count": len(expired_triggers),
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "screenplay_export": sp_info,
        "screenplay_em_dashes": fountain_path.read_text(encoding="utf-8").count("\u2014"),
        "benchmark_qa_total": total_qa,
        "benchmark_qa_auto": qa_info["total_qa_items"],
        "benchmark_qa_season1_multihop": len(s1_qa),
        "benchmark_qa_chunk7_multihop": len(s2_c7_qa),
        "benchmark_qa_chunk8_multihop": len(s2_c8_qa),
        "benchmark_qa_chunk9_multihop": len(s2_c9_qa),
        "benchmark_qa_chunk10_multihop": len(s2_c10_qa),
        "benchmark_qa_chunk11_multihop": len(s3_c11_qa),
        "benchmark_qa_chunk12_multihop": len(s3_c12_qa),
        "benchmark_qa_chunk13_multihop": len(s3_c13_qa),
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 13 (SEASON 3 ACT III) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
