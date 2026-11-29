#!/usr/bin/env python3
"""Build & Validate Chunk 12 - Season 3 Act II: 'The Menlo Park Preservation Notice & The Williamsburg Freeze' (Beats 145-160) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 11 Season 3 Act I checkpoint (beat_count == 144)
- Auto-rebuilds via build_chunk_11.py if beat_count != 144 for 100% deterministic reproducibility
- Advances 16 sequential Season 3 Act II beats (Beats 145-160, Feb 22 - Feb 25, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Honors EVERY permanent Season 1-2-3 scar with zero windfall resets:
  - Roman liquid checking at $2,688 dropping to $2,580 after one extra $108 Greenpoint hotel night (Stripe still unwinding)
  - Ray Mendoza permanently absorbed his $4,200 January loss; Maya permanently absorbed her $15,000 Q1 Palo Alto loss
  - Camila Duarte serving her 24-month federal compliance decree in Boston
- Introduces 3 grounded adult NPCs (25+, zero minors, zero disabled, zero promptonyms):
  - David Lindholm (46), VP of Trust & Monetization at Alder Social Systems
  - Nikhil Rao (42), outside Silicon Valley trade-secret litigator at Sutter & O'Brien LLP (Menlo Park)
  - Celia Vargas (38), Senior Investigator, NY AG Consumer Frauds & Protection Bureau
- Plants 2 new intricate conditional triggers (`trg_s3_menlo_repo_chilling_effect`, `trg_s3_investor_revolt_buyout_trap`)
  and collides them live with all 5 active triggers from Season 3 Act I
- Includes 1 deeply earned consensual adult sensual sequence (Beat 153 -> Beat 154 aftermath)
  balancing 50% non-graphic soft-erotic literary prose with 50% crisp HBO fade-to-black
- Delivers a costly, irreversible Season 3 Midpoint Reversal & Cliffhanger (Beat 160) setting up Chunk 13 (Beats 161-176)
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


def build_chunk_12_beats() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 145: The Sidewalk Off North Sixth
    # (Mon Feb 22, 2027, 5:25 PM EST / 22:25 UTC - Williamsburg Civic Hall Steps)
    # =========================================================================
    p145 = (
        "Fifteen minutes later at Monday, February 22, 2027 at 5:25 PM EST (22:25 UTC), freezing drizzle glosses the stone steps outside Williamsburg Public Civic Hall right after the 14-day adjournment gavel falls. "
        "Twenty yards away behind the municipal press rail, Hannah Cole stays strictly on duty interviewing Trevor O'Malley with zero personal glance across the sidewalk while Dennis Chen's San Jose preservation text burns fresh on my phone. "
        "Before I can reach the subway corner to dial California, Scottsdale investor Greg Halvorsen blocks the curb beside the quiet forty-six-year-old Alder Social Systems executive from row two, David Lindholm, VP of Trust and Monetization. "
        "I slip my phone calmly into my coat pocket, hold Halvorsen's sneer in the drizzle without stepping back an inch, and speak evenly to both men: "
        "\"Nice cashmere for Brooklyn drizzle, Greg. Last November you stood beside Ray Mendoza's espresso bar calling me crazy for pushing a forty-five-thousand-dollar check back across cedar wood, and twenty minutes ago you watched your clinical co-founder freeze your own expansion permit for fourteen days because he couldn't answer one question about Delaware filings. "
        "Now introduce your quiet friend from row two properly, because Alder Social Systems' Menlo Park lawyers just served a San Jose engineer over a twenty twenty-five test repository ten minutes before your gavel dropped. "
        "Tell me straight whether Silicon Valley came to Williamsburg to protect trade secrets or to bury Thursday's front page.\""
    )
    s145 = "\n".join([
        "EXT. WILLIAMSBURG PUBLIC CIVIC HALL STEPS, BROOKLYN - DUSK",
        "",
        "Cold rain mists stone steps. GREG HALVORSEN stands beside DAVID LINDHOLM, 46, while HANNAH interviews TREVOR O'MALLEY across the plaza.",
        "",
        "ROMAN",
        "Nice cashmere for Brooklyn drizzle, Greg. Last November you stood beside Ray Mendoza's espresso bar calling me crazy for pushing a forty-five-thousand-dollar check back across cedar wood, and twenty minutes ago you watched your clinical co-founder freeze your own expansion permit for fourteen days because he couldn't answer one question about Delaware filings. Now introduce your quiet friend from row two properly, because Alder Social Systems' Menlo Park lawyers just served a San Jose engineer over a twenty twenty-five test repository ten minutes before your gavel dropped. Tell me straight whether Silicon Valley came to Williamsburg to protect trade secrets or to bury Thursday's front page. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "williamsburg_civic_hall_steps", "emotional": "steady_public_command -> cool_unblinking_scrutiny"}, "Roman confronts Halvorsen and Alder VP David Lindholm outside Williamsburg Civic Hall"),
        "",
        "GREG HALVORSEN",
        "Spare me the coffee-shop gospel, Halek. You are standing in Brooklyn sleet on twenty-six hundred dollars in checking while running a twelve-chair hobby charity out of an alley roastery, and you actually think a fourteen-day permit pause dents my balance sheet? Jonah got nervous behind a microphone because therapists hate flashbulbs. I don't. By Friday your Scottsdale warehouse kid pays his contract or eats collections, and your little Brooklyn crusade evaporates. "
        + sc("M", "person_or_agent", "npc_greg_halvorsen", 25, {"location": "williamsburg_civic_hall_steps", "emotional": "cold_investor_contempt -> sharp_aggressive_resolve"}, "Halvorsen dismisses Jonah's caution and signals aggressive investor retaliation"),
        "",
        "David Lindholm raises one gloved hand cleanly, his tone unhurried and crisp.",
        "",
        "DAVID LINDHOLM",
        "David Lindholm, Vice President of Trust and Monetization at Alder Social Systems, Mr. Halek. Let us keep our facts precise. I attended a public Brooklyn zoning hearing strictly because an independent advisory board member was being misrepresented before local officials. As for Menlo Park, our outside counsel at Sutter and O'Brien issued a standard California preservation demand after internal logs flagged unauthorized pre-weekend access to Retention Horizon Four schemas tied to an external Sunnyvale repository. "
        + sc("W", "person_or_agent", "npc_david_lindholm", 50, {"location": "williamsburg_civic_hall_steps", "age": 46, "role": "vp_trust_monetization_alder_social_systems", "emotional": "cool_executive_precision"}, "Alder VP David Lindholm enters the field directly beside Halvorsen"),
        "",
        "DAVID LINDHOLM",
        "If your San Jose friend merely touched public test data, he hands Sutter and O'Brien clean access logs by Wednesday five p.m. Pacific and walks away untouched. If someone in his circle walked out of Sunnyvale carrying proprietary ranking weights to hand a Manhattan magazine, California federal court is going to look very different from a Brooklyn community board.",
        "",
        "GREG HALVORSEN",
        "And notice who is standing twenty yards away with a Pacific Monthly badge, Roman. Keep pulling on strings tied to your girlfriend's masthead, and let's see how long Claire Bennett lets her print a single word before Thursday morning. Enjoy the subway back to Greenpoint. "
        + sc("N", "rule_or_effect", "trg_s3_retention_board_overlap", 25, {"activation_status": "firing", "intensity_level": "halvorsen_and_alder_vp_lindholm_coordinating_brooklyn_and_menlo_park_counterstrike"}, "Halvorsen and Lindholm confirm live cross-coast coordination against Dennis and Hannah's byline", trigger_id="trg_s3_retention_board_overlap", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"]),
    ])
    b145 = {
        "turn_metadata": {
            "beat_id": 145,
            "scene_title": "The Sidewalk Off North Sixth",
            "location_id": "williamsburg_civic_hall_steps",
            "in_world_timestamp": "2027-02-22T22:25:00Z",
            "in_world_day_label": "Monday, Feb 22, 2027 - 5:25 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "15 minutes",
            "calendar_check": "Advances monotonically +15m from Beat 144 (2027-02-22T22:10Z -> 22:25Z = Mon Feb 22, 5:25 PM EST).",
            "why_cut_here": "Cuts cleanly after Halvorsen reveals his contempt for Jonah's adjournment and Lindholm drops the Wednesday 5:00 PM PST Menlo Park cutoff.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to read whether Halvorsen and Alder are merely overlapping or actively coordinating; Halvorsen and Lindholm want Roman intimidated into backing off before Wednesday.",
                    "what_if_they_fail": "Roman walks straight to San Jose's defense knowing both coasts are aligned and spots the growing rift between Halvorsen and Beckwith.",
                    "why_now": "Fifteen minutes after Williamsburg's 14-day adjournment gavel dropped.",
                },
                "value_charge_flip": "civic_hall_momentum: + -> chilled_by_two_coast_counterstrike",
                "active_opposition_and_clock": "Greg Halvorsen + Alder VP David Lindholm imposing a Wednesday 5:00 PM PST Menlo Park preservation cutoff and Friday Scottsdale collections threat.",
                "someone_behaves_badly": "Greg Halvorsen sneers openly at Roman's $2,688 checking balance, mocks Ray's roastery as a 'hobby charity,' and needles Hannah's Pacific Monthly byline in public drizzle.",
            },
            "core_problem": "IS: Freezing a Brooklyn permit only forced Halvorsen and Alder's executive VP into open daylight coordination against Dennis and Hannah's byline. SHOULD: Public municipal speech should not trigger Silicon Valley intimidation.",
            "pressure_and_dilemma": "Race back to Greenpoint to protect Dennis and Maya in San Jose while keeping absolute separation from Hannah across the plaza.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman and Hannah stay strictly separated across the wet plaza; Halvorsen explicitly threatens to weaponize their relationship against Claire Bennett.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Alder VP David Lindholm confirms Sutter & O'Brien LLP's Wednesday 5:00 PM PST preservation demand targeting Dennis's 2025 Sunnyvale repo.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Halvorsen dismisses Jonah Beckwith's voluntary 14-day pause as weak clinical PR, foreshadowing an investor-founder split.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Halvorsen doubles down on Kyle's Friday $4,200 Scottsdale collections hammer while Trevor talks to Hannah behind the press rope.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Alder VP Lindholm standing beside Halvorsen in Williamsburg proves the overlap runs far deeper than Jonah's $120k advisory seat.",
                },
            ],
            "who_knows_what": {
                "npc_greg_halvorsen": {
                    "knows": ["Roman rejected his $45k Scottsdale check in Beat 60 and runs on modest checking cash", "Jonah voluntarily paused Williamsburg for 14 days", "Alder served Dennis Chen in San Jose"],
                    "falsely_believes": ["Threatening Dennis's repo and Hannah's masthead will scare Roman back onto a Phoenix plane"],
                    "hides": ["Furious impatience with Jonah Beckwith's soft civic-hall pivot and a deeper equity tie to Alder"],
                    "must_not_know": ["That Priya Subramanian is already sheltered behind Miriam Cho's Chambers Street counsel wall"],
                    "nested_tom": ["Halvorsen thinks Roman assumes he is just an angry Scottsdale angel investor rather than a partner in a wider Alder-Meridian structure."],
                },
                "npc_david_lindholm": {
                    "knows": ["Retention Horizon Four schema logs were accessed before Friday", "Sutter & O'Brien served Dennis Chen a California preservation notice due Wednesday 5 PM PST"],
                    "falsely_believes": ["Dennis Chen was directly handed confidential code to funnel to Pacific Monthly"],
                    "hides": ["Quiet anxiety that Pacific Monthly's Thursday front page could stall Alder's corporate venture deal with Meridian"],
                    "must_not_know": ["That Miriam Cho already represents Priya Subramanian independently"],
                    "nested_tom": ["Lindholm suspects Roman knows the exact Alder engineer behind the Sunnyvale repo check and is watching Roman's face for a flicker."],
                },
            },
            "cause_and_effect": "Beat 144 civic-hall adjournment & Dennis text -> Because Halvorsen and Alder VP Lindholm confront Roman outside, Roman learns Sutter & O'Brien's Wednesday 5 PM PST deadline and clocks the friction between Halvorsen and Jonah -> Drives Roman straight back to Greenpoint to face Dennis and Maya's Silicon Valley emergency.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_david_lindholm",
                    "obvious_cliche_reaction": "Make cartoonish mafia threats about ruining Roman's life.",
                    "original_chosen_reaction": "Speak in cool, polished Silicon Valley trust-and-safety legalese while framing the preservation subpoena as completely reasonable compliance.",
                    "new_light_reframe": "Makes Alder far scarier than Vegas hustlers because every hammer wears polite corporate procedure.",
                    "voice_fingerprint_check": "Sanitized Menlo Park executive register ('keep our facts precise', 'unauthorized pre-weekend access', 'standard California preservation demand').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Greg Halvorsen sneer at Ray's roastery beside an Alder VP sharpens his Beat 60 memory into cold focus.",
                    "whole_life_pressure": "$2,688 checking balance, Dennis's unread panic in San Jose, and zero glance allowed toward Hannah twenty yards away.",
                    "sensory_perceptions": {
                        "sight": "Rain beading on Halvorsen's cashmere lapels and Hannah's felt-tip pen moving steadily behind the press rope.",
                        "hearing": "Distant Williamsburg traffic and Lindholm's crisp Menlo Park cadence.",
                        "touch_and_kinesthetics": "Cold mist on bare knuckles and phone heavy inside his wool coat pocket.",
                        "smell": "Wet concrete, city bus exhaust, and cedar dampness.",
                        "taste": "Cold rain air.",
                    },
                    "triggered_memories": ["Beat 60 sliding Greg Halvorsen's $45,000 Paradise Valley check back across Ray's cedar bar."],
                    "emotions": {
                        "surface_emotion": "cool_unblinking_scrutiny",
                        "hidden_underlying_emotion": "sharp_protective_urgency_for_dennis_and_maya",
                    },
                    "needs": ["Get off the wet steps and call Dennis and Maya in San Jose immediately"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_greg_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Being publicly embarrassed twice in three months by a coach running twelve metal chairs bruises his ego deeply.",
                    "whole_life_pressure": "Series A tranche call with Scottsdale limited partners tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Roman's unimpressed posture in plain charcoal wool.",
                        "hearing": "Shutters still clicking near Hannah Cole's press rail.",
                        "touch_and_kinesthetics": "Damp cold seeping through expensive cashmere.",
                        "smell": "Wet wool and rain.",
                        "taste": "Bitter espresso aftertaste.",
                    },
                    "triggered_memories": ["Beat 60 leaving Ray Mendoza's Scottsdale roastery holding his own rejected $45,000 check."],
                    "emotions": {
                        "surface_emotion": "sharp_aggressive_resolve",
                        "hidden_underlying_emotion": "furious_contempt_for_jonah_beckwith_flinching_at_the_mic",
                    },
                    "needs": ["Remind Roman how thin his cash margin is and get back to Manhattan to rein Jonah in"],
                    "intentions": "Shake Roman's nerve on the sidewalk, then lock down Meridian's Series A leverage tonight.",
                    "internal_monologue": "Twice now this coffee-shop preacher has embarrassed my money in public. Jonah wants two weeks for a clinical review; I am giving him until Wednesday night to clean this up or Brent takes the chair.",
                },
                {
                    "character_id": "npc_david_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Treating human loneliness metrics like quarterly SaaS churn insulates him from seeing real people as anything beyond legal exposure.",
                    "whole_life_pressure": "Alder's general counsel waiting on a 6:00 PM briefing before Menlo Park files further discovery.",
                    "sensory_perceptions": {
                        "sight": "Roman's ringless hand steady at his coat pocket.",
                        "hearing": "Halvorsen's blunt Scottsdale temper contrasting with his own measured tone.",
                        "touch_and_kinesthetics": "Soft leather gloves keeping out Brooklyn chill.",
                        "smell": "Cold asphalt rain.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": ["Sutter & O'Brien's morning briefing showing Retention Horizon Four schema timestamps hitting a Sunnyvale test host."],
                    "emotions": {
                        "surface_emotion": "cool_executive_precision",
                        "hidden_underlying_emotion": "alert_concern_about_pacific_monthly_thursday_deadline",
                    },
                    "needs": ["Gauge whether Roman holds Priya's identity and lock down Pacific Monthly's ethics flank"],
                    "intentions": "Signal that Sutter & O'Brien's California demand is serious and verify Roman's exact posture before calling Nikhil Rao.",
                    "internal_monologue": "He did not blink when I mentioned Retention Horizon Four, which means either Dennis really is clean or somebody coached him well. Time to see what our Columbia Avenue security review turns up.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Old Beat 85 panic over dragging Maya's lab into federal crossfire resurfaces fast.",
                    "whole_life_pressure": "Holding a six-page Menlo Park preservation demand on his San Jose kitchen table.",
                    "sensory_perceptions": {
                        "sight": "Sutter & O'Brien LLP embossed letterhead beside Maya's laptop.",
                        "hearing": "Maya pacing tightly across hardwood floors.",
                        "touch_and_kinesthetics": "Cold ceramic coffee mug between stiff fingers.",
                        "smell": "Solder flux and burnt toast.",
                        "taste": "Stale dark roast.",
                    },
                    "triggered_memories": ["Beat 85 Bradford Keene's Delaware CFAA subpoena landing on this exact table."],
                    "emotions": {
                        "surface_emotion": "tense_protective_alarm",
                        "hidden_underlying_emotion": "dread_over_maya_losing_april_clients_after_her_15k_hit",
                    },
                    "needs": ["Hear directly from Roman before Maya's Sunnyvale lead pulls out"],
                    "intentions": "Wait by the laptop for Roman's Greenpoint call without touching a single line of the 2025 repo.",
                    "internal_monologue": "Do not touch GitHub, do not delete a byte, just wait for Roman to get inside.",
                    "offscreen_activity": "Photographs every page of Sutter & O'Brien's California notice beside Maya's paused April client email.",
                },
            ],
        },
        "screenplay_beat": {"script": s145},
        "player_handoff": {
            "active_dilemma": "Halvorsen and Alder VP David Lindholm just confirmed Menlo Park's Wednesday 5:00 PM PST deadline targeting Dennis's 2025 Sunnyvale repo while threatening Hannah's Pacific Monthly byline.",
            "prompt": "Get back to your Greenpoint room and call Dennis and Maya in San Jose immediately without breaching Miriam Cho's Priya wall.",
        },
    }
    beats.append((p145, b145))

    # =========================================================================
    # BEAT 146: The Second Invoice on Her Table
    # (Mon Feb 22, 2027, 6:10 PM EST / 3:10 PM PST - Greenpoint Hotel Room)
    # =========================================================================
    p146 = (
        "Forty-five minutes later at Monday, February 22 at 6:10 PM EST (3:10 PM PST in San Jose), back inside my quiet hundred-eight-dollar Greenpoint hotel room with rain tapping the dark sill, I set my laptop flat on the scarred desk and open a video call straight to Dennis and Maya. "
        "Maya is standing behind Dennis's chair in her olive work jacket holding a printed Sutter and O'Brien LLP preservation notice in one hand and her phone open to a Sunnyvale client email in the other, visibly furious rather than stoic. "
        "Honoring Miriam Cho's separate Priya screen and owning my share without a word of defensive smoothing, I put the exact Menlo Park picture on the table first: "
        "\"First rule, Dennis, Maya: do not touch, rename, or delete a single file inside that twenty twenty-five GitHub repository, because Alder wants a spoliation trap worse than they want your logs. "
        "Fifteen minutes ago outside Williamsburg Civic Hall, Alder's VP David Lindholm stood right beside Greg Halvorsen telling me Sutter and O'Brien gave you until Wednesday five p.m. Pacific. "
        "I am not going to insult you by pretending this didn't land on your kitchen table two months after Bradford Keene cost you fifteen grand, Maya. "
        "Read me the exact wording of that Menlo Park notice and tell me straight what just happened with your April Sunnyvale clients.\""
    )
    s146 = "\n".join([
        "INT. GREENPOINT HOTEL ROOM, BROOKLYN - EVENING",
        "",
        "Rain streaks pale glass. On Roman's laptop screen, MAYA holds a printed Sutter & O'Brien notice sharply beside DENNIS in San Jose.",
        "",
        "ROMAN",
        "First rule, Dennis, Maya: do not touch, rename, or delete a single file inside that twenty twenty-five GitHub repository, because Alder wants a spoliation trap worse than they want your logs. Fifteen minutes ago outside Williamsburg Civic Hall, Alder's VP David Lindholm stood right beside Greg Halvorsen telling me Sutter and O'Brien gave you until Wednesday five p.m. Pacific. I am not going to insult you by pretending this didn't land on your kitchen table two months after Bradford Keene cost you fifteen grand, Maya. Read me the exact wording of that Menlo Park notice and tell me straight what just happened with your April Sunnyvale clients. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "greenpoint_hotel_room", "emotional": "cool_unblinking_scrutiny -> grounded_accountable_steadiness"}, "Roman returns to Greenpoint and faces Dennis and Maya directly"),
        "",
        "MAYA (ON SCREEN)",
        "Good, because I am fresh out of patience for polite apologies, Roman! Twenty minutes after Sutter and O'Brien's courier walked down our driveway, one of the two Sunnyvale hardware leads who emailed me in January paused our twelve-thousand-dollar April retainer! Their general counsel got a quiet 'outside IP diligence inquiry' asking whether my acoustics lab shared test servers with a pending Menlo Park trade-secret action! "
        + sc("M", "person_or_agent", "npc_maya", 50, {"emotional": "dry_earned_pride -> sharp_unfiltered_anger", "knowledge_gained": "sunnyvale_april_12k_lead_paused_after_menlo_park_ip_diligence_inquiry"}, "Maya confronts Roman bitterly over her April Sunnyvale lead pausing right after her permanent $15k Q1 loss"),
        "",
        "Maya drops the printed subpoena onto the redwood tabletop beside Dennis's keyboard.",
        "",
        "MAYA (ON SCREEN)",
        "I already ate fifteen thousand dollars from Palo Alto in January because we stood straight against Rafael Solis! Now you walk into a Brooklyn wellness loft on your weekend off, hand Miriam's card to Dennis's old colleague, and somehow another Silicon Valley law firm drops an invoice straight onto my lab before dinner! Tell me why my business keeps paying tuition for your daylight fights, Halek!",
        "",
        "DENNIS (ON SCREEN)",
        "Hey, slow down, Maya, Roman did not ask me to bring Priya into this! I asked him Friday afternoon to hand her Miriam's card because I read M-R-D-R-E-T off Trevor's public PDF myself. Look at paragraph four of Nikhil Rao's preservation demand, Roman: Sutter and O'Brien demands all SSH and GitHub commit-access logs from February sixteenth through nineteenth on my old twenty twenty-five Sunnyvale Bluetooth-interference repo. "
        + sc("W", "object", "obj_menlo_preservation_notice", 75, {"spatial_location": "san_jose_kitchen_table_and_miriam_queue", "functional_or_digital_state": "sutter_obrien_ccp_2020_notice_demanding_feb_16_19_github_access_logs_due_wed_5pm_pst"}, "Sutter & O'Brien LLP California preservation notice logged in San Jose"),
        "",
        "DENNIS (ON SCREEN)",
        "Here is the trap inside paragraph four, Roman. I haven't touched a byte of that repo since last autumn, yet if Priya used our old shared sandbox key Thursday night to verify whether M-R-D-R-E-T matched SignalLoom's public packet, handing Nikhil Rao raw SSH timestamps hands Alder her exact IP address on a silver platter. And if I refuse before Wednesday five p.m. Pacific, Maya's second April client walks too! "
        + sc("N", "rule_or_effect", "trg_s3_menlo_repo_chilling_effect", 75, {"name": "The Sunnyvale Preservation Squeeze", "activation_status": "active", "condition": "Alder Social Systems' Menlo Park counsel Nikhil Rao uses a California CCP 2020 preservation demand on Dennis Chen's 2025 Sunnyvale GitHub repo to force Dennis to choose between turning over Feb 16-19 SSH access logs (exposing Priya Subramanian's pre-lockout metadata check) or fighting a motion to compel while outside diligence inquiries chill Maya's April Sunnyvale consulting leads right after her $15k Q1 loss.", "exceptions": ["California public-interest whistleblower privilege and public-spec proof defeat trade-secret discovery if no proprietary Alder code exists in the repo", "Dennis may never delete or alter a single byte once served without triggering severe spoliation sanctions"], "hard_invariants": ["Roman refuses to ask Dennis or Maya to lie, wipe logs, or sacrifice Maya's Sunnyvale business a second time", "Miriam Cho's separate attorney-client ethics wall between Priya Subramanian and Roman remains unbroken"], "cooldown_or_timer_hours": 48.0, "intensity_driver": "maya_12k_april_sunnyvale_lead_paused_48h_to_wednesday_5pm_pst_cutoff"}, "Plants trg_s3_menlo_repo_chilling_effect with 48-hour Wednesday 5 PM PST cutoff", trigger_id="trg_s3_menlo_repo_chilling_effect", targets=["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"]),
    ])
    b146 = {
        "turn_metadata": {
            "beat_id": 146,
            "scene_title": "The Second Invoice on Her Table",
            "location_id": "greenpoint_hotel_room",
            "in_world_timestamp": "2027-02-22T23:10:00Z",
            "in_world_day_label": "Monday, Feb 22, 2027 - 6:10 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "45 minutes",
            "calendar_check": "Advances monotonically +45m from Beat 145 (2027-02-22T22:25Z -> 23:10Z = Mon Feb 22, 6:10 PM EST / 3:10 PM PST).",
            "why_cut_here": "Cuts cleanly as Dennis exposes the brutal prisoner's dilemma inside Nikhil Rao's paragraph four: save Maya's April clients by exposing Priya's SSH log, or protect Priya while Maya eats a second hit.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Maya demands Roman own the real economic toll landing on her Sunnyvale lab; Dennis wants a clean legal line that neither sacrifices Maya nor betrays Priya.",
                    "what_if_they_fail": "Maya loses her $12k April recovery contract right after her permanent $15k Q1 hit, or Dennis accidentally hands Alder proof to crush Priya.",
                    "why_now": "Sutter & O'Brien's 48-hour California meet-and-confer clock just started ticking toward Wednesday 5:00 PM PST.",
                },
                "value_charge_flip": "san_jose_recovery: fragile_april_rebound -> acute_binary_crisis",
                "active_opposition_and_clock": "Nikhil Rao (Sutter & O'Brien LLP) California CCP 2020 preservation demand due Wednesday 5:00 PM PST (48.0h) + chilling diligence inquiry on Maya's April lead.",
                "someone_behaves_badly": "Maya snaps sharply and unfairly at Roman on speakerphone, blaming his Brooklyn fight for a second Silicon Valley invoice landing on her kitchen table after her permanent $15,000 Q1 loss.",
            },
            "core_problem": "IS: Corporate litigation costs fall asymmetrically on ordinary allies like Maya who already absorbed permanent Season 2 losses. SHOULD: Doing the right thing should not bankrupt your friends' businesses twice.",
            "pressure_and_dilemma": "Plant `trg_s3_menlo_repo_chilling_effect`: neither wiping logs nor selling out Priya is acceptable, yet Maya cannot absorb a second $12,000 hit.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman conducts the San Jose call strictly alone in his $108 Greenpoint room with zero contact with Hannah.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Alder's legal strike on Dennis's 2025 repo escalates the Silicon Valley front directly into Maya's April recovery leads.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Meridian's public SignalLoom PDF triggered Dennis's recognition of MRD-RET, pulling San Jose into the blast radius.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Held on background clock until Tuesday morning check-in with Trevor and Kyle.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Collides directly with newly planted trg_s3_menlo_repo_chilling_effect across San Jose and Chambers Street.",
                },
                {
                    "trigger_id": "trg_s3_menlo_repo_chilling_effect",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"],
                    "interaction_or_collision": "Newly planted 48-hour trigger locking Dennis and Maya between SSH log surrender and losing Maya's $12k April Sunnyvale retainer.",
                },
            ],
            "who_knows_what": {
                "npc_maya": {
                    "knows": ["Her Palo Alto Q1 $15k loss was permanent", "One of her two April Sunnyvale leads paused a $12k retainer after an IP diligence inquiry", "Sutter & O'Brien served Dennis a CCP 2020 preservation notice"],
                    "falsely_believes": ["Roman's Friday Williamsburg visit directly triggered Menlo Park's subpoena"],
                    "hides": ["Genuine financial fear that losing both April retainers will force her to shutter her independent acoustics LLC"],
                    "must_not_know": ["Any private details of Priya Subramanian's whistleblower representation under Miriam Cho"],
                    "nested_tom": ["Maya knows she spoke harshly to Roman, yet refuses to swallow polite calm while her business takes a second hit."],
                },
                "npc_dennis": {
                    "knows": ["He asked Roman to hand Miriam's card to Priya himself", "Paragraph 4 demands Feb 16-19 SSH access logs on his 2025 Bluetooth test repo", "He must not alter a single byte"],
                    "falsely_believes": ["Alder's lawyers already know Priya's exact login timestamp unless he fights a motion to compel"],
                    "hides": ["Sharp guilt watching Maya's spring recovery wobble for the second time in eight weeks"],
                    "must_not_know": ["What Priya has disclosed behind Miriam Cho's separate Chambers Street ethics wall"],
                    "nested_tom": ["Dennis knows Roman will not let him touch the repo and trusts Miriam Cho to read the legal seam before Wednesday."],
                },
            },
            "cause_and_effect": "Beat 145 Lindholm confirming Menlo Park's deadline -> Because Roman calls San Jose openly, Maya erupts over her paused $12k April Sunnyvale lead and Dennis exposes paragraph four's SSH trap, planting trg_s3_menlo_repo_chilling_effect -> Forces Roman and Miriam Cho straight onto a recorded line with Nikhil Rao tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maya",
                    "obvious_cliche_reaction": "Stoically declare she stands proudly with the cause regardless of losing another $12,000.",
                    "original_chosen_reaction": "Snap sharply at Roman, naming her permanent $15k Q1 hit and demanding why her Sunnyvale shop keeps paying tuition for his daylight fights.",
                    "new_light_reframe": "Grounds Season 3 in real adult consequences where allies have finite financial skin and genuine resentment when threatened twice.",
                    "voice_fingerprint_check": "Blunt, practical hardware-founder cadence ('fresh out of patience for polite apologies', 'paying tuition for your daylight fights').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Taking Maya's anger without defending himself mirrors his Beat 45 discipline in Scottsdale, yet hearing $12,000 wobble after her $15,000 scar cuts deep.",
                    "whole_life_pressure": "$2,688 liquid checking; zero spare cash to float anyone's California retainer.",
                    "sensory_perceptions": {
                        "sight": "Maya's flushed, unblinking frustration on the laptop screen beside the crisp Sutter & O'Brien seal.",
                        "hearing": "Rain tapping Greenpoint glass and Dennis's steady, anxious voice over laptop speakers.",
                        "touch_and_kinesthetics": "Warm desk edge under flat palms.",
                        "smell": "Damp winter wool and radiator dust.",
                        "taste": "Plain tap water.",
                    },
                    "triggered_memories": ["Beat 122 Maya smiling on speakerphone saying two Sunnyvale audio engineers just emailed her lab for April."],
                    "emotions": {
                        "surface_emotion": "grounded_accountable_steadiness",
                        "hidden_underlying_emotion": "heavy_guilt_over_maya_taking_a_second_silicon_valley_hit",
                    },
                    "needs": ["Get Miriam Cho and Nikhil Rao on a recorded line immediately before Maya loses her April contract"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_maya",
                    "entity_type": "human",
                    "unconscious_effects": "Two months of scraping past a $15,000 Q1 crater left zero emotional buffer for another corporate legal letter.",
                    "whole_life_pressure": "April studio lease renewal in Sunnyvale depends on those two consulting retainers clearing.",
                    "sensory_perceptions": {
                        "sight": "Paused Sunnyvale client email glowing beside Roman's calm Brooklyn face.",
                        "hearing": "Dennis jumping in to absorb the blame beside her.",
                        "touch_and_kinesthetics": "Crisp stiff paper crease pressing against her thumb.",
                        "smell": "San Jose afternoon dust and coffee.",
                        "taste": "Dry metallic frustration.",
                    },
                    "triggered_memories": ["Beat 114 watching her Palo Alto Q1 cancellation email hit after Bradford Keene's Delaware filing."],
                    "emotions": {
                        "surface_emotion": "sharp_unfiltered_anger",
                        "hidden_underlying_emotion": "raw_fear_that_her_independent_lab_cannot_survive_two_hits_in_one_quarter",
                    },
                    "needs": ["Clear her Sunnyvale lab cleanly without waiting three months for a court dismissal"],
                    "intentions": "Force Roman and Dennis to confront the real dollar cost before making another tactical move.",
                    "internal_monologue": "I love Dennis and I respect Roman, and right now I am furious at both of them. Standing straight felt noble in January until April's rent came due.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Refuses to let Roman eat blame for a favor Dennis himself initiated on Friday.",
                    "whole_life_pressure": "48 hours to answer Sutter & O'Brien without committing spoliation or burning Priya.",
                    "sensory_perceptions": {
                        "sight": "Paragraph four's bold February 16-19 date range.",
                        "hearing": "Maya's sharp breathing beside his shoulder.",
                        "touch_and_kinesthetics": "Cold desk laminate beneath his forearms.",
                        "smell": "Dry paper toner.",
                        "taste": "Cold coffee.",
                    },
                    "triggered_memories": ["Beat 135 recognizing M-R-D-R-E-T on Trevor's Meridian privacy appendix."],
                    "emotions": {
                        "surface_emotion": "urgent_protective_candor",
                        "hidden_underlying_emotion": "intense_conflict_between_loyalty_to_maya_and_protecting_priya",
                    },
                    "needs": ["Find a clean legal path out of paragraph four before Wednesday 5:00 PM PST"],
                    "intentions": "Lay out the exact SSH trap plainly so Roman and Miriam Cho can counter Sutter & O'Brien.",
                    "internal_monologue": "I dragged Priya's name into Friday's call myself. If I hand Rao those SSH timestamps, Alder crucifies her; if I stall, Maya loses April.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s146},
        "player_handoff": {
            "active_dilemma": "Maya just lost her patience over a paused $12k April Sunnyvale contract, and Nikhil Rao's paragraph four traps Dennis between exposing Priya's SSH log and letting Maya bleed twice.",
            "prompt": "Put Miriam Cho and Menlo Park litigator Nikhil Rao on a recorded line tonight to probe Alder's exact leverage.",
        },
    }
    beats.append((p146, b146))

    # =========================================================================
    # BEAT 147: The Menlo Park Call
    # (Mon Feb 22, 2027, 8:00 PM EST / 5:00 PM PST - Greenpoint Hotel Room)
    # =========================================================================
    p147 = (
        "An hour and fifty minutes later at Monday, February 22 at 8:00 PM EST (5:00 PM PST in California), I sit upright on the edge of my narrow Greenpoint bed with Miriam Cho patched cleanly onto a recorded New York-California conference bridge alongside Sutter and O'Brien LLP senior litigation partner Nikhil Rao (forty-two, calm Menlo Park cadence, zero Bradford Keene bluster) after Dennis formally authorized Miriam to handle initial California meet-and-confer strictly on the 2025 repo without crossing her separate Chambers Street ethics wall. "
        "Before Rao can lecture us on corporate intellectual property, I speak briefly and cleanly on Miriam's tape so he knows exactly where the wall sits: "
        "\"Roman Halek on the recorded bridge strictly regarding my own public Williamsburg testimony and my friend's twenty twenty-five Bluetooth test repository, Mr. Rao, with Ms. Cho representing our meet-and-confer interest. "
        "Let us skip the polite diligence theater: twenty minutes after your courier left San Jose, an anonymous IP inquiry spooked Maya's twelve-thousand-dollar April acoustic client. "
        "Before Wednesday five p.m. Pacific arrives, put your exact California stipulation on Ms. Cho's tape so we can hear plainly what Alder Social Systems actually wants in exchange for leaving a small Sunnyvale hardware lab alone.\""
    )
    s147 = "\n".join([
        "INT. GREENPOINT HOTEL ROOM, BROOKLYN - NIGHT",
        "",
        "A yellow desk lamp lights Roman's open notepad beside his speakerphone. MIRIAM CHO (V.O.) and Menlo Park partner NIKHIL RAO (V.O.), 42, hold the recorded bridge.",
        "",
        "ROMAN",
        "Roman Halek on the recorded bridge strictly regarding my own public Williamsburg testimony and my friend's twenty twenty-five Bluetooth test repository, Mr. Rao, with Ms. Cho representing our meet-and-confer interest. Let us skip the polite diligence theater: twenty minutes after your courier left San Jose, an anonymous IP inquiry spooked Maya's twelve-thousand-dollar April acoustic client. Before Wednesday five p.m. Pacific arrives, put your exact California stipulation on Ms. Cho's tape so we can hear plainly what Alder Social Systems actually wants in exchange for leaving a small Sunnyvale hardware lab alone.",
        "",
        "NIKHIL RAO (V.O.)",
        "First, Mr. Halek, Sutter and O'Brien does not contact third-party customers; if a Sunnyvale firm checks public federal PACER filings before signing a vendor agreement, that is routine corporate diligence, not harassment. Second, I have zero interest in bankrupting an independent acoustics shop or litigating a twenty twenty-five Bluetooth benchmark. "
        + sc("W", "person_or_agent", "npc_nikhil_rao", 50, {"location": "menlo_park_sutter_obrien_office", "age": 42, "role": "senior_litigation_partner_sutter_obrien_llp", "emotional": "surgical_reasonable_composure"}, "Menlo Park trade-secret partner Nikhil Rao enters directly on the recorded bridge"),
        "",
        "Paper turns softly on the California line.",
        "",
        "NIKHIL RAO (V.O.)",
        "Here is our clean stipulated offer for Ms. Cho's record. By Wednesday at five p.m. Pacific, Mr. Chen produces solely the unedited February sixteenth through nineteenth SSH and GitHub authentication logs for that shared Sunnyvale repository, paired with a brief declaration confirming he holds no Alder Social Systems ranking weights. The same afternoon, my firm dismisses Mr. Chen from our Northern California John Doe schedule and issues a formal non-target clearance letter Maya can forward straight to her April clients. Fair, narrow, and finished in forty-eight hours.",
        "",
        "MIRIAM CHO (V.O.)",
        "Notice how surgical that offer sounds, Mr. Rao, and notice what you omitted: your John Doe complaint claims 'M-R-D-R-E-T' linkage constitutes proprietary trade-secret telemetry. Under California Civil Code Section thirty-four-twenty-six, you do not get expedited third-party SSH authentication logs to go hunting for a whistleblower's IP address unless you first identify an actual non-public trade secret with reasonable particularity. We will serve our formal California meet-and-confer response before Wednesday five p.m. Pacific. Good evening, Counselor. "
        + sc("M", "person_or_agent", "npc_miriam_cho", 25, {"emotional": "sharp_pragmatic_caution -> razor_procedural_counterattack"}, "Miriam Cho identifies California Section 3426 trade-secret particularity defense without breaching Priya's wall"),
        "",
        "Rao's line clicks cleanly off. Miriam exhales once across Chambers Street.",
        "",
        "MIRIAM CHO (V.O.)",
        "Hear the trap cleanly, Roman, without me saying a single syllable about my separate client across this office. Rao isn't Bradford Keene; he didn't forge a thing, and his clearance letter would save Maya's twelve grand tomorrow morning if Dennis hands over those four days of SSH logs. Yet the second Dennis turns over unredacted SSH authentication headers, Alder unmasks whoever queried that sandbox Thursday night. Unless we prove before Wednesday afternoon that M-R-D-R-E-T's packet handshake is already public record, Dennis has to choose between Maya's April invoice and an innocent engineer's neck. Meet me at Chambers Street tomorrow at eleven-forty-five after you check on Brooklyn and Scottsdale. "
        + sc("N", "rule_or_effect", "trg_s3_menlo_repo_chilling_effect", 25, {"activation_status": "firing", "intensity_level": "rao_offers_non_target_clearance_letter_for_maya_in_exchange_for_feb_16_19_ssh_logs"}, "Rao locks the narrow clearance-for-SSH-logs trap onto Dennis and Maya", trigger_id="trg_s3_menlo_repo_chilling_effect", targets=["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"]),
    ])
    b147 = {
        "turn_metadata": {
            "beat_id": 147,
            "scene_title": "The Menlo Park Call",
            "location_id": "greenpoint_hotel_room",
            "in_world_timestamp": "2027-02-23T01:00:00Z",
            "in_world_day_label": "Monday, Feb 22, 2027 - 8:00 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 50 minutes",
            "calendar_check": "Advances monotonically +1h50m from Beat 146 (2027-02-22T23:10Z -> 2027-02-23T01:00Z = Mon Feb 22, 8:00 PM EST / 5:00 PM PST).",
            "why_cut_here": "Cuts right as Miriam frames the razor edge: Rao's clean non-target clearance letter would save Maya's $12k tomorrow—at the cost of unmasking whoever queried the sandbox Thursday night.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nikhil Rao wants four days of raw SSH auth logs disguised as a painless clearance deal; Miriam and Roman want to defeat trade-secret particularity without sacrificing Maya.",
                    "what_if_they_fail": "Dennis is forced into a brutal choice Wednesday afternoon between Maya's lab and Priya's freedom.",
                    "why_now": "5:00 PM PST Monday starts the 48-hour California meet-and-confer countdown.",
                },
                "value_charge_flip": "legal_clarity: murky_threat -> razor_tempting_trap",
                "active_opposition_and_clock": "Nikhil Rao's reasonable-sounding California stipulation ticking 48 hours to Wednesday 5:00 PM PST.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Unlike Bradford Keene's crude forgeries, Nikhil Rao plays spotless Silicon Valley civil procedure that makes selling out a whistleblower look like rational business hygiene. SHOULD: Legal process should not turn friends into informants.",
            "pressure_and_dilemma": "Miriam must defend Dennis's repo strictly on California trade-secret particularity while preserving an airtight ethics wall around Priya Subramanian.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman handles the legal call entirely solo in Greenpoint with zero West 23rd Street bleed.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Alder's John Doe suit hunts specifically for the technical source behind Hannah's Thursday Alder probe.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "MRD-RET packet linkage bridges Meridian's wristband straight into Rao's trade-secret claim.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Scheduled for Tuesday morning check-in with Trevor and Kyle.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Miriam's strict client ethics screen holds firm even as Rao's SSH request aims right at Priya's trail.",
                },
                {
                    "trigger_id": "trg_s3_menlo_repo_chilling_effect",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"],
                    "interaction_or_collision": "Rao sweetens the squeeze with a formal non-target clearance letter for Maya if Dennis surrenders the Feb 16-19 SSH logs.",
                },
            ],
            "who_knows_what": {
                "npc_nikhil_rao": {
                    "knows": ["Miriam Cho invoked California Section 3426 trade-secret particularity", "Maya's April client already paused over the public PACER filing"],
                    "falsely_believes": ["Economic pressure on Maya's small lab will persuade Dennis to sign the narrow SSH stipulation before Wednesday 5 PM PST"],
                    "hides": ["That Alder's security team is simultaneously pulling Columbia Avenue badge and credit-card logs to narrow the suspect pool"],
                    "must_not_know": ["That Miriam Cho already represents Priya Subramanian behind a separate Chambers Street ethics screen"],
                    "nested_tom": ["Rao expects Miriam Cho to recognize how clean his clearance letter looks compared to fighting a California motion to compel."],
                },
                "npc_miriam_cho": {
                    "knows": ["Rao is far cleaner and more dangerous than Bradford Keene", "Only proving MRD-RET's handshake is already public defeats Rao's trade-secret particularity without touching Priya's private files"],
                    "falsely_believes": ["Alder has not yet traced Roman's Saturday Morningside Heights coffee meeting with Priya"],
                    "hides": ["Urgent focus checking FCC public Bluetooth filings tonight to shield both Dennis and her separate client"],
                    "must_not_know": ["What Hannah Cole is drafting behind West 23rd Street's wall for Thursday"],
                    "nested_tom": ["Miriam knows Roman understood immediately why those four days of SSH logs cannot leave San Jose."],
                },
            },
            "cause_and_effect": "Beat 146 Maya's paused April lead -> Because Roman and Miriam put Nikhil Rao on tape, Rao reveals his seductive clearance-for-SSH-logs trap and Miriam spots the California Section 3426 public-record defense -> Sends Roman into Tuesday morning facing both the $4,200 buyout front and Chambers Street's technical hunt.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nikhil_rao",
                    "obvious_cliche_reaction": "Sneer aggressively like Bradford Keene and threaten criminal charges.",
                    "original_chosen_reaction": "Sound utterly reasonable, disclaim third-party harassment politely, and dangle a crisp non-target clearance letter that makes betrayal feel like sensible business.",
                    "new_light_reframe": "Elevates Season 3's antagonism from Vegas thugs to elite Silicon Valley civil litigation.",
                    "voice_fingerprint_check": "Measured, crisp Palo Alto/Menlo Park partner cadence ('routine corporate diligence', 'fair, narrow, and finished in forty-eight hours').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Recognizing how much harder it is to fight a polite lawyer who breaks zero laws sharpens his respect for Miriam's statutory precision.",
                    "whole_life_pressure": "Three nights left in Greenpoint on $2,688 checking; Thursday LGA flight booked.",
                    "sensory_perceptions": {
                        "sight": "Yellow lamplight pooling across handwritten legal notes on hotel stationery.",
                        "hearing": "Rao's smooth California voice fading into Miriam's crisp Manhattan warning.",
                        "touch_and_kinesthetics": "Cool ballpoint pen resting steady between dry fingers.",
                        "smell": "Clean hotel linen and winter radiator warmth.",
                        "taste": "Dry evening air.",
                    },
                    "triggered_memories": ["Beat 116 Bradford Keene blundering onto Miriam's tape—contrasted sharply with Nikhil Rao's spotless discipline."],
                    "emotions": {
                        "surface_emotion": "taut_analytical_clarity",
                        "hidden_underlying_emotion": "sober_recognition_that_alder_plays_far_cleaner_than_solis",
                    },
                    "needs": ["Protect Trevor and Kyle Tuesday morning, then meet Miriam at Chambers Street for the Section 3426 public-record play"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Walking a razor attorney-client wall between two intertwined clients demands surgical compartmentalization.",
                    "whole_life_pressure": "Late Monday dinner sitting cold beside her Chambers Street monitor.",
                    "sensory_perceptions": {
                        "sight": "California Civil Code Section 3426 annotations beside public FCC Bluetooth database queries.",
                        "hearing": "Sleet tapping Chambers Street glass.",
                        "touch_and_kinesthetics": "Stiff neck from ten hours of filings.",
                        "smell": "Cold sesame noodles and paper folders.",
                        "taste": "Lukewarm jasmine tea.",
                    },
                    "triggered_memories": ["Season 2 Beat 86 winning Delaware prior restraint only to face seven days of expedited discovery."],
                    "emotions": {
                        "surface_emotion": "razor_procedural_counterattack",
                        "hidden_underlying_emotion": "protective_vigilance_for_priya_behind_the_other_door",
                    },
                    "needs": ["Find a public regulatory filing showing MRD-RET's Bluetooth spec before Tuesday noon"],
                    "intentions": "Pull public FCC hardware test filings for SignalLoom Telemetry tonight and review NY AG Consumer Frauds docket inquiries.",
                    "internal_monologue": "Rao is good. If I do not hand Dennis a public-spec shield by tomorrow afternoon, Maya's rent bill is going to break that kitchen table.",
                    "offscreen_activity": "Queries the FCC public equipment-authorization database for SignalLoom Telemetry hardware IDs.",
                },
            ],
        },
        "screenplay_beat": {"script": s147},
        "player_handoff": {
            "active_dilemma": "Nikhil Rao dangled a clean clearance letter for Maya's $12k April contract in exchange for Dennis's Feb 16-19 SSH logs, putting Priya's neck directly on the block unless Miriam finds public proof of MRD-RET's packet spec.",
            "prompt": "Advance to Tuesday morning in Williamsburg to face Meridian's counter-move against Trevor O'Malley and Kyle.",
        },
    }
    beats.append((p147, b147))

    # =========================================================================
    # BEAT 148: The Credit Score Squeeze
    # (Tue Feb 23, 2027, 9:30 AM EST / 7:30 AM MST - Bedford Ave Coffee Counter)
    # =========================================================================
    p148 = (
        "Thirteen hours and thirty minutes later at Tuesday, February 23 at 9:30 AM EST (7:30 AM MST in Arizona), winter glare hits the steamed glass of the narrow Bedford Avenue coffee counter in Williamsburg. "
        "Trevor O'Malley slides a crisp three-page PDF email from Brent Gallagher across the counter beside his untouched oat cortado while Marcus and Kyle connect live on speakerphone from Ray Mendoza's Scottsdale studio holding the exact same nine a.m. offer. "
        "Honoring my rule never to push another grown man into martyrdom to serve my own pride, I read paragraph three of Gallagher's 'Good-Faith Transition Release' once and address both rooms completely flat: "
        "\"Read paragraph three slowly before either of you touches a pen, Trevor, Kyle. "
        "Nine o'clock sharp after Halvorsen saw Williamsburg freeze, Brent Gallagher magically decided to waive both four-thousand-two-hundred-dollar buyouts in full by Wednesday six p.m., right in exchange for a binding confidentiality and non-disparagement gag forbidding you from speaking to any regulator, municipal board, or journalist. "
        "I am not going to stand here on twenty-six hundred dollars and tell either of you to sacrifice your security clearance or your work truck for my fight. "
        "Tell me straight what your real personal clock looks like right now, because whatever you choose belongs strictly to you.\""
    )
    s148 = "\n".join([
        "INT. BEDFORD AVENUE COFFEE COUNTER, WILLIAMSBURG - MORNING",
        "",
        "Cold sun hits steamed glass beside TREVOR O'MALLEY's printed three-page waiver. KYLE (V.O.) and MARCUS (V.O.) listen tight over speakerphone from Scottsdale.",
        "",
        "ROMAN",
        "Read paragraph three slowly before either of you touches a pen, Trevor, Kyle. Nine o'clock sharp after Halvorsen saw Williamsburg freeze, Brent Gallagher magically decided to waive both four-thousand-two-hundred-dollar buyouts in full by Wednesday six p.m., right in exchange for a binding confidentiality and non-disparagement gag forbidding you from speaking to any regulator, municipal board, or journalist. I am not going to stand here on twenty-six hundred dollars and tell either of you to sacrifice your security clearance or your work truck for my fight. Tell me straight what your real personal clock looks like right now, because whatever you choose belongs strictly to you. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "bedford_ave_coffee_counter_williamsburg", "emotional": "taut_analytical_clarity -> sober_respectful_candor"}, "Roman puts Gallagher's identical NDA buyout offers plainly before Trevor and Kyle without pressuring either man"),
        "",
        "KYLE (V.O.)",
        "I hate how clean they made this look, Roman. My pickup refinance closes with Mesa Credit Union Friday at two o'clock, and if Gallagher drops a forty-two-hundred-dollar collections flag on my report before then, my rate jumps four points and I lose my warehouse hauling run. Gavin told me not to sign a hush gag, easy for him to say from Denver when his truck note isn't sitting on the table. I got thirty-two hours to decide whether staying silent buys my livelihood back. "
        + sc("M", "person_or_agent", "npc_kyle", 50, {"emotional": "stung_embarrassed_awakening -> cornered_pragmatic_dread", "knowledge_gained": "received_gallagher_4200_waiver_contingent_on_wednesday_6pm_nda_gag"}, "Kyle faces acute Friday truck-loan pressure against Gallagher's Wednesday 6 PM NDA buyout waiver"),
        "",
        "MARCUS (V.O.)",
        "Hear the math on Scottsdale's side too, Roman. Gallagher knows Kyle is the only guy in Arizona holding both a signed Clause Nine-B email and a five-day cancellation threat. If Kyle signs that NDA before Wednesday six p.m., Meridian walks into Arizona clean as fresh snow and Ray's shop loses its only direct witness down here. Still, Roman's right: nobody in Ray's room is guilting a twenty-five-year-old over his truck.",
        "",
        "Trevor folds paragraph three neatly along the crease, his face gray with quiet anger.",
        "",
        "TREVOR O'MALLEY",
        "Same exact play up here, Roman. Twenty minutes ago my actuarial firm's HR compliance lead sent me a polite Slack ping asking why a Brooklyn neighborhood blog listed my full name testifying in a 'consumer-contract dispute.' I already talked on the record to that Pacific Monthly reporter outside Civic Hall last night, so signing Gallagher's gag today would make me look crooked on top of rattled. Still, if Meridian dings my credit on March first, compliance puts my pension-audit credential under formal review. "
        + sc("M", "person_or_agent", "npc_trevor_omalley", 50, {"emotional": "blunt_cornered_candor -> strained_defiant_calculation", "knowledge_gained": "firm_hr_flagged_civic_hall_blog_and_gallagher_offered_wed_6pm_nda_waiver"}, "Trevor's actuarial HR flags his civic testimony as Gallagher dangles the Wednesday 6 PM NDA waiver"),
        "",
        "TREVOR O'MALLEY",
        "Tell me one honest thing before you head into Manhattan for your lawyer, Halek: if I refuse Gallagher's Wednesday six o'clock waiver and stand on my own name, is any actual New York regulator looking at Clause Nine-B, or am I just stepping in front of a bus for a magazine headline? "
        + sc("N", "rule_or_effect", "trg_s3_biometric_cancellation_trap", 25, {"activation_status": "firing", "intensity_level": "gallagher_deploys_coordinated_wed_6pm_nda_buyout_waivers_in_scottsdale_and_brooklyn"}, "Gallagher converts Clause 9-B collections threats into coordinated Wednesday 6 PM hush-NDA buyouts across both cities", trigger_id="trg_s3_biometric_cancellation_trap", targets=["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"]),
    ])
    b148 = {
        "turn_metadata": {
            "beat_id": 148,
            "scene_title": "The Credit Score Squeeze",
            "location_id": "bedford_ave_coffee_counter_williamsburg",
            "in_world_timestamp": "2027-02-23T14:30:00Z",
            "in_world_day_label": "Tuesday, Feb 23, 2027 - 9:30 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 30 minutes",
            "calendar_check": "Advances monotonically +13h30m from Beat 147 (2027-02-23T01:00Z -> 14:30Z = Tue Feb 23, 9:30 AM EST / 7:30 AM MST).",
            "why_cut_here": "Cuts cleanly on Trevor's blunt question: is any actual regulator stepping up before Wednesday 6:00 PM, or is he jumping in front of a bus alone?",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Brent Gallagher wants both Kyle and Trevor silenced under NDAs by Wednesday 6 PM; Trevor wants honest proof that standing firm actually moves a regulator before risking his clearance.",
                    "what_if_they_fail": "Both witnesses sign hush NDAs before Thursday's press lock, leaving Meridian spotless in both states.",
                    "why_now": "Gallagher's 9:00 AM identical waivers set a synchronized 33-hour Wednesday 6:00 PM deadline.",
                },
                "value_charge_flip": "witness_solidarity: unified -> buckling_under_real_credit_stakes",
                "active_opposition_and_clock": "Gallagher's Wednesday 6:00 PM NDA buyout cutoff + Kyle's Friday 2:00 PM truck-loan closing + Trevor's March 1 auto-draft.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Corporate NDAs work precisely because ordinary workers have real truck loans and HR clearances that idealism cannot pay. SHOULD: Adult agency means refusing to coerce allies into fighting your war.",
            "pressure_and_dilemma": "Roman honors his hard invariant not to shame Kyle or Trevor, meaning the only way to keep Trevor standing is bringing real New York regulatory enforcement to the table today.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Trevor mentions talking on the record to Hannah outside Civic Hall; Roman asks zero questions about Hannah's story.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Silencing Trevor and Kyle under NDAs before Wednesday evening would strip Pacific Monthly's Meridian half of live named witnesses.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Gallagher executes a synchronized two-city hush-release blitz across Scottsdale and Brooklyn.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Clause 9-B's $4,200 threat converts directly into leverage for binding non-disparagement agreements.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Running parallel as Roman heads to Chambers Street at 11:45 AM.",
                },
                {
                    "trigger_id": "trg_s3_menlo_repo_chilling_effect",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"],
                    "interaction_or_collision": "Wednesday 5:00 PM PST San Jose clock runs parallel to Gallagher's Wednesday 6:00 PM NDA cutoff.",
                },
            ],
            "who_knows_what": {
                "npc_trevor_omalley": {
                    "knows": ["Gallagher offered to waive $4,200 in exchange for a binding NDA by Wednesday 6 PM", "His firm's HR already spotted his name on a civic-hall blog", "Roman refused to pressure him"],
                    "falsely_believes": ["He may be completely alone with zero state enforcement backing him"],
                    "hides": ["Genuine anger at being bullied by a wellness lounge while genuinely scared for his actuarial credential"],
                    "must_not_know": ["About Roman's personal relationship with Hannah Cole or Priya Subramanian's Chambers Street retainer"],
                    "nested_tom": ["Trevor respects that Roman didn't deliver a speech and wants to see if Miriam Cho can deliver real state backing today."],
                },
                "npc_kyle": {
                    "knows": ["His Mesa Credit Union truck refinance closes Friday at 2:00 PM", "Gallagher's NDA erases his $4,200 collections threat immediately", "Neither Roman nor Marcus will shame him if he signs"],
                    "falsely_believes": ["Signing quietly is probably the only realistic way to save his hauling job"],
                    "hides": ["Sharp internal conflict between protecting his truck and letting Gallagher win"],
                    "must_not_know": ["Anything about Alder Social Systems, Dennis, or Priya"],
                    "nested_tom": ["Kyle hears the real weight in Roman's silence and realizes he is truly free to decide before tomorrow."],
                },
            },
            "cause_and_effect": "Beat 145 Halvorsen's threat -> Because Gallagher drops synchronized Wednesday 6 PM NDA buyout releases in both cities, Kyle leans toward folding to save his Friday truck loan and Trevor demands real NY regulatory backing -> Sends Roman straight to Chambers Street needing both FCC public proof for San Jose and NY Consumer Frauds enforcement for Brooklyn.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kyle",
                    "obvious_cliche_reaction": "Vow heroically to reject the buyout and let his truck get repossessed for justice.",
                    "original_chosen_reaction": "Push back bluntly against Gavin's safe Denver advice and admit his Friday 2:00 PM credit-union refinance makes signing the hush waiver brutally tempting.",
                    "new_light_reframe": "Shows why real working-class vulnerability makes corporate NDAs terrifyingly effective.",
                    "voice_fingerprint_check": "Plain Arizona tradesman realism ('my pickup refinance closes with Mesa Credit Union Friday at two', 'easy for him to say from Denver').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Honoring Kyle's free agency hurts because he knows how close Kyle is to signing, yet coercing him would betray everything twelve chairs stand for.",
                    "whole_life_pressure": "11:45 AM Chambers Street appointment with Miriam Cho; subway fare off $2,688 balance.",
                    "sensory_perceptions": {
                        "sight": "Bright winter glare over Bedford Avenue and Trevor's creased waiver page.",
                        "hearing": "Espresso steam hissing behind Kyle's tense Arizona voice on speaker.",
                        "touch_and_kinesthetics": "Cold marble counter chilling his wrist.",
                        "smell": "Roasted espresso and wet sidewalk wool.",
                        "taste": "Black drip coffee.",
                    },
                    "triggered_memories": ["Beat 45 refunding $900 out of $2,800 in Scottsdale so nine men could choose freely without coercion."],
                    "emotions": {
                        "surface_emotion": "sober_respectful_candor",
                        "hidden_underlying_emotion": "quiet_resolve_to_get_trevor_real_state_backing_by_afternoon",
                    },
                    "needs": ["Get to Miriam Cho at 11:45 AM for both the NY AG Consumer Frauds lead and the public SignalLoom spec"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_trevor_omalley",
                    "entity_type": "human",
                    "unconscious_effects": "Being nudged by HR over a civic hearing makes him feel penalized twice for acting like an honest citizen.",
                    "whole_life_pressure": "March 1 credit-card auto-draft and quarterly pension-audit sign-off.",
                    "sensory_perceptions": {
                        "sight": "Paragraph three's bold non-disparagement clause.",
                        "hearing": "Kyle admitting how close he is to signing in Arizona.",
                        "touch_and_kinesthetics": "Stiff fingers tapping his cold ceramic cup.",
                        "smell": "Oat milk and espresso.",
                        "taste": "Bitter cortado.",
                    },
                    "triggered_memories": ["Signing Meridian's November welcome tablet believing clinical language meant ethical accountability."],
                    "emotions": {
                        "surface_emotion": "strained_defiant_calculation",
                        "hidden_underlying_emotion": "real_anxiety_over_his_actuarial_clearance",
                    },
                    "needs": ["Know whether New York regulators are actually moving before Wednesday 6:00 PM"],
                    "intentions": "Hold off signing Gallagher's NDA until Roman checks back after Chambers Street.",
                    "internal_monologue": "I am not a crusader; I am an actuary with a mortgage in Greenpoint. Still, letting a wellness lounge buy my silence after failing my wrist score turns my stomach.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s148},
        "player_handoff": {
            "active_dilemma": "Gallagher's Wednesday 6:00 PM NDA buyout offers have Kyle on the verge of folding in Scottsdale and Trevor's HR compliance desk asking questions in Brooklyn.",
            "prompt": "Meet Miriam Cho at Chambers Street at 11:45 AM to secure both a public-record shield for San Jose and real New York consumer-fraud backing for Trevor.",
        },
    }
    beats.append((p148, b148))

    # =========================================================================
    # BEAT 149: The Ethics Wall at Chambers Street
    # (Tue Feb 23, 2027, 11:45 AM EST / 16:45 UTC - Miriam Cho Law Office)
    # =========================================================================
    p149 = (
        "Two hours and fifteen minutes later at Tuesday, February 23 at 11:45 AM EST (16:45 UTC), I walk into Miriam Cho's fourth-floor Chambers Street office and stop short by the oak reception rail when I notice the frosted glass doors of her smaller side conference room closed tight with a plain 'Attorney-Client Session' placarded cleanly across the latch. "
        "Keeping my eyes straight on Miriam's open desk without asking a single word about who sits behind that frosted glass, I lay Trevor's three-page NDA buyout waiver flat beside my legal pad and get straight to both Wednesday clocks: "
        "\"Zero glance at your side conference room, Miriam, your client wall stays concrete. "
        "Here is our live two-front bleed before tomorrow evening: Brent Gallagher just dropped identical Wednesday six p.m. non-disparagement buyout waivers on Trevor in Brooklyn and Kyle in Scottsdale, and Kyle is forty-eight hours from losing his truck refinance if collections hit. "
        "Meanwhile Dennis and Maya sit twenty-nine hours from Nikhil Rao's California SSH cutoff. "
        "Tell me straight whether any New York consumer regulator actually moved after last night's Williamsburg transcript, and tell me whether you found a clean public-record seam that cuts Rao's trade-secret claim off at the knees.\""
    )
    s149 = "\n".join([
        "INT. MIRIAM CHO LAW OFFICE, MANHATTAN - LATE MORNING",
        "",
        "Frosted side-room doors stay closed down the corridor. MIRIAM CHO slides two stamped folders across oak beside Roman's pad.",
        "",
        "ROMAN",
        "Zero glance at your side conference room, Miriam, your client wall stays concrete. Here is our live two-front bleed before tomorrow evening: Brent Gallagher just dropped identical Wednesday six p.m. non-disparagement buyout waivers on Trevor in Brooklyn and Kyle in Scottsdale, and Kyle is forty-eight hours from losing his truck refinance if collections hit. Meanwhile Dennis and Maya sit twenty-nine hours from Nikhil Rao's California SSH cutoff. Tell me straight whether any New York consumer regulator actually moved after last night's Williamsburg transcript, and tell me whether you found a clean public-record seam that cuts Rao's trade-secret claim off at the knees. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "miriam_cho_manhattan_office", "emotional": "sober_respectful_candor -> taut_procedural_focus"}, "Roman arrives at Chambers Street respecting Miriam's frosted-glass Priya screen"),
        "",
        "MIRIAM CHO",
        "Two genuine breaks on strictly public records, Roman, zero overlap with anything behind that side door. First, Senior Investigator Celia Vargas over at the New York Attorney General's Consumer Frauds and Protection Bureau pulled Williamsburg's municipal transcript at eight-thirty this morning and opened preliminary inquiry N-Y-C-F-twenty-seven-zero-eight-eight-four into Meridian's Clause Nine-B biometric exit lock. Here is Ms. Vargas's official public intake card for Trevor O'Malley; a non-disparagement NDA cannot legally bar a consumer from filing with the Attorney General under New York law. "
        + sc("W", "object", "obj_ny_ag_consumer_inquiry", 75, {"spatial_location": "miriam_cho_desk_and_roman_pocket", "functional_or_digital_state": "ny_ag_consumer_frauds_inquiry_ny_cf_27_0884_opened_by_celia_vargas_targeting_clause_9b"}, "NY AG Consumer Frauds opens inquiry NY-CF-27-0884 into Clause 9-B"),
        "",
        "Miriam taps a second blue-tabbed printout bearing an official federal equipment seal.",
        "",
        "MIRIAM CHO",
        "Second, read this public Federal Communications Commission Bluetooth hardware test filing from November twenty twenty-six: F-C-C-I-D-S-L-M-four-zero-nine, submitted openly by SignalLoom Telemetry to certify Meridian's Presence Band radio. Page nineteen of their own public test appendix documents the unencrypted M-R-D-R-E-T cohort-handoff header in plain ASCII! Send that public FCC filing number straight to Maya and Dennis in San Jose. Under California Section thirty-four-twenty-six, Nikhil Rao cannot claim a published federal hardware specification is a stolen trade secret to force Dennis's SSH logs open! "
        + sc("W", "object", "obj_fcc_signalloom_filing", 75, {"spatial_location": "public_fcc_registry_and_roman_phone", "functional_or_digital_state": "fcc_id_slm_409_public_test_appendix_documents_mrd_ret_header_undercutting_alder_trade_secret_claim"}, "Public FCC-ID-SLM-409 filing exposes MRD-RET header as public non-secret spec"),
        "",
        "Roman's phone buzzes sharply across the oak desk with an urgent West 23rd Street email from Claire Bennett.",
        "",
        "MIRIAM CHO",
        "Hold on, Roman, stop reaching for your coat and read Claire Bennett's subject line out loud. Why is Pacific Monthly's General Counsel Arthur Glick summoning you to Conference Room B at two o'clock sharp citing 'Alder Social Systems pre-publication legal challenge and Morningside Heights timestamp'?! Did somebody photograph you handing my business card to a colleague on Broadway Saturday afternoon?! "
        + sc("N", "rule_or_effect", "trg_s3_retention_board_overlap", 50, {"activation_status": "firing", "intensity_level": "alder_legal_challenge_hits_west_23rd_st_citing_morningside_heights_saturday_meeting"}, "Alder weaponizes Roman's Saturday Morningside Heights meeting against Hannah's West 23rd Street ethics wall", trigger_id="trg_s3_retention_board_overlap", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"]),
    ])
    b149 = {
        "turn_metadata": {
            "beat_id": 149,
            "scene_title": "The Ethics Wall at Chambers Street",
            "location_id": "miriam_cho_manhattan_office",
            "in_world_timestamp": "2027-02-23T16:45:00Z",
            "in_world_day_label": "Tuesday, Feb 23, 2027 - 11:45 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h15m from Beat 148 (2027-02-23T14:30Z -> 16:45Z = Tue Feb 23, 11:45 AM EST).",
            "why_cut_here": "Cuts cleanly at a classic 'yes, but worse' turn: Miriam delivers both NY-CF-27-0884 and FCC-ID-SLM-409 right as Claire Bennett summons Roman to Conference Room B over Alder's Morningside Heights timestamp.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman needs real public-record ammunition for Trevor and Dennis; Miriam delivers it strictly inside her ethics wall, only for Alder to ambush Hannah's West 23rd Street ethics desk.",
                    "what_if_they_fail": "Claire Bennett pulls Hannah off Thursday's front-page investigation if Alder convinces Manhattan that Roman broke Rule Two.",
                    "why_now": "Arthur Glick's emergency Conference Room B summons hits at 2:00 PM sharp.",
                },
                "value_charge_flip": "tactical_relief: breakthrough -> ambushed_on_ethics_flank",
                "active_opposition_and_clock": "Alder pre-publication legal challenge at West 23rd Street (2:00 PM today) + Wednesday 5 PM PST / 6 PM EST cutoffs.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Even spotless ethics discipline leaves physical coffee-shop timestamps that sophisticated corporate lawyers can spin into an appearance-of-collusion grenade. SHOULD: Truthful public filings should settle disputes on facts, not surveillance photos.",
            "pressure_and_dilemma": "Walk cleanly into Conference Room B at 2:00 PM to defend Hannah's byline without exposing Priya Subramanian's separate Chambers Street retainer.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Claire Bennett and Arthur Glick summon Roman over an alleged breach of Rule Two at Morningside Heights.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Alder targets Pacific Monthly's pre-publication ethics clearance forty hours ahead of Thursday print.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "NY AG Consumer Frauds inquiry NY-CF-27-0884 officially puts Meridian's Brooklyn club under state review.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Celia Vargas's NY-CF-27-0884 card gives Trevor legal protection against Gallagher's NDA bullying.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Miriam's frosted-glass client wall holds intact while Alder strikes the exact Saturday 1:15 PM Morningside Heights moment.",
                },
                {
                    "trigger_id": "trg_s3_menlo_repo_chilling_effect",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"],
                    "interaction_or_collision": "Public FCC-ID-SLM-409 hardware filing arms Dennis and Maya to dismantle Rao's California Section 3426 trade-secret demand.",
                },
            ],
            "who_knows_what": {
                "npc_miriam_cho": {
                    "knows": ["NY AG Celia Vargas opened NY-CF-27-0884 on Clause 9-B", "Public FCC-ID-SLM-409 documents MRD-RET in plain ASCII", "Alder just targeted Roman's Saturday Morningside Heights coffee stop at Pacific Monthly"],
                    "falsely_believes": ["Alder only has a coffee-shop receipt or lobby still, not Priya's private whistleblower filings"],
                    "hides": ["Priya Subramanian sitting quietly behind the frosted side door completing her confidential SEC/FTC whistleblower intake"],
                    "must_not_know": ["What Claire Bennett and Hannah are preparing to print Thursday"],
                    "nested_tom": ["Miriam knows Roman cannot mention Priya's current counsel at West 23rd Street and trusts him to stick strictly to public facts at 2:00 PM."],
                },
            },
            "cause_and_effect": "Beat 147 Section 3426 search & Beat 148 Trevor's need -> Because Miriam secures both NY-CF-27-0884 and public FCC-ID-SLM-409, Roman gains real shields for Trevor and San Jose, yet Alder simultaneously drops a Morningside Heights ethics grenade on West 23rd Street -> Forces Roman straight into Conference Room B at 2:00 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam_cho",
                    "obvious_cliche_reaction": "Casually introduce Roman to Priya behind the frosted glass so they can hatch a joint master plan.",
                    "original_chosen_reaction": "Keep the frosted-glass ethics screen 100% sealed, arm Roman strictly with public FCC and NY AG records, and immediately spot the mortal threat inside Claire's 2:00 PM summons.",
                    "new_light_reframe": "Demonstrates real legal craftsmanship where institutional boundaries remain binding under fire.",
                    "voice_fingerprint_check": "Sharp, concrete former-AG precision ('unencrypted M-R-D-R-E-T cohort-handoff header in plain ASCII', 'cannot legally bar a consumer from filing').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Claire Bennett's subject line triggers instant Season 2 Beat 96 radar—another corporate opponent attacking Hannah's ethics desk instead of the facts.",
                    "whole_life_pressure": "Two hours until West 23rd Street; needs to text FCC-ID-SLM-409 to San Jose cleanly first.",
                    "sensory_perceptions": {
                        "sight": "Blue FCC filing tab, Celia Vargas's embossed card, and Claire's sharp subject line glowing on glass.",
                        "hearing": "Faint muffled voices staying wholly unintelligible behind Miriam's closed frosted doors.",
                        "touch_and_kinesthetics": "Cool paper card pinched flat between finger and thumb.",
                        "smell": "Legal bond paper and rain-damp coat wool.",
                        "taste": "Faint coffee bitterness.",
                    },
                    "triggered_memories": ["Beat 96 Rafael Solis leaking the 7:20 AM Chambers Street lobby photo to The Media Ledger."],
                    "emotions": {
                        "surface_emotion": "taut_procedural_focus",
                        "hidden_underlying_emotion": "cold_alertness_for_hannah_byline_and_priya_safety",
                    },
                    "needs": ["Walk straight into Conference Room B at 2:00 PM and answer Claire Bennett in plain daylight"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty toward both her solo clients collides with fierce respect for bar ethics.",
                    "whole_life_pressure": "Priya Subramanian's confidential federal regulatory intake waiting right behind the side glass.",
                    "sensory_perceptions": {
                        "sight": "Roman keeping his eyes disciplined on her desk rather than glancing down the hall.",
                        "hearing": "The sharp vibration of Roman's phone across oak.",
                        "touch_and_kinesthetics": "Silver pen clicking shut decisively.",
                        "smell": "Dry paper toner and faint green tea.",
                        "taste": "Clean mint.",
                    },
                    "triggered_memories": ["Beat 138 Roman warning Priya honestly about Camila Duarte's 24-month decree."],
                    "emotions": {
                        "surface_emotion": "sharp_alarmed_precision",
                        "hidden_underlying_emotion": "worry_that_alder_is_closing_in_on_priya_faster_than_expected",
                    },
                    "needs": ["Keep Roman completely clear of Priya's file while preparing him for Arthur Glick's recorded inquiry"],
                    "intentions": "Send Roman to West 23rd Street sticking strictly to public facts and return immediately to finalize Priya's regulatory shield.",
                    "internal_monologue": "If Alder already pulled Saturday's Broadway coffee timestamp, they are two steps from naming Priya in Menlo Park. I need her regulatory filing stamped before sunrise.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s149},
        "player_handoff": {
            "active_dilemma": "Miriam just armed you with NY-CF-27-0884 and public FCC-ID-SLM-409, right as Claire Bennett and Arthur Glick summon you to Conference Room B at 2:00 PM over Alder's Morningside Heights timestamp.",
            "prompt": "Enter Conference Room B at 2:00 PM and face Claire Bennett's fury strictly on the record without breaching Priya's privacy.",
        },
    }
    beats.append((p149, b149))

    # =========================================================================
    # BEAT 150: The Glass Lobby on West Twenty-Third
    # (Tue Feb 23, 2027, 2:00 PM EST / 19:00 UTC - Pacific Monthly Conf Room B)
    # =========================================================================
    p150 = (
        "Two hours and fifteen minutes later at Tuesday, February 23 at 2:00 PM EST (19:00 UTC), I step straight back into Pacific Monthly's glass Conference Room B on West Twenty-Third Street where Claire Bennett sits rigid behind a fresh eighteen-page pre-publication challenge from Sutter and O'Brien LLP, Arthur Glick sits live beside the blinking red recorder, and Hannah sits pale and upright at the far end of mahogany strictly silent under ethics protocol. "
        "Before Claire finishes pushing a glossy printed surveillance still from Saturday's Broadway coffee counter across the wood, I keep my palms flat on the table and answer on the tape with zero evasion and zero breach of Miriam's separate wall: "
        "\"Turn the recorder up, Arthur, because I am not hiding behind a technicality. "
        "Yes, that is me at a public Broadway coffee counter in Morningside Heights at one-fifteen p.m. Saturday, two hours after I signed Rule Two in this exact room. "
        "Dennis Chen asked me Friday afternoon to hand an old Sunnyvale colleague an independent attorney's business card so Silicon Valley wouldn't wreck her life the way Bradford Keene tried to wreck Dennis and Maya in January. "
        "I told her in my opening sentence not to tell me one word about Alder's internal code or any reporter, I touched zero confidential files, and the only link I took away was a public October Delaware filing anyone can pull in six seconds. "
        "Now tell me plainly, Claire, whether you are letting David Lindholm run Rafael Solis's Media Ledger playbook forty hours before Thursday print.\""
    )
    s150 = "\n".join([
        "INT. PACIFIC MONTHLY CONFERENCE ROOM B, MANHATTAN - AFTERNOON",
        "",
        "Winter clouds gray the glass walls. CLAIRE BENNETT slaps a glossy Morningside Heights photo onto mahogany beside ARTHUR GLICK and silent HANNAH.",
        "",
        "ROMAN",
        "Turn the recorder up, Arthur, because I am not hiding behind a technicality. Yes, that is me at a public Broadway coffee counter in Morningside Heights at one-fifteen p.m. Saturday, two hours after I signed Rule Two in this exact room. Dennis Chen asked me Friday afternoon to hand an old Sunnyvale colleague an independent attorney's business card so Silicon Valley wouldn't wreck her life the way Bradford Keene tried to wreck Dennis and Maya in January. I told her in my opening sentence not to tell me one word about Alder's internal code or any reporter, I touched zero confidential files, and the only link I took away was a public October Delaware filing anyone can pull in six seconds. Now tell me plainly, Claire, whether you are letting David Lindholm run Rafael Solis's Media Ledger playbook forty hours before Thursday print. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "manhattan_pacific_monthly_office", "emotional": "taut_procedural_focus -> stark_daylight_candor"}, "Roman puts the unvarnished Saturday Broadway coffee-counter facts straight onto Arthur Glick's recorded line"),
        "",
        "CLAIRE BENNETT",
        "Do not lecture me about Rafael Solis, Mr. Halek! You sat in that exact leather chair Saturday at ten-thirty signing Rule Two swearing zero contact with anyone touching Alder Social Systems, and two hours later you walked up to Columbia University to meet an active Alder recommendation-systems engineer in broad daylight without logging a single word to Arthur Glick! "
        + sc("M", "person_or_agent", "npc_claire", 50, {"emotional": "razor_institutional_testing -> cold_furious_disappointment", "knowledge_gained": "alder_prepublication_challenge_photographed_roman_meeting_priya_at_115pm_saturday"}, "Claire erupts over Roman's unlogged Saturday Broadway coffee stop two hours after signing Rule Two"),
        "",
        "Claire slides Sutter & O'Brien's eighteen-page legal packet an inch toward Hannah without raising her voice.",
        "",
        "CLAIRE BENNETT",
        "Even if you behaved like a choirboy beside that muffin counter, Nikhil Rao just emailed this timestamp straight to our board chair threatening a defamation and tortious-interference war on national television Thursday morning! Do you have any idea what optics like that do to Hannah's credibility one month after Ruth Alvarez barely cleared her on Biscayne?!",
        "",
        "HANNAH",
        "Claire, look at my Saturday location logs and my own notes! I had zero idea Roman went to Morningside Heights, I never met anyone through him, and every line of my Alder draft is anchored in independent pre-Friday tips and public Delaware governance filings! Do not hand David Lindholm a kill switch over a five-minute coffee receipt I knew nothing about! "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "steady_clear_headed_resolve -> stung_fierce_defensiveness", "knowledge_gained": "learned_roman_met_an_alder_engineer_at_morningside_heights_saturday_at_115pm"}, "Hannah learns live of Roman's Saturday Morningside Heights stop and fights to defend her independent reporting"),
        "",
        "ARTHUR GLICK",
        "Enough, both of you. Legally, Mr. Halek's statement helps because he touched zero confidential material and neither he nor Hannah shared a syllable. Institutionally, Ms. Bennett is right: we cannot go to press Thursday with an unvetted Broadway photo hanging over our masthead. Independent Ombudsman Ruth Alvarez just opened an expedited twenty-four-hour review convening tomorrow morning at eleven-twenty sharp. Mr. Halek, submit your five-minute café receipt to Ruth before five today and stay off West Twenty-Third Street until she rules. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 50, {"activation_status": "firing", "intensity_level": "ombudsman_ruth_alvarez_opens_expedited_24h_review_on_morningside_heights_photo"}, "Ombudsman Ruth Alvarez opens an expedited 24-hour ethics review ahead of Thursday print", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
    ])
    b150 = {
        "turn_metadata": {
            "beat_id": 150,
            "scene_title": "The Glass Lobby on West Twenty-Third",
            "location_id": "manhattan_pacific_monthly_office",
            "in_world_timestamp": "2027-02-23T19:00:00Z",
            "in_world_day_label": "Tuesday, Feb 23, 2027 - 2:00 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h15m from Beat 149 (2027-02-23T16:45Z -> 19:00Z = Tue Feb 23, 2:00 PM EST).",
            "why_cut_here": "Cuts cleanly as Arthur Glick announces Ombudsman Ruth Alvarez's emergency 24-hour review (Wednesday 11:20 AM), leaving Hannah visibly stung that Roman never logged Saturday's stop.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire demands to know whether Roman sabotaged Hannah's solo byline two hours after signing Rule Two; Hannah fights to protect six years of editorial independence.",
                    "what_if_they_fail": "Ombudsman Ruth Alvarez pulls Hannah off Thursday's joint front-page cover entirely.",
                    "why_now": "Alder's 18-page legal challenge just hit Pacific Monthly's board chair 40 hours before print lock.",
                },
                "value_charge_flip": "firewall_credibility: spotless -> under_expedited_ombudsman_audit",
                "active_opposition_and_clock": "Sutter & O'Brien's 18-page pre-publication challenge + Ombudsman Ruth Alvarez's Wednesday 11:20 AM ruling.",
                "someone_behaves_badly": "Claire Bennett loses her cool reserve, slapping the Morningside Heights photo onto mahogany and chewing Roman out relentlessly in front of Hannah.",
            },
            "core_problem": "IS: Roman honored the spirit of Rule Two (zero confidential files, zero naming Priya to Hannah) yet failed to anticipate how an unlogged five-minute favor looks on corporate surveillance film. SHOULD: Integrity should survive optics without fracturing trust.",
            "pressure_and_dilemma": "Roman cannot tell Hannah Priya's name or counsel even while seeing Hannah blindsided by the Broadway photo across mahogany.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Peak firewall strain: Hannah learns about Morningside Heights from Claire's photo rather than Roman, testing brutal honesty vs. legal confidentiality.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Alder's 18-page legal challenge aims squarely at delaying or breaking Thursday's front-page cover.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Meridian half of the joint investigation hangs directly on Ruth Alvarez's Wednesday review.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Holding while Roman returns to Brooklyn after Conference Room B.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Roman protects Priya's identity and Miriam's separate screen even under fierce interrogation by Claire Bennett.",
                },
                {
                    "trigger_id": "trg_s3_menlo_repo_chilling_effect",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"],
                    "interaction_or_collision": "Proves Nikhil Rao's Menlo Park team is aggressively cross-linking New York surveillance with California discovery.",
                },
            ],
            "who_knows_what": {
                "npc_claire": {
                    "knows": ["Roman admits meeting an Alder engineer at Morningside Heights at 1:15 PM Saturday strictly to pass a lawyer's card", "Alder sent an 18-page challenge to the board chair", "Ruth Alvarez convenes tomorrow at 11:20 AM"],
                    "falsely_believes": ["Roman carelessly risked Hannah's solo byline out of lingering fixer instincts"],
                    "hides": ["Genuine alarm that board pressure could force a byline split or delay on Thursday's flagship cover"],
                    "must_not_know": ["Priya Subramanian's name or Miriam Cho's separate Chambers Street retainer"],
                    "nested_tom": ["Claire respects that Roman owned the photo instantly on tape without spinning, yet still blames him for handing Rao free optics."],
                },
                "npc_hannah": {
                    "knows": ["Roman went to Morningside Heights Saturday at 1:15 PM right after Conference Room B", "He took zero confidential files and respected Rule Two's letter", "Ruth Alvarez reviews her file again tomorrow at 11:20 AM"],
                    "falsely_believes": ["Roman deliberately kept Saturday's coffee stop hidden purely to avoid another fight before Saturday dinner"],
                    "hides": ["Sharp hurt and exhaustion at facing a second ombudsman audit in five weeks"],
                    "must_not_know": ["Priya Subramanian's identity or that Priya is Miriam Cho's client"],
                    "nested_tom": ["Hannah knows Roman couldn't name Dennis's colleague across the firewall, yet the sight of that glossy still sitting beside Claire's pen still stings badly."],
                },
            },
            "cause_and_effect": "Beat 149 Claire's emergency summons -> Because Roman answers cleanly on Arthur Glick's tape while shielding Priya's identity, Arthur avoids immediate recusal yet triggers Ombudsman Ruth Alvarez's Wednesday 11:20 AM audit -> Sets up both Tuesday evening's friction and Wednesday's painful institutional split.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Accept Roman's noble explanation immediately and smile warmly at his loyalty to Dennis.",
                    "original_chosen_reaction": "Rip cleanly into the real institutional nightmare of an unlogged Broadway photo hitting her board chair forty hours before Thursday print.",
                    "new_light_reframe": "Reinforces that even righteous actions carry real institutional collateral damage.",
                    "voice_fingerprint_check": "Crisp, formidable Manhattan editor cadence ('behaved like a choirboy beside that muffin counter', 'threatening a defamation and tortious-interference war on national television').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Hannah blindsided by a surveillance photo across mahogany hits harder than Halvorsen's sneer ever could.",
                    "whole_life_pressure": "Must email his five-minute Broadway coffee receipt to Ruth Alvarez by 5:00 PM; still has to drop off Trevor's wristband receipt and call San Jose.",
                    "sensory_perceptions": {
                        "sight": "Glossy photo edge gleaming against dark wood and Hannah's rigid posture at the far chair.",
                        "hearing": "The quiet hum of Conference Room B vents under Claire's clipped tone.",
                        "touch_and_kinesthetics": "Cool polished mahogany under open hands.",
                        "smell": "Fresh printer ink and winter rain on wool.",
                        "taste": "Dry mouth from walking fast across Midtown.",
                    },
                    "triggered_memories": ["Beat 101 watching Ruth Alvarez question Hannah over Rafael Solis's 7:20 AM Chambers Street photo."],
                    "emotions": {
                        "surface_emotion": "stark_daylight_candor",
                        "hidden_underlying_emotion": "sharp_remorse_seeing_hannah_dragged_into_a_second_ombudsman_review",
                    },
                    "needs": ["Submit the Broadway receipt cleanly to Ruth Alvarez and check Meridian's Williamsburg floor before dusk"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Going through a second ombudsman audit in five weeks wakes every ounce of her fierce professional pride.",
                    "whole_life_pressure": "40 hours left to lock a front-page joint cover while preparing notebooks for Ruth Alvarez tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Roman's steady ringless left hand across twelve feet of mahogany.",
                        "hearing": "Claire's sharp indignation echoing in glass.",
                        "touch_and_kinesthetics": "Uncapped felt-tip pen resting flat over her closed notebook.",
                        "smell": "Cold Midtown rain and black coffee.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 139 fighting Roman in the Greenpoint bistro over walking a tightrope every single month."],
                    "emotions": {
                        "surface_emotion": "stung_fierce_defensiveness",
                        "hidden_underlying_emotion": "exhausted_fear_that_claire_will_split_or_pull_her_byline_tomorrow",
                    },
                    "needs": ["Survive Ruth Alvarez's 11:20 AM audit tomorrow and finish verifying Thursday's cover"],
                    "intentions": "Assemble every pre-Friday timestamp for Ruth Alvarez tonight and decide whether she can even look at Roman off-docket before tomorrow.",
                    "internal_monologue": "I know why he couldn't tell me Friday night, and I still hate sitting in this glass box looking like I can't police my own perimeter. One more day of this tightrope and I am going to scream.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s150},
        "player_handoff": {
            "active_dilemma": "Alder's Broadway surveillance photo just triggered an emergency 24-hour Ombudsman Ruth Alvarez review (Wednesday 11:20 AM), shaking Claire Bennett and leaving Hannah fiercely on edge.",
            "prompt": "Submit your Broadway receipt to Ruth Alvarez, then head back to Williamsburg to drop off Trevor's wristband receipt and read the crack inside Meridian's flagship.",
        },
    }
    beats.append((p150, b150))

    # =========================================================================
    # BEAT 151: The Syndicate Split
    # (Tue Feb 23, 2027, 4:30 PM EST / 21:30 UTC - Meridian Williamsburg Flagship)
    # =========================================================================
    p151 = (
        "Two hours and thirty minutes later at Tuesday, February 23 at 4:30 PM EST (21:30 UTC), after emailing my five-minute Broadway coffee receipt cleanly to Ombudsman Ruth Alvarez, I step openly into the public reception lobby of Meridian Brotherhood Collective's North Sixth Street flagship in Williamsburg to drop off Trevor O'Malley's unclipped Presence Band and signed property-return receipt at the front desk. "
        "Before the receptionist can stamp the slip, the glass door of Jonah Beckwith's corner office flies open mid-argument: Greg Halvorsen stalks out holding a red-tabbed Series A financing binder beside Brent Gallagher while Dr. Jonah Beckwith stands pale in the doorway. "
        "Halvorsen spots me by the travertine bar and doesn't bother lowering his voice; I set Trevor's matte-black wristband gently onto the marble counter, meet Jonah Beckwith's strained gaze directly instead of Halvorsen's, and put a scalpel straight into the fissure sitting in front of me: "
        "\"Relax, Greg, I am not recruiting inside your lobby; I am dropping off Trevor O'Malley's wrist sensor so Brent can't bill him three hundred dollars for missing hardware on top of a four-thousand-two-hundred-dollar ransom. "
        "Funny timing walking in on a Series A governance meeting, though. "
        "Tell me straight, Jonah: when you gave up twelve years of honest clinical practice in Chicago to take Greg Halvorsen's seed money and Alder's hundred-twenty-grand advisory seat, did you actually think he would let you spend fourteen days fixing Clause Nine-B, or is Brent Gallagher already measuring your corner desk?\""
    )
    s151 = "\n".join([
        "INT. MERIDIAN BROTHERHOOD FLAGSHIP, WILLIAMSBURG - LATE AFTERNOON",
        "",
        "Eucalyptus mist drifts across quiet marble. GREG HALVORSEN grips a red-tabbed Series A binder beside BRENT GALLAGHER as DR. JONAH BECKWITH steps stiffly from his glass office.",
        "",
        "ROMAN",
        "Relax, Greg, I am not recruiting inside your lobby; I am dropping off Trevor O'Malley's wrist sensor so Brent can't bill him three hundred dollars for missing hardware on top of a four-thousand-two-hundred-dollar ransom. Funny timing walking in on a Series A governance meeting, though. Tell me straight, Jonah: when you gave up twelve years of honest clinical practice in Chicago to take Greg Halvorsen's seed money and Alder's hundred-twenty-grand advisory seat, did you actually think he would let you spend fourteen days fixing Clause Nine-B, or is Brent Gallagher already measuring your corner desk? "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "meridian_williamsburg_flagship", "emotional": "stark_daylight_candor -> sharp_surgical_read"}, "Roman returns Trevor's Presence Band and probes the live crack between Jonah Beckwith and Greg Halvorsen"),
        "",
        "GREG HALVORSEN",
        "Get out of my lobby before I call Brooklyn North for trespass, Halek! And since you love reading corporate paper so much, hear the scoreboard straight: our Scottsdale member already asked Brent for the Wednesday six p.m. release link, and if Jonah doesn't close out your little Brooklyn actuary by tomorrow evening, my Series A preferred-equity covenants freeze four point two million in tranche-two capital and put an operator in this chair who knows how to protect shareholder value! "
        + sc("M", "person_or_agent", "npc_greg_halvorsen", 50, {"location": "meridian_williamsburg_flagship", "emotional": "sharp_aggressive_resolve -> furious_boardroom_ultimatum"}, "Halvorsen exposes his $4.2M Series A covenant ultimatum in front of Jonah and Brent Gallagher"),
        "",
        "BRENT GALLAGHER",
        "Take your stamped hardware receipt and walk, Roman. We waived the buyout fees cleanly, both guys get a fresh start without collections, and Doctor Beckwith understands that scalable sanctuaries run on enforceable contracts, not folding-chair nostalgia. "
        + sc("M", "person_or_agent", "npc_brent_gallagher", 25, {"location": "meridian_williamsburg_flagship", "emotional": "tight_protective_irritation -> smooth_opportunistic_poise"}, "Gallagher positions himself smoothly as Halvorsen's preferred operator"),
        "",
        "Jonah Beckwith steps past Gallagher's shoulder, picking Trevor's matte-black band off the marble with cold, unmistakable self-disgust barely masked by clinical control.",
        "",
        "JONAH BECKWITH",
        "Enough, Greg, stop waving covenant tabs inside a client lobby! Hear me clearly, Roman: I asked for fourteen days yesterday because Brent's Scottsdale collections tone crossed a clinical line I will not defend. Yet if your magazine prints a hit piece Thursday painting twelve honest facilitators as data-brokering con artists, Greg's board strips my clinical charter by midnight and hands twelve cities over to men who don't care whether anyone heals! "
        + sc("M", "person_or_agent", "npc_jonah_beckwith", 50, {"location": "meridian_williamsburg_flagship", "emotional": "icy_pragmatic_conviction -> cornered_splintering_dread", "knowledge_gained": "halvorsen_invoked_4_2m_series_a_clawback_covenant_threatening_ceo_removal_by_wednesday_night"}, "Jonah Beckwith reveals Halvorsen's covenant coup threat and his desperate fear of losing Meridian to Gallagher"),
        "",
        "JONAH BECKWITH",
        "Take your stamped slip and leave, Roman. You think you are breaking a machine, when all you are doing is handing my seat straight to Brent Gallagher by Wednesday night. "
        + sc("N", "rule_or_effect", "trg_s3_investor_revolt_buyout_trap", 75, {"name": "The Halvorsen Syndication Split", "activation_status": "active", "condition": "Exposed by the 14-day Williamsburg freeze and Pacific Monthly's Thursday deadline, Greg Halvorsen invokes Meridian's Series A preferred-equity covenants to force Dr. Jonah Beckwith to silence Kyle and Trevor via Wednesday 6:00 PM NDA buyout waivers or lose $4.2M in tranche-two capital and be replaced as CEO by Brent Gallagher.", "exceptions": ["A unilateral fee waiver WITHOUT a non-disparagement gag satisfies NY AG Consumer Frauds while leaving members legally free to speak", "If Kyle or Trevor independently signs an NDA to protect a truck loan or clearance, Roman cannot coerce or shame their adult agency"], "hard_invariants": ["Roman refuses to broker, pocket, or sign any NDA or hush release regardless of his $2,688 checking balance", "Kyle and Trevor retain 100% sovereign adult choice over their own credit and careers"], "cooldown_or_timer_hours": 36.0, "intensity_driver": "halvorsen_4_2m_series_a_covenant_coup_clock_ticking_toward_wednesday_night"}, "Plants trg_s3_investor_revolt_buyout_trap locking Jonah Beckwith between Halvorsen's $4.2M Series A coup and Gallagher's NDA blitz", trigger_id="trg_s3_investor_revolt_buyout_trap", targets=["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"]),
    ])
    b151 = {
        "turn_metadata": {
            "beat_id": 151,
            "scene_title": "The Syndicate Split",
            "location_id": "meridian_williamsburg_flagship",
            "in_world_timestamp": "2027-02-23T21:30:00Z",
            "in_world_day_label": "Tuesday, Feb 23, 2027 - 4:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 30 minutes",
            "calendar_check": "Advances monotonically +2h30m from Beat 150 (2027-02-23T19:00Z -> 21:30Z = Tue Feb 23, 4:30 PM EST).",
            "why_cut_here": "Cuts cleanly as Jonah reveals the bitter irony of his gilded cage: Halvorsen's $4.2M Series A covenant will hand Meridian straight to Brent Gallagher by Wednesday night unless Jonah silences the witnesses.",
            "dramaturgy_pulse": {
                "beat_function": "role_reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Halvorsen demands absolute witness silence by Wednesday evening; Jonah wants Roman to recognize that destroying him hands twelve cities to Brent Gallagher.",
                    "what_if_they_fail": "Halvorsen executes his preferred-equity coup, installing Brent Gallagher over all twelve Meridian cities.",
                    "why_now": "36 hours until Halvorsen's Series A tranche vote collides with Thursday morning's front page.",
                },
                "value_charge_flip": "antagonist_unity: monolithic_franchise -> fracturing_boardroom_civil_war",
                "active_opposition_and_clock": "Halvorsen's $4.2M Series A preferred-equity covenant clock (36.0h) + Gallagher's Wednesday 6:00 PM NDA cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: When a therapist sells his name to venture capital to scale belonging, the investors own the exits and fire the conscience the second headlines bite. SHOULD: Genuine healing cannot survive preferred-equity liquidation clocks.",
            "pressure_and_dilemma": "Plant `trg_s3_investor_revolt_buyout_trap`: Jonah genuinely fears Gallagher taking over, yet refuses to surrender his own power by breaking with Halvorsen cleanly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman submitted his Broadway receipt to Ruth Alvarez cleanly before visiting Williamsburg's public lobby.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Thursday's joint Pacific Monthly front page is the exact trigger driving Halvorsen's Series A panic.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Collides live with newly planted trg_s3_investor_revolt_buyout_trap as Halvorsen threatens to hand Meridian's 12 cities to Gallagher.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Halvorsen boasts Kyle already asked for the Wednesday 6 PM waiver link while Trevor's wristband sits returned on marble.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Jonah's dual allegiance to Alder and Halvorsen leaves him boxed in on every side.",
                },
                {
                    "trigger_id": "trg_s3_menlo_repo_chilling_effect",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"],
                    "interaction_or_collision": "FCC-ID-SLM-409 is ready for Roman's next call to San Jose.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Newly planted 36-hour trigger fracturing Meridian's leadership ahead of Wednesday night.",
                },
            ],
            "who_knows_what": {
                "npc_jonah_beckwith": {
                    "knows": ["Halvorsen invoked $4.2M Series A covenants threatening to install Brent Gallagher by Wednesday night", "Trevor returned his Presence Band cleanly", "Kyle asked Brent for the release link"],
                    "falsely_believes": ["He can still save Meridian's clinical mission if he persuades Roman or survives Thursday's article"],
                    "hides": ["Deep buried dread over the undisclosed $6M Alder Growth Ventures convertible note sitting inside Halvorsen's financing binder"],
                    "must_not_know": ["That NY AG Consumer Frauds already opened inquiry NY-CF-27-0884 this morning"],
                    "nested_tom": ["Jonah realizes Roman saw straight through his calm Chicago demeanor to the leash around his neck."],
                },
                "npc_greg_halvorsen": {
                    "knows": ["Kyle already clicked for Brent's Scottsdale waiver link", "His preferred-equity covenants give him legal votes to oust Jonah"],
                    "falsely_believes": ["Roman has zero regulatory backing in New York and Trevor will fold once HR leans on him"],
                    "hides": ["His active coordination with Alder Growth Ventures LLC to roll Meridian directly under Alder's corporate umbrella"],
                    "must_not_know": ["About Celia Vargas's NY-CF-27-0884 inquiry or public FCC-ID-SLM-409"],
                    "nested_tom": ["Halvorsen thinks waving $4.2M covenants proves Roman is outgunned rather than handing Roman a map of Meridian's weakest seam."],
                },
            },
            "cause_and_effect": "Beat 148 Trevor's return & Beat 149 Miriam's prep -> Because Roman walks openly into Williamsburg's lobby to return Trevor's wristband, he catches Halvorsen's $4.2M Series A coup threat live, planting trg_s3_investor_revolt_buyout_trap -> Arms Roman with the exact map of Jonah's breaking point ahead of Wednesday night.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_jonah_beckwith",
                    "obvious_cliche_reaction": "Confess his sins on the spot and offer to testify against Halvorsen.",
                    "original_chosen_reaction": "Defend his own compromised throne fiercely, arguing that if Roman breaks him, twelve cities fall straight into Brent Gallagher's far dirtier hands.",
                    "new_light_reframe": "Classic prestige-TV institutional tragedy: the self-justifying reformer trapped by the dirty capital he invited in.",
                    "voice_fingerprint_check": "Strained clinical-founder pride ('crossed a clinical line I will not defend', 'strips my clinical charter by midnight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Jonah Beckwith rationalize staying inside Halvorsen's leash hits close to home; it is the exact polished version of the Mirage penthouse Roman walked away from in Season 1.",
                    "whole_life_pressure": "Needs to get FCC-ID-SLM-409 straight to Maya and Dennis in San Jose before Pacific business hours close.",
                    "sensory_perceptions": {
                        "sight": "Red covenant tabs peeking from Halvorsen's binder and Trevor's black band on pale marble.",
                        "hearing": "Ambient lobby cello clashing absurdly with Halvorsen's raised voice.",
                        "touch_and_kinesthetics": "Crisp stamped return receipt folded dry in his coat pocket.",
                        "smell": "Eucalyptus steam and cold wet wool.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Beat 60 telling Marcus that a $45,000 resort ballroom is just the Mirage penthouse with better upholstery."],
                    "emotions": {
                        "surface_emotion": "sharp_surgical_read",
                        "hidden_underlying_emotion": "quiet_recognition_that_jonah_beckwith_is_cracking_under_halvorsen",
                    },
                    "needs": ["Get back to Greenpoint and run public FCC-ID-SLM-409 live with Maya and Dennis"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_jonah_beckwith",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Roman invoke his twelve years in Chicago strips away every polished investor talking point.",
                    "whole_life_pressure": "Emergency Series A partner call looming tomorrow night.",
                    "sensory_perceptions": {
                        "sight": "Brent Gallagher's eager posture half a step behind Halvorsen.",
                        "hearing": "Roman's unhurried voice naming his exact fear aloud.",
                        "touch_and_kinesthetics": "Cool matte rubber of Trevor's unclipped wristband in his palm.",
                        "smell": "Eucalyptus oil and stale coffee.",
                        "taste": "Dry herbal tea.",
                    },
                    "triggered_memories": ["Signing Halvorsen's Series A covenant addendum in Scottsdale telling himself he would clean up the terms after Series B."],
                    "emotions": {
                        "surface_emotion": "cornered_splintering_dread",
                        "hidden_underlying_emotion": "quiet_shame_that_roman_is_right_about_halvorsen_owning_him",
                    },
                    "needs": ["Keep Halvorsen from pulling the trigger tomorrow night without losing his last shred of self-respect"],
                    "intentions": "Push Roman out of the lobby and try to talk Halvorsen down before midnight.",
                    "internal_monologue": "Brent is already smiling behind Greg's shoulder. If I let them force those NDAs, I become everything I swore I left Chicago to fix; if I don't, Greg fires me tomorrow.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s151},
        "player_handoff": {
            "active_dilemma": "Halvorsen just exposed his $4.2M Series A covenant ultimatum threatening to replace Jonah Beckwith with Brent Gallagher by Wednesday night, and boasted that Kyle already clicked for the Scottsdale NDA link.",
            "prompt": "Call Maya and Dennis in San Jose immediately with public FCC-ID-SLM-409 to break Nikhil Rao's California squeeze before Wednesday.",
        },
    }
    beats.append((p151, b151))

    # =========================================================================
    # BEAT 152: The FCC Packet and the Cost of Pride
    # (Tue Feb 23, 2027, 6:50 PM EST / 3:50 PM PST - Greenpoint Hotel Room)
    # =========================================================================
    p152 = (
        "Two hours and twenty minutes later at Tuesday, February 23 at 6:50 PM EST (3:50 PM PST in San Jose), back inside my quiet Greenpoint room, I open a crisp video link with Maya and Dennis right after texting them Miriam Cho's public federal hardware citation, FCC-ID-SLM-409. "
        "Zero defensiveness about Maya's sharp outburst yesterday evening; I wait quietly while Maya pulls the November twenty twenty-six Federal Communications Commission RF test PDF onto her Sunnyvale monitor and scans page nineteen in real time before speaking plainly: "
        "\"You had every right to swing straight at me yesterday afternoon, Maya, because losing fifteen grand in January and watching a twelve-thousand-dollar April retainer wobble in February is real rent on your table, not philosophy. "
        "That FCC citation Miriam pulled is one hundred percent public federal record, zero whistleblower files touched. "
        "Read page nineteen of SignalLoom Telemetry's own Bluetooth certification appendix out loud, and tell me straight whether that gives you and Dennis both a clean California Section thirty-four-twenty-six hammer against Nikhil Rao and a technical clearance memo you can email straight to your April Sunnyvale clients tonight.\""
    )
    s152 = "\n".join([
        "INT. GREENPOINT HOTEL ROOM, BROOKLYN - NIGHT",
        "",
        "Evening rain taps dark glass. On screen, MAYA scrolls a blue-sealed FCC RF test report beside DENNIS, her tense posture easing into crisp engineering amazement.",
        "",
        "ROMAN",
        "You had every right to swing straight at me yesterday afternoon, Maya, because losing fifteen grand in January and watching a twelve-thousand-dollar April retainer wobble in February is real rent on your table, not philosophy. That FCC citation Miriam pulled is one hundred percent public federal record, zero whistleblower files touched. Read page nineteen of SignalLoom Telemetry's own Bluetooth certification appendix out loud, and tell me straight whether that gives you and Dennis both a clean California Section thirty-four-twenty-six hammer against Nikhil Rao and a technical clearance memo you can email straight to your April Sunnyvale clients tonight. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "greenpoint_hotel_room", "emotional": "sharp_surgical_read -> grounded_peer_warmth"}, "Roman delivers public FCC-ID-SLM-409 to San Jose while owning Maya's financial strain plainly"),
        "",
        "MAYA (ON SCREEN)",
        "Oh, you have got to be kidding me! Look at table four-B on page nineteen, Dennis! SignalLoom's own RF compliance engineer uploaded an unredacted Bluetooth advertisement-frame capture to the federal FCC portal last November, and the exact ASCII cohort-handoff tag 'M-R-D-R-E-T' is sitting right there in public government PDF text! Nikhil Rao's whole Menlo Park trade-secret claim just fell through the floorboards! "
        + sc("M", "person_or_agent", "npc_maya", 50, {"emotional": "sharp_unfiltered_anger -> fierce_relieved_clarity", "knowledge_gained": "verified_public_fcc_id_slm_409_page_19_exposes_mrd_ret_header_clearing_dennis_2025_repo"}, "Maya verifies FCC-ID-SLM-409 page 19, arming both her April client clearance and Dennis's California defense"),
        "",
        "Maya leans back a fraction, meeting Roman's eyes directly across three thousand miles with unsentimental honesty.",
        "",
        "MAYA (ON SCREEN)",
        "And listen, Roman: I meant every word yesterday about my Sunnyvale lease, and I was still unfair acting like you dragged Menlo Park to our door on purpose when Dennis and I chose to stand straight in January. Thank you for not flinching or turning polite when I snapped. With this public FCC appendix plus a clean SHA-256 hash showing Dennis's twenty twenty-five repo holds zero Alder source files, I can email both April Sunnyvale prospects tonight with federal proof before Rao even wakes up tomorrow.",
        "",
        "DENNIS (ON SCREEN)",
        "Remember our first night in Las Vegas, Roman, when Hannah said I walked up to her barstool holding my breath like I was defusing luggage? And remember December on that redwood patio when Maya teased me about dropping nineteen-seventy-eight Pioneer tweeters on her boot? Four months ago one scary Menlo Park letter would have had me handing over every password I owned before dinner. Tonight I am attaching page nineteen of F-C-C-I-D-S-L-M-four-zero-nine straight to Miriam's California response and telling Sutter and O'Brien to keep their hands off our SSH logs! "
        + sc("M", "person_or_agent", "npc_dennis", 50, {"emotional": "urgent_protective_candor -> steady_unshakeable_peer_resolve"}, "Dennis recalls Beat 1 and Beat 61, refusing to surrender SSH logs and standing as Roman's full peer"),
        "",
        "Roman's phone lights softly beside his laptop with a single Arthur Glick-copied calendar ping from HANNAH (TEXT): 'Logged off-docket late visit with Arthur for 9:30 PM at Greenpoint. Phones off at the door. Zero notebooks, zero West 23rd St. Just two tired adults before tomorrow.'",
        "",
        "MAYA (ON SCREEN)",
        "We'll be live on Miriam's California meet-and-confer bridge at one-forty Pacific tomorrow, Roman. Close your laptop, turn your phone dark, and go take care of the one person in Brooklyn who isn't trying to bill you by the hour. "
        + sc("N", "rule_or_effect", "trg_s3_menlo_repo_chilling_effect", 25, {"activation_status": "firing", "intensity_level": "fcc_id_slm_409_public_proof_ready_for_wednesday_california_meet_and_confer"}, "Public FCC-ID-SLM-409 proof arms Dennis and Maya ahead of Wednesday's California meet-and-confer", trigger_id="trg_s3_menlo_repo_chilling_effect", targets=["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"]),
    ])
    b152 = {
        "turn_metadata": {
            "beat_id": 152,
            "scene_title": "The FCC Packet and the Cost of Pride",
            "location_id": "greenpoint_hotel_room",
            "in_world_timestamp": "2027-02-23T23:50:00Z",
            "in_world_day_label": "Tuesday, Feb 23, 2027 - 6:50 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 20 minutes",
            "calendar_check": "Advances monotonically +2h20m from Beat 151 (2027-02-23T21:30Z -> 23:50Z = Tue Feb 23, 6:50 PM EST / 3:50 PM PST).",
            "why_cut_here": "Cuts cleanly after Maya repairs yesterday's rupture with real FCC ammunition and Hannah's Arthur-logged 9:30 PM text arrives before Wednesday's five-way collision.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to arm Maya's lab cleanly and absorb her honest anger without ego; Dennis and Maya want concrete technical proof to defeat Nikhil Rao without surrendering Priya's SSH trail.",
                    "what_if_they_fail": "Maya loses her April Sunnyvale contracts permanently before Wednesday afternoon.",
                    "why_now": "Twenty-two hours before Nikhil Rao's California meet-and-confer cutoff.",
                },
                "value_charge_flip": "san_jose_rupture: fractured_resentment -> fierce_repaired_peer_solidarity",
                "active_opposition_and_clock": "Wednesday 1:40 PM PST / 5:00 PM PST Menlo Park cutoff + Ombudsman Ruth Alvarez's Wednesday 11:20 AM hearing.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Real alliances crack under financial fear and mend only through concrete action and unsparing candor. SHOULD: Friendship means absorbing hard truth and delivering verified daylight proof.",
            "pressure_and_dilemma": "Even with FCC-ID-SLM-409 clearing Dennis's repo, nobody knows yet how hard Nikhil Rao will pivot once his repo pretext collapses tomorrow.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah pre-logs an off-docket 9:30 PM personal visit cleanly with Arthur Glick (phones off, zero case talk) ahead of tomorrow's Ombudsman ruling.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Zero editorial spillover crosses the San Jose technical verification call.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "SignalLoom's public FCC filing simultaneously strips Meridian's 'proprietary wellness telemetry' mystique.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Kyle and Trevor's Wednesday 6:00 PM NDA cutoffs tick through the night.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Miriam's Priya wall remains unbroken while FCC-ID-SLM-409 shields Dennis's SSH logs.",
                },
                {
                    "trigger_id": "trg_s3_menlo_repo_chilling_effect",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"],
                    "interaction_or_collision": "Public FCC-ID-SLM-409 page 19 neutralizes Rao's trade-secret pretext and gives Maya federal proof for her April Sunnyvale clients.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Ticks silently toward Wednesday night's boardroom deadline.",
                },
            ],
            "who_knows_what": {
                "npc_maya": {
                    "knows": ["SignalLoom's public FCC-ID-SLM-409 page 19 lists MRD-RET in plain ASCII", "Dennis's 2025 repo holds zero Alder source code", "She can send federal clearance proof to both April Sunnyvale clients tonight"],
                    "falsely_believes": ["Defeating Rao's repo claim will put Menlo Park on the back foot tomorrow"],
                    "hides": ["Warm quiet relief that her harsh outburst yesterday didn't sour her respect for Roman"],
                    "must_not_know": ["That Rao's team is already pivoting directly toward naming Priya Subramanian personally in federal court"],
                    "nested_tom": ["Maya sees how drained Roman is carrying three fronts at once and nudges him cleanly toward Hannah's logged visit."],
                },
                "npc_dennis": {
                    "knows": ["FCC-ID-SLM-409 protects both Maya's April contracts and his SSH authentication logs", "He has come full circle from Beat 1's Vegas barstool and Beat 61's Pioneer tweeters"],
                    "falsely_believes": ["Keeping his SSH logs sealed tomorrow afternoon keeps Priya completely shielded from Menlo Park"],
                    "hides": ["Quiet pride standing shoulder to shoulder with Maya and Roman without flinching"],
                    "must_not_know": ["About Alder's Morningside Heights surveillance still hitting West 23rd Street"],
                    "nested_tom": ["Dennis knows Roman genuinely meant every word about twelve honest chairs and refuses to blink before tomorrow's California call."],
                },
            },
            "cause_and_effect": "Beat 146 Maya's anger & Beat 149 FCC-ID-SLM-409 -> Because Maya verifies MRD-RET in public federal records, San Jose repairs trust and arms tomorrow's California defense while Hannah pre-logs an Arthur-cleared 9:30 PM Greenpoint visit -> Opens Beat 153's earned quiet intimacy before Wednesday's storm breaks.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maya",
                    "obvious_cliche_reaction": "Apologize profusely and retract everything she said about her financial risk.",
                    "original_chosen_reaction": "Stand by every word about her Sunnyvale lease while honestly owning that blaming Roman personally was unfair, then pivot straight to engineering hashes.",
                    "new_light_reframe": "Adult accountability without sentimental melodrama.",
                    "voice_fingerprint_check": "Crisp hardware-engineer energy ('unredacted Bluetooth advertisement-frame capture', 'clean SHA-256 hash', 'who isn't trying to bill you by the hour').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Dennis invoke Beat 1's barstool and Beat 61's tweeters reminds him why he refused Halvorsen's $45,000 check in the first place.",
                    "whole_life_pressure": "Paid an extra $108 Greenpoint hotel night out of his $2,688 balance ($2,580 left) to stay cleanly separated through Thursday.",
                    "sensory_perceptions": {
                        "sight": "Hannah's short Arthur-logged text glowing beside Maya's relieved smile on screen.",
                        "hearing": "Rain steady against Brooklyn bricks and Dennis's confident chuckle.",
                        "touch_and_kinesthetics": "Tension easing fractionally across his shoulders.",
                        "smell": "Clean cotton and warm radiator steam.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Beat 1 Dennis clutching club soda on the Strip terrace; Beat 61 Dennis laughing over 1978 Pioneer tweeters in San Jose."],
                    "emotions": {
                        "surface_emotion": "grounded_peer_warmth",
                        "hidden_underlying_emotion": "quiet_ache_to_see_hannah_without_a_glass_table_between_them",
                    },
                    "needs": ["Power his laptop and phone completely off before 9:30 PM arrives"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Realizing he didn't fold under a Silicon Valley law firm completes four months of genuine adult growth.",
                    "whole_life_pressure": "1:40 PM PST California meet-and-confer tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Table 4-B glowing crisp in plain ASCII on Maya's monitor.",
                        "hearing": "Maya typing brisk clearance emails beside him.",
                        "touch_and_kinesthetics": "Maya's warm shoulder leaning lightly against his sleeve.",
                        "smell": "San Jose coffee and warm electronics.",
                        "taste": "Clean mint.",
                    },
                    "triggered_memories": ["Beat 1 freezing on a Vegas barstool; Beat 61 dropping 1978 Pioneer tweeters at the swap meet."],
                    "emotions": {
                        "surface_emotion": "steady_unshakeable_peer_resolve",
                        "hidden_underlying_emotion": "deep_relief_seeing_maya_smile_again",
                    },
                    "needs": ["Finish packaging the SHA-256 repo hash for Miriam Cho before evening"],
                    "intentions": "Stand rock-solid on tomorrow's California call with Nikhil Rao.",
                    "internal_monologue": "Four months ago I paid four grand to memorize fake lines at a casino bar. Tonight I just watched a federal Bluetooth PDF blow up a Menlo Park subpoena.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s152},
        "player_handoff": {
            "active_dilemma": "Maya and Dennis just verified public FCC-ID-SLM-409 clearing San Jose for tomorrow's meet-and-confer, and Hannah pre-logged a strict off-docket 9:30 PM Greenpoint visit with Arthur Glick ahead of Wednesday's ombudsman reckoning.",
            "prompt": "Power every screen dark before 9:30 PM and meet Hannah cleanly in your Greenpoint room without a single word of case talk.",
        },
    }
    beats.append((p152, b152))

    # =========================================================================
    # BEAT 153: Before the Clock Runs Out
    # (Tue Feb 23, 2027, 9:40 PM EST / Wed 02:40 UTC - Greenpoint Hotel Room)
    # =========================================================================
    p153 = (
        "Two hours and fifty minutes later at Tuesday, February 23 at 9:40 PM EST (Wednesday 02:40 UTC), winter rain blurs the frosted glass of my plain hundred-eight-dollar Greenpoint hotel room, pre-logged strictly off-docket with Arthur Glick as both of our phones rest completely powered dark inside the entryway drawer beside Hannah's closed canvas coat. "
        "Zero notebooks, zero mention of Morningside Heights, Ruth Alvarez, or Menlo Park inside these four walls, only the quiet click of steam heat and one warm amber bedside lamp casting low gold across cotton pillows. "
        "I step within arm's reach as Hannah turns from the window, lift her rain-cool wool cardigan gently off her shoulders onto the chair, and settle my warm palms along the sides of her neck and waist while my lips brush slow warmth down her throat and collarbone, speaking low against her skin: "
        "\"Arthur has our exact clock logged in ink, both phones are dead by the door, and nobody from West Twenty-Third Street or Scottsdale gets a single minute of the next two hours. "
        "Tomorrow morning is going to test every wall we built, Hannah, and I am not going to waste tonight acting composed across five feet of carpet. "
        "Stay right here against my hands and let me hold you slow while rain hits that glass.\""
    )
    s153 = "\n".join([
        "INT. GREENPOINT HOTEL ROOM, BROOKLYN - NIGHT",
        "",
        "Amber lamplight warms cotton linen as Roman lifts HANNAH's cardigan away, palms steady at her neck and waist, lips brushing her throat and collarbone.",
        "",
        "ROMAN",
        "Arthur has our exact clock logged in ink, both phones are dead by the door, and nobody from West Twenty-Third Street or Scottsdale gets a single minute of the next two hours. Tomorrow morning is going to test every wall we built, Hannah, and I am not going to waste tonight acting composed across five feet of carpet. Stay right here against my hands and let me hold you slow while rain hits that glass. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "greenpoint_hotel_room", "emotional": "grounded_peer_warmth -> unhurried_sensual_presence"}, "Roman drops all Tuesday tension into warm unperformed closeness with Hannah off-docket"),
        "",
        "Hannah slides warm palms beneath his dark overshirt, kissing him deeply.",
        "",
        "HANNAH",
        "Good, because if you had tried apologizing across a hotel rug after today, I would have thrown your keys into the East River, Halek. Kiss me again right there, slow enough that I stop hearing conference-room chairs scrape in my head. Feel how quiet my pulse gets the second your palms warm along my ribs and your mouth finds my jawline. All afternoon I stared at you across twelve feet of mahogany wanting to pull your collar open instead of pretending you were a stranger on a transcript. "
        + sc("M", "person_or_agent", "npc_hannah", 25, {"location": "greenpoint_hotel_room", "emotional": "stung_fierce_defensiveness -> warm_unguarded_closeness"}, "Hannah meets Roman with full adult parity and warmth strictly off-docket before Wednesday's audit"),
        "",
        "His lips trace her neck and collarbone as her fingertips thread his hair.",
        "",
        "HANNAH",
        "Right there, Roman, keep your breath warm against my throat and don't rush past a single second. Your fingertips caressing slow down my spine, warm skin pressed close beneath this plain quilt, no press badge on my coat and no scoreboard anywhere in the dark. Tomorrow Ruth Alvarez asks her questions and Thursday prints whatever it prints, yet right now nobody owns this room except two stubborn adults who refused to let a glass wall turn them cold.",
        "",
        "She draws him softly onto the pillows, kissing him deeply before clicking the brass lamp dark.",
        "",
        "HANNAH",
        "Stay close against me until my cab alarm wakes us before sunrise, Roman. Zero hedging, zero polite distance, just your hands steady along my waist and your mouth unhurried along my shoulder while the rain keeps falling. Hold me right here. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 25, {"activation_status": "firing", "intensity_level": "arthur_logged_off_docket_reconnection_holds_daylight_honesty_intact_ahead_of_ombudsman_review"}, "Arthur-logged off-docket intimacy sustains Daylight Pact honesty without a single word of case leakage", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
        "",
        "FADE TO BLACK.",
    ])
    b153 = {
        "turn_metadata": {
            "beat_id": 153,
            "scene_title": "Before the Clock Runs Out",
            "location_id": "greenpoint_hotel_room",
            "in_world_timestamp": "2027-02-24T02:40:00Z",
            "in_world_day_label": "Tuesday, Feb 23, 2027 - 9:40 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 50 minutes",
            "calendar_check": "Advances monotonically +2h50m from Beat 152 (2027-02-23T23:50Z -> 2027-02-24T02:40Z = Tue Feb 23, 9:40 PM EST).",
            "why_cut_here": "Executes 50% soft-erotic non-graphic literary prose paired with 50% crisp HBO FADE TO BLACK right before Wednesday morning's cascading shocks.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both adults want genuine unguarded closeness off-docket before Wednesday's five-way collision tears into their schedule.",
                    "what_if_they_fail": "Polite institutional distance hardens between them after Conference Room B's tension.",
                    "why_now": "Last calm night before Ombudsman Ruth Alvarez's 11:20 AM hearing and Wednesday's dual legal cutoffs.",
                },
                "value_charge_flip": "relational_tension: conference_room_bruise -> deep_unperformed_parity",
                "active_opposition_and_clock": "Wednesday dawn clocks ticking silently behind powered-off phones: Scottsdale NDA waiver, Ruth Alvarez 11:20 AM, California 5:00 PM PST.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Institutional firewalls keep trying to reduce real human intimacy to suspicious optics. SHOULD: Two consenting adults deserve unperformed presence without breaking their word.",
            "pressure_and_dilemma": "Honor Arthur Glick's pre-logged zero-case-talk boundary completely while letting genuine warmth heal Tuesday's mahogany sting.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Pre-logged off-docket personal time with zero case talk and powered-down phones honors both Daylight honesty and Arthur's ethics ledger.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Held strictly outside the locked door until Wednesday morning.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Off-board overnight while Scottsdale clocks tick toward 6:00 AM MST.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Waiting silently on powered-off phones until morning aftermath.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Zero overlap talk enters the room; both phones remain powered off.",
                },
                {
                    "trigger_id": "trg_s3_menlo_repo_chilling_effect",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"],
                    "interaction_or_collision": "Resumes Wednesday afternoon at Chambers Street meet-and-confer.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Ticks silently across Williamsburg and Scottsdale overnight.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Arthur Glick logged this personal evening cleanly with phones off", "She faces Ruth Alvarez tomorrow at 11:20 AM", "Roman met her without defensiveness or theater"],
                    "falsely_believes": ["Tomorrow's ombudsman ruling will probably restore her full solo joint byline cleanly once the Broadway receipt checks out"],
                    "hides": ["Deep quiet relief feeling Roman's steady warmth after a punishing afternoon"],
                    "must_not_know": ["About FCC-ID-SLM-409, NY-CF-27-0884, or Halvorsen's $4.2M Series A coup threat"],
                    "nested_tom": ["Hannah knows Roman kept his word never to bring case noise inside this room, even when both of them are standing on thin ice."],
                },
            },
            "cause_and_effect": "Beat 150 Conference Room B sting & Beat 152 Arthur-logged text -> Because both adults refuse to let institutional static freeze them out, they share one unguarded off-docket night -> Sharpens the emotional contrast when Beat 154's dawn aftermath strikes.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Deliver a dramatic speech about choosing love over journalism or ask him secretly about Morningside Heights.",
                    "original_chosen_reaction": "Tease him sharply about throwing his keys in the East River if he apologizes across carpet, then step cleanly into unhurried, grounded adult tenderness.",
                    "new_light_reframe": "Shows earned parity where desire and professional integrity coexist cleanly without melodrama.",
                    "voice_fingerprint_check": "Crisp, wry Brooklyn intimacy ('thrown your keys into the East River', 'stop hearing conference-room chairs scrape in my head').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Being held with zero masks or performance in a plain $108 room answers every cynical speech Halvorsen and Jonah ever gave about loneliness.",
                    "whole_life_pressure": "Five clocks waiting behind the entryway drawer at sunrise.",
                    "sensory_perceptions": {
                        "sight": "Amber lamp light warming Hannah's dark hair and soft cotton pillows.",
                        "hearing": "Steady rain against glass and the low rhythm of her breath near his ear.",
                        "touch_and_kinesthetics": "Warmth of her hands slipping beneath his collar and resting steady over his ribs.",
                        "smell": "Rain-damp wool fading into clean soap and warm skin.",
                        "taste": "Soft warmth of her lips.",
                    },
                    "triggered_memories": ["Beat 125 quiet amber lamplight in his plain Phoenix bedroom with zero velvet ropes left."],
                    "emotions": {
                        "surface_emotion": "unhurried_sensual_presence",
                        "hidden_underlying_emotion": "deep_quiet_gratitude_for_real_unbought_closeness",
                    },
                    "needs": ["Hold Hannah cleanly through the quiet night before sunrise returns"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Letting go of six hours of Midtown vigilance feels physically restorative the instant his hands settle steady at her waist.",
                    "whole_life_pressure": "11:20 AM Ruth Alvarez audit and Thursday front-page deadline.",
                    "sensory_perceptions": {
                        "sight": "Roman's unguarded dark eyes catching warm lamp glow inches away.",
                        "hearing": "Radiator steam ticking softly under Brooklyn rain.",
                        "touch_and_kinesthetics": "Warm palms tracing slow down her spine and lips moving unhurriedly along her collarbone.",
                        "smell": "Cedar soap and warm cotton.",
                        "taste": "Warm kiss.",
                    },
                    "triggered_memories": ["Beat 130 their first peacetime February night on Franklin Avenue before the wall snapped shut."],
                    "emotions": {
                        "surface_emotion": "warm_unguarded_closeness",
                        "hidden_underlying_emotion": "fierce_resolve_not_to_let_alder_poison_what_is_real_between_them",
                    },
                    "needs": ["Stay completely present in the warm dark until her early cab alarm"],
                    "intentions": "Shut out Manhattan completely until dawn, then leave cleanly before either phone wakes up.",
                    "internal_monologue": "Tomorrow Claire and Ruth can measure every timestamp on earth. Tonight this is real, unbought, and completely ours.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s153},
        "player_handoff": {
            "active_dilemma": "After one unguarded off-docket night in Greenpoint, Wednesday morning brings Ruth Alvarez's 11:20 AM audit, Kyle and Trevor's 6:00 PM NDA cutoffs, and Nikhil Rao's 5:00 PM PST California deadline.",
            "prompt": "Fade in to Wednesday dawn as Hannah leaves cleanly before phones power on, and face the first morning shock from Scottsdale.",
        },
    }
    beats.append((p153, b153))

    # =========================================================================
    # BEAT 154: Aftermath: The First Crack
    # (Wed Feb 24, 2027, 8:15 AM EST / 6:15 AM MST - Greenpoint Hotel Room)
    # =========================================================================
    p154 = (
        "Fade in ten hours and thirty-five minutes later at Wednesday, February 24 at 8:15 AM EST (6:15 AM MST in Arizona) as pale winter light slices through the blinds of my Greenpoint hotel room. "
        "Hannah already buttoned her dark coat cleanly by the door before either phone powered on, pausing only to tap my wrist once and remind me Ruth Alvarez convenes at eleven-twenty sharp before letting the latch click shut behind her. "
        "The second I power my phone back on beside my packed notebook, an urgent Arizona video call flashes from Marcus and Kyle standing beside Ray Mendoza's back-room coffee sacks, Kyle's eyes red-rimmed and fixed stiffly on the concrete floor. "
        "Reading the truth in Kyle's silence before he finishes clearing his throat, I keep my voice utterly calm with zero judgment and ask straight: "
        "\"Room is completely empty, Marcus, Kyle, Hannah left ten minutes ago. "
        "Look up from the concrete, Kyle; you do not have to hide your face from me over a contract Brent Gallagher wrote to corner a working man. "
        "Tell me plainly if you already signed Meridian's waiver at six o'clock Arizona time to protect your Mesa Credit Union truck loan, and tell me straight what exact line Gallagher put in your inbox after you clicked submit.\""
    )
    s154 = "\n".join([
        "FADE IN:",
        "",
        "INT. GREENPOINT HOTEL ROOM, BROOKLYN - MORNING",
        "",
        "Pale sun stripes rumpled cotton. HANNAH pauses cleanly at the door in her dark wool coat, resting two fingers briefly on Roman's wrist before latching the lock.",
        "",
        "HANNAH",
        "Zero phones until I hit the subway, Ruth calls us at eleven-twenty sharp, and last night stays right where it belongs without a single mark on Arthur's log. See you on the other side of the glass wall, Halek.",
        "",
        "The door clicks shut. Roman powers his phone on; MARCUS (ON SCREEN) and KYLE (ON SCREEN) appear tense beside Ray's Scottsdale espresso bar.",
        "",
        "ROMAN",
        "Room is completely empty, Marcus, Kyle, Hannah left ten minutes ago. Look up from the concrete, Kyle; you do not have to hide your face from me over a contract Brent Gallagher wrote to corner a working man. Tell me plainly if you already signed Meridian's waiver at six o'clock Arizona time to protect your Mesa Credit Union truck loan, and tell me straight what exact line Gallagher put in your inbox after you clicked submit. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "greenpoint_hotel_room", "emotional": "unhurried_sensual_presence -> steady_unsentimental_grace"}, "Roman meets Wednesday morning's Scottsdale setback cleanly without shaming Kyle"),
        "",
        "KYLE (ON SCREEN)",
        "Yeah, Roman. I clicked DocuSign twenty minutes ago at five-fifty-five Mountain time. Mesa Credit Union's loan officer emailed me last night saying any open collections notice over two thousand bucks kills my refinance Friday afternoon. Gallagher's portal spit out a zero-balance settlement receipt ten seconds later along with a highlighted paragraph warning I owe ten thousand dollars in liquidated damages if I speak to any reporter, state office, or former coach about Meridian. "
        + sc("M", "person_or_agent", "npc_kyle", 75, {"emotional": "cornered_pragmatic_dread -> bruised_relieved_shame", "social_relational": "signed_gallagher_nda_buyout_waiver_saving_friday_truck_refinance"}, "Kyle signs Meridian's NDA buyout waiver to save his Friday truck loan, removing Scottsdale's direct witness"),
        "",
        "Kyle shifts awkwardly beside the burlap sacks, glancing sideways at Marcus.",
        "",
        "KYLE (ON SCREEN)",
        "I know I just burned your Arizona proof, Roman, and Gavin is going to chew my ear off from Denver. If you don't want me back in your twelve folding chairs next week, say it straight right now.",
        "",
        "MARCUS (ON SCREEN)",
        "Stop talking nonsense, kid, Roman already told you yesterday your truck comes first. Hear the brutal strategic half straight, though, Roman: Gallagher just texted a smiley-face confirmation to Brent's Scottsdale coordinator bragging Arizona is officially sealed under NDA. That means Trevor O'Malley up in Brooklyn is now the only named Meridian member left standing anywhere before six o'clock tonight, and Brent Gallagher knows it. "
        + sc("N", "rule_or_effect", "trg_s3_investor_revolt_buyout_trap", 50, {"activation_status": "firing", "intensity_level": "kyle_signed_scottsdale_nda_leaving_trevor_omalley_alone_against_gallagher_before_6pm"}, "Kyle's NDA signature gives Halvorsen and Gallagher half their Wednesday goal, focusing all pressure on Trevor O'Malley", trigger_id="trg_s3_investor_revolt_buyout_trap", targets=["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"]),
    ])
    b154 = {
        "turn_metadata": {
            "beat_id": 154,
            "scene_title": "Aftermath: The First Crack",
            "location_id": "greenpoint_hotel_room",
            "in_world_timestamp": "2027-02-24T13:15:00Z",
            "in_world_day_label": "Wednesday, Feb 24, 2027 - 8:15 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 35 minutes",
            "calendar_check": "Advances monotonically +10h35m from Beat 153 (2027-02-24T02:40Z -> 13:15Z = Wed Feb 24, 8:15 AM EST / 6:15 AM MST).",
            "why_cut_here": "Cuts cleanly after Kyle's realistic NDA capitulation strips Scottsdale of its sole witness, focusing Brent Gallagher's full weight directly onto Trevor O'Malley in Brooklyn.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Kyle wants to own his pragmatic choice without losing his dignity; Marcus warns Roman that Trevor O'Malley is now completely isolated before 6:00 PM.",
                    "what_if_they_fail": "If Trevor also folds under HR pressure by 6:00 PM, Meridian escapes unscathed on both coasts.",
                    "why_now": "Kyle just signed at 5:55 AM MST, leaving nine hours and forty-five minutes until Gallagher's Brooklyn cutoff.",
                },
                "value_charge_flip": "morning_calm: warm_aftermath -> costly_first_casualty",
                "active_opposition_and_clock": "Gallagher locking Scottsdale under a $10k liquidated-damages NDA and turning full heat on Trevor before 6:00 PM EST + Ruth Alvarez at 11:20 AM.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Real-world economic survival forced Kyle to sign a $10,000 liquidated-damages gag, proving how hard it is to beat corporate NDAs without coercing ordinary people. SHOULD: Protecting Kyle's dignity matters even when it costs Roman tactical ground.",
            "pressure_and_dilemma": "Absorb the genuine loss of Scottsdale's Meridian witness cleanly, survive Ruth Alvarez at 11:20 AM, and reach Trevor O'Malley before Brent Gallagher breaks him.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah leaves cleanly before phones power on, preserving Arthur's spotless log ahead of Ruth Alvarez at 11:20 AM.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Ombudsman review at 11:20 AM determines the structure of Thursday's joint front page.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Scottsdale's direct Meridian witness is now gagged under a $10k liquidated-damages settlement.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Hard invariant honored cleanly: Kyle chose freely to save his truck without coercion or shame from Roman.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Converging on West 23rd Street at 11:20 AM.",
                },
                {
                    "trigger_id": "trg_s3_menlo_repo_chilling_effect",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"],
                    "interaction_or_collision": "California meet-and-confer set for 4:40 PM EST / 1:40 PM PST today.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Kyle's signature puts Halvorsen and Gallagher one witness away from clearing their Wednesday 6:00 PM Series A covenant bar.",
                },
            ],
            "who_knows_what": {
                "npc_kyle": {
                    "knows": ["His $4,200 Meridian balance is waived clean ahead of Friday's Mesa Credit Union loan closing", "He faces a $10,000 liquidated-damages gag if he speaks publicly", "Roman refused to shame him"],
                    "falsely_believes": ["Roman might quietly resent him for costing Scottsdale its witness"],
                    "hides": ["Genuine relief mixed with raw embarrassment facing Gavin later today"],
                    "must_not_know": ["Anything about Alder Social Systems, Hannah Cole, or Trevor O'Malley's NY AG option"],
                    "nested_tom": ["Kyle expects Roman to be disappointed yet hopes his twelve-chair seat stays open once this storm clears."],
                },
                "npc_marcus": {
                    "knows": ["Kyle signed Gallagher's waiver at 5:55 AM MST", "Trevor O'Malley is now the sole remaining un-gagged Meridian witness"],
                    "falsely_believes": ["Gallagher will wait politely by email for Trevor's signature rather than calling Trevor's employer directly"],
                    "hides": ["Fierce frustration watching Gallagher walk away clean in Scottsdale"],
                    "must_not_know": ["About Hannah's 11:20 AM Ombudsman review in Manhattan"],
                    "nested_tom": ["Marcus knows Roman will protect Kyle's dignity first and race straight to Trevor's corner second."],
                },
            },
            "cause_and_effect": "Beat 148 Kyle's Friday truck-loan pressure -> Because Kyle realistically signs Gallagher's waiver at 5:55 AM MST, Scottsdale loses its direct witness and Gallagher turns his full weaponized focus onto Trevor O'Malley in Brooklyn -> Raises Wednesday's stakes straight into Ruth Alvarez's 11:20 AM ruling.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kyle",
                    "obvious_cliche_reaction": "Refuse the waiver heroically at the last second after an inspiring pep talk.",
                    "original_chosen_reaction": "Actually sign the DocuSign waiver at 5:55 AM to save his pickup refinance, own the shame plainly on screen, and ask honestly if he is still welcome in Ray's twelve chairs.",
                    "new_light_reframe": "Proves this is grounded prestige drama where real-world bills actually defeat idealism and force costly setbacks.",
                    "voice_fingerprint_check": "Plain, bruised working-man candor ('clicked DocuSign twenty minutes ago', 'kills my refinance Friday afternoon').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Losing Scottsdale's witness stings sharply, yet watching Kyle save his truck confirms why refusing to manipulate allies is non-negotiable.",
                    "whole_life_pressure": "Paid one extra $108 Greenpoint hotel night ($2,580 liquid checking left); 11:20 AM Ruth Alvarez session in three hours.",
                    "sensory_perceptions": {
                        "sight": "Pale winter sunlight on rumpled sheets and Kyle's downcast eyes on his phone screen.",
                        "hearing": "The clean click of Hannah's departing latch giving way to Marcus's urgent Arizona cadence.",
                        "touch_and_kinesthetics": "Lingering warmth on his wrist where Hannah's fingers rested moments ago.",
                        "smell": "Clean cotton and faint morning soap.",
                        "taste": "Plain morning water.",
                    },
                    "triggered_memories": ["Beat 141 Kyle asking at 6 AM how to protect his truck financing."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_grace",
                        "hidden_underlying_emotion": "sharp_urgency_to_get_celia_vargas_card_into_trevor_hand_right_after_west_23rd_st",
                    },
                    "needs": ["Keep Kyle welcome at Ray's shop, face Ruth Alvarez cleanly at 11:20 AM, and meet Trevor right at 2:05 PM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_brent_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Smelling blood after locking Kyle under NDA makes him recklessly aggressive toward Trevor.",
                    "whole_life_pressure": "Halvorsen's Wednesday night Series A vote can put him in Jonah Beckwith's CEO chair if Trevor folds by 6:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Kyle's signed DocuSign PDF glowing green on his tablet.",
                        "hearing": "Williamsburg street traffic outside Meridian's glass wall.",
                        "touch_and_kinesthetics": "Crisp collar starched tight against his neck.",
                        "smell": "Oat latte and eucalyptus mist.",
                        "taste": "Sweet espresso.",
                    },
                    "triggered_memories": ["Halvorsen saying last night he needs an operator who protects shareholder value."],
                    "emotions": {
                        "surface_emotion": "predatory_triumphant_focus",
                        "hidden_underlying_emotion": "hungry_ambition_for_jonah_beckwith_ceo_seat",
                    },
                    "needs": ["Force Trevor O'Malley's signature before 6:00 PM today"],
                    "intentions": "Call Trevor O'Malley's actuarial HR compliance desk directly to rattle his security clearance, then ambush Trevor in Williamsburg with a printed waiver.",
                    "internal_monologue": "One down in Scottsdale, one nervous actuary left in Greenpoint. One five-minute phone call to his HR compliance desk and I am sitting in Jonah's corner office by midnight.",
                    "offscreen_activity": "Places a sleek 'verification inquiry' call to Trevor O'Malley's actuarial firm HR compliance lead citing an unresolved commercial contract dispute.",
                },
            ],
        },
        "screenplay_beat": {"script": s154},
        "player_handoff": {
            "active_dilemma": "Kyle signed Gallagher's $10k liquidated-damages NDA at 5:55 AM MST to save his truck loan, leaving Trevor O'Malley completely exposed as Ruth Alvarez's 11:20 AM West 23rd Street review opens.",
            "prompt": "Report strictly on the record before Ombudsman Ruth Alvarez, Claire Bennett, and Arthur Glick at 11:20 AM.",
        },
    }
    beats.append((p154, b154))

    # =========================================================================
    # BEAT 155: The Ombudsman's Ledger
    # (Wed Feb 24, 2027, 11:20 AM EST / 16:20 UTC - Pacific Monthly Conf Room B)
    # =========================================================================
    p155 = (
        "Three hours and five minutes later at Wednesday, February 24 at 11:20 AM EST (16:20 UTC), independent ombudsman Ruth Alvarez (fifty-eight, silver reading glasses, Season Two's Biscayne ledger laid neatly beside her printed Broadway receipt) presides over an emergency ethics hearing inside Pacific Monthly Conference Room B with Claire Bennett, Arthur Glick, and Hannah seated crisp across polished mahogany. "
        "Before Ruth finishes comparing my Saturday 1:15 PM coffee receipt against Hannah's Midtown phone logs and Arthur's logged personal visits, I keep my palms flat beside my chair, name zero confidential San Jose names, and speak plain onto Ruth's permanent transcript: "
        "\"Confirm every timestamp on your sheet, Ms. Alvarez, because my five-minute Saturday coffee receipt at Broadway and One-Sixteenth matches exactly what I told Arthur yesterday: four minutes and forty seconds from card swipe to subway turnstile, zero folders, zero laptops, and zero syllables carried back to West Twenty-Third Street. "
        "I am not asking you to give me a hall pass on optics, because I know Nikhil Rao will wave that still frame on cable news tomorrow morning regardless of the truth. "
        "Give us your unvarnished institutional ruling right here on the record so Hannah knows whether her six years at this magazine stay intact before Thursday print.\""
    )
    s155 = "\n".join([
        "INT. PACIFIC MONTHLY CONFERENCE ROOM B, MANHATTAN - LATE MORNING",
        "",
        "Cold light crosses mahogany. RUTH ALVAREZ, 58, aligns Roman's printed Broadway receipt beside HANNAH's notebooks as CLAIRE BENNETT and ARTHUR GLICK listen sharply.",
        "",
        "ROMAN",
        "Confirm every timestamp on your sheet, Ms. Alvarez, because my five-minute Saturday coffee receipt at Broadway and One-Sixteenth matches exactly what I told Arthur yesterday: four minutes and forty seconds from card swipe to subway turnstile, zero folders, zero laptops, and zero syllables carried back to West Twenty-Third Street. I am not asking you to give me a hall pass on optics, because I know Nikhil Rao will wave that still frame on cable news tomorrow morning regardless of the truth. Give us your unvarnished institutional ruling right here on the record so Hannah knows whether her six years at this magazine stay intact before Thursday print. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "manhattan_pacific_monthly_office", "emotional": "steady_unsentimental_grace -> taut_institutional_realism"}, "Roman puts his verified four-minute-forty-second Broadway timeline on Ruth Alvarez's permanent record"),
        "",
        "RUTH ALVAREZ",
        "Every digital receipt, subway tap, and pre-Friday editorial draft checks out cleanly, Mr. Halek. There was zero back-channel sourcing, zero breach of Rule Two by Ms. Cole, and Sutter and O'Brien's claim of undisclosed collusion is factually false. Hannah Cole's integrity on this desk stands completely cleared. "
        + sc("M", "person_or_agent", "npc_ruth_alvarez", 25, {"emotional": "razor_investigative_scrutiny -> clinical_surgical_fairness", "knowledge_gained": "verified_roman_4m40s_broadway_receipt_and_cleared_hannah_of_editorial_collusion"}, "Ruth Alvarez clears Hannah factually of collusion via Roman's verified Broadway receipt"),
        "",
        "Ruth folds her silver glasses slowly, shifting her gaze straight onto Claire Bennett and Hannah with zero softness.",
        "",
        "RUTH ALVAREZ",
        "Now hear the institutional price of handing a Silicon Valley law firm a Broadway lobby photograph two hours after signing a conflict memo. If Ms. Cole signs the Meridian Brooklyn section solo tomorrow, Alder's PR machine spends forty-eight hours attacking our masthead instead of answering for Retention Horizon Four. Therefore my binding ruling splits Thursday's front-page investigation clean down the seam: Hannah Cole retains sole lead authority over the Alder Social Systems Silicon Valley algorithmic-retention half, while senior desk reporter Samira Patel takes formal co-byline and sole verification sign-off over every Meridian Brotherhood Collective paragraph! "
        + sc("M", "person_or_agent", "npc_claire", 50, {"emotional": "cold_furious_disappointment -> grim_decisive_execution"}, "Claire and Ruth split Thursday's front page into a joint Hannah Cole & Samira Patel byline to bulletproof against Alder"),
        "",
        "HANNAH",
        "Wait a second, Ruth, Samira Patel wasn't standing in freezing rain outside Williamsburg Civic Hall Monday night! Fine, if bringing Samira onto the Meridian half keeps David Lindholm from killing a single paragraph before ten o'clock tonight, I will split the masthead cleanly. Just confirm our print lock still holds for Thursday morning! "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "warm_unguarded_closeness -> bruised_stoic_acceptance", "knowledge_gained": "ruth_alvarez_cleared_her_factually_but_split_meridian_section_to_samira_patel_with_total_blackout_until_print"}, "Hannah absorbs the painful byline split cleanly to keep Thursday's cover alive"),
        "",
        "CLAIRE BENNETT",
        "Print lock holds, and we move digital release up to ten p.m. tonight so Menlo Park cannot run to a state judge for an overnight gag order. One final binding condition effective this minute: total communication blackout between Ms. Cole and Mr. Halek until the issue hits the web live at ten p.m. Walk out cleanly, Roman, and let my newsroom finish its job. "
        + sc("N", "rule_or_effect", "trg_s3_dating_app_algorithm_probe", 50, {"activation_status": "firing", "intensity_level": "byline_split_hannah_and_samira_patel_early_10pm_digital_drop_total_communication_blackout_active"}, "Ruth Alvarez clears Hannah factually while splitting Meridian to Samira Patel and imposing a total blackout until 10 PM digital drop", trigger_id="trg_s3_dating_app_algorithm_probe", targets=["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"]),
    ])
    b155 = {
        "turn_metadata": {
            "beat_id": 155,
            "scene_title": "The Ombudsman's Ledger",
            "location_id": "manhattan_pacific_monthly_office",
            "in_world_timestamp": "2027-02-24T16:20:00Z",
            "in_world_day_label": "Wednesday, Feb 24, 2027 - 11:20 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 5 minutes",
            "calendar_check": "Advances monotonically +3h05m from Beat 154 (2027-02-24T13:15Z -> 16:20Z = Wed Feb 24, 11:20 AM EST).",
            "why_cut_here": "Cuts cleanly on a true 'yes, at a steep institutional cost' ruling: Hannah is cleared factually, yet loses her solo byline to a Samira Patel split and a total communication blackout until 10 PM digital drop.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants her solo byline and Thursday's front page intact; Ruth Alvarez and Claire demand institutional armor against Alder's cable-news ambush.",
                    "what_if_they_fail": "Alder buries the story under a conflict-of-interest circus or seeks an overnight prior-restraint delay.",
                    "why_now": "10 hours and 40 minutes before Claire's accelerated 10:00 PM Wednesday digital release.",
                },
                "value_charge_flip": "hannah_solo_byline: intact -> split_with_samira_patel_under_blackout",
                "active_opposition_and_clock": "Accelerated 10:00 PM EST digital drop + total communication blackout between Roman and Hannah + 2:05 PM Williamsburg meeting with Trevor.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Even when cleared 100% on facts, Roman's unlogged Saturday favor just cost Hannah her solo cover byline on the biggest investigation of her career. SHOULD: Integrity should protect both the story and the person who earned it.",
            "pressure_and_dilemma": "Walk out of West 23rd Street in total silence under blackout, carrying the real weight of what Hannah just gave up to keep the truth alive.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Total communication blackout imposed until 10:00 PM digital drop; Hannah absorbs the byline split without blaming Roman in front of Claire.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Claire moves digital drop up to 10:00 PM tonight to outrun Menlo Park's legal team while splitting Meridian verification to Samira Patel.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Samira Patel takes formal verification over Meridian's Brooklyn section.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Roman heads straight back to Williamsburg to protect Trevor before 6:00 PM.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Ruth Alvarez's split formally walls off the Meridian overlap without exposing Priya Subramanian.",
                },
                {
                    "trigger_id": "trg_s3_menlo_repo_chilling_effect",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"],
                    "interaction_or_collision": "Chambers Street California meet-and-confer set for 4:40 PM EST.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Early 10:00 PM digital release shrinks Halvorsen's boardroom window even tighter.",
                },
            ],
            "who_knows_what": {
                "npc_ruth_alvarez": {
                    "knows": ["Roman's 4m40s Broadway receipt and Hannah's pre-Friday drafts clear Hannah factually", "Splitting Meridian to Samira Patel immunizes the magazine from Alder's optics attack"],
                    "falsely_believes": ["The conflict between Roman's world and West 23rd Street is now cleanly contained through Thursday"],
                    "hides": ["Genuine professional respect for Hannah's composure absorbing a painful byline split on the spot"],
                    "must_not_know": ["About Priya Subramanian's Chambers Street counsel or Halvorsen's $6M hidden Alder note"],
                    "nested_tom": ["Ruth believes Roman understands why a spotless fact check still requires visible institutional armor."],
                },
                "npc_hannah": {
                    "knows": ["She is factually cleared of collusion", "Samira Patel co-bylines the Meridian section", "Digital release moves up to 10:00 PM tonight under total blackout with Roman"],
                    "falsely_believes": ["Getting the story out at 10:00 PM tonight gives Alder zero time to counter-strike before morning"],
                    "hides": ["Real private sting losing her solo cover credit after six years fighting for it"],
                    "must_not_know": ["About Kyle signing Gallagher's NDA at 5:55 AM MST or Miriam's 4:40 PM Menlo Park call"],
                    "nested_tom": ["Hannah sees the quiet weight on Roman's face as he walks out and refuses to let Claire see a single crack between them."],
                },
            },
            "cause_and_effect": "Beat 150 Alder's Broadway still -> Because Ruth Alvarez verifies Roman's 4m40s receipt yet splits Meridian to Samira Patel under total blackout ahead of a 10 PM digital drop, Hannah keeps the story alive at steep personal credit cost -> Sends Roman straight back to Williamsburg to keep Brent Gallagher from breaking Trevor O'Malley.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ruth_alvarez",
                    "obvious_cliche_reaction": "Either vindicate Hannah completely with zero penalty or suspend her melodramatically.",
                    "original_chosen_reaction": "Clear Hannah 100% on facts while imposing a sharp, realistic institutional byline split with Season 1's Samira Patel to neutralize cable-news optics.",
                    "new_light_reframe": "Real newsroom governance carries real costs even when you win on the facts.",
                    "voice_fingerprint_check": "Crisp, unsentimental ombudsman clarity ('four minutes and forty seconds', 'splits Thursday's front-page investigation clean down the seam').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Hannah swallow a byline split without flinching hurts far worse than losing Kyle in Scottsdale.",
                    "whole_life_pressure": "Must cross back to Williamsburg for Trevor before 2:05 PM, then hit Chambers Street by 4:40 PM.",
                    "sensory_perceptions": {
                        "sight": "Ruth Alvarez's neatly aligned Broadway receipt beside Hannah's closed notebook.",
                        "hearing": "Claire Bennett's clipped order locking a 10:00 PM digital drop.",
                        "touch_and_kinesthetics": "Cold brass door handle as he steps cleanly out of Conference Room B.",
                        "smell": "Printer toner and cold corridor air.",
                        "taste": "Dry frustration.",
                    },
                    "triggered_memories": ["Beat 47 Samira Patel covering Maricopa court in Season 1; Beat 109 Ruth Alvarez clearing Hannah in Season 2."],
                    "emotions": {
                        "surface_emotion": "taut_institutional_realism",
                        "hidden_underlying_emotion": "sharp_guilt_over_costing_hannah_her_solo_byline",
                    },
                    "needs": ["Reach Trevor O'Malley on Bedford Avenue immediately with Celia Vargas's NY-CF-27-0884 card"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s155},
        "player_handoff": {
            "active_dilemma": "Ruth Alvarez cleared Hannah factually yet split the Meridian half to Samira Patel under a total blackout until tonight's accelerated 10:00 PM digital drop.",
            "prompt": "Race back to Williamsburg at 2:05 PM to hand Trevor O'Malley Celia Vargas's NY AG Consumer Frauds card before Brent Gallagher breaks him.",
        },
    }
    beats.append((p155, b155))

    # =========================================================================
    # BEAT 156: The Actuary's Line
    # (Wed Feb 24, 2027, 2:05 PM EST / 19:05 UTC - Bedford Ave Coffee Counter)
    # =========================================================================
    p156 = (
        "Two hours and forty-five minutes later at Wednesday, February 24 at 2:05 PM EST (19:05 UTC), I push through the steamed glass door of the Bedford Avenue coffee counter in Williamsburg and find Brent Gallagher already slid onto the stool directly beside a pale, cornered Trevor O'Malley with a crisp printed four-thousand-two-hundred-dollar release-plus-NDA and a heavy black rollerball pen sitting an inch from Trevor's knuckles. "
        "Before Gallagher finishes leaning into Trevor's ear about his actuarial firm's HR compliance desk, I step cleanly beside the counter without raising my voice, slide Senior Investigator Celia Vargas's embossed New York Attorney General Consumer Frauds Bureau card straight onto the marble beside Gallagher's NDA, and expose the move in daylight: "
        "\"Step two feet back from his elbow, Brent, because you just crossed out of clever wellness marketing straight into unlawful New York debt-collection workplace harassment. "
        "Trevor, read the embossed card I just set beside his pen: Senior Investigator Celia Vargas, New York Attorney General Consumer Frauds Bureau, preliminary inquiry N-Y-C-F-twenty-seven-zero-eight-eight-four targeting Clause Nine-B. "
        "Under New York General Business Law Section Six-Oh-One, contacting a consumer's employer HR desk to pressure payment or coerce a non-disparagement waiver is an illegal collection practice, and an NDA cannot legally silence an Attorney General witness. "
        "I am not telling you what to sign, Trevor; Kyle signed in Scottsdale this morning to save his truck, and your career is yours alone. "
        "Just read Ms. Vargas's three-thirty intake slot before you hand Brent Gallagher your name.\""
    )
    s156 = "\n".join([
        "INT. BEDFORD AVENUE COFFEE COUNTER, WILLIAMSBURG - AFTERNOON",
        "",
        "BRENT GALLAGHER leans close beside TREVOR O'MALLEY's printed NDA and black pen. Roman sets CELIA VARGAS's NY AG card cleanly on marble between them.",
        "",
        "ROMAN",
        "Step two feet back from his elbow, Brent, because you just crossed out of clever wellness marketing straight into unlawful New York debt-collection workplace harassment. Trevor, read the embossed card I just set beside his pen: Senior Investigator Celia Vargas, New York Attorney General Consumer Frauds Bureau, preliminary inquiry N-Y-C-F-twenty-seven-zero-eight-eight-four targeting Clause Nine-B. Under New York General Business Law Section Six-Oh-One, contacting a consumer's employer HR desk to pressure payment or coerce a non-disparagement waiver is an illegal collection practice, and an NDA cannot legally silence an Attorney General witness. I am not telling you what to sign, Trevor; Kyle signed in Scottsdale this morning to save his truck, and your career is yours alone. Just read Ms. Vargas's three-thirty intake slot before you hand Brent Gallagher your name. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "bedford_ave_coffee_counter_williamsburg", "emotional": "taut_institutional_realism -> razor_protective_command"}, "Roman counters Gallagher's HR workplace-harassment ambush with NY-CF-27-0884 and NY GBL 601"),
        "",
        "BRENT GALLAGHER",
        "Cute little state business card, Roman, though notice you just admitted your Scottsdale kid signed our clean settlement at six a.m. without a scratch! As for Trevor's HR desk, our billing administrator merely verified routine employment records after an unsigned dispute popped up. Keep letting a bankrupt Vegas coach steer your security clearance, Trevor, and see how fast your pension firm pulls your badge before March first! "
        + sc("M", "person_or_agent", "npc_brent_gallagher", 50, {"location": "bedford_ave_coffee_counter_williamsburg", "emotional": "predatory_triumphant_focus -> brittle_cornered_bluster"}, "Gallagher admits contacting Trevor's HR desk while taunting Roman over Kyle's Scottsdale signature"),
        "",
        "Trevor studies Celia Vargas's embossed state seal, then lifts cold eyes to Gallagher.",
        "",
        "TREVOR O'MALLEY",
        "Wait a second, Brent. You actually called my HR compliance officer behind my back this morning after my wrist score failed two days after I asked to cancel? I almost bought your polite wellness speech in November, and five minutes ago I was ten seconds from signing that page just to keep my manager off my neck. "
        + sc("M", "person_or_agent", "npc_trevor_omalley", 75, {"emotional": "strained_defiant_calculation -> ice_cold_sovereign_defiance", "knowledge_gained": "confirmed_gallagher_called_his_hr_desk_illegally_under_ny_gbl_601_and_received_celia_vargas_ag_card"}, "Trevor realizes Gallagher illegally targeted his employer and locks into sovereign defiance"),
        "",
        "Trevor slides the unsigned waiver and pen squarely back across marble.",
        "",
        "TREVOR O'MALLEY",
        "Keep your pen and tell your Scottsdale investor I am not for sale. My HR compliance lead is going to love hearing that a fourteen-hundred-dollar wellness club called her desk in violation of New York General Business Law Section Six-Oh-One while under an active Attorney General consumer-fraud inquiry! Roman, text Ms. Vargas I am walking into Twenty-Eight Liberty Street at three-thirty sharp with my full October Hearth receipt, my failed wrist score, and my HR director's voicemail log! "
        + sc("N", "rule_or_effect", "trg_s3_biometric_cancellation_trap", 50, {"activation_status": "firing", "intensity_level": "trevor_rejects_nda_and_files_formal_ny_ag_gbl_601_and_clause_9b_complaint_at_330pm"}, "Trevor rejects Gallagher's NDA and escalates Clause 9-B and HR harassment directly to NY AG Consumer Frauds", trigger_id="trg_s3_biometric_cancellation_trap", targets=["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"]),
        "",
        "Gallagher snatches his paper and walks straight out into Brooklyn slush.",
    ])
    b156 = {
        "turn_metadata": {
            "beat_id": 156,
            "scene_title": "The Actuary's Line",
            "location_id": "bedford_ave_coffee_counter_williamsburg",
            "in_world_timestamp": "2027-02-24T19:05:00Z",
            "in_world_day_label": "Wednesday, Feb 24, 2027 - 2:05 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h45m from Beat 155 (2027-02-24T16:20Z -> 19:05Z = Wed Feb 24, 2:05 PM EST).",
            "why_cut_here": "Cuts cleanly as Gallagher stalks out empty-handed, triggering Halvorsen's Wednesday-night Series A covenant crisis against Jonah Beckwith.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Brent Gallagher tries to bully Trevor's NDA signature via illegal HR pressure; Roman arms Trevor with NY GBL 601 and Celia Vargas's intake slot while respecting his free agency.",
                    "what_if_they_fail": "Trevor signs the gag, leaving Meridian zero live witnesses in both states.",
                    "why_now": "Four hours before Gallagher's 6:00 PM NDA cutoff and six hours before Halvorsen's Series A vote.",
                },
                "value_charge_flip": "brooklyn_witness: cornered_by_hr -> sovereign_ny_ag_complainant",
                "active_opposition_and_clock": "Brent Gallagher's illegal workplace-harassment squeeze collapsing right as Halvorsen's Series A coup timer approaches midnight.",
                "someone_behaves_badly": "Brent Gallagher aggressively invades Trevor's personal space at the coffee counter, admits contacting Trevor's HR compliance desk behind his back, and mocks Kyle's Scottsdale capitulation.",
            },
            "core_problem": "IS: Gallagher's overreach into Trevor's workplace crossed from sleek corporate wellness into raw coercion. SHOULD: When an adult gets real legal protection instead of empty pep talks, he can reclaim his own spine freely.",
            "pressure_and_dilemma": "Trevor's refusal detonates Halvorsen's Series A covenant against Jonah Beckwith while Roman races downtown for Miriam Cho's 4:40 PM California meet-and-confer.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Total communication blackout with Hannah holds 100% intact through 10:00 PM.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Zero contact with West 23rd Street; Trevor handles his own NY AG filing independently.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Gallagher's failed Brooklyn squeeze exposes Meridian to formal NY AG Consumer Frauds subpoena action.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Trevor rejects the NDA cleanly and takes Clause 9-B straight to Celia Vargas at 28 Liberty Street.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Trevor's October 29 Hearth cancellation timestamp enters NY AG evidence independently.",
                },
                {
                    "trigger_id": "trg_s3_menlo_repo_chilling_effect",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"],
                    "interaction_or_collision": "2 hours 35 minutes left until Miriam Cho's California meet-and-confer with Nikhil Rao.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Trevor's refusal breaks Jonah's last chance to satisfy Halvorsen's Wednesday evening silence demand, guaranteeing Halvorsen calls the Series A coup vote tonight.",
                },
            ],
            "who_knows_what": {
                "npc_trevor_omalley": {
                    "knows": ["Gallagher illegally contacted his employer HR desk under NY GBL 601", "Kyle signed in Scottsdale to save his truck", "NY AG Celia Vargas opened NY-CF-27-0884 and takes his complaint at 3:30 PM"],
                    "falsely_believes": ["Filing with NY AG today will swiftly force Meridian to drop Clause 9-B before March 1"],
                    "hides": ["Fierce satisfaction watching Gallagher stalk out holding an unsigned waiver"],
                    "must_not_know": ["About Hannah Cole's blackout or Alder's Menlo Park strike on Priya"],
                    "nested_tom": ["Trevor respects that Roman told him honestly Kyle signed and let him choose his own stand without pushing."],
                },
                "npc_brent_gallagher": {
                    "knows": ["Trevor rejected the NDA and is taking NY GBL 601 and Clause 9-B to NY AG Consumer Frauds at 3:30 PM", "Kyle's Scottsdale NDA is already locked"],
                    "falsely_believes": ["Blaming Jonah Beckwith's 'soft clinical review' tonight will still secure him Halvorsen's CEO appointment cleanly"],
                    "hides": ["Sudden sharp alarm that calling Trevor's HR desk left a documented voicemail trail for Celia Vargas"],
                    "must_not_know": ["That Pacific Monthly moved digital publication up to 10:00 PM tonight"],
                    "nested_tom": ["Gallagher realizes he has to spin this fast to Halvorsen before Jonah finds out about the HR call."],
                },
            },
            "cause_and_effect": "Beat 149 Celia Vargas's NY-CF-27-0884 card & Beat 154 Gallagher's HR overreach -> Because Roman exposes NY GBL 601 cleanly without pressuring Trevor, Trevor rejects Gallagher's NDA and files at 28 Liberty Street -> Triggers both NY AG document demands on Meridian's loft and Halvorsen's emergency 8:00 PM Series A coup vote.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_trevor_omalley",
                    "obvious_cliche_reaction": "Shove Gallagher physically or make a loud courtroom speech for the coffee shop.",
                    "original_chosen_reaction": "Clock Gallagher's illegal HR call with icy actuarial precision, realize the law is finally on his side, and slide the pen back across marble citing his HR director's voicemail log.",
                    "new_light_reframe": "Rewards authentic adult agency rather than hero-worshipping Roman.",
                    "voice_fingerprint_check": "Dry, grounded Greenpoint actuary voice ('pension firm pulls your badge', 'HR director's voicemail log').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Trevor reclaim his own spine cleanly after Kyle's painful morning compromise restores his belief in giving adults plain facts and full choice.",
                    "whole_life_pressure": "Must take the subway straight back to Chambers Street for 4:40 PM California meet-and-confer with Miriam, Dennis, Maya, and Nikhil Rao.",
                    "sensory_perceptions": {
                        "sight": "Gallagher's stiff back disappearing through steamed glass and Trevor pocketing Celia Vargas's card.",
                        "hearing": "The clean metallic tap of Gallagher's rollerball pen rolling across marble.",
                        "touch_and_kinesthetics": "Warm paper coffee cup grounding his cold hand.",
                        "smell": "Fresh roasted espresso and wet winter pavement.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Beat 45 nine Scottsdale men standing on their own feet without persuasion."],
                    "emotions": {
                        "surface_emotion": "razor_protective_command",
                        "hidden_underlying_emotion": "sharp_readiness_for_nikhil_rao_at_chambers_street",
                    },
                    "needs": ["Get downtown to Miriam Cho before 4:40 PM EST / 1:40 PM PST"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_trevor_omalley",
                    "entity_type": "human",
                    "unconscious_effects": "Discovering Gallagher called his employer behind his back snaps every ounce of lingering self-doubt.",
                    "whole_life_pressure": "Needs to call his HR director before walking into 28 Liberty Street at 3:30 PM.",
                    "sensory_perceptions": {
                        "sight": "The embossed New York state seal on Celia Vargas's card.",
                        "hearing": "Gallagher's hasty footsteps fading into Williamsburg slush.",
                        "touch_and_kinesthetics": "Steady fingers tucking the AG card into his wallet.",
                        "smell": "Espresso steam and cold air from the doorway.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Signing Meridian's tablet last November hoping he had finally found honest adult community."],
                    "emotions": {
                        "surface_emotion": "ice_cold_sovereign_defiance",
                        "hidden_underlying_emotion": "quiet_pride_reclaiming_his_own_name",
                    },
                    "needs": ["Brief his HR lead on NY GBL 601 and walk into 28 Liberty Street at 3:30 PM"],
                    "intentions": "Deliver his Hearth receipt, failed biometric dashboard, and HR voicemail log straight to Celia Vargas.",
                    "internal_monologue": "Calling my boss behind my back was the dumbest move Brent Gallagher could have made. Let's see what the Attorney General thinks of Clause Nine-B at three-thirty.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s156},
        "player_handoff": {
            "active_dilemma": "Trevor rejected Gallagher's NDA and is heading to NY AG Consumer Frauds at 3:30 PM, setting off Halvorsen's evening coup clock as Miriam Cho's 4:40 PM California meet-and-confer with Nikhil Rao approaches.",
            "prompt": "Join Miriam Cho, Dennis, and Maya on the recorded bridge with Nikhil Rao at 4:40 PM EST to spring FCC-ID-SLM-409.",
        },
    }
    beats.append((p156, b156))

    # =========================================================================
    # BEAT 157: Twenty Minutes to Menlo Park
    # (Wed Feb 24, 2027, 4:40 PM EST / 1:40 PM PST - Miriam Cho Law Office)
    # =========================================================================
    p157 = (
        "Two hours and thirty-five minutes later at Wednesday, February 24 at 4:40 PM EST (1:40 PM PST in California), I sit opposite Miriam Cho's oak desk at Chambers Street while Dennis and Maya join crisp on video from San Jose and Sutter and O'Brien partner Nikhil Rao connects on recorded audio from Menlo Park ahead of his five p.m. Pacific cutoff. "
        "Miriam's side conference room stays sealed behind frosted glass with zero overlap touching her separate client. "
        "Watching Maya upload the verified federal hardware exhibit and SHA-256 repository manifest directly onto the shared California meet-and-confer portal, I keep my tone utterly dry and point Rao straight at page nineteen: "
        "\"Check your Menlo Park portal before you spend another billable hour threatening a Sunnyvale acoustics lab, Mr. Rao. "
        "Maya just uploaded public Federal Communications Commission certification exhibit F-C-C-I-D-S-L-M-four-zero-nine, page nineteen, table four-B, where SignalLoom Telemetry published the unencrypted M-R-D-R-E-T cohort-handoff header in plain ASCII last November, paired with a verified SHA-256 manifest proving Dennis Chen's twenty twenty-five repository contains zero Alder Social Systems source code. "
        "Under California Section thirty-four-twenty-six, your trade-secret pretext on San Jose is dead. "
        "Confirm on Ms. Cho's tape right now that you are withdrawing your preservation demand against Mr. Chen and clearing Maya's April clients cleanly.\""
    )
    s157 = "\n".join([
        "INT. MIRIAM CHO LAW OFFICE, MANHATTAN - LATE AFTERNOON",
        "",
        "Dusk rain streaks high windows. MIRIAM CHO watches the shared portal beside Roman while MAYA (ON SCREEN), DENNIS (ON SCREEN), and NIKHIL RAO (V.O.) hold the recorded line.",
        "",
        "ROMAN",
        "Check your Menlo Park portal before you spend another billable hour threatening a Sunnyvale acoustics lab, Mr. Rao. Maya just uploaded public Federal Communications Commission certification exhibit F-C-C-I-D-S-L-M-four-zero-nine, page nineteen, table four-B, where SignalLoom Telemetry published the unencrypted M-R-D-R-E-T cohort-handoff header in plain ASCII last November, paired with a verified SHA-256 manifest proving Dennis Chen's twenty twenty-five repository contains zero Alder Social Systems source code. Under California Section thirty-four-twenty-six, your trade-secret pretext on San Jose is dead. Confirm on Ms. Cho's tape right now that you are withdrawing your preservation demand against Mr. Chen and clearing Maya's April clients cleanly. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "miriam_cho_manhattan_office", "emotional": "razor_protective_command -> cool_surgical_precision"}, "Roman and Maya deploy public FCC-ID-SLM-409 against Nikhil Rao on the recorded California bridge"),
        "",
        "MAYA (ON SCREEN)",
        "And for the record, Mr. Rao, both of my April Sunnyvale prospects already read page nineteen of that federal FCC filing this morning and put our twelve-thousand-dollar hardware contract back on schedule. Try running another back-channel diligence scare on my lab and my California counsel files a Section Seventeen-Two-Hundred unfair-competition claim before noon tomorrow. "
        + sc("M", "person_or_agent", "npc_maya", 50, {"emotional": "fierce_relieved_clarity -> grounded_victorious_steel", "knowledge_gained": "both_april_sunnyvale_leads_reconfirmed_12k_retainer_after_fcc_id_slm_409_proof"}, "Maya confirms her April Sunnyvale contracts are restored via public FCC proof"),
        "",
        "Three utterly quiet seconds pass on the California line. When Nikhil Rao speaks, his voice carries zero panic and lethal, silky calm.",
        "",
        "NIKHIL RAO (V.O.)",
        "Impressive engineering work, Ms. Maya, truly. Sutter and O'Brien hereby withdraws its California preservation demand against Mr. Chen effective immediately, with a formal non-target clearance PDF hitting Ms. Cho's inbox in five minutes. Keep your twenty twenty-five test repo untouched and enjoy your April contracts. "
        + sc("N", "rule_or_effect", "trg_s3_menlo_repo_chilling_effect", 75, {"activation_status": "expired", "intensity_level": "rao_withdraws_dennis_preservation_demand_and_clears_maya_april_leads_via_fcc_id_slm_409"}, "Public FCC-ID-SLM-409 defeats Rao's California repo squeeze, clearing Dennis and restoring Maya's April leads", trigger_id="trg_s3_menlo_repo_chilling_effect", targets=["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"]),
        "",
        "Miriam lifts her pen cleanly, only to freeze a fraction of a second as Rao continues without pausing.",
        "",
        "NIKHIL RAO (V.O.)",
        "Of course, proving M-R-D-R-E-T sat in an FCC appendix just solved our last internal puzzle in Menlo Park, Ms. Cho. Because whoever ran an authorized query against Retention Horizon Four's private scoring weights on February seventeenth at eleven-oh-four p.m. Pacific did not need a Bluetooth header; they needed an active Sunnyvale security badge that swiped out three hours before boarding an American Airlines flight to Columbia University, and then sat across a Broadway coffee counter from Mr. Halek at one-fifteen Saturday afternoon. At four p.m. Pacific today, Alder Social Systems is filing an amended federal civil complaint in Northern California naming Senior Engineer Priya Subramanian personally for two point four million dollars in misappropriated ranking IP. Good afternoon, Counselor. "
        + sc("W", "object", "obj_alder_california_subpoena", 75, {"spatial_location": "northern_district_california_federal_docket", "functional_or_digital_state": "amended_2_4m_federal_trade_secret_complaint_targeting_priya_subramanian_personally_filing_at_4pm_pst"}, "Nikhil Rao pivots instantaneously from Dennis to a $2.4M personal federal trade-secret strike against Priya Subramanian"),
        "",
        "The line clicks dead. Miriam stands sharply, gesturing Roman toward the corridor door while Dennis stares pale across the laptop screen.",
        "",
        "MIRIAM CHO",
        "Dennis and Maya are safe, Roman, and now you need to leave Chambers Street this instant so I can walk through that frosted door and prepare my separate client for a two-point-four-million-dollar federal complaint hitting San Jose in two hours! Go! "
        + sc("M", "person_or_agent", "npc_miriam_cho", 50, {"emotional": "sharp_alarmed_precision -> fierce_emergency_war_footing"}, "Miriam moves into full emergency defense behind her ethics wall as Rao targets Priya personally"),
    ])
    b157 = {
        "turn_metadata": {
            "beat_id": 157,
            "scene_title": "Twenty Minutes to Menlo Park",
            "location_id": "miriam_cho_manhattan_office",
            "in_world_timestamp": "2027-02-24T21:40:00Z",
            "in_world_day_label": "Wednesday, Feb 24, 2027 - 4:40 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances monotonically +2h35m from Beat 156 (2027-02-24T19:05Z -> 21:40Z = Wed Feb 24, 4:40 PM EST / 1:40 PM PST).",
            "why_cut_here": "Cuts cleanly on a chilling information reversal: FCC-ID-SLM-409 saves Dennis and Maya (expiring trg_s3_menlo_repo_chilling_effect), yet Rao pivots straight into a $2.4M personal federal complaint against Priya Subramanian.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Maya dismantle Rao's repo claim to clear San Jose; Rao concedes San Jose effortlessly only to launch a $2.4M federal strike straight at Priya Subramanian.",
                    "what_if_they_fail": "Priya faces personal financial annihilation in Northern California federal court within two hours.",
                    "why_now": "4:00 PM PST filing deadline is two hours and twenty minutes away.",
                },
                "value_charge_flip": "san_jose_victory: maya_and_dennis_cleared -> priya_targeted_for_2_4m_federal_suit",
                "active_opposition_and_clock": "Nikhil Rao filing a $2.4M personal federal trade-secret suit against Priya Subramanian at 4:00 PM PST + Halvorsen's 8:00 PM EST Meridian coup.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Beating a corporate pretext cleanly doesn't stop Silicon Valley; it only strips away the decoy and exposes the real target—Priya Subramanian. SHOULD: Saving one friend should not trigger the destruction of another.",
            "pressure_and_dilemma": "Dennis and Maya are finally safe, yet Roman's Saturday Broadway coffee stop just served as Rao's final circumstantial link against Priya—and Roman is legally barred from crossing Miriam's frosted glass.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Total communication blackout with Hannah remains unbroken through 10:00 PM.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Alder retaliates directly against Priya Subramanian ahead of tonight's 10:00 PM Pacific Monthly release.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Meridian's Brooklyn loft is simultaneously absorbing Celia Vargas's 3:30 PM NY AG filing.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Trevor's 3:30 PM NY AG Consumer Frauds filing is now live.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Rao explicitly links Roman's Saturday 1:15 PM Broadway meeting to Priya's 4:00 PM PST federal complaint, foreshadowing a third-party subpoena on Roman.",
                },
                {
                    "trigger_id": "trg_s3_menlo_repo_chilling_effect",
                    "status": "expired_explicitly",
                    "targets": ["pc_roman", "npc_dennis", "npc_maya", "npc_priya_subramanian", "npc_miriam_cho"],
                    "interaction_or_collision": "Explicitly resolved and retired as Rao withdraws Dennis's California preservation notice and Maya's April contracts reconfirm.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Halvorsen's evening Series A coup vote is closing in fast.",
                },
            ],
            "who_knows_what": {
                "npc_nikhil_rao": {
                    "knows": ["FCC-ID-SLM-409 clears Dennis's 2025 repo cleanly", "Priya Subramanian's badge swiped out three hours before flying to Columbia and she met Roman at 1:15 PM Saturday", "Alder files a $2.4M federal suit against Priya at 4:00 PM PST"],
                    "falsely_believes": ["Miriam Cho does not yet have a federal regulatory whistleblower filing stamped for Priya"],
                    "hides": ["That he already drafted a Northern California federal third-party witness subpoena for Roman Halek to serve Thursday morning"],
                    "must_not_know": ["That Pacific Monthly moved publication up to 10:00 PM EST tonight"],
                    "nested_tom": ["Rao expects Miriam Cho's sudden silence on the line to confirm Priya is already sitting right in her Chambers Street suite."],
                },
                "npc_dennis": {
                    "knows": ["His repo is cleared and Maya's $12k April Sunnyvale contract is back on schedule", "Alder is suing Priya Subramanian personally for $2.4M at 4:00 PM PST"],
                    "falsely_believes": ["Roman can somehow intervene directly to shield Priya tonight"],
                    "hides": ["Cold gut-punch guilt watching his former Sunnyvale colleague take the full federal blast instead of him"],
                    "must_not_know": ["Any details of Miriam's confidential defense strategy behind the frosted glass"],
                    "nested_tom": ["Dennis knows Maya is finally safe, yet hates watching Priya stand in the fire he barely walked out of."],
                },
            },
            "cause_and_effect": "Beat 152 FCC-ID-SLM-409 verification -> Because Maya clears San Jose completely, trg_s3_menlo_repo_chilling_effect expires cleanly yet Nikhil Rao pivots immediately to a $2.4M federal suit targeting Priya Subramanian personally -> Leaves Roman walking out into Brooklyn dusk right as Dr. Jonah Beckwith reaches his own breaking point.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nikhil_rao",
                    "obvious_cliche_reaction": "Sputter in defeat when Maya drops the FCC exhibit.",
                    "original_chosen_reaction": "Compliment Maya's engineering gracefully, withdraw Dennis's demand on the spot, and smoothly pivot straight to a $2.4M federal complaint naming Priya Subramanian personally.",
                    "new_light_reframe": "Turns a routine technical win into a chilling prestige-drama reversal.",
                    "voice_fingerprint_check": "Velvet-blade Silicon Valley litigator cadence ('Impressive engineering work, Ms. Maya, truly', 'just solved our last internal puzzle in Menlo Park').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Relief for Maya evaporates in three seconds flat as he hears Rao weaponize his own 1:15 PM Broadway meeting against Priya.",
                    "whole_life_pressure": "Phone vibrating in his coat pocket with an unlisted Williamsburg number—Dr. Jonah Beckwith asking for ten minutes alone on North Fifth Pier before 8:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Dennis's stunned face on laptop glass and Miriam turning swiftly toward her frosted side door.",
                        "hearing": "The dead click of Menlo Park disconnecting after naming $2.4 million.",
                        "touch_and_kinesthetics": "Cold brass doorknob as he exits Chambers Street without lingering.",
                        "smell": "Rain-damp coat wool and corridor plaster.",
                        "taste": "Bitter chill.",
                    },
                    "triggered_memories": ["Beat 138 warning Priya honestly beside a Morningside Heights coffee counter that whistleblowers never walk out cheap."],
                    "emotions": {
                        "surface_emotion": "cool_surgical_precision",
                        "hidden_underlying_emotion": "cold_dread_for_priya_facing_alder_alone_behind_glass",
                    },
                    "needs": ["Respect Miriam's wall cleanly and answer Jonah Beckwith's sudden 6:30 PM pier message"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s157},
        "player_handoff": {
            "active_dilemma": "FCC-ID-SLM-409 saved Dennis and restored Maya's $12k April leads, yet Nikhil Rao instantly pivoted to a $2.4M federal suit against Priya Subramanian—right as Dr. Jonah Beckwith texts urgently asking to meet alone on Williamsburg pier before 8:00 PM.",
            "prompt": "Meet Dr. Jonah Beckwith on the freezing Williamsburg waterfront pier at 6:30 PM to see what Halvorsen's coup just broke loose.",
        },
    }
    beats.append((p157, b157))

    # =========================================================================
    # BEAT 158: The Therapist's Ledger
    # (Wed Feb 24, 2027, 6:30 PM EST / 23:30 UTC - Williamsburg Waterfront Pier)
    # =========================================================================
    p158 = (
        "An hour and fifty minutes later at Wednesday, February 24 at 6:30 PM EST (23:30 UTC), biting East River wind sweeps the dark cedar benches of North Fifth Street Pier in Williamsburg opposite Manhattan's lit towers. "
        "Dr. Jonah Beckwith stands hunched inside his camel coat without a tea cup or an ounce of Sunday's smooth clinical poise, ninety minutes before Greg Halvorsen's emergency 8:00 PM Series A board vote after Celia Vargas's New York Attorney General document demand just hit Meridian's Williamsburg reception desk at four-fifteen. "
        "I stop four feet away with both bare hands dry in my coat pockets, refuse to soften the moment for a man who served Ray Mendoza a cease-and-desist three days ago, and cut straight through his frantic silence: "
        "\"Ninety minutes until Greg Halvorsen's eight o'clock Series A coup vote, Jonah, and two hours after New York Attorney General Consumer Frauds served your North Sixth Street desk on Trevor O'Malley's HR voicemail. "
        "You did not drag me back onto an icy pier in the dark to debate clinical harm reduction. "
        "Put whatever last-minute bargain you brought out here straight on the cedar, and before you ask me to save your corner office, ask yourself whether you actually want to rescue lonely men or just keep your name off the obituary.\""
    )
    s158 = "\n".join([
        "EXT. WILLIAMSBURG WATERFRONT PIER, BROOKLYN - NIGHT",
        "",
        "Manhattan glass glitters across black water. DR. JONAH BECKWITH paces taut inside his camel coat beside the wind-swept bench as Roman stops square in front of him.",
        "",
        "ROMAN",
        "Ninety minutes until Greg Halvorsen's eight o'clock Series A coup vote, Jonah, and two hours after New York Attorney General Consumer Frauds served your North Sixth Street desk on Trevor O'Malley's HR voicemail. You did not drag me back onto an icy pier in the dark to debate clinical harm reduction. Put whatever last-minute bargain you brought out here straight on the cedar, and before you ask me to save your corner office, ask yourself whether you actually want to rescue lonely men or just keep your name off the obituary. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "williamsburg_waterfront_pier", "emotional": "cool_surgical_precision -> stark_unsparing_candor"}, "Roman meets a cornered Jonah Beckwith on the freezing pier 90 minutes before Halvorsen's coup vote"),
        "",
        "JONAH BECKWITH",
        "Brent Gallagher called Trevor O'Malley's employer behind my back, Roman! I did not authorize a single word of that HR call, and now Greg Halvorsen called an eight p.m. preferred-shareholder vote blaming me for the Attorney General subpoena so he can hand Meridian straight to Brent before midnight! Listen to me for thirty seconds instead of lecturing: withdraw your March eighth municipal objection tomorrow morning and tell Trevor I am personally abolishing Clause Nine-B across all twelve cities at nine a.m. In exchange, I resign from Alder's hundred-twenty-thousand-dollar advisory board tonight, I fire Brent Gallagher before Greg gets his quorum, and Meridian actually becomes the ethical sanctuary I left Chicago to build! "
        + sc("M", "person_or_agent", "npc_jonah_beckwith", 50, {"location": "williamsburg_waterfront_pier", "emotional": "cornered_splintering_dread -> frantic_self_preserving_bargaining"}, "Jonah tries to cut a cosmetic backroom truce to save his CEO seat ahead of Halvorsen's 8 PM vote"),
        "",
        "Wind whips Jonah's collar open; his calm Chicago facade cracks completely into naked, desperate urgency.",
        "",
        "JONAH BECKWITH",
        "Don't just stand there silently, Halek! Do you have any idea what Greg Halvorsen and David Lindholm actually plan to turn Meridian into once they throw me out of that boardroom at eight o'clock?! If you let Brent Gallagher take my seat tonight, every man paying fourteen hundred a month gets fed straight into an automated corporate funnel you won't recognize by summer! Help me hold the chair tonight, Roman!",
        "",
        "Jonah steps a fraction closer, voice dropping sharp and bitter when Roman refuses to nod.",
        "",
        "JONAH BECKWITH",
        "Oh, I see that look in your eyes, Halek. You won't touch a clean truce unless I tear up Kyle's Scottsdale NDA, refund every locked member, and let Greg burn my entire ten-year equity stake to ash, will you? Fine! Keep your twelve folding chairs and watch what happens when Greg Halvorsen takes full control of Meridian at eight o'clock! Just remember tomorrow morning when Brent Gallagher opens a flagship five blocks from your precious roastery that you had a chance to deal with a therapist instead of a syndicate! "
        + sc("N", "rule_or_effect", "trg_s3_investor_revolt_buyout_trap", 50, {"activation_status": "firing", "intensity_level": "roman_rejects_jonah_cosmetic_truce_locking_halvorsen_8pm_series_a_coup"}, "Roman refuses Jonah's backroom PR truce, sealing Halvorsen's 8 PM Series A boardroom coup", trigger_id="trg_s3_investor_revolt_buyout_trap", targets=["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"]),
        "",
        "Jonah turns sharply off the cedar pier, striding dark into Williamsburg wind while Roman stays still facing the river.",
    ])
    b158 = {
        "turn_metadata": {
            "beat_id": 158,
            "scene_title": "The Therapist's Ledger",
            "location_id": "williamsburg_waterfront_pier",
            "in_world_timestamp": "2027-02-24T23:30:00Z",
            "in_world_day_label": "Wednesday, Feb 24, 2027 - 6:30 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 50 minutes",
            "calendar_check": "Advances monotonically +1h50m from Beat 157 (2027-02-24T21:40Z -> 23:30Z = Wed Feb 24, 6:30 PM EST).",
            "why_cut_here": "Cuts cleanly after Jonah accidentally hints at a far deeper Halvorsen-Lindholm plan for Meridian and storms off toward his 8:00 PM Series A slaughter when Roman refuses a cosmetic truce.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Jonah begs Roman for a backroom municipal truce to beat Halvorsen's 8 PM coup; Roman refuses to launder Halvorsen's franchise behind closed doors.",
                    "what_if_they_fail": "Halvorsen executes his 8 PM coup, installing Brent Gallagher and unleashing the hidden Alder-Meridian agenda.",
                    "why_now": "90 minutes before Halvorsen's 8:00 PM Series A investor vote and 3.5 hours before Pacific Monthly's 10:00 PM digital drop.",
                },
                "value_charge_flip": "jonah_bargain: desperate_truce -> irreversible_boardroom_collapse",
                "active_opposition_and_clock": "Halvorsen's 8:00 PM EST Series A coup vote + Pacific Monthly's 10:00 PM EST digital release.",
                "someone_behaves_badly": "Jonah Beckwith tries to buy his own CEO survival via a backroom municipal deal while leaving Kyle's NDA intact, then snarls bitterly at Roman's twelve chairs when Roman won't cut a dirty corner.",
            },
            "core_problem": "IS: Jonah wants Roman to rescue his corporate title without surrendering the investor structure that created Clause 9-B in the first place. SHOULD: Genuine repair requires clean public reckoning, not private power trades.",
            "pressure_and_dilemma": "Refusing Jonah's deal guarantees Brent Gallagher takes Meridian tonight—yet cutting a backroom truce would corrupt everything Roman built.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Total blackout with Hannah remains unbroken ahead of 10:00 PM.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Jonah's slip about 'Greg Halvorsen and David Lindholm' hints directly at an undisclosed deeper corporate link.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Jonah warns Brent Gallagher will expand aggressively straight at Ray Mendoza's Scottsdale block once Halvorsen installs him.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Celia Vargas's NY AG subpoena just hit Meridian's Williamsburg desk at 4:15 PM.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Jonah offers to resign his $120k Alder seat only as a bargaining chip to keep Halvorsen's CEO chair.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "With Roman refusing a backroom deal, Jonah walks straight into Halvorsen's 8:00 PM preferred-shareholder execution.",
                },
            ],
            "who_knows_what": {
                "npc_jonah_beckwith": {
                    "knows": ["NY AG Celia Vargas served Meridian's Brooklyn desk at 4:15 PM over Trevor's HR voicemail", "Halvorsen called an 8:00 PM Series A coup vote", "Roman flatly refused a cosmetic backroom truce"],
                    "falsely_believes": ["Walking into the 8:00 PM boardroom means either losing everything or watching Halvorsen bury him as the scapegoat"],
                    "hides": ["His personal unsigned copy of Alder Growth Ventures LLC's undisclosed $6M convertible silent-equity note inside Meridian"],
                    "must_not_know": ["That Pacific Monthly drops its front-page cover early at 10:00 PM tonight"],
                    "nested_tom": ["Jonah realizes Roman saw through his last bargaining chip, planting the exact seed that will drive Jonah to Miriam Cho's Chambers Street lobby after Halvorsen fires him."],
                },
            },
            "cause_and_effect": "Beat 156 Trevor's NY AG filing -> Because Celia Vargas serves Meridian's loft at 4:15 PM, Halvorsen calls an 8 PM coup vote and Jonah fails to buy a cosmetic truce from Roman -> Seals Jonah's midnight ouster and sets up his stunning Chambers Street arrival after Pacific Monthly drops at 10 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_jonah_beckwith",
                    "obvious_cliche_reaction": "Break down weeping and immediately hand over every corporate secret on the pier.",
                    "original_chosen_reaction": "Try one last shrewd, self-serving power trade to keep his CEO chair—then snarl bitterly when Roman won't play along, only realizing after Halvorsen actually axes him tonight that his only exit is Miriam Cho.",
                    "new_light_reframe": "Preserves psychological realism: proud men never flip until their own boardroom actually puts the knife in.",
                    "voice_fingerprint_check": "Unraveling clinical-executive desperation ('keeps my name off', 'before Greg gets his quorum', 'deal with a therapist instead of a syndicate').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Catching Jonah's slip about 'Greg Halvorsen and David Lindholm' triggers instant alarm—something far bigger than a $120k advisory seat sits inside Meridian's cap table.",
                    "whole_life_pressure": "Three and a half hours until Pacific Monthly's 10:00 PM digital drop; checking balance at $2,580 after extending his Greenpoint room one extra night.",
                    "sensory_perceptions": {
                        "sight": "Jonah's dark camel coat vanishing down the icy pier beneath sodium streetlamps.",
                        "hearing": "Black river water slapping against cold concrete pilings.",
                        "touch_and_kinesthetics": "Biting February wind numbing his ears.",
                        "smell": "Briny river cold and winter diesel.",
                        "taste": "Sharp cold air.",
                    },
                    "triggered_memories": ["Beat 142 standing on this exact pier listening to Jonah call Meridian 'harm reduction.'"],
                    "emotions": {
                        "surface_emotion": "stark_unsparing_candor",
                        "hidden_underlying_emotion": "sharp_suspicion_about_what_halvorsen_and_lindholm_are_hiding_in_meridian_cap_table",
                    },
                    "needs": ["Return to Greenpoint, watch 10:00 PM digital release cleanly, and brace for midnight fallout"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s158},
        "player_handoff": {
            "active_dilemma": "You rejected Jonah Beckwith's cosmetic truce, sending him straight into Greg Halvorsen's 8:00 PM Series A coup—while Jonah's slip about Halvorsen and David Lindholm hints at a hidden deeper tie.",
            "prompt": "Wait out the blackout back in your Greenpoint hotel room until Pacific Monthly's accelerated 10:00 PM digital cover hits the web.",
        },
    }
    beats.append((p158, b158))

    # =========================================================================
    # BEAT 159: The Midnight Proof Sheet
    # (Wed Feb 24, 2027, 10:15 PM EST / Thu 03:15 UTC - Greenpoint Hotel Room)
    # =========================================================================
    p159 = (
        "Three hours and forty-five minutes later at Wednesday, February 24 at 10:15 PM EST (Thursday 03:15 UTC), I sit quiet on the edge of my narrow Greenpoint hotel bed beside my zipped canvas duffel, checked in for tomorrow's four-fifteen p.m. economy flight back to Phoenix with liquid checking sitting at two thousand five hundred eighty dollars after paying one extra hundred-eight-dollar room night. "
        "On my open laptop screen, Pacific Monthly's accelerated digital front page glows crisp: 'THE LONELINESS FUNNEL: HOW SILICON VALLEY'S BIGGEST DATING APP FEEDS A FOURTEEN-HUNDRED-DOLLAR BROTHERHOOD CLUB,' carrying Hannah Cole and Samira Patel's joint byline and a rock-solid upfront transparency note. "
        "I tap speakerphone first on Ray Mendoza and Marcus calling upbeat from Scottsdale, and right as they finish, Miriam Cho's urgent Chambers Street line cuts through call waiting, keeping my tone flat and grounded with Arizona first: "
        "\"I am looking at the live front page right now, Ray, Marcus, zero corrections and zero leaks on either side of the wall, and my checking is down to twenty-five eighty with my Phoenix boarding pass already on my phone. "
        "Tell me straight how Scottsdale is reacting tonight and confirm Kyle's truck loan is clear before I jump onto Miriam Cho's urgent call waiting.\""
    )
    s159 = "\n".join([
        "INT. GREENPOINT HOTEL ROOM, BROOKLYN - NIGHT",
        "",
        "Laptop light glows across Roman's zipped duffel: THE LONELINESS FUNNEL, BY HANNAH COLE AND SAMIRA PATEL. RAY MENDOZA (V.O.) and MARCUS (V.O.) speak warm on speaker before MIRIAM CHO (V.O.) cuts urgent onto call waiting.",
        "",
        "ROMAN",
        "I am looking at the live front page right now, Ray, Marcus, zero corrections and zero leaks on either side of the wall, and my checking is down to twenty-five eighty with my Phoenix boarding pass already on my phone. Tell me straight how Scottsdale is reacting tonight and confirm Kyle's truck loan is clear before I jump onto Miriam Cho's urgent call waiting. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "greenpoint_hotel_room", "knowledge_gained": "paid_extra_108_greenpoint_night_checking_at_2580_pacific_monthly_loneliness_funnel_live_10pm"}, "Roman checks in for Phoenix flight at $2,580 checking as Pacific Monthly's joint cover drops live at 10 PM"),
        "",
        "RAY MENDOZA (V.O.)",
        "Twelve chairs are paid full for Tuesday night already, kid, and three local small-business owners down Scottsdale Road just emailed asking who owns Meridian's lease after reading Hannah and Samira's piece. Oh, and Kyle stopped by the alley door an hour ago carrying a bag of tacos; Mesa Credit Union cleared his truck paperwork clean for Friday, and he asked quiet if there's a folding chair open for him next Tuesday. Told him the door's unlocked. "
        + sc("W", "object", "obj_published_feature_s3", 75, {"spatial_location": "pacific_monthly_front_page_live", "functional_or_digital_state": "the_loneliness_funnel_published_10pm_joint_byline_hannah_cole_and_samira_patel_with_transparency_note"}, "Pacific Monthly publishes 'The Loneliness Funnel' live at 10 PM EST under joint byline"),
        "",
        "MARCUS (V.O.)",
        "Get on Miriam's line right now, Roman, because something huge just moved on the East Coast after that headline went live. Safe flight home tomorrow, partner.",
        "",
        "Scottsdale clicks off. Roman switches cleanly to Miriam Cho; her voice comes through razor-tight over late Chambers Street office hum.",
        "",
        "MIRIAM CHO (V.O.)",
        "Do not pack away your charcoal suit yet, Roman, because two bombs just dropped since nine-thirty. First, Nikhil Rao filed Alder's two-point-four-million-dollar Northern California federal trade-secret complaint naming Priya Subramanian personally twenty minutes ago; my California co-counsel and I already stamped her federal whistleblower defense response, keeping your wall completely separate. "
        + sc("M", "person_or_agent", "npc_priya_subramanian", 50, {"emotional": "sharp_unsentimental_appraisal -> braced_under_2_4m_federal_suit", "knowledge_gained": "alder_filed_2_4m_personal_federal_trade_secret_complaint_in_northern_california"}, "Alder files its $2.4M federal trade-secret suit targeting Priya Subramanian personally"),
        "",
        "MIRIAM CHO (V.O.)",
        "Second, stop breathing and listen to who just walked past my Chambers Street night guard ten minutes ago with his own personal corporate counsel after getting fired at an emergency Series A board meeting: Doctor Jonah Beckwith. He refused to talk over an open phone line, he says Greg Halvorsen just handed Meridian to Brent Gallagher, and he claims he is carrying an unsigned financial document that changes the entire ownership map of Alder and Meridian. Be in my main conference room at eight-forty a.m. sharp before your afternoon flight, strictly on the record. "
        + sc("N", "rule_or_effect", "trg_s3_investor_revolt_buyout_trap", 50, {"activation_status": "firing", "intensity_level": "halvorsen_ousted_jonah_beckwith_installing_gallagher_as_jonah_seeks_miriam_cho_at_chambers_street"}, "Halvorsen executes the midnight coup ousting Jonah Beckwith, driving Jonah to Miriam Cho's office with a smoking-gun ownership document", trigger_id="trg_s3_investor_revolt_buyout_trap", targets=["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"]),
    ])
    b159 = {
        "turn_metadata": {
            "beat_id": 159,
            "scene_title": "The Midnight Proof Sheet",
            "location_id": "greenpoint_hotel_room",
            "in_world_timestamp": "2027-02-25T03:15:00Z",
            "in_world_day_label": "Wednesday, Feb 24, 2027 - 10:15 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h45m from Beat 158 (2027-02-24T23:30Z -> 2027-02-25T03:15Z = Wed Feb 24, 10:15 PM EST).",
            "why_cut_here": "Cuts cleanly on a breathless pre-midpoint hook: Pacific Monthly's cover drops cleanly, Kyle's truck is safe, Alder just sued Priya for $2.4M, and freshly ousted Jonah Beckwith just showed up at Miriam Cho's office.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to fly back to Scottsdale clean on $2,580 checking; Miriam summons him at 8:40 AM because newly ousted Jonah Beckwith claims to hold a hidden Alder-Meridian ownership bomb.",
                    "what_if_they_fail": "Roman boards his 4:15 PM Phoenix flight blind while Halvorsen, Lindholm, and Gallagher execute a nationwide counterstrike.",
                    "why_now": "Ten hours until 8:40 AM Chambers Street meeting ahead of Roman's 4:15 PM LGA departure.",
                },
                "value_charge_flip": "apparent_wrap_up: published_front_page -> looming_midpoint_detonation",
                "active_opposition_and_clock": "Priya's live $2.4M federal suit + Halvorsen's freshly installed CEO Brent Gallagher + 8:40 AM Chambers Street reckoning.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning a front-page story only accelerated the corporate coup behind closed doors and escalated Silicon Valley's federal retaliation. SHOULD: Getting the truth in print is the midpoint, not the finish line.",
            "pressure_and_dilemma": "Roman is down to $2,580 in checking with a booked flight back to twelve honest chairs, yet whatever Jonah Beckwith brought to Chambers Street threatens to pull every coast back into the furnace.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "10:00 PM digital drop formally lifts the pre-publication blackout, yet the standing Season 3 Firewall Protocol remains active.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "'The Loneliness Funnel' is live online; Alder just filed its $2.4M federal suit against Priya Subramanian simultaneously.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Ray's twelve chairs stay full and Kyle returns freely, while Brent Gallagher just seized Meridian's CEO seat.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "NY AG Consumer Frauds inquiry NY-CF-27-0884 remains live on Trevor's filing.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Jonah's promised unsigned financial document points to an ownership link far bigger than Seat Four.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Halvorsen executed the Series A coup tonight, removing Jonah and installing Brent Gallagher.",
                },
            ],
            "who_knows_what": {
                "npc_ray_mendoza": {
                    "knows": ["'The Loneliness Funnel' just published live", "Kyle cleared his Friday truck loan and asked to return to Tuesday's twelve chairs", "Roman is down to $2,580"],
                    "falsely_believes": ["Meridian is retreating quietly in Scottsdale after tonight's headline"],
                    "hides": ["Quiet warmth seeing Kyle bring tacos back to the alley door with his dignity intact"],
                    "must_not_know": ["That Brent Gallagher is about to announce a Scottsdale flagship expansion five blocks from Ray's roastery tomorrow morning"],
                    "nested_tom": ["Ray assumes Roman is boarding his 4:15 PM plane cleanly tomorrow afternoon."],
                },
                "npc_miriam_cho": {
                    "knows": ["Alder filed a $2.4M federal trade-secret suit against Priya Subramanian", "Halvorsen fired Jonah Beckwith tonight and installed Brent Gallagher", "Jonah claims to hold an unsigned ownership document linking Alder and Meridian"],
                    "falsely_believes": ["Roman is still legally insulated as a non-party witness outside Northern California federal court"],
                    "hides": ["Fierce alertness preparing for an explosive 8:40 AM conference while keeping Priya's ethics wall concrete"],
                    "must_not_know": ["That Nikhil Rao's Manhattan process server is already scheduled to hit her lobby at 8:45 AM with a federal subpoena naming Roman Halek personally"],
                    "nested_tom": ["Miriam knows Jonah wouldn't walk into Chambers Street with personal counsel unless Halvorsen tried to pin everything on him."],
                },
            },
            "cause_and_effect": "Beat 158 Jonah's failed truce -> Because Halvorsen executes the Series A coup tonight right as 'The Loneliness Funnel' drops at 10 PM and Alder sues Priya for $2.4M, freshly fired Jonah Beckwith shows up at Miriam Cho's office -> Sets up Beat 160's seismic Season 3 Midpoint Reversal.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Deliver a triumphant victory speech declaring Meridian defeated forever.",
                    "original_chosen_reaction": "Focus simply on twelve paid Tuesday seats and Kyle stopping by the alley door with tacos and an unlocked folding chair.",
                    "new_light_reframe": "Anchors the show's human core right before Beat 160's corporate hammer drops.",
                    "voice_fingerprint_check": "Grounded Scottsdale roaster warmth ('carrying a bag of tacos', 'Told him the door's unlocked').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Kyle walked back to Ray's alley door carrying tacos feels worth every freezing Brooklyn mile—right before Miriam's news reminds him the real fight just shifted upward.",
                    "whole_life_pressure": "$2,580 liquid checking balance; 4:15 PM LGA-to-PHX flight tomorrow; Stripe still frozen until March 1.",
                    "sensory_perceptions": {
                        "sight": "Bright blue Pacific Monthly headline reflecting across his zipped canvas duffel.",
                        "hearing": "Ray's warm gruff chuckle replaced instantly by Miriam's crisp midnight urgency.",
                        "touch_and_kinesthetics": "Cool metal laptop rim resting on his knees.",
                        "smell": "Clean hotel linen and winter steam.",
                        "taste": "Plain tap water.",
                    },
                    "triggered_memories": ["Beat 122 Ray cutting the brass padlock and keeping twelve honest chairs open."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_vigilance",
                        "hidden_underlying_emotion": "taut_anticipation_for_840am_chambers_street_revelation",
                    },
                    "needs": ["Put on his charcoal suit at dawn and hear Jonah Beckwith out on Miriam's record at 8:40 AM"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s159},
        "player_handoff": {
            "active_dilemma": "'The Loneliness Funnel' is live online and Kyle's truck is clear, yet Alder just sued Priya Subramanian for $2.4M and freshly fired Jonah Beckwith is waiting at Chambers Street with an explosive ownership document.",
            "prompt": "Walk into Miriam Cho's Chambers Street office at 8:40 AM Thursday before your afternoon flight and uncover the truth behind Alder and Meridian.",
        },
    }
    beats.append((p159, b159))

    # =========================================================================
    # BEAT 160: Season 3 Midpoint Reversal: The Boardroom Coup & The Subpoena
    # (Thu Feb 25, 2027, 8:40 AM EST / 13:40 UTC - Miriam Cho Law Office)
    # =========================================================================
    p160 = (
        "Ten hours and twenty-five minutes later at Thursday, February 25, 2027 at 8:40 AM EST (13:40 UTC), seven hours before my economy flight home to Phoenix on two thousand five hundred eighty dollars in checking, I sit opposite Miriam Cho's oak desk at Chambers Street while her frosted side-room door stays sealed completely shut. "
        "Across from us sits a hollowed, gray-faced Dr. Jonah Beckwith in a wrinkled wool coat beside his own personal counsel, gripping an unsigned blue-tabbed corporate financing term sheet while Miriam's wall monitor runs live morning business news covering Pacific Monthly's explosive front page. "
        "Before Jonah can dress up why he walked through Miriam's door twelve hours after snarling at me on an icy pier, I keep my ringless left hand flat on the oak and demand the unvarnished truth straight onto Miriam's tape: "
        "\"Skip the apology speech, Jonah, because twelve hours ago on North Fifth Pier you warned me what Greg Halvorsen and David Lindholm were building only after you couldn't buy my silence. "
        "Halvorsen stripped your CEO title at midnight and handed twelve cities to Brent Gallagher. "
        "Slide that blue-tabbed document flat across Miriam's desk right now, put your real reason for coming here straight on the record, and tell us what Alder Social Systems actually owns inside Meridian Brotherhood Collective.\""
    )
    s160 = "\n".join([
        "INT. MIRIAM CHO LAW OFFICE, MANHATTAN - MORNING",
        "",
        "Gray morning glare hits oak. DR. JONAH BECKWITH slides a blue-tabbed term sheet toward Roman and MIRIAM CHO as a live press bulletin flashes across the wall monitor.",
        "",
        "ROMAN",
        "Skip the apology speech, Jonah, because twelve hours ago on North Fifth Pier you warned me what Greg Halvorsen and David Lindholm were building only after you couldn't buy my silence. Halvorsen stripped your CEO title at midnight and handed twelve cities to Brent Gallagher. Slide that blue-tabbed document flat across Miriam's desk right now, put your real reason for coming here straight on the record, and tell us what Alder Social Systems actually owns inside Meridian Brotherhood Collective. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "miriam_cho_manhattan_office", "emotional": "steady_grounded_vigilance -> stark_midpoint_shock"}, "Roman confronts newly ousted Jonah Beckwith at Chambers Street as the Season 3 Midpoint Reversal detonates"),
        "",
        "JONAH BECKWITH",
        "Halvorsen didn't just fire me at midnight, Roman; his lawyers drafted a morning press release blaming me as a 'rogue clinical co-founder' for Clause Nine-B so they can keep their real merger alive! Read section two of that unsigned term sheet: Alder Social Systems' corporate venture arm, Alder Growth Ventures LLC, quietly holds an undisclosed six-million-dollar convertible silent-equity note inside Meridian Brotherhood Collective! David Lindholm and Greg Halvorsen weren't merely trading ad clicks; they built a closed vertical loop to acquire Meridian outright once twelve cities hit renewal scale, and Brent Gallagher just became Interim CEO to force it through! "
        + sc("W", "object", "obj_alder_meridian_convertible_note", 100, {"spatial_location": "miriam_cho_oak_desk", "functional_or_digital_state": "unsigned_6m_alder_growth_ventures_convertible_silent_equity_note_exposing_secret_alder_meridian_merger_plan"}, "Jonah Beckwith exposes Alder Growth Ventures LLC's secret $6M convertible silent-equity note inside Meridian"),
        "",
        "Miriam lifts the blue-tabbed sheet sharply as her reception buzzer chimes and a courier drops a thick federal service packet squarely before Roman.",
        "",
        "MIRIAM CHO",
        "Wait a second, Roman, do not touch your boarding pass! Read the federal caption that process server just handed you from Sutter and O'Brien LLP: Northern District of California third-party witness subpoena naming Roman Halek personally, citing Saturday's Morningside Heights coffee-shop still to compel your deposition and full phone records in San Jose next Tuesday morning under threat of contempt! Nikhil Rao just dragged you personally across three thousand miles on twenty-five hundred eighty dollars in checking! "
        + sc("W", "object", "obj_roman_california_subpoena", 100, {"spatial_location": "miriam_cho_oak_desk_and_roman_hands", "functional_or_digital_state": "northern_district_california_federal_witness_subpoena_served_personally_on_roman_citing_morningside_heights_still_return_tuesday_march_2"}, "Nikhil Rao serves Roman personally with a Northern California federal witness subpoena returnable Tuesday March 2"),
        "",
        "Behind Miriam, the silent wall monitor switches to a live breaking press bulletin scrolling HANNAH COLE and SAMIRA PATEL's public alert.",
        "",
        "MIRIAM CHO",
        "And look up at the screen behind me, Roman! Alder Social Systems' CEO just served Pacific Monthly a forty-eight-hour formal retraction demand attacking Hannah's transparency note, while Interim CEO Brent Gallagher and Greg Halvorsen filed an emergency March first Brooklyn permit re-hearing AND announced a brand-new Scottsdale Meridian flagship opening five blocks from Ray Mendoza's roastery! You didn't freeze them, Roman. You just walked straight into a six-million-dollar corporate merger with a federal subpoena in your pocket, twenty-five eighty in your bank account, and four days until San Jose! "
        + sc("N", "rule_or_effect", "trg_s3_retention_board_overlap", 100, {"activation_status": "firing", "intensity_level": "season_3_midpoint_reversal_6m_alder_meridian_note_exposed_roman_subpoenaed_to_california_gallagher_named_ceo"}, "Season 3 Midpoint Reversal locks irreversible multi-coast stakes across Manhattan, San Jose, Brooklyn, and Scottsdale", trigger_id="trg_s3_retention_board_overlap", targets=["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"]),
        "",
        "CUT TO BLACK.",
    ])
    b160 = {
        "turn_metadata": {
            "beat_id": 160,
            "scene_title": "Season 3 Midpoint Reversal: The Boardroom Coup & The Subpoena",
            "location_id": "miriam_cho_manhattan_office",
            "in_world_timestamp": "2027-02-25T13:40:00Z",
            "in_world_day_label": "Thursday, Feb 25, 2027 - 8:40 AM EST",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 25 minutes",
            "calendar_check": "Advances monotonically +10h25m from Beat 159 (2027-02-25T03:15Z -> 13:40Z = Thu Feb 25, 8:40 AM EST).",
            "why_cut_here": "Delivers the shattering Season 3 Midpoint Reversal & Cliffhanger locking irreversible multi-front stakes heading into Chunk 13 (Beats 161-176).",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Jonah wants survival and revenge after Halvorsen's coup by exposing Alder Growth Ventures' secret $6M convertible note; Nikhil Rao, Halvorsen, and new CEO Brent Gallagher simultaneously strike Roman, Priya, Pacific Monthly, and Ray's Scottsdale block.",
                    "what_if_they_fail": "Roman's $2,580 balance is wiped out by a Tuesday San Jose subpoena, Priya gets crushed by a $2.4M suit, Pacific Monthly faces a 48-hour retraction squeeze, and Gallagher's flagship swallows Scottsdale.",
                    "why_now": "Seven hours before Roman's Phoenix flight, four days before Tuesday March 2 San Jose deposition, and 48 hours on Alder's retraction demand.",
                },
                "value_charge_flip": "season_3_midpoint: apparent_press_victory -> catastrophic_corporate_counterstrike",
                "active_opposition_and_clock": "Alder Growth Ventures $6M silent merger + Interim CEO Brent Gallagher's March 1 Brooklyn/Scottsdale blitz + Roman's Tuesday March 2 Northern California federal subpoena + Alder's 48-hour retraction demand.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: What looked like a $120k advisory overlap was actually an undisclosed $6 million vertical corporate merger between Alder Social Systems and Meridian, and fighting it just put a federal witness subpoena directly into Roman's hands on $2,580 checking. SHOULD: Exposing the hidden $6M cap table cleanly without breaching a single ethics wall is now the only way to survive across four jurisdictions.",
            "pressure_and_dilemma": "Cancel or keep the 4:15 PM Phoenix flight, protect Priya's $2.4M defense and Roman's own California subpoena on $2,580 liquid cash, hold Hannah's firewall spotless through Alder's 48-hour retraction threat, and prove Jonah's unsigned $6M term sheet independently.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Alder's 48-hour retraction demand attacks Hannah's transparency note directly while Roman cannot pass Jonah's unsigned $6M note across the editorial wall.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Alder's CEO hits Pacific Monthly with a 48-hour retraction ultimatum as Priya faces a $2.4M federal suit and Roman gets subpoenaed to San Jose.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Interim CEO Brent Gallagher announces an aggressive new Scottsdale Meridian flagship five blocks from Ray Mendoza's roastery plus an accelerated March 1 Brooklyn re-filing.",
                },
                {
                    "trigger_id": "trg_s3_biometric_cancellation_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_trevor_omalley", "npc_brent_gallagher"],
                    "interaction_or_collision": "Halvorsen scapegoats Jonah for Clause 9-B to insulate the $6M Alder-Meridian merger from Celia Vargas's NY-CF-27-0884 inquiry.",
                },
                {
                    "trigger_id": "trg_s3_retention_board_overlap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire", "npc_jonah_beckwith", "npc_priya_subramanian"],
                    "interaction_or_collision": "Peak Season 3 Midpoint Reversal: Alder Growth Ventures LLC's secret $6M convertible note proves vertical integration across every front.",
                },
                {
                    "trigger_id": "trg_s3_investor_revolt_buyout_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_jonah_beckwith", "npc_greg_halvorsen", "npc_brent_gallagher", "npc_trevor_omalley", "npc_kyle"],
                    "interaction_or_collision": "Coup executed cleanly at midnight: Jonah ousted, Brent Gallagher named Interim CEO, driving Jonah straight into Miriam Cho's office with the unsigned $6M cap-table bomb.",
                },
            ],
            "who_knows_what": {
                "npc_jonah_beckwith": {
                    "knows": ["Halvorsen ousted him at midnight and named Brent Gallagher Interim CEO", "Alder Growth Ventures LLC holds an undisclosed $6M convertible silent-equity note inside Meridian", "Halvorsen plans to scapegoat him publicly for Clause 9-B"],
                    "falsely_believes": ["Handing Miriam Cho the unsigned term sheet alone is enough to break Halvorsen and Lindholm quickly"],
                    "hides": ["Deep humiliation realizing Roman's Beat 133 and Beat 151 warnings about Halvorsen's leash were right down to the hour"],
                    "must_not_know": ["That Priya Subramanian is Miriam Cho's separate whistleblower client behind the frosted side door"],
                    "nested_tom": ["Jonah sees Roman get hit with a Northern California federal subpoena live in the room and realizes Halvorsen and Lindholm are playing for total ruin."],
                },
                "npc_miriam_cho": {
                    "knows": ["Alder Growth Ventures LLC holds a hidden $6M convertible note inside Meridian", "Sutter & O'Brien just served Roman personally with a Tuesday March 2 California witness subpoena", "Alder hit Pacific Monthly with a 48-hour retraction demand and Gallagher announced a flagship five blocks from Ray's shop"],
                    "falsely_believes": ["Quashing Roman's California subpoena on undue burden will be routine before Tuesday"],
                    "hides": ["Intense litigator focus realizing how Jonah's $6M vertical-merger proof could unlock federal FTC/SEC scrutiny if independently authenticated"],
                    "must_not_know": ["How Claire Bennett and Hannah are responding inside West 23rd Street to Alder's 48-hour retraction demand"],
                    "nested_tom": ["Miriam knows Roman is down to $2,580 liquid cash and cannot let Nikhil Rao bleed him dry across two coasts."],
                },
            },
            "cause_and_effect": "Beat 159 Halvorsen's coup & Priya's $2.4M suit -> Because freshly ousted Jonah Beckwith exposes Alder Growth Ventures LLC's secret $6M convertible note right as Nikhil Rao serves Roman a Tuesday California subpoena and Gallagher launches a March 1 Brooklyn/Scottsdale blitz -> Locks a high-stakes irreversible Season 3 Midpoint Reversal for Chunk 13 (Beats 161-176).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_jonah_beckwith",
                    "obvious_cliche_reaction": "Deliver a tearful moral confession begging Roman's forgiveness.",
                    "original_chosen_reaction": "Arrive gray-faced strictly out of survival after Halvorsen brands him a 'rogue clinical co-founder' to protect a secret $6M Alder Growth Ventures merger.",
                    "new_light_reframe": "Elevates Season 3 into a grounded *Succession*-grade corporate-governance thriller where every turn runs on real cap-table incentives.",
                    "voice_fingerprint_check": "Sharply wound corporate-clinical bitterness ('rogue clinical co-founder', 'closed vertical loop', 'convertible silent-equity note').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Holding a federal Northern California witness subpoena beside a $6M vertical-merger term sheet on $2,580 in checking locks him straight into the sharpest midpoint crucible of all three seasons.",
                    "whole_life_pressure": "$2,580 checking, 4:15 PM Phoenix economy flight, Tuesday March 2 San Jose federal subpoena, and Brent Gallagher opening five blocks from Ray Mendoza's roastery.",
                    "sensory_perceptions": {
                        "sight": "The crisp federal seal on his subpoena, Jonah's blue-tabbed $6M term sheet, and Hannah's breaking retraction bulletin scrolling across glass.",
                        "hearing": "Miriam's crisp rapid legal cadence cutting through Chambers Street morning static.",
                        "touch_and_kinesthetics": "Heavy federal service packet cool against his ringless left palm.",
                        "smell": "Legal bond paper, rain-damp wool, and black coffee.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 60 refusing Halvorsen's $45,000 check; Beat 96 Rafael Solis's Season 2 Midpoint blitz."],
                    "emotions": {
                        "surface_emotion": "stark_midpoint_shock",
                        "hidden_underlying_emotion": "unshakeable_resolve_entering_season_3_act_iii",
                    },
                    "needs": ["End of Season 3 Act II (Chunk 12) - ready for Chunk 13 (Beats 161-176)"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s160},
        "player_handoff": {
            "active_dilemma": "SEASON 3 MIDPOINT REVERSAL (Beat 160): Freshly ousted Jonah Beckwith just exposed Alder Growth Ventures LLC's secret $6M convertible silent-equity note inside Meridian (proving a planned vertical Alder-Meridian merger under Halvorsen, David Lindholm, and new Interim CEO Brent Gallagher), Nikhil Rao just served YOU personally with a Tuesday March 2 Northern California federal witness subpoena citing Saturday's Morningside Heights photo on your last $2,580 checking balance, Priya faces a $2.4M federal suit, Alder hit Pacific Monthly with a 48-hour retraction demand, and Gallagher announced an accelerated March 1 Brooklyn permit filing plus a new Scottsdale flagship five blocks from Ray Mendoza's roastery.",
            "prompt": "Season 3 Act III Launchpad (Chunk 13 - Beats 161-176): Authenticate Alder Growth Ventures' secret $6M convertible note without breaching Miriam Cho's Priya ethics wall or Pacific Monthly's firewall, survive Nikhil Rao's Tuesday March 2 California subpoena on $2,580 checking, protect Ray Mendoza's Scottsdale block from Interim CEO Brent Gallagher, and counter Alder's 48-hour retraction blitz.",
        },
    }
    beats.append((p160, b160))

    return beats


CHUNK_12_ARC_SUMMARY = {
    "chunk_index": 12,
    "beat_range": "145-160",
    "timespan": "2027-02-22T22:25:00Z -> 2027-02-25T13:40:00Z",
    "summary": (
        "Minutes after freezing Meridian's Williamsburg permit, Roman confronted Greg Halvorsen and Alder VP David Lindholm on North Sixth as Menlo Park partner Nikhil Rao served Dennis Chen a California CCP 2020 preservation demand (`trg_s3_menlo_repo_chilling_effect`) that paused Maya's $12k April Sunnyvale retainer right after her $15k Q1 loss. "
        "While Brent Gallagher deployed synchronized Wednesday 6 PM NDA buyout waivers in Scottsdale and Brooklyn, Miriam Cho kept her frosted-glass Priya screen intact and armed Roman with NY AG Consumer Frauds inquiry NY-CF-27-0884 (Celia Vargas) plus public FCC-ID-SLM-409 proving MRD-RET's Bluetooth header was non-secret ASCII. "
        "Alder ambushed West 23rd Street with a Saturday Morningside Heights photo, forcing Ombudsman Ruth Alvarez to clear Hannah factually while splitting Meridian's byline to Samira Patel under blackout ahead of an accelerated 10 PM digital drop ('The Loneliness Funnel'). "
        "After one Arthur-logged Greenpoint night, Kyle realistically signed Gallagher's NDA to save his Friday truck refinance while Trevor rejected Gallagher's illegal NY GBL 601 HR squeeze and filed with NY AG; FCC-ID-SLM-409 saved Dennis and Maya (retiring `trg_s3_menlo_repo_chilling_effect`), yet Rao pivoted to a $2.4M federal suit against Priya and served Roman personally a Tuesday March 2 California witness subpoena ($2,580 checking), just as Halvorsen's midnight Series A coup (`trg_s3_investor_revolt_buyout_trap`) installed Gallagher as Interim CEO and drove ousted Jonah Beckwith to Chambers Street exposing Alder Growth Ventures LLC's secret $6M convertible note inside Meridian."
    ),
}


def build_chunk_12_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct rich Season 3 Act II & Cross-Season (Beat 1->160) multi-hop, trigger-collision, and continuity QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_3_midpoint_reversal_chain",
            "target_entity": "obj_alder_meridian_convertible_note",
            "evidence_beats": [60, 133, 138, 144, 145, 151, 158, 159, 160],
            "question": "Trace the complete cross-season corporate ownership and boardroom coup chain culminating in Beat 160's Season 3 Midpoint Reversal across Scottsdale, Brooklyn, and Menlo Park.",
            "ground_truth": {
                "seed_origin_beats_60_133": "After Roman rejected Greg Halvorsen's $45,000 Scottsdale retreat check in Beat 60, Halvorsen's syndicate funded Meridian Brotherhood Collective with Dr. Jonah Beckwith.",
                "advisory_seat_to_vp_presence_beats_138_145": "Public Delaware records exposed Jonah Beckwith's $120,000/yr seat on Alder Social Systems' Behavioral Retention Advisory Board (Beat 138/144), and Alder VP David Lindholm stood directly beside Halvorsen outside Williamsburg Civic Hall (Beat 145).",
                "series_a_coup_beats_151_158_159": "Invoking $4.2M Series A preferred-equity covenants (`trg_s3_investor_revolt_buyout_trap`), Halvorsen demanded Kyle and Trevor be gagged under NDAs by Wednesday 6 PM; when Trevor rejected Brent Gallagher's illegal HR squeeze and Roman refused Jonah's cosmetic pier truce, Halvorsen ousted Jonah at midnight and named Brent Gallagher Interim CEO.",
                "midpoint_bomb_beat_160": "Freshly ousted Jonah Beckwith brought Miriam Cho an unsigned term sheet exposing Alder Growth Ventures LLC's undisclosed $6,000,000 convertible silent-equity note inside Meridian designed for a full vertical acquisition, right as Nikhil Rao served Roman personally with a Tuesday March 2 California witness subpoena.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "season_3_act_2_trigger_lifecycle_and_collision",
            "target_entity": "trg_s3_menlo_repo_chilling_effect",
            "evidence_beats": [122, 146, 147, 149, 152, 157],
            "question": "Explain how `trg_s3_menlo_repo_chilling_effect` was planted, how it collided with Maya's permanent Season 2 financial scar, how public federal hardware filings explicitly retired it in Beat 157, and what lethal counter-move Nikhil Rao executed immediately afterward.",
            "ground_truth": {
                "planting_and_s2_scar_beat_146": "Alder Menlo Park counsel Nikhil Rao served Dennis Chen a California CCP 2020 preservation demand on his 2025 Sunnyvale GitHub repo while an IP diligence inquiry paused Maya's $12,000 April Sunnyvale retainer right after her permanent $15,000 Q1 Palo Alto loss (Beat 122).",
                "public_record_resolution_beats_149_152_157": "Without breaching Miriam Cho's separate Priya Subramanian ethics screen, Miriam located SignalLoom's public November 2026 FCC filing (`FCC-ID-SLM-409`, page 19, table 4-B) documenting the unencrypted `MRD-RET` ASCII header; Maya paired it with a SHA-256 repo manifest under California Civil Code 3426, forcing Rao to withdraw Dennis's demand and restoring Maya's April contracts (`trg_s3_menlo_repo_chilling_effect` explicitly retired).",
                "lethal_pivot_beat_157_160": "Rao immediately pivoted from Dennis's cleared repo to filing a $2.4M federal trade-secret complaint directly naming Priya Subramanian (tracing her Feb 17 badge swipe and Columbia flight) and serving Roman personally a Tuesday March 2 Northern California witness subpoena citing Saturday's Morningside Heights coffee photo.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "divergent_adult_agency_scottsdale_vs_brooklyn",
            "target_entity": "trg_s3_biometric_cancellation_trap",
            "evidence_beats": [63, 134, 141, 148, 154, 156, 159],
            "question": "Compare the divergent adult choices of Kyle (Scottsdale) and Trevor O'Malley (Brooklyn) under Brent Gallagher's synchronized Wednesday 6:00 PM NDA buyout offers, and verify how Roman honored the hard invariants of `trg_s3_biometric_cancellation_trap`.",
            "ground_truth": {
                "kyle_pragmatic_waiver_beats_148_154_159": "Facing a Friday 2:00 PM Mesa Credit Union truck-refinance cutoff that collections would kill, Kyle signed Gallagher's $4,200 waiver and $10,000 liquidated-damages NDA at 5:55 AM MST Wednesday (Beat 154); Roman refused to shame him, preserving his seat at Ray's Tuesday circle, where Kyle returned freely with tacos after his truck loan cleared (Beat 159).",
                "trevor_ny_gbl_601_stand_beats_149_156": "When Gallagher illegally called Trevor's actuarial firm HR compliance desk behind his back, Roman provided NY AG Consumer Frauds Investigator Celia Vargas's official inquiry card (`NY-CF-27-0884`) and cited NY General Business Law 601 workplace harassment without coercing him; Trevor rejected Gallagher's NDA unsigned and filed formally at 28 Liberty Street at 3:30 PM (Beat 156).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "cross_season_callbacks_and_ombudsman_parallel",
            "target_entity": "npc_ruth_alvarez",
            "evidence_beats": [1, 47, 60, 61, 101, 109, 138, 150, 152, 155],
            "question": "Identify four concrete callbacks spanning Season 1 (Beats 1-64) and Season 2 (Beats 65-128) that directly shaped Season 3 Act II (Beats 145-160).",
            "ground_truth": {
                "ruth_alvarez_and_samira_patel_beats_47_101_150_155": "Alder's surveillance photo of Roman's 4m40s Saturday Morningside Heights stop echoed Rafael Solis's Season 2 7:20 AM Chambers Street leak (Beat 101), triggering Season 2 Ombudsman Ruth Alvarez to clear Hannah factually while bringing Season 1 reporter Samira Patel (Beat 47) onto a split Meridian co-byline.",
                "dennis_vegas_and_pioneer_tweeters_beats_1_61_152": "Refusing to surrender his SSH logs to Nikhil Rao, Dennis explicitly recalled Beat 1's barstool ('defusing luggage') and Beat 61's San Jose patio ('1978 Pioneer tweeters') to mark his permanent growth into Roman's peer.",
                "halvorsen_45k_check_beats_60_145": "Halvorsen and Roman directly invoked Beat 60's rejected $45,000 Scottsdale check outside Williamsburg Civic Hall before Halvorsen escalated into his Series A coup.",
                "maya_15k_q1_loss_beats_114_122_146": "Maya erupted bitterly at Roman in Beat 146 directly citing her permanent $15,000 Palo Alto Q1 loss from Bradford Keene before repairing trust via public FCC-ID-SLM-409 in Beat 152.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 4:04d}",
            "category": "season_3_act_2_financial_and_firewall_discipline",
            "target_entity": "pc_roman",
            "evidence_beats": [136, 137, 149, 150, 153, 155, 159, 160],
            "question": "Track Roman's exact liquid cash balance and firewall compliance across Season 3 Act II (Beats 145-160), proving zero windfalls and unbroken legal/editorial walls.",
            "ground_truth": {
                "cash_ledger": "Entered Beat 145 at $2,688 liquid checking (Stripe hold still unwinding until March 1); paying one extra $108 Greenpoint hotel night to stay cleanly separated through Thursday's flight reduced liquid checking strictly to $2,580 right as Nikhil Rao served a Tuesday March 2 California federal witness subpoena (Beat 160).",
                "dual_walls_preserved": "Miriam Cho's frosted-glass attorney-client screen between Priya Subramanian and Roman held 100% unbroken across Beats 147, 149, 157, and 160; Roman and Hannah honored Arthur Glick's pre-logged off-docket visit (Beat 153) and Claire Bennett's total pre-publication blackout through the 10:00 PM Wednesday release of 'The Loneliness Funnel' (Beats 155-159).",
            },
        },
    ]


SEASON_3_ACT_2_HANDOFF_PREAMBLE = """# Season 3 Act II Complete - Chunk 13 Handoff (Beats 161-176)

