#!/usr/bin/env python3
"""Build & Validate Chunk 14 - Season 3 Finale: 'Thirty-Six Hours Across Three Courts' (Beats 177-192) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 13 Season 3 Act III checkpoint (beat_count == 176)
- Auto-rebuilds via build_chunk_13.py if beat_count != 176 for 100% deterministic reproducibility
- Advances 16 sequential Season 3 Finale beats (Beats 177-192, Mon Mar 1 - Thu Mar 4, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Honors EVERY permanent Season 1-2-3 scar with zero windfall resets:
  - Stripe releases Roman's earned $3,300 Dec/Jan tuition cleanly at 12:01 AM Mon Mar 1 ($2,219 -> $5,519 -> $3,939 after March roastery rent and filing costs)
  - Kyle keeps his $10,000 Scottsdale NDA 100% unbroken until Arizona AG statutory action under A.R.S. 44-1797 voids illegal consumer gags
  - Dr. Jonah Beckwith forfeits his $1.8M buyout and vested equity, accepts real Illinois clinical probation
  - Priya Subramanian wins 18 U.S.C. 1833(b) federal DTSA immunity yet absorbs realistic Silicon Valley termination
  - Maya's $15,000 Q1 loss, Ray Mendoza's $4,200 January loss, and Camila Duarte's 24-month decree remain permanent
- Explicitly retires all 6 Season 3 triggers (`trg_s3_biometric_cancellation_trap`, `trg_s3_convertible_note_shadow_merger`,
  `trg_s3_loneliness_franchise_audit`, `trg_s3_california_subpoena_attrition`, `trg_s3_dating_app_algorithm_probe`,
  `trg_s3_retention_board_overlap`), sustains `trg_s2_bicoastal_firewall_pact` with honest distance parity, and plants
  2 grounded Season 4 triggers (`trg_s4_federal_behavioral_rulemaking`, `trg_s4_documentary_spotlight_temptation`)
- Includes 1 deeply earned consensual adult sensual sequence (Beat 190 -> Beat 191 morning aftermath)
  balancing 50% non-graphic soft-erotic literary prose with 50% crisp HBO fade-to-black
- Closes Season 3 on an understated HBO Curtain Image (Beat 192) echoing Beats 1, 64, and 128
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


def _build_beats_177_180() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 177: Thirty Minutes Before Seven-Forty-Five
    # (Mon Mar 1, 2027, 5:15 AM MST / 7:15 AM EST / 12:15 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p177 = (
        "Eight hours later at Monday, March 1, 2027 at 5:15 AM MST (7:15 AM EST, 12:15 UTC), pre-dawn desert blue sits outside my Phoenix kitchen window while my bank portal shows Stripe's earned three thousand three hundred dollars in December and January workshop tuition finally cleared at midnight, bringing my liquid checking honestly to five thousand five hundred nineteen dollars with zero favors owed. "
        "On my laptop screen, Miriam Cho connects sharp from Chambers Street beside a pale, sleepless Dr. Jonah Beckwith and his personal counsel Howard Park sitting inside Park's Midtown office thirty minutes before Greg Halvorsen's midnight one-point-eight-million-dollar equity buyout and recantation offer expires at seven-forty-five Eastern. "
        "Refusing to preach morality at a man staring down financial ruin, I lay plain public legal math onto the table and leave Jonah to own his own adult choice: "
        "\"Skip the saint routine, Jonah, because nobody on this screen forgot you built Clause Nine-B's clinical gloss and collected a hundred twenty grand a year from Alder. "
        "Look strictly at the math before you click sign on Greg Halvorsen's one-point-eight-million-dollar wire at seven-forty-five: yesterday afternoon Greg blurted his six-million-dollar Menlo Park credit facility on public Scottsdale sidewalk audio, Arizona's Attorney General formally linked docket A-Z-C-P-twenty-seven-zero-four-one-nine to Celia Vargas last night, and two San Jose engineers just mirrored SignalLoom's post-litigation firmware wipe on public servers. "
        "If you sign a paid recantation forty-five minutes before Justice Deborah Lin convenes, you are not buying a quiet exit back to Chicago; you are handing New York prosecutors a textbook witness-tampering indictment while Greg still leaves you holding the bag. "
        "Tell Mr. Park and Miriam straight whether you are cashing Halvorsen's check or walking into Part Forty-Two at eight-thirty.\""
    )
    s177 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - PRE-DAWN",
        "",
        "Pale desert blue fills the window beside Roman's banking screen ($5,519 cleared). On laptop split-screen: MIRIAM CHO, HOWARD PARK, and sleepless DR. JONAH BECKWITH.",
        "",
        "ROMAN",
        "Skip the saint routine, Jonah, because nobody on this screen forgot you built Clause Nine-B's clinical gloss and collected a hundred twenty grand a year from Alder. Look strictly at the math before you click sign on Greg Halvorsen's one-point-eight-million-dollar wire at seven-forty-five: yesterday afternoon Greg blurted his six-million-dollar Menlo Park credit facility on public Scottsdale sidewalk audio, Arizona's Attorney General formally linked docket A-Z-C-P-twenty-seven-zero-four-one-nine to Celia Vargas last night, and two San Jose engineers just mirrored SignalLoom's post-litigation firmware wipe on public servers. If you sign a paid recantation forty-five minutes before Justice Deborah Lin convenes, you are not buying a quiet exit back to Chicago; you are handing New York prosecutors a textbook witness-tampering indictment while Greg still leaves you holding the bag. Tell Mr. Park and Miriam straight whether you are cashing Halvorsen's check or walking into Part Forty-Two at eight-thirty. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"emotional": "stark_act_three_crucible -> cool_predawn_precision", "knowledge_gained": "stripe_3300_earned_tuition_cleared_checking_at_5519"}, "Stripe clears $3,300 earned tuition raising Roman's checking to $5,519 as he lays unvarnished legal math before Jonah"),
        "",
        "HOWARD PARK (ON SCREEN)",
        "Wait a minute, Ms. Cho! Is Arizona's Attorney General actually linked onto Celia Vargas's docket this morning, and did Greg Halvorsen really name a six-million-dollar Menlo Park credit facility on public tape? Because if Halvorsen emailed my client one point eight million dollars at eleven-fourteen last night to alter sworn testimony already corroborated in two states, my malpractice insurer won't let me stay in the same room if Jonah signs that release! "
        + sc("M", "person_or_agent", "npc_howard_park", 50, {"emotional": "guarded_protective_skepticism -> cold_ethical_alarm", "knowledge_gained": "halvorsen_blurted_6m_facility_and_az_ag_linked_to_ny_ag"}, "Howard Park realizes Halvorsen's midnight buyout creates acute witness-tampering exposure"),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Celia Vargas stamped the Arizona linkage at midnight, Howard, and I already placed your midnight notification on a privileged witness log. Jonah, hear this without sugarcoating: if you refuse that wire and walk into Justice Lin's courtroom at eight-thirty, your vested Meridian shares are zero, Illinois's clinical ethics board will still review your Clause Nine-B signature, and nobody is handing you a medal. You only keep your freedom and whatever honest name you rebuild from scratch.",
        "",
        "Jonah closes the unread DocuSign tab on his laptop with one flat click.",
        "",
        "JONAH BECKWITH (ON SCREEN)",
        "Seven-twenty-two Eastern. Tell Halvorsen's Wilmington lawyer to choke on his one point eight million, Howard, and print his midnight buyout email straight onto our court exhibit stack for Celia Vargas. I sold myself to Scottsdale capital five years ago because I hated billing insurance forty hours a week, and I deserve every line of Illinois probation coming at me. I am not trading prison bars for Greg Halvorsen's cash. Get my coat; we walk into Part Forty-Two at eight-thirty sharp. "
        + sc("M", "person_or_agent", "npc_jonah_beckwith", 75, {"emotional": "razor_edge_temptation -> grim_accountable_resolve", "cognitive_beliefs": "accepts_total_equity_loss_and_illinois_clinical_scrutiny_over_perjury"}, "Jonah rejects Halvorsen's $1.8M midnight buyout and submits the offer email to NY AG"),
    ])
    b177 = {
        "turn_metadata": {
            "beat_id": 177,
            "scene_title": "Thirty Minutes Before Seven-Forty-Five",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-01T12:15:00Z",
            "in_world_day_label": "Monday, Mar 01, 2027 - 5:15 AM MST / 7:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "8 hours",
            "calendar_check": "Advances monotonically +8h from Beat 176 (2027-03-01T04:15Z -> 12:15Z = Mon Mar 1, 5:15 AM MST / 7:15 AM EST); Stripe unlocked cleanly at 12:01 AM MST.",
            "why_cut_here": "Cuts right as Jonah closes the $1.8M DocuSign tab and commits to walking into Justice Deborah Lin's courtroom at 8:30 AM EST with Halvorsen's midnight email as an exhibit.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Jonah to face unvarnished legal reality without preaching; Jonah wants to salvage his freedom without pretending innocence; Howard Park wants to keep his client and license out of a witness-tampering felony.",
                    "what_if_they_fail": "Jonah takes $1.8M at 7:45 AM, recants his sworn proffer, and Wilmington stays Celia Vargas's Schedule D subpoena past Brooklyn's 5:00 PM permit vote.",
                    "why_now": "Thirty minutes remain on Halvorsen's 7:45 AM EST buyout cutoff before Justice Lin convenes at 8:30 AM EST.",
                },
                "value_charge_flip": "jonah_testimony: wavering_temptation -> irreversible_courtroom_commitment",
                "active_opposition_and_clock": "Greg Halvorsen's $1.8M midnight buyout expiring 7:45 AM EST; Justice Lin's 8:30 AM EST stay hearing.",
                "someone_behaves_badly": "Roman refuses to offer Jonah moral absolution, reminding him bluntly of his $120k Alder seat and Clause 9-B authorship while he stares at ruin.",
            },
            "core_problem": "IS: Halvorsen weaponized $1.8M cash at midnight to buy Jonah's silence forty-five minutes before NY Supreme Court convenes. SHOULD: Plain reality and corroborated evidence must defeat hush money without turning a culpable co-founder into a cardboard saint.",
            "pressure_and_dilemma": "Jonah faces losing $1.8M cash plus permanent clinical probation if he testifies, versus taking $1.8M and walking straight into a New York perjury and witness-tampering trap.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero overlap with West 23rd Street; Jonah's decision stays strictly inside legal channels."},
                {"trigger_id": "trg_s3_dating_app_algorithm_probe", "status": "active_latent", "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"], "interaction_or_collision": "Alder's 9:00 AM $15M NY defamation filing looms 105 minutes away regardless of Jonah."},
                {"trigger_id": "trg_s3_loneliness_franchise_audit", "status": "active_latent", "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"], "interaction_or_collision": "Stripe's $3,300 earned tuition clears cleanly at midnight, keeping Roman's twelve-chair studio solvent ($5,519 checking)."},
                {"trigger_id": "trg_s3_biometric_cancellation_trap", "status": "firing", "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"], "interaction_or_collision": "Jonah explicitly owns his culpability in building Clause 9-B while refusing to cover up Schedule D."},
                {"trigger_id": "trg_s3_retention_board_overlap", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"], "interaction_or_collision": "Miriam preserves total separation from Priya's frosted-glass file during the call."},
                {"trigger_id": "trg_s3_california_subpoena_attrition", "status": "active_latent", "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Unsealing Schedule D at 8:30 AM directly arms Priya's Tuesday 10:00 AM PST defense."},
                {"trigger_id": "trg_s3_convertible_note_shadow_merger", "status": "firing", "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"], "interaction_or_collision": "Halvorsen's $1.8M buyout backfires into a witness-tampering exhibit heading straight into Justice Lin's 8:30 AM courtroom."},
            ],
            "who_knows_what": {
                "npc_jonah_beckwith": {
                    "knows": ["Halvorsen blurted the $6M facility on Scottsdale audio", "AZ AG linked AZ-CP-27-0419 to Celia Vargas", "SignalLoom's v2.4.1 wipe is mirrored publicly", "His vested equity is zero and Illinois clinical review is inevitable"],
                    "falsely_believes": ["Walking into Part 42 might spare him all public professional shame"],
                    "hides": ["Bitter exhaustion realizing he traded five years of real practice for Halvorsen's vanity"],
                    "must_not_know": ["Priya Subramanian's confidential federal strategy inside Miriam's frosted room"],
                    "nested_tom": ["Jonah respects that Roman refused to flatter him into testifying and simply gave him cold adult math."],
                },
                "npc_howard_park": {
                    "knows": ["Halvorsen's 11:14 PM $1.8M buyout email crosses straight into NY witness-tampering exposure"],
                    "falsely_believes": ["Celia Vargas will grant Jonah spotless blanket immunity without Illinois board notice"],
                    "hides": ["Sharp relief that his client closed the DocuSign tab before 7:45 AM"],
                    "must_not_know": ["About Roman's personal relationship with Hannah Cole"],
                    "nested_tom": ["Park now views Miriam Cho as the only reason his client avoided a felony indictment."],
                },
            },
            "cause_and_effect": "Halvorsen's Beat 176 midnight $1.8M buyout -> Because Roman confronts Jonah with corroborated AZ/NY/SignalLoom facts instead of lecturing, Jonah rejects the wire and turns Halvorsen's email into an NY Supreme exhibit -> Wilmington walks blind into Justice Deborah Lin's 8:30 AM courtroom.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_jonah_beckwith",
                    "obvious_cliche_reaction": "Breaks down sobbing and begs Roman's forgiveness while declaring himself a reborn hero.",
                    "original_chosen_reaction": "Closes the DocuSign tab flatly, admits he chased Scottsdale money because he hated insurance billing, accepts Illinois probation, and weaponizes Halvorsen's midnight email.",
                    "new_light_reframe": "Preserves real adult culpability while letting free will defeat $1.8M cash.",
                    "voice_fingerprint_check": "Dry, self-aware clinician stripped of polish ('hated billing insurance forty hours a week', 'choke on his one point eight million').",
                },
                {
                    "character_id": "npc_howard_park",
                    "obvious_cliche_reaction": "Sudden heroic conversion cheering for justice.",
                    "original_chosen_reaction": "Pivots strictly on malpractice insurance and witness-tampering felony exposure.",
                    "new_light_reframe": "Keeps corporate counsel 100% realistic and self-interested.",
                    "voice_fingerprint_check": "Crisp Midtown partner pragmatism ('my malpractice insurer won't let me stay in the same room').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Stripe's $3,300 earned release removes panic without dulling his razor pre-dawn focus.",
                    "whole_life_pressure": "$5,519 liquid checking finally covers March rent cleanly; Scottsdale flagship opens in 3 hours 45 minutes.",
                    "sensory_perceptions": {
                        "sight": "Pre-dawn indigo sky outside kitchen glass beside his $5,519 checking ledger and laptop faces.",
                        "hearing": "Crisp speaker audio from Manhattan over quiet Phoenix refrigerator hum.",
                        "touch_and_kinesthetics": "Cool oak table edge beneath his ringless left hand.",
                        "smell": "Freshly ground dark roast steeping in a French press.",
                        "taste": "Bitter first sip of black coffee.",
                    },
                    "triggered_memories": ["Season 1 Beat 49 Scottsdale patio where Tarek chose self-preservation over Dante's money."],
                    "emotions": {"surface_emotion": "cool_predawn_precision", "hidden_underlying_emotion": "quiet_relief_seeing_adult_agency_hold"},
                    "needs": ["Hold line through Justice Lin's 8:30 AM EST ruling and Alder's 9:00 AM filing"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_jonah_beckwith",
                    "entity_type": "human",
                    "unconscious_effects": "Staring at $1.8M after midnight exhaustion pulls hard toward comfort until Roman names the perjury cage.",
                    "whole_life_pressure": "Three hours of sleep in a Midtown hotel, Illinois clinical license renewal due in June.",
                    "sensory_perceptions": {
                        "sight": "Blue DocuSign submit button glowing beside Howard Park's printed exhibit stack.",
                        "hearing": "Early Midtown garbage trucks rumbling twenty floors below.",
                        "touch_and_kinesthetics": "Dry collar pinching his neck after wearing the same dress shirt since yesterday.",
                        "smell": "Stale office coffee and toner.",
                        "taste": "Chalky antacid.",
                    },
                    "triggered_memories": ["His small 2019 Chicago group-therapy practice before Halvorsen flew him out to Scottsdale."],
                    "emotions": {"surface_emotion": "grim_accountable_resolve", "hidden_underlying_emotion": "cold_grief_for_five_wasted_years"},
                    "needs": ["Keep his freedom and face real consequences without becoming Halvorsen's felon"],
                    "intentions": "Print Halvorsen's 11:14 PM buyout email and walk into Justice Lin's courtroom at 8:30 AM.",
                    "internal_monologue": "Eighteen hundred thousand bucks to swear a lie forty-five minutes before a judge opens the folder. Halek's right, I built the velvet gloss on Clause Nine-B, and I am going to eat Illinois probation for it. At least I walk out of Part Forty-Two under my own name.",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Former-prosecutor instinct locks instantly onto Halvorsen's 11:14 PM witness-tampering gift.",
                    "whole_life_pressure": "Two back-to-back court mornings across Manhattan and San Jose with zero margin.",
                    "sensory_perceptions": {
                        "sight": "Celia Vargas's midnight Arizona linkage email open on monitor two.",
                        "hearing": "Chambers Street subway rumble vibrating faintly through the floor.",
                        "touch_and_kinesthetics": "Warm wool blazer buttoned crisp over a linen blouse.",
                        "smell": "Fresh black tea.",
                        "taste": "Crisp Earl Grey.",
                    },
                    "triggered_memories": ["Season 2 Beat 113 when Rafael Solis overplayed his hand with the 2:14 AM wipe."],
                    "emotions": {"surface_emotion": "razor_litigator_control", "hidden_underlying_emotion": "fierce_strategic_satisfaction"},
                    "needs": ["Escort Jonah's exhibit stack into Justice Lin's 8:30 AM hearing cleanly"],
                    "intentions": "Deliver Halvorsen's midnight email to Celia Vargas before Part 42 calls calendar.",
                    "internal_monologue": "Greg Halvorsen couldn't stop himself from writing a million-eight recantation offer at eleven-fourteen at night. Justice Deborah Lin is going to tear Wilmington's stay motion into confetti before nine o'clock.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celia_vargas",
                    "entity_type": "human",
                    "unconscious_effects": "Institutional patience sharpening into surgical readiness.",
                    "whole_life_pressure": "Subway delay on the 4 train forcing a brisk walk up Centre Street.",
                    "sensory_perceptions": {"sight": "Marble steps of 60 Centre Street.", "hearing": "Morning traffic.", "touch_and_kinesthetics": "Heavy red litigation accordion file.", "smell": "Cold March rain.", "taste": "Diner coffee."},
                    "triggered_memories": ["Her first Consumer Frauds injunction hearing six years ago."],
                    "emotions": {"surface_emotion": "cool_prosecutorial_calm", "hidden_underlying_emotion": "steely_anticipation"},
                    "needs": ["Defeat Wilmington's stay and unseal Schedule D by 1:00 PM"],
                    "intentions": "Check in with Justice Lin's clerk at 8:10 AM.",
                    "internal_monologue": "If Beckwith walks through those doors unbought, Schedule D hits sunlight before lunch.",
                    "offscreen_activity": "Arrives early at 60 Centre Street Part 42 with AZ AG linkage packet AZ-CP-27-0419.",
                },
            ],
        },
        "screenplay_beat": {"script": s177},
        "player_handoff": {
            "active_dilemma": "Jonah Beckwith rejected Halvorsen's $1.8M buyout and handed the midnight email to Celia Vargas ahead of Justice Deborah Lin's 8:30 AM EST hearing.",
            "prompt": "At 8:55 AM EST (6:55 AM MST), connect with Miriam Cho, Celia Vargas, and Jonah outside Part 42 for Justice Lin's ruling.",
        },
    }
    beats.append((p177, b177))

    # =========================================================================
    # BEAT 178: Schedule D in Sunlight
    # (Mon Mar 1, 2027, 6:55 AM MST / 8:55 AM EST / 13:55 UTC - Centre Street Corridor Bridge)
    # =========================================================================
    p178 = (
        "One hour and forty minutes later at Monday, March 1 at 6:55 AM MST (8:55 AM EST, 13:55 UTC), sharp Arizona sunrise hits my kitchen counter as I lace my boots beside my packed Scottsdale folder and pick up Miriam Cho's live video bridge from the marble hallway right outside New York Supreme Court Part Forty-Two at Sixty Centre Street. "
        "Behind Miriam stand Senior Investigator Celia Vargas holding a freshly signed blue-backed judicial order and Dr. Jonah Beckwith buttoned into his camel coat beside Howard Park, his expression drained yet strangely lighter than it looked an hour ago. "
        "Before Alder Social Systems' nine a.m. Manhattan defamation clock strikes in five minutes, I lean toward the camera without wasting a syllable: "
        "\"Five minutes until nine o'clock Eastern, Miriam, Ms. Vargas, and I can see blue judicial ink in your hand. "
        "Give me Justice Deborah Lin's exact order word for word from Part Forty-Two: did Wilmington's emergency stay die on the bench, what exact hour does Meridian have to surrender countersigned Schedule D before Williamsburg Civic Hall convenes at five, and what did Justice Lin say when Ms. Vargas handed up Greg Halvorsen's midnight one-point-eight-million-dollar recantation email?\""
    )
    s178 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Bright desert sun hits Roman's boots. On phone video from 60 Centre Street marble corridor: MIRIAM CHO, CELIA VARGAS holding a blue-stamped order, and DR. JONAH BECKWITH.",
        "",
        "ROMAN",
        "Five minutes until nine o'clock Eastern, Miriam, Ms. Vargas, and I can see blue judicial ink in your hand. Give me Justice Deborah Lin's exact order word for word from Part Forty-Two: did Wilmington's emergency stay die on the bench, what exact hour does Meridian have to surrender countersigned Schedule D before Williamsburg Civic Hall convenes at five, and what did Justice Lin say when Ms. Vargas handed up Greg Halvorsen's midnight one-point-eight-million-dollar recantation email?",
        "",
        "Celia Vargas lifts the stamped court order two inches toward the lens, crisp and unsentimental.",
        "",
        "CELIA VARGAS (ON SCREEN)",
        "Wilmington's stay motion is denied in full, Mr. Halek. Justice Deborah Lin read Delaware U-C-C-One twenty-twenty-six-eight-four-one-nine-two-zero-four, Maricopa permit M-C-twenty-seven-eight-eight-one-four, and Arizona's linked docket A-Z-C-P-twenty-seven-zero-four-one-nine straight from the bench, then ordered Meridian's Wilmington counsel to produce countersigned Schedule D and all Sequoia Creek wire ledgers to Twenty-Eight Liberty Street by one p.m. Eastern sharp under pain of immediate civil contempt! "
        + sc("W", "object", "obj_schedule_d_order", 75, {"spatial_location": "ny_supreme_part_42_public_docket", "functional_or_digital_state": "wilmington_stay_denied_schedule_d_compelled_by_1pm_est"}, "Justice Deborah Lin denies Wilmington's stay and orders Schedule D produced by 1:00 PM EST"),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "And wait until you hear what happened when Celia handed Justice Lin Greg Halvorsen's eleven-fourteen p.m. buyout email, Roman! Wilmington's partner went paper-white because nobody in Scottsdale even told him Halvorsen sent it! Justice Lin entered a formal bench referral transmitting Halvorsen's midnight recantation offer straight to the Manhattan District Attorney and New York Attorney General Criminal Division for potential witness tampering! "
        + sc("N", "rule_or_effect", "trg_s3_convertible_note_shadow_merger", 75, {"activation_status": "firing", "intensity_level": "justice_lin_denies_stay_compels_schedule_d_1pm_refers_halvorsen_witness_tampering"}, "Justice Lin shatters Wilmington's stay and triggers criminal witness-tampering referral on Halvorsen", trigger_id="trg_s3_convertible_note_shadow_merger"),
        "",
        "Jonah steps half a pace into frame beside Howard Park, zero swagger left.",
        "",
        "JONAH BECKWITH (ON SCREEN)",
        "For the record, Roman, nobody threw me a parade in there. Justice Lin noted my own Clause Nine-B signature on the record, my Meridian equity is dead, and Howard is flying back to Chicago with me tonight to open my voluntary Illinois clinical ethics disclosure. Still, sleeping without Greg Halvorsen's leash around my throat beats one point eight million bucks. Good luck in Scottsdale at nine. "
        + sc("M", "person_or_agent", "npc_jonah_beckwith", 50, {"emotional": "grim_accountable_resolve -> sober_stripped_peace", "social_relational": "departs_for_chicago_voluntary_clinical_probation_zero_equity"}, "Jonah faces his real Chicago clinical consequences cleanly without false heroism"),
        "",
        "CELIA VARGAS (ON SCREEN)",
        "One p.m. Schedule D hits my desk, four-thirty it hits Williamsburg Civic Hall's public municipal record, and your West Twenty-Third Street alert is already ringing on Miriam's second line. Nine o'clock just struck, Mr. Halek.",
    ])
    b178 = {
        "turn_metadata": {
            "beat_id": 178,
            "scene_title": "Schedule D in Sunlight",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-01T13:55:00Z",
            "in_world_day_label": "Monday, Mar 01, 2027 - 6:55 AM MST / 8:55 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 40 minutes",
            "calendar_check": "Advances monotonically +1h40m from Beat 177 (2027-03-01T12:15Z -> 13:55Z = Mon Mar 1, 6:55 AM MST / 8:55 AM EST).",
            "why_cut_here": "Cuts cleanly on Justice Lin's 1:00 PM Schedule D order, Halvorsen's witness-tampering referral, Jonah's sober Chicago departure, and 9:00 AM striking on West 23rd Street.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants exact bench terms ahead of Scottsdale and Brooklyn; Celia wants Schedule D unsealed by 1:00 PM; Jonah wants clean closure accepting real accountability.",
                    "what_if_they_fail": "Any procedural loophole lets Wilmington delay Schedule D past Brooklyn's 5:00 PM vote.",
                    "why_now": "Justice Lin just stepped off the bench and Alder's 9:00 AM $15M Manhattan libel clock strikes in 5 minutes.",
                },
                "value_charge_flip": "shadow_merger_secrecy: vaulted_in_wilmington -> court_compelled_by_1pm",
                "active_opposition_and_clock": "1:00 PM EST Schedule D production; 9:00 AM EST Alder $15M libel suit; 9:00 AM MST Scottsdale flagship opening.",
                "someone_behaves_badly": "Wilmington counsel was blindsided by Halvorsen's reckless midnight email, exposing internal syndicate rot.",
            },
            "core_problem": "IS: Winning Part 42 breaks Wilmington's secrecy yet does not stop Alder's $15M libel strike or Gallagher's 9:00 AM Scottsdale ribbon-cutting. SHOULD: Every court order must be paired with disciplined execution on the remaining three fronts.",
            "pressure_and_dilemma": "Celebrate too early and get blindsided at 9:00 AM in Manhattan or Scottsdale; stay disciplined across all four time-locked fronts.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero breach; Justice Lin's order is public court record accessible independently to West 23rd Street."},
                {"trigger_id": "trg_s3_dating_app_algorithm_probe", "status": "firing", "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"], "interaction_or_collision": "9:00 AM EST strikes as Alder files its $15M defamation complaint against Pacific Monthly."},
                {"trigger_id": "trg_s3_loneliness_franchise_audit", "status": "active_latent", "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"], "interaction_or_collision": "Scottsdale flagship opens in two hours while Gallagher rushes to post the $100k surety bond."},
                {"trigger_id": "trg_s3_biometric_cancellation_trap", "status": "firing", "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"], "interaction_or_collision": "Justice Lin notes Jonah's Clause 9-B culpability on record while clearing Celia's enforcement path."},
                {"trigger_id": "trg_s3_retention_board_overlap", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"], "interaction_or_collision": "Schedule D production at 1:00 PM provides public legal corroboration without crossing Miriam's Priya screen."},
                {"trigger_id": "trg_s3_california_subpoena_attrition", "status": "active_latent", "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Miriam can attach public Schedule D to California filings before Tuesday 10:00 AM PST."},
                {"trigger_id": "trg_s3_convertible_note_shadow_merger", "status": "firing", "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"], "interaction_or_collision": "Wilmington stay denied; 1:00 PM production deadline locked; Halvorsen referred for witness tampering."},
            ],
            "who_knows_what": {
                "npc_celia_vargas": {
                    "knows": ["Justice Lin ordered Schedule D by 1:00 PM EST", "Halvorsen's 11:14 PM buyout email is referred for criminal witness tampering"],
                    "falsely_believes": ["Halvorsen will immediately fly east to surrender quietly through counsel"],
                    "hides": ["Quiet professional triumph executing a clean two-state consumer enforcement strike"],
                    "must_not_know": ["Details of Pacific Monthly's internal insurer negotiations on West 23rd Street"],
                    "nested_tom": ["Vargas knows Brooklyn's 5:00 PM board cannot ignore a countersigned 22% churn-quota contract."],
                },
                "npc_jonah_beckwith": {
                    "knows": ["His equity is wiped out and he faces Illinois clinical probation", "He avoided criminal complicity cleanly"],
                    "falsely_believes": ["He will never hear from streaming documentary producers about Meridian"],
                    "hides": ["Quiet relief that the five-year performance is finally finished"],
                    "must_not_know": ["About Roman's personal ties to Hannah Cole"],
                    "nested_tom": ["Jonah leaves New York knowing Roman treated him like an accountable adult rather than a villain or a pet."],
                },
            },
            "cause_and_effect": "Jonah's Beat 177 rejection of the $1.8M buyout -> Because Celia hands Justice Lin both corroborated state filings and Halvorsen's midnight email, Wilmington's stay collapses and Schedule D is ordered unsealed by 1:00 PM -> Alder's 9:00 AM libel filing immediately loses its factual cover.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_jonah_beckwith",
                    "obvious_cliche_reaction": "Gives an inspirational speech promising to join Roman's twelve-chair studio.",
                    "original_chosen_reaction": "Admits nobody threw him a parade, owns his lost equity and Illinois ethics probation, and flies home to Chicago quietly.",
                    "new_light_reframe": "Real HBO dignity: accountability carries real permanent price.",
                    "voice_fingerprint_check": "Dry, chastened, unperformed ('nobody threw me a parade in there', 'sleeping without Greg Halvorsen's leash').",
                },
                {
                    "character_id": "npc_celia_vargas",
                    "obvious_cliche_reaction": "Celebrates with champagne outside the courthouse.",
                    "original_chosen_reaction": "Ticks straight from 1:00 PM production to 4:30 PM Williamsburg delivery to 9:00 AM West 23rd Street.",
                    "new_light_reframe": "Maintains relentless institutional momentum.",
                    "voice_fingerprint_check": "Clipped NY AG investigator cadence ('under pain of immediate civil contempt').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Discipline holds him steady; one victory never closes three live clocks.",
                    "whole_life_pressure": "Driving to Ray's roastery before 9:00 AM MST while preparing for West 23rd's recorded call.",
                    "sensory_perceptions": {
                        "sight": "Blue judicial stamp flashing across his phone screen against sunlit Phoenix drywall.",
                        "hearing": "Echoing marble footsteps behind Miriam's voice.",
                        "touch_and_kinesthetics": "Snug leather bootlaces tied flat over his ankle.",
                        "smell": "Warm coffee cooling on kitchen wood.",
                        "taste": "Clean morning water.",
                    },
                    "triggered_memories": ["Season 2 Beat 122 watching Judge Holloway's Delaware dismissal hit Miriam's inbox."],
                    "emotions": {"surface_emotion": "taut_disciplined_focus", "hidden_underlying_emotion": "steady_earned_vindication"},
                    "needs": ["Take Pacific Monthly's 9:25 AM recorded bridge cleanly before facing Scottsdale at 9:15 AM MST"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celia_vargas",
                    "entity_type": "human",
                    "unconscious_effects": "Two-state coordination energizes her clinical precision.",
                    "whole_life_pressure": "Drafting the criminal referral memo before 11:00 AM while prepping Williamsburg.",
                    "sensory_perceptions": {
                        "sight": "Wilmington counsel hurrying past the bronze elevators on his phone.",
                        "hearing": "Corridor chatter echoing off 60 Centre Street limestone.",
                        "touch_and_kinesthetics": "Crisp blue court order tucked inside her folder.",
                        "smell": "Wet wool coats in the hall.",
                        "taste": "Cold peppermint.",
                    },
                    "triggered_memories": ["Her supervisor telling her six months ago that venture-backed wellness clubs were legally untouchable."],
                    "emotions": {"surface_emotion": "crisp_institutional_command", "hidden_underlying_emotion": "quiet_fierce_pride"},
                    "needs": ["Enforce 1:00 PM delivery and transmit Schedule D to Williamsburg before 5:00 PM"],
                    "intentions": "Return to 28 Liberty Street and hold Wilmington to every minute of Justice Lin's deadline.",
                    "internal_monologue": "Wilmington didn't even know Halvorsen sent that midnight offer. By one o'clock we hold Schedule D in ink, and by five o'clock Brooklyn sees the exact twenty-two percent quota.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Steeling West 23rd Street for Alder's 9:00 AM clerk stamp.",
                    "whole_life_pressure": "Publisher's media-liability insurer demanding confirmation of the $250k retention.",
                    "sensory_perceptions": {"sight": "NY Supreme electronic filing alert landing at 9:00:14 AM.", "hearing": "Newsroom keyboards pausing.", "touch_and_kinesthetics": "Heavy glass conference door.", "smell": "Fresh espresso.", "taste": "Black roast."},
                    "triggered_memories": ["Standing down Bradford Keene's Delaware prior restraint in January."],
                    "emotions": {"surface_emotion": "glacial_editorial_calm", "hidden_underlying_emotion": "cold_protective_fury_for_her_reporters"},
                    "needs": ["Log Roman's strict on-record verification and activate NY anti-SLAPP defense"],
                    "intentions": "Convene Arthur Glick, Hannah, and Samira on the recorded bridge at 9:25 AM EST.",
                    "internal_monologue": "Fifteen million dollars on the clerk's docket at nine-oh-one. Good. Let's see how their complaint ages when Justice Lin's public order hits the wire.",
                    "offscreen_activity": "Receives Alder's $15M NY Supreme Court defamation complaint at 9:00 AM EST and notifies Arthur Glick.",
                },
            ],
        },
        "screenplay_beat": {"script": s178},
        "player_handoff": {
            "active_dilemma": "Justice Deborah Lin denied Wilmington's stay, compelled Schedule D by 1:00 PM EST, and referred Halvorsen for witness tampering, just as 9:00 AM EST strikes on West 23rd Street.",
            "prompt": "Thirty minutes later from Ray Mendoza's quiet Scottsdale roastery, take Pacific Monthly's formal recorded bridge after Alder files its $15M defamation complaint.",
        },
    }
    beats.append((p178, b178))

    # =========================================================================
    # BEAT 179: Fifteen Million Dollars on West Twenty-Third
    # (Mon Mar 1, 2027, 7:25 AM MST / 9:25 AM EST / 14:25 UTC - Scottsdale Roastery Bridge)
    # =========================================================================
    p179 = (
        "Thirty minutes later at Monday, March 1 at 7:25 AM MST (9:25 AM EST, 14:25 UTC), I sit alone beside twelve neatly folded chairs inside Ray Mendoza's quiet back room before shop hours, taking Pacific Monthly's formal recorded legal bridge on speakerphone with Claire Bennett, General Counsel Arthur Glick, Hannah Cole, and Samira Patel twenty-five minutes after Alder Social Systems actually filed its fifteen-million-dollar New York Supreme Court defamation complaint naming the magazine and both reporters. "
        "Keeping my voice utterly dry and honoring Ruth Alvarez's split-byline firewall to the millimeter so zero private case details cross from Chambers Street, I speak strictly onto Arthur's live tape: "
        "\"Roman Halek on your recorded legal line at nine-twenty-five Eastern, Arthur, Claire, Hannah, Samira, alone in Scottsdale. "
        "I am not handing this desk a single non-public syllable from any court or counsel, because Justice Deborah Lin's eight-fifty-five a.m. Part Forty-Two bench order is already public New York Supreme Court docket paper you can pull straight off the clerk's portal. "
        "Confirm on your tape right now what real financial hit Alder's fifteen-million-dollar complaint just put on West Twenty-Third Street, and confirm cleanly that my February eighteenth through twenty-fifth phone log matches Arthur's logged personal disclosure sheets to the exact second before I go under federal oath tomorrow morning.\""
    )
    s179 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - EARLY MORNING",
        "",
        "Quiet morning dust floats over twelve stacked chairs. Roman sits beside his phone on speaker: CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), HANNAH (V.O.), and SAMIRA PATEL (V.O.).",
        "",
        "ROMAN",
        "Roman Halek on your recorded legal line at nine-twenty-five Eastern, Arthur, Claire, Hannah, Samira, alone in Scottsdale. I am not handing this desk a single non-public syllable from any court or counsel, because Justice Deborah Lin's eight-fifty-five a.m. Part Forty-Two bench order is already public New York Supreme Court docket paper you can pull straight off the clerk's portal. Confirm on your tape right now what real financial hit Alder's fifteen-million-dollar complaint just put on West Twenty-Third Street, and confirm cleanly that my February eighteenth through twenty-fifth phone log matches Arthur's logged personal disclosure sheets to the exact second before I go under federal oath tomorrow morning.",
        "",
        "ARTHUR GLICK (V.O.)",
        "Alder's fifteen-million-dollar libel complaint hit the Manhattan clerk at nine-oh-one sharp, Mr. Halek, naming Pacific Monthly, Ms. Cole, and Ms. Patel personally, and attacking your Saturday Broadway photo as concerted malice. Hear the real cost without romance: our media-liability carrier immediately locked our two-hundred-fifty-thousand-dollar self-insured retention deductible! Even under New York's strengthened anti-SLAPP statute, Civil Rights Law Seventy-A, fighting Menlo Park costs real blood before fees shift back. "
        + sc("W", "object", "obj_alder_defamation_suit", 75, {"spatial_location": "ny_supreme_court_docket_and_west_23rd", "functional_or_digital_state": "15m_defamation_complaint_filed_901am_250k_insurer_deductible_triggered"}, "Alder files $15M NY defamation suit imposing real $250k insurer deductible pressure on Pacific Monthly"),
        "",
        "ARTHUR GLICK (V.O.)",
        "Second, I personally audited every single timestamp on your logged February eighteenth through twenty-fifth Greenpoint visits and phone calls against our newsroom server logs an hour ago. Zero discrepancies, zero unlogged contact during Ruth Alvarez's blackout. You walk into San Jose's remote camera tomorrow with an airtight institutional record.",
        "",
        "SAMIRA PATEL (V.O.)",
        "And I just refreshed the public New York Supreme Court docket clerk five seconds ago, Claire! Justice Deborah Lin's Part Forty-Two order denying Meridian's stay and compelling Schedule D by one p.m. Eastern is live in public print, along with a criminal bench referral on Greg Halvorsen! Look, Halek: Thursday I chewed your head off in Conference Room B assuming you were going to leak past our wall and wreck my byline. Six straight days later, zero leaks touched my inbox. Consider that my only apology. "
        + sc("M", "person_or_agent", "npc_samira_patel", 50, {"emotional": "grudging_respect -> crisp_professional_trust", "knowledge_gained": "independently_pulled_justice_lin_public_order_off_ny_clerk_portal"}, "Samira independently verifies Justice Lin's public order and concedes Roman's spotless firewall discipline"),
        "",
        "CLAIRE BENNETT (V.O.)",
        "We do not blink at fifteen million dollars, Mr. Halek, and we are filing our New York anti-SLAPP dismissal motion the second Schedule D enters Williamsburg's public record this afternoon. Keep your wall spotless through Tuesday's federal oath.",
        "",
        "HANNAH (V.O.)",
        "Two umbrella coffees are already on my desk, Mr. Halek. Samira and I are heading to Williamsburg Civic Hall at four-thirty on the record. Hold Scottsdale clean at nine, and see you on the other side of Tuesday morning.",
    ])
    b179 = {
        "turn_metadata": {
            "beat_id": 179,
            "scene_title": "Fifteen Million Dollars on West Twenty-Third",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-03-01T14:25:00Z",
            "in_world_day_label": "Monday, Mar 01, 2027 - 7:25 AM MST / 9:25 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "30 minutes",
            "calendar_check": "Advances monotonically +30m from Beat 178 (2027-03-01T13:55Z -> 14:25Z = Mon Mar 1, 7:25 AM MST / 9:25 AM EST).",
            "why_cut_here": "Cuts cleanly after confirming Alder's real $15M libel hit ($250k insurer deductible), Samira's earned turnaround on Roman's spotless firewall, and Hannah's crisp parity ahead of Williamsburg.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Arthur's timestamp audit confirmed for Tuesday's oath without breaching the wall; Claire and Arthur want rock-solid NY anti-SLAPP footing against a real $250k insurer deductible.",
                    "what_if_they_fail": "Pacific Monthly bleeds $250k in legal retention and loses editorial credibility if a single call-log mismatch surfaces Tuesday.",
                    "why_now": "Alder filed its $15M complaint twenty-four minutes ago at 9:01 AM EST.",
                },
                "value_charge_flip": "newsroom_risk: threatened_bluff -> live_15m_suit_with_250k_deductible",
                "active_opposition_and_clock": "Alder's live $15M NY Supreme Court defamation suit; Tuesday 10:00 AM PST federal oath; Scottsdale 9:00 AM MST opening.",
                "someone_behaves_badly": "Arthur Glick strips away any victory glow by bluntly naming the $250,000 insurer deductible hitting West 23rd Street right now.",
            },
            "core_problem": "IS: Even spotless investigative journalism eats real financial pain ($250k insurer retention) when a Silicon Valley conglomerate actually files a $15M libel suit. SHOULD: Independent public-record discipline and NY Civil Rights Law 70-a must outlast corporate intimidation.",
            "pressure_and_dilemma": "Stay 100% hermetically sealed across West 23rd Street even while watching Hannah named personally in a $15M lawsuit.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Arthur confirms 100% alignment between Roman's call logs and institutional disclosure sheets."},
                {"trigger_id": "trg_s3_dating_app_algorithm_probe", "status": "firing", "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"], "interaction_or_collision": "Alder's $15M libel filing hits live; Pacific Monthly activates NY anti-SLAPP defense backed by public Justice Lin docket."},
                {"trigger_id": "trg_s3_loneliness_franchise_audit", "status": "active_latent", "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"], "interaction_or_collision": "Roman prepares to walk five blocks up Scottsdale Road for Meridian's 9:00 AM MST opening."},
                {"trigger_id": "trg_s3_biometric_cancellation_trap", "status": "active_latent", "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"], "interaction_or_collision": "Samira and Hannah head to Williamsburg at 4:30 PM to cover Trevor O'Malley's public testimony."},
                {"trigger_id": "trg_s3_retention_board_overlap", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"], "interaction_or_collision": "Split-byline firewall survives six straight days with zero leakage, earning Samira Patel's direct respect."},
                {"trigger_id": "trg_s3_california_subpoena_attrition", "status": "active_latent", "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Arthur's timestamp verification insulates Roman's Feb 18-25 metadata for Tuesday 10:00 AM PST."},
                {"trigger_id": "trg_s3_convertible_note_shadow_merger", "status": "firing", "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"], "interaction_or_collision": "Samira independently pulls Justice Lin's public Part 42 order from the NY clerk's portal."},
            ],
            "who_knows_what": {
                "npc_samira_patel": {
                    "knows": ["Alder filed a $15M libel complaint naming her and Hannah", "Justice Lin publicly denied Wilmington's stay and referred Halvorsen", "Roman kept zero leaks across six days"],
                    "falsely_believes": ["Meridian's Scottsdale flagship will quietly postpone opening on its own"],
                    "hides": ["Real pride standing shoulder-to-shoulder with Hannah on a career-defining anti-SLAPP stand"],
                    "must_not_know": ["Confidential details of Priya Subramanian's California defense or SignalLoom's v2.4.1 diff until public"],
                    "nested_tom": ["Samira now respects Roman's clock discipline even while keeping her journalistic guard sharp."],
                },
                "npc_hannah": {
                    "knows": ["She is personally named in a $15M defamation complaint", "Arthur verified every single Feb 18-25 log entry cleanly"],
                    "falsely_believes": ["She won't get a single hour off until March 19"],
                    "hides": ["Quiet fierce steadiness hearing Roman's calm voice across 2,400 miles while holding the tape spotless"],
                    "must_not_know": ["SignalLoom's v2.4.1 diff before Tuesday's federal court filing"],
                    "nested_tom": ["Hannah knows Roman won't lose his footing Tuesday even when Rao waves their call logs on screen."],
                },
            },
            "cause_and_effect": "Alder's 9:01 AM $15M libel filing -> Because Roman kept every contact logged cleanly with Arthur and Samira pulled Justice Lin's public order independently, West 23rd Street absorbs the $250k insurer hit and launches NY anti-SLAPP counter-fire -> Roman turns to Scottsdale's 9:00 AM flagship clash.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_samira_patel",
                    "obvious_cliche_reaction": "Gushes warmly praising Roman as a hero.",
                    "original_chosen_reaction": "Gives one clipped, unsentimental concession ('Six straight days later, zero leaks touched my inbox. Consider that my only apology').",
                    "new_light_reframe": "Earns genuine workplace parity without erasing her abrasive Season 1-3 voice.",
                    "voice_fingerprint_check": "Sharp investigative desk cadence ('Consider that my only apology').",
                },
                {
                    "character_id": "npc_arthur_glick",
                    "obvious_cliche_reaction": "Dismisses the $15M lawsuit as an easy slam-dunk win.",
                    "original_chosen_reaction": "Cites the exact $250,000 insurer self-insured retention deductible hitting West 23rd Street immediately.",
                    "new_light_reframe": "Grounds prestige media stakes in real institutional dollars.",
                    "voice_fingerprint_check": "Dry general-counsel pragmatism ('costs real blood before fees shift back').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Hannah named in a $15M suit triggers a protective surge he channels straight into calm precision.",
                    "whole_life_pressure": "Ray Mendoza unlocking the roastery front door in ten minutes; 9:00 AM Scottsdale flagship opening five blocks north.",
                    "sensory_perceptions": {
                        "sight": "Morning sunbars slanting across twelve folded steel chairs and burlap sacks.",
                        "hearing": "Crisp Manhattan conference room acoustics through his phone speaker.",
                        "touch_and_kinesthetics": "Rough cedar counter edge under his bare forearms.",
                        "smell": "Guatemalan dark roast cooling in the hopper.",
                        "taste": "Dry espresso finish.",
                    },
                    "triggered_memories": ["Season 2 Beat 74 answering Arthur Glick's taped West 23rd Street interrogation without flinching."],
                    "emotions": {"surface_emotion": "composed_daylight_steadiness", "hidden_underlying_emotion": "fierce_quiet_pride_in_hannah_and_samira"},
                    "needs": ["Confront Meridian's 9:15 AM Scottsdale opening strictly on public Arizona law without touching Kyle's NDA"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_brent_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Triumphal adrenaline masking mounting panic over Halvorsen's erratic midnight behavior.",
                    "whole_life_pressure": "Wire confirmation for $100,000 Arizona surety bond clearing at 8:05 AM MST while Brooklyn flights wait.",
                    "sensory_perceptions": {"sight": "Matte-black ribbon stretched across fresh Scottsdale travertine.", "hearing": "Caterers unpacking espresso glasses.", "touch_and_kinesthetics": "Crisp linen jacket over damp shoulder blades.", "smell": "Fresh cedar stain.", "taste": "Sparkling water."},
                    "triggered_memories": ["His 2025 corporate turnaround bonus when a founder took the fall cleanly."],
                    "emotions": {"surface_emotion": "slick_executive_poise", "hidden_underlying_emotion": "cold_calculation_preparing_to_cut_halvorsen_loose"},
                    "needs": ["Open Scottsdale cleanly at 9:00 AM and dial into Brooklyn at 5:00 PM EST"],
                    "intentions": "Post the $100k surety bond online at 8:05 AM and ignore Roman's sidewalk stunt.",
                    "internal_monologue": "Hundred grand wired at eight-oh-five sharp, brochure swapped, doors open at nine. If Greg did something stupid in New York overnight, my counsel has clean distance.",
                    "offscreen_activity": "Wires Meridian Scottsdale LLC's $100,000 surety bond at 8:05 AM MST and stages the 9:00 AM grand opening.",
                },
            ],
        },
        "screenplay_beat": {"script": s179},
        "player_handoff": {
            "active_dilemma": "Alder filed its $15M NY defamation suit triggering a real $250k insurer deductible, yet Arthur verified Roman's call logs spotless and Samira pulled Justice Lin's public order.",
            "prompt": "One hour and fifty minutes later at 9:15 AM MST, walk five blocks north with Ray Mendoza and Evan Prieto as Arizona AG Consumer Protection arrives at Meridian's Scottsdale ribbon-cutting.",
        },
    }
    beats.append((p179, b179))

    # =========================================================================
    # BEAT 180: The Matte-Black Ribbon
    # (Mon Mar 1, 2027, 9:15 AM MST / 11:15 AM EST / 16:15 UTC - Meridian Scottsdale Flagship)
    # =========================================================================
    p180 = (
        "One hour and fifty minutes later at Monday, March 1 at 9:15 AM MST (11:15 AM EST, 16:15 UTC), bright desert sun glares across the freshly washed travertine patio of Meridian Brotherhood Collective's new Scottsdale flagship five blocks north of Ray Mendoza's roastery, where thirty invited Scottsdale prospects hesitate behind velvet stanchions while Interim CEO Brent Gallagher waves a fresh eight-oh-five a.m. surety-bond wire receipt beside a red-faced Greg Halvorsen. "
        "Standing strictly on the public concrete sidewalk beside Ray Mendoza and Evan Prieto without mentioning Kyle's name once, I watch Arizona Attorney General Consumer Protection Inspector Rosa Vega step calmly onto the entry stone and hand both Gallagher and Meridian's commercial landlord a sealed state Cease-and-Desist Order under docket A-Z-C-P-twenty-seven-zero-four-one-nine. "
        "Before Halvorsen can spin the crowd, I hold up Justice Deborah Lin's public New York Supreme Court docket printout from eighty minutes ago and speak clear enough for the landlord and Brent Gallagher to hear every word: "
        "\"Posting a hundred-thousand-dollar bond at eight-oh-five this morning does not erase five months of illegal unbonded north Scottsdale contracts, Brent, and Inspector Vega's state order under Arizona Revised Statutes Forty-Four-Seventeen-Ninety-Seven just invalidated every coercive Arizona consumer cancellation penalty and gag clause retroactively. "
        "More importantly, read the New York Supreme Court bench order Justice Deborah Lin signed eighty minutes ago: Meridian produces countersigned Schedule D by eleven a.m. Mountain, AND Justice Lin just referred Greg Halvorsen's eleven-fourteen p.m. one-point-eight-million-dollar buyout email to Jonah Beckwith straight to New York criminal prosecutors for witness tampering. "
        "Look at your Interim CEO's face right now, Greg; tell me straight whether Brent Gallagher is standing beside you today or leaving you alone on that travertine.\""
    )
    s180 = "\n".join([
        "EXT. MERIDIAN SCOTTSDALE FLAGSHIP PATIO - MORNING",
        "",
        "AZ AG INSPECTOR ROSA VEGA, 42, serves sealed orders on BRENT GALLAGHER and the landlord beside GREG HALVORSEN, RAY MENDOZA, and EVAN PRIETO.",
        "",
        "ROMAN",
        "Posting a hundred-thousand-dollar bond at eight-oh-five this morning does not erase five months of illegal unbonded north Scottsdale contracts, Brent, and Inspector Vega's state order under Arizona Revised Statutes Forty-Four-Seventeen-Ninety-Seven just invalidated every coercive Arizona consumer cancellation penalty and gag clause retroactively. More importantly, read the New York Supreme Court bench order Justice Deborah Lin signed eighty minutes ago: Meridian produces countersigned Schedule D by eleven a.m. Mountain, AND Justice Lin just referred Greg Halvorsen's eleven-fourteen p.m. one-point-eight-million-dollar buyout email to Jonah Beckwith straight to New York criminal prosecutors for witness tampering. Look at your Interim CEO's face right now, Greg; tell me straight whether Brent Gallagher is standing beside you today or leaving you alone on that travertine.",
        "",
        "INSPECTOR ROSA VEGA",
        "Mr. Gallagher, under docket A-Z-C-P-twenty-seven-zero-four-one-nine, Meridian Scottsdale LLC is barred from collecting prepaid memberships until full restitution audits close on your prior unbonded contracts, and all non-disparagement waivers tied to unlawful Clause Nine-B exits are statutorily void under Arizona law. Your landlord has already requested you clear this patio before noon. "
        + sc("W", "object", "obj_az_ag_cease_desist", 75, {"spatial_location": "scottsdale_meridian_new_flagship", "functional_or_digital_state": "ars_44_1797_cease_desist_served_pre_march_1_gags_statutorily_voided"}, "AZ AG serves Cease-and-Desist under A.R.S. 44-1797 halting Scottsdale opening and voiding illegal pre-March-1 consumer NDAs"),
        "",
        "Halvorsen wheels on Gallagher as prospects scatter.",
        "",
        "GREG HALVORSEN",
        "You told me Wilmington had Deborah Lin boxed in until Tuesday, Brent! Why are you standing there holding my lease keys instead of calling our Delaware litigators?!",
        "",
        "Gallagher steps cleanly back from Halvorsen.",
        "",
        "BRENT GALLAGHER",
        "Hold on, Greg, you sent Jonah Beckwith a one-point-eight-million-dollar recantation email at midnight without copying me or Wilmington?! My personal counsel already notified Delaware's board ten minutes ago that I had zero involvement in your private buyout offer! I am flying straight to New York to try saving Williamsburg at five o'clock under an independent board mandate, and you need a Manhattan criminal defense lawyer, not a ribbon-cutting! "
        + sc("M", "person_or_agent", "npc_brent_gallagher", 75, {"emotional": "slick_executive_poise -> ruthless_self_preserving_severance", "social_relational": "publicly_cuts_greg_halvorsen_loose_over_midnight_buyout_email"}, "Gallagher publicly severs ties with Halvorsen to dodge NY witness-tampering fallout")
        + " "
        + sc("M", "person_or_agent", "npc_greg_halvorsen", 75, {"emotional": "reckless_unfiltered_rage -> cornered_abandoned_shock", "social_relational": "abandoned_by_gallagher_and_landlord_under_ny_criminal_referral"}, "Halvorsen stands isolated beside unhanded wristbands as criminal referral and landlord halt converge"),
        "",
        "Gallagher strides to a waiting sedan. Ray watches calmly.",
        "",
        "RAY MENDOZA",
        "Look at those shiny trays of black wristbands baking in the sun, Roman. Nobody touched Kyle's word, Arizona voided that rotten gag on its own, and I have Guatemalan beans cooling five blocks south. Let's walk back to twelve honest chairs before Williamsburg starts at three.",
    ])
    b180 = {
        "turn_metadata": {
            "beat_id": 180,
            "scene_title": "The Matte-Black Ribbon",
            "location_id": "scottsdale_meridian_new_flagship",
            "in_world_timestamp": "2027-03-01T16:15:00Z",
            "in_world_day_label": "Monday, Mar 01, 2027 - 9:15 AM MST / 11:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 50 minutes",
            "calendar_check": "Advances monotonically +1h50m from Beat 179 (2027-03-01T14:25Z -> 16:15Z = Mon Mar 1, 9:15 AM MST / 11:15 AM EST).",
            "why_cut_here": "Cuts cleanly after AZ AG halts the Scottsdale opening, voids pre-March-1 illegal gags (lawfully freeing Kyle without a breach), and Brent Gallagher publicly abandons Greg Halvorsen.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants public law to dismantle the Scottsdale flagship without touching Kyle's NDA; Gallagher wants to sever himself from Halvorsen's criminal exposure and salvage Brooklyn; Halvorsen wants his syndicate loyal.",
                    "what_if_they_fail": "Meridian collects founding Scottsdale dues and uses Arizona cash flow to survive Brooklyn.",
                    "why_now": "9:15 AM MST flagship ribbon-cutting collides with AZ AG service and Justice Lin's 8:55 AM criminal referral.",
                },
                "value_charge_flip": "scottsdale_syndicate: united_6m_powerhouse -> fractured_in_broad_daylight",
                "active_opposition_and_clock": "Brent Gallagher racing to salvage Williamsburg's 5:00 PM EST permit vote; 1:00 PM EST Schedule D delivery.",
                "someone_behaves_badly": "Brent Gallagher coldly dumps Greg Halvorsen on the public sidewalk in front of prospects the instant criminal witness tampering hits the docket.",
            },
            "core_problem": "IS: Halvorsen believed $6M and an 8:05 AM surety wire made him untouchable in Scottsdale. SHOULD: Statutory consumer law and self-interest shatter hollow corporate alliances faster than moralizing ever could.",
            "pressure_and_dilemma": "Gallagher chooses between loyalty to his Scottsdale patron and saving his own freedom for Brooklyn's 5:00 PM vote.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero press overlap; Scottsdale enforcement is 100% public Arizona AG action."},
                {"trigger_id": "trg_s3_dating_app_algorithm_probe", "status": "active_latent", "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"], "interaction_or_collision": "Schedule D production deadline hits in 105 minutes, undercutting Alder's $15M NY suit."},
                {"trigger_id": "trg_s3_loneliness_franchise_audit", "status": "firing", "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"], "interaction_or_collision": "AZ AG halts Scottsdale's flagship opening and landlord orders the patio cleared before noon."},
                {"trigger_id": "trg_s3_biometric_cancellation_trap", "status": "firing", "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"], "interaction_or_collision": "AZ AG formally voids unlawful Clause 9-B cancellation penalties and consumer NDAs under A.R.S. 44-1797 without Kyle breaching a syllable."},
                {"trigger_id": "trg_s3_retention_board_overlap", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"], "interaction_or_collision": "Standing firewall holds cleanly across both coasts."},
                {"trigger_id": "trg_s3_california_subpoena_attrition", "status": "active_latent", "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Halvorsen's criminal referral further isolates David Lindholm and Nikhil Rao ahead of Tuesday."},
                {"trigger_id": "trg_s3_convertible_note_shadow_merger", "status": "firing", "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"], "interaction_or_collision": "Scottsdale lease covenant collapses alongside Halvorsen's criminal referral, leaving Williamsburg at 5:00 PM EST as Meridian's final gasping thread."},
            ],
            "who_knows_what": {
                "npc_greg_halvorsen": {
                    "knows": ["AZ AG halted his Scottsdale flagship", "Justice Lin referred his midnight $1.8M email for NY witness tampering", "Brent Gallagher just severed ties publicly"],
                    "falsely_believes": ["David Lindholm will still honor Sequoia Creek's bridge liquidity to bail out his Scottsdale lease"],
                    "hides": ["Stunned humiliation realizing a twelve-chair coach beat him using public state registries"],
                    "must_not_know": ["About SignalLoom's Feb 24 firmware wipe diff v2.4.1"],
                    "nested_tom": ["Halvorsen finally sees Gallagher was never loyal to anything except the CEO chair."],
                },
                "npc_brent_gallagher": {
                    "knows": ["Scottsdale is frozen by AZ AG", "Halvorsen's midnight email is a criminal liability he must distance himself from instantly"],
                    "falsely_believes": ["Distancing himself from Halvorsen can still win a split Brooklyn Civic Board vote at 5:00 PM EST"],
                    "hides": ["Cold rage that Halvorsen's ego blew up a twelve-city rollout in twelve hours"],
                    "must_not_know": ["That Wilmington will hand over countersigned Schedule D at 1:00 PM EST straight into Trevor O'Malley's hearing"],
                    "nested_tom": ["Gallagher realizes Roman didn't even need Kyle's name to burn down his Scottsdale launch."],
                },
            },
            "cause_and_effect": "Ray and Marcus's Beat 174 AZ AG filing + Justice Lin's Beat 178 order -> Because AZ AG serves a Cease-and-Desist under A.R.S. 44-1797 simultaneously with Halvorsen's NY criminal referral, Scottsdale collapses and Gallagher dumps Halvorsen publicly -> Everything narrows to Brooklyn's 5:00 PM permit vote.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_brent_gallagher",
                    "obvious_cliche_reaction": "Shouts melodramatic threats and swears revenge alongside Halvorsen.",
                    "original_chosen_reaction": "Coldly cites his personal counsel's ten-minute-old board notice severing himself from Halvorsen's midnight email and heads straight for his car.",
                    "new_light_reframe": "Pure Succession-grade corporate triage: operators abandon patrons the second criminal exposure lands.",
                    "voice_fingerprint_check": "Slick crisis-PR pragmatism ('zero involvement in your private buyout offer', 'need a Manhattan criminal defense lawyer').",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Gives a triumphant speech about the power of community.",
                    "original_chosen_reaction": "Notes nobody touched Kyle's word and walks back five blocks because his Guatemalan beans are cooling.",
                    "new_light_reframe": "Understated craft triumph anchored in ordinary work.",
                    "voice_fingerprint_check": "Gruff Scottsdale roaster cadence ('Guatemalan beans cooling five blocks south').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching a syndicate implode in plain sunlight feels quiet, not triumphant; he remembers how small Vegas looked once the lights came up.",
                    "whole_life_pressure": "Three hours until Williamsburg's 5:00 PM EST (3:00 PM MST) live broadcast.",
                    "sensory_perceptions": {
                        "sight": "Trays of unhanded matte-black biometric wristbands glittering uselessly on warm travertine.",
                        "hearing": "Car doors slamming as prospects leave the Scottsdale parking lot.",
                        "touch_and_kinesthetics": "Warm March sun across his charcoal coat shoulders.",
                        "smell": "Dust, heated stone, and faint eucalyptus from Meridian's lobby.",
                        "taste": "Dry desert air.",
                    },
                    "triggered_memories": ["Beat 60 watching Greg Halvorsen slide a $45,000 check across Ray's counter calling twelve chairs a hobby."],
                    "emotions": {"surface_emotion": "quiet_unsentimental_clarity", "hidden_underlying_emotion": "deep_relief_that_kyle_kept_his_word_intact"},
                    "needs": ["Watch Williamsburg's 5:00 PM EST permit vote cleanly and prepare for Tuesday's federal oath"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_greg_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Total collapse of country-club immunity leaving raw, unmoored panic.",
                    "whole_life_pressure": "Commercial landlord demanding patio clearance by noon; Manhattan criminal counsel needed immediately.",
                    "sensory_perceptions": {
                        "sight": "Gallagher's black sedan pulling away past matte-black banners.",
                        "hearing": "Inspector Vega's heels clicking cleanly back down the stone walk.",
                        "touch_and_kinesthetics": "Sweat cooling under cashmere.",
                        "smell": "Car exhaust and expensive cedar oil.",
                        "taste": "Bitter bile.",
                    },
                    "triggered_memories": ["Buying out Dante's old Strip investors for pennies in 2023."],
                    "emotions": {"surface_emotion": "cornered_abandoned_shock", "hidden_underlying_emotion": "cold_terror_of_manhattan_indictment"},
                    "needs": ["Retain Manhattan criminal defense counsel immediately"],
                    "intentions": "Call his personal lawyer before NY prosecutors freeze his accounts.",
                    "internal_monologue": "Brent left me standing on the concrete in ten seconds flat. One email at eleven-fourteen and Deborah Lin handed my name to the Manhattan DA.",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet neighborhood pride after surviving January's padlock and February's glossy siege.",
                    "whole_life_pressure": "Second batch of Guatemalan roast waiting in his drum five blocks south.",
                    "sensory_perceptions": {
                        "sight": "Evan Prieto pocketing his phone with a calm grin.",
                        "hearing": "Scottsdale Road traffic rolling smoothly past.",
                        "touch_and_kinesthetics": "Worn cotton apron pockets.",
                        "smell": "Desert creosote and fresh asphalt.",
                        "taste": "Plain morning air.",
                    },
                    "triggered_memories": ["Judge Okafor cutting his padlock open in January while twelve regulars stood behind him."],
                    "emotions": {"surface_emotion": "gruff_unsentimental_satisfaction", "hidden_underlying_emotion": "steady_gratitude_for_roman_and_kyle"},
                    "needs": ["Get back to his roaster and tune in for Brooklyn at 3:00 PM MST"],
                    "intentions": "Walk back five blocks with Roman and Evan.",
                    "internal_monologue": "Twelve chairs beat twenty thousand square feet of black marble without breaking one kid's word. Back to work.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_trevor_omalley",
                    "entity_type": "human",
                    "unconscious_effects": "Nervous energy crystallizing into calm Brooklyn resolve.",
                    "whole_life_pressure": "Taking half a day off from his actuarial desk; reviewing his 3-minute civic statement.",
                    "sensory_perceptions": {"sight": "Notarized packet resting beside his coffee cup in Greenpoint.", "hearing": "Subway rumble beneath Manhattan Avenue.", "touch_and_kinesthetics": "Crisp collar of his navy button-down.", "smell": "Light snow melting on the sill.", "taste": "Diner tea."},
                    "triggered_memories": ["Sliding Gallagher's unsigned NDA back across Bedford Avenue marble."],
                    "emotions": {"surface_emotion": "steady_focused_nerves", "hidden_underlying_emotion": "proud_civic_ownership"},
                    "needs": ["Deliver clean, indisputable testimony at 5:00 PM EST"],
                    "intentions": "Meet his girlfriend and two fellow former Meridian members outside Williamsburg Civic Hall at 4:30 PM.",
                    "internal_monologue": "Celia Vargas gets Schedule D at one o'clock. At five o'clock Brooklyn sees the whole trap in daylight.",
                    "offscreen_activity": "Finalizes his 5:00 PM Williamsburg Civic Hall testimony alongside two fellow former Meridian members.",
                },
            ],
        },
        "screenplay_beat": {"script": s180},
        "player_handoff": {
            "active_dilemma": "Arizona AG halted Meridian's Scottsdale opening and voided pre-March-1 illegal gags under A.R.S. 44-1797 as Gallagher abandoned Halvorsen publicly to chase Brooklyn's 5:00 PM EST permit vote.",
            "prompt": "Six hours later at 3:10 PM MST (5:10 PM EST), watch Williamsburg Civic Hall's live municipal broadcast beside Ray, Marcus, Evan, and Kyle as Schedule D and Trevor O'Malley take the floor.",
        },
    }
    beats.append((p180, b180))

    return beats


def _build_beats_181_184() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 181: Five O'Clock on North Sixth
    # (Mon Mar 1, 2027, 3:10 PM MST / 5:10 PM EST / 22:10 UTC - Scottsdale Roastery Broadcast)
    # =========================================================================
    p181 = (
        "Five hours and fifty-five minutes later at Monday, March 1 at 3:10 PM MST (5:10 PM EST, 22:10 UTC), afternoon desert sun falls across twelve folding chairs inside Ray Mendoza's Scottsdale roastery as Ray, Marcus, Evan Prieto, and quiet Kyle gather around my laptop watching the live public municipal webcast of Williamsburg Civic Hall while Miriam Cho holds crisp audio from Chambers Street. "
        "Two hours ago Wilmington missed zero minutes of Justice Deborah Lin's contempt clock and surrendered countersigned Schedule D proving twenty-two percent Hearth-to-Meridian churn conversion quotas signed by David Lindholm and Greg Halvorsen, and Celia Vargas already entered it onto Brooklyn's public record right behind Trevor O'Malley's podium while Hannah Cole and Samira Patel sit visibly behind the press rope taking notes. "
        "Watching Interim CEO Brent Gallagher dial onto Brooklyn's remote screen trying one final slick 'reformed charter' pitch right before the seven-member board calls the roll, I keep my voice dry and direct on Miriam's line: "
        "\"Watch Brent Gallagher try smiling past countersigned Schedule D on a public Brooklyn webcast, Miriam, because there is no corporate charter on Earth that washes off a twenty-two percent Hearth-to-Meridian churn quota signed in ink by David Lindholm. "
        "Trevor O'Malley just stood up at that North Sixth microphone with his own neighbors behind him, zero Vegas fixer needed, and put New York General Business Law Six-Oh-One straight beside Schedule D. "
        "Call the board roll cleanly for us, Miriam, and tell me straight what happens to Alder Growth Ventures' six-million-dollar convertible note the second Williamsburg stamps its vote.\""
    )
    s181 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - AFTERNOON",
        "",
        "RAY MENDOZA, MARCUS, EVAN PRIETO, and KYLE watch Williamsburg Civic Hall live on Roman's laptop as MIRIAM CHO (V.O.) connects.",
        "",
        "ROMAN",
        "Watch Brent Gallagher try smiling past countersigned Schedule D on a public Brooklyn webcast, Miriam, because there is no corporate charter on Earth that washes off a twenty-two percent Hearth-to-Meridian churn quota signed in ink by David Lindholm. Trevor O'Malley just stood up at that North Sixth microphone with his own neighbors behind him, zero Vegas fixer needed, and put New York General Business Law Six-Oh-One straight beside Schedule D. Call the board roll cleanly for us, Miriam, and tell me straight what happens to Alder Growth Ventures' six-million-dollar convertible note the second Williamsburg stamps its vote.",
        "",
        "On screen, TREVOR O'MALLEY finishes beside HANNAH and SAMIRA PATEL's press row.",
        "",
        "TREVOR O'MALLEY (ON SCREEN)",
        "Board Chair, you now hold countersigned Schedule D from New York's Attorney General proving Meridian isn't a neighborhood men's club; it is an algorithmic conversion funnel built to trap lonely men inside a four-thousand-two-hundred-dollar biometric exit lock. Brooklyn doesn't need twelve cities of that. Thank you for my three minutes. "
        + sc("M", "person_or_agent", "npc_trevor_omalley", 75, {"emotional": "steady_focused_nerves -> quiet_civic_triumph", "social_relational": "leads_brooklyn_residents_cleanly_to_permanent_permit_denial"}, "Trevor delivers grounded Brooklyn civic testimony placing Schedule D and NY GBL 601 on the record"),
        "",
        "The Board Chair bangs the gavel sharply over BRENT GALLAGHER's remote tile.",
        "",
        "MIRIAM CHO (V.O.)",
        "There is the roll call, Roman! Seven to zero unanimous permanent denial of Meridian's Williamsburg permit, plus Celia Vargas just stamped formal NY AG consumer orders voiding Clause Nine-B's biometric exit lock and coercive non-disparagement clauses statewide! "
        + sc("N", "rule_or_effect", "trg_s3_biometric_cancellation_trap", 100, {"activation_status": "expired", "intensity_level": "voided_by_ny_ag_and_az_ag_statutory_orders"}, "Twin NY AG and AZ AG statutory orders permanently void Clause 9-B biometric exit locks and illegal consumer gags", trigger_id="trg_s3_biometric_cancellation_trap"),
        "",
        "MIRIAM CHO (V.O.)",
        "Even bigger: with Williamsburg denied seven-zero, Scottsdale halted under Arizona docket A-Z-C-P-twenty-seven-zero-four-one-nine, Schedule D unsealed in ink, and Halvorsen under criminal referral, Alder Growth Ventures LLC's six-million-dollar convertible note just tripped mandatory default unwind! The shadow acquisition is dead before Tuesday noon! "
        + sc("N", "rule_or_effect", "trg_s3_convertible_note_shadow_merger", 100, {"activation_status": "expired", "intensity_level": "shadow_merger_covenants_broken_6m_note_unwound"}, "Brooklyn 7-0 permit denial and Scottsdale freeze kill closing covenants on Alder Growth Ventures' $6M convertible note", trigger_id="trg_s3_convertible_note_shadow_merger"),
        "",
        "BRENT GALLAGHER (ON SCREEN)",
        "Madam Chair, Meridian reserves all appellate remedies under New York municipal law, and I have no further comment regarding Mr. Halvorsen's personal filings!",
        "",
        "Gallagher kills his screen dead. Marcus exhales a dry laugh.",
        "",
        "MARCUS",
        "Seven to zero in Brooklyn, Scottsdale padlocked by the state, and Brent Gallagher didn't even get to finish his closing slide. Now let's check Arizona's restitution notice for Kyle before we open Tuesday's chairs.",
    ])
    b181 = {
        "turn_metadata": {
            "beat_id": 181,
            "scene_title": "Five O'Clock on North Sixth",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-03-01T22:10:00Z",
            "in_world_day_label": "Monday, Mar 01, 2027 - 3:10 PM MST / 5:10 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 55 minutes",
            "calendar_check": "Advances monotonically +5h55m from Beat 180 (2027-03-01T16:15Z -> 22:10Z = Mon Mar 1, 3:10 PM MST / 5:10 PM EST).",
            "why_cut_here": "Cuts cleanly after Brooklyn's unanimous 7-0 denial kills both Clause 9-B's biometric lock and Alder's $6M shadow acquisition permanently.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Trevor O'Malley and Celia Vargas want Williamsburg Civic Hall to kill Meridian's permit permanently using unsealed Schedule D; Brent Gallagher wants one last procedural survival lifeline.",
                    "what_if_they_fail": "Meridian clears Brooklyn, triggers automatic $6M conversion into a 51% vertical Alder subsidiary, and keeps Clause 9-B alive across 12 cities.",
                    "why_now": "5:00 PM EST Williamsburg permit vote collides with 1:00 PM unsealed Schedule D.",
                },
                "value_charge_flip": "meridian_shadow_merger: imminent_51_percent_conversion -> 7_0_denied_and_unwound",
                "active_opposition_and_clock": "Brent Gallagher's remote appeal threat; Nikhil Rao's Tuesday 10:00 AM PST federal hearing still 19 hours away.",
                "someone_behaves_badly": "Brent Gallagher cuts his remote feed abruptly mid-room the second he loses 7-0, throwing Halvorsen under the bus one last time.",
            },
            "core_problem": "IS: Corporate franchises rely on local boards never seeing out-of-state financing covenants. SHOULD: Putting countersigned Schedule D beside an ordinary Brooklyn resident's honest testimony lets civic daylight finish the job.",
            "pressure_and_dilemma": "Celebrate Brooklyn's 7-0 sweep while knowing Tuesday's federal oath in San Jose and Alder's $15M NY libel suit still stand live.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah and Samira cover Williamsburg strictly behind the press rope on public record."},
                {"trigger_id": "trg_s3_dating_app_algorithm_probe", "status": "firing", "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"], "interaction_or_collision": "Unsealed Schedule D on Brooklyn's public record gives Pacific Monthly overwhelming truth-defense proof against Alder's $15M libel suit."},
                {"trigger_id": "trg_s3_loneliness_franchise_audit", "status": "firing", "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"], "interaction_or_collision": "Brooklyn's 7-0 denial alongside Scottsdale's AZ AG freeze shatters Meridian's 12-city expansion."},
                {"trigger_id": "trg_s3_biometric_cancellation_trap", "status": "expired_explicitly", "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"], "interaction_or_collision": "EXPLICITLY RETIRED: Twin NY AG and AZ AG statutory orders permanently void Clause 9-B's $4,200 biometric exit lock and illegal consumer gags."},
                {"trigger_id": "trg_s3_retention_board_overlap", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"], "interaction_or_collision": "Firewall remains intact until Tuesday's federal oath and Alder's libel suit settle."},
                {"trigger_id": "trg_s3_california_subpoena_attrition", "status": "active_latent", "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Unsealed Schedule D now heads directly into Priya Subramanian's Northern California DTSA defense brief tonight."},
                {"trigger_id": "trg_s3_convertible_note_shadow_merger", "status": "expired_explicitly", "targets": ["pc_roman", "npc_miriam_cho", "npc_celia_vargas", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_david_lindholm", "npc_brent_gallagher"], "interaction_or_collision": "EXPLICITLY RETIRED: Brooklyn's 7-0 denial, Scottsdale's freeze, and unsealed Schedule D break closing covenants and force mandatory unwind of Alder Growth Ventures' $6M note."},
            ],
            "who_knows_what": {
                "npc_trevor_omalley": {
                    "knows": ["Williamsburg denied Meridian 7-0 permanently", "Schedule D is public", "NY AG voided Clause 9-B exit traps statewide"],
                    "falsely_believes": ["Meridian will quietly refund him within a week without standard administrative lag"],
                    "hides": ["Deep personal pride that he stood up for himself and Brooklyn without outsourcing his voice"],
                    "must_not_know": ["About Roman's Tuesday federal oath or Hannah's personal relationship with Roman"],
                    "nested_tom": ["Trevor knows handing the microphone back to Brooklyn residents was the cleanest thing Roman ever did for him."],
                },
                "npc_brent_gallagher": {
                    "knows": ["Williamsburg denied him 7-0", "Scottsdale is frozen", "Sequoia Creek's $6M note is unwinding"],
                    "falsely_believes": ["He can still rebrand cleanly as a turnaround consultant once Meridian liquidates"],
                    "hides": ["Furious mortification losing two coastal flagships in six hours"],
                    "must_not_know": ["That SignalLoom's Feb 24 firmware wipe diff v2.4.1 hits federal court tomorrow"],
                    "nested_tom": ["Gallagher realizes Halvorsen's vanity and Lindholm's 22% quota paper sank his twelve-city empire."],
                },
            },
            "cause_and_effect": "Justice Lin's Beat 178 Schedule D order + Scottsdale's Beat 180 AZ AG freeze -> Because Celia enters Schedule D into Williamsburg right behind Trevor O'Malley, Brooklyn votes 7-0 to deny Meridian permanently, retiring both Clause 9-B and the $6M shadow merger -> Only San Jose's Tuesday federal reckoning remains.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_trevor_omalley",
                    "obvious_cliche_reaction": "Gives a tearful movie speech thanking Roman from the Brooklyn podium.",
                    "original_chosen_reaction": "Stays crisp, actuarial, and grounded in three minutes flat ('Brooklyn doesn't need twelve cities of that. Thank you for my three minutes').",
                    "new_light_reframe": "Proves Roman's teaching worked: adult agency never needs a guru.",
                    "voice_fingerprint_check": "Plainspoken Brooklyn actuary cadence ('Thank you for my three minutes').",
                },
                {
                    "character_id": "npc_brent_gallagher",
                    "obvious_cliche_reaction": "Curses furiously on the municipal Zoom feed.",
                    "original_chosen_reaction": "Reserves appellate remedies in clipped PR-speak, disowns Halvorsen again, and kills his camera tile.",
                    "new_light_reframe": "True corporate polish all the way down the drain.",
                    "voice_fingerprint_check": "Crisp executive evasion ('reserves all appellate remedies', 'Mr. Halvorsen's personal filings').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Trevor own that Brooklyn podium without him confirms his whole craft thesis more cleanly than any victory speech.",
                    "whole_life_pressure": "19 hours until Tuesday 10:00 AM PST federal oath; Kyle sitting quietly two feet away waiting for Arizona's written notice.",
                    "sensory_perceptions": {
                        "sight": "Trevor shaking hands with his girlfriend in row two on Roman's glowing laptop.",
                        "hearing": "Wooden gavel smack echoing faintly through webcast speakers over Ray's espresso grinder.",
                        "touch_and_kinesthetics": "Warm steel chair back under Roman's palm.",
                        "smell": "Freshly pulled espresso and warm cardboard sleeves.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 135 first meeting Trevor O'Malley exhausted and cornered in Greenpoint with a failing wrist band."],
                    "emotions": {"surface_emotion": "quiet_grounded_satisfaction", "hidden_underlying_emotion": "deep_pride_in_trevor_and_hannah"},
                    "needs": ["Confirm Kyle's statutory release cleanly and prepare for Nikhil Rao tomorrow morning"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcus",
                    "entity_type": "human",
                    "unconscious_effects": "Exhaling weeks of tight CPA anger at watching $6M bully a strip-mall room.",
                    "whole_life_pressure": "March tax season prep starting next week at his own Phoenix accounting desk.",
                    "sensory_perceptions": {
                        "sight": "Gallagher's Zoom box snapping black.",
                        "hearing": "Ray's quiet chuckle beside the burlap sacks.",
                        "touch_and_kinesthetics": "Ballpoint pen twirling loose between his fingers.",
                        "smell": "Dark Guatemalan coffee.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 12 snapping his binder shut on Dante Morales in Suite 1408."],
                    "emotions": {"surface_emotion": "dry_relieved_amusement", "hidden_underlying_emotion": "steady_loyalty_to_the_twelve_chairs"},
                    "needs": ["Verify Kyle's Arizona restitution bulletin and lock Tuesday's roster"],
                    "intentions": "Pull up Arizona AG's public consumer-restitution bulletin for Kyle.",
                    "internal_monologue": "Seven-zero in Brooklyn, Scottsdale halted by the state, and we didn't touch a single penny of outside capital.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nikhil_rao",
                    "entity_type": "human",
                    "unconscious_effects": "Cold professional fury watching Meridian's collapse undermine his California case.",
                    "whole_life_pressure": "Alder's General Counsel demanding a salvage strategy before 9:00 PM PST.",
                    "sensory_perceptions": {"sight": "Williamsburg 7-0 headline flashing across his Menlo Park monitor.", "hearing": "Rain tapping Sand Hill Road glass.", "touch_and_kinesthetics": "Cool fountain pen over a yellow legal pad.", "smell": "Lemon verbena hand soap.", "taste": "Green tea."},
                    "triggered_memories": ["Winning a brutal 2024 trade-secret injunction by impeaching a star witness's personal credibility on cross."],
                    "emotions": {"surface_emotion": "silky_unruffled_focus", "hidden_underlying_emotion": "sharp_urgency_to_break_roman_under_oath_tomorrow"},
                    "needs": ["File an emergency midnight San Jose brief targeting Roman's Feb 18-25 metadata and Season 1 Rio quote"],
                    "intentions": "Draft a razor impeachment sequence for Tuesday 10:00 AM PST aiming squarely at Roman's Vegas past.",
                    "internal_monologue": "Halvorsen handed New York Schedule D on a platter. Fine. Tomorrow at ten Pacific I put Roman Halek's own March twenty twenty-four Rio confession and his Brooklyn phone logs on a federal screen and see if his saintly composure survives.",
                    "offscreen_activity": "Drafts an emergency pre-hearing San Jose impeachment brief attaching Roman's Season 1 Pacific Monthly Rio quote and Feb 18-25 call logs.",
                },
            ],
        },
        "screenplay_beat": {"script": s181},
        "player_handoff": {
            "active_dilemma": "Williamsburg denied Meridian 7-0 permanently, retiring both Clause 9-B and Alder's $6M shadow merger cleanly.",
            "prompt": "Three hours and twenty minutes later Monday evening inside Ray's roastery, confirm Arizona's statutory release for Kyle and retire the franchise threat before Miriam's urgent San Jose alert hits.",
        },
    }
    beats.append((p181, b181))

    # =========================================================================
    # BEAT 182: Twelve Chairs, Zero Gag
    # (Mon Mar 1, 2027, 6:30 PM MST / 8:30 PM EST / Tue 01:30 UTC - Scottsdale Roastery)
    # =========================================================================
    p182 = (
        "Three hours and twenty minutes later at Monday, March 1 at 6:30 PM MST (8:30 PM EST, Tuesday 01:30 UTC), warm evening tungsten glows over twelve neatly arranged folding chairs inside Ray Mendoza's Scottsdale roastery after closing as Marcus sets a printed Arizona Attorney General consumer-restitution bulletin beside Kyle's coffee mug and Ray prints our paid Tuesday twelve-chair roster beside my clean five-thousand-five-hundred-nineteen-dollar checking ledger. "
        "Kyle sits straight beside the cedar counter holding the official state notice confirming Meridian's pre-March-1 Scottsdale non-disparagement clauses are statutorily void under Arizona Revised Statutes Forty-Four-Seventeen-Ninety-Seven, with a realistic sixty-to-ninety-day administrative restitution claim queue and zero instant windfall. "
        "Looking calmly at Kyle, Marcus, Ray, and Evan before my phone buzzes with Miriam Cho's Monday night San Jose alert, I keep the room completely grounded in ordinary truth: "
        "\"Read line four of that state notice one more time, Kyle, because you earned every syllable of it the hard way: you kept your signed ten-thousand-dollar word one hundred percent unbroken while your Mesa Credit Union truck loan closed clean, and the State of Arizona itself just voided Brent Gallagher's illegal gag clause without you bending an inch. "
        "Do not spend that statutory refund before sixty or ninety days pass, because state restitution checks move slow and Ray still remembers eating forty-two hundred bucks in January. "
        "Still, Meridian's twelve-city billboard blitz is dead, my earned Stripe tuition cleared clean, and twelve folding chairs at two seventy-five are still standing. "
        "Now tell me straight how you feel holding that notice, Kyle, before I answer whatever midnight curveball Miriam Cho just texted from New York.\""
    )
    s182 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - EVENING",
        "",
        "Warm tungsten lights twelve folding chairs. KYLE reads Arizona's stamped consumer-restitution notice beside MARCUS, RAY MENDOZA, and EVAN PRIETO as Roman's phone buzzes on cedar.",
        "",
        "ROMAN",
        "Read line four of that state notice one more time, Kyle, because you earned every syllable of it the hard way: you kept your signed ten-thousand-dollar word one hundred percent unbroken while your Mesa Credit Union truck loan closed clean, and the State of Arizona itself just voided Brent Gallagher's illegal gag clause without you bending an inch. Do not spend that statutory refund before sixty or ninety days pass, because state restitution checks move slow and Ray still remembers eating forty-two hundred bucks in January. Still, Meridian's twelve-city billboard blitz is dead, my earned Stripe tuition cleared clean, and twelve folding chairs at two seventy-five are still standing. Now tell me straight how you feel holding that notice, Kyle, before I answer whatever midnight curveball Miriam Cho just texted from New York. "
        + sc("N", "rule_or_effect", "trg_s3_loneliness_franchise_audit", 100, {"activation_status": "expired", "intensity_level": "meridian_12_city_franchise_collapsed_12_chairs_solvent"}, "Meridian's 12-city biometric wellness franchise collapses across Scottsdale and Brooklyn while Roman's 12-chair studio stands solvent", trigger_id="trg_s3_loneliness_franchise_audit"),
        "",
        "Kyle folds the state bulletin crisply into his jacket pocket, calm and unashamed.",
        "",
        "KYLE",
        "Feels like owning my own name again, Roman. I kept my word on the paper I signed, my pickup route cleared Friday without a scratch, and if Arizona mails back part of my fourteen hundred bucks by June, great. Either way, I already told my brother Gavin in Denver that your twelve-chair room doesn't sell wristbands or miracles; it just teaches a guy how to stop hiding behind his shoes. "
        + sc("M", "person_or_agent", "npc_kyle", 50, {"emotional": "quiet_steady_dignity -> grounded_unbought_pride", "knowledge_gained": "az_ag_statutorily_voided_pre_march_1_meridian_gag_under_ars_44_1797"}, "Kyle receives lawful Arizona statutory release cleanly without ever breaching his signed NDA"),
        "",
        "EVAN PRIETO",
        "And their Scottsdale commercial landlord already had a crew rolling up those twenty-thousand-dollar matte-black banners twenty minutes ago, Roman! Five blocks north of Ray's shop is an empty glass box again.",
        "",
        "RAY MENDOZA",
        "Good riddance. Twelve paid names are inked on tomorrow night's clipboard, Marcus balanced the coffee ledger, and nobody owes a venture fund one dime. Now pick up your lawyer's text, kid, because your phone just lit up twice.",
        "",
        "Roman tilts his phone toward the warm bulb. An urgent alert glows from MIRIAM CHO (TEXT).",
        "",
        "MIRIAM CHO (TEXT)",
        "URGENT: Nikhil Rao just filed an emergency pre-hearing San Jose impeachment brief at 8:28 PM EST attaching your Season 1 Pacific Monthly March 2024 Rio confession alongside your Feb 18-25 call logs! He plans to ambush your credibility under federal oath at 10 AM PST tomorrow to rescue Priya's $2.4M injunction AND Alder's $15M NY libel suit. War-room video call 9:10 PM MST sharp with Dennis and Maya.",
    ])
    b182 = {
        "turn_metadata": {
            "beat_id": 182,
            "scene_title": "Twelve Chairs, Zero Gag",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-03-02T01:30:00Z",
            "in_world_day_label": "Monday, Mar 01, 2027 - 6:30 PM MST / 8:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 20 minutes",
            "calendar_check": "Advances monotonically +3h20m from Beat 181 (2027-03-01T22:10Z -> 2027-03-02T01:30Z = Mon Mar 1, 6:30 PM MST / 8:30 PM EST).",
            "why_cut_here": "Cuts cleanly after retiring the franchise threat and delivering Kyle's lawful statutory freedom, right as Nikhil Rao fires his midnight impeachment ambush using Roman's own Season 1 Rio confession.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Kyle and Ray to close the Scottsdale chapter cleanly with zero romantic illusions; Nikhil Rao wants to use Roman's own Season 1 Rio sin to blow up Tuesday's federal oath.",
                    "what_if_they_fail": "Rao impeaches Roman's honesty under federal oath tomorrow morning, wounding both Priya's $2.4M DTSA immunity and Pacific Monthly's $15M libel defense.",
                    "why_now": "Rao just filed his emergency San Jose impeachment brief fourteen hours before 10:00 AM PST.",
                },
                "value_charge_flip": "scottsdale_relief: franchise_defeated -> season_1_ghost_weaponized_in_federal_court",
                "active_opposition_and_clock": "Nikhil Rao's emergency impeachment brief targeting Roman's March 2024 Rio confession; Tuesday 10:00 AM PST federal oath.",
                "someone_behaves_badly": "Nikhil Rao digs straight into Roman's Season 1 magazine confession at 8:28 PM EST to smear his integrity before a federal magistrate.",
            },
            "core_problem": "IS: Defeating Meridian in Scottsdale and Brooklyn cannot erase Roman's own documented 2024 Vegas past when a ruthless Menlo Park litigator puts it under a federal magistrate's lamp. SHOULD: Owning old sins without armor is the only shield that holds under federal oath.",
            "pressure_and_dilemma": "Face Tuesday's federal cross-examination knowing Rao will try provoking Roman's pride using his own published words.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Rao targets Roman's Feb 18-25 calls with Hannah alongside his Season 1 quote to link West 23rd Street to San Jose."},
                {"trigger_id": "trg_s3_dating_app_algorithm_probe", "status": "firing", "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"], "interaction_or_collision": "Alder's $15M NY defamation suit hinges on whether Rao can extract one damaging line from Roman tomorrow."},
                {"trigger_id": "trg_s3_loneliness_franchise_audit", "status": "expired_explicitly", "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"], "interaction_or_collision": "EXPLICITLY RETIRED: Meridian's Scottsdale banners are rolled up and its 12-city biometric wellness franchise collapses while Ray's roastery and Roman's 12 chairs remain solvent."},
                {"trigger_id": "trg_s3_retention_board_overlap", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"], "interaction_or_collision": "Rao's impeachment brief collides directly with Tuesday's federal hearing and West 23rd's libel docket."},
                {"trigger_id": "trg_s3_california_subpoena_attrition", "status": "firing", "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Rao escalates ahead of 10:00 AM PST by filing Roman's Season 1 Pacific Monthly Rio quote as an impeachment exhibit."},
            ],
            "who_knows_what": {
                "npc_kyle": {
                    "knows": ["Arizona AG voided Meridian's pre-March-1 gag under A.R.S. 44-1797", "He kept his word 100% until lawful state invalidation", "Restitution checks take 60-90 days"],
                    "falsely_believes": ["Roman's legal battle is completely finished tonight"],
                    "hides": ["Quiet lasting gratitude that Roman protected his truck loan and dignity"],
                    "must_not_know": ["About Nikhil Rao's midnight impeachment brief or Tuesday's San Jose deposition"],
                    "nested_tom": ["Kyle knows Gavin was right to trust Roman's rebuilt twelve-chair studio."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Meridian's Scottsdale banners came down", "Twelve paid chairs are booked for Tuesday", "Miriam just sent an urgent alert for tomorrow"],
                    "falsely_believes": ["Tuesday's video deposition is routine paperwork"],
                    "hides": ["Warm quiet pride watching Kyle stand taller than he did in January"],
                    "must_not_know": ["About Alder's $250k insurer hit on West 23rd Street"],
                    "nested_tom": ["Ray knows Roman won't run from whatever California throws at him tomorrow."],
                },
            },
            "cause_and_effect": "Scottsdale's Beat 180 AZ AG order + Brooklyn's Beat 181 7-0 denial -> Because Meridian's franchise collapses and Kyle receives lawful statutory freedom without breaking his NDA, Nikhil Rao pivots desperately to impeaching Roman's own Season 1 Vegas past tomorrow morning -> Roman heads home for a 9:10 PM MST war-room prep.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kyle",
                    "obvious_cliche_reaction": "Rips up his contract dramatically and shouts triumphantly.",
                    "original_chosen_reaction": "Folds the state notice crisply into his jacket, stays realistic about waiting until June for any refund, and mentions telling Gavin honestly what the room really is.",
                    "new_light_reframe": "Honors working-class adult sobriety and completes Gavin's Beat 13->59->65->182 referral thread.",
                    "voice_fingerprint_check": "Plain Arizona tradesman cadence ('my pickup route cleared Friday without a scratch', 'stop hiding behind his shoes').",
                },
                {
                    "character_id": "npc_evan_prieto",
                    "obvious_cliche_reaction": "Brags about being a hero investigator.",
                    "original_chosen_reaction": "Casually reports watching the landlord's crew roll up Meridian's $20k black banners twenty minutes ago.",
                    "new_light_reframe": "Grounds victory in concrete neighborhood sightlines.",
                    "voice_fingerprint_check": "Practical Mesa HVAC estimator cadence ('an empty glass box again').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing his March 2024 Rio confession dragged into federal court stings cleanly, reminding him why stripping away Vegas armor in Season 1 mattered.",
                    "whole_life_pressure": "9:10 PM MST prep call with Miriam, Dennis, and Maya; 10:00 AM PST federal oath tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Miriam's lit text glowing beside twelve neatly aligned steel folding chairs.",
                        "hearing": "Ray clicking off the espresso boiler steam valve.",
                        "touch_and_kinesthetics": "Cool smooth phone glass in his palm.",
                        "smell": "Warm roasted Guatemalan beans and clean concrete.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 13 sitting in the Vegas penthouse owning March 2024 straight into Hannah's red-lit recorder."],
                    "emotions": {"surface_emotion": "calm_unsurprised_resolve", "hidden_underlying_emotion": "cold_clarity_ready_to_face_own_past_under_oath"},
                    "needs": ["Prepare exact federal testimony and verify SignalLoom v2.4.1 & Schedule D filings with Miriam, Dennis, and Maya"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_kyle",
                    "entity_type": "human",
                    "unconscious_effects": "Relief settling quietly in his shoulders now that his word and his truck both survived intact.",
                    "whole_life_pressure": "Early 5:30 AM Mesa hauling shift tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Printed Arizona Attorney General seal folded inside his jacket pocket.",
                        "hearing": "Marcus closing his ledger notebook.",
                        "touch_and_kinesthetics": "Warm ceramic mug handle.",
                        "smell": "Dark coffee and dry desert evening air.",
                        "taste": "Sweetened drip coffee.",
                    },
                    "triggered_memories": ["Calling Gavin in Denver after his first unscripted Tuesday night."],
                    "emotions": {"surface_emotion": "grounded_unbought_pride", "hidden_underlying_emotion": "quiet_respect_for_roman_and_marcus"},
                    "needs": ["Get home for his 5:30 AM hauling shift and keep showing up Tuesday nights"],
                    "intentions": "Say good night to Ray and drive his financed pickup home.",
                    "internal_monologue": "Kept my word, kept my truck, and the state threw their rotten clause in the trash anyway. Good room to keep sitting in.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_maya",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce protective focus making sure Priya's counsel holds bulletproof binary timestamps.",
                    "whole_life_pressure": "Preparing her April Sunnyvale lab hardware spec sheets alongside tonight's federal affidavit.",
                    "sensory_perceptions": {"sight": "Two independent SHA-256 timestamp receipts verifying SignalLoom v2.4.1.", "hearing": "Dennis typing his declaration appendix.", "touch_and_kinesthetics": "Warm knitted cuffs over her laptop palm rest.", "smell": "Ginger tea.", "taste": "Warm ginger."},
                    "triggered_memories": ["Beat 114 watching Rafael Solis's 2:14 AM Strip wipe implode on Nadia Osei's public record."],
                    "emotions": {"surface_emotion": "focused_engineering_steel", "hidden_underlying_emotion": "quiet_determination_to_protect_priya"},
                    "needs": ["Confirm California co-counsel Daniel Ortiz filed the v2.4.1 binary diff and Schedule D before midnight"],
                    "intentions": "Join Roman and Miriam's 9:10 PM MST war-room bridge.",
                    "internal_monologue": "Rao wants to talk about a two-year-old Vegas magazine article while SignalLoom silently wiped MRD-RET ten hours after our FCC call? Let's see which exhibit Judge Takahashi actually reads.",
                    "offscreen_activity": "Uploads signed SHA-256 checksum affidavits of SignalLoom v2.4.1 to California co-counsel Daniel Ortiz.",
                },
            ],
        },
        "screenplay_beat": {"script": s182},
        "player_handoff": {
            "active_dilemma": "Meridian's franchise is finished and Kyle is lawfully freed without breaching his NDA, yet Nikhil Rao just filed Roman's Season 1 Rio confession and Feb 18-25 phone logs for tomorrow's 10:00 AM PST federal oath.",
            "prompt": "Two hours and forty minutes later at 9:10 PM MST, run final federal deposition prep from your Phoenix kitchen with Miriam Cho, Dennis, and Maya.",
        },
    }
    beats.append((p182, b182))

    # =========================================================================
    # BEAT 183: Twelve Hours Until San Jose
    # (Mon Mar 1, 2027, 9:10 PM MST / 11:10 PM EST / Tue 04:10 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p183 = (
        "Two hours and forty minutes later at Monday, March 1 at 9:10 PM MST (11:10 PM EST, 8:10 PM PST, Tuesday 04:10 UTC), low lamp light pools across my plain Phoenix kitchen table where my tabbed Tuesday federal deposition binder lies open beside Arthur Glick's printed institutional call-log verification sheet. "
        "On laptop split-screen connect Miriam Cho crisp from Chambers Street, her frosted side-room screen still sealed completely shut, alongside Dennis and Maya in San Jose reviewing the newly filed California federal docket. "
        "Looking squarely at Nikhil Rao's printed impeachment exhibit quoting my own March twenty twenty-four Rio confession from Pacific Monthly without flinching a millimeter, I set my ringless left hand flat beside the page and cut straight to Tuesday morning: "
        "\"I already read Rao's impeachment exhibit twice, Miriam, and I am not losing thirty seconds of sleep over my own March twenty twenty-four Rio quote being read into a federal courtroom. "
        "I owned that rigged booth out loud in Vegas four months ago and I will own it cleanly in two sentences under federal oath tomorrow without taking Rao's bait. "
        "Give me the exact Northern District of California ECF docket status strictly off public filings: did Priya Subramanian's California counsel attach Justice Deborah Lin's unsealed Schedule D and Maya's SignalLoom version two-point-four-point-one firmware wipe diff ahead of ten a.m. Pacific, and what exact trap is Rao setting inside my ninety-minute clock?\""
    )
    s183 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - NIGHT",
        "",
        "Low amber light crosses Roman's deposition binder and Arthur Glick's log sheet. On split screen: MIRIAM CHO in Manhattan, DENNIS and MAYA in San Jose.",
        "",
        "ROMAN",
        "I already read Rao's impeachment exhibit twice, Miriam, and I am not losing thirty seconds of sleep over my own March twenty twenty-four Rio quote being read into a federal courtroom. I owned that rigged booth out loud in Vegas four months ago and I will own it cleanly in two sentences under federal oath tomorrow without taking Rao's bait. Give me the exact Northern District of California ECF docket status strictly off public filings: did Priya Subramanian's California counsel attach Justice Deborah Lin's unsealed Schedule D and Maya's SignalLoom version two-point-four-point-one firmware wipe diff ahead of ten a.m. Pacific, and what exact trap is Rao setting inside my ninety-minute clock?",
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Strictly off public Northern California ECF, Roman: Priya's California lead counsel Daniel Ortiz just stamped her supplemental reply twenty minutes ago attaching TWO nuclear public exhibits! Exhibit A is Justice Deborah Lin's newly unsealed countersigned Schedule D proving David Lindholm signed twenty-two percent Hearth-to-Meridian churn quotas; Exhibit B is Maya and Dennis's dual-timestamped binary diff proving SignalLoom silently stripped M-R-D-R-E-T in firmware patch two-point-four-point-one at eleven-fifty-two p.m. on February twenty-fourth, ten hours after F-C-C-I-D-S-L-M-four-zero-nine hit Menlo Park! "
        + sc("W", "object", "obj_ndca_supplemental_brief", 75, {"spatial_location": "ndca_san_jose_ecf_public_docket", "functional_or_digital_state": "schedule_d_and_v241_firmware_wipe_diff_filed_under_18_usc_1833b"}, "Priya's California counsel files Schedule D and Maya/Dennis's v2.4.1 firmware wipe diff onto public federal docket"),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Now hear Nikhil Rao's exact trap tomorrow at ten Pacific, because he is too smart to fold quietly. He is going to wave your Rio quote first to prick your pride, then flash your February eighteenth through twenty-fifth phone calls with Hannah, hoping you blurt one careless sentence suggesting Priya discussed Retention Horizon Four's private code with you at Broadway instead of strictly seeking independent counsel! Under Eighteen U-S-C Section Eighteen-Thirty-Three-B, confidential disclosure to an attorney is federally immune; chatting proprietary math to a dating coach breaks the shield. Answer short, stay flat, and hand him zero adjectives!",
        "",
        "MAYA (ON SCREEN)",
        "Dennis and I are already sworn in as remote public-record technical declarants right after your ninety minutes wrap, Roman. And for the record, both of my April Sunnyvale retainers wired their deposit milestones today, so Rao cannot touch our lab anymore.",
        "",
        "DENNIS (ON SCREEN)",
        "First night in Las Vegas, Tarek bet you couldn't fly without instruments, Roman. Tomorrow at ten Pacific there are no costumes, no ring, and no scripts on that screen; just four minutes and forty seconds of plain truth on Broadway. Get six hours of real sleep.",
    ])
    b183 = {
        "turn_metadata": {
            "beat_id": 183,
            "scene_title": "Twelve Hours Until San Jose",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-02T04:10:00Z",
            "in_world_day_label": "Monday, Mar 01, 2027 - 9:10 PM MST / 11:10 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 40 minutes",
            "calendar_check": "Advances monotonically +2h40m from Beat 182 (2027-03-02T01:30Z -> 04:10Z = Mon Mar 1, 9:10 PM MST / 11:10 PM EST).",
            "why_cut_here": "Cuts cleanly on Dennis's Beat 1 echo ('fly without instruments') twelve hours before Tuesday 10:00 AM PST federal oath.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants exact legal precision on Priya's DTSA boundary; Miriam wants Roman stripped of ego so Rao cannot bait him into breaking 18 U.S.C. 1833(b).",
                    "what_if_they_fail": "One careless adjective under federal oath voids Priya's DTSA immunity and revives Alder's $15M libel claim.",
                    "why_now": "Twelve hours before Magistrate Judge Carol Takahashi convenes in San Jose.",
                },
                "value_charge_flip": "federal_preparation: defensive_ambush -> surgical_counter_trap_armed",
                "active_opposition_and_clock": "Tuesday 10:00 AM PST remote federal oath and Priya's $2.4M preliminary injunction hearing.",
                "someone_behaves_badly": "Miriam bluntly strips down Roman's ego ('Answer short, stay flat, and hand him zero adjectives!'), refusing to let pride wreck a whistleblower's statutory shield.",
            },
            "core_problem": "IS: Rao's sole surviving win condition is goading Roman's pride on cross-examination into blurring attorney-referral facts with proprietary tech chatter. SHOULD: Utter discipline under oath protects both Priya's statutory shield and Hannah's masthead.",
            "pressure_and_dilemma": "Own March 2024 in federal court without sounding defensive while guarding every syllable of 18 U.S.C. 1833(b).",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Arthur Glick's verified call-log sheet sits ready beside Roman's binder for Tuesday morning."},
                {"trigger_id": "trg_s3_dating_app_algorithm_probe", "status": "firing", "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"], "interaction_or_collision": "Tuesday's federal outcome directly determines whether Alder's $15M NY defamation suit collapses."},
                {"trigger_id": "trg_s3_retention_board_overlap", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"], "interaction_or_collision": "Miriam's frosted-glass screen stays 100% intact; Daniel Ortiz filed Schedule D and v2.4.1 strictly on public ECF."},
                {"trigger_id": "trg_s3_california_subpoena_attrition", "status": "firing", "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Final pre-hearing alignment ahead of Judge Carol Takahashi's 10:00 AM PST courtroom link."},
            ],
            "who_knows_what": {
                "npc_miriam_cho": {
                    "knows": ["Daniel Ortiz filed Schedule D and SignalLoom v2.4.1 diff on public ECF", "Rao plans to bait Roman using his Season 1 Rio quote"],
                    "falsely_believes": ["David Lindholm will avoid appearing on camera tomorrow morning"],
                    "hides": ["Quiet professional admiration that Roman didn't flinch once reading his own 2024 Rio quote"],
                    "must_not_know": ["What Hannah plans to ask Claire about comp time once the suit settles"],
                    "nested_tom": ["Miriam knows Judge Carol Takahashi hates post-litigation technical spoliation more than almost anything in civil procedure."],
                },
                "npc_dennis": {
                    "knows": ["Maya's April Sunnyvale deposit milestones cleared", "His sworn technical declaration on v2.4.1 is stamped on federal ECF"],
                    "falsely_believes": ["Nikhil Rao will try to cross-examine him aggressively too"],
                    "hides": ["Quiet awe realizing how far he has walked since the Vegas lounge bar four months ago"],
                    "must_not_know": ["About Nolan Becker's upcoming streaming documentary pitch"],
                    "nested_tom": ["Dennis knows Maya's steady solidarity saved both their lab and Priya's career."],
                },
            },
            "cause_and_effect": "Rao's Beat 182 midnight impeachment filing -> Because Miriam strips away Roman's impulse to over-explain and Daniel Ortiz files Schedule D plus v2.4.1 onto public ECF, Tuesday's courtroom becomes a precision trap for Alder -> Morning arrives in San Jose.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam_cho",
                    "obvious_cliche_reaction": "Gives a stirring pep talk promising total victory.",
                    "original_chosen_reaction": "Gives harsh, dry trial-lawyer orders ('Answer short, stay flat, and hand him zero adjectives!').",
                    "new_light_reframe": "Authentic federal deposition coaching.",
                    "voice_fingerprint_check": "Crisp former NY AG deputy cadence ('chatting proprietary math to a dating coach breaks the shield').",
                },
                {
                    "character_id": "npc_maya",
                    "obvious_cliche_reaction": "Forgets her earlier business anxiety completely.",
                    "original_chosen_reaction": "Notes calmly that both April Sunnyvale retainers wired deposit milestones today, grounding her real solvency after her permanent $15k Q1 scar.",
                    "new_light_reframe": "Zero amnesia on prior financial costs.",
                    "voice_fingerprint_check": "Dry Silicon Valley lab-owner practicality ('wired their deposit milestones today').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Dennis's Beat 1 reminder lands quietly without nostalgia; he feels completely stripped of performance.",
                    "whole_life_pressure": "Getting six real hours of sleep before putting on his charcoal suit at 10:00 AM MST.",
                    "sensory_perceptions": {
                        "sight": "Three steady faces on his laptop screen beside Arthur Glick's signed log verification.",
                        "hearing": "Quiet desert crickets outside the kitchen screen.",
                        "touch_and_kinesthetics": "Cool smooth kitchen table wood under his ringless left hand.",
                        "smell": "Clean evening air.",
                        "taste": "Plain herbal tea.",
                    },
                    "triggered_memories": ["Beat 1 leaning on the blackjack terrace rail betting Tarek he could fly without instruments."],
                    "emotions": {"surface_emotion": "still_unperformed_clarity", "hidden_underlying_emotion": "steady_gratitude_for_dennis_maya_and_miriam"},
                    "needs": ["Sleep cleanly and hold total composure under federal oath at 10:00 AM PST"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_david_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold corporate denial cracking as ECF notifications chime on his Palo Alto desk.",
                    "whole_life_pressure": "Alder's General Counsel calling an emergency board call for 12:30 PM PST tomorrow.",
                    "sensory_perceptions": {"sight": "Schedule D and SignalLoom v2.4.1 binary diff glowing on his tablet.", "hearing": "Silence inside his Palo Alto glass study.", "touch_and_kinesthetics": "Chilled glass of sparkling water.", "smell": "Clean cedar paneling.", "taste": "Dry mineral water."},
                    "triggered_memories": ["Signing Schedule D in November assuming Delaware SPVs stayed dark forever."],
                    "emotions": {"surface_emotion": "rigid_executive_composure", "hidden_underlying_emotion": "cold_realization_that_alder_board_will_sacrifice_him"},
                    "needs": ["Watch Rao salvage Priya's injunction at 10:00 AM PST tomorrow"],
                    "intentions": "Sit behind Rao's Menlo Park camera tomorrow morning hoping Roman cracks.",
                    "internal_monologue": "SignalLoom's idiot firmware team pushed two-point-four-point-one ten hours after the FCC call without clearing legal. If Takahashi buys that spoliation brief, the board throws me overboard before lunch.",
                    "offscreen_activity": "Reads Daniel Ortiz's supplemental federal ECF filing in Palo Alto ahead of an emergency Alder board call.",
                },
            ],
        },
        "screenplay_beat": {"script": s183},
        "player_handoff": {
            "active_dilemma": "Schedule D and SignalLoom's Feb 24 firmware wipe diff v2.4.1 are stamped on federal ECF twelve hours before Tuesday 10:00 AM PST, while Rao readies his Season 1 Rio impeachment ambush.",
            "prompt": "At Tuesday, March 2 at 10:05 AM PST (11:05 AM MST), sit under federal oath before Magistrate Judge Carol Takahashi as Nikhil Rao attacks your Vegas past and Feb 18-25 phone logs.",
        },
    }
    beats.append((p183, b183))

    # =========================================================================
    # BEAT 184: Under Federal Oath
    # (Tue Mar 2, 2027, 11:05 AM MST / 10:05 AM PST / 1:05 PM EST / 18:05 UTC - Federal Remote Deposition)
    # =========================================================================
    p184 = (
        "Thirteen hours and fifty-five minutes later at Tuesday, March 2, 2027 at 10:05 AM PST (11:05 AM MST, 1:05 PM EST, 18:05 UTC), crisp morning daylight fills my plain Phoenix kitchen as I sit upright in my charcoal suit with no tie and my ringless left hand visible flat on oak before the Northern District of California remote federal courtroom camera. "
        "Magistrate Judge Carol Takahashi (fifty-four, crisp black judicial robe, zero patience for theatrics) presides over the live split-screen hearing from San Jose alongside Miriam Cho defending strictly on Rule Forty-Five scope, Priya Subramanian's California lead counsel Daniel Ortiz, and Sutter and O'Brien partner Nikhil Rao examining from Menlo Park with a rigid David Lindholm seated two feet behind Rao's shoulder. "
        "Right on cue, Rao puts Exhibit One (Saturday's Broadway coffee photo), Exhibit Three (my February eighteenth through twenty-fifth phone metadata showing evening calls with Hannah Cole), and my Season One Pacific Monthly quote admitting March twenty twenty-four's rigged Vegas booth straight onto the shared screen, asking silkily why a federal court should believe an admitted seduction hustler didn't funnel Priya's private code across his girlfriend's desk. "
        "Refusing to flinch, preach, or give Rao one loose adjective, I answer flat, slow, and exact under federal penalty of perjury: "
        "\"Yes, Mr. Rao, that March twenty twenty-four Rio quote is accurate: I staged a paid VIP booth three years ago, I admitted it on the record in Las Vegas last fall without spinning it, and I closed that business permanently. "
        "Now look strictly at your own Exhibits One and Three instead of three-year-old magazine prose. "
        "At one-fifteen p.m. Eastern on February twenty-first, Ms. Subramanian sat across from me on Broadway for four minutes and forty seconds verified by card swipe and subway tap; the moment she indicated she worked at Alder Social Systems, I stopped her from disclosing a single proprietary metric, line of code, or internal file, and handed her solely Ms. Cho's public attorney card so she could consult independent counsel. "
        "Every call on Exhibit Three with Ms. Cole matches Pacific Monthly General Counsel Arthur Glick's contemporaneous disclosure log to the exact second, with zero confidential Alder facts ever spoken or transmitted. "
        "That is my complete sworn testimony.\""
    )
    s184 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - LATE MORNING",
        "",
        "Bright sun hits oak. Roman sits in his charcoal suit, ringless hand flat before the federal Zoom screen: MAGISTRATE JUDGE CAROL TAKAHASHI, 54, MIRIAM CHO, DANIEL ORTIZ, NIKHIL RAO, and stiff DAVID LINDHOLM.",
        "",
        "NIKHIL RAO (ON SCREEN)",
        "Let the record show Exhibit One, Exhibit Three, and the witness's own published admission of staging deceptive booths in Las Vegas! Are you honestly asking this federal court to accept that an admitted professional manipulator met our senior engineer on Broadway, phoned Pacific Monthly's lead reporter that same week, and never once passed a word of Retention Horizon Four across that wall?!",
        "",
        "ROMAN",
        "Yes, Mr. Rao, that March twenty twenty-four Rio quote is accurate: I staged a paid VIP booth three years ago, I admitted it on the record in Las Vegas last fall without spinning it, and I closed that business permanently. Now look strictly at your own Exhibits One and Three instead of three-year-old magazine prose. At one-fifteen p.m. Eastern on February twenty-first, Ms. Subramanian sat across from me on Broadway for four minutes and forty seconds verified by card swipe and subway tap; the moment she indicated she worked at Alder Social Systems, I stopped her from disclosing a single proprietary metric, line of code, or internal file, and handed her solely Ms. Cho's public attorney card so she could consult independent counsel. Every call on Exhibit Three with Ms. Cole matches Pacific Monthly General Counsel Arthur Glick's contemporaneous disclosure log to the exact second, with zero confidential Alder facts ever spoken or transmitted. That is my complete sworn testimony. "
        + sc("W", "person_or_agent", "pc_roman", 75, {"emotional": "still_unperformed_clarity -> rock_solid_sworn_composure", "knowledge_gained": "authenticated_4m40s_broadway_referral_and_arthur_glick_logs_under_federal_oath"}, "Roman owns March 2024 cleanly under federal oath and authenticates Arthur Glick's logs and 18 U.S.C. 1833(b) referral"),
        "",
        "Rao's smooth cadence stalls half a beat; Judge Carol Takahashi taps her pen flat onto her San Jose bench, cutting straight across Rao's follow-up.",
        "",
        "JUDGE CAROL TAKAHASHI (ON SCREEN)",
        "Counselor Rao, your ninety-minute Rule Forty-Five examination has produced zero evidence that Mr. Halek received a single byte of proprietary Alder code, and his testimony corroborates strictly confidential attorney referral under Eighteen U-S-C Section Eighteen-Thirty-Three-B! Do you have any actual documentary contradiction on Exhibit Three, or are you finished relitigating a twenty twenty-four Las Vegas magazine profile? "
        + sc("M", "person_or_agent", "npc_nikhil_rao", 50, {"emotional": "silky_unruffled_focus -> tight_cornered_recalculation", "knowledge_gained": "judge_takahashi_rejected_rio_impeachment_and_credited_18_usc_1833b_referral"}, "Judge Takahashi dismantles Rao's Rio impeachment angle on the live federal record"),
        "",
        "MIRIAM CHO (ON SCREEN)",
        "Objection sustained on scope, Your Honor; Mr. Halek's Rule Forty-Five obligations are satisfied in full, and we request the court proceed directly to Mr. Ortiz's supplemental exhibits on Schedule D and SignalLoom firmware version two-point-four-point-one.",
        "",
        "JUDGE CAROL TAKAHASHI (ON SCREEN)",
        "Stay on mute on the public observation feed, Mr. Halek, while I hear your two San Jose technical declarants and ask Mr. Rao and Mr. Lindholm a very specific question about February twenty-fourth at eleven-fifty-two p.m. Pacific.",
    ])
    b184 = {
        "turn_metadata": {
            "beat_id": 184,
            "scene_title": "Under Federal Oath",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-02T18:05:00Z",
            "in_world_day_label": "Tuesday, Mar 02, 2027 - 10:05 AM PST / 11:05 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 55 minutes",
            "calendar_check": "Advances monotonically +13h55m from Beat 183 (2027-03-02T04:10Z -> 18:05Z = Tue Mar 2, 10:05 AM PST / 11:05 AM MST / 1:05 PM EST).",
            "why_cut_here": "Cuts at peak federal courtroom suspense as Roman defeats Rao's Rio ambush cleanly and Judge Takahashi pivots directly toward Rao and Lindholm on SignalLoom firmware v2.4.1.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nikhil Rao wants to provoke Roman using his 2024 Rio sin into breaking Priya's 18 U.S.C. 1833(b) shield; Roman wants spotless sworn brevity; Judge Takahashi wants hard evidence on Feb 24 at 11:52 PM.",
                    "what_if_they_fail": "Priya loses federal whistleblower immunity and faces a $2.4M injunction.",
                    "why_now": "Live 10:00 AM PST federal remote hearing in San Jose.",
                },
                "value_charge_flip": "cross_examination_power: rao_on_offense -> takahashi_pivoting_on_alder_spoliation",
                "active_opposition_and_clock": "Nikhil Rao & David Lindholm live on federal camera; Priya's $2.4M injunction ruling minutes away.",
                "someone_behaves_badly": "Nikhil Rao tries using Roman's 2024 Vegas honesty as a cudgel to brand him an 'admitted professional manipulator' in front of a federal magistrate.",
            },
            "core_problem": "IS: Corporate litigators assume past shame always makes a witness brittle under oath. SHOULD: Owning your real mistakes without armor strips the prosecutor of every blade.",
            "pressure_and_dilemma": "Absorb public humiliation about March 2024 on a federal transcript without adding one defensive adjective.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman authenticates every Feb 18-25 call cleanly against Arthur Glick's log, immunizing Hannah's desk."},
                {"trigger_id": "trg_s3_dating_app_algorithm_probe", "status": "firing", "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"], "interaction_or_collision": "Zero breach of editorial firewall established under federal penalty of perjury."},
                {"trigger_id": "trg_s3_retention_board_overlap", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"], "interaction_or_collision": "Roman's sworn testimony directly corroborates Priya's strict attorney-referral firewall."},
                {"trigger_id": "trg_s3_california_subpoena_attrition", "status": "firing", "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "Roman clears his 90-minute Rule 45 examination cleanly with zero contempt; Judge Takahashi now turns straight to v2.4.1."},
            ],
            "who_knows_what": {
                "npc_nikhil_rao": {
                    "knows": ["Roman refused to take the Rio bait", "Judge Takahashi credited 18 U.S.C. 1833(b) referral", "Judge Takahashi is about to grill him on Feb 24 at 11:52 PM"],
                    "falsely_believes": ["He can still explain away v2.4.1 as routine SignalLoom security hygiene"],
                    "hides": ["Cold professional shock seeing his best cross-examination weapon bounce off bare honesty"],
                    "must_not_know": ["What Alder's General Counsel is texting David Lindholm right behind his shoulder"],
                    "nested_tom": ["Rao realizes he must protect Sutter & O'Brien's own bar standing if SignalLoom wiped firmware without telling counsel."],
                },
                "npc_david_lindholm": {
                    "knows": ["Rao failed to crack Roman", "Judge Takahashi just named February 24 at 11:52 PM PST in open court"],
                    "falsely_believes": ["Rao will absorb the heat cleanly for Menlo Park"],
                    "hides": ["Glacial panic as his silent phone vibrates in his suit pocket from Alder's board"],
                    "must_not_know": ["That Rao is about to distance Sutter & O'Brien from SignalLoom on the live record"],
                    "nested_tom": ["Lindholm finally sees his twenty-two percent Schedule D signature and v2.4.1 are about to end his career at Alder."],
                },
            },
            "cause_and_effect": "Beat 183 prep + Beat 13 honest ownership of March 2024 -> Because Roman owns Rio flatly and matches Exhibit 3 to Arthur Glick's log, Judge Takahashi shuts down Rao's ambush and pivots straight to SignalLoom's Feb 24 11:52 PM firmware wipe -> Alder's $2.4M injunction walks straight into a judicial buzzsaw.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nikhil_rao",
                    "obvious_cliche_reaction": "Explodes shouting 'Objection!' like a soap opera lawyer.",
                    "original_chosen_reaction": "Stalls half a beat as his sleek cross-examination fails to rattle Roman, instantly recalibrating to save his firm's own ethics skin.",
                    "new_light_reframe": "Real big-firm litigator survival instinct.",
                    "voice_fingerprint_check": "Polished Menlo Park partner cadence ('admitted professional manipulator', 'never once passed a word').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Owning March 2024 in two flat sentences before a federal judge finally drains the last ounce of Vegas shame from his posture.",
                    "whole_life_pressure": "Watching Dennis, Maya, and Daniel Ortiz step onto the federal screen for Priya's $2.4M ruling.",
                    "sensory_perceptions": {
                        "sight": "David Lindholm's rigid shoulders two feet behind Nikhil Rao's camera.",
                        "hearing": "Judge Takahashi's wooden pen tapping crisply on her San Jose bench.",
                        "touch_and_kinesthetics": "Warm sunlit oak under his ringless left palm.",
                        "smell": "Clean morning Phoenix air.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 13 telling Gavin the ugly truth about March 2024 while Hannah's red recorder light glowed."],
                    "emotions": {"surface_emotion": "rock_solid_sworn_composure", "hidden_underlying_emotion": "quiet_completion_of_three_seasons_of_honesty"},
                    "needs": ["Watch Judge Takahashi rule on SignalLoom v2.4.1 and Priya's 18 U.S.C. 1833(b) immunity"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nikhil_rao",
                    "entity_type": "human",
                    "unconscious_effects": "Law-firm self-preservation kicking in as Takahashi names 11:52 PM PST.",
                    "whole_life_pressure": "Protecting Sutter & O'Brien from Rule 37 sanctions.",
                    "sensory_perceptions": {
                        "sight": "Judge Takahashi flipping open Maya's binary hex diff on her San Jose bench.",
                        "hearing": "David Lindholm's phone buzzing muffled twice behind him.",
                        "touch_and_kinesthetics": "Crisp collar suddenly feeling tight.",
                        "smell": "Subtle citrus cologne.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Seeing Bradford Keene's Delaware Rule 11 bar referral in the legal press last month."],
                    "emotions": {"surface_emotion": "tight_cornered_recalculation", "hidden_underlying_emotion": "cold_fury_at_signalloom_for_pushing_v241_without_telling_counsel"},
                    "needs": ["Insulate Sutter & O'Brien from spoliation sanctions immediately"],
                    "intentions": "State plainly on the record that outside counsel had no prior notice of firmware build v2.4.1.",
                    "internal_monologue": "I am not ending up like Bradford Keene over a rogue Menlo Park firmware push. If Takahashi raises Rule Thirty-Seven, Sutter and O'Brien steps cleanly off the blast radius.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Holding steady beside Daniel Ortiz in San Jose courtroom 4 while listening to Roman protect her statutory shield cleanly.",
                    "whole_life_pressure": "Alder already deactivated her Sunnyvale badge and froze her final paycheck pending hearing.",
                    "sensory_perceptions": {"sight": "Wood paneling of San Jose federal courtroom 4.", "hearing": "Roman's calm voice over courtroom speakers.", "touch_and_kinesthetics": "Hands folded steady over her dark blazer.", "smell": "Polished oak benches.", "taste": "Mint water."},
                    "triggered_memories": ["Beat 141 deciding in four minutes on Broadway to take Miriam Cho's card cleanly."],
                    "emotions": {"surface_emotion": "still_composed_dignity", "hidden_underlying_emotion": "fierce_gratitude_that_roman_held_every_word_exact"},
                    "needs": ["Hear Judge Takahashi uphold 18 U.S.C. 1833(b) and deny Alder's $2.4M injunction"],
                    "intentions": "Wait beside Daniel Ortiz as Maya and Dennis authenticate v2.4.1.",
                    "internal_monologue": "He didn't embellish a single second. Four minutes and forty seconds, attorney card only. Now let's see David Lindholm explain two-point-four-point-one.",
                    "offscreen_activity": "Sits beside counsel Daniel Ortiz in San Jose courtroom 4 awaiting Judge Takahashi's ruling on her $2.4M DTSA immunity defense.",
                },
            ],
        },
        "screenplay_beat": {"script": s184},
        "player_handoff": {
            "active_dilemma": "Roman defeated Nikhil Rao's Rio impeachment cleanly under federal oath, corroborating Priya's 18 U.S.C. 1833(b) shield as Judge Takahashi turns directly onto SignalLoom's Feb 24 11:52 PM firmware wipe.",
            "prompt": "Seventy minutes later at 11:15 AM PST (12:15 PM MST), stay on the federal courtroom link as Dennis and Maya authenticate v2.4.1 and Judge Carol Takahashi delivers her ruling.",
        },
    }
    beats.append((p184, b184))

    return beats


def _build_beats_185_188() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 185: Version Two-Point-Four-Point-One
    # (Tue Mar 2, 2027, 12:15 PM MST / 11:15 AM PST / 2:15 PM EST / 19:15 UTC - San Jose Federal Ruling)
    # =========================================================================
    p185 = (
        "Seventy minutes later at Tuesday, March 2 at 11:15 AM PST (12:15 PM MST, 2:15 PM EST, 19:15 UTC), the Northern District of California remote courtroom feed returns from a brief bench recess after Dennis and Maya authenticated their dual-timestamped binary diff proving SignalLoom silently pushed Presence Band firmware patch two-point-four-point-one at eleven-fifty-two p.m. Pacific on February twenty-fourth, stripping the unencrypted M-R-D-R-E-T cohort-handoff header ten hours after public FCC exhibit F-C-C-I-D-S-L-M-four-zero-nine hit Menlo Park. "
        "Magistrate Judge Carol Takahashi unmutes my Phoenix kitchen feed briefly to confirm one final procedural line on Exhibit Three before delivering her bench ruling while David Lindholm sits gray-faced behind Nikhil Rao's shoulder and Priya Subramanian listens steady beside California counsel Daniel Ortiz. "
        "Answering Judge Takahashi plainly without a trace of gloating or grandstanding, I keep my left hand flat on oak: "
        "\"Confirmed under penalty of perjury, Your Honor: my February eighteenth through twenty-fifth phone metadata was preserved completely untouched from the hour Sutter and O'Brien served me in Manhattan, zero proprietary Alder files ever reached my device, and my Rule Forty-Five production is complete. "
        "With the court's leave, I will return to mute while the court rules on Ms. Subramanian's federal whistleblower immunity and SignalLoom's February twenty-fourth firmware build.\""
    )
    s185 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - NOON",
        "",
        "On federal court Zoom: JUDGE CAROL TAKAHASHI studies Maya's diff beside DANIEL ORTIZ, PRIYA SUBRAMANIAN, NIKHIL RAO, and DAVID LINDHOLM.",
        "",
        "ROMAN",
        "Confirmed under penalty of perjury, Your Honor: my February eighteenth through twenty-fifth phone metadata was preserved completely untouched from the hour Sutter and O'Brien served me in Manhattan, zero proprietary Alder files ever reached my device, and my Rule Forty-Five production is complete. With the court's leave, I will return to mute while the court rules on Ms. Subramanian's federal whistleblower immunity and SignalLoom's February twenty-fourth firmware build.",
        "",
        "Judge Takahashi nods once toward Menlo Park.",
        "",
        "JUDGE CAROL TAKAHASHI (ON SCREEN)",
        "Thank you, Mr. Halek; your Rule Forty-Five subpoena obligations are formally discharged with zero contempt findings. Now, Counselor Rao: two independent engineers just authenticated signed binaries showing SignalLoom stripped the M-R-D-R-E-T tag in firmware patch two-point-four-point-one ten hours after you withdrew your California demand on February twenty-fourth. Did your firm authorize post-litigation alteration of disputed device telemetry? "
        + sc("N", "rule_or_effect", "trg_s3_california_subpoena_attrition", 100, {"activation_status": "expired", "intensity_level": "rule_45_subpoena_discharged_zero_contempt_alder_injunction_denied"}, "Judge Takahashi formally discharges Roman's California Rule 45 subpoena with zero contempt", trigger_id="trg_s3_california_subpoena_attrition"),
        "",
        "Rao shifts cleanly sideways from Lindholm's shoulder.",
        "",
        "NIKHIL RAO (ON SCREEN)",
        "For the ethics record, Your Honor, Sutter and O'Brien LLP had zero prior notice of firmware build two-point-four-point-one and never authorized post-complaint modification of SignalLoom software! Any February twenty-fourth deployment occurred strictly inside client engineering without outside counsel's knowledge. "
        + sc("M", "person_or_agent", "npc_nikhil_rao", 50, {"emotional": "tight_cornered_recalculation -> glacial_bar_survival_severance", "social_relational": "disavows_client_firmware_wipe_on_live_federal_record"}, "Nikhil Rao publicly distances Sutter & O'Brien from SignalLoom's post-litigation firmware wipe to protect his firm"),
        "",
        "Lindholm stares frozen as his jacket phone buzzes.",
        "",
        "JUDGE CAROL TAKAHASHI (ON SCREEN)",
        "Noted, Counselor, and your client's silence speaks loudly enough. On the full evidentiary record, including New York Supreme Court's unsealed Schedule D showing twenty-two percent Hearth-to-Meridian conversion quotas and verified post-litigation firmware scrubbing: Plaintiff Alder Social Systems' motion for a two-point-four-million-dollar preliminary injunction is DENIED IN FULL! Defendant Priya Subramanian's statutory whistleblower immunity under Eighteen U-S-C Section Eighteen-Thirty-Three-B is UPHELD, Rule Thirty-Seven spoliation sanctions briefing is ordered against Alder and SignalLoom within ten days, and this court formally transmits Schedule D and firmware build two-point-four-point-one to the Federal Trade Commission Bureau of Consumer Protection! Court is adjourned! "
        + sc("W", "object", "obj_ndca_injunction_ruling", 100, {"spatial_location": "ndca_san_jose_public_order", "functional_or_digital_state": "alder_2_4m_injunction_denied_priya_18_usc_1833b_upheld_rule_37_spoliation_and_ftc_referral_entered"}, "Judge Takahashi denies Alder's $2.4M injunction, upholds Priya's DTSA immunity, orders Rule 37 spoliation briefing, and refers to FTC")
        + " "
        + sc("M", "person_or_agent", "npc_david_lindholm", 100, {"emotional": "rigid_executive_composure -> hollowed_career_collapse", "social_relational": "abandoned_by_outside_counsel_as_alder_board_convenes_termination"}, "David Lindholm's career collapses live on federal camera as counsel disavows v2.4.1 and FTC referral lands"),
        "",
        "DANIEL ORTIZ (ON SCREEN)",
        "Thank you, Your Honor. Priya, breathe cleanly; federal whistleblower immunity just held, and San Jose is finished.",
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "Four minutes on Broadway and two engineers in San Jose held the whole roof up. Thank you both.",
    ])
    b185 = {
        "turn_metadata": {
            "beat_id": 185,
            "scene_title": "Version Two-Point-Four-Point-One",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-02T19:15:00Z",
            "in_world_day_label": "Tuesday, Mar 02, 2027 - 11:15 AM PST / 12:15 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 10 minutes",
            "calendar_check": "Advances monotonically +1h10m from Beat 184 (2027-03-02T18:05Z -> 19:15Z = Tue Mar 2, 11:15 AM PST / 12:15 PM MST / 2:15 PM EST).",
            "why_cut_here": "Cuts right on Judge Carol Takahashi's gavel denying Alder's $2.4M injunction, upholding 18 U.S.C. 1833(b) DTSA immunity, ordering Rule 37 spoliation sanctions, and referring Alder to the FTC.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Priya and Daniel Ortiz want 18 U.S.C. 1833(b) immunity upheld; Nikhil Rao wants Sutter & O'Brien insulated from Rule 37 sanctions; Judge Takahashi wants accountability for post-litigation spoliation.",
                    "what_if_they_fail": "Alder buries its whistleblower under $2.4M liability and conceals its algorithmic churn loop.",
                    "why_now": "Live federal bench ruling immediately following Dennis and Maya's binary authentication.",
                },
                "value_charge_flip": "federal_litigation: 2_4m_trade_secret_siege -> dtsa_immunity_upheld_plus_ftc_referral",
                "active_opposition_and_clock": "Alder's $15M NY defamation suit still formally on the Manhattan docket until West 23rd Street responds.",
                "someone_behaves_badly": "Nikhil Rao shifts physically away from David Lindholm on live federal camera and instantly throws his own client under the spoliation bus to save his firm's bar cards.",
            },
            "core_problem": "IS: Corporate platforms expect technical obfuscation to bury evidence quietly after litigation begins. SHOULD: Independent engineering rigor (Maya and Dennis mirroring v2.4.1) combined with clean legal discipline turns a cover-up into federal spoliation.",
            "pressure_and_dilemma": "Even in federal victory, Priya still faces corporate blacklisting and West 23rd Street must now settle Alder's $15M libel suit cleanly.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Roman's clean discharge clears the final federal cloud hovering over West 23rd Street."},
                {"trigger_id": "trg_s3_dating_app_algorithm_probe", "status": "firing", "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"], "interaction_or_collision": "Judge Takahashi's FTC referral and Rule 37 spoliation order blow up the last factual footing under Alder's $15M NY libel complaint."},
                {"trigger_id": "trg_s3_retention_board_overlap", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"], "interaction_or_collision": "Priya's DTSA victory closes the California litigation conflict cleanly."},
                {"trigger_id": "trg_s3_california_subpoena_attrition", "status": "expired_explicitly", "targets": ["pc_roman", "npc_miriam_cho", "npc_nikhil_rao", "npc_priya_subramanian", "npc_hannah"], "interaction_or_collision": "EXPLICITLY RETIRED: Judge Carol Takahashi formally discharges Roman's Rule 45 subpoena with zero contempt, denies Alder's $2.4M injunction, and upholds 18 U.S.C. 1833(b)."},
            ],
            "who_knows_what": {
                "npc_david_lindholm": {
                    "knows": ["Alder lost the $2.4M injunction in full", "Rao disavowed v2.4.1 on live federal camera", "Schedule D and v2.4.1 just went to the FTC"],
                    "falsely_believes": ["His severance package will remain intact during the 12:30 PM PST board call"],
                    "hides": ["Total numbness realizing he is being fired within the hour"],
                    "must_not_know": ["What Claire Bennett plans to publish in the afternoon update"],
                    "nested_tom": ["Lindholm finally sees his clever closed-loop vertical retention strategy brought federal regulators straight to Menlo Park."],
                },
                "npc_priya_subramanian": {
                    "knows": ["Her 18 U.S.C. 1833(b) federal whistleblower immunity is upheld", "She owes Alder zero dollars of the $2.4M claim", "The FTC now holds Schedule D and v2.4.1"],
                    "falsely_believes": ["She will have to spend six months unemployed alone searching outside the Valley"],
                    "hides": ["Quiet, trembling relief that she didn't ruin her family's savings by telling the truth"],
                    "must_not_know": ["That Maya is about to offer her contract DSP work on her April Sunnyvale retainers tonight"],
                    "nested_tom": ["Priya knows Dennis, Maya, Miriam, and Roman protected her statutory shield without ever turning her into a pawn."],
                },
            },
            "cause_and_effect": "Beat 184 clean federal testimony + Maya/Dennis's v2.4.1 diff -> Because Rao disavows SignalLoom's post-litigation wipe and Schedule D proves 22% churn quotas, Judge Takahashi denies Alder's $2.4M injunction, upholds Priya's DTSA immunity, and refers Alder to the FTC -> Alder's board moves immediately to fire Lindholm and drop its $15M Manhattan libel suit.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nikhil_rao",
                    "obvious_cliche_reaction": "Stammers nervously and confesses he helped cover up the firmware.",
                    "original_chosen_reaction": "Shifts two inches sideways from Lindholm without blinking and places a pristine bar-ethics disavowal on the federal record.",
                    "new_light_reframe": "Pure prestige-drama partner ruthlessness (mirroring Lydia Castellanos's Season 2 Beat 114 withdrawal, yet colder).",
                    "voice_fingerprint_check": "Razor Menlo Park partner cadence ('For the ethics record, Your Honor', 'without outside counsel's knowledge').",
                },
                {
                    "character_id": "npc_judge_takahashi",
                    "obvious_cliche_reaction": "Delivers a three-minute moral lecture on modern loneliness.",
                    "original_chosen_reaction": "Cuts strictly through Rule 45 discharge, 18 U.S.C. 1833(b), Rule 37 spoliation, and FTC transmission in crisp judicial economy.",
                    "new_light_reframe": "Authentic Northern District of California magistrate voice.",
                    "voice_fingerprint_check": "Dry federal bench precision ('Rule Thirty-Seven spoliation sanctions briefing is ordered... Court is adjourned!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical exhale after thirty-six hours of unbroken high-wire poise across three courts.",
                    "whole_life_pressure": "Driving to Ray's roastery for Pacific Monthly's afternoon bridge and tonight's regular 12-chair Tuesday workshop.",
                    "sensory_perceptions": {
                        "sight": "Priya exhaling calmly beside Daniel Ortiz as the courtroom video closes.",
                        "hearing": "Sharp wooden gavel crack followed by sudden quiet in his Phoenix kitchen.",
                        "touch_and_kinesthetics": "Loosening the top button of his charcoal shirt collar.",
                        "smell": "Warm desert sun heating the kitchen sill.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Season 2 Beat 122 sitting quiet after Judge Holloway dismissed Bradford Keene in Delaware."],
                    "emotions": {"surface_emotion": "steady_exhaled_clarity", "hidden_underlying_emotion": "fierce_quiet_pride_for_dennis_maya_and_priya"},
                    "needs": ["Take West 23rd Street's formal call on Alder's $15M libel suit and host tonight's twelve chairs"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp vindication already pivoting straight into the next national story.",
                    "whole_life_pressure": "Alder's outside NY counsel faxing a voluntary dismissal stipulation at 4:05 PM EST while FTC and EU DSA inquiries hit her inbox.",
                    "sensory_perceptions": {"sight": "Signed voluntary dismissal with prejudice sliding off Arthur's printer.", "hearing": "Subdued applause rippling briefly down West 23rd Street.", "touch_and_kinesthetics": "Heavy glass conference table.", "smell": "Afternoon coffee.", "taste": "Dark roast."},
                    "triggered_memories": ["Closing Season 2 docket PM-27-014 after Nevada Gaming Control voted 5-0."],
                    "emotions": {"surface_emotion": "dry_commanding_poise", "hidden_underlying_emotion": "fierce_editorial_ambition_for_spring_ftc_beat"},
                    "needs": ["Close the Alder conflict docket cleanly, lift Ruth's blackout, and brief Hannah on the May FTC/EU rulemaking beat"],
                    "intentions": "Convene Arthur, Hannah, Samira, and Roman on the final formal bridge at 4:30 PM EST.",
                    "internal_monologue": "Lindholm fired at one-ten Pacific, fifteen-million-dollar suit withdrawn with prejudice, eighty-five grand toward fees, and the FTC plus Brussels already calling. Time to lift Ruth's blackout and open the next desk.",
                    "offscreen_activity": "Receives Alder's voluntary dismissal with prejudice plus $85,000 anti-SLAPP fee contribution and fields FTC and EU DSA inquiries.",
                },
            ],
        },
        "screenplay_beat": {"script": s185},
        "player_handoff": {
            "active_dilemma": "Judge Carol Takahashi denied Alder's $2.4M injunction, upheld Priya's 18 U.S.C. 1833(b) immunity, ordered Rule 37 spoliation briefing, and referred Schedule D and v2.4.1 to the FTC.",
            "prompt": "Two hours and fifteen minutes later at 2:30 PM MST (4:30 PM EST), join Claire Bennett, Arthur Glick, Hannah Cole, and Samira Patel on Pacific Monthly's final recorded bridge.",
        },
    }
    beats.append((p185, b185))

    # =========================================================================
    # BEAT 186: The Withdrawal on West Twenty-Third
    # (Tue Mar 2, 2027, 2:30 PM MST / 4:30 PM EST / 21:30 UTC - Scottsdale Roastery Bridge)
    # =========================================================================
    p186 = (
        "Two hours and fifteen minutes later at Tuesday, March 2 at 2:30 PM MST (4:30 PM EST, 21:30 UTC), I sit beside Ray Mendoza's back-room cedar counter before tonight's twelve-chair Tuesday workshop, setting my phone on speaker for Pacific Monthly's final formal legal bridge with Claire Bennett, General Counsel Arthur Glick, Hannah Cole, and Samira Patel. "
        "Ninety minutes ago financial wires flashed that Alder Social Systems' board fired Vice President David Lindholm at one-ten Pacific to stop their stock slide after Judge Carol Takahashi's Rule Thirty-Seven spoliation order and Federal Trade Commission referral hit the public tape. "
        "Still keeping my voice level and honoring Ruth Alvarez's institutional wall until Claire formally closes the file, I check in clean on Arthur's last tape: "
        "\"Roman Halek on your bridge at four-thirty Eastern, Arthur, Claire, Hannah, Samira, discharged cleanly from California's subpoena with zero contempt and zero leaks across our wall. "
        "Financial wires already ran David Lindholm's firing ninety minutes ago. "
        "Give me the exact bottom line on West Twenty-Third Street: did Alder's outside counsel drop the fifteen-million-dollar libel complaint, how much real legal burn is the magazine still eating, and are you lifting Ruth Alvarez's emergency blackout today?\""
    )
    s186 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - AFTERNOON",
        "",
        "Afternoon sun crosses cedar and twelve stacked chairs. Roman sits beside his phone on speaker: ARTHUR GLICK (V.O.), CLAIRE BENNETT (V.O.), SAMIRA PATEL (V.O.), and HANNAH (V.O.).",
        "",
        "ROMAN",
        "Roman Halek on your bridge at four-thirty Eastern, Arthur, Claire, Hannah, Samira, discharged cleanly from California's subpoena with zero contempt and zero leaks across our wall. Financial wires already ran David Lindholm's firing ninety minutes ago. Give me the exact bottom line on West Twenty-Third Street: did Alder's outside counsel drop the fifteen-million-dollar libel complaint, how much real legal burn is the magazine still eating, and are you lifting Ruth Alvarez's emergency blackout today?",
        "",
        "ARTHUR GLICK (V.O.)",
        "Stamped twenty minutes ago in Manhattan Supreme Court, Mr. Halek: Alder Social Systems filed a voluntary stipulation of dismissal WITH PREJUDICE killing their fifteen-million-dollar defamation complaint permanently, plus an eighty-five-thousand-dollar payment toward our New York Civil Rights Law Seventy-A anti-SLAPP legal fees! Realistically, our carrier still logs some policy friction and eighty-five grand doesn't erase a stressful week, yet our masthead walks out untouched without printing one word of retraction! "
        + sc("W", "object", "obj_alder_defamation_suit", 100, {"spatial_location": "ny_supreme_court_closed_docket", "functional_or_digital_state": "dismissed_with_prejudice_plus_85k_ny_anti_slapp_fee_contribution"}, "Alder dismisses its $15M NY defamation suit with prejudice and pays $85k toward anti-SLAPP fees"),
        "",
        "SAMIRA PATEL (V.O.)",
        "And our afternoon update carrying Judge Takahashi's spoliation order and David Lindholm's ouster just crossed three million reads, Halek. Worst compliment I will ever pay a source: you kept your mouth shut for six straight days and your clock never lied once. Good working opposite you.",
        "",
        "CLAIRE BENNETT (V.O.)",
        "Therefore I am formally closing our Alder-Meridian conflict docket and lifting Ruth Alvarez's emergency split-byline blackout effective four-thirty-five Eastern. Your standing bi-coastal daylight pact remains on file with Arthur, nothing more. "
        + sc("N", "rule_or_effect", "trg_s3_dating_app_algorithm_probe", 100, {"activation_status": "expired", "intensity_level": "alder_15m_suit_dismissed_with_prejudice_lindholm_ousted_expose_vindicated"}, "Alder dismisses $15M libel suit with prejudice and ousts Lindholm, closing Season 3's algorithmic probe cleanly", trigger_id="trg_s3_dating_app_algorithm_probe")
        + " "
        + sc("N", "rule_or_effect", "trg_s3_retention_board_overlap", 100, {"activation_status": "expired", "intensity_level": "emergency_split_byline_blackout_lifted_standing_pact_restored"}, "Claire Bennett formally closes the Alder-Meridian conflict docket and lifts the emergency split-byline blackout", trigger_id="trg_s3_retention_board_overlap"),
        "",
        "CLAIRE BENNETT (V.O.)",
        "One dry heads-up before I turn off Arthur's recorder, though. Because Judge Takahashi transmitted Schedule D and version two-point-four-point-one to the Federal Trade Commission, AND our cover story hit Brussels this morning, both the U.S. FTC Bureau of Consumer Protection and a European Digital Services Act behavioral-design inquiry already contacted West Twenty-Third Street about formal May rulemaking hearings on algorithmic loneliness monetization. I am assigning Hannah to lead our Washington and Brussels beat this spring, and Miriam Cho tells me federal staff already flagged your name for public witness consultations. "
        + sc("N", "rule_or_effect", "trg_s4_federal_behavioral_rulemaking", 75, {"name": "The Federal Behavioral-Design Docket", "activation_status": "active", "condition": "Judge Takahashi's FTC referral and Pacific Monthly's international viral reach trigger May 2027 U.S. FTC Bureau of Consumer Protection and European Digital Services Act (DSA) behavioral-design rulemaking hearings, pulling Hannah onto the Washington/Brussels investigative beat while inviting Roman and Priya into public federal witness consultations that threaten Roman's quiet 12-chair Scottsdale sanctuary.", "exceptions": ["Roman retains full freedom to decline Washington testimony or testify strictly on public consumer-protection craft without entering Hannah's editorial room", "Editorial firewall under trg_s2_bicoastal_firewall_pact governs all overlapping Washington/Brussels coverage"], "hard_invariants": ["Roman never trades his 12-chair Scottsdale studio for DC punditry or lobbying fees", "Hannah preserves full institutional independence leading West 23rd Street's federal rulemaking beat"], "intensity_driver": "ftc_and_eu_dsa_inquiries_opened_for_may_2027_hearings", "cooldown_or_timer_hours": 336.0}, "Judge Takahashi's FTC referral and EU DSA inquiry launch Season 4's federal behavioral-design rulemaking arc", trigger_id="trg_s4_federal_behavioral_rulemaking", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"]),
        "",
        "The tape clicks off cleanly. Hannah stays on the line a warm half-second after Claire leaves the room.",
        "",
        "HANNAH (V.O.)",
        "Blackout's lifted, Halek, and Claire just gave me forty-eight hours of earned comp time starting tomorrow afternoon. Check Sky Harbor arrivals tomorrow at six-forty Mountain. Not moving to Phoenix, still flying back to Brooklyn Sunday morning, just two tired adults earning one real desert night off the clock.",
    ])
    b186 = {
        "turn_metadata": {
            "beat_id": 186,
            "scene_title": "The Withdrawal on West Twenty-Third",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-03-02T21:30:00Z",
            "in_world_day_label": "Tuesday, Mar 02, 2027 - 2:30 PM MST / 4:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h15m from Beat 185 (2027-03-02T19:15Z -> 21:30Z = Tue Mar 2, 2:30 PM MST / 4:30 PM EST).",
            "why_cut_here": "Cuts cleanly after Alder drops its $15M suit with prejudice, Claire retires both Season 3 editorial triggers and plants Season 4's FTC/EU behavioral-design rulemaking hook, and Hannah books 48 hours of honest comp time in Phoenix.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants clean institutional closure on West 23rd Street; Claire wants the blackout lifted cleanly while arming Hannah for the May FTC/EU behavioral-design beat; Hannah wants 48 real hours off the clock without pretending distance disappeared.",
                    "what_if_they_fail": "Residual legal overhang keeps the bi-coastal firewall frozen indefinitely.",
                    "why_now": "Twenty minutes after Alder filed voluntary dismissal with prejudice following Lindholm's 1:10 PM firing.",
                },
                "value_charge_flip": "season_3_editorial_siege: 15m_libel_war -> dismissed_with_prejudice_and_ftc_eu_horizon_open",
                "active_opposition_and_clock": "Spring 2027 U.S. FTC & EU DSA behavioral-design rulemaking hearings looming ahead.",
                "someone_behaves_badly": "Arthur Glick keeps total cold realism, pointing out $85k in anti-SLAPP fees doesn't magically erase insurer policy friction.",
            },
            "core_problem": "IS: Winning Season 3 across three courts closes Meridian and Alder's libel suit, yet pushes Roman and Hannah's quiet craft onto a federal and European regulatory stage. SHOULD: Celebrate clean closure without letting national fame erode adult honesty or geographic reality.",
            "pressure_and_dilemma": "Welcome Hannah for 48 hours while knowing May's FTC and Brussels beat will test their bi-coastal pact on an even larger stage.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Emergency blackout lifts; standing bi-coastal daylight pact resumes cleanly as Hannah books 48 hours of comp time to Phoenix (returning Sunday) ahead of March 19."},
                {"trigger_id": "trg_s3_dating_app_algorithm_probe", "status": "expired_explicitly", "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"], "interaction_or_collision": "EXPLICITLY RETIRED: Alder dismissed its $15M NY defamation suit with prejudice (+$85k anti-SLAPP fees) and fired David Lindholm; Pacific Monthly's expose stands vindicated."},
                {"trigger_id": "trg_s3_retention_board_overlap", "status": "expired_explicitly", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"], "interaction_or_collision": "EXPLICITLY RETIRED: Claire Bennett formally closes the Alder-Meridian conflict docket and lifts Ruth Alvarez's emergency split-byline blackout."},
            ],
            "who_knows_what": {
                "npc_claire": {
                    "knows": ["Alder dismissed the $15M suit with prejudice and paid $85k toward anti-SLAPP fees", "FTC and EU DSA contacted West 23rd Street about May rulemaking hearings", "Hannah earned 48 hours comp time"],
                    "falsely_believes": ["Roman will jump eagerly at the chance to testify in Washington"],
                    "hides": ["Deep satisfaction watching Hannah and Samira stand intact under $15M fire"],
                    "must_not_know": ["That a streaming documentary producer is about to pitch Roman $40,000 tomorrow"],
                    "nested_tom": ["Claire respects that Roman never once crossed her newsroom wall in two consecutive seasons."],
                },
                "npc_hannah": {
                    "knows": ["Alder's libel suit is permanently dead", "She leads the spring Washington/Brussels FTC behavioral-design beat", "She flies to Phoenix tomorrow evening returning Sunday"],
                    "falsely_believes": ["Phoenix will be completely free of outside media temptation until May"],
                    "hides": ["Bone-deep exhaustion paired with real quiet hunger to sit beside Roman without Arthur's stopwatch"],
                    "must_not_know": ["About Nolan Becker's upcoming streaming documentary pitch"],
                    "nested_tom": ["Hannah knows naming her Sunday return flight upfront keeps their bi-coastal pact 100% honest."],
                },
            },
            "cause_and_effect": "Judge Takahashi's Beat 185 bench ruling and FTC referral -> Because Alder fires Lindholm and dismisses its $15M libel suit with prejudice, Claire retires both Season 3 editorial triggers, lifts the blackout, plants Season 4's FTC/EU rulemaking hook, and frees Hannah for 48 hours in Phoenix -> Roman steps into Tuesday evening's post-screen debrief with Dennis, Maya, and Priya.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Announces she is quitting Manhattan to move to Phoenix forever.",
                    "original_chosen_reaction": "Takes 48 hours of earned comp time explicitly naming her Sunday morning Brooklyn return flight ('Not moving to Phoenix, still flying back to Brooklyn Sunday morning').",
                    "new_light_reframe": "Honors realistic adult careers and `trg_s2_bicoastal_firewall_pact` with zero fairytale erasure.",
                    "voice_fingerprint_check": "Crisp, unsentimental warmth ('two tired adults earning one real desert night off the clock').",
                },
                {
                    "character_id": "npc_samira_patel",
                    "obvious_cliche_reaction": "Becomes Roman's warm best friend.",
                    "original_chosen_reaction": "Delivers one dry, earned journalist verdict ('Worst compliment I will ever pay a source: you kept your mouth shut for six straight days and your clock never lied once').",
                    "new_light_reframe": "Preserves sharp newsroom authenticity.",
                    "voice_fingerprint_check": "Dry investigative reporter cadence ('your clock never lied once').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing 'Blackout's lifted' and 'six-forty Mountain' warms his chest cleanly right alongside a wary flicker at hearing FTC and Brussels.",
                    "whole_life_pressure": "Twelve students arriving in two hours for Tuesday night's regular $275 workshop; debrief call with Priya, Dennis, and Maya afterward.",
                    "sensory_perceptions": {
                        "sight": "Twelve neatly stacked folding chairs catching low late-afternoon amber through Ray's alley glass.",
                        "hearing": "Soft phone click after Hannah's voice fades.",
                        "touch_and_kinesthetics": "Warm cedar counter smooth under his palms.",
                        "smell": "Fresh roasted coffee beans cooling in burlap.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 128 on the walnut bar promising to keep the napkin dry across 2,400 miles."],
                    "emotions": {"surface_emotion": "warm_unhurried_relief", "hidden_underlying_emotion": "quiet_wary_awareness_of_larger_spring_stage"},
                    "needs": ["Run tonight's twelve-chair workshop cleanly and speak finally with Priya, Dennis, and Maya post-screen"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_priya_subramanian",
                    "entity_type": "human",
                    "unconscious_effects": "Exhausted sobriety after escaping $2.4M ruin while staring at a freshly deactivated Sunnyvale badge.",
                    "whole_life_pressure": "HR termination PDF confirming final paycheck release without severance.",
                    "sensory_perceptions": {"sight": "Redwood table inside Dennis and Maya's San Jose apartment.", "hearing": "Kettle steaming on the stove.", "touch_and_kinesthetics": "Heavy ceramic tea mug warming her fingers.", "smell": "Cardamom tea.", "taste": "Warm spiced tea."},
                    "triggered_memories": ["Packing her Sunnyvale desk plant into a cardboard box four days ago knowing what the cost might be."],
                    "emotions": {"surface_emotion": "drained_unsentimental_steadiness", "hidden_underlying_emotion": "quiet_apprehension_about_six_months_of_silicon_valley_blacklisting"},
                    "needs": ["Thank Roman cleanly now that Miriam's screen is lifted and figure out practical spring income"],
                    "intentions": "Join Dennis and Maya on Roman's 6:45 PM MST video call.",
                    "internal_monologue": "I don't owe Alder two point four million dollars, and I also don't have a job come Monday. Nobody puts that part in the magazine headline, which is fine.",
                    "offscreen_activity": "Drinks cardamom tea at Dennis and Maya's San Jose apartment preparing to speak with Roman for the first time post-screen.",
                },
            ],
        },
        "screenplay_beat": {"script": s186},
        "player_handoff": {
            "active_dilemma": "Alder dismissed its $15M libel suit with prejudice, Claire retired both Season 3 editorial triggers and planted the May FTC/EU rulemaking horizon, and Hannah flies to Phoenix tomorrow evening for 48 hours.",
            "prompt": "Four hours and fifteen minutes later after Tuesday's twelve-chair workshop wraps, connect cleanly post-screen with Priya Subramanian, Dennis, and Maya in San Jose.",
        },
    }
    beats.append((p186, b186))

    # =========================================================================
    # BEAT 187: The Engineer's Daylight
    # (Tue Mar 2, 2027, 6:45 PM MST / 5:45 PM PST / Wed 01:45 UTC - Scottsdale Roastery Video Call)
    # =========================================================================
    p187 = (
        "Four hours and fifteen minutes later at Tuesday, March 2 at 6:45 PM MST (5:45 PM PST, Wednesday 01:45 UTC), the last of tonight's twelve Tuesday workshop regulars, including Kyle laughing easily beside Evan Prieto on his way out to his financed pickup, clears Ray Mendoza's alley door, leaving quiet warm bulbs over stacked folding chairs. "
        "I open my laptop onto a clean San Jose video call with Dennis, Maya, and for the first time since our four-minute-forty-second Broadway coffee stop, Priya Subramanian sitting beside them with Miriam Cho's frosted-glass screen formally lifted now that federal court closed, alongside Miriam's final email note confirming Jonah Beckwith landed in Chicago facing zero criminal counts, zero equity, and a twelve-month Illinois clinical probation. "
        "Skipping every dramatic victory speech because I remember Camila Duarte's twenty-four-month decree and Maya's permanent fifteen-thousand-dollar January loss, I meet Priya's tired eyes straight across the screen: "
        "\"Four minutes and forty seconds on Broadway and we finally get to finish a real conversation without a federal magistrate watching the clock, Priya. "
        "Judge Takahashi upheld Eighteen U-S-C Section Eighteen-Thirty-Three-B and killed Alder's two-point-four-million-dollar hammer, yet I am not going to insult an engineer by pretending Silicon Valley throws a parade for whistleblowers. "
        "Give me the unvarnished post-verdict reality on your paycheck and your next six months in San Jose, and Dennis, Maya, tell me straight whether your lab survived February with its head above water.\""
    )
    s187 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - NIGHT",
        "",
        "Quiet warm bulbs light twelve stacked chairs. On Roman's laptop from San Jose's redwood kitchen: PRIYA SUBRAMANIAN, 31, beside DENNIS and MAYA over steaming tea mugs.",
        "",
        "ROMAN",
        "Four minutes and forty seconds on Broadway and we finally get to finish a real conversation without a federal magistrate watching the clock, Priya. Judge Takahashi upheld Eighteen U-S-C Section Eighteen-Thirty-Three-B and killed Alder's two-point-four-million-dollar hammer, yet I am not going to insult an engineer by pretending Silicon Valley throws a parade for whistleblowers. Give me the unvarnished post-verdict reality on your paycheck and your next six months in San Jose, and Dennis, Maya, tell me straight whether your lab survived February with its head above water.",
        "",
        "Priya laughs once, short, dry, and wholly free of self-pity.",
        "",
        "PRIYA SUBRAMANIAN (ON SCREEN)",
        "Appreciate you skipping the TED-talk applause, Roman, because you called it back on Broadway when you told me about Camila Duarte. Alder's HR portal terminated my badge at noon with zero severance, and two Valley recruiters already ghosted my LinkedIn messages before four o'clock. I am probably quietly blacklisted from major consumer platforms for six months, maybe a year, and Miriam already warned me the FTC will probably ask for a sworn deposition before May. Still, keeping my soul intact and dodging a two-point-four-million-dollar judgment beats writing churn weights to keep lonely guys clicking past midnight. "
        + sc("M", "person_or_agent", "npc_priya_subramanian", 75, {"emotional": "drained_unsentimental_steadiness -> quiet_unbought_clarity", "social_relational": "terminated_by_alder_yet_legally_immune_under_18_usc_1833b_joining_maya_contract_work"}, "Priya faces realistic Silicon Valley termination cleanly under upheld federal whistleblower immunity"),
        "",
        "Maya taps a yellow folder cleanly beside Priya's tea mug with dry practical warmth.",
        "",
        "MAYA (ON SCREEN)",
        "Which is why Priya isn't staring at LinkedIn alone, Roman. I still ate my permanent fifteen-thousand-dollar January client loss from Biscayne, zero magic check fixed that. Yet both of my twelve-thousand-dollar April Sunnyvale acoustic retainers cleared their milestones yesterday after F-C-C-I-D-S-L-M-four-zero-nine shut Nikhil Rao down, and we need clean embedded signal-processing code! Priya starts part-time consulting with my lab Monday morning on honest small-shop rates until clean engineering doors reopen. "
        + sc("M", "person_or_agent", "npc_maya", 50, {"emotional": "focused_engineering_steel -> warm_solid_craft_pride", "social_relational": "hires_priya_part_time_on_april_sunnyvale_retainers"}, "Maya anchors honest small-shop solidarity by hiring Priya part-time while honoring her permanent $15k Q1 scar"),
        "",
        "DENNIS (ON SCREEN)",
        "And listen, Roman: Miriam also emailed that Jonah Beckwith landed in Chicago facing twelve months of Illinois clinical probation and zero Meridian equity, no fairy-tale bailout there either. Funny looking back at October in Nevada when I paid four grand hoping a loud jacket would make me feel less invisible. Tonight I helped dismantle a six-million-dollar algorithmic trap beside two engineers who actually trust my work. Safe sleep tonight, friend; enjoy having Hannah off the clock tomorrow.",
    ])
    b187 = {
        "turn_metadata": {
            "beat_id": 187,
            "scene_title": "The Engineer's Daylight",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-03-03T01:45:00Z",
            "in_world_day_label": "Tuesday, Mar 02, 2027 - 6:45 PM MST / 5:45 PM PST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h15m from Beat 186 (2027-03-02T21:30Z -> 2027-03-03T01:45Z = Tue Mar 2, 6:45 PM MST / 5:45 PM PST).",
            "why_cut_here": "Cuts cleanly after completing Dennis, Maya, Priya, and Jonah's realistic Season 3 arcs with zero cheap resets.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants honest unvarnished truth about Priya's real post-verdict cost; Maya wants small-shop solidarity that works on real revenue; Dennis wants to name his own Season 1->3 transformation cleanly.",
                    "what_if_they_fail": "Whistleblower victory turns hollow if Priya is abandoned to quiet Valley blacklisting.",
                    "why_now": "First legal moment Miriam's frosted-glass screen is lifted after San Jose's ruling.",
                },
                "value_charge_flip": "whistleblower_aftermath: lonely_blacklisting -> grounded_small_shop_solidarity",
                "active_opposition_and_clock": "Quiet Silicon Valley blacklisting against Priya; upcoming May FTC consultations.",
                "someone_behaves_badly": "Two Valley tech recruiters already ghosted Priya's LinkedIn before 4:00 PM the same day she won federal immunity.",
            },
            "core_problem": "IS: Winning federal whistleblower immunity still costs Priya her job and Valley access, just as Biscayne permanently cost Maya $15k. SHOULD: Honest human solidarity built on real craft absorbs real-world scars without needing million-dollar windfalls.",
            "pressure_and_dilemma": "Honor real scars (Priya's termination, Maya's $15k Q1 loss, Jonah's 12-month Illinois probation) while building modest durable ground.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Dennis notes Hannah lands in Phoenix tomorrow evening cleanly off-docket."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Priya notes Miriam already warned her the FTC will likely request sworn testimony before May."},
            ],
            "who_knows_what": {
                "npc_priya_subramanian": {
                    "knows": ["She is fired with zero severance and quietly blacklisted by big platforms", "Maya hired her part-time on real April acoustic contracts", "FTC testimony consultations loom before May"],
                    "falsely_believes": ["Media interest will fade quietly until May's FTC hearings"],
                    "hides": ["Deep quiet relief sitting at a real wooden kitchen table with people who treat her as a peer"],
                    "must_not_know": ["About Nolan Becker's upcoming streaming docuseries pitch"],
                    "nested_tom": ["Priya knows Roman never lied to her on Broadway about what standing up actually costs."],
                },
                "npc_dennis": {
                    "knows": ["Jonah Beckwith accepted 12 months Illinois probation and zero equity", "Maya hired Priya cleanly", "Roman's twelve chairs are thriving honestly"],
                    "falsely_believes": ["Season 3's Vegas ghosts are finally finished for good"],
                    "hides": ["Quiet enduring pride in becoming Roman's true peer across Seasons 1-3"],
                    "must_not_know": ["That Tarek is about to call Roman tomorrow morning from Austin about a streaming doc producer"],
                    "nested_tom": ["Dennis knows he doesn't need a coach anymore; he has a real friend in Phoenix."],
                },
            },
            "cause_and_effect": "Judge Takahashi's Beat 185 DTSA ruling -> Because Miriam's screen lifts cleanly, Roman connects with Priya, Dennis, and Maya to face the real cost of blacklisting and celebrate honest small-shop solidarity -> Wednesday morning brings Roman's March ledger and Season 4's second hook.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_priya_subramanian",
                    "obvious_cliche_reaction": "Gets offered a glamorous VP job at a rival tech startup overnight.",
                    "original_chosen_reaction": "Reports dryly that Alder terminated her with zero severance and two Valley recruiters already ghosted her, gladly taking honest part-time DSP contract work from Maya's small lab.",
                    "new_light_reframe": "Real HBO consequences matching Camila Duarte's Season 2 arc.",
                    "voice_fingerprint_check": "Crisp Silicon Valley senior-engineer candor ('skipping the TED-talk applause', 'ghosted my LinkedIn messages before four o'clock').",
                },
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Calls Roman his lifelong mentor and savior.",
                    "original_chosen_reaction": "Speaks strictly as an equal friend looking back fondly on October's loud jacket ('Safe sleep tonight, friend').",
                    "new_light_reframe": "Completes Dennis's Beat 1 -> Beat 187 character arc into total peer parity.",
                    "voice_fingerprint_check": "Grounded, wry San Jose engineer warmth ('hoping a loud jacket would make me feel less invisible').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Dennis call him 'friend' after four months from Beat 1's mahogany bar lands deeper than any courtroom win.",
                    "whole_life_pressure": "Paying March studio rent ($1,100) and local court filing costs ($480) tomorrow morning; Hannah's flight lands at 6:40 PM MST.",
                    "sensory_perceptions": {
                        "sight": "Three steady, unbought friends around a San Jose redwood table.",
                        "hearing": "Quiet night traffic humming softly past Ray's alley glass.",
                        "touch_and_kinesthetics": "Relaxed shoulders resting back against a folding steel chair.",
                        "smell": "Warm roasted coffee and night desert coolness.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 1 Dennis climbing the Strip lounge terrace steps clutching an untouched club soda."],
                    "emotions": {"surface_emotion": "quiet_grounded_warmth", "hidden_underlying_emotion": "profound_unspoken_fulfillment_in_craft_and_peers"},
                    "needs": ["Settle March studio rent cleanly tomorrow morning and meet Hannah at Sky Harbor"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Wry cynical satisfaction watching a Silicon Valley wellness franchise implode while he stayed clean in Austin freight.",
                    "whole_life_pressure": "A slick L.A. streaming documentary producer (Nolan Becker) offering him $25,000 cash for old 2024 Rio footage.",
                    "sensory_perceptions": {"sight": "Nolan Becker's embossed email PDF on his Austin freight monitor.", "hearing": "Diesel trucks idling outside his loading dock.", "touch_and_kinesthetics": "Warm paper coffee cup.", "smell": "Diesel and printer ink.", "taste": "Gas-station coffee."},
                    "triggered_memories": ["Beat 59 sliding $100 across the Sahara Avenue diner counter to settle Beat 1's Carbone steak wager."],
                    "emotions": {"surface_emotion": "abrasive_cynical_amusement", "hidden_underlying_emotion": "grudging_temptation_at_25k_easy_cash"},
                    "needs": ["Warn Roman bluntly tomorrow morning before deciding whether to sell Becker his Rio stories"],
                    "intentions": "Call Roman at 11:30 AM MST Wednesday from his Austin freight office.",
                    "internal_monologue": "Twenty-five grand cash to talk trash about Vegas on streaming television? Half of me wants to take it, and the other half owes Halek one fair heads-up since he kept me off a subpoena.",
                    "offscreen_activity": "Reads streaming producer Nolan Becker's $25,000 Rio footage pitch in his Austin freight office.",
                },
            ],
        },
        "screenplay_beat": {"script": s187},
        "player_handoff": {
            "active_dilemma": "Priya, Dennis, Maya, and Jonah's Season 3 arcs close with full realistic weight as Tuesday wraps.",
            "prompt": "Sixteen hours and forty-five minutes later at Wednesday 11:30 AM MST, balance your March roastery rent ledger and answer an unexpected Austin call from Tarek Haddad alongside a fresh inbox offer.",
        },
    }
    beats.append((p187, b187))

    # =========================================================================
    # BEAT 188: The Paper Trail to Austin and Chicago
    # (Wed Mar 3, 2027, 11:30 AM MST / 1:30 PM EST / 18:30 UTC - Scottsdale Roastery)
    # =========================================================================
    p188 = (
        "Sixteen hours and forty-five minutes later at Wednesday, March 3, 2027 at 11:30 AM MST (1:30 PM EST, 18:30 UTC), I hand Ray Mendoza my March studio rent check for one thousand one hundred dollars beside four hundred eighty dollars in local Arizona filing and copy reimbursements, bringing my honest solvent checking ledger cleanly from five thousand five hundred nineteen down to three thousand nine hundred thirty-nine dollars with zero debt and zero corporate favors. "
        "Before I close my laptop, two sharp notifications land within sixty seconds: a brief off-shift text from Valeria confirming Arizona and New York prosecutors formally opened Greg Halvorsen's witness-tampering file, followed by an unexpected Austin area code ringing straight onto my phone from Tarek Haddad right beside a fresh email from Los Angeles prestige streaming producer Nolan Becker offering me forty thousand dollars in executive-consultant fees for camera access inside Ray's twelve-chair Scottsdale room ahead of May's Federal Trade Commission hearings. "
        "Picking up Tarek's line on speaker beside Ray's espresso grinder with dry Season One clarity, I skip every pleasantry: "
        "\"Three thousand nine hundred thirty-nine dollars in checking after paying Ray's March rent clean, Tarek, and you picked an interesting morning to dial Scottsdale from Austin. "
        "I am staring right now at an email from a Los Angeles streaming producer named Nolan Becker offering forty thousand dollars to stick Netflix-grade cameras inside these twelve folding chairs ahead of May's FTC hearings. "
        "Tell me straight without spinning it: did Brent Gallagher's funeral make you sentimental in Texas, or did Nolan Becker already call your freight office waving cash for our old twenty twenty-four Rio tapes?\""
    )
    s188 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE MORNING",
        "",
        "Sun slants across Roman's $3,939 checking ledger and Nolan Becker's glowing email. RAY MENDOZA folds his $1,100 rent check as TAREK HADDAD (V.O.) laughs dryly on speaker.",
        "",
        "ROMAN",
        "Three thousand nine hundred thirty-nine dollars in checking after paying Ray's March rent clean, Tarek, and you picked an interesting morning to dial Scottsdale from Austin. I am staring right now at an email from a Los Angeles streaming producer named Nolan Becker offering forty thousand dollars to stick Netflix-grade cameras inside these twelve folding chairs ahead of May's FTC hearings. Tell me straight without spinning it: did Brent Gallagher's funeral make you sentimental in Texas, or did Nolan Becker already call your freight office waving cash for our old twenty twenty-four Rio tapes? "
        + sc("W", "person_or_agent", "pc_roman", 50, {"emotional": "quiet_grounded_warmth -> dry_alert_clarity", "knowledge_gained": "paid_1100_march_rent_and_480_filing_costs_checking_at_3939_received_nolan_becker_40k_doc_pitch"}, "Roman settles March rent and court costs cleanly leaving $3,939 checking just as Nolan Becker's $40k streaming doc pitch arrives"),
        "",
        "TAREK (V.O.)",
        "Ha! Still sharper than you look in a flannel shirt, Halek. First, thanks for burying Brent Gallagher before my Austin phone rang again; watching a six-million-dollar wellness club implode in thirty-six hours made my Tuesday coffee taste fantastic. Second, yes: Nolan Becker called my freight desk at nine a.m. Central offering twenty-five thousand dollars cash for my on-camera version of Las Vegas, Rio, and how 'Saint Roman' really built Velvet before discovering religion! "
        + sc("M", "person_or_agent", "npc_tarek", 50, {"emotional": "wry_cynical_amusement -> candid_mercenary_warning", "knowledge_gained": "nolan_becker_offered_25k_for_on_camera_rio_story_ahead_of_ftc_hearings"}, "Tarek warns Roman bluntly that streaming producer Nolan Becker is paying $25k to put old Vegas Rio history on television"),
        "",
        "TAREK (V.O.)",
        "And don't get misty thinking I called to ask your permission, partner. I stayed clean in freight sales, I settled my Carbone steak bet in November, and twenty-five grand buys a lot of peace in Texas. Just giving you one fair heads-up before I decide: Becker already reached out to Jonah Beckwith's lawyer in Chicago too. Whether you take his forty grand or slam your roastery door in his face, somebody is turning your twelve folding chairs into streaming television by May! "
        + sc("N", "rule_or_effect", "trg_s4_documentary_spotlight_temptation", 75, {"name": "The Streaming Glass House", "activation_status": "active", "condition": "Los Angeles streaming documentary producer Nolan Becker offers Roman $40,000 for camera access inside Ray Mendoza's 12-chair Scottsdale studio while courting Tarek Haddad ($25,000) and Dr. Jonah Beckwith to produce a sensationalized three-part series ('Seduction Coach vs. Silicon Valley') timed for May's FTC hearings, threatening student privacy, Ray's roastery peace, and Hannah's independent Washington/Brussels desk.", "exceptions": ["Roman can refuse studio camera access outright, yet Becker remains legally free to interview Tarek, Jonah, or public figures outside the roastery", "Student confidentiality and Hannah's editorial firewall bar any coordinated media packaging"], "hard_invariants": ["Roman never puts cameras inside his twelve-chair Scottsdale room or monetizes student vulnerability", "Ray Mendoza keeps commercial camera crews out of his roastery"], "intensity_driver": "becker_40k_studio_offer_plus_25k_tarek_pitch_timed_for_may_ftc", "cooldown_or_timer_hours": 336.0}, "Streaming producer Nolan Becker plants Season 4's spotlight temptation targeting Roman's 12 chairs, Tarek, and Jonah ahead of May FTC hearings", trigger_id="trg_s4_documentary_spotlight_temptation", targets=["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"]),
        "",
        "Tarek clicks off with a dry chuckle. Ray Mendoza glances down at Roman's glowing screen beside Valeria's prosecution text and shakes his head calmly.",
        "",
        "RAY MENDOZA",
        "Valeria says Arizona and New York prosecutors already opened Greg Halvorsen's witness-tampering file, and five minutes later Hollywood wants to turn my coffee shop into a reality set for forty grand. You turned down forty-five thousand from Halvorsen in November, kid. Tell me you're not even thinking about letting boom mics near Kyle's chair before you go pick Hannah up at Sky Harbor tonight.",
    ])
    b188 = {
        "turn_metadata": {
            "beat_id": 188,
            "scene_title": "The Paper Trail to Austin and Chicago",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-03-03T18:30:00Z",
            "in_world_day_label": "Wednesday, Mar 03, 2027 - 11:30 AM MST / 1:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "16 hours 45 minutes",
            "calendar_check": "Advances monotonically +16h45m from Beat 187 (2027-03-03T01:45Z -> 18:30Z = Wed Mar 3, 11:30 AM MST / 1:30 PM EST).",
            "why_cut_here": "Cuts cleanly after balancing Roman's real modest checking ledger ($3,939), confirming Halvorsen's active two-state prosecution, and planting Season 4 Hook #2 (Nolan Becker's streaming documentary temptation echoing Beat 60's $45k test).",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tarek wants to give Roman one unsentimental heads-up while weighing $25k cash; Nolan Becker wants to monetize Roman's 12-chair craft as streaming drama; Ray wants boom mics kept permanently out of his roastery.",
                    "what_if_they_fail": "Even if Roman refuses $40k, Becker still films Tarek and Jonah ahead of May's FTC hearings, weaponizing Roman's Vegas past on national television.",
                    "why_now": "Sixteen hours after Alder's libel withdrawal and FTC referral made Roman's story global news.",
                },
                "value_charge_flip": "post_victory_peace: quiet_3939_solvency -> streaming_spotlight_and_ftc_pressure_rising",
                "active_opposition_and_clock": "Nolan Becker's $40k studio pitch + $25k Tarek offer timed for May 2027 FTC behavioral-design hearings.",
                "someone_behaves_badly": "Tarek makes zero apology for seriously considering $25,000 cash to dish old 2024 Rio dirt on streaming television.",
            },
            "core_problem": "IS: Defeating a $6M syndicate in daylight turns a quiet twelve-chair teacher into irresistible streaming-television bait. SHOULD: Protect the sacred privacy of twelve ordinary chairs even when turning down $40,000 means letting Tarek control the camera narrative.",
            "pressure_and_dilemma": "Turn down $40,000 cleanly to protect Kyle and twelve chairs, knowing Nolan Becker will film Tarek and Jonah anyway right alongside May's FTC hearings.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Hannah lands at Sky Harbor at 6:40 PM MST; Nolan Becker's streaming series threatens fresh media-overlap friction with Hannah's FTC beat."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "May's FTC hearings directly fuel Nolan Becker's streaming documentary bid."},
            ],
            "who_knows_what": {
                "npc_tarek": {
                    "knows": ["Meridian collapsed completely", "Nolan Becker offered him $25,000 for Rio stories and reached out to Jonah Beckwith's lawyer"],
                    "falsely_believes": ["Roman might actually be tempted by $40,000 and national fame now that he's broke"],
                    "hides": ["Genuine wry respect that Roman never traded away his core craft"],
                    "must_not_know": ["About Hannah flying to Phoenix tonight"],
                    "nested_tom": ["Tarek knows giving Roman one straight warning settles whatever unspoken ledger stayed open from Las Vegas."],
                },
                "npc_ray_mendoza": {
                    "knows": ["March rent $1,100 cleared cleanly", "Valeria confirmed two-state prosecutors opened Halvorsen's witness-tampering file", "Nolan Becker offered $40k to film inside the roastery"],
                    "falsely_believes": ["Saying no to Becker makes Hollywood walk away permanently"],
                    "hides": ["Quiet protective fierceness for his neighborhood coffee shop"],
                    "must_not_know": ["That Becker is already courting Tarek and Jonah regardless"],
                    "nested_tom": ["Ray trusts Roman's Season 1 Beat 60 backbone completely."],
                },
            },
            "cause_and_effect": "Season 3's three-court sweep and Beat 186 FTC referral -> Because international headlines paint Roman as the ex-coach who beat Silicon Valley, streaming producer Nolan Becker pitches $40k to Roman and $25k to Tarek -> Roman carries both Season 4 horizons home to meet Hannah tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Turns down the $25,000 out of sudden noble loyalty to Roman.",
                    "original_chosen_reaction": "Admits bluntly he might take $25,000 cash because it buys peace in Texas, giving Roman one unsentimental warning without asking permission.",
                    "new_light_reframe": "100% faithful to Tarek's Beat 1 -> Beat 59 -> Beat 131 unsentimental mercenary charm.",
                    "voice_fingerprint_check": "Sharp, abrasive ex-partner cadence ('Still sharper than you look in a flannel shirt', 'twenty-five grand buys a lot of peace in Texas').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Recognizing Beat 60's exact $45,000 temptation wearing a tasteful prestige-documentary sweater sharpens his clarity instantly.",
                    "whole_life_pressure": "$3,939 honest checking; cleaning his apartment before picking Hannah up at Sky Harbor at 6:40 PM MST.",
                    "sensory_perceptions": {
                        "sight": "Nolan Becker's slick pitch glowing beside Ray's folded $1,100 rent check.",
                        "hearing": "Tarek's laugh cutting off into warm roaster bean clatter.",
                        "touch_and_kinesthetics": "Plain pen cap clicking shut in his palm.",
                        "smell": "Guatemalan roast and sunlit wood.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 60 sliding Greg Halvorsen's $45,000 luxury retreat check straight back across this exact counter."],
                    "emotions": {"surface_emotion": "dry_alert_clarity", "hidden_underlying_emotion": "calm_certainty_that_twelve_chairs_are_never_for_sale"},
                    "needs": ["Pick Hannah up at Sky Harbor and lay both Season 4 horizons plainly on the kitchen table tonight"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Anticipation mixed with real fatigue stepping onto an afternoon economy flight west.",
                    "whole_life_pressure": "Boarding LGA-PHX with her return Sunday morning ticket already locked and Claire's FTC briefing folder zipped in her tote.",
                    "sensory_perceptions": {"sight": "Runway snow melting outside LaGuardia gate windows.", "hearing": "Boarding group chime.", "touch_and_kinesthetics": "Canvas tote strap heavy over her wool shoulder.", "smell": "Terminal coffee.", "taste": "Sparkling lemon water."},
                    "triggered_memories": ["Beat 125 landing in Phoenix after Season 2's sweep with zero illusions about Manhattan distance."],
                    "emotions": {"surface_emotion": "tired_steady_warmth", "hidden_underlying_emotion": "real_longing_for_unhurried_phoenix_night"},
                    "needs": ["Land in Phoenix at 6:40 PM MST and talk honestly about May without polite hedging"],
                    "intentions": "Read one non-work paperback on the plane and leave Manhattan behind until Sunday.",
                    "internal_monologue": "Forty-eight hours off the clock, return ticket already paid for Sunday morning, and Claire's FTC beat waiting Monday. I am not pretending twenty-four hundred miles got shorter, and I still cannot wait to see his face outside baggage claim.",
                    "offscreen_activity": "Boards her afternoon economy flight from LaGuardia to Phoenix Sky Harbor.",
                },
            ],
        },
        "screenplay_beat": {"script": s188},
        "player_handoff": {
            "active_dilemma": "Roman's honest checking sits at $3,939 after March rent, Halvorsen faces two-state prosecution, and streaming producer Nolan Becker's $40k documentary offer plants Season 4's second hook alongside May's FTC hearings.",
            "prompt": "Seven hours and forty-five minutes later at Wednesday 7:15 PM MST inside your Phoenix apartment after picking Hannah up from Sky Harbor, put real calendars, Sunday's return ticket, and both Season 4 horizons squarely on the kitchen table.",
        },
    }
    beats.append((p188, b188))

    return beats


def _build_beats_189_192() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 189: Sunday Boarding Pass on Oak
    # (Wed Mar 3, 2027, 7:15 PM MST / 9:15 PM EST / Thu 02:15 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p189 = (
        "Seven hours and forty-five minutes later at Wednesday, March 3 at 7:15 PM MST (9:15 PM EST, Thursday 02:15 UTC), warm evening air drifts across my plain Phoenix kitchen thirty-five minutes after I picked Hannah up outside Sky Harbor Terminal Four. "
        "Two neighborhood takeout boxes cool lightly beside Hannah's worn canvas tote, her printed Sunday morning LaGuardia return boarding pass, and our paper wall calendar circled cleanly in black ink on March nineteenth through twenty-fifth, while Nolan Becker's printed forty-thousand-dollar streaming documentary email rests flat beside my ringless left hand. "
        "Skipping every polite detour because our bi-coastal pact dies the minute either of us hides real weight behind easy charm, I set two glasses of cold lemon seltzer onto the oak and lay both spring horizons straight between us: "
        "\"Forty-eight hours off Arthur's clock, Sunday's return boarding pass right beside our March nineteenth week in black ink, and zero fairy tales pretending Manhattan suddenly moved next door to Maricopa County. "
        "Here is everything sitting on my side of the table before we switch both phones dark for the night: my checking sits at three thousand nine hundred thirty-nine dollars after paying Ray's March rent clean, a Los Angeles producer named Nolan Becker just offered me forty grand to put streaming cameras inside our twelve chairs and offered Tarek twenty-five grand for old twenty twenty-four Rio dirt, and Claire just handed you Washington and Brussels for May's FTC hearings. "
        "Give me your unvarnished truth across this oak, Hannah, without editing for my pride: how heavy does spring actually look from West Twenty-Third Street right now?\""
    )
    s189 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - EVENING",
        "",
        "Low amber light warms plain oak beside Hannah's Sunday return boarding pass, their circled March 19 calendar, and Nolan Becker's printed email. HANNAH slides off her wool coat.",
        "",
        "ROMAN",
        "Forty-eight hours off Arthur's clock, Sunday's return boarding pass right beside our March nineteenth week in black ink, and zero fairy tales pretending Manhattan suddenly moved next door to Maricopa County. Here is everything sitting on my side of the table before we switch both phones dark for the night: my checking sits at three thousand nine hundred thirty-nine dollars after paying Ray's March rent clean, a Los Angeles producer named Nolan Becker just offered me forty grand to put streaming cameras inside our twelve chairs and offered Tarek twenty-five grand for old twenty twenty-four Rio dirt, and Claire just handed you Washington and Brussels for May's FTC hearings. Give me your unvarnished truth across this oak, Hannah, without editing for my pride: how heavy does spring actually look from West Twenty-Third Street right now?",
        "",
        "Hannah lifts Nolan Becker's printed pitch by one corner, letting out a sharp, dry laugh with real edge underneath.",
        "",
        "HANNAH",
        "Forty thousand dollars to stick Netflix boom mics over Kyle's folding chair while Tarek sells Rio anecdotes for twenty-five grand? Careful, Halek: you threw away a hammered silver ring in October and refused forty-five grand from Halvorsen in November. Don't trade your velvet blazer for a tasteful charcoal documentary hoodie in May just because Hollywood knows how to flatter an anti-hero! "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"location": "roman_phoenix_apartment_kitchen", "emotional": "tired_steady_warmth -> candid_unsentimental_friction", "knowledge_gained": "nolan_becker_pitched_roman_40k_and_tarek_25k_ahead_of_may_ftc_hearings"}, "Hannah arrives in Phoenix on 48h comp time and challenges Roman directly over Nolan Becker's streaming pitch"),
        "",
        "She sets the printed pitch flat, tapping her Sunday return boarding pass with quiet, stripped honesty.",
        "",
        "HANNAH",
        "Now here is my side without pretending distance got romantic overnight: I am exhausted, Roman. I spent six straight days staring down fifteen million dollars in libel threats, smiling politely across mahogany while pretending I didn't miss the sound of your voice in my own kitchen. Taking Claire's Washington and Brussels FTC beat means another spring of economy flights, Arthur Glick disclosure sheets, and guarding our boundaries while federal staff subpoena witnesses who look a lot like you. I am not asking you to shrink your twelve chairs, and I am not quitting West Twenty-Third Street. That still costs real sleep.",
        "",
        "She reaches across the oak, resting her warm palm lightly atop Roman's ringless wrist beside the circled March nineteenth square.",
        "",
        "HANNAH",
        "Tell me you're killing Nolan Becker's studio cameras tomorrow morning so nobody puts twelve honest men on streaming television, then let's eat warm noodles, power both phones completely dark on this oak, and stop talking about May until sunrise. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 50, {"activation_status": "firing", "intensity_level": "honest_phoenix_parity_sunday_return_and_march_19_locked_without_fairytale_erasure"}, "Roman and Hannah reaffirm their bi-coastal daylight pact honestly naming Sunday's return ticket and May's FTC distance cost", trigger_id="trg_s2_bicoastal_firewall_pact"),
    ])
    b189 = {
        "turn_metadata": {
            "beat_id": 189,
            "scene_title": "Sunday Boarding Pass on Oak",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-04T02:15:00Z",
            "in_world_day_label": "Wednesday, Mar 03, 2027 - 7:15 PM MST / 9:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 45 minutes",
            "calendar_check": "Advances monotonically +7h45m from Beat 188 (2027-03-03T18:30Z -> 2027-03-04T02:15Z = Wed Mar 3, 7:15 PM MST / 9:15 PM EST).",
            "why_cut_here": "Cuts cleanly after honest friction and adult parity over Sunday's return boarding pass, May's FTC distance, and Nolan Becker's streaming pitch, opening directly into an earned unhurried Phoenix night.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants unvarnished candor about what spring costs; Hannah wants Roman to stay immune to Hollywood flattery and own the real exhaustion of 2,400 miles without polite illusions.",
                    "what_if_they_fail": "Polite distance or quiet resentment rots their bi-coastal pact from inside before May even starts.",
                    "why_now": "First unguarded evening together after 36 hours across three courts and six days of blackout.",
                },
                "value_charge_flip": "bi_coastal_distance: unspoken_fatigue -> named_honestly_and_shared",
                "active_opposition_and_clock": "Sunday morning LGA return flight; May FTC/EU behavioral-design beat; Nolan Becker's streaming documentary.",
                "someone_behaves_badly": "Hannah sharpens her needle right away over Nolan Becker ('Don't trade your velvet blazer for a tasteful charcoal documentary hoodie in May'), testing Roman's vanity before relaxing.",
            },
            "core_problem": "IS: Winning Season 3 does not shrink 2,400 miles between Phoenix and Manhattan or silence new fame traps. SHOULD: Adult love survives by naming distance and temptation flat on the table rather than pretending they vanished.",
            "pressure_and_dilemma": "Hold both careers intact across 2,400 miles without asking either partner to shrink their craft.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Both adults honor brutal honesty on Sunday's return flight and March 19 calendar without shrinking either craft."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Hannah names the real weight of leading Claire's Washington/Brussels FTC beat this spring."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Hannah challenges Roman squarely on Nolan Becker's $40k streaming pitch before agreeing to turn both phones dark."},
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman's checking is $3,939 after March rent", "Nolan Becker offered Roman $40k and Tarek $25k", "Her Sunday LGA return flight and March 19 week are locked on paper"],
                    "falsely_believes": ["Nolan Becker won't bother contacting West 23rd Street directly"],
                    "hides": ["Deep physical relief finally touching Roman's wrist without an emergency blackout clock ticking"],
                    "must_not_know": ["That WSJ is about to leak the preliminary May FTC witness list tomorrow evening"],
                    "nested_tom": ["Hannah knows Roman respects her sharpness precisely because she never lets him drift into saintly theater."],
                },
            },
            "cause_and_effect": "Beat 186 blackout lift + Beat 188 Nolan Becker pitch -> Because Roman and Hannah name Sunday's flight, May's FTC beat, and Becker's $40k bait cleanly across oak with zero illusion, real emotional parity opens -> They power both phones dark for an earned Phoenix night.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Melts silently into his arms pretending distance doesn't hurt.",
                    "original_chosen_reaction": "Needles him sharply about Nolan Becker's 'tasteful charcoal documentary hoodie' and bluntly names how much sleep Manhattan-Phoenix costs before resting her palm on his wrist.",
                    "new_light_reframe": "Makes the coming intimacy 100% earned adult parity rather than fairytale fluff.",
                    "voice_fingerprint_check": "Crisp, wry, unsentimental journalist candor ('That still costs real sleep', 'tasteful charcoal documentary hoodie').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Her sharp joke about a charcoal documentary hoodie makes him grin inwardly; nobody else keeps him as honest.",
                    "whole_life_pressure": "Refusing Nolan Becker in writing tomorrow morning; zero docket clocks until Thursday.",
                    "sensory_perceptions": {
                        "sight": "Hannah's dark hair loose from her flight beside the circled March 19 calendar and Sunday boarding pass.",
                        "hearing": "Quiet desert breeze brushing palm fronds outside the kitchen window.",
                        "touch_and_kinesthetics": "Warm steady pressure of her palm resting atop his ringless wrist.",
                        "smell": "Warm sesame noodles and lemon seltzer.",
                        "taste": "Crisp citrus water.",
                    },
                    "triggered_memories": ["Beat 7 Peppermint Diner booth realizing she would never flatter him to keep the peace."],
                    "emotions": {"surface_emotion": "warm_unguarded_steadiness", "hidden_underlying_emotion": "deep_quiet_hunger_and_parity"},
                    "needs": ["Eat cleanly, power both phones dark on the oak, and take their earned Phoenix night without rushing"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Six days of newsroom armor sliding off the second she touches his wrist with no stopwatch ticking.",
                    "whole_life_pressure": "Sunday 7:00 AM Sky Harbor return flight to Brooklyn; Monday FTC briefing on West 23rd Street.",
                    "sensory_perceptions": {
                        "sight": "Roman's ringless left hand resting calm beside the plain kitchen calendar.",
                        "hearing": "Low hum of his Phoenix refrigerator and quiet evening street.",
                        "touch_and_kinesthetics": "Warm skin beneath his rolled shirt cuff under her fingertips.",
                        "smell": "Warm garlic noodles, cedar soap, and dry desert dusk.",
                        "taste": "Cold lemon seltzer.",
                    },
                    "triggered_memories": ["Beat 169 Greenpoint rain wishing they had one single night without a ten a.m. retraction deadline."],
                    "emotions": {"surface_emotion": "candid_unsentimental_friction", "hidden_underlying_emotion": "unguarded_longing_for_unhurried_closeness"},
                    "needs": ["Power both phones dark and spend a slow, unperformed night in Phoenix"],
                    "intentions": "Share dinner, kill both phones on the oak, and pull Roman toward the bedroom without hedging.",
                    "internal_monologue": "No ten a.m. retraction clock, no federal deposition, no Arthur stopwatch tonight. Just warm noodles, dark phones, and two stubborn adults who earned every quiet hour until Sunday.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s189},
        "player_handoff": {
            "active_dilemma": "Roman and Hannah named Sunday's return ticket, May's FTC beat, and Nolan Becker's $40k temptation honestly on the kitchen oak; both phones are ready to power dark.",
            "prompt": "Two hours later at 9:10 PM MST inside your quiet Phoenix bedroom, meet Hannah unhurried with zero clocks, zero blackouts, and nothing held back.",
        },
    }
    beats.append((p189, b189))

    # =========================================================================
    # BEAT 190: Nothing Borrowed, Nothing Held Back
    # (Wed Mar 3, 2027, 9:10 PM MST / 11:10 PM EST / Thu 04:10 UTC - Roman's Phoenix Bedroom)
    # (50% Non-Graphic Soft-Erotic Literary Prose / 50% Crisp HBO Fade-to-Black)
    # =========================================================================
    p190 = (
        "One hour and fifty-five minutes later at Wednesday, March 3 at 9:10 PM MST (11:10 PM EST, Thursday 04:10 UTC), both of our phones rest powered completely dark out on the kitchen oak beside empty noodle bowls while a single low amber bedside lamp casts warm gold across plain cotton sheets in my quiet Phoenix bedroom. "
        "Zero Arthur Glick stopwatch, zero morning retraction ultimatum, and zero federal deposition waiting at dawn, only desert night air cooling the open sill and Hannah turning softly inside my reach as I ease her dark travel crewneck gently over her shoulders onto the chair. "
        "Settling both warm palms steady along her waist and ribs, I tilt her chin lightly toward mine and trace slow, unhurried warmth with my lips from the corner of her mouth down the soft curve of her neck and collarbone, speaking low right against her warm skin: "
        "\"No emergency blackout, no hotel carpet, and no alarm set for six a.m. tomorrow, Hannah. "
        "Thirty-six hours across three courts are finished, Nolan Becker gets his polite refusal in the morning, and nobody in New York, Scottsdale, or Washington owns a single second of tonight. "
        "Stay right here inside my hands, let your breath slow against my collarbone, and let me hold you all night without rushing past a single inch of this.\""
    )
    s190 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, BEDROOM - NIGHT",
        "",
        "Amber lamplight warms cotton linen as Roman eases HANNAH's sweater aside, palms steady at her waist, lips brushing her throat and collarbone.",
        "",
        "ROMAN",
        "No emergency blackout, no hotel carpet, and no alarm set for six a.m. tomorrow, Hannah. Thirty-six hours across three courts are finished, Nolan Becker gets his polite refusal in the morning, and nobody in New York, Scottsdale, or Washington owns a single second of tonight. Stay right here inside my hands, let your breath slow against my collarbone, and let me hold you all night without rushing past a single inch of this. "
        + sc("M", "person_or_agent", "pc_roman", 50, {"location": "roman_phoenix_apartment_bedroom", "emotional": "warm_unguarded_steadiness -> unhurried_sensual_presence"}, "Roman drops all Season 3 courtroom tension into unhurried, unperformed intimacy with Hannah"),
        "",
        "Hannah slides warm palms beneath his unbuttoned shirt, kissing him deeply.",
        "",
        "HANNAH",
        "First night in two weeks nobody is logging what hour my shoes came off, Halek, so stop talking about courthouses and kiss me again right there along my jawline. Feel how warm your hands go against my ribs and waist the second all that courtroom steel finally leaves your shoulders. Slow down, Roman; let your fingertips trace quiet warmth down my spine while your mouth lingers along my neck and shoulder, zero armor left between us and zero Manhattan cabs idling downstairs. All week I sat behind mahogany pretending I wasn't counting the hours until I could feel your hands right here. "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"location": "roman_phoenix_apartment_bedroom", "emotional": "candid_unsentimental_friction -> unhurried_sensual_parity"}, "Hannah meets Roman completely unguarded in quiet Phoenix closeness"),
        "",
        "His lips trace her collarbone as her fingers thread his hair.",
        "",
        "HANNAH",
        "Right there, Roman, keep your palms steady along my hips and your lips unhurried against mine until every conference table on West Twenty-Third Street drops straight off the map. Warm skin pressed close under plain cotton, desert wind moving cool past the blinds, two stubborn adults who walked through three states without breaking a single promise to each other or shrinking an inch of who we are. Stay right here against me.",
        "",
        "She eases him onto the pillows, kissing him softly before clicking the lamp dark.",
        "",
        "HANNAH",
        "Nothing borrowed, nothing performed, and nothing held back tonight, Roman. Keep your breath warm along my throat and your hands close around my waist until Arizona morning crosses that wall. Hold me right here.",
        "",
        "FADE TO BLACK.",
    ])
    b190 = {
        "turn_metadata": {
            "beat_id": 190,
            "scene_title": "Nothing Borrowed, Nothing Held Back",
            "location_id": "roman_phoenix_apartment_bedroom",
            "in_world_timestamp": "2027-03-04T04:10:00Z",
            "in_world_day_label": "Wednesday, Mar 03, 2027 - 9:10 PM MST / 11:10 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 55 minutes",
            "calendar_check": "Advances monotonically +1h55m from Beat 189 (2027-03-04T02:15Z -> 04:10Z = Wed Mar 3, 9:10 PM MST / 11:10 PM EST).",
            "why_cut_here": "Executes the 50% non-graphic soft-erotic literary prose / 50% crisp HBO fade-to-black intimacy rule cleanly before cutting directly into Thursday morning aftermath.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both Roman and Hannah want one completely unperformed, unhurried night off every legal and editorial clock after surviving Season 3 intact.",
                    "what_if_they_fail": "Distance and work turn their relationship strictly transactional.",
                    "why_now": "First night in two weeks with zero blackout clock, zero subpoena, and zero morning flight.",
                },
                "value_charge_flip": "relational_bond: tested_by_three_courts -> grounded_unperformed_intimacy",
                "active_opposition_and_clock": "Quietly suspended until Thursday daylight brings Nolan Becker's refusal and May's FTC consultations.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: High-stakes legal and journalistic walls train adults to stay armored even in private. SHOULD: Earned consent, honesty, and skin-to-skin warmth reclaim private presence without erasing tomorrow's real calendars.",
            "pressure_and_dilemma": "Stay completely present in tonight's warmth while accepting Sunday's boarding pass remains real.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Zero conflict docket active; unguarded emotional and physical parity honors the pact's core daylight truth."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Phones powered dark on kitchen oak; Washington and Brussels pause cleanly until morning."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "suppressed_by_context", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Roman commits to sending Nolan Becker his polite written refusal in daylight."},
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Both phones are dark on the kitchen oak", "Zero court or newsroom clocks run tomorrow morning", "Roman is refusing Nolan Becker's studio cameras"],
                    "falsely_believes": ["Tomorrow morning will stay completely quiet from Washington"],
                    "hides": ["Nothing left guarded tonight"],
                    "must_not_know": ["That Miriam Cho will receive FTC April/May witness consultation dates tomorrow morning"],
                    "nested_tom": ["Hannah feels the difference between Vegas performance and Roman's completely unguarded hands."],
                },
            },
            "cause_and_effect": "Beat 189 honest naming of Sunday's ticket and May's FTC beat -> Because neither hides doubt behind polite distance, both phones go dark into earned unhurried intimacy -> Crisp HBO fade-to-black cuts directly into Thursday morning daylight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Overwrought melodramatic poetry or graphic anatomical prose.",
                    "original_chosen_reaction": "Wry, grounded, warm soft-erotic literary intimacy ('stop talking about courthouses and kiss me again right there along my jawline') transitioning smoothly into HBO fade-to-black.",
                    "new_light_reframe": "Balances genuine sensuality with total character voice consistency.",
                    "voice_fingerprint_check": "Distinct Hannah Cole voice even in intimate quiet ('First night in two weeks nobody is logging what hour my shoes came off').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Total absence of Vegas scoring or mental rehearsal; pure present touch.",
                    "whole_life_pressure": "Zero clocks until Thursday sunrise.",
                    "sensory_perceptions": {
                        "sight": "Amber lamplight softening her collarbone and dark hair against plain cotton pillows.",
                        "hearing": "Quiet desert breeze past the open sill and her steady warm breath.",
                        "touch_and_kinesthetics": "Warm skin along her waist and ribs beneath his steady palms.",
                        "smell": "Clean wool, subtle cedar soap, and warm skin.",
                        "taste": "Soft warmth of her lips.",
                    },
                    "triggered_memories": ["Beat 39 Noe Valley realizing how quiet a room feels when neither person is keeping score."],
                    "emotions": {"surface_emotion": "unhurried_sensual_presence", "hidden_underlying_emotion": "deep_unarmored_tenderness"},
                    "needs": ["Stay fully present through the night"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Complete physical release of six days' Manhattan libel stress.",
                    "whole_life_pressure": "None until morning coffee.",
                    "sensory_perceptions": {
                        "sight": "Low amber light fading smoothly as she clicks the lamp switch.",
                        "hearing": "Soft click of the brass switch and quiet breathing.",
                        "touch_and_kinesthetics": "His steady warm hands along her waist and hips, lips lingering along her throat.",
                        "smell": "Clean cotton sheets and warm desert night.",
                        "taste": "Warm kiss.",
                    },
                    "triggered_memories": ["Beat 55 Phoenix motel room choosing real closeness over guarded distance."],
                    "emotions": {"surface_emotion": "unhurried_sensual_parity", "hidden_underlying_emotion": "quiet_certainty_in_this_man"},
                    "needs": ["Hold Roman close without hedging until sunrise"],
                    "intentions": "Click the lamp dark and stay in his arms all night.",
                    "internal_monologue": "Nothing borrowed, nothing performed, and nobody watching the clock. Just warm skin and real quiet until daylight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s190},
        "player_handoff": {
            "active_dilemma": "FADE TO BLACK closes their earned Phoenix night cleanly.",
            "prompt": "Fade in eleven hours and ten minutes later at Thursday 8:20 AM MST inside your sunlit Phoenix kitchen for morning aftermath, Nolan Becker's refusal, and Miriam Cho's FTC notice.",
        },
    }
    beats.append((p190, b190))

    # =========================================================================
    # BEAT 191: Aftermath: Daylight on Plain Oak
    # (Thu Mar 4, 2027, 8:20 AM MST / 10:20 AM EST / 15:20 UTC - Roman's Phoenix Kitchen)
    # =========================================================================
    p191 = (
        "Fade in eleven hours and ten minutes later at Thursday, March 4, 2027 at 8:20 AM MST (10:20 AM EST, 15:20 UTC) as bright Arizona sunrise pours across my plain kitchen oak beside two steaming mugs of black Guatemalan coffee. "
        "Hannah sits barefoot in one of my oversized cotton shirts and her jeans tracing a light pencil circle around our locked March nineteenth through twenty-fifth square right beside her Sunday morning LaGuardia boarding pass, while I finish typing a crisp two-sentence email refusing Nolan Becker's forty-thousand-dollar camera access inside Ray Mendoza's twelve-chair studio, knowing full well Tarek and Jonah remain free adults outside my walls. "
        "Just as I click send and Miriam Cho's brief morning text lights up confirming the Federal Trade Commission Bureau of Consumer Protection opened preliminary May witness consultation dates, I slide Hannah's mug close to her elbow and meet her morning smile without a trace of theater: "
        "\"Sent in two clean sentences, Hannah: zero cameras inside Ray's roastery, zero forty-thousand-dollar consultant fee, and Nolan Becker can go film Tarek in Austin if Tarek wants twenty-five grand for Vegas war stories. "
        "My checking sits honestly at three thousand nine hundred thirty-nine dollars, Miriam just texted that the FTC Bureau of Consumer Protection opened late-April preliminary witness consultations before May, and your Sunday morning LaGuardia pass is still sitting right beside March nineteenth in black ink. "
        "Before we waste good morning coffee worrying about Washington or Los Angeles, tell me straight what you actually want out of our last quiet Thursday in Phoenix.\""
    )
    s191 = "\n".join([
        "FADE IN:",
        "",
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Bright desert light fills plain oak. HANNAH, in an oversized cotton shirt and jeans, circles March 19 beside her Sunday ticket as Roman clicks send on Nolan Becker's refusal.",
        "",
        "ROMAN",
        "Sent in two clean sentences, Hannah: zero cameras inside Ray's roastery, zero forty-thousand-dollar consultant fee, and Nolan Becker can go film Tarek in Austin if Tarek wants twenty-five grand for Vegas war stories. My checking sits honestly at three thousand nine hundred thirty-nine dollars, Miriam just texted that the FTC Bureau of Consumer Protection opened late-April preliminary witness consultations before May, and your Sunday morning LaGuardia pass is still sitting right beside March nineteenth in black ink. Before we waste good morning coffee worrying about Washington or Los Angeles, tell me straight what you actually want out of our last quiet Thursday in Phoenix. "
        + sc("W", "object", "obj_becker_refusal_email", 50, {"spatial_location": "roman_sent_mail_and_nolan_becker_inbox", "functional_or_digital_state": "40k_studio_camera_access_declined_becker_still_pursuing_tarek_and_jonah"}, "Roman formally declines Nolan Becker's $40,000 studio camera pitch while acknowledging Becker remains free to film Tarek and Jonah"),
        "",
        "Hannah wraps both hands around her warm mug, glancing up with dry, sunlit warmth.",
        "",
        "HANNAH",
        "Two sentences, zero moral lecture, and you kept Kyle's chair off streaming television without flinching at forty grand. Good man, Halek, though don't kid yourself that Nolan Becker drops your name just because you slammed the roastery door; if Tarek takes twenty-five grand in Texas and Jonah talks in Chicago, you are still walking into May's FTC hearings with cameras waiting on the sidewalk! "
        + sc("N", "rule_or_effect", "trg_s4_documentary_spotlight_temptation", 50, {"activation_status": "firing", "intensity_level": "roman_declined_40k_roastery_access_becker_pivoting_to_tarek_jonah_and_ftc_sidewalk"}, "Roman refuses studio cameras yet Nolan Becker's Season 4 documentary spotlight remains live via Tarek, Jonah, and May FTC press", trigger_id="trg_s4_documentary_spotlight_temptation"),
        "",
        "MIRIAM CHO (TEXT)",
        "FYI: FTC Bureau of Consumer Protection staff confirmed preliminary behavioral-design consultation slots open late April ahead of May 2027 rulemaking hearings, and EU Digital Services Act liaisons requested public Schedule D transcripts. Enjoy Phoenix until Sunday; no action required today. "
        + sc("N", "rule_or_effect", "trg_s4_federal_behavioral_rulemaking", 50, {"activation_status": "firing", "intensity_level": "ftc_late_april_preliminary_consultations_and_eu_dsa_schedule_d_request_confirmed"}, "FTC late-April consultations and EU DSA transcript request lock Season 4's regulatory horizon", trigger_id="trg_s4_federal_behavioral_rulemaking"),
        "",
        "Hannah nudges Miriam's glowing screen two inches aside with one fingertip and grins cleanly across the oak.",
        "",
        "HANNAH",
        "Read Miriam's last four words out loud: no action required today. Neither of us owes Washington, Los Angeles, or Manhattan a single minute until Sunday morning at Sky Harbor. Here is my exact Thursday plan: we walk five miles down Camelback trail before noon, eat cheap tacos with zero notebooks, and at seven-fifty tonight we sit side by side on that exact dark walnut bar rail from December while Ray, Marcus, Evan, and Kyle wrap up dinner two booths down. Deal, maestro?",
    ])
    b191 = {
        "turn_metadata": {
            "beat_id": 191,
            "scene_title": "Aftermath: Daylight on Plain Oak",
            "location_id": "roman_phoenix_apartment_kitchen",
            "in_world_timestamp": "2027-03-04T15:20:00Z",
            "in_world_day_label": "Thursday, Mar 04, 2027 - 8:20 AM MST / 10:20 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 10 minutes",
            "calendar_check": "Advances monotonically +11h10m from Beat 190 (2027-03-04T04:10Z -> 15:20Z = Thu Mar 4, 8:20 AM MST / 10:20 AM EST).",
            "why_cut_here": "Cuts cleanly after crisp morning aftermath, Roman's written refusal of Nolan Becker's $40k camera pitch, Miriam's FTC/EU DSA confirmation, and Hannah setting tonight's 7:50 PM walnut bar rendezvous echoing Beats 64 and 128.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Nolan Becker kept permanently outside the 12-chair studio; Hannah wants realistic awareness of May's coming spotlight paired with one genuinely ordinary Thursday together.",
                    "what_if_they_fail": "They spend their last earned desert day rehearsing May's battles instead of living today.",
                    "why_now": "Morning aftermath directly following Beat 190's fade-to-black.",
                },
                "value_charge_flip": "morning_clarity: lingering_season_4_clouds -> grounded_in_ordinary_thursday",
                "active_opposition_and_clock": "Nolan Becker pivoting to Tarek and Jonah; late-April FTC consultations & EU DSA inquiry.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Turning down $40,000 protects the roastery's privacy without stopping Nolan Becker or the FTC from bringing May's spotlight anyway. SHOULD: Hold your invariants cleanly, accept what you cannot control, and live today unperformed.",
            "pressure_and_dilemma": "Enjoy one unhurried Thursday in Phoenix knowing Sunday's flight and May's national stage wait right around the corner.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "active_latent", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "March 19 week circled in pencil beside Sunday's real return ticket."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Miriam confirms late-April FTC preliminary consultations and EU DSA requests for Schedule D transcripts."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Roman declines $40k studio access cleanly while Hannah notes Becker can still film Tarek and Jonah ahead of May."},
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman refused Nolan Becker's $40k studio offer in writing", "FTC consultations open late April and EU DSA requested Schedule D", "They are meeting at the walnut bar at 7:50 PM tonight"],
                    "falsely_believes": ["Claire won't text her once before Sunday"],
                    "hides": ["Quiet, unguarded happiness sipping coffee barefoot in Phoenix morning light"],
                    "must_not_know": ["That WSJ will leak the preliminary May FTC witness list by tonight"],
                    "nested_tom": ["Hannah knows watching Roman refuse $40,000 in two dry sentences confirms every quiet promise he ever made."],
                },
            },
            "cause_and_effect": "Beat 190 earned Phoenix night -> Because Roman declines Nolan Becker's $40k cameras cleanly and Miriam confirms late-April FTC consultations require zero action today, Hannah claims one ordinary desert Thursday ending at 7:50 PM at the Season 1/2 walnut bar -> Final Season 3 Curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Tells Roman he defeated Hollywood forever with one noble email.",
                    "original_chosen_reaction": "Praises his two-sentence refusal dryly while reminding him realistically that Becker can still film Tarek in Texas and Jonah in Chicago right outside the FTC steps.",
                    "new_light_reframe": "Keeps Season 4 tension crisp and credible while earning tonight's serenity.",
                    "voice_fingerprint_check": "Grounded, affectionate Brooklyn reporter clarity ('Read Miriam's last four words out loud: no action required today').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet equilibrium sipping black coffee in bright desert light with zero armor left.",
                    "whole_life_pressure": "$3,939 honest checking; hiking Camelback trail and meeting Ray, Marcus, Evan, and Kyle at the walnut bar at 7:50 PM.",
                    "sensory_perceptions": {
                        "sight": "Morning sun warming Hannah's cotton sleeves beside two ceramic mugs and his penciled calendar.",
                        "hearing": "Distant doves cooing on the patio rail.",
                        "touch_and_kinesthetics": "Warm ceramic mug smooth in his palms.",
                        "smell": "Fresh Guatemalan dark roast.",
                        "taste": "Rich, slightly bitter black coffee.",
                    },
                    "triggered_memories": ["Beat 64 and Beat 128 at the exact Phoenix neighborhood walnut bar."],
                    "emotions": {"surface_emotion": "serene_daylight_clarity", "hidden_underlying_emotion": "quiet_gratitude_for_earned_peace"},
                    "needs": ["Spend an ordinary Thursday in Phoenix and meet at the walnut bar at 7:50 PM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Rested warmth softening every edge after six exhausting days in Manhattan.",
                    "whole_life_pressure": "Sunday return flight still real, yet wholly parked outside today.",
                    "sensory_perceptions": {
                        "sight": "Roman's calm eyes across sunlit kitchen oak.",
                        "hearing": "Soft click of her pencil landing beside March 19.",
                        "touch_and_kinesthetics": "Warm floorboards under her soles and soft cotton sleeves.",
                        "smell": "Dark coffee and warm morning air.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Beat 1 sitting on a mahogany barstool watching Roman walk down from the terrace rail."],
                    "emotions": {"surface_emotion": "sunlit_easy_warmth", "hidden_underlying_emotion": "deep_steady_affection"},
                    "needs": ["Hike Camelback, eat cheap tacos, and close the week beside Roman on dark walnut"],
                    "intentions": "Claim Thursday completely off the clock before tonight's 7:50 PM walnut bar seat.",
                    "internal_monologue": "No action required today. Best four words Miriam Cho ever typed.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s191},
        "player_handoff": {
            "active_dilemma": "Roman refused Nolan Becker's $40k cameras, Miriam confirmed late-April FTC consultations, and Thursday evening arrives at 7:50 PM at the exact Phoenix neighborhood walnut bar from Beats 64 and 128.",
            "prompt": "Eleven hours and thirty minutes later at Thursday 7:50 PM MST inside the quiet Phoenix neighborhood walnut bar, take your seat beside Hannah for the Season 3 Curtain.",
        },
    }
    beats.append((p191, b191))

    # =========================================================================
    # BEAT 192: Season 3 Curtain: Twelve Chairs and the Walnut Rail
    # (Thu Mar 4, 2027, 7:50 PM MST / 9:50 PM EST / Fri 02:50 UTC - Phoenix Neighborhood Walnut Bar)
    # (Echoes Beats 1, 64, and 128 - Unforgettable Understated HBO Season 3 Closing Image)
    # =========================================================================
    p192 = (
        "Eleven hours and thirty minutes later at Thursday, March 4, 2027 at 7:50 PM MST (9:50 PM EST, Friday 02:50 UTC), warm brass lamps pool low amber light across the exact quiet Phoenix neighborhood walnut bar where Season One closed in December and Season Two closed in January, with zero blackjack pit, zero velvet rope, zero hammered silver ring, zero biometric wristband, and zero watch-glances. "
        "This time Hannah sits right beside me on the worn leather stool with her cold lemon seltzer, her crisp paid five-dollar bill tucked under her coaster, and her capped felt-tip pen resting flat beside a plain folded cocktail napkin carrying her neat ink line: 'Phoenix, Mar 19. No cameras in the room.' "
        "Two wooden booths behind us, Ray Mendoza, Marcus, Evan Prieto, and Kyle finish laughing over cheap enchiladas with zero scripts or fourteen-hundred-dollar invoices between them, while across the dim room a nervous twenty-something couple quietly sets both phones face-down on the wood and bursts out laughing over nothing rehearsed. "
        "Lifting my untouched neat rye an inch off its coaster without checking the clock once, I catch Hannah watching that exact corner booth and speak low and dry across the dark walnut: "
        "\"No blackjack pit, no velvet rope, no prime rib at Carbone, no Presence Band buzzing on anyone's wrist, and three seasons later I still haven't checked my watch once. "
        "Look over at that corner booth, Hannah: both phones turned face-down on the wood, zero retention algorithm metering their silence, and two booths behind us Kyle and Evan look like two ordinary men who never needed a six-million-dollar franchise to sit up straight. "
        "Your Brooklyn flight boards Sunday morning, May is already knocking at the door, and tonight you're still buying your own seltzer. "
        "Give me your honest Season Three verdict on the quiet wood before West Twenty-Third Street lights up your phone.\""
    )
    s192 = "\n".join([
        "INT. PHOENIX NEIGHBORHOOD WALNUT BAR - NIGHT",
        "",
        "Brass lamps warm dark walnut beside Roman's ringless hand, rye, and HANNAH's napkin ('Phoenix, Mar 19. No cameras in the room.'). RAY, MARCUS, EVAN, and KYLE dine nearby.",
        "",
        "ROMAN",
        "No blackjack pit, no velvet rope, no prime rib at Carbone, no Presence Band buzzing on anyone's wrist, and three seasons later I still haven't checked my watch once. Look over at that corner booth, Hannah: both phones turned face-down on the wood, zero retention algorithm metering their silence, and two booths behind us Kyle and Evan look like two ordinary men who never needed a six-million-dollar franchise to sit up straight. Your Brooklyn flight boards Sunday morning, May is already knocking at the door, and tonight you're still buying your own seltzer. Give me your honest Season Three verdict on the quiet wood before West Twenty-Third Street lights up your phone.",
        "",
        "Hannah smiles warmly at Roman's empty left hand.",
        "",
        "HANNAH",
        "Four months since a loud Strip lounge, Halek, and look at the tally: a Vegas promoter stripped of his badge, a Miami voice-clone syndicate in receivership, a six-million-dollar wellness funnel buried seven-zero in Brooklyn, and you still walk out with thirty-nine hundred bucks in checking and twelve honest steel chairs. Honestly? Watching you own March twenty twenty-four in two flat sentences before a federal judge without flinching beat every champagne victory speech I have ever covered. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "phoenix_neighborhood_walnut_bar", "emotional": "serene_daylight_clarity -> quiet_enduring_presence"}, "Roman closes Season 3 at the Beat 64/128 walnut bar stripped of every Vegas prop and wristband"),
        "",
        "Her phone lights once with a text from CLAIRE BENNETT.",
        "",
        "HANNAH",
        "Right on cue, read Claire's timing: 'WSJ just leaked the preliminary May FTC behavioral-design witness list. Both our desks are on page two, and Nolan Becker's publicist already emailed West 23rd St. Enjoy Phoenix until Sunday.' Looks like Washington, Brussels, and Hollywood just queued up behind our napkin two months early. "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"location": "phoenix_neighborhood_walnut_bar", "emotional": "sunlit_easy_warmth -> serene_alert_parity", "knowledge_gained": "wsj_leaked_preliminary_may_ftc_witness_list_and_becker_emailed_west_23rd"}, "Claire alerts Hannah that WSJ leaked the May FTC witness list and Nolan Becker contacted West 23rd Street"),
        "",
        "Hannah flips her phone face-down atop the napkin.",
        "",
        "HANNAH",
        "Sunday morning belongs to LaGuardia, and May belongs to Washington. Tonight I am still buying my own seltzer, you are still flying without instruments, and nobody gets a single camera inside twelve honest chairs. Clink your glass, Roman.",
        "",
        "She clinks her seltzer against his rye on the dark walnut.",
        "",
        "FADE OUT.",
    ])
    b192 = {
        "turn_metadata": {
            "beat_id": 192,
            "scene_title": "Season 3 Curtain: Twelve Chairs and the Walnut Rail",
            "location_id": "phoenix_neighborhood_walnut_bar",
            "in_world_timestamp": "2027-03-05T02:50:00Z",
            "in_world_day_label": "Thursday, Mar 04, 2027 - 7:50 PM MST / 9:50 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 30 minutes",
            "calendar_check": "Advances monotonically +11h30m from Beat 191 (2027-03-04T15:20Z -> 2027-03-05T02:50Z = Thu Mar 4, 7:50 PM MST / 9:50 PM EST).",
            "why_cut_here": "Understated HBO Season 3 Curtain echoing Beats 1, 64, and 128 on dark walnut wood while closing all 6 Season 3 triggers cleanly and arming Season 4's FTC/EU rulemaking and streaming documentary horizon.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah claim one serene, unperformed closing toast on the walnut rail while honoring every Season 1-3 scar and naming Season 4's rising horizon honestly.",
                    "what_if_they_fail": "Season 3's craft victory collapses into smug triumphalism or fairytale amnesia.",
                    "why_now": "7:50 PM Thursday closing toast echoing Beat 64 (7:50 PM Dec 20) and Beat 128 (7:50 PM Jan 26).",
                },
                "value_charge_flip": "season_3_curtain: thirty_six_hour_gauntlet -> serene_earned_presence_facing_season_4",
                "active_opposition_and_clock": "WSJ leak of May FTC behavioral-design witness list + Nolan Becker contacting West 23rd Street (Season 4 launchpad).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Three seasons of real craft dismantled Strip fraud, synthetic voice cloning, and a $6M algorithmic loneliness funnel while leaving Roman at $3,939 checking and pulling Washington and Hollywood toward his door. SHOULD: Stand unperformed on quiet walnut beside people who chose honesty over armor.",
            "pressure_and_dilemma": "Close Season 3 in serene parity while leaving Season 4 (Chunk 15, Beat 193+) cleanly armed with 3 active triggers.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_s2_bicoastal_firewall_pact", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire"], "interaction_or_collision": "Locked napkin ('Phoenix, Mar 19. No cameras in the room.') + Sunday return flight sustain honest bi-coastal parity into Season 4."},
                {"trigger_id": "trg_s4_federal_behavioral_rulemaking", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_miriam_cho", "npc_priya_subramanian"], "interaction_or_collision": "Claire texts that WSJ just leaked the preliminary May FTC behavioral-design witness list putting both desks on page two."},
                {"trigger_id": "trg_s4_documentary_spotlight_temptation", "status": "firing", "targets": ["pc_roman", "npc_hannah", "npc_tarek", "npc_jonah_beckwith", "npc_ray_mendoza"], "interaction_or_collision": "Nolan Becker's publicist already emailed West 23rd Street, colliding directly with Hannah's editorial firewall ahead of Season 4."},
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["WSJ leaked the May FTC witness list with both desks on page two", "Nolan Becker's publicist emailed West 23rd Street", "March 19 Phoenix week is inked on the folded napkin"],
                    "falsely_believes": ["They get two wholly quiet days before Sunday's flight"],
                    "hides": ["Quiet awe at how completely Roman outgrew the Vegas illusionist she met in Beat 1"],
                    "must_not_know": ["What Tarek Haddad will decide tomorrow in Austin about Nolan Becker's $25,000 offer"],
                    "nested_tom": ["Hannah knows clinking seltzer against untouched rye on dark walnut says everything neither of them needs to over-explain."],
                },
            },
            "cause_and_effect": "Three seasons (Beats 1->64->128->192) of choosing unperformed honesty over spectacle -> Because all six Season 3 triggers settled cleanly without a single cheap reset or breached firewall, Roman and Hannah clink glasses on quiet walnut wood as May's FTC witness leak and Nolan Becker arm Season 4 -> FADE OUT.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Gives a tearful speech declaring they conquered the world forever.",
                    "original_chosen_reaction": "Counts the real unsentimental tally ($3,939 checking, twelve steel chairs), reads Claire's WSJ/Becker text dryly, flips her phone face-down atop the napkin, and echoes Beat 1 and Beat 64 ('buying my own seltzer', 'flying without instruments').",
                    "new_light_reframe": "Delivers an iconic, restrained HBO season-finale button that rewards readers across all 192 beats.",
                    "voice_fingerprint_check": "Unmistakable Hannah Cole precision ('thirty-nine hundred bucks in checking and twelve honest steel chairs', 'Clink your glass, Roman').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Ringless left hand resting utterly still on dark walnut wood, zero watch-glance, zero performance, complete earned presence.",
                    "whole_life_pressure": "Season 3 Finale Complete (192 cumulative beats); Season 4 Launchpad armed cleanly for Chunk 15 (Beat 193+).",
                    "sensory_perceptions": {
                        "sight": "Amber brass lamp glow across dark walnut, Hannah's face-down phone atop the folded napkin, Ray and Kyle laughing two booths back.",
                        "hearing": "Clean soft clink of lemon seltzer glass against neat rye glass.",
                        "touch_and_kinesthetics": "Warm smooth walnut rail under his ringless left hand.",
                        "smell": "Fresh lemon peel, aged wood, and distant roasted desert evening.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Beat 1 Strip lounge terrace rail; Beat 64 December walnut bar; Beat 128 January walnut bar."],
                    "emotions": {"surface_emotion": "quiet_enduring_presence", "hidden_underlying_emotion": "deep_unspoken_peace_ready_for_season_4"},
                    "needs": ["End of Season 3 Finale (Chunk 14, Beat 192) - Season 4 Launchpad ready"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Turning Claire's WSJ leak face-down atop the napkin shows total mastery of both her craft and her heart.",
                    "whole_life_pressure": "Sunday morning LGA flight; May Washington/Brussels FTC beat; Nolan Becker emailing West 23rd Street.",
                    "sensory_perceptions": {
                        "sight": "Roman's untouched neat rye beside his empty left hand.",
                        "hearing": "Soft clink of glass and quiet bar murmur.",
                        "touch_and_kinesthetics": "Chilled seltzer glass crisp against her fingertips.",
                        "smell": "Lemon zest and warm dark walnut.",
                        "taste": "Cold sparkling lemon seltzer.",
                    },
                    "triggered_memories": ["Beat 2 telling Marco to leave her seltzer off Valeria's booth slip."],
                    "emotions": {"surface_emotion": "serene_alert_parity", "hidden_underlying_emotion": "fierce_quiet_love_with_eyes_wide_open"},
                    "needs": ["Claim tonight on the quiet wood before Sunday calls her back east"],
                    "intentions": "Clink her glass against Roman's and enjoy Thursday night completely unperformed.",
                    "internal_monologue": "Buying my own seltzer, he's flying without instruments, and Washington can wait until Sunday. Best seat in Phoenix.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s192},
        "player_handoff": {
            "active_dilemma": "SEASON 3 FINALE COMPLETE (Beat 192): Every Season 3 threat settled across New York Supreme Court, Scottsdale, Brooklyn, and San Jose with zero cheap resets; 6 Season 3 triggers retired cleanly, `trg_s2_bicoastal_firewall_pact` sustained honestly, and 2 Season 4 triggers (`trg_s4_federal_behavioral_rulemaking`, `trg_s4_documentary_spotlight_temptation`) armed as WSJ leaks the May FTC witness list and Nolan Becker contacts West 23rd Street.",
            "prompt": "Season 4 Launchpad (Chunk 15 - Beat 193+): Navigate May's U.S. FTC & EU Digital Services Act behavioral-design rulemaking hearings, Nolan Becker's streaming docuseries courting Tarek Haddad and Jonah Beckwith, and the bi-coastal firewall across Washington, Brussels, Manhattan, and twelve honest chairs in Scottsdale.",
        },
    }
    beats.append((p192, b192))

    return beats


def build_chunk_14_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        _build_beats_177_180()
        + _build_beats_181_184()
        + _build_beats_185_188()
        + _build_beats_189_192()
    )


CHUNK_14_ARC_SUMMARY = {
    "chunk_index": 14,
    "beat_range": "177-192",
    "timespan": "2027-03-01T12:15:00Z -> 2027-03-05T02:50:00Z",
    "summary": (
        "Across a synchronized thirty-six-hour Season 3 Finale (March 1-2, 2027), Stripe's earned $3,300 release lifted Roman's checking honestly to $5,519 (settling at $3,939 after March roastery rent and local filing fees, zero windfalls). "
        "Confronted with plain legal math rather than preaching, Dr. Jonah Beckwith rejected Greg Halvorsen's $1.8M midnight buyout, forfeited his equity, and accepted real Illinois clinical probation while turning Halvorsen's email over to NY AG; Justice Deborah Lin denied Wilmington's stay, compelled countersigned Schedule D (22% Hearth-to-Meridian churn quotas) by 1:00 PM EST, and referred Halvorsen for NY criminal witness tampering. "
        "After Alder actually filed its $15M NY defamation suit (triggering a real $250k insurer deductible on West 23rd Street), Arizona AG Inspector Rosa Vega served A.R.S. 44-1797 cease-and-desist orders halting Meridian's Scottsdale opening and statutorily voiding illegal pre-March-1 consumer NDAs, freeing Kyle lawfully without Kyle ever breaching his $10k word, as Brent Gallagher publicly abandoned Halvorsen, only to lose Williamsburg Civic Hall 7-0 behind Trevor O'Malley and unsealed Schedule D (retiring `trg_s3_biometric_cancellation_trap`, `trg_s3_convertible_note_shadow_merger`, and `trg_s3_loneliness_franchise_audit`). "
        "Tuesday in San Jose, Roman owned his March 2024 Rio past cleanly under federal oath and authenticated Arthur Glick's logs, enabling Magistrate Judge Carol Takahashi to deny Alder's $2.4M injunction, uphold Priya Subramanian's 18 U.S.C. 1833(b) DTSA immunity, order Rule 37 spoliation sanctions over Maya and Dennis's mirrored SignalLoom v2.4.1 firmware wipe, and refer Alder to the FTC (retiring `trg_s3_california_subpoena_attrition`). "
        "Alder ousted David Lindholm and dismissed its $15M libel suit with prejudice (+$85k anti-SLAPP fees), retiring `trg_s3_dating_app_algorithm_probe` and `trg_s3_retention_board_overlap` while Maya hired newly terminated Priya part-time; after declining streaming producer Nolan Becker's $40k camera pitch and sharing an unhurried, honest Phoenix night with Hannah (Sunday LGA ticket and March 19 week intact under `trg_s2_bicoastal_firewall_pact`), Season 3 closed at the Beat 64/128 walnut bar with Season 4 armed by `trg_s4_federal_behavioral_rulemaking` and `trg_s4_documentary_spotlight_temptation`."
    ),
}


def build_chunk_14_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct rich Season 3 Finale & Full Cross-Season (Beat 1->192) multi-hop, trigger-closure, and continuity QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_3_finale_thirty_six_hour_three_court_verdict",
            "target_entity": "trg_s3_convertible_note_shadow_merger",
            "evidence_beats": [160, 166, 174, 176, 177, 178, 180, 181],
            "question": "Trace how Greg Halvorsen's $1,800,000 midnight buyout offer backfired across Monday March 1 from 5:15 AM MST through Williamsburg Civic Hall's 5:00 PM EST permit vote, naming Jonah Beckwith's real permanent consequences and the exact triggers retired in Beat 181.",
            "ground_truth": {
                "jonah_choice_and_culpability_beats_177_178_187": "Roman gave Jonah plain corroborated legal math (Halvorsen's sidewalk $6M clip, AZ-CP-27-0419 linkage, SignalLoom v2.4.1 wipe) without absolving his Clause 9-B authorship; Jonah closed the $1.8M DocuSign tab, submitted the midnight offer to Celia Vargas, forfeited all Meridian equity, and returned to Chicago for a 12-month voluntary Illinois clinical ethics probation.",
                "justice_lin_and_scottsdale_beats_178_180": "Justice Deborah Lin denied Wilmington's stay, compelled countersigned Schedule D (22% Hearth-to-Meridian churn quotas) by 1:00 PM EST, and referred Halvorsen's 11:14 PM email for NY criminal witness tampering; in Scottsdale, AZ AG Inspector Rosa Vega served an A.R.S. 44-1797 cease-and-desist halting Meridian's opening as Brent Gallagher publicly severed ties with Halvorsen.",
                "williamsburg_vote_and_trigger_closure_beat_181": "Celia Vargas entered unsealed Schedule D onto Williamsburg Civic Hall's public record behind Trevor O'Malley's civic testimony; Brooklyn voted 7-0 permanently denying Meridian's permit, explicitly retiring both `trg_s3_biometric_cancellation_trap` and `trg_s3_convertible_note_shadow_merger`.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "season_3_finale_san_jose_dtsa_and_spoliation_verdict",
            "target_entity": "trg_s3_california_subpoena_attrition",
            "evidence_beats": [13, 141, 157, 168, 175, 182, 184, 185, 186, 187],
            "question": "How did Roman neutralize Nikhil Rao's Season 1 Rio impeachment ambush under federal oath on Tuesday March 2, what four-part ruling did Magistrate Judge Carol Takahashi enter on SignalLoom v2.4.1 and Priya Subramanian, and what realistic aftermath did Priya and Alder face?",
            "ground_truth": {
                "rio_ownership_and_oath_beat_184": "When Nikhil Rao weaponized Roman's Season 1 Beat 13 March 2024 Rio confession alongside Exhibit 1 (Broadway still) and Exhibit 3 (Feb 18-25 call logs), Roman owned March 2024 flatly in two sentences, authenticated every call against Arthur Glick's disclosure log, and confirmed he stopped Priya from disclosing proprietary metrics and gave her strictly Miriam Cho's attorney card.",
                "takahashi_ruling_beat_185": "After Nikhil Rao publicly disavowed SignalLoom's Feb 24 11:52 PM firmware wipe v2.4.1 to protect Sutter & O'Brien, Judge Carol Takahashi (1) discharged Roman's Rule 45 subpoena with zero contempt (retiring `trg_s3_california_subpoena_attrition`), (2) denied Alder's $2.4M preliminary injunction in full, (3) upheld Priya's `18 U.S.C. 1833(b)` federal DTSA whistleblower immunity, and (4) ordered Rule 37 spoliation sanctions briefing while referring Schedule D and v2.4.1 to the FTC.",
                "realistic_aftermath_beats_186_187": "Alder fired VP David Lindholm at 1:10 PM PST and dismissed its $15M NY defamation suit with prejudice (+$85k NY anti-SLAPP fee contribution, retiring `trg_s3_dating_app_algorithm_probe` and `trg_s3_retention_board_overlap`); Priya was realistically terminated with zero severance and ghosted by Valley recruiters, joining Maya's small Sunnyvale lab part-time on her April retainers while Maya's $15k Q1 scar stayed permanent.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "cross_season_kyle_nda_and_roman_checking_ledger_audit",
            "target_entity": "pc_roman",
            "evidence_beats": [60, 128, 154, 172, 173, 177, 180, 182, 188, 191, 192],
            "question": "Audit Roman's exact liquid checking ledger from Beat 176 through Beat 192 (verifying zero windfall resets) and explain how Kyle's $10,000 Scottsdale NDA resolved cleanly without Kyle ever breaching his signature.",
            "ground_truth": {
                "checking_ledger": "Entered Beat 177 at $2,219; Stripe's earned Dec/Jan workshop tuition ($3,300) cleared at 12:01 AM Monday March 1 bringing checking honestly to $5,519 (Beat 177); Wednesday morning Roman paid Ray Mendoza $1,100 March roastery rent plus $480 local court filing/copy reimbursements, settling at exactly $3,939 honest solvent checking after explicitly refusing Nolan Becker's $40,000 streaming camera fee (Beats 188, 191, 192).",
                "kyle_statutory_release": "Kyle kept his signed $10,000 NDA 100% unbroken while closing his Mesa Credit Union pickup loan; Arizona AG Inspector Rosa Vega's `A.R.S. 44-1797` cease-and-desist order on Meridian's unbonded Scottsdale contracts statutorily voided illegal pre-March-1 consumer gag clauses (Beats 180, 182), freeing Kyle lawfully with a realistic 60-90 day administrative restitution claim queue and retiring `trg_s3_loneliness_franchise_audit`.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "season_3_trigger_closure_and_season_4_launchpad",
            "target_entity": "trg_s2_bicoastal_firewall_pact",
            "evidence_beats": [1, 64, 128, 181, 182, 185, 186, 188, 189, 190, 191, 192],
            "question": "Verify every Season 3 trigger retired in Chunk 14, explain how `trg_s2_bicoastal_firewall_pact` survived without fairytale distance erasure, identify the 2 new Season 4 triggers planted, and trace the four-season walnut-bar curtain motif across Beats 1, 64, 128, and 192.",
            "ground_truth": {
                "retired_season_3_triggers": "All 6 Season 3 triggers explicitly retired via inline state_change and audit: `trg_s3_biometric_cancellation_trap` & `trg_s3_convertible_note_shadow_merger` (Beat 181), `trg_s3_loneliness_franchise_audit` (Beat 182), `trg_s3_california_subpoena_attrition` (Beat 185), and `trg_s3_dating_app_algorithm_probe` & `trg_s3_retention_board_overlap` (Beat 186).",
                "sustained_and_new_season_4_triggers": "`trg_s2_bicoastal_firewall_pact` stays active cleanly (Hannah flies to Phoenix on 48h comp time keeping her Sunday LGA return boarding pass and circled March 19-25 Phoenix week honest on oak, Beats 189-191); 2 grounded Season 4 triggers planted: `trg_s4_federal_behavioral_rulemaking` (May 2027 U.S. FTC & EU DSA behavioral-design hearings, Beat 186) and `trg_s4_documentary_spotlight_temptation` (streaming producer Nolan Becker's $40k studio pitch / $25k Tarek Rio offer & outreach to Jonah and West 23rd Street, Beat 188).",
                "curtain_motif_beats_1_64_128_192": "Beat 192 returns at 7:50 PM to the exact Beat 64/128 Phoenix neighborhood walnut bar with zero watch-glance, zero hammered silver ring, and zero wristband; Hannah buys her own lemon seltzer beside her folded napkin ('Phoenix, Mar 19. No cameras in the room.'), turns Claire's WSJ FTC-leak & Becker text face-down, and clinks her glass against Roman's untouched neat rye echoing Beat 1's 'fly without instruments.'",
            },
        },
    ]


SEASON_3_FINALE_HANDOFF_PREAMBLE = """# Season 3 Finale Complete - Chunk 15 Handoff (Season 4 Launchpad: Beat 193+)

> **Season 3 Finale Complete (`Beats 177-192`, Cumulative `192` Beats, `2027-03-01T12:15:00Z` -> `2027-03-05T02:50:00Z`)**
> *The Velvet Routine - Season 3 Finale: Thirty-Six Hours Across Three Courts* (`Chunk 14`, Beats `177-192`) resolved every single Season 3 plot, financial, thematic, relational, and trigger thread across **New York Supreme Court (Justice Deborah Lin)**, **Scottsdale (AZ AG `A.R.S. 44-1797`)**, **Williamsburg Civic Hall (7-0 denial)**, **West 23rd Street (`$15M` libel dismissal with prejudice)**, and **Northern District of California (Magistrate Judge Carol Takahashi)**. All **6 Season 3 triggers** were explicitly retired cleanly via inline `{"state_change": ...}`, **`trg_s2_bicoastal_firewall_pact`** survived intact with honest distance parity, and **2 grounded Season 4 triggers** (`trg_s4_federal_behavioral_rulemaking`, `trg_s4_documentary_spotlight_temptation`) arm **Season 4 (`Chunk 15`, Beat `193+`)** directly off Beat 192's iconic walnut-bar closing image.

## Season 3 Finale Settled Continuity State (Beats 177-192)
1. **The 36-Hour Three-Court Sweep & Real Scars Honored (Beats 177-187):**
   - **Dr. Jonah Beckwith & Greg Halvorsen (Beats 177-178, 180, 187):** Stripe's earned `$3,300` Dec/Jan workshop tuition unlocked cleanly at `12:01 AM` Mon Mar 1 (`$2,219 -> $5,519`). Confronted with plain corroborated legal math rather than preaching, Jonah rejected Halvorsen's `$1.8M` midnight buyout, submitted the offer email to NY AG, forfeited his vested equity, and returned to Chicago for a **12-month voluntary Illinois clinical ethics probation**. **Justice Deborah Lin** denied Wilmington's stay, compelled countersigned **Schedule D (`22%` Hearth-to-Meridian churn quotas)** by 1:00 PM EST, and referred Halvorsen's midnight email for **NY criminal witness tampering** (confirmed open in both NY & AZ by Valeria in Beat 188).
   - **Scottsdale, Kyle's Dignity & Williamsburg 7-0 (Beats 180-182):** Even after **Brent Gallagher** wired the `$100k` surety bond at 8:05 AM MST, **AZ AG Inspector Rosa Vega** served an **`A.R.S. 44-1797` Cease-and-Desist** halting Meridian's Scottsdale opening and **statutorily voiding illegal pre-March-1 consumer NDAs**, legally freeing **Kyle** without Kyle ever breaking his `$10,000` signature (60-90 day restitution queue; Mesa Credit Union pickup loan spotless). Gallagher publicly cut Halvorsen loose to chase Brooklyn's 5:00 PM permit vote, only for **Trevor O'Malley** and Celia Vargas's unsealed Schedule D to deliver a **unanimous 7-0 permanent denial**, collapsing Meridian's 12-city franchise (`trg_s3_biometric_cancellation_trap`, `trg_s3_convertible_note_shadow_merger`, and `trg_s3_loneliness_franchise_audit` retired cleanly).
   - **San Jose Federal Oath, `18 U.S.C. 1833(b)` & `$15M` Libel Dismissal (Beats 184-187):** Under federal oath Tuesday at 10:05 AM PST, Roman owned his Season 1 March 2024 Rio confession flatly in two sentences and authenticated his Feb 18-25 call logs against **Arthur Glick's** disclosure sheets, neutralizing **Nikhil Rao's** ambush. After Rao publicly disavowed SignalLoom's Feb 24 `11:52 PM` post-litigation firmware wipe (`v2.4.1`), **Magistrate Judge Carol Takahashi** discharged Roman's Rule 45 subpoena with zero contempt (`trg_s3_california_subpoena_attrition` retired), **denied Alder's `$2.4M` preliminary injunction in full**, **upheld Priya Subramanian's `18 U.S.C. 1833(b)` federal DTSA whistleblower immunity**, ordered **Rule 37 spoliation sanctions briefing**, and referred Schedule D + `v2.4.1` to the **FTC Bureau of Consumer Protection**. Alder's board fired **David Lindholm** at 1:10 PM PST and dismissed its **`$15M` NY defamation suit with prejudice** (+ `$85,000` NY anti-SLAPP fee contribution; realistic insurer friction remained), letting **Claire Bennett** lift Ruth Alvarez's emergency blackout (`trg_s3_dating_app_algorithm_probe` and `trg_s3_retention_board_overlap` retired). Terminated by Alder with zero severance and quietly ghosted by Valley recruiters, **Priya** joined **Maya's** Sunnyvale acoustics lab part-time on her newly funded April contracts (honoring Maya's permanent `$15,000` Q1 Biscayne loss and Ray's `$4,200` January loss).