> **Season 3 Act II Complete (`Beats 145-160`, Cumulative `160` Beats, `2027-02-22T22:25:00Z` -> `2027-02-25T13:40:00Z`)**
> *The Velvet Routine - Season 3 Act II: The Menlo Park Preservation Notice & The Williamsburg Freeze* (`Chunk 12`, Beats `145-160`) resolved every Beat 144 cliffhanger with costly prestige-TV consequences and detonated an irreversible **Season 3 Midpoint Reversal** on **Thursday, Feb 25, 2027 at 8:40 AM EST** inside Miriam Cho's Chambers Street office (`Beat 160: "Season 3 Midpoint Reversal: The Boardroom Coup & The Subpoena"`). Roman sits at **`$2,580` liquid checking** (after an extra `$108` Greenpoint hotel night; Stripe hold unwinding March 1) with a **4:15 PM LGA->PHX flight** looming and a **Tuesday, March 2 Northern California federal witness subpoena** just slapped into his hand. **3 new grounded adult NPCs** are active (**David Lindholm 46**, **Nikhil Rao 42**, **Celia Vargas 38**), **`trg_s3_menlo_repo_chilling_effect`** was planted and cleanly retired via public FCC records, and **`trg_s3_investor_revolt_buyout_trap`** collided live with all 5 prior triggers into **6 active triggers** entering Season 3 Act III (`Chunk 13`, Beats `161-176`).