2. **Honest Ledger, Adult Parity & Season 4 Launchpad (Beats 188-192):**
   - **Roman's Real Solvent Ledger:** After paying Ray Mendoza `$1,100` March roastery rent and `$480` local filing/copy costs, Roman closes Season 3 honestly at **`$3,939` liquid checking** (zero debt, zero windfalls) and explicitly declines Los Angeles streaming documentary producer **Nolan Becker's `$40,000`** camera access pitch to keep Kyle and twelve folding chairs off television.
   - **Bi-Coastal Parity & Intimacy (Beats 189-191):** **Hannah Cole** flies to Phoenix on 48 hours of earned comp time keeping her real **Sunday morning LGA return boarding pass** and circled **March 19-25 Phoenix week** openly on the kitchen oak; after candid friction over May's distance and an unhurried, deeply earned Phoenix night (`Beat 190 -> Beat 191 aftermath`), they close Season 3 at 7:50 PM on the exact Beat 64/128 walnut bar (`Beat 192`) just as **Claire Bennett** texts that WSJ leaked the preliminary May FTC witness list and Nolan Becker's publicist emailed West 23rd Street.
3. **Active Conditional Triggers Entering Season 4 (`3` Active, `0` Suppressed, `27` Retired):**
   - `trg_s2_bicoastal_firewall_pact` (`active` - Sunday return flight & March 19-25 Phoenix week locked honestly on paper)
   - `trg_s4_federal_behavioral_rulemaking` (`active` - planted Beat 186: May 2027 U.S. FTC Bureau of Consumer Protection & EU Digital Services Act behavioral-design rulemaking hearings; Hannah leading West 23rd's Washington/Brussels beat; WSJ preliminary witness leak)
   - `trg_s4_documentary_spotlight_temptation` (`active` - planted Beat 188: Nolan Becker's streaming docuseries courting Tarek Haddad for `$25,000` Rio stories, Jonah Beckwith's Chicago lawyer, and West 23rd Street even after Roman refused `$40,000` studio camera access)
   - *(All 6 Season 3 triggers retired cleanly in Chunk 14: `trg_s3_biometric_cancellation_trap`, `trg_s3_convertible_note_shadow_merger`, `trg_s3_loneliness_franchise_audit`, `trg_s3_california_subpoena_attrition`, `trg_s3_dating_app_algorithm_probe`, `trg_s3_retention_board_overlap`.)*

---

"""


def main() -> None:
    # Load reproducibly from Chunk 13 Season 3 Act III checkpoint (beat_count == 176).
    # Auto-rebuild via build_chunk_13.py if beat_count != 176 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 176:
            import build_chunk_13

            build_chunk_13.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_13

        build_chunk_13.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 176, f"Expected Chunk 13 checkpoint beat_count == 176, got {engine.beat_count}"

    beats = build_chunk_14_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 14 (Beats 177-192), got {len(beats)}"

    chunk14_visible_words = 0
    chunk14_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=177):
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
        chunk14_visible_words += rec["visible_words"]
        chunk14_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 192, f"Expected 192 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 192, f"Expected 192 beat_log entries, got {len(engine.beat_log)}"

    # Append ~150-word Season 3 Finale chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_14_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 192 beats, zero em-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("\u2014") == 0, (
        "FULL_SCREENPLAY.fountain still contains em-dashes"
    )

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07-14 multi-hop QA)
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    import build_chunk_06
    import build_chunk_07
    import build_chunk_08
    import build_chunk_09
    import build_chunk_10
    import build_chunk_11
    import build_chunk_12
    import build_chunk_13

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

    s3_c13_qa = build_chunk_13.build_chunk_13_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s3_c13_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s3_c14_qa = build_chunk_14_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s3_c14_qa:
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
        + len(s3_c14_qa)
    )

    # Generate chunk_15_handoff.md (Season 4 Launchpad: Beat 193+)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=15,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_15_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_3_FINALE_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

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
        "status": "CHUNK_14_SEASON_3_FINALE_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk14_beats_added": 16,
        "chunk14_visible_words": chunk14_visible_words,
        "chunk14_words_with_notes": chunk14_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_triggers_entering_season_4": active_triggers,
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
        "benchmark_qa_chunk14_multihop": len(s3_c14_qa),
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 14 (SEASON 3 FINALE) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