## Season 3 Act II Settled Continuity State (Beats 145-160)
1. **Menlo Park Squeeze, Maya's Fury & Public FCC Breakthrough (Beats 145-147, 149, 152, 157):** Outside Williamsburg Civic Hall, **Greg Halvorsen** and Alder VP **David Lindholm (46)** confirmed Menlo Park counsel **Nikhil Rao (42)** (Sutter & O'Brien LLP) served Dennis Chen a California CCP 2020 preservation demand due Wednesday 5 PM PST. An IP diligence inquiry immediately paused Maya's `$12,000` April Sunnyvale consulting lead right after her permanent `$15,000` Q1 loss, triggering raw unfiltered anger from Maya (Beat 146) and planting `trg_s3_menlo_repo_chilling_effect`. Rao dangled a clean non-target clearance letter for Maya in exchange for Dennis's Feb 16-19 SSH logs (which would unmask Priya Subramanian). Keeping her frosted-glass Priya ethics screen concrete, **Miriam Cho** located public November 2026 **`FCC-ID-SLM-409`** (page 19, table 4-B) documenting SignalLoom's unencrypted `MRD-RET` ASCII header. Pairing that public federal filing with a clean SHA-256 repo manifest under California Section 3426 restored Maya's April Sunnyvale contracts and forced Rao to withdraw Dennis's preservation demand (explicitly retiring `trg_s3_menlo_repo_chilling_effect` in Beat 157) -- **ONLY for Rao to pivot immediately to a `$2.4 million` Northern California federal trade-secret complaint naming Priya Subramanian personally!**
2. **Divergent Adult Agency in Scottsdale vs. Brooklyn & Halvorsen's Series A Coup (Beats 148, 151, 154, 156, 158):** **Brent Gallagher** dropped synchronized Wednesday 6 PM `$4,200` NDA buyout waivers on Kyle and Trevor. Honoring full adult agency without coercion, Roman absorbed the painful loss when **Kyle** signed Gallagher's `$10k` liquidated-damages NDA at 5:55 AM MST Wednesday to protect his Friday 2:00 PM Mesa Credit Union pickup refinance (clearing his loan and returning freely to Ray's alley door with tacos in Beat 159). In Brooklyn, however, Gallagher crossed into illegal workplace debt harassment (`NY GBL 601`) by calling **Trevor O'Malley's** actuarial firm HR desk behind his back; armed by Roman with NY AG Consumer Frauds Investigator **Celia Vargas's** active inquiry card (`NY-CF-27-0884`), Trevor pushed Gallagher's NDA straight back unsigned and filed formally at 28 Liberty Street at 3:30 PM (Beat 156). Having already revealed his `$4.2M` Series A preferred-equity covenant ultimatum (`trg_s3_investor_revolt_buyout_trap`, Beat 151), Greg Halvorsen called an emergency 8:00 PM board vote; after Roman rejected Jonah Beckwith's desperate cosmetic truce on Williamsburg pier (Beat 158), Halvorsen executed the midnight coup, ousted Jonah, and installed **Brent Gallagher as Interim CEO**.
3. **The Morningside Heights Ambush, Ombudsman Split & Earned Intimacy (Beats 150, 153, 155, 159):** Alder's lawyers ambushed Pacific Monthly's board chair with a surveillance still of Roman's 4-minute-40-second Saturday Broadway coffee stop with Priya two hours after signing Rule Two. Following one Arthur-logged off-docket Greenpoint night (Beat 153 -> Beat 154 aftermath), independent Ombudsman **Ruth Alvarez (58)** verified Roman's receipt and **cleared Hannah factually of collusion** -- yet imposed a steep institutional split assigning **Samira Patel** (Season 1 callback) as co-byline over the Meridian Brooklyn half under a total communication blackout until Claire Bennett's accelerated **10:00 PM Wednesday digital release** of **"The Loneliness Funnel"** (live cleanly in Beat 159).
4. **Season 3 Midpoint Reversal Cliffhanger (Beat 160 - Thu Feb 25, 8:40 AM EST):**
   - **The Hidden `$6M` Vertical Merger:** Freshly ousted **Dr. Jonah Beckwith** arrived at Miriam Cho's office with personal counsel presenting an unsigned blue-tabbed term sheet proving **Alder Growth Ventures LLC** quietly holds an undisclosed **`$6,000,000` convertible silent-equity note** inside Meridian Brotherhood Collective to execute a full vertical acquisition under Halvorsen, David Lindholm, and new Interim CEO Brent Gallagher while scapegoating Jonah for Clause 9-B.
   - **Roman Subpoenaed Personally:** A Sutter & O'Brien process server served **Roman Halek** live in Miriam's lobby with a **Northern District of California federal third-party witness subpoena** returnable **Tuesday, March 2 in San Jose** (citing the Morningside Heights photo and demanding full phone records while Roman holds **`$2,580` checking**).
   - **Four-Front Counterstrike:** Alder's CEO served Pacific Monthly a **48-hour retraction demand** attacking Hannah's transparency note, while Interim CEO Brent Gallagher and Halvorsen filed an **emergency March 1 Brooklyn permit re-hearing** and announced a **new Scottsdale Meridian flagship five blocks from Ray Mendoza's roastery**.
5. **Active Conditional Triggers Entering Season 3 Act III (`6` Active, `0` Suppressed, `20` Retired):**
   - `trg_s2_bicoastal_firewall_pact` (`active` - blackout lifted post-10 PM drop, yet Alder's 48-hour retraction demand hits Hannah's transparency note directly)
   - `trg_s3_dating_app_algorithm_probe` (`active` - 'The Loneliness Funnel' live; Priya sued for `$2.4M`; Roman subpoenaed to San Jose for March 2; 48h retraction clock live)
   - `trg_s3_loneliness_franchise_audit` (`active` - Interim CEO Brent Gallagher announces March 1 Brooklyn re-hearing + Scottsdale flagship 5 blocks from Ray's roastery)
   - `trg_s3_biometric_cancellation_trap` (`active` - NY AG `NY-CF-27-0884` live on Trevor's filing & Gallagher's GBL 601 HR voicemail; Halvorsen scapegoating Jonah)
   - `trg_s3_retention_board_overlap` (`active` - escalated to `$6M` Alder Growth Ventures convertible silent-equity note inside Meridian)
   - `trg_s3_investor_revolt_buyout_trap` (`active` - midnight Series A coup executed; Jonah ousted & carrying unsigned `$6M` term sheet; Gallagher elevated to Interim CEO)
   - *(Retired in Chunk 12: `trg_s3_menlo_repo_chilling_effect` explicitly expired in Beat 157 via `FCC-ID-SLM-409`.)*

---

"""


def main() -> None:
    # Load reproducibly from Chunk 11 Season 3 Act I checkpoint (beat_count == 144).
    # Auto-rebuild via build_chunk_11.py if beat_count != 144 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 144:
            import build_chunk_11

            build_chunk_11.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_11

        build_chunk_11.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 144, f"Expected Chunk 11 checkpoint beat_count == 144, got {engine.beat_count}"

    beats = build_chunk_12_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 12 (Beats 145-160), got {len(beats)}"

    chunk12_visible_words = 0
    chunk12_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=145):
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
        chunk12_visible_words += rec["visible_words"]
        chunk12_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 160, f"Expected 160 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 160, f"Expected 160 beat_log entries, got {len(engine.beat_log)}"

    # Append ~140-word Season 3 Act II chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_12_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 160 beats, zero em-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("\u2014") == 0, (
        "FULL_SCREENPLAY.fountain still contains em-dashes"
    )

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07-12 multi-hop QA)
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    import build_chunk_06
    import build_chunk_07
    import build_chunk_08
    import build_chunk_09
    import build_chunk_10
    import build_chunk_11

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

    s3_c12_qa = build_chunk_12_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s3_c12_qa:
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
    )

    # Generate chunk_13_handoff.md (Season 3 Act III Launchpad: Beats 161-176)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=13,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_13_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_3_ACT_2_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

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
        "status": "CHUNK_12_SEASON_3_ACT_2_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk12_beats_added": 16,
        "chunk12_visible_words": chunk12_visible_words,
        "chunk12_words_with_notes": chunk12_words_with_notes,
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
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 12 (SEASON 3 ACT II) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
