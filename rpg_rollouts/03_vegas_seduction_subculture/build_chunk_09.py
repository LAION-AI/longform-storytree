#!/usr/bin/env python3
"""Build & Validate Chunk 9 - Season 2 Act III: 'The Ombudsman Hold & Las Vegas Show-Cause' (Beats 97-112) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 8 Season 2 Act II checkpoint (beat_count == 96)
- Auto-rebuilds via build_chunk_08.py if beat_count != 96 for 100% deterministic reproducibility
- Advances 16 sequential Season 2 Act III beats (Beats 97-112, Jan 19 - Jan 23, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Collides all active Season 2 triggers live and plants 2 intricate new conditional triggers:
  `trg_s2_burner_tip_attribution` (Beat 102) and `trg_s2_strip_server_freeze` (Beat 106)
- Introduces grounded adult institutional figures Ruth Alvarez (58, Pacific Monthly Ombudsman)
  and Lydia Castellanos (52, Nevada Gaming Counsel for Coral Gables Hospitality Ventures)
- Weaves concrete Season 1 distant callbacks (Beats 17-24 & 58-59 Las Vegas Annex / VIP card / Sahara diner,
  Beat 21 corridor-photo probation shadow, Beat 33 Victor Delgado, Beats 49-51 Bradford Keene Scottsdale trap,
  Beat 60 Ray Mendoza / Halvorsen stand, Beat 64 walnut bar closure)
- Includes 1 earned consensual adult sensual sequence (Beat 110, 50% non-graphic soft-erotic literary prose /
  50% crisp HBO fade-to-black) cutting directly into Beat 111 desert-dawn psychological reckoning
- Delivers an irreversible Season 2 Act III Cliffhanger (Beat 112) launching the Season 2 Finale (Chunk 10)
- Appends ~140-word Chunk 09 chronicle summary to engine.arc_summaries
- Saves world_state.json & beats.jsonl (112 cumulative beats)
- Regenerates FULL_SCREENPLAY.fountain (all 112 beats, 0 em-dashes), benchmark_qa.jsonl (auto +
  Season 1 + Chunk 07 + Chunk 08 + Chunk 09 multi-hop/trigger-collision/distant-callback QA), and
  chunk_10_handoff.md (Season 2 Finale Launchpad: Beats 113-128)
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


def build_chunk_09_beats() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 97: Hook / Immediate Payoff - The Forty-Six-Hour Board
    # (Tue Jan 19, 2027, 12:45 PM MST / 2:45 PM EST / 19:45 UTC - Scottsdale Roastery)
    # =========================================================================
    p97 = (
        "Twenty-three minutes later at 12:45 PM MST (2:45 PM EST), I walk straight back into Ray Mendoza's sun-bright Scottsdale roastery, lay my printed Exhibit 4-C packet beside Maya's TLS certificate trace on the scarred oak table, and open Miriam Cho's recorded legal bridge with NY AG Chief Marcus Levin dialing in from 28 Liberty Street. "
        "Ray leans against the espresso bar listening with folded arms while I put every live clock and Valeria's Las Vegas show-cause message squarely on the table without hedging a dollar: "
        "\"Skip the condolences on The Media Ledger smear, Miriam, Marcus. "
        "Claire Bennett froze Hannah's byline under a seventy-two-hour ombudsman hold, Wilmington moved to depose her Thursday afternoon, my checking balance is four thousand one hundred dollars with Stripe locked for ninety days, and Ray's roastery sits on an eleven-day eviction fuse. "
        "Valeria just confirmed Nevada Gaming Control Deputy Director Nadia Osei will open a public show-cause hearing Thursday at ten a.m. in Las Vegas targeting Coral Gables's three-hundred-million-dollar February refinancing if I bring Maya's Strip server trace under my own sworn name. "
        "Marcus, tell me cleanly whether that Strip TLS proof gives New York back its emergency jurisdiction, and Miriam, tell me how we keep Ray's doors open while I drive up Highway Ninety-Three at dawn.\""
    )
    s97 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - DAY",
        "",
        "Afternoon glare crosses twelve stacked folding chairs. RAY MENDOZA listens by the grinder as MIRIAM CHO (V.O.) and MARCUS LEVIN (V.O.) crackle over speakerphone.",
        "",
        "ROMAN",
        f"Skip the condolences on The Media Ledger smear, Miriam, Marcus. Claire Bennett froze Hannah's byline under a seventy-two-hour ombudsman hold, Wilmington moved to depose her Thursday afternoon, my checking balance is four thousand one hundred dollars with Stripe locked for ninety days, and Ray's roastery sits on an eleven-day eviction fuse. Valeria just confirmed Nevada Gaming Control Deputy Director Nadia Osei will open a public show-cause hearing Thursday at ten a.m. in Las Vegas targeting Coral Gables's three-hundred-million-dollar February refinancing if I bring Maya's Strip server trace under my own sworn name. Marcus, tell me cleanly whether that Strip TLS proof gives New York back its emergency jurisdiction, and Miriam, tell me how we keep Ray's doors open while I drive up Highway Ninety-Three at dawn. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'scottsdale_roastery_studio', 'emotional': 'stark_midpoint_crucible -> crisp_operational_command'}, 'Roman commits immediately to testifying under his own sworn name in Las Vegas Thursday morning')}",
        "",
        "MARCUS LEVIN (V.O.)",
        f"Slow down before you draft my press release, Mr. Halek. Your engineer's TLS trace is real, and yes, catching Cayman Aurelia pinging licensed Strip hotel Wi-Fi blows Rafael Solis's offshore alibi wide open. Still, I run a state consumer bureau in Lower Manhattan, not a charity rescue squad for Arizona landlords or magazine reporters. I cannot subpoena a Nevada hotel router by Thursday morning, so unless you put that trace into Nadia Osei's sworn public record yourself, my emergency docket stays dead on Friday. {sc('M', 'person_or_agent', 'npc_marcus_levin', 50, {'emotional': 'grim_outmaneuvered_frustration -> blunt_transactional_focus', 'knowledge_gained': 'verified_maya_tls_trace_reopens_us_jurisdiction_if_sworn_in_nevada'}, 'Marcus Levin refuses sentimental promises while confirming sworn Nevada filing revives NY AG leverage')}",
        "",
        "MIRIAM CHO (V.O.)",
        f"Marcus is giving you the unvarnished math, Roman, so listen carefully. If you drive to Las Vegas tomorrow morning and testify under oath Thursday, I will file an emergency Arizona commercial-bad-faith notice tying Sonoran Palm straight to Solis's Camelback suite so Ray buys breathing room past February first. The catch is authenticating those Strip packets before Nevada Gaming Control: Nadia Osei will not freeze three hundred million dollars on a San Jose engineer's printout alone without an insider who built Aurelia's heartbeat schema. {sc('W', 'object', 'obj_aurelia_gateway_trace', 50, {'spatial_location': 'ny_ag_supplemental_docket_and_vegas_hearing_binder', 'functional_or_digital_state': 'logged_for_ny_ag_jurisdiction_pending_sworn_nevada_insider_authentication'}, 'Miriam Cho flags that Nadia Osei needs insider authentication of Maya TLS trace')}",
        "",
        "Ray sets a fresh paper cup of black drip coffee squarely beside Roman's keys.",
        "",
        "RAY MENDOZA",
        "You hear your lawyer, kid? Stop looking over your shoulder at my storefront lease. Call the audio engineer in New York right now and find out if she has the stomach to stand beside you in Las Vegas.",
        "",
        "MARCUS LEVIN (V.O.)",
        "And Halek? Keep every word strictly off West Twenty-Third Street until Friday's ombudsman clears. One private text to Hannah Cole hands Solis both dockets at once.",
    ])
    b97 = {
        "turn_metadata": {
            "beat_id": 97,
            "scene_title": "The Forty-Six-Hour Board",
            "location_id": "loc_scottsdale_roastery",
            "in_world_timestamp": "2027-01-19T19:45:00Z",
            "in_world_day_label": "Tuesday, Jan 19, 2027 | 12:45 PM MST / 2:45 PM EST (19:45 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "23 minutes",
            "calendar_check": "Advances monotonically +23m from Beat 96 (2027-01-19T19:22:00Z) to 2027-01-19T19:45:00Z (12:45 PM MST).",
            "why_cut_here": "Pays off Beat 96's midpoint cliffhanger immediately with stark institutional realism: Levin refuses to play savior, confirming Roman must personally return to Las Vegas AND needs Camila Duarte to authenticate Aurelia's schema under oath.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants NY AG backing and an Arizona lease shield while driving to Las Vegas; Levin insists Roman earn US jurisdiction by putting sworn Strip proof on Nevada's docket first.",
                    "what_if_they_fail": "NY AG emergency enforcement dies Friday, Ray's roastery faces eviction, and Solis breezes through Nevada Gaming Control.",
                    "why_now": "45 hours before Nadia Osei's Thursday 10:00 AM Las Vegas show-cause hearing.",
                },
                "value_charge_flip": "Act III strategic opening: stunned by Beat 96 ambush -> sharp, costly Vegas counter-offensive requiring Camila Duarte's insider testimony",
                "active_opposition_and_clock": "45 hours to Thursday 10 AM Las Vegas show-cause; 72-hour Pacific Monthly ombudsman hold; 11-day Scottsdale lease cure; $4,100 checking balance.",
                "someone_behaves_badly": "Marcus Levin cuts bluntly across Roman's urgency, reminding him state prosecutors do not run charity rescue squads for strip-mall landlords or magazine reporters.",
            },
            "core_problem": "IS: Maya's TLS trace is potent, yet Nadia Osei will not freeze $300M without insider authentication of Aurelia's heartbeat schema. SHOULD: Drive back to Las Vegas cleanly and ask Camila Duarte honestly without guilting her.",
            "pressure_and_dilemma": "Asking Camila to authenticate Aurelia's logs publicly in Las Vegas destroys her Friday $24,000 bonus release right before her mother's Feb 1 Quincy rehab bill.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Aurelia's Strip hotel Wi-Fi handshake is the exact U.S. jurisdictional tether both Levin and Nadia Osei require.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Zero private calls to Manhattan; Roman routes everything strictly through legal and regulatory channels.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Levin reinforces Glick's hard warning: one private text during the 72-hour ombudsman hold sinks both dockets.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Paragraph 7 Friday 5 PM deadline ticks directly against Thursday's Las Vegas hearing.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Hannah fights the ombudsman audit and Thursday Wilmington deposition completely siloed from Roman's Vegas play.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Miriam's Arizona bad-faith notice buys Ray breathing room only if Roman triggers Nevada NRS 463 jurisdiction Thursday.",
                },
            ],
            "who_knows_what": {
                "npc_marcus_levin": {
                    "knows": ["Maya's TLS trace ties Cayman Aurelia back to licensed Las Vegas Strip hotel servers", "Nadia Osei offered a Thursday 10 AM show-cause hearing under Roman's sworn name", "Hannah Cole is under a 72-hour ombudsman hold"],
                    "falsely_believes": ["Solis's IT crew has not yet noticed the exposed Strip Wi-Fi certificate chain"],
                    "hides": ["Quiet professional eagerness to hit Sloane, Park & Heller back hard if Nevada opens the door"],
                    "must_not_know": ["That Victor Delgado is heading toward Las Vegas after his firing"],
                    "nested_tom": ["Levin believes Roman needed blunt institutional reality instead of polite encouragement."],
                },
                "npc_miriam_cho": {
                    "knows": ["Roman has $4,100 cash and plans to drive US-93 to Las Vegas tomorrow dawn", "Nadia Osei needs insider authentication from Camila Duarte to lock a $300M freeze"],
                    "falsely_believes": ["Camila's Boston pro-bono clinic tie will make her decision easy"],
                    "hides": ["Real strain juggling Delaware, Arizona, and Nevada filings simultaneously on a shoestring retainer"],
                    "must_not_know": ["That Wilmington is already tracing Camila's 9:30 AM Jan 14 anonymous burner tip"],
                    "nested_tom": ["Miriam believes Ray Mendoza's calm steadiness kept Roman from hesitating."],
                },
            },
            "cause_and_effect": "Beat 96 Valeria's Thursday show-cause text -> Because Marcus Levin confirms New York stays stalled unless Roman proves Strip server ties under oath in Nevada, Miriam flags Camila Duarte as the essential insider witness -> Forces Roman to call Camila immediately without hiding the cost to her Quincy rehab bill.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcus_levin",
                    "obvious_cliche_reaction": "Cheerfully promise federal SWAT raids and full legal protection for all of Roman's friends.",
                    "original_chosen_reaction": "Deliver dry, unsentimental prosecutor realism refusing to run a charity rescue while naming the exact Nevada threshold needed to reopen his docket.",
                    "new_light_reframe": "Grounds Act III in authentic institutional friction where every inch of leverage must be earned.",
                    "voice_fingerprint_check": "Blunt Lower Manhattan bureau chief ('charity rescue squad', 'subpoena a Nevada hotel router', 'stays dead on Friday').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Returning to Las Vegas under his own name feels like stepping back into a burnt theater, yet stripped of every old trick.",
                    "whole_life_pressure": "$4,100 checking balance; driving 5 hours up US-93 instead of buying a last-minute plane ticket; Ray's 11-day lease clock.",
                    "sensory_perceptions": {
                        "sight": "Bright noon dust drifting past twelve folded chairs and Ray's calm lined face.",
                        "hearing": "Levin's clipped New York cadence echoing off brick walls.",
                        "touch_and_kinesthetics": "Warm paper coffee cup beside cool car keys.",
                        "smell": "Fresh dark roast espresso and warm oak.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Beat 58 walking out of the Las Vegas Gaming Control Annex thinking Nevada was behind him."],
                    "emotions": {
                        "surface_emotion": "crisp_operational_command",
                        "hidden_underlying_emotion": "heavy_awareness_of_what_asking_camila_to_testify_will_cost_her_mother",
                    },
                    "needs": ["Call Camila Duarte straight with Miriam Cho and lay the Quincy rehab arithmetic honestly on the line"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Twelve years of honest neighborhood work refuse to bend for a corporate resort shell.",
                    "whole_life_pressure": "Afternoon green-bean delivery invoice due at 3:00 PM; eleven days left on Sonoran Palm's cure notice.",
                    "sensory_perceptions": {
                        "sight": "Roman's steady ringless hands flat on the binder.",
                        "hearing": "Espresso steamer hissing softly behind the counter.",
                        "touch_and_kinesthetics": "Warm ceramic mug handle against calloused fingers.",
                        "smell": "Roasted Colombian beans and dry Arizona heat.",
                        "taste": "Plain espresso.",
                    },
                    "triggered_memories": ["Beat 60 watching Roman turn down Greg Halvorsen's $45,000 check right across this counter."],
                    "emotions": {
                        "surface_emotion": "steady_unbought_resolve",
                        "hidden_underlying_emotion": "quiet_worry_over_whether_arizona_courts_move_fast_enough_before_february_first",
                    },
                    "needs": ["Keep his afternoon roaster schedule running while giving Roman clean room to fight in Vegas"],
                    "intentions": "Pour Roman black coffee and step back toward the roaster drum.",
                    "internal_monologue": "New York prosecutor sounds like every city official I ever met: help yourself first, then maybe they'll sign a sheet. Fine. Let's see if the engineer in Manhattan has backbone.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Channeling Beat 21's old sting into ice-cold methodical thoroughness.",
                    "whole_life_pressure": "Turning over every January MetroCard tap, Tribeca receipt, and raw notebook scan to Ombudsman Ruth Alvarez by 4:00 PM EST.",
                    "sensory_perceptions": {
                        "sight": "Red stamped audit folders stacked neat across West 23rd Street Conference Room B.",
                        "hearing": "Arthur Glick arguing with a Delaware clerk over Thursday's deposition time.",
                        "touch_and_kinesthetics": "Crisp paper tabs under her thumb.",
                        "smell": "Laser toner and stale office coffee.",
                        "taste": "Mint gum.",
                    },
                    "triggered_memories": ["Beat 21 accepting six-month probation in Vegas so Dennis stayed safe."],
                    "emotions": {
                        "surface_emotion": "cold_methodical_defiance",
                        "hidden_underlying_emotion": "quiet_wonder_about_what_roman_is_doing_in_scottsdale_right_now",
                    },
                    "needs": ["Hand Ruth Alvarez an airtight January audit packet before 4:00 PM EST"],
                    "intentions": "Number every receipt cleanly and keep zero personal calls on her log.",
                    "internal_monologue": "Every single subway swipe, every receipt, every memo Arthur signed. Let Ruth Alvarez read all of it with a magnifying glass.",
                    "offscreen_activity": "Submits her complete January receipts, Tribeca dinner log, and notebook timestamps to Pacific Monthly Ombudsman Ruth Alvarez on West 23rd Street.",
                },
            ],
        },
        "screenplay_beat": {"script": s97},
        "player_handoff": {
            "active_dilemma": "Marcus Levin confirms NY AG stays stalled unless you swear Maya's Strip server trace into Nevada's public docket Thursday, and Nadia Osei needs insider authentication from Camila Duarte.",
            "prompt": "Call Camila Duarte with Miriam Cho on the line at 3:10 PM MST (5:10 PM EST) and put the exact Nevada ask and Quincy rehab math honestly in front of her without guilting her.",
        },
    }
    beats.append((p97, b97))

    # =========================================================================
    # BEAT 98: Deepening Cost & Friction - The Quincy Math
    # (Tue Jan 19, 2027, 3:10 PM MST / 5:10 PM EST / 22:10 UTC - Scottsdale Roastery Video Call)
    # =========================================================================
    p98 = (
        "Two hours and twenty-five minutes later at 3:10 PM MST (5:10 PM EST), I sit alone in the back corner of the roastery on a video bridge linking Camila Duarte in her dim Midtown Manhattan hotel room with Miriam Cho at her desk. "
        "I skip every noble speech about public duty and lay the hard Las Vegas reality straight across the screen: "
        "\"I am not going to insult you with a pep talk, Camila. "
        "I am driving up Highway Ninety-Three to Las Vegas at dawn because Nevada Gaming Control Deputy Director Nadia Osei will open a public show-cause hearing Thursday at ten a.m. targeting Rafael Solis's three-hundred-million-dollar Strip refinancing. "
        "Maya's TLS trace ties Cayman Aurelia straight to Coral Gables's Strip hotel Wi-Fi servers, yet Nadia will not freeze three hundred million dollars without the engineer who built Aurelia's heartbeat schema authenticating those packets under oath. "
        "I know your mother's Quincy rehab bill hits February first and testifying blows up Solis's twenty-four-thousand-dollar Friday release, so tell me straight what your real survival math looks like before I ask you for one word.\""
    )
    s98 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE AFTERNOON",
        "",
        "Low desert sun slants across Roman's laptop. On split screen: CAMILA DUARTE sits beside a printed Quincy hospital invoice; MIRIAM CHO listens steadily.",
        "",
        "ROMAN",
        f"I am not going to insult you with a pep talk, Camila. I am driving up Highway Ninety-Three to Las Vegas at dawn because Nevada Gaming Control Deputy Director Nadia Osei will open a public show-cause hearing Thursday at ten a.m. targeting Rafael Solis's three-hundred-million-dollar Strip refinancing. Maya's TLS trace ties Cayman Aurelia straight to Coral Gables's Strip hotel Wi-Fi servers, yet Nadia will not freeze three hundred million dollars without the engineer who built Aurelia's heartbeat schema authenticating those packets under oath. I know your mother's Quincy rehab bill hits February first and testifying blows up Solis's twenty-four-thousand-dollar Friday release, so tell me straight what your real survival math looks like before I ask you for one word. {sc('W', 'person_or_agent', 'pc_roman', 25, {'emotional': 'crisp_operational_command -> candid_uncoercive_clarity'}, 'Roman lays out the Vegas testimony ask transparently without pressuring Camila')}",
        "",
        "Camila holds up the printed hospital invoice squarely toward her laptop lens.",
        "",
        "CAMILA DUARTE (ON SCREEN)",
        f"Eight thousand four hundred dollars due February first to South Shore Rehabilitation in Quincy, Halek, and my checking account dropped to two thousand nine hundred after paying January Manhattan hotel nights. Your checking balance is four grand, Stripe froze you out, and Bradford Keene named me in a one-point-two-million-dollar Delaware federal caption. So forgive me if I don't jump up and cheer because you found a Nevada gaming bureaucrat. If I fly to Las Vegas and Solis doesn't fold Thursday afternoon, who pays my Delaware lawyer on Monday morning? {sc('M', 'person_or_agent', 'npc_camila_duarte', 50, {'emotional': 'sharp_cornered_ultimatum -> fierce_financial_realism', 'knowledge_gained': 'quincy_rehab_invoice_8400_due_feb_1_against_2900_checking_balance'}, 'Camila confronts Roman bluntly with her $8,400 Quincy rehab invoice and $2,900 checking balance')}",
        "",
        "MIRIAM CHO (ON SCREEN)",
        f"I do not sell fairy tales, Camila, so hear the exact offer I secured thirty minutes ago. A Boston public-interest tech-whistleblower clinic agreed to cover pro hac vice Delaware defense coordination alongside my firm if you appear as a sworn technical witness before a state gaming regulator. That does not pay your mother's eight-thousand-four-hundred-dollar invoice tomorrow, and I will not lie that it does. It keeps Bradford Keene from burying you by default while putting Solis's three-hundred-million-dollar financing on the block. {sc('M', 'person_or_agent', 'npc_miriam_cho', 25, {'knowledge_gained': 'secured_boston_whistleblower_clinic_pro_hac_vice_delaware_coordination'}, 'Miriam Cho secures realistic pro-bono whistleblower clinic coordination without offering magical cash')}",
        "",
        "Camila sets the hospital invoice face-down beside her dark hotel lamp.",
        "",
        "CAMILA DUARTE (ON SCREEN)",
        f"At least neither of you lied about the cash. Send me Maya's raw packet captures tonight so I can verify whether Aurelia's heartbeat tags actually match my November schema. Give me until noon Pacific tomorrow to decide whether I buy an economy ticket to Las Vegas or cut my own deal in Wilmington. {sc('N', 'rule_or_effect', 'trg_s2_hospitality_chokehold', 50, {'activation_status': 'firing', 'intensity_level': 'camila_weighs_8400_quincy_rehab_invoice_against_vegas_testimony_until_wednesday_noon'}, 'Camila sets hard Wednesday noon decision deadline under real financial strain', trigger_id='trg_s2_hospitality_chokehold', targets=['pc_roman', 'npc_ray_mendoza', 'npc_dennis', 'npc_camila_duarte', 'npc_rafael_solis'])}",
    ])
    b98 = {
        "turn_metadata": {
            "beat_id": 98,
            "scene_title": "The Quincy Math",
            "location_id": "loc_scottsdale_roastery",
            "in_world_timestamp": "2027-01-19T22:10:00Z",
            "in_world_day_label": "Tuesday, Jan 19, 2027 | 3:10 PM MST / 5:10 PM EST (22:10 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h25m from Beat 97 (2027-01-19T19:45:00Z) to 2027-01-19T22:10:00Z (3:10 PM MST / 5:10 PM EST).",
            "why_cut_here": "Refuses cheap ally compliance: Camila holds up her real $8,400 South Shore Rehabilitation invoice against $2,900 checking, forcing Roman to earn her choice strictly on real engineering truth and adult autonomy.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Camila's sworn authentication of Maya's TLS trace in Las Vegas Thursday; Camila wants concrete legal-defense arithmetic before throwing away her $24,000 bonus.",
                    "what_if_they_fail": "Camila settles separately with Wilmington and Nadia Osei lacks an insider technical witness Thursday.",
                    "why_now": "Tuesday 5:10 PM EST; South Shore Rehabilitation's $8,400 bill just arrived with a Feb 1 due date.",
                },
                "value_charge_flip": "insider witness certainty: assumed ally -> genuinely contested until Wednesday noon Pacific",
                "active_opposition_and_clock": "Camila's Wednesday noon decision deadline; $8,400 Quincy rehab invoice due Feb 1; $1.2M Delaware federal caption.",
                "someone_behaves_badly": "Camila cuts sharply through Roman's Nevada plan with blunt financial hostility, refusing to play moral sidekick while holding up her mother's hospital invoice.",
            },
            "core_problem": "IS: Fighting a billionaire hospitality chair drains ordinary people's real bank accounts long before justice arrives. SHOULD: Respect Camila's full adult autonomy and hand her raw packets so she chooses with clear eyes.",
            "pressure_and_dilemma": "Drive to Las Vegas tomorrow morning without knowing for certain whether your essential insider witness will board a plane or cut her own Wilmington exit.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Camila demands raw packet captures to verify whether Aurelia reused her exact November heartbeat tags.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman keeps zero mention of Hannah's personal life out of the technical call.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Call remains strictly inside Miriam Cho's witness-coordination channel.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Solis's Friday $24,000 bonus carrot pulls hard against Camila's Boston medical obligations.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Hannah remains siloed in Manhattan compiling her ombudsman audit packet.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Quincy rehab math tests whether the chokehold breaks Camila before Thursday.",
                },
            ],
            "who_knows_what": {
                "npc_camila_duarte": {
                    "knows": ["Nadia Osei scheduled a Thursday 10 AM Las Vegas show-cause hearing", "A Boston tech-whistleblower clinic will back her Delaware defense pro hac vice if she testifies", "Her mother's South Shore Rehabilitation invoice is $8,400 due Feb 1 against $2,900 checking"],
                    "falsely_believes": ["Her 9:30 AM Jan 14 anonymous hash tip to Pacific Monthly remains completely untraceable"],
                    "hides": ["Quiet anger at Rafael Solis for stealing her Boston stroke-recovery code and now using her mother's rehab bill as leverage"],
                    "must_not_know": ["That Bradford Keene is already subpoenaing Brickell's outbound relay logs targeting her Midtown burner"],
                    "nested_tom": ["Camila believes Roman respected her far more by not promising fake money."],
                },
            },
            "cause_and_effect": "Beat 97 Miriam flags need for insider authentication -> Because Roman presents the Vegas ask with zero coercion, Camila exposes her $8,400 Quincy bill and demands raw packet captures before deciding by Wednesday noon -> Sends Roman into Tuesday night's Scottsdale workshop knowing he drives north tomorrow on uncertain ground.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camila_duarte",
                    "obvious_cliche_reaction": "Immediately agree to drop everything and fly to Las Vegas out of newfound heroic loyalty.",
                    "original_chosen_reaction": "Hold her mother's $8,400 Quincy hospital invoice directly up to the camera, expose the real checking-account gap, and demand raw packet evidence before committing.",
                    "new_light_reframe": "Honors People-Not-Puppets realism: allies have families, bills, and real survival thresholds.",
                    "voice_fingerprint_check": "Unsentimental Boston engineer voice ('South Shore Rehabilitation in Quincy', 'doesn't pay my Delaware lawyer', 'raw packet captures').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Refusing to manipulate Camila's guilt over her mother's bill feels harder than any old Vegas persuasion trick, yet completely necessary.",
                    "whole_life_pressure": "Tuesday 6:30 PM twelve-chair workshop starts in three hours; needs oil check and gas before 5:30 AM US-93 departure.",
                    "sensory_perceptions": {
                        "sight": "White hospital letterhead bright against Camila's dim Midtown hotel background.",
                        "hearing": "Roaster cooling tray clinking softly in the next room.",
                        "touch_and_kinesthetics": "Cool aluminum laptop palm rest.",
                        "smell": "Toasted coffee chaff and paper dust.",
                        "taste": "Dry espresso finish.",
                    },
                    "triggered_memories": ["Beat 37 wiring his own last $6,500 to Rafael Moura with zero NDA because real debts cost real money."],
                    "emotions": {
                        "surface_emotion": "candid_uncoercive_clarity",
                        "hidden_underlying_emotion": "respectful_tension_knowing_camila_choice_must_belong_entirely_to_her",
                    },
                    "needs": ["Send Maya's raw packet captures immediately and run tonight's honest twelve-chair workshop cleanly"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Zero panic on the surface; methodical risk-elimination beneath.",
                    "whole_life_pressure": "Private charter touching down at Henderson Executive Airport; 7:00 PM dinner with Strip mezzanine lenders.",
                    "sensory_perceptions": {
                        "sight": "Amber Mojave sunset tilting past his charter cabin window.",
                        "hearing": "Soft cabin hum and Lydia Castellanos's clipped voice over satellite phone.",
                        "touch_and_kinesthetics": "Chilled crystal glass balanced steady in his fingers.",
                        "smell": "Leather seats and subtle espresso.",
                        "taste": "Crisp mineral water.",
                    },
                    "triggered_memories": ["Twenty years of clean Nevada Gaming Control renewals won by controlling technical narratives before hearings start."],
                    "emotions": {
                        "surface_emotion": "patrician_calm_command",
                        "hidden_underlying_emotion": "cold_urgency_to_rotate_strip_certificates_before_sunrise_and_seal_thursday_docket",
                    },
                    "needs": ["Authorize 4:00 AM Strip Wi-Fi SSL certificate rotation and have Lydia Castellanos file an NRS 463.120 seal motion at 8:00 AM"],
                    "intentions": "Instruct Coral Gables IT ops to swap the Strip gateway certs overnight and finalize the Palisade vendor paper trail.",
                    "internal_monologue": "Halek brought a sharp packet trace to Camelback. Good. Let our Reno vendor agreement and an overnight certificate swap turn his trace into stale noise before Nadia Osei pours coffee.",
                    "offscreen_activity": "Lands in Las Vegas via private charter, directs Coral Gables IT to rotate Strip hotel Wi-Fi SSL certificates at 4:00 AM PST, and authorizes Lydia Castellanos to file an emergency NRS 463.120 motion to seal Thursday's hearing.",
                },
            ],
        },
        "screenplay_beat": {"script": s98},
        "player_handoff": {
            "active_dilemma": "Camila gave you until Wednesday noon Pacific while weighing her mother's $8,400 Quincy rehab invoice, and Tuesday night's twelve-chair Scottsdale workshop is wrapping up before your dawn drive to Las Vegas.",
            "prompt": "Stay after Tuesday night's 8:30 PM workshop with Ray Mendoza, Marcus, and Evan Prieto while packing your Exhibit 4-C binder for the 5:30 AM Highway 93 drive north.",
        },
    }
    beats.append((p98, b98))

    # =========================================================================
    # BEAT 99: Contrast Breath & Pinch Point - Twelve Chairs in the Dark
    # (Tue Jan 19, 2027, 8:30 PM MST / Wed 03:30 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p99 = (
        "Five hours and twenty minutes later at Tuesday, January 19 at 8:30 PM MST, the last of our twelve workshop chairs finishes filing out into cool desert night air, leaving Ray Mendoza, Marcus, and Evan Prieto helping me stack the metal folding chairs neatly against the brick wall. "
        "My canvas duffel and certified Exhibit 4-C binder rest beside the counter ready for my five-thirty a.m. drive up Highway Ninety-Three to Las Vegas. "
        "I zip the binder shut, look evenly across the room at three men whose real weeks sit directly inside Solis's blast radius, and refuse to sell them easy reassurance: "
        "\"Before I hit the highway at five-thirty tomorrow morning, hear the truth with zero varnish. "
        "Camila Duarte hasn't decided yet whether she's flying to Las Vegas, my checking account won't cover a single week of Delaware retainers, and Rafael Solis already landed on the Strip tonight with fifty-million-dollar lawyers waiting. "
        "Marcus, keep Thursday's workshop steady if I'm still stuck in Nevada; Ray, hand me whatever new paper Sonoran Palm taped to your glass this afternoon; and Evan, tell me honestly how Sunday dinner went with Diane before I leave.\""
    )
    s99 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - NIGHT",
        "",
        "Warm overhead bulbs shine on twelve stacked folding chairs. RAY MENDOZA lays a yellow inspection notice beside Roman's duffel as MARCUS and EVAN PRIETO stack the last seat.",
        "",
        "ROMAN",
        f"Before I hit the highway at five-thirty tomorrow morning, hear the truth with zero varnish. Camila Duarte hasn't decided yet whether she's flying to Las Vegas, my checking account won't cover a single week of Delaware retainers, and Rafael Solis already landed on the Strip tonight with fifty-million-dollar lawyers waiting. Marcus, keep Thursday's workshop steady if I'm still stuck in Nevada; Ray, hand me whatever new paper Sonoran Palm taped to your glass this afternoon; and Evan, tell me honestly how Sunday dinner went with Diane before I leave. {sc('W', 'person_or_agent', 'pc_roman', 25, {'emotional': 'candid_uncoercive_clarity -> grounded_quiet_gratitude'}, 'Roman shares unvarnished Vegas risk with his Scottsdale community before departing')}",
        "",
        "Evan smiles faintly, leaning a folded metal chair cleanly against the brick.",
        "",
        "EVAN",
        f"Diane and I went to a quiet Thai spot off Mill Avenue Sunday night, Roman. No memorized openers, no fake voice whispering in my ear at two in the morning. I spilled chili oil on my sleeve, laughed at myself instead of panicking, and we talked until they flipped the chairs up. Whatever that billionaire is selling in five luxury hotels, it doesn't touch a real Tuesday night with people who actually know your name. {sc('M', 'person_or_agent', 'npc_evan_prieto', 25, {'emotional': 'resolute_unashamed_agency -> grounded_quiet_joy'}, 'Evan embodies the unscalable craft of real human connection without gimmicks')}",
        "",
        "Ray taps the fresh yellow commercial notice flat on the wood.",
        "",
        "RAY MENDOZA",
        f"Good for you, Evan. Now here is Miami's afternoon valentine, Roman: Sonoran Palm's local property manager served a seventy-two-hour right-of-entry inspection notice for Friday morning at nine a.m. sharp to verify every seminar chair is cleared off my premises or they file forcible detainer immediately. Take my notarized twelve-year lease ledger to Las Vegas with you, kid. Show that gaming director how Coral Gables treats a sixty-two-year-old coffee roaster. {sc('W', 'object', 'obj_sonoran_palm_filing', 50, {'spatial_location': 'scottsdale_roastery_counter_and_vegas_binder', 'functional_or_digital_state': 'sonoran_palm_served_friday_9am_inspection_notice_threatening_immediate_forcible_detainer'}, 'Sonoran Palm escalates Scottsdale pressure with a Friday 9 AM inspection deadline')}",
        "",
        "MARCUS",
        f"And twelve guys just signed an attendance roster proving we meet as a plain neighborhood discussion group with zero commercial retail disturbance, Ray. Nobody in this strip mall filed one complaint against your roaster or these chairs in twelve years, and Evan's HVAC crew already offered to help haul boxes if a constable ever actually shows up. You drive safe up Ninety-Three at dawn, Roman, watch your mirrors past Hoover Dam, and let us hold this room clean until you get back. {sc('W', 'group_or_faction', 'grp_velvet_cohort', 25, {'cohesion': 'twelve_chairs_sign_neighborhood_roster_backing_ray_mendoza_against_eviction'}, 'Twelve Scottsdale students stand behind Ray Mendoza with signed neighborhood occupancy proof')}",
    ])
    b99 = {
        "turn_metadata": {
            "beat_id": 99,
            "scene_title": "Twelve Chairs in the Dark",
            "location_id": "loc_scottsdale_roastery",
            "in_world_timestamp": "2027-01-20T03:30:00Z",
            "in_world_day_label": "Tuesday, Jan 19, 2027 | 8:30 PM MST (2027-01-20 03:30 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 20 minutes",
            "calendar_check": "Advances monotonically +5h20m from Beat 98 (2027-01-19T22:10:00Z) to 2027-01-20T03:30:00Z (Tue 8:30 PM MST).",
            "why_cut_here": "Delivers a quiet, human contrast breath grounding the implicit theme (ordinary honest belonging vs. synthetic scale) while tightening Ray's Scottsdale eviction fuse with a Friday 9:00 AM inspection notice right before Roman leaves for Las Vegas.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants honest grounding with his Scottsdale people before driving to Vegas; Ray wants Roman to carry his notarized 12-year lease ledger straight into Nevada Gaming Control.",
                    "what_if_they_fail": "Sonoran Palm files forcible detainer Friday morning right as Solis's 5 PM deadline hits.",
                    "why_now": "Tuesday 8:30 PM MST, nine hours before Roman's 5:30 AM departure up Highway 93.",
                },
                "value_charge_flip": "Scottsdale anchor: under commercial threat -> deepened by genuine grassroots solidarity while Friday 9 AM inspection tightens the clock",
                "active_opposition_and_clock": "Sonoran Palm Friday 9:00 AM right-of-entry inspection notice; 5:30 AM Highway 93 drive to Las Vegas.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Sonoran Palm accelerated eviction pressure to a Friday 9:00 AM inspection. SHOULD: Carry concrete Scottsdale witness-retaliation proof straight into Nadia Osei's Nevada suitability docket.",
            "pressure_and_dilemma": "Leave the exact honest community he built in Scottsdale unprotected for seventy-two hours to fight Rafael Solis on the Las Vegas Strip.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Evan's awkward, real Sunday dinner with Diane highlights everything Velvet Live's synthetic script can never replicate.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman resists texting Hannah goodnight, preserving total firewall silence.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "72-hour ombudsman audit continues cleanly in Manhattan.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Paragraph 7 sits untouched in Miriam Cho's folder.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Hannah remains strictly siloed in Manhattan.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Sonoran Palm's Friday 9 AM inspection sharpens the Scottsdale prong while adding retaliatory-eviction evidence for Nevada Gaming Control.",
                },
            ],
            "who_knows_what": {
                "npc_evan_prieto": {
                    "knows": ["Roman is driving to Las Vegas at 5:30 AM to challenge Rafael Solis", "Sonoran Palm set a Friday 9 AM inspection on Ray's roastery"],
                    "falsely_believes": ["Showing Nevada Gaming Control Ray's 12-year lease ledger will stop the Scottsdale inspection immediately"],
                    "hides": ["Quiet gratitude that Roman never mocked him when he stormed into this room fifteen days ago"],
                    "must_not_know": ["About Hannah's Manhattan ombudsman hold or Camila Duarte's Quincy medical bills"],
                    "nested_tom": ["Evan believes Roman needed to hear one ordinary story about a real dinner going right before driving back to Vegas."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Sonoran Palm served a Friday 9 AM right-of-entry inspection notice", "Twelve students signed an attendance roster backing his storefront"],
                    "falsely_believes": ["Miriam Cho's Arizona bad-faith notice can block Friday's inspection automatically"],
                    "hides": ["Quiet fatigue at sixty-two fighting corporate property lawyers after roasting beans all day"],
                    "must_not_know": ["About Hannah Cole's 72-hour suspension"],
                    "nested_tom": ["Ray believes Roman carries too much guilt over the roastery and needs to focus completely on Thursday in Vegas."],
                },
            },
            "cause_and_effect": "Beat 98 Camila's Wednesday noon deadline -> Because Ray Mendoza hands Roman his notarized 12-year lease ledger and Friday 9 AM inspection notice during Tuesday night's honest workshop close, Roman adds concrete Scottsdale witness-retaliation proof to his Vegas binder -> Launches Roman's dawn Highway 93 return to Las Vegas.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_evan_prieto",
                    "obvious_cliche_reaction": "Deliver a dramatic speech about conquering loneliness forever.",
                    "original_chosen_reaction": "Mention spilling chili oil on his sleeve at a neighborhood Thai spot and laughing instead of panicking.",
                    "new_light_reframe": "Anchors the season's core human contrast in tiny, unglamorous, unmistakably real life.",
                    "voice_fingerprint_check": "Plain Mesa HVAC-estimator warmth ('quiet Thai spot off Mill Avenue', 'spilled chili oil on my sleeve').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Evan's chili-oil laugh reminds him why he refused Halvorsen's $45,000 check in Beat 60 and why twelve modest chairs beat every Strip penthouse.",
                    "whole_life_pressure": "5:00 AM alarm for the five-hour Highway 93 drive to Las Vegas; needs sleep despite four active clocks.",
                    "sensory_perceptions": {
                        "sight": "Twelve neatly stacked folding chairs catching warm yellow bulb light.",
                        "hearing": "Metal legs clicking quietly against concrete.",
                        "touch_and_kinesthetics": "Canvas duffel strap cool against his palm.",
                        "smell": "Roast coffee, clean swept dust, and cool night air from the cracked door.",
                        "taste": "Plain tap water.",
                    },
                    "triggered_memories": ["Beat 60 telling Greg Halvorsen he was not selling these twelve chairs."],
                    "emotions": {
                        "surface_emotion": "grounded_quiet_gratitude",
                        "hidden_underlying_emotion": "fierce_protective_calm_heading_back_into_las_vegas_daylight",
                    },
                    "needs": ["Sleep five hours and hit Highway 93 before sunrise to meet Valeria at the Las Vegas Gaming Control Annex"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_evan_prieto",
                    "entity_type": "human",
                    "unconscious_effects": "Relief of dropping shame in daylight making his posture naturally easy.",
                    "whole_life_pressure": "Early 6:30 AM chiller estimate in Chandler tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Roman tucking Ray's notarized lease ledger cleanly into his binder.",
                        "hearing": "Marcus locking the front deadbolt.",
                        "touch_and_kinesthetics": "Chilled metal chair back under his hand.",
                        "smell": "Espresso and desert night breeze.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Beat 65 storming into this exact room furious and ashamed with a cloned voice blasting from his phone."],
                    "emotions": {
                        "surface_emotion": "grounded_quiet_joy",
                        "hidden_underlying_emotion": "genuine_hope_that_roman_comes_back_from_vegas_whole",
                    },
                    "needs": ["Get home to sleep before his 6:30 AM Chandler job"],
                    "intentions": "Lock up beside Marcus and let Roman get some rest.",
                    "internal_monologue": "Two weeks ago I wanted to punch a hole through that drywall. Tonight I'm helping stack chairs. Drive safe, Roman.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s99},
        "player_handoff": {
            "active_dilemma": "Sonoran Palm just slapped a Friday 9:00 AM inspection notice on Ray's roastery, locking your Vegas trip into a race before Friday morning.",
            "prompt": "Time-skip fourteen hours and forty-five minutes to Wednesday, January 20 at 10:15 AM PST as you park your dusty Phoenix sedan outside the Las Vegas Gaming Control Annex to meet Valeria in broad daylight.",
        },
    }
    beats.append((p99, b99))

    # =========================================================================
    # BEAT 100: Season 1 Distant Callback #1 - Daylight on the Annex Steps
    # (Wed Jan 20, 2027, 10:15 AM PST / 1:15 PM EST / 18:15 UTC - Las Vegas Gaming Control Annex)
    # =========================================================================
    p100 = (
        "Time-skip fourteen hours and forty-five minutes to Wednesday, January 20 at 10:15 AM PST (1:15 PM EST) after driving five hours up Highway Ninety-Three across Hoover Dam into bright, wind-swept Las Vegas winter sun. "
        "I park my dusty Phoenix sedan across from the beige stucco Las Vegas Gaming Control Annex, the exact concrete walkway where I gave my November statement on NGC-26-4092 and thought I had left the Strip behind forever. "
        "Valeria waits strictly outside the public glass doors with her compliance badge clipped cleanly to her charcoal blazer, two paper cups of iced black tea set on the concrete bollard beside her. "
        "I step up carrying my Exhibit 4-C binder and Ray's notarized lease ledger without a trace of old Strip swagger and cut straight to the docket: "
        "\"No penthouse key, no silver ring, and five hours of desert dust on a rented-lot sedan, Valeria. "
        "I remember handing you my VIP card on the Mirage terrace in October and swearing I was done with this boulevard, so spare me the homecoming smile and tell me what Rafael Solis already filed overnight. "
        "Does Nadia Osei still hold Public Hearing Room Two at ten a.m. tomorrow, and what counter-move did Coral Gables's Nevada lawyers drop on her desk this morning?\""
    )
    s100 = "\n".join([
        "EXT. LAS VEGAS GAMING CONTROL ANNEX - MORNING",
        "",
        "Sharp Mojave sun hits beige stucco. VALERIA, 26, badge clipped clean to charcoal wool, studies Roman's dusty sedan and worn binder with crisp amusement.",
        "",
        "ROMAN",
        f"No penthouse key, no silver ring, and five hours of desert dust on a rented-lot sedan, Valeria. I remember handing you my VIP card on the Mirage terrace in October and swearing I was done with this boulevard, so spare me the homecoming smile and tell me what Rafael Solis already filed overnight. Does Nadia Osei still hold Public Hearing Room Two at ten a.m. tomorrow, and what counter-move did Coral Gables's Nevada lawyers drop on her desk this morning? {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'vegas_gaming_control_annex', 'emotional': 'grounded_quiet_gratitude -> sharp_unsentimental_alertness'}, 'Roman returns to Las Vegas Gaming Control Annex in broad daylight echoing Beat 58')}",
        "",
        "Valeria hands him an iced black tea, keeping two clean feet of public sidewalk between them.",
        "",
        "VALERIA",
        f"You actually look better in highway dust than in a Mirage booth, Roman, which tells you how strange this winter got. Nadia Osei still holds Public Hearing Room Two at ten a.m. sharp under Docket NGC-27-0118, and I am talking strictly on the public sidewalk so nobody touches my compliance badge. Here is why your billionaire didn't waste five minutes after Camelback: Coral Gables hired former Nevada Deputy AG Lydia Castellanos at seven a.m. today. {sc('M', 'person_or_agent', 'npc_valeria', 25, {'location': 'vegas_gaming_control_annex', 'emotional': 'sharp_electrified_alertness -> disciplined_tactical_precision'}, 'Valeria briefs Roman strictly via public docket compliance channels outside the Annex')}",
        "",
        "VALERIA",
        f"Castellanos filed an emergency motion under NRS Four-Sixty-Three point one-twenty to seal tomorrow's entire hearing behind closed doors as proprietary hotel network security. Worse, my Strip engineering counterpart logged an unscheduled four a.m. SSL certificate rotation across all three Coral Gables hotel Wi-Fi gateways before sunrise. Solis is trying to make your San Jose engineer's Monday trace look like dead, unrepeatable hearsay before Nadia even reads your name. {sc('W', 'object', 'obj_ngc_suitability_calendar', 75, {'spatial_location': 'nevada_gaming_control_public_docket_27_0118', 'functional_or_digital_state': 'docket_ngc_27_0118_set_for_thursday_10am_challenged_by_castellanos_nrs_463_120_seal_motion_and_4am_ssl_swap'}, 'Coral Gables counsel Lydia Castellanos moves to seal NGC-27-0118 while Solis IT rotates Strip SSL certs at 4 AM')}",
        "",
        "Valeria glances once toward the glass doors as a compliance clerk passes inside.",
        "",
        "VALERIA",
        "Nadia Osei hates closed-door games, Roman, especially from out-of-state equity chairs holding three hundred million in Strip paper and trying to hide hotel-network logs behind statutory exemptions. Remember November when Dante Morales walked into this exact Annex thinking his Scottsdale partners made him untouchable? Rafael Solis is ten times smarter than Dante, and Lydia Castellanos knows every clerk in this building by first name. Nadia needs rock-solid immutable proof that survives a four a.m. certificate swap, authenticated under oath tomorrow morning. Tell me your Boston audio architect didn't blink.",
    ])
    b100 = {
        "turn_metadata": {
            "beat_id": 100,
            "scene_title": "Daylight on the Annex Steps",
            "location_id": "loc_vegas_gaming_control_annex",
            "in_world_timestamp": "2027-01-20T18:15:00Z",
            "in_world_day_label": "Wednesday, Jan 20, 2027 | 10:15 AM PST / 1:15 PM EST (18:15 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "14 hours 45 minutes",
            "calendar_check": "Advances monotonically +14h45m from Beat 99 (2027-01-20T03:30:00Z) to 2027-01-20T18:15:00Z (Wed 10:15 AM PST).",
            "why_cut_here": "Weaves Season 1 Distant Callback #1 (Beat 24 VIP card surrender & Beat 58 Annex statement) while revealing Rafael Solis's ruthless overnight institutional counter-punch: Lydia Castellanos's NRS 463.120 seal motion and a 4:00 AM Strip SSL certificate swap.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants exact docket intelligence from Valeria without jeopardizing her compliance badge; Valeria wants to know if Roman's technical proof can survive a 4:00 AM SSL swap.",
                    "what_if_they_fail": "Castellanos seals NGC-27-0118 behind closed doors and dismisses Maya's Monday trace as stale unverified hearsay.",
                    "why_now": "Wednesday 10:15 AM PST; 23 hours 45 minutes before Thursday 10:00 AM show-cause; 1 hour 45 minutes until Camila's noon decision.",
                },
                "value_charge_flip": "Vegas arrival: ready with Monday's TLS printout -> immediately ambushed by 4:00 AM certificate rotation and NRS 463.120 seal motion",
                "active_opposition_and_clock": "Lydia Castellanos's NRS 463.120 motion to seal; 4:00 AM Strip hotel SSL certificate swap; Camila's noon Pacific deadline.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Solis rotated the Strip hotel SSL certificates at 4:00 AM to invalidate Maya's Monday trace and moved to seal the hearing. SHOULD: Check into a cheap off-Strip room immediately and get Maya, Dennis, and Camila on the line before noon.",
            "pressure_and_dilemma": "Without an immutable proof surviving the 4:00 AM cert swap AND Camila's decision by noon, driving five hours back to Las Vegas leaves Roman empty-handed in front of Nadia Osei.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Solis's 4:00 AM SSL swap directly attempts to sever Aurelia's visible U.S. server footprint ahead of Thursday.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman keeps Hannah completely outside his Vegas prep.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Pacific Monthly's ombudsman audit continues strictly in Manhattan (scheduled recorded call with Roman at 2:30 PM PST).",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Exhibit 4-C remains anchored in Roman's Vegas binder.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "If Castellanos seals NGC-27-0118, Hannah loses the public regulatory anchor that helps disarm Wilmington.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Solis actively deploys Nevada regulatory counsel to neutralize the NRS 463 exception.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Docket NGC-27-0118 is set for 10 AM Thursday in Public Hearing Room 2", "Former Deputy AG Lydia Castellanos moved to seal under NRS 463.120", "Coral Gables IT executed an unscheduled 4 AM SSL certificate rotation across three Strip hotels"],
                    "falsely_believes": ["Camila Duarte has already committed to testifying beside Roman tomorrow"],
                    "hides": ["Genuine sharp respect seeing Roman return to Las Vegas with zero Strip vanity left"],
                    "must_not_know": ["About Hannah's 72-hour ombudsman hold or Camila's $8,400 Quincy bill"],
                    "nested_tom": ["Valeria believes Roman caught immediately how dangerous Lydia Castellanos is compared to amateurs like Dante Morales."],
                },
            },
            "cause_and_effect": "Beat 99 dawn departure from Scottsdale -> Because Roman meets Valeria outside the Gaming Control Annex and learns Solis executed a 4:00 AM SSL swap and NRS 463.120 seal motion -> Drives Roman straight into a $68 off-Strip motor hotel to face Maya, Dennis, and Camila at noon Pacific.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Illegally slip Roman confidential Gaming Control files behind Nadia Osei's back.",
                    "original_chosen_reaction": "Stand strictly on the public sidewalk keeping her compliance badge spotless, delivering crisp public-docket and Strip-engineering realities.",
                    "new_light_reframe": "Preserves Valeria's earned Season 1 integrity while elevating Rafael Solis's realism through hiring former Deputy AG Lydia Castellanos.",
                    "voice_fingerprint_check": "Crisp Strip compliance voice ('highway dust than in a Mirage booth', 'NRS Four-Sixty-Three point one-twenty', 'didn't blink').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Stepping back onto Vegas concrete without a VIP card or curated persona feels oddly clarifying rather than humiliating.",
                    "whole_life_pressure": "Five hours of Highway 93 stiffness in his lower back; $68 Flamingo Rd motor hotel check-in; 12:00 PM PST deadline with Camila; 2:30 PM PST ombudsman call.",
                    "sensory_perceptions": {
                        "sight": "Bright Mojave glare off stucco walls and Valeria's clipped compliance badge.",
                        "hearing": "Dry winter wind across desert gravel and distant Strip traffic.",
                        "touch_and_kinesthetics": "Cold iced-tea cup sweating in his palm.",
                        "smell": "Sun-warmed asphalt and creosote.",
                        "taste": "Unsweetened black tea.",
                    },
                    "triggered_memories": ["Beat 24 setting his VIP host card cleanly on the Mirage terrace marble table."],
                    "emotions": {
                        "surface_emotion": "sharp_unsentimental_alertness",
                        "hidden_underlying_emotion": "cool_focus_admiring_solis_speed_while_hunting_the_technical_flaw_in_a_4am_swap",
                    },
                    "needs": ["Check into the $68 off-Strip motor hotel and get Maya, Dennis, and Camila on split screen at noon Pacific"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Enjoying watching a real adult play chess against Strip capital without a single sleazy parlor trick.",
                    "whole_life_pressure": "11:00 AM internal compliance sign-off on an unrelated downtown casino cage audit.",
                    "sensory_perceptions": {
                        "sight": "Road dust along Roman's fender and his steady, unhurried eyes.",
                        "hearing": "Automatic glass doors sliding behind her.",
                        "touch_and_kinesthetics": "Cool breeze lifting her blazer lapel.",
                        "smell": "Clean desert air and iced tea.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Beat 58 standing on this exact walkway after Dante's clearance got pulled."],
                    "emotions": {
                        "surface_emotion": "disciplined_tactical_precision",
                        "hidden_underlying_emotion": "wry_admiration_seeing_roman_completely_free_of_his_old_strip_ego",
                    },
                    "needs": ["Get back inside before her 11:00 AM downtown cage audit while keeping her own hands 100% statutory clean"],
                    "intentions": "Finish the sidewalk handoff and step back through the glass doors.",
                    "internal_monologue": "Lydia Castellanos isn't Dante Morales. If Roman's engineer in Manhattan holds steady, tomorrow morning is going to rattle every tower on Las Vegas Boulevard.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s100},
        "player_handoff": {
            "active_dilemma": "Rafael Solis's IT team rotated the Strip hotel SSL certificates at 4:00 AM PST and hired former Deputy AG Lydia Castellanos to seal Thursday's hearing under NRS 463.120.",
            "prompt": "Check into your plain $68 Flamingo Road motor hotel room at 12:00 PM PST (3:00 PM EST) and open the noon call with Maya, Dennis, and Camila Duarte to see whether immutable proof survives the 4:00 AM swap—and what Camila decided.",
        },
    }
    beats.append((p100, b100))

    # =========================================================================
    # BEAT 101: Information Reversal - The 4:00 AM Certificate Swap
    # (Wed Jan 20, 2027, 12:00 PM PST / 3:00 PM EST / 20:00 UTC - Off-Strip Motor Hotel Room)
    # =========================================================================
    p101 = (
        "An hour and forty-five minutes later at 12:00 PM PST (3:00 PM EST), I sit at the scarred laminate desk of a sixty-eight-dollar Flamingo Road motor hotel room two miles east of the Strip, staring straight into a split-screen call with Maya and Dennis in San Jose and Camila Duarte in Manhattan. "
        "I skip small talk and lay Valeria's morning update cleanly across both boxes: "
        "\"I am checked into Las Vegas two miles off the Strip, and Rafael Solis did not wait for tomorrow morning. "
        "His new Nevada gaming lawyer Lydia Castellanos just moved to seal Thursday's hearing behind closed doors, and Coral Gables IT rotated the SSL certificates across all three Strip hotel Wi-Fi gateways at four a.m. Pacific to make Maya's Monday trace look dead and unrepeatable. "
        "Maya, tell me straight whether anything immutable survived that overnight swap, and Camila, it is noon Pacific: tell me cleanly whether you are boarding a plane to Las Vegas tonight or cutting your own exit in Wilmington.\""
    )
    s101 = "\n".join([
        "INT. OFF-STRIP MOTOR HOTEL ROOM, LAS VEGAS - NOON",
        "",
        "Beige blinds filter harsh noon sun. On Roman's laptop: MAYA and DENNIS lean beside printed network charts in San Jose; CAMILA DUARTE sits beside a zipped black carry-on in Manhattan.",
        "",
        "ROMAN",
        f"I am checked into Las Vegas two miles off the Strip, and Rafael Solis did not wait for tomorrow morning. His new Nevada gaming lawyer Lydia Castellanos just moved to seal Thursday's hearing behind closed doors, and Coral Gables IT rotated the SSL certificates across all three Strip hotel Wi-Fi gateways at four a.m. Pacific to make Maya's Monday trace look dead and unrepeatable. Maya, tell me straight whether anything immutable survived that overnight swap, and Camila, it is noon Pacific: tell me cleanly whether you are boarding a plane to Las Vegas tonight or cutting your own exit in Wilmington. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'vegas_off_strip_motel', 'knowledge_gained': 'checked_into_68_dollar_vegas_motel_preserving_tight_cash_balance'}, 'Roman checks into $68 off-Strip motor hotel and confronts the 4 AM SSL swap head-on')}",
        "",
        "Maya taps a yellow-highlighted terminal log on her desk without blinking.",
        "",
        "MAYA (ON SCREEN)",
        f"I noticed the four a.m. cert swap at seven-thirty this morning when my monitor script threw a hash mismatch, Roman. Frankly, it pissed me off all over again, especially with my fifteen-grand Palo Alto contract still sitting frozen on ice. Still, your billionaire's night crew got sloppy because they rushed before sunrise. You cannot erase Monday's signed handshake from public Certificate Transparency logs, and when I probed the new cert ten minutes ago, the Strip hotel router's BGP ASN still accepted Aurelia fallback retries every six minutes. {sc('W', 'object', 'obj_aurelia_gateway_trace', 75, {'spatial_location': 'san_jose_and_vegas_hearing_binder', 'functional_or_digital_state': 'reinforced_with_immutable_certificate_transparency_logs_and_live_bgp_asn_6_minute_fallback_proof'}, 'Maya defeats the 4 AM SSL swap using immutable Certificate Transparency logs and live BGP ASN retries')}",
        "",
        "Camila lifts a printed economy boarding pass beside her zipped carry-on.",
        "",
        "CAMILA DUARTE (ON SCREEN)",
        f"Maya is right, and here is the part Rafael Solis's IT contractors didn't know when they panicked at four a.m. I wrote Aurelia's inference container retry header myself in November before they locked me out. Rotating a leaf certificate doesn't change the hard-coded container fingerprint hitting that Nevada BGP route, which actually proves deliberate overnight tampering before a state regulatory hearing. {sc('M', 'person_or_agent', 'npc_camila_duarte', 75, {'emotional': 'fierce_financial_realism -> cold_engineered_resolve', 'knowledge_gained': 'verified_hard_coded_container_fingerprint_and_booked_189_economy_ticket_to_las_vegas'}, 'Camila commits to testifying in person in Las Vegas after verifying her container fingerprint')}",
        "",
        "CAMILA DUARTE (ON SCREEN)",
        "I split a hundred-eighty-nine-dollar economy ticket with Miriam's Boston clinic stipend and land at Reid International at ten-forty tonight. Do not make this sentimental, Halek. I am flying west because Solis stole my stroke-recovery architecture, tried to buy my silence with my mother's hospital bill, and left fingerprints all over a four a.m. cover-up.",
        "",
        "DENNIS (ON SCREEN)",
        f"We are uploading the signed Certificate Transparency bundle and BGP packet hashes straight to Miriam's portal right now, Roman. Give Lydia Castellanos a nice surprise tomorrow at ten. {sc('M', 'person_or_agent', 'npc_dennis', 25, {'emotional': 'fiercely_grounded_conviction -> sharp_tactical_readiness'}, 'Dennis compiles immutable CT-log exhibit bundle for Thursday Las Vegas hearing')}",
    ])
    b101 = {
        "turn_metadata": {
            "beat_id": 101,
            "scene_title": "The 4:00 AM Certificate Swap",
            "location_id": "loc_vegas_off_strip_motel",
            "in_world_timestamp": "2027-01-20T20:00:00Z",
            "in_world_day_label": "Wednesday, Jan 20, 2027 | 12:00 PM PST / 3:00 PM EST (20:00 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1h45m from Beat 100 (2027-01-20T18:15:00Z) to 2027-01-20T20:00:00Z (Wed 12:00 PM PST).",
            "why_cut_here": "Pays off Camila's noon deadline and Solis's 4:00 AM SSL swap with razor-sharp technical realism: public Certificate Transparency logs plus Camila's hard-coded container retry fingerprint turn Solis's overnight scrub into proof of deliberate pre-hearing tampering.",
            "dramaturgy_pulse": {
                "beat_function": "information_reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman needs immutable technical proof and Camila's live testimony; Maya and Camila want technical truth that turns Solis's 4:00 AM scrub into a boomerang.",
                    "what_if_they_fail": "Nadia Osei accepts Castellanos's routine-maintenance story Thursday morning.",
                    "why_now": "Wednesday 12:00 PM PST, Camila's exact decision deadline and two and a half hours before Roman's recorded Pacific Monthly ombudsman call.",
                },
                "value_charge_flip": "Nevada evidentiary strength: damaged by 4 AM SSL swap -> reversed into concrete evidence of overnight pre-hearing tampering as Camila boards the plane",
                "active_opposition_and_clock": "Thursday 10 AM show-cause hearing; Maya's $15k paused Palo Alto contract; 2:30 PM PST Pacific Monthly ombudsman call.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Solis's 4:00 AM SSL swap tried to erase the Strip handshake, yet left public CT-log and BGP retry fingerprints. SHOULD: Secure Camila's arrival tonight and survive the 2:30 PM Pacific Monthly ombudsman call cleanly.",
            "pressure_and_dilemma": "Vegas just gained real teeth right before Manhattan's ombudsman audit hits with an unexpected ambush.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Camila's hard-coded inference container retry header links Cayman Aurelia irreversibly to the Nevada BGP route despite the 4 AM leaf cert swap.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Zero personal communication with Hannah; next contact is strictly the 2:30 PM PST recorded ombudsman call.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Ombudsman Ruth Alvarez is reviewing every January log ahead of the 2:30 PM PST recorded interview.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Camila formally rejects Solis's Friday $24,000 silence carrot by booking her economy flight to Las Vegas.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Hannah awaits the 5:30 PM EST ombudsman interview in Conference Room B.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Camila's Boston clinic travel split and Maya's CT-log breakthrough give the NRS 463 exception genuine bite.",
                },
            ],
            "who_knows_what": {
                "npc_camila_duarte": {
                    "knows": ["Solis rotated Strip SSL certs at 4 AM PST", "Public CT logs and her hard-coded container retry header prove overnight tampering", "She flies economy tonight landing at 10:40 PM PST in Las Vegas"],
                    "falsely_believes": ["Her 9:30 AM Jan 14 anonymous hash tip to Pacific Monthly stays invisible while she focuses on Nevada"],
                    "hides": ["Fierce engineering pride refusing to let Rafael Solis corrupt her clinical voice stack unchallenged"],
                    "must_not_know": ["That Ombudsman Ruth Alvarez just received Bradford Keene's Brickell outbound relay match linking her Midtown burner to Hannah's inbox"],
                    "nested_tom": ["Camila believes Roman respects her sharp boundary against turning this into sentimental heroism."],
                },
                "npc_maya": {
                    "knows": ["Solis swapped Strip SSL certs at 4 AM PST", "Public Certificate Transparency logs and live 6-minute BGP ASN retries defeat the swap", "Camila is flying to Las Vegas to authenticate the container headers"],
                    "falsely_believes": ["This technical knockout will quickly end Keene's Delaware federal suit against her acoustics LLC"],
                    "hides": ["Quiet vindication catching a billionaire's IT crew making a rookie 4 AM mistake"],
                    "must_not_know": ["About Hannah's 72-hour ombudsman hold"],
                    "nested_tom": ["Maya believes Dennis knows they can survive one paused Palo Alto contract if Thursday breaks Solis."],
                },
            },
            "cause_and_effect": "Beat 100 Valeria warns of 4 AM SSL swap -> Because Maya pairs immutable Certificate Transparency logs with BGP ASN retries and Camila commits to flying to Las Vegas tonight to authenticate her container fingerprint -> Strengthens Roman's Vegas hand right before Beat 102's devastating Pacific Monthly ombudsman bridge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camila_duarte",
                    "obvious_cliche_reaction": "Declare tearfully that Roman inspired her to believe in humanity again.",
                    "original_chosen_reaction": "Reject sentimentality flatly, cite her own November inference container fingerprint and $189 economy ticket split, and frame testifying as protecting her stolen clinical engineering work.",
                    "new_light_reframe": "Keeps Camila's voice jagged, unsentimental, and completely autonomous.",
                    "voice_fingerprint_check": "Crisp systems engineer ('leaf certificate', 'hard-coded container fingerprint', 'clinic stipend').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Relief at Camila's decision blends with sharpened alertness ahead of the 2:30 PM ombudsman bridge.",
                    "whole_life_pressure": "$68 motor hotel room with humming wall AC; two and a half hours before Ruth Alvarez's recorded Manhattan audit call.",
                    "sensory_perceptions": {
                        "sight": "Bright San Jose terminal logs beside Camila's crisp economy boarding pass.",
                        "hearing": "Low rattle of the motel wall AC unit.",
                        "touch_and_kinesthetics": "Warm plastic desk edge under his forearms.",
                        "smell": "Motel laundry detergent and desert dust.",
                        "taste": "Plain bottled water.",
                    },
                    "triggered_memories": ["Beat 61 meeting Maya in sunlit San Jose and realizing how fiercely sharp she is."],
                    "emotions": {
                        "surface_emotion": "cool_focused_momentum",
                        "hidden_underlying_emotion": "deep_appreciation_for_camila_and_maya_refusing_to_shrink",
                    },
                    "needs": ["Dial onto Pacific Monthly's formal recorded ombudsman bridge at 2:30 PM PST cleanly"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Institutional rigor colliding painfully with genuine alarm over Keene's newly served Brickell burner-relay match.",
                    "whole_life_pressure": "Publisher board breathing down her neck for Friday's 72-hour ruling; Sunday print lock looming.",
                    "sensory_perceptions": {
                        "sight": "Bradford Keene's supplemental Wilmington exhibit lying cold beside Ruth Alvarez's yellow legal pad.",
                        "hearing": "Hannah's brisk footsteps entering Conference Room B.",
                        "touch_and_kinesthetics": "Reading glasses gripped tightly in her right hand.",
                        "smell": "Cold Manhattan rain off West 23rd Street and black coffee.",
                        "taste": "Dry bitter coffee.",
                    },
                    "triggered_memories": ["Beat 21 putting Hannah on six-month probation and swearing never to let a source compromise the magazine again."],
                    "emotions": {
                        "surface_emotion": "icy_institutional_severity",
                        "hidden_underlying_emotion": "sharp_dread_that_roman_might_have_quietly_used_camila_to_bypass_her_firewall",
                    },
                    "needs": ["Confront Roman and Hannah directly on Ruth Alvarez's recorded 5:30 PM EST ombudsman bridge"],
                    "intentions": "Demand a clean explanation for the 9:30 AM Jan 14 burner hash match.",
                    "internal_monologue": "The lobby photo was gutter trash I could beat in five minutes. A Brickell relay log tying Camila Duarte's burner straight to our inbox twelve hours after she met Halek? That can kill PM-27-014 dead.",
                    "offscreen_activity": "Reviews Bradford Keene's newly served Brickell outbound-relay exhibit with Ombudsman Ruth Alvarez and Arthur Glick ahead of the 5:30 PM EST recorded bridge.",
                },
            ],
        },
        "screenplay_beat": {"script": s101},
        "player_handoff": {
            "active_dilemma": "Vegas just gained immutable Certificate Transparency proof and Camila Duarte's live testimony, right before Pacific Monthly Ombudsman Ruth Alvarez convenes your formal recorded ethics interview at 2:30 PM PST (5:30 PM EST).",
            "prompt": "Dial onto Pacific Monthly's formal recorded ombudsman bridge at 2:30 PM PST (5:30 PM EST) with Ombudsman Ruth Alvarez, Claire Bennett, Arthur Glick, and Hannah Cole to face the audit cleanly.",
        },
    }
    beats.append((p101, b101))

    # =========================================================================
    # BEAT 102: Trigger Plant #1 & 3-Trigger Collision - The Ombudsman Bridge
    # (Wed Jan 20, 2027, 2:30 PM PST / 5:30 PM EST / 22:30 UTC - Off-Strip Motor Hotel Room)
    # (PLANTS NEW TRIGGER: trg_s2_burner_tip_attribution)
    # =========================================================================
    p102 = (
        "Two hours and thirty minutes later at 2:30 PM PST (5:30 PM EST), I place my phone flat on the laminate motel desk on Pacific Monthly's formal recorded ombudsman bridge with independent Ombudsman Ruth Alvarez, Managing Editor Claire Bennett, General Counsel Arthur Glick, and Hannah Cole on the West Twenty-Third Street side. "
        "Keeping every word strictly on-record and refusing to hide behind polite evasions, I open cleanly: "
        "\"Put my full attestation on your audit tape, Ms. Alvarez. "
        "Arthur Glick logged my Friday Tribeca dinner with Hannah in writing, zero case records or witness names crossed Chambers Street, and Hannah exited at seven-twenty Saturday morning before my Arizona landlord even called. "
        "I am in Las Vegas right now strictly as a sworn witness for public regulatory proceedings tomorrow morning, and I have not exchanged one private syllable with Hannah since Tuesday noon. "
        "Read me whatever supplemental exhibit Bradford Keene just filed in Wilmington so we put the exact truth on your record right now.\""
    )
    s102 = "\n".join([
        "INT. OFF-STRIP MOTOR HOTEL ROOM, LAS VEGAS - AFTERNOON",
        "",
        "Afternoon shadows stretch across beige carpet. Roman sits motionless beside his speakerphone as RUTH ALVAREZ (V.O.), CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), and HANNAH (V.O.) speak on the recorded bridge.",
        "",
        "ROMAN",
        f"Put my full attestation on your audit tape, Ms. Alvarez. Arthur Glick logged my Friday Tribeca dinner with Hannah in writing, zero case records or witness names crossed Chambers Street, and Hannah exited at seven-twenty Saturday morning before my Arizona landlord even called. I am in Las Vegas right now strictly as a sworn witness for public regulatory proceedings tomorrow morning, and I have not exchanged one private syllable with Hannah since Tuesday noon. Read me whatever supplemental exhibit Bradford Keene just filed in Wilmington so we put the exact truth on your record right now. {sc('W', 'person_or_agent', 'pc_roman', 25, {'emotional': 'cool_focused_momentum -> stark_alert_stillness'}, 'Roman enters formal attestation on Pacific Monthly recorded ombudsman bridge')}",
        "",
        "RUTH ALVAREZ (V.O.)",
        f"Thank you for speaking plainly, Mr. Halek. Your dinner receipts and Hannah's subway logs actually cleared my desk cleanly an hour ago. The real problem arrived at four-fifteen from Wilmington: Biscayne subpoenaed its Brickell mail-relay logs and matched the nine-thirty a.m. January fourteenth anonymous SHA-256 tip sent to Pacific Monthly straight to Camila Duarte's Midtown burner phone, twelve hours after you met Ms. Duarte at Foley Square and hours before you met her again on Sixth Avenue. {sc('M', 'person_or_agent', 'npc_ruth_alvarez', 50, {'location': 'manhattan_pacific_monthly_office', 'age': 58, 'role': 'pacific_monthly_independent_ombudsman', 'emotional': 'neutral_clinical_rigor -> razor_investigative_scrutiny'}, 'Ombudsman Ruth Alvarez reveals Wilmington matched the 9:30 AM Jan 14 anonymous tip to Camila Duarte burner')}",
        "",
        "CLAIRE BENNETT (V.O.)",
        f"Answer me bluntly without lawyer polish, Mr. Halek: did you coach Camila Duarte to launder an anonymous hash to Hannah's desk so your own phone log stayed clean? Because right now, this timeline looks like a coordinated back-channel leak straight through my lead reporter. {sc('M', 'person_or_agent', 'npc_claire', 50, {'emotional': 'grim_embattled_command -> icy_institutional_confrontation'}, 'Claire Bennett confronts Roman sharply over the burner-tip timeline coincidence')}",
        "",
        "HANNAH (V.O.)",
        f"Stop right there, Claire, and put this on Ruth's tape too. I opened that nine-thirty anonymous hash at my desk completely cold and logged it straight into Arthur's inbox without knowing Camila Duarte's name! Twice now a rich man has tried to bury my reporting with hotel photos and crooked timelines, and I am not letting Wilmington or this board turn my spotless notebooks into a back-channel plot. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'blazing_embattled_defiance -> fierce_unyielding_integrity'}, 'Hannah refuses to accept false collusion framing on the recorded ombudsman audit echoing Beat 21')}",
        "",
        "RUTH ALVAREZ (V.O.)",
        f"Here is my non-negotiable threshold, Ms. Cole, Mr. Halek. Without a sworn declaration from Camila Duarte admitting she sent that nine-thirty tip unilaterally against Mr. Halek's wishes, corroborated by NY AG Chief Levin's proffer tape before tomorrow's three p.m. Delaware hearing, I must permanently revoke Hannah's byline on PM-27-014 and Arthur loses his protective shield against Wilmington's deposition. {sc('N', 'rule_or_effect', 'trg_s2_burner_tip_attribution', 100, {'name': 'The 9:30 AM Burner-Tip Trap', 'activation_status': 'active', 'condition': 'Wilmington matched the 9:30 AM Jan 14 anonymous SHA-256 tip sent to Pacific Monthly directly to Camila Duarte Midtown burner right after she met Roman at Foley Square; unless Camila swears a unilateral-disclosure affidavit corroborated by Chief Levin Beat 81 proffer tape before Thursday afternoon Delaware court, Ombudsman Ruth Alvarez revokes Hannah byline permanently and Wilmington deposes Hannah.', 'exceptions': ['Does not void Camila narrow NY AG state proffer immunity at 28 Liberty Street', 'Clears Hannah cleanly once Camila files a sworn unilateral-disclosure affidavit matching Chief Levin proffer rebuke'], 'hard_invariants': ['Roman refuses to coerce Camila into worsening her $1.2M Delaware civil exposure or Quincy rehab math', 'Hannah refuses any back-dated or spun editorial narrative to survive the audit'], 'intensity_driver': 'brickell_burner_match_collides_with_72_hour_ombudsman_hold_and_thursday_delaware_deposition', 'cooldown_or_timer_hours': 48.0}, 'Ombudsman Ruth Alvarez locks The 9:30 AM Burner-Tip Trap colliding all three Manhattan firewall triggers', trigger_id='trg_s2_burner_tip_attribution', targets=['npc_camila_duarte', 'npc_hannah', 'npc_claire', 'pc_roman'])}",
    ])
    b102 = {
        "turn_metadata": {
            "beat_id": 102,
            "scene_title": "The Ombudsman Bridge",
            "location_id": "loc_vegas_off_strip_motel",
            "in_world_timestamp": "2027-01-20T22:30:00Z",
            "in_world_day_label": "Wednesday, Jan 20, 2027 | 2:30 PM PST / 5:30 PM EST (22:30 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 30 minutes",
            "calendar_check": "Advances monotonically +2h30m from Beat 101 (2027-01-20T20:00:00Z) to 2027-01-20T22:30:00Z (Wed 2:30 PM PST / 5:30 PM EST).",
            "why_cut_here": "Pays off Camila's Beat 78/81 unauthorized anonymous tip as a lethal, grounded legal boomerang: planting `trg_s2_burner_tip_attribution` and colliding `trg_s2_brooklyn_firewall_fracture`, `trg_s2_byline_victim_paradox`, and `trg_s2_bicoastal_firewall_pact` live!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ombudsman Ruth Alvarez wants sworn corroboration of the 9:30 AM burner tip; Claire demands blunt accountability; Hannah defends her clean reporting fiercely without soft shortcuts.",
                    "what_if_they_fail": "Hannah permanently loses her PM-27-014 byline and Wilmington deposes her under oath Thursday afternoon.",
                    "why_now": "Wednesday 5:30 PM EST, 21 hours before Wilmington's Thursday Delaware protective-order hearing.",
                },
                "value_charge_flip": "ombudsman clearance: lobby photo nearly beat -> blindsided by Brickell's 9:30 AM burner-tip match linking Camila to Roman's meetings",
                "active_opposition_and_clock": "Thursday 3:00 PM EST Delaware protective-order hearing; Friday 2:22 PM EST 72-hour ombudsman cutoff.",
                "someone_behaves_badly": "Claire Bennett snaps coldly across the recorded bridge, accusing Roman outright of coaching Camila Duarte to launder the anonymous hash around Pacific Monthly's firewall.",
            },
            "core_problem": "IS: Even spotless obedience to the firewall looks like back-channel collusion once Wilmington matches Camila's unauthorized Jan 14 burner tip. SHOULD: Tell Camila the truth tonight without pressuring her to sign a self-incriminating Delaware civil affidavit.",
            "pressure_and_dilemma": "Saving Hannah's Manhattan byline requires Camila Duarte to sign a sworn admission that directly arms Bradford Keene's $1.2M Delaware federal lawsuit against Camila herself.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Camila's Jan 14 SHA-256 tip about the clone funnel returns as Wilmington's sharpest legal weapon against PM-27-014.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Both adults uphold total truth on-record while Claire's suspicion tests their bi-coastal discipline brutally.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Collides directly with `trg_s2_burner_tip_attribution`: the 7:20 AM lobby photo clears, yet the 9:30 AM burner match keeps the byline on the chopping block.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Camila's signing of a unilateral tip affidavit hands Keene fresh NDA ammunition in Delaware.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Hannah refuses to compromise her reporting integrity or accept spun excuses even with her byline inches from revocation.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Pits Hannah's career survival directly against Camila's $1.2M federal exposure.",
                },
                {
                    "trigger_id": "trg_s2_burner_tip_attribution",
                    "status": "firing",
                    "targets": ["npc_camila_duarte", "npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Newly planted 48-hour trigger locking Hannah's byline and Wilmington deposition protection to Camila's unilateral affidavit + Levin's Beat 81 proffer tape.",
                },
            ],
            "who_knows_what": {
                "npc_ruth_alvarez": {
                    "knows": ["Arthur Glick's dinner memo and Hannah's receipts cleared the 7:20 AM lobby-photo allegation cleanly", "Wilmington matched the 9:30 AM Jan 14 anonymous SHA-256 tip to Camila Duarte's Midtown burner", "Roman met Camila at Foley Square and Sixth Avenue around that window"],
                    "falsely_believes": ["There is a genuine 50/50 chance Roman silently nudged Camila to send that hash"],
                    "hides": ["Quiet respect for how fiercely and cleanly Hannah defended her notebooks"],
                    "must_not_know": ["About Maya's CT logs or Camila's flight to Las Vegas tonight"],
                    "nested_tom": ["Ruth believes Claire wants Hannah cleared, yet will never let personal loyalty bend the magazine's standards."],
                },
                "npc_hannah": {
                    "knows": ["Her dinner receipts and subway logs cleared the 7:20 AM lobby-photo allegation", "Wilmington tied the 9:30 AM Jan 14 anonymous tip to Camila Duarte's burner", "Her byline and Delaware deposition shield now hinge on Camila swearing she sent it unilaterally"],
                    "falsely_believes": ["Camila is still in Manhattan and may refuse to sign an affidavit that hurts her own $1.2M defense"],
                    "hides": ["Razor-sharp flash of Beat 21's probation dread, held down by sheer journalistic pride"],
                    "must_not_know": ["That Camila is flying to Las Vegas tonight to testify beside Roman at 10 AM Thursday"],
                    "nested_tom": ["Hannah believes Roman would never bully Camila into signing a self-damaging affidavit just to save her byline."],
                },
                "npc_claire": {
                    "knows": ["The 7:20 AM lobby photo is effectively disarmed", "The 9:30 AM burner match gives Wilmington a serious collusion narrative unless Camila swears unilateral action"],
                    "falsely_believes": ["Roman may have looked the other way when Camila hinted at contacting the press"],
                    "hides": ["Deep reluctance to strip Hannah's earned lead byline over a billionaire's discovery trap"],
                    "must_not_know": ["About Roman's exact Las Vegas Gaming Control evidence"],
                    "nested_tom": ["Claire believes Ruth Alvarez's threshold is fair and the only shield strong enough for Delaware Chancery."],
                },
            },
            "cause_and_effect": "Beat 78/81 Camila's unauthorized 9:30 AM tip -> Because Wilmington matches Brickell relay logs to Camila's burner during the ombudsman audit, Ruth Alvarez locks `trg_s2_burner_tip_attribution` demanding Camila's sworn unilateral affidavit before Thursday afternoon -> Leaves Roman facing an impossible loyalty dilemma hours before Camila's plane lands, right as an unexpected ghost from Season 1 texts him from Sahara Avenue.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ruth_alvarez",
                    "obvious_cliche_reaction": "Act as a corrupt corporate stooge eager to fire Hannah on Solis's orders.",
                    "original_chosen_reaction": "Clear the lobby-photo smear fairly first, then apply rigorous, genuinely hard journalistic standards to the newly uncovered Brickell burner-relay match.",
                    "new_light_reframe": "Makes the institutional crisis genuinely painful because Ruth Alvarez is completely reasonable and right to ask the question.",
                    "voice_fingerprint_check": "Measured veteran ombudsman cadence ('cleared my desk cleanly', 'non-negotiable threshold', 'corroborated by').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Hannah's fierce, unbroken voice across the recorded line while realizing Camila holds Hannah's career in her hands cuts straight through every tactical abstraction.",
                    "whole_life_pressure": "Camila's flight lands at 10:40 PM PST; dinner not eaten since Phoenix coffee; buzzing text from an unfamiliar 305/702 number.",
                    "sensory_perceptions": {
                        "sight": "Red recording indicator glowing steady on his phone beside beige motel stationery.",
                        "hearing": "The clean click of the Manhattan line disconnecting.",
                        "touch_and_kinesthetics": "Cool tabletop under his motionless palms.",
                        "smell": "Stale motel carpet and dry desert heat.",
                        "taste": "Flat metallic tension.",
                    },
                    "triggered_memories": ["Beat 78 sitting in the Sixth Ave diner realizing Camila had already sent that anonymous hash behind his back."],
                    "emotions": {
                        "surface_emotion": "stark_alert_stillness",
                        "hidden_underlying_emotion": "protective_ache_for_hannah_colliding_with_refusal_to_coerce_camila",
                    },
                    "needs": ["Inform Miriam Cho immediately and figure out how to meet the night cleanly before Camila lands"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "Wounded ego and bitter rage at being discarded by Rafael Solis as a sacrificial rogue VP without severance.",
                    "whole_life_pressure": "Personal Chase credit line capped; NY AG counsel letter sitting unread in his jacket pocket.",
                    "sensory_perceptions": {
                        "sight": "Neon Sahara Avenue diner lights reflecting across rain-streaked glass.",
                        "hearing": "Plates clattering on the pass behind a faded vinyl booth.",
                        "touch_and_kinesthetics": "Wrinkled blazer cuff resting on a paper cocktail coaster.",
                        "smell": "Bacon grease and cheap diner coffee.",
                        "taste": "Stale lukewarm coffee.",
                    },
                    "triggered_memories": ["Beat 33 getting served Judge Castellano's recall order by Roman in an off-Strip atrium cafe."],
                    "emotions": {
                        "surface_emotion": "vindictive_petty_amusement",
                        "hidden_underlying_emotion": "desperate_self_preservation_trying_to_trade_solis_alibi_for_ny_ag_cover",
                    },
                    "needs": ["Draw Roman to the Sahara Avenue diner tonight to sell Solis's Palisade vendor alibi for a non-prosecution favor"],
                    "intentions": "Text Roman the exact booth number off Sahara Avenue using a single bait word: Palisade.",
                    "internal_monologue": "Solis fired me on a Friday press release and froze my bonus while blaming me for Exhibit Four-C. Let's see what Halek's clean little conscience pays for the name of the Reno shell.",
                    "offscreen_activity": "Waits in a Sahara Avenue diner booth with an unsigned Coral Gables bank routing reference and texts Roman a single-word lure: 'Palisade — Sahara diner, 7:40 PM.'",
                },
            ],
        },
        "screenplay_beat": {"script": s102},
        "player_handoff": {
            "active_dilemma": "Ombudsman Ruth Alvarez cleared the lobby photo yet locked `trg_s2_burner_tip_attribution`: Hannah's byline and Delaware deposition shield now hinge on Camila Duarte signing a self-damaging unilateral affidavit. Meanwhile, an unexpected text just arrived from fired Biscayne VP Victor Delgado naming 'Palisade' at a Sahara Avenue diner at 7:40 PM.",
            "prompt": "Walk into the Sahara Avenue diner at 7:40 PM PST (three hours before Camila's plane lands) to confront disgraced VP Victor Delgado strictly in daylight terms without cutting a crooked side deal.",
        },
    }
    beats.append((p102, b102))

    # =========================================================================
    # BEAT 103: Season 1 Distant Callback #2 & Friction - The Fired VP's Envelope
    # (Wed Jan 20, 2027, 7:40 PM PST / Thu 03:40 UTC - Sahara Avenue Diner Booth, Las Vegas)
    # =========================================================================
    p103 = (
        "Five hours and ten minutes later at Wednesday, January 20 at 7:40 PM PST, I push through the glass door of the exact off-Strip Sahara Avenue diner where Tarek paid off our Carbone wager in November, sliding into a cracked red vinyl booth opposite fired Biscayne VP Victor Delgado. "
        "Zero Brickell flash left on him tonight: wrinkled navy blazer, stubble along his cheek, one half-drunk mug of burnt coffee, and a white paper coaster turned face-down beneath his thumb. "
        "I keep both hands visible on the Formica and shut down any illusion of a dirty bargain before he opens his mouth: "
        "\"Nice echo of our atrium coffee in October, Victor, minus the tailored suit and the Miami security detail. "
        "Rafael Solis dumped you on Friday's press release as his rogue fall guy so Marcus Levin couldn't freeze Coral Gables, and now you're sitting off Sahara Avenue texting me the word Palisade like a third-rate bookie. "
        "Hear my ground rule once before you turn that coaster over: I am not brokering a crooked immunity favor with the New York Attorney General for you, and I am not paying a dime for stolen paper. "
        "Tell me straight what Solis plans to hand Nadia Osei at ten a.m. tomorrow, and if you want real cover from New York, walk onto Miriam Cho's recorded line in daylight.\""
    )
    s103 = "\n".join([
        "INT. SAHARA AVENUE DINER, LAS VEGAS - NIGHT",
        "",
        "Buzzing fluorescent tubes over cracked red vinyl. VICTOR DELGADO leans back in a wrinkled blazer, sliding a face-down paper coaster one inch across Formica.",
        "",
        "ROMAN",
        f"Nice echo of our atrium coffee in October, Victor, minus the tailored suit and the Miami security detail. Rafael Solis dumped you on Friday's press release as his rogue fall guy so Marcus Levin couldn't freeze Coral Gables, and now you're sitting off Sahara Avenue texting me the word Palisade like a third-rate bookie. Hear my ground rule once before you turn that coaster over: I am not brokering a crooked immunity favor with the New York Attorney General for you, and I am not paying a dime for stolen paper. Tell me straight what Solis plans to hand Nadia Osei at ten a.m. tomorrow, and if you want real cover from New York, walk onto Miriam Cho's recorded line in daylight. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'sahara_avenue_diner', 'emotional': 'stark_alert_stillness -> icy_unbought_command'}, 'Roman refuses any crooked back-room immunity deal confronting Victor Delgado on Sahara Avenue')}",
        "",
        "Delgado lets out a dry, ugly laugh, tapping the coaster twice.",
        "",
        "VICTOR DELGADO",
        f"Still preaching from your strip-mall folding chairs, Halek, even after Solis plastered your journalist girlfriend walking out of a ninety-dollar Chambers Street lobby all over New York media? That was hilarious, by the way. Everybody at Brickell passed that photo around over lunch Tuesday. You think you're walking into Gaming Control tomorrow with a smoking gun, except Rafael already buried you ten feet deep before lunch. {sc('M', 'person_or_agent', 'npc_delgado', 50, {'location': 'sahara_avenue_diner', 'emotional': 'publicly_disgraced_scapegoat_fury -> petty_vindictive_glee'}, 'Delgado mocks the Chambers Street smear while baiting Roman with Solis courtroom alibi')}",
        "",
        "Delgado flips the coaster face-up showing a hand-scrawled bank routing code and an entity name: PALISADE NETWORK SERVICES, RENO.",
        "",
        "VICTOR DELGADO",
        f"Tomorrow at ten, Rafael is going to smile at Nadia Osei, blame me for the old Rio mess, and slide across a signed IT vendor contract with Palisade Network Services out of Reno claiming a rogue outside subcontractor accidentally left the Cayman Wi-Fi route open. Nadia buys the clean corporate firewall, lifts the hold by noon, and your landlord loses his coffee shop Friday morning. {sc('W', 'object', 'obj_palisade_routing_clue', 75, {'spatial_location': 'sahara_avenue_diner_table', 'functional_or_digital_state': 'handwritten_coral_gables_wire_routing_reference_linking_rafael_solis_to_reno_shell_palisade_network_services'}, 'Delgado reveals Solis planned Palisade Network Services scapegoat alibi and leaves wire routing reference')}",
        "",
        "Delgado stands up, dropping two crumpled singles beside his mug without touching Roman's gaze.",
        "",
        "VICTOR DELGADO",
        "That routing number is the January wire straight out of Rafael's own Coral Gables hospitality desk funding Palisade's server bridge. You won't call Levin for me? Fine. Keep your saintly halo, Halek. Let's see how far that coaster gets you without my signature, because I'm not sitting in a Vegas motel waiting for Solis's lawyers to pick my bones clean.",
    ])
    b103 = {
        "turn_metadata": {
            "beat_id": 103,
            "scene_title": "The Fired VP's Envelope",
            "location_id": "loc_sahara_avenue_diner",
            "in_world_timestamp": "2027-01-21T03:40:00Z",
            "in_world_day_label": "Wednesday, Jan 20, 2027 | 7:40 PM PST (2027-01-21 03:40 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 10 minutes",
            "calendar_check": "Advances monotonically +5h10m from Beat 102 (2027-01-20T22:30:00Z) to 2027-01-21T03:40:00Z (Wed 7:40 PM PST).",
            "why_cut_here": "Weaves Season 1 Distant Callback #2 (Sahara Avenue Beat 59 & Beat 33 Delgado) with zero cartoonish redemption: Delgado stays petty, vindictive, and self-interested, yet his wounded ego hands Roman advance warning of Solis's exact Palisade vendor alibi without Roman breaking his clean-hands invariant.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Delgado wants Roman to broker an informal NY AG non-prosecution cover in trade for Solis's wire proof; Roman wants Solis's Thursday alibi strictly without making a crooked side bargain.",
                    "what_if_they_fail": "Roman walks blind into Solis's Palisade vendor alibi tomorrow morning and loses Nadia Osei on the spot.",
                    "why_now": "Wednesday 7:40 PM PST, fourteen hours before Thursday's 10:00 AM show-cause hearing and three hours before Camila's plane lands.",
                },
                "value_charge_flip": "Thursday courtroom ambush: blind to Solis's vendor alibi -> armed with Palisade Network Services' exact wire routing target for lawful Gaming Control subpoena",
                "active_opposition_and_clock": "14 hours to Thursday 10 AM show-cause; Delgado walks away refusing to sign as a witness (later leaving him vulnerable to Solis/Keene pressure!).",
                "someone_behaves_badly": "Victor Delgado gleefully rubs the 7:20 AM Chambers Street photo of Hannah in Roman's face before dropping his coaster and walking out.",
            },
            "core_problem": "IS: Solis built a clean corporate cutout (Palisade Network Services in Reno) to survive Nadia Osei's hearing. SHOULD: Refuse dirty side deals with Delgado and use the routing reference strictly to request a statutory Nevada Gaming Control wire audit tomorrow.",
            "pressure_and_dilemma": "Turning down Delgado's side deal keeps Roman's hands clean, yet leaves Delgado bitter, unsigned, and loose on the board.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Roman enforces his hard invariant: zero crooked back-room bargains even against a ruthless billionaire.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman absorbs Delgado's taunt about Hannah without rising to the bait or breaking firewall silence.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Zero private contact with Manhattan.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Delgado's firing confirms Solis plans to blame Delgado for the 2023 Rio forgery while hiding behind Palisade on the Strip.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Hannah's byline still hangs on Camila's landing at 10:40 PM tonight.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Exposing Palisade's wire origin becomes the exact key to keeping Nevada's NRS 463 exception alive.",
                },
                {
                    "trigger_id": "trg_s2_burner_tip_attribution",
                    "status": "active_latent",
                    "targets": ["npc_camila_duarte", "npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Roman must brief Camila honestly tonight once she lands at Reid International.",
                },
            ],
            "who_knows_what": {
                "npc_delgado": {
                    "knows": ["Solis plans to pin the Strip hotel Wi-Fi bridge on Reno subcontractor Palisade Network Services tomorrow", "A January wire out of Coral Gables's hospitality desk funded Palisade", "Roman flatly refused to broker an off-books NY AG favor for him"],
                    "falsely_believes": ["Roman cannot verify the Palisade wire without his signed affidavit"],
                    "hides": ["Genuine panic about his own criminal exposure if Solis or Levin comes after him next"],
                    "must_not_know": ["That Camila Duarte is landing at Reid International in three hours"],
                    "nested_tom": ["Delgado believes Roman is too rigid to survive Rafael Solis without cutting one dirty corner."],
                },
            },
            "cause_and_effect": "Beat 102 ombudsman trap -> Because Roman refuses Victor Delgado's crooked immunity bargain yet walks away with the Palisade Network Services routing target for a lawful Gaming Control audit request -> Sets up Thursday morning's explosive Hearing Room 2 confrontation after Camila lands tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_delgado",
                    "obvious_cliche_reaction": "Break down apologizing and turn into a loyal heroic informant.",
                    "original_chosen_reaction": "Stay spiteful and petty, mock Hannah's Chambers Street photo, leave a tantalizing unsigned routing code out of wounded ego against Solis, and walk out refusing to sign.",
                    "new_light_reframe": "Keeps Delgado razor-sharp and realistic while rewarding Roman's refusal to cut dirty deals.",
                    "voice_fingerprint_check": "Petty Brickell operator swagger gone sour ('strip-mall folding chairs', 'saintly halo', 'pick my bones clean').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Delgado's sneer about the Chambers Street photo sparks a brief cold flare of anger, held cleanly under check.",
                    "whole_life_pressure": "Three hours until Camila Duarte's flight lands at Reid International; needs to lay Ombudsman Ruth Alvarez's burner-tip dilemma honestly before Camila tonight.",
                    "sensory_perceptions": {
                        "sight": "Delgado's neat blue ink reading 'PALISADE NETWORK SERVICES, RENO' on damp paper.",
                        "hearing": "Diner door chime ringing flat behind Delgado's hurried exit.",
                        "touch_and_kinesthetics": "Thin damp coaster lifted between his thumb and forefinger.",
                        "smell": "Fried onions and burnt coffee.",
                        "taste": "Bitter diner water.",
                    },
                    "triggered_memories": ["Beat 59 sitting in this exact Sahara Avenue diner watching Tarek drop a hundred-dollar bill and drive off to Austin."],
                    "emotions": {
                        "surface_emotion": "icy_unbought_command",
                        "hidden_underlying_emotion": "sharp_focus_knowing_he_now_sees_solis_exact_thursday_shield",
                    },
                    "needs": ["Pick up Camila Duarte at Reid International at 10:40 PM, brief her honestly on both Palisade and Ruth Alvarez's burner-tip threshold, and arrive at Hearing Room 2 before 10 AM"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "Hating both Roman's moral composure and Rafael Solis's ruthless disposal of him.",
                    "whole_life_pressure": "Unpaid Miami condo HOA assessment and an active Brickell clawback notice.",
                    "sensory_perceptions": {
                        "sight": "Roman's completely unmoved face across the booth.",
                        "hearing": "Sizzle from the short-order grill.",
                        "touch_and_kinesthetics": "Crumpled bills dropped on slick Formica.",
                        "smell": "Coffee and stale upholstery.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Beat 76 hearing Roman reject his $18,000/month royalty offer in Miriam Cho's office."],
                    "emotions": {
                        "surface_emotion": "petty_vindictive_glee",
                        "hidden_underlying_emotion": "cold_resentment_realizing_roman_still_wont_buy_into_his_world",
                    },
                    "needs": ["Get out to the parking lot and decide whether to call Bradford Keene's office or leave Nevada"],
                    "intentions": "Walk out into the desert parking lot leaving the coaster behind.",
                    "internal_monologue": "Fine, Halek. Watch Solis bury you with Palisade, or watch Palisade blow up in Rafael's face. Either way I don't owe either of you a damn signature.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s103},
        "player_handoff": {
            "active_dilemma": "Delgado walked out unsigned, yet handed you Rafael Solis's exact Thursday courtroom alibi (Reno shell Palisade Network Services + wire routing code), while Camila Duarte lands tonight facing the brutal choice of Ruth Alvarez's 9:30 AM burner-tip affidavit.",
            "prompt": "Time-skip fourteen hours and ten minutes to Thursday, January 21 at 9:50 AM PST outside Nevada Gaming Control Public Hearing Room 2, ten minutes before Nadia Osei gavels in, standing beside Miriam Cho and Camila Duarte as Bradford Keene and Rafael Solis arrive.",
        },
    }
    beats.append((p103, b103))

    # =========================================================================
    # BEAT 104: Convergence & Season 1 Callback #4 - Hearing Room Two
    # (Thu Jan 21, 2027, 9:50 AM PST / 12:50 PM EST / 17:50 UTC - Nevada Gaming Control Hearing Room 2)
    # =========================================================================
    p104 = (
        "Time-skip fourteen hours and ten minutes to Thursday, January 21 at 9:50 AM PST (12:50 PM EST) inside the bright, wood-paneled public counsel gallery of Nevada Gaming Control Hearing Room 2 in Las Vegas, ten minutes before Deputy Director Nadia Osei takes the dais. "
        "Press benches along the back wall are already two-thirds full; across the center aisle, Rafael Solis adjusts his cuff calmly beside former Nevada Deputy AG Lydia Castellanos and Wilmington litigator Bradford Keene. "
        "At our narrow oak table beside Miriam Cho, Camila Duarte sits pale from her late flight with two crisp documents laid out: Maya's Certificate Transparency packet and the drafted unilateral-tip affidavit Ombudsman Ruth Alvarez demanded before three p.m. Eastern. "
        "Keeping my voice low and completely uncoercive before Bradford Keene even crosses the aisle, I face Camila first, then meet Keene's eyes square: "
        "\"Hear me one last time before Ms. Osei walks in, Camila: do not sign that unilateral burner-tip affidavit for me or for Hannah if it wrecks your Delaware defense. "
        "Miriam already briefed you on the civil exposure, so leave that page unsigned if you need to protect Quincy. "
        "And Mr. Keene, since you walked all the way over from Wilmington to stand beside my chair, save the quiet Friday-deadline reminder. "
        "Remember how well your last notarized surprise worked out in an Old Town Scottsdale conference room in November, before we put your three-fourteen a.m. Delaware escrow key on Nevada's sworn microphone?\""
    )
    s104 = "\n".join([
        "INT. NEVADA GAMING CONTROL HEARING ROOM 2, LAS VEGAS - MORNING",
        "",
        "Fluorescent glare hits oak tables. RAFAEL SOLIS confers with LYDIA CASTELLANOS as BRADFORD KEENE steps beside ROMAN, MIRIAM CHO, and CAMILA DUARTE.",
        "",
        "ROMAN",
        f"Hear me one last time before Ms. Osei walks in, Camila: do not sign that unilateral burner-tip affidavit for me or for Hannah if it wrecks your Delaware defense. Miriam already briefed you on the civil exposure, so leave that page unsigned if you need to protect Quincy. And Mr. Keene, since you walked all the way over from Wilmington to stand beside my chair, save the quiet Friday-deadline reminder. Remember how well your last notarized surprise worked out in an Old Town Scottsdale conference room in November, before we put your three-fourteen a.m. Delaware escrow key on Nevada's sworn microphone? {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'vegas_ngc_hearing_room_2', 'emotional': 'icy_unbought_command -> razor_daylight_readiness'}, 'Roman protects Camila autonomy while invoking Beat 51 Scottsdale directly against Bradford Keene')}",
        "",
        "Camila signs the affidavit in one clean stroke.",
        "",
        "CAMILA DUARTE",
        f"Stop lecturing me about my own risk tolerance, Halek. I sent that nine-thirty anonymous hash to West Twenty-Third Street in a panic without asking you, and Marcus Levin chewed me out on tape for it five hours later. I am not letting Rafael Solis use my mistake to kill a reporter's byline after he scraped forty hours of her voice. Miriam, scan that notarized page straight to Ruth Alvarez and Arthur Glick right now before Delaware opens at three. {sc('M', 'person_or_agent', 'npc_camila_duarte', 75, {'location': 'vegas_ngc_hearing_room_2', 'emotional': 'cold_engineered_resolve -> fierce_accountable_steel', 'knowledge_gained': 'signed_sworn_unilateral_burner_tip_affidavit_accepting_heightened_delaware_civil_exposure'}, 'Camila voluntarily signs sworn unilateral burner-tip affidavit clearing Hannah at steep personal civil risk')}",
        "",
        "Miriam scans the page and hits send.",
        "",
        "MIRIAM CHO",
        f"Transmitted to Pacific Monthly's ombudsman, Arthur Glick, and Chief Levin with timestamp receipt, Camila. That wet signature clears Ms. Cole cleanly before Vice Chancellor Morrison takes the bench. And Bradford, do yourself a favor and step back to your own counsel table before the bailiff calls security over here. {sc('W', 'object', 'obj_camila_unilateral_affidavit', 75, {'spatial_location': 'ombudsman_alvarez_and_delaware_chancery_inboxes', 'functional_or_digital_state': 'notarized_sworn_declaration_confirming_camila_sent_930am_tip_unilaterally_without_roman_or_hannah_coordination'}, 'Miriam Cho transmits Camila sworn unilateral-tip affidavit ahead of Delaware hearing')}",
        "",
        "Keene keeps his tone low, eyeing the wet ink.",
        "",
        "BRADFORD KEENE",
        f"You just handed me a sworn confession of unauthorized corporate data transmission, Ms. Duarte, and my Wilmington co-counsel will attach it to an emergency federal summary-judgment motion before sundown. As for your Scottsdale fairy tale, Mr. Halek, Rafael Solis is not Dante Morales, and Nevada Gaming Control does not pay your landlord's mortgage. The moment Nadia Osei gavels in, Paragraph Seven dies for Ray Mendoza's coffee shop. {sc('M', 'person_or_agent', 'npc_bradford_keene', 50, {'location': 'vegas_ngc_hearing_room_2', 'emotional': 'icy_corporate_counterattack -> sharp_predatory_calculation'}, 'Keene immediately targets Camila wet signature for Delaware federal counter-strike while canceling Ray lease offer')}",
        "",
        "NADIA OSEI enters through the side door.",
    ])
    b104 = {
        "turn_metadata": {
            "beat_id": 104,
            "scene_title": "Hearing Room Two",
            "location_id": "loc_vegas_ngc_hearing_room_2",
            "in_world_timestamp": "2027-01-21T17:50:00Z",
            "in_world_day_label": "Thursday, Jan 21, 2027 | 9:50 AM PST / 12:50 PM EST (17:50 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "14 hours 10 minutes",
            "calendar_check": "Advances monotonically +14h10m from Beat 103 (2027-01-21T03:40:00Z) to 2027-01-21T17:50:00Z (Thu 9:50 AM PST / 12:50 PM EST).",
            "why_cut_here": "Delivers a massive, genuinely costed character payoff: Roman refuses to coerce Camila, Camila signs the unilateral-tip affidavit on her own fierce terms to save Hannah's integrity, and Keene immediately turns that exact wet signature into a federal weapon as Nadia Osei walks in.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Camila wants to own her Jan 14 panic cleanly without letting Solis bury Hannah; Keene wants to intimidate Roman before the gavel drops and weaponize Camila's wet signature in Delaware.",
                    "what_if_they_fail": "If Camila didn't sign, Hannah loses her byline and gets deposed; by signing, Camila exposes herself to Keene's Monday Delaware federal motion.",
                    "why_now": "Thursday 9:50 AM PST: ten minutes to Nadia Osei's gavel, three hours to Delaware's 3:00 PM EST hearing.",
                },
                "value_charge_flip": "dual-front trade-off: Hannah's ombudsman defense armed (+) at the direct cost of handing Bradford Keene a sworn Delaware admission against Camila (-)",
                "active_opposition_and_clock": "Nadia Osei taking the dais at 10:00 AM PST; Bradford Keene threatening federal summary judgment on Camila and canceling Ray's lease relief.",
                "someone_behaves_badly": "Bradford Keene crosses the counsel aisle directly to Roman's table to whisper threats over Camila's wet signature and Ray Mendoza's coffee shop.",
            },
            "core_problem": "IS: Doing the honest thing for Hannah costs Camila real civil armor in Delaware federal court. SHOULD: Win Nadia Osei's public show-cause docket cleanly right now so Solis's entire $300M leverage cracks before Monday.",
            "pressure_and_dilemma": "No painless saves left: every honest step closes one trap while sharpening another.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Enters sworn Nevada regulatory record in ten minutes.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman refuses to manipulate Camila even to save the woman he loves.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Camila's transmitted affidavit directly supplies the missing proof for Ombudsman Ruth Alvarez.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Keene warns Paragraph 7 dies for Ray once Osei gavels in; Exhibit 4-C's 3:14 AM escrow key sits exposed on the open table.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Miriam routes Camila's affidavit strictly to Ruth Alvarez, Arthur Glick, and Chief Levin, zero back-channel to Hannah.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Reaches live hearing collision as Nadia Osei steps onto the dais.",
                },
                {
                    "trigger_id": "trg_s2_burner_tip_attribution",
                    "status": "firing",
                    "targets": ["npc_camila_duarte", "npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Camila satisfies Ruth Alvarez's affidavit requirement while absorbing Keene's immediate Delaware civil counter-strike.",
                },
            ],
            "who_knows_what": {
                "npc_camila_duarte": {
                    "knows": ["She just signed and transmitted her unilateral 9:30 AM burner-tip affidavit to Ruth Alvarez, Arthur Glick, and Chief Levin", "Bradford Keene intends to attach that signature to a federal motion in Delaware", "She is about to authenticate Aurelia's CT logs before Nadia Osei"],
                    "falsely_believes": ["Her worst exposure after today is civil Delaware litigation rather than being framed for a Strip server wipe"],
                    "hides": ["Quiet exhaustion from the red-eye and deep pride in finally owning her choices outright"],
                    "must_not_know": ["About Coral Gables's upcoming Friday night firmware wipe scheme"],
                    "nested_tom": ["Camila believes Roman meant every word when he told her not to sign if it endangered Quincy."],
                },
                "npc_bradford_keene": {
                    "knows": ["Camila Duarte just signed a sworn admission of sending the 9:30 AM Jan 14 anonymous hash", "Roman remembers Beat 51 Scottsdale and holds certified Exhibit 4-C targeting Keene's 2023 escrow key"],
                    "falsely_believes": ["Lydia Castellanos's NRS 463.120 seal motion and Palisade vendor alibi will contain Nadia Osei cleanly before noon"],
                    "hides": ["Sharp nervous vigilance whenever Exhibit 4-C's 3:14 AM Wilmington escrow key gets mentioned in front of state regulators"],
                    "must_not_know": ["That Victor Delgado handed Roman the Palisade Network Services wire routing code last night"],
                    "nested_tom": ["Keene believes Camila's affidavit just handed Wilmington a clean kill shot in federal court Monday."],
                },
            },
            "cause_and_effect": "Beat 103 Delgado's Palisade clue -> Because Roman brings Camila and Miriam into Hearing Room 2 where Camila voluntarily signs the unilateral burner-tip affidavit right in front of Bradford Keene -> Clears Hannah's Delaware/ombudsman lifeline while raising Camila's federal peril as Nadia Osei opens the show-cause hearing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camila_duarte",
                    "obvious_cliche_reaction": "Wait for Roman to beg her tearfully before heroically sacrificing herself.",
                    "original_chosen_reaction": "Cut off Roman's caution briskly, sign the page cleanly out of personal accountability for her own Jan 14 panic, and order Miriam to transmit it immediately.",
                    "new_light_reframe": "Elevates Camila into a fiercely autonomous adult equal whose sacrifice carries real legal weight.",
                    "voice_fingerprint_check": "Crisp unsentimental Boston steel ('Stop lecturing me about my own risk tolerance', 'in a panic without asking you').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Camila sign that page without flinching locks his resolve to protect her, Dennis, Maya, and Ray with everything inside his binder.",
                    "whole_life_pressure": "Press benches watching his every move; Palisade wire routing code tucked cleanly inside Miriam's folder.",
                    "sensory_perceptions": {
                        "sight": "Blue ink drying crisp on Camila's signature and Rafael Solis's calm oatmeal-wool back across the aisle.",
                        "hearing": "The heavy oak side door clicking open as Nadia Osei enters.",
                        "touch_and_kinesthetics": "Cold brass edge of the witness microphone waiting ten feet ahead.",
                        "smell": "Floor polish, dry desert air, and printer paper.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 51 watching Bradford Keene lose color in an Old Town Scottsdale conference room."],
                    "emotions": {
                        "surface_emotion": "razor_daylight_readiness",
                        "hidden_underlying_emotion": "deep_gratitude_toward_camila_and_cold_focus_for_nadia_osei",
                    },
                    "needs": ["Defeat Lydia Castellanos's NRS 463.120 seal motion and place Exhibit 4-C, Ray's lease retaliation, and Maya's CT logs cleanly onto the public record"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_bradford_keene",
                    "entity_type": "human",
                    "unconscious_effects": "Beat 51 Scottsdale still stings beneath his polished Wilmington exterior whenever Roman names his escrow key.",
                    "whole_life_pressure": "Delaware Rule 65 federal motion draft waiting on his associate's desk in Wilmington.",
                    "sensory_perceptions": {
                        "sight": "Miriam's tablet flashing a green transmission confirmation.",
                        "hearing": "Bailiff rising to call Hearing Room 2 to order.",
                        "touch_and_kinesthetics": "Smooth leather briefcase handle under his fingers.",
                        "smell": "Cedar cologne and courtroom wood.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": ["Beat 51 staring at Tarek's notarized page-two witness-payoff trap in Scottsdale."],
                    "emotions": {
                        "surface_emotion": "sharp_predatory_calculation",
                        "hidden_underlying_emotion": "guarded_dread_about_exhibit_4c_escrow_key_entering_a_public_nevada_transcript",
                    },
                    "needs": ["Get back to Solis's table and text Wilmington co-counsel to prepare Monday's Rule 65 motion on Camila"],
                    "intentions": "Return across the aisle and alert Lydia Castellanos to push the seal motion immediately.",
                    "internal_monologue": "Duarte just signed her own Delaware judgment. Now let Lydia seal this room before Halek puts my 2023 escrow key in front of three Strip reporters.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s104},
        "player_handoff": {
            "active_dilemma": "Nadia Osei just stepped onto the dais of Hearing Room 2, and Lydia Castellanos is rising immediately to invoke NRS 463.120 to clear the press benches and bury your Strip server proof behind closed doors.",
            "prompt": "Step cleanly to the sworn witness microphone at 10:10 AM PST under your own full name to defeat Castellanos's seal motion with Exhibit 4-C, Ray Mendoza's retaliation ledger, and Camila's live CT-log authentication.",
        },
    }
    beats.append((p104, b104))

    # =========================================================================
    # BEAT 105: Climax Part 1 - The Motion to Seal
    # (Thu Jan 21, 2027, 10:10 AM PST / 1:10 PM EST / 18:10 UTC - Nevada Gaming Control Hearing Room 2)
    # =========================================================================
    p105 = (
        "Twenty minutes later at 10:10 AM PST (1:10 PM EST), Deputy Director Nadia Osei gavels Nevada Gaming Control Docket NGC-27-0118 open in Public Hearing Room 2, immediately facing former Deputy AG Lydia Castellanos's emergency motion under NRS 463.120 to clear the press benches and seal Coral Gables's network evidence behind closed doors. "
        "When Nadia Osei calls my full name to the sworn witness microphone, I walk past two rows of local Strip reporters without looking away from a single lens, place certified Exhibit 4-C, Ray Mendoza's notarized Scottsdale lease ledger, and Maya's signed Certificate Transparency bundle on the podium, and swear cleanly under oath: "
        "\"Roman Halek, speaking strictly under oath on the public record, Director Osei. "
        "Ms. Castellanos calls this proprietary Strip hotel Wi-Fi maintenance, yet look at Tab Two of our filing: Coral Gables IT rotated those SSL certificates at four a.m. yesterday morning right after I showed Rafael Solis our trace in Scottsdale, leaving an immutable public Certificate Transparency record and live six-minute BGP fallback pings straight from Cayman shell Aurelia Voice Systems. "
        "Beside it sits certified Nevada Exhibit Four-C bearing Mr. Solis's countersignature and Bradford Keene's three-fourteen a.m. Delaware escrow key, plus Arizona filings proving Mr. Solis's Scottsdale shell slapped a fourteen-day eviction cure on my sixty-two-year-old landlord to force me to sign a hush waiver by Friday at five. "
        "Call Ms. Duarte to the second microphone right now so she can authenticate the exact container fingerprint her former employer tried to scrub before sunrise.\""
    )
    s105 = "\n".join([
        "INT. NEVADA GAMING CONTROL HEARING ROOM 2, LAS VEGAS - MORNING",
        "",
        "Press notebooks flip open along the back benches. NADIA OSEI looks down from the dais as ROMAN stands at the sworn microphone opposite LYDIA CASTELLANOS and RAFAEL SOLIS.",
        "",
        "ROMAN",
        f"Roman Halek, speaking strictly under oath on the public record, Director Osei. Ms. Castellanos calls this proprietary Strip hotel Wi-Fi maintenance, yet look at Tab Two of our filing: Coral Gables IT rotated those SSL certificates at four a.m. yesterday morning right after I showed Rafael Solis our trace in Scottsdale, leaving an immutable public Certificate Transparency record and live six-minute BGP fallback pings straight from Cayman shell Aurelia Voice Systems. Beside it sits certified Nevada Exhibit Four-C bearing Mr. Solis's countersignature and Bradford Keene's three-fourteen a.m. Delaware escrow key, plus Arizona filings proving Mr. Solis's Scottsdale shell slapped a fourteen-day eviction cure on my sixty-two-year-old landlord to force me to sign a hush waiver by Friday at five. Call Ms. Duarte to the second microphone right now so she can authenticate the exact container fingerprint her former employer tried to scrub before sunrise. {sc('W', 'person_or_agent', 'pc_roman', 50, {'emotional': 'razor_daylight_readiness -> calm_sworn_precision'}, 'Roman testifies publicly under his own full name on Nevada docket NGC-27-0118')}",
        "",
        "Lydia Castellanos rises smoothly, zero anger in her crisp former-prosecutor tone.",
        "",
        "LYDIA CASTELLANOS",
        f"Director Osei, Mr. Halek is conducting a personal defamation campaign inside a Nevada suitability docket using an unverified California printout and an ex-employee facing a one-point-two-million-dollar Delaware federal theft suit. Under NRS Four-Sixty-Three point one-twenty, hotel network routing architecture is strictly confidential licensee infrastructure. Clear the gallery before sensitive Strip security headers hit the afternoon wire. {sc('M', 'person_or_agent', 'npc_lydia_castellanos', 50, {'location': 'vegas_ngc_hearing_room_2', 'age': 52, 'role': 'coral_gables_nevada_gaming_counsel', 'emotional': 'polished_statutory_command -> sharp_procedural_push'}, 'Lydia Castellanos invokes NRS 463.120 to clear the press gallery and seal NGC-27-0118')}",
        "",
        "Camila steps cleanly to the second witness stand beside Roman, holding up her technical schematic.",
        "",
        "CAMILA DUARTE",
        f"Under penalty of perjury, Director Osei, I wrote Aurelia Voice Systems' inference container retry header in November before Biscayne locked my credentials. Those public Certificate Transparency hashes are not proprietary hotel security data, they are an external public audit trail proving an offshore synthetic voice platform kept routing live authentication through Coral Gables's licensed Nevada infrastructure after telling the New York Attorney General they shut down Friday. {sc('M', 'person_or_agent', 'npc_camila_duarte', 50, {'emotional': 'fierce_accountable_steel -> crisp_sworn_authority'}, 'Camila authenticates Aurelia container fingerprint and CT logs under oath')}",
        "",
        "Nadia Osei taps her gavel once, eyes fixed evenly on Lydia Castellanos.",
        "",
        "NADIA OSEI",
        f"Motion to seal under NRS Four-Sixty-Three point one-twenty is denied, Ms. Castellanos. Public Certificate Transparency logs and allegations of overnight pre-hearing tampering touch core statutory suitability on a three-hundred-million-dollar Strip renewal, and the press benches stay open. Mr. Solis, your counsel listed you as corporate respondent. Step to the sworn chair and explain why a Cayman AI shell pinged your Strip hotels at four a.m. yesterday. {sc('M', 'person_or_agent', 'npc_nadia_osei', 75, {'location': 'vegas_ngc_hearing_room_2', 'emotional': 'neutral_statutory_control -> stern_public_accountability'}, 'Nadia Osei denies NRS 463.120 seal motion keeping press open and summons Rafael Solis to the sworn chair')}",
    ])
    b105 = {
        "turn_metadata": {
            "beat_id": 105,
            "scene_title": "The Motion to Seal",
            "location_id": "loc_vegas_ngc_hearing_room_2",
            "in_world_timestamp": "2027-01-21T18:10:00Z",
            "in_world_day_label": "Thursday, Jan 21, 2027 | 10:10 AM PST / 1:10 PM EST (18:10 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "20 minutes",
            "calendar_check": "Advances monotonically +20m from Beat 104 (2027-01-21T17:50:00Z) to 2027-01-21T18:10:00Z (Thu 10:10 AM PST).",
            "why_cut_here": "Pays off Roman's sworn return to Las Vegas and Camila's technical integrity live in front of open press benches, crushing Lydia Castellanos's NRS 463.120 seal motion and forcing Rafael Solis himself into the sworn witness chair.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Castellanos wants Hearing Room 2 cleared under NRS 463.120; Roman and Camila want Nadia Osei to keep the press benches open and put Solis under sworn examination.",
                    "what_if_they_fail": "The entire Strip server exposure disappears behind closed statutory doors.",
                    "why_now": "10:10 AM PST Thursday, opening minutes of Docket NGC-27-0118.",
                },
                "value_charge_flip": "public accountability: threatened by NRS 463.120 secrecy -> blown wide open in front of Strip reporters as Nadia Osei summons Rafael Solis himself",
                "active_opposition_and_clock": "Rafael Solis stepping calmly into the sworn chair armed with his signed Palisade Network Services vendor alibi.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Lydia Castellanos tried to bury the Strip server proof behind NRS 463.120 confidentiality. SHOULD: Keep the press open and wait for Solis to play his Palisade subcontractor card so Miriam can spring the lawful wire-audit request.",
            "pressure_and_dilemma": "Winning the motion to seal forces Rafael Solis into his sharpest corporate defense right now.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Aurelia's offshore clone architecture enters live public Nevada testimony in front of Strip press.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman keeps every word strictly on public regulatory proof without referencing Hannah privately.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Open press record in Las Vegas creates independent public corroboration for Pacific Monthly.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Certified Exhibit 4-C and Bradford Keene's 3:14 AM escrow key enter the open Nevada hearing record.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Public Nevada docket arms Arthur Glick ahead of Delaware's 3:00 PM EST hearing.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Ray Mendoza's Scottsdale retaliation ledger enters Nadia Osei's suitability inquiry directly under the NRS 463 exception.",
                },
                {
                    "trigger_id": "trg_s2_burner_tip_attribution",
                    "status": "active_latent",
                    "targets": ["npc_camila_duarte", "npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Camila's signed affidavit is already sitting in Ruth Alvarez's and Arthur Glick's Manhattan inboxes.",
                },
            ],
            "who_knows_what": {
                "npc_nadia_osei": {
                    "knows": ["Public CT logs and BGP ASN retries link Cayman Aurelia to Coral Gables's Strip hotel servers after a 4 AM cert rotation", "Certified Exhibit 4-C bears Solis's countersignature and Keene's 3:14 AM escrow key", "Sonoran Palm served a 14-day eviction cure on Roman's Scottsdale landlord"],
                    "falsely_believes": ["Solis may either concede an error or claim pure IT negligence rather than producing a pre-built Reno subcontractor contract"],
                    "hides": ["Crisp regulatory anger at out-of-state hospitality capital trying to scrub logs at 4 AM before her panel"],
                    "must_not_know": ["About Hannah Cole's Manhattan ombudsman hold"],
                    "nested_tom": ["Nadia believes Lydia Castellanos expected her to grant NRS 463.120 secrecy automatically like routine vendor reviews."],
                },
                "npc_lydia_castellanos": {
                    "knows": ["Nadia Osei just denied her NRS 463.120 motion to seal with press benches full", "Solis now steps to the sworn chair to deploy the Palisade Network Services vendor alibi"],
                    "falsely_believes": ["Roman has zero knowledge of Palisade Network Services or its January funding wire"],
                    "hides": ["Sharp tactical adjustment realizing Camila Duarte presented far cleaner technical authority than expected"],
                    "must_not_know": ["That Roman already carries Delgado's Palisade bank routing reference inside Miriam Cho's folder"],
                    "nested_tom": ["Castellanos believes Solis's calm executive poise and signed Reno vendor agreement will cool the room in ten minutes."],
                },
            },
            "cause_and_effect": "Beat 104 Hearing Room 2 opening -> Because Roman and Camila pair public CT logs with Exhibit 4-C and Ray's retaliation ledger, Nadia Osei denies Castellanos's NRS 463.120 seal motion -> Forces Rafael Solis himself into the sworn witness chair to play his Palisade vendor counter-punch.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lydia_castellanos",
                    "obvious_cliche_reaction": "Shriek indignantly and bang the table like a cartoon corporate lawyer.",
                    "original_chosen_reaction": "Argue crisp, genuinely plausible Nevada statutory confidentiality under NRS 463.120 in calm former-prosecutor cadence.",
                    "new_light_reframe": "Makes Nadia Osei's denial feel earned and legally grounded rather than a soft shortcut.",
                    "voice_fingerprint_check": "Crisp Nevada gaming bar tone ('strictly confidential licensee infrastructure', 'sensitive Strip security headers').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Speaking his full name into a public Las Vegas microphone without hiding behind charm or status feels like finally closing the circle started in Beat 1.",
                    "whole_life_pressure": "Delgado's Palisade routing code sits tucked inside Miriam's folder waiting for Solis to speak the company's name first.",
                    "sensory_perceptions": {
                        "sight": "Reporters scribbling fast behind the oak railing as Rafael Solis buttons his charcoal jacket smoothly.",
                        "hearing": "The sharp rap of Nadia Osei's wooden gavel echoing off acoustic tile.",
                        "touch_and_kinesthetics": "Cool metal microphone stand steady beneath his fingertips.",
                        "smell": "Floor wax, coffee, and dry Nevada heat.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 58 testifying quietly behind a closed annex door compared to standing here in wide-open daylight."],
                    "emotions": {
                        "surface_emotion": "calm_sworn_precision",
                        "hidden_underlying_emotion": "razor_anticipation_waiting_for_solis_to_name_palisade_network_services",
                    },
                    "needs": ["Let Solis put Palisade Network Services on the sworn record first, then pass Miriam the routing code for a lawful Nevada wire-audit request"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia_osei",
                    "entity_type": "human",
                    "unconscious_effects": "Zero tolerance for licensees rotating certificates at 4:00 AM the morning before a public suitability docket.",
                    "whole_life_pressure": "Full three-member Gaming Control Board briefing memo due at 5:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Camila's clean highlighted CT-log printouts beside Exhibit 4-C on her dais.",
                        "hearing": "Steady scratch of the court stenographer's keys.",
                        "touch_and_kinesthetics": "Heavy wooden gavel resting squarely beside her docket tab.",
                        "smell": "Crisp legal pads and faint cedar polish.",
                        "taste": "Plain mineral water.",
                    },
                    "triggered_memories": ["Beat 58 stripping Apex Hospitality's clearance when Dante Morales tried playing games with Nevada rules."],
                    "emotions": {
                        "surface_emotion": "stern_public_accountability",
                        "hidden_underlying_emotion": "clinical_curiosity_about_how_rafael_solis_explains_the_4am_swap",
                    },
                    "needs": ["Hear Rafael Solis's sworn corporate explanation before deciding whether to freeze Coral Gables's February suitability renewal"],
                    "intentions": "Swear in Rafael Solis and press him directly on the 4:00 AM Strip Wi-Fi certificate swap.",
                    "internal_monologue": "Public CT logs don't lie and four a.m. certificate rotations don't happen by accident. Let's hear what Coral Gables's chair says under oath.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s105},
        "player_handoff": {
            "active_dilemma": "Nadia Osei just denied the motion to seal and summoned Rafael Solis himself to the sworn witness chair, where he is ready to deploy his smooth Palisade Network Services subcontractor alibi.",
            "prompt": "Wait cleanly until Rafael Solis puts Palisade Network Services under oath at 10:45 AM PST, then have Miriam Cho place the lawful January wire-audit request straight before Nadia Osei.",
        },
    }
    beats.append((p105, b105))

    # =========================================================================
    # BEAT 106: Trigger Plant #2 & Reversal - The Palisade Counter-Punch
    # (Thu Jan 21, 2027, 10:45 AM PST / 1:45 PM EST / 18:45 UTC - Nevada Gaming Control Hearing Room 2)
    # (PLANTS NEW TRIGGER: trg_s2_strip_server_freeze)
    # =========================================================================
    p106 = (
        "Thirty-five minutes later at 10:45 AM PST (1:45 PM EST), Rafael Solis sits effortlessly upright in the sworn witness chair with twenty-five years of institutional polish, calmly expressing regret for fired VP Victor Delgado's 2023 Rio lapses before sliding a crisp, signed vendor contract across the dais blaming an arms-length Reno IT subcontractor, Palisade Network Services, for accidentally misconfiguring the Strip hotel Wi-Fi bridge without Coral Gables board knowledge. "
        "I stay completely quiet at the counsel table until Solis finishes swearing he never authorized a dollar of Palisade's Strip server bridge, then lean cleanly toward Miriam Cho and speak onto the open record strictly through lawful statutory compliance: "
        "\"Before this panel lifts a finger on Mr. Solis's Reno vendor alibi, Director Osei, ask him one plain sworn question while the stenographer is typing. "
        "Mr. Solis just testified Coral Gables's executive desk had zero direct involvement with Palisade Network Services' Strip gateway bridge. "
        "Ms. Cho is placing a single Coral Gables commercial wire routing reference onto the public audit request right now, strictly for Nevada Gaming Enforcement verification, not off-record gossip. "
        "Pull Coral Gables's January wire disbursements to Palisade Network Services alongside the raw Strip hotel Wi-Fi logs before anyone approves three hundred million dollars in February refinancing.\""
    )
    s106 = "\n".join([
        "INT. NEVADA GAMING CONTROL HEARING ROOM 2, LAS VEGAS - MORNING",
        "",
        "RAFAEL SOLIS sits composed at the sworn microphone beside LYDIA CASTELLANOS's signed Palisade vendor binder. ROMAN slides a single audit sheet to MIRIAM CHO as NADIA OSEI listens sharply.",
        "",
        "RAFAEL SOLIS",
        f"Director Osei, Coral Gables Hospitality Ventures has held unblemished Nevada gaming compliance for two decades. When our internal review uncovered rogue promotional contracts signed by former VP Victor Delgado, we fired him Friday and refunded every subscriber. As Exhibit R-One before you proves, the stray Strip Wi-Fi routing bridge belonged to an outside Reno vendor, Palisade Network Services, whom our hospitality IT staff already terminated at four a.m. yesterday. Coral Gables's executive board never directed or funded one unauthorized server handshake. {sc('M', 'person_or_agent', 'npc_rafael_solis', 50, {'location': 'vegas_ngc_hearing_room_2', 'emotional': 'cold_ideological_precision -> patrician_sworn_composure'}, 'Rafael Solis smoothly deploys the Palisade Network Services vendor alibi under oath')}",
        "",
        "Roman waits one clean second after Solis finishes, then speaks straight to the dais.",
        "",
        "ROMAN",
        f"Before this panel lifts a finger on Mr. Solis's Reno vendor alibi, Director Osei, ask him one plain sworn question while the stenographer is typing. Mr. Solis just testified Coral Gables's executive desk had zero direct involvement with Palisade Network Services' Strip gateway bridge. Ms. Cho is placing a single Coral Gables commercial wire routing reference onto the public audit request right now, strictly for Nevada Gaming Enforcement verification, not off-record gossip. Pull Coral Gables's January wire disbursements to Palisade Network Services alongside the raw Strip hotel Wi-Fi logs before anyone approves three hundred million dollars in February refinancing. {sc('W', 'person_or_agent', 'pc_roman', 50, {'emotional': 'calm_sworn_precision -> razor_tactical_command'}, 'Roman springs the lawful Palisade January wire-audit request directly after Solis sworn denial')}",
        "",
        "Solis's fingers rest motionless on the table for two silent beats before Lydia Castellanos rises.",
        "",
        "MIRIAM CHO",
        "Entered cleanly as Supplemental Compliance Request Three, Director Osei. If Mr. Solis's testimony is true, your forensic team verifies an arm's-length Reno contractor Saturday morning and Coral Gables walks out spotless. If January wires trace straight to Mr. Solis's Miami desk, that sworn statement becomes a Nevada perjury felony.",
        "",
        "Nadia Osei studies Solis without blinking, then taps her gavel crisply.",
        "",
        "NADIA OSEI",
        f"Effective immediately under NRS Four-Sixty-Three, I am placing a seventy-two-hour Emergency Forensic Preservation Order and Suitability Freeze on Coral Gables Hospitality Ventures' February renewal packet pending our Saturday morning Strip server inspection and Palisade wire audit, returnable before the full three-member Board Monday at ten a.m. Any alteration of those Strip server logs triggers immediate license revocation. And hear me clearly, Mr. Halek: this panel holds zero jurisdiction over Delaware federal court or your landlord's Scottsdale lease. Hearing recessed. {sc('N', 'rule_or_effect', 'trg_s2_strip_server_freeze', 100, {'name': 'The NRS 463 Suitability Freeze', 'activation_status': 'active', 'condition': 'Nadia Osei places an immediate 72-hour NRS 463 Emergency Forensic Preservation Order and Suitability Freeze halting Coral Gables $300M February refinancing pending Saturday morning Strip hotel server inspection and Palisade Network Services January wire audit before Monday 10 AM full-board revocation vote; altering Strip server logs triggers automatic revocation, yet if Solis vendor firewall holds Monday, the freeze lifts and his Delaware/Scottsdale pincers crush Ray, Dennis, Maya, and Camila.', 'exceptions': ['Does not extinguish Bradford Keene Delaware federal suit or Sonoran Palm Arizona commercial eviction notice', 'Escalates instantly to felony spoliation and revocation if Coral Gables alters Strip server logs during preservation'], 'hard_invariants': ['Nadia Osei enforces strictly neutral statutory procedure regardless of sympathy for Roman or Valeria', 'Valeria refuses to leak internal Gaming Control deliberations'], 'intensity_driver': '72_hour_preservation_order_and_saturday_strip_server_inspection_racing_monday_10am_full_board_vote', 'cooldown_or_timer_hours': 72.0}, 'Nadia Osei locks 72-hour NRS 463 Suitability Freeze and Saturday forensic Strip server inspection on Coral Gables $300M renewal', trigger_id='trg_s2_strip_server_freeze', targets=['npc_rafael_solis', 'npc_nadia_osei', 'npc_valeria', 'pc_roman'])}",
    ])
    b106 = {
        "turn_metadata": {
            "beat_id": 106,
            "scene_title": "The Palisade Counter-Punch",
            "location_id": "loc_vegas_ngc_hearing_room_2",
            "in_world_timestamp": "2027-01-21T18:45:00Z",
            "in_world_day_label": "Thursday, Jan 21, 2027 | 10:45 AM PST / 1:45 PM EST (18:45 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "35 minutes",
            "calendar_check": "Advances monotonically +35m from Beat 105 (2027-01-21T18:10:00Z) to 2027-01-21T18:45:00Z (Thu 10:45 AM PST).",
            "why_cut_here": "Pays off Delgado's Beat 103 warning cleanly without a single dirty deal: Solis commits to the Palisade alibi under oath, Roman springs the lawful wire-audit request, and Nadia Osei plants `trg_s2_strip_server_freeze` (72h freeze + Saturday Strip server inspection + Monday 10 AM full board) while explicitly warning Nevada cannot save Ray's Scottsdale lease or Delaware.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Solis wants Nadia Osei to buy the Palisade subcontractor firewall cleanly; Roman wants an emergency suitability freeze and forensic audit of Coral Gables's Strip servers and Palisade wires.",
                    "what_if_they_fail": "Solis clears February $300M refinancing unharmed and crushes Scottsdale and San Jose by Monday.",
                    "why_now": "10:45 AM PST Thursday: Solis just put his sworn denial of Palisade funding onto Nevada's stenographic record.",
                },
                "value_charge_flip": "Rafael Solis's $300M Strip refinancing: smooth executive control -> frozen under a 72-hour NRS 463 Emergency Preservation Order (+), yet Delaware and Scottsdale remain fully lethal (-)",
                "active_opposition_and_clock": "72-hour NRS 463 preservation clock; Saturday Strip server inspection; Monday 10:00 AM full Gaming Control Board vote; 3:00 PM EST Delaware Chancery hearing in ninety minutes.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Nadia Osei just froze Solis's $300M renewal for 72 hours, yet Nevada holds zero legal authority over Delaware federal court or Ray Mendoza's Scottsdale lease. SHOULD: Dial straight onto Delaware's 3:15 PM EST protective-order hearing to see if public Nevada leverage plus Camila's affidavit saves Hannah.",
            "pressure_and_dilemma": "Cornering Rafael Solis on a $300M Strip freeze guarantees Solis will escalate everywhere else over the next 72 hours.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Aurelia's Strip gateway bridge triggers a live 72-hour Nevada forensic inspection.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman still maintains complete silence toward Hannah personally while Nadia's order hits public newswires.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Nadia Osei's public order gives Pacific Monthly an undeniable regulatory peg.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Solis sacrifices Victor Delgado under oath to defend Coral Gables's license.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Public NGC-27-0118 freeze lands on Arthur Glick's desk ninety minutes before Delaware Chancery.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "NRS 463 exception fires at full force, yet Osei explicitly warns Nevada cannot halt Scottsdale eviction or Delaware federal court.",
                },
                {
                    "trigger_id": "trg_s2_burner_tip_attribution",
                    "status": "active_latent",
                    "targets": ["npc_camila_duarte", "npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Headed for immediate showdown in Delaware Chancery at 3:15 PM EST.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "firing",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "Newly planted 72-hour trigger freezing Coral Gables's $300M Strip refinancing ahead of Saturday's inspection and Monday 10 AM full-board vote.",
                },
            ],
            "who_knows_what": {
                "npc_rafael_solis": {
                    "knows": ["Roman knew the exact Palisade Network Services January wire routing reference", "Nadia Osei just slapped a 72-hour NRS 463 Preservation Order and Suitability Freeze on his $300M renewal", "Gaming Control inspectors pull raw Strip hotel server logs Saturday morning"],
                    "falsely_believes": ["He can still salvage Monday's full-board vote if those Strip Wi-Fi logs disappear before Saturday morning behind a rogue technician narrative"],
                    "hides": ["Chilling sudden realization that Victor Delgado leaked his exact Palisade routing code"],
                    "must_not_know": ["That Camila Duarte holds a sealed offline backup of Coral Gables's raw January Palisade wire ledger"],
                    "nested_tom": ["Solis believes Roman thinks a 72-hour freeze breaks him before Friday's lender call and Monday's courts."],
                },
                "npc_nadia_osei": {
                    "knows": ["Solis denied funding Palisade under oath seconds before Roman entered a specific Coral Gables January wire routing code", "72-hour preservation order and Saturday Strip server inspection are now live on Docket NGC-27-0118"],
                    "falsely_believes": ["No seasoned 20-year licensee would risk automatic license revocation by tampering with preserved servers"],
                    "hides": ["Sharp regulatory satisfaction catching an equity chair unprepared inside an open hearing room"],
                    "must_not_know": ["About Coral Gables's upcoming Friday night 2:14 AM firmware wipe plot"],
                    "nested_tom": ["Nadia believes Lydia Castellanos is already warning Solis in the hallway that perjury before Gaming Control ends his Nevada career."],
                },
            },
            "cause_and_effect": "Beat 105 Nadia Osei summons Solis -> Because Solis swears Coral Gables never funded Palisade right before Roman submits the lawful January wire-audit code, Nadia Osei locks `trg_s2_strip_server_freeze` onto Coral Gables's $300M renewal -> Fires straight onto public wires ninety minutes before Delaware Chancery rules on Hannah Cole's Thursday deposition.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael_solis",
                    "obvious_cliche_reaction": "Sweat profusely, stammer excuses, and lose his temper shouting at Roman.",
                    "original_chosen_reaction": "Hold patrician stillness for two exact silent seconds over his motionless hands, letting Lydia Castellanos absorb the procedural blow while already calculating his next cold institutional move.",
                    "new_light_reframe": "Preserves Rafael Solis as a terrifyingly poised, realistic adversary worthy of a Season 2 Finale.",
                    "voice_fingerprint_check": "Measured billionaire hospitality chair ('unblemished Nevada gaming compliance', 'arm's-length', 'unauthorized server handshake').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Rafael Solis freeze for two exact seconds over that wire code confirms Delgado wasn't bluffing, yet Nadia's parting warning about Scottsdale and Delaware strips away any premature celebration.",
                    "whole_life_pressure": "Delaware Chancery protective-order teleconference opens in 90 minutes; Ray's Friday 9 AM Scottsdale inspection still ticking.",
                    "sensory_perceptions": {
                        "sight": "Reporters bolting cleanly for the rear doors to file the $300M freeze headline.",
                        "hearing": "Chairs scraping across oak as Solis confers quietly with Castellanos and Keene.",
                        "touch_and_kinesthetics": "Crisp docket stamp warm against his fingertips.",
                        "smell": "Courtroom wood and dry dust.",
                        "taste": "Flat water.",
                    },
                    "triggered_memories": ["Beat 95 watching Solis glance at his silver watch on the Camelback terrace believing four clocks made him untouchable."],
                    "emotions": {
                        "surface_emotion": "razor_tactical_command",
                        "hidden_underlying_emotion": "taut_vigilance_knowing_a_cornered_rafael_solis_strikes_hardest_in_delaware_and_scottsdale",
                    },
                    "needs": ["Get to a quiet annex alcove with Miriam and Camila for the 12:15 PM PST (3:15 PM EST) public Delaware Chancery teleconference"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_arthur_glick",
                    "entity_type": "human",
                    "unconscious_effects": "Litigator's sharp delight receiving three simultaneous bullets minutes before Vice Chancellor Morrison calls the docket.",
                    "whole_life_pressure": "Logging into Delaware Chancery's 3:15 PM EST emergency protective-order bridge from West 23rd Street.",
                    "sensory_perceptions": {
                        "sight": "Nadia Osei's NGC-27-0118 Suitability Freeze PDF printing warm beside Camila's wet-signed affidavit and Levin's Beat 81 proffer transcript.",
                        "hearing": "Hannah sitting calm beside Claire across the conference table.",
                        "touch_and_kinesthetics": "Crisp stack of three exhibits squared neatly against mahogany.",
                        "smell": "Fresh printer toner and winter wool.",
                        "taste": "Strong black coffee.",
                    },
                    "triggered_memories": ["Beat 86 watching Wilmington's counsel smile too smoothly leaving Chancery Courtroom 12A."],
                    "emotions": {
                        "surface_emotion": "sharp_litigator_readiness",
                        "hidden_underlying_emotion": "grim_satisfaction_about_to_bury_wilmington_deposition_motion_in_ten_minutes",
                    },
                    "needs": ["Argue Delaware's Reporter's Privilege Act cleanly before Vice Chancellor Morrison at 3:15 PM EST"],
                    "intentions": "Drop NGC-27-0118, Levin's proffer tape, and Camila's affidavit simultaneously onto Wilmington's motion.",
                    "internal_monologue": "A public Nevada Gaming Control freeze, NY AG's own proffer transcript, and Camila Duarte's signed confession of unilateral transmission. Let's see Wilmington smile through this.",
                    "offscreen_activity": "Loads Nadia Osei's newly issued NGC-27-0118 Suitability Freeze alongside Camila's affidavit and Marcus Levin's Beat 81 proffer transcript for Delaware Chancery's 3:15 PM EST hearing.",
                },
            ],
        },
        "screenplay_beat": {"script": s106},
        "player_handoff": {
            "active_dilemma": "Nadia Osei just slapped a 72-hour NRS 463 Suitability Freeze on Rafael Solis's $300M Strip refinancing, yet explicitly warned Nevada has zero authority over Delaware federal court or Ray's Scottsdale lease—and Delaware Chancery opens Hannah's deposition fight in ninety minutes.",
            "prompt": "Sit beside Miriam Cho and Camila Duarte in a quiet Gaming Control Annex alcove at 12:15 PM PST (3:15 PM EST) to listen live to Arthur Glick and Bradford Keene collide on the Delaware Chancery teleconference.",
        },
    }
    beats.append((p106, b106))

    # =========================================================================
    # BEAT 107: 3-Trigger Collision & Steep Cost - Wilmington on the Line
    # (Thu Jan 21, 2027, 12:15 PM PST / 3:15 PM EST / 20:15 UTC - Annex Alcove -> Delaware Chancery Bridge)
    # =========================================================================
    p107 = (
        "An hour and thirty minutes later at 12:15 PM PST (3:15 PM EST), Miriam Cho, Camila Duarte, and I sit huddled over Miriam's tablet inside a quiet sun-washed corridor alcove of the Las Vegas Gaming Control Annex listening live to the public Delaware Chancery protective-order teleconference, followed immediately by Arthur Glick's formal counsel readout as Vice Chancellor Morrison rules from the bench in Wilmington. "
        "As the court audio clicks off and Miriam connects Arthur Glick and Bradford Keene's mandatory federal meet-and-confer notice, I keep my voice crisp and strictly on the recorded legal bridge without crossing a single line toward Hannah personally: "
        "\"We just heard Vice Chancellor Morrison read his bench order loud and clear in Nevada, Arthur. "
        "Nadia Osei's public Gaming Control freeze, Chief Levin's proffer transcript, and Ms. Duarte's sworn unilateral affidavit just quashed Wilmington's deposition of Hannah Cole cleanly under Delaware's Reporter's Privilege Act. "
        "Now skip the handshake and put Bradford Keene's immediate federal retaliation straight on Miriam's tape so Ms. Duarte knows exactly what her wet signature just bought her before Monday morning.\""
    )
    s107 = "\n".join([
        "INT. LAS VEGAS GAMING CONTROL ANNEX ALCOVE - DAY",
        "",
        "Desert glare washes a narrow bench. ROMAN, MIRIAM CHO, and CAMILA DUARTE listen over Miriam's speakerphone as ARTHUR GLICK (V.O.) and BRADFORD KEENE (V.O.) connect from separate lines.",
        "",
        "ROMAN",
        f"We just heard Vice Chancellor Morrison read his bench order loud and clear in Nevada, Arthur. Nadia Osei's public Gaming Control freeze, Chief Levin's proffer transcript, and Ms. Duarte's sworn unilateral affidavit just quashed Wilmington's deposition of Hannah Cole cleanly under Delaware's Reporter's Privilege Act. Now skip the handshake and put Bradford Keene's immediate federal retaliation straight on Miriam's tape so Ms. Duarte knows exactly what her wet signature just bought her before Monday morning. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'vegas_gaming_control_annex', 'emotional': 'razor_tactical_command -> stark_clear_eyed_vigilance'}, 'Roman monitors Delaware Chancery quashing Hannah deposition while confronting Keene federal counter-move')}",
        "",
        "ARTHUR GLICK (V.O.)",
        f"Vice Chancellor Morrison didn't just quash Hannah's deposition, Mr. Halek; he rebuked Wilmington on the record for abusing expedited discovery to intimidate a reporter corroborated by two separate state regulators. Claire Bennett and Ombudsman Ruth Alvarez have the certified transcript already. Our seventy-two-hour board clock runs out tomorrow at two-twenty-two Eastern, and barring a miracle for Coral Gables, PM-27-014 is coming back alive. {sc('W', 'object', 'obj_delaware_prior_restraint_order', 75, {'spatial_location': 'delaware_chancery_docket_and_manhattan_legal_desk', 'functional_or_digital_state': 'vice_chancellor_morrison_quashed_hannah_cole_deposition_under_reporters_privilege_act'}, 'Delaware Chancery quashes Wilmington deposition of Hannah Cole cleanly')}",
        "",
        "Glick drops off the line as Miriam switches cleanly to Bradford Keene's mandatory federal Rule 65 notice bridge.",
        "",
        "BRADFORD KEENE (V.O.)",
        f"Enjoy the press shield while it lasts, Ms. Cho, because Delaware Federal District Court operates under a completely different judge. Ten minutes ago we attached Ms. Duarte's brand-new sworn admission of unauthorized Brickell transmission to an emergency Rule Sixty-Five asset-freeze and expedited summary-judgment motion naming Camila Duarte, Dennis Chen, and Maya's San Jose LLC, set for Monday at one p.m. Eastern. File a fourteen-thousand-dollar local-counsel bond and full brief by Saturday noon, or my clients enter default asset freezes Monday afternoon. {sc('W', 'object', 'obj_delaware_federal_complaint', 75, {'spatial_location': 'us_district_court_delaware_and_miriam_cho_inbox', 'functional_or_digital_state': 'keene_attached_camila_unilateral_affidavit_to_emergency_monday_1pm_rule_65_asset_freeze_motion'}, 'Keene converts Camila unilateral affidavit into an emergency Monday 1 PM Delaware Rule 65 asset-freeze motion')}",
        "",
        "Camila stares straight at the beige tile floor, zero flinching.",
        "",
        "MIRIAM CHO",
        "You are running pure retaliatory scorched earth because Nadia Osei just froze your client's three-hundred-million-dollar refinancing, Bradford, and Chief Levin is getting a copy of this call.",
        "",
        "BRADFORD KEENE (V.O.)",
        "Send Chief Levin flowers if you like, Miriam. Oh, and remind Mr. Halek that Sonoran Palm's inspection crew still arrives at Ray Mendoza's Scottsdale roastery tomorrow morning at nine sharp. See you Monday.",
    ])
    b107 = {
        "turn_metadata": {
            "beat_id": 107,
            "scene_title": "Wilmington on the Line",
            "location_id": "loc_vegas_gaming_control_annex",
            "in_world_timestamp": "2027-01-21T20:15:00Z",
            "in_world_day_label": "Thursday, Jan 21, 2027 | 12:15 PM PST / 3:15 PM EST (20:15 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 30 minutes",
            "calendar_check": "Advances monotonically +1h30m from Beat 106 (2027-01-21T18:45:00Z) to 2027-01-21T20:15:00Z (Thu 12:15 PM PST / 3:15 PM EST).",
            "why_cut_here": "Delivers a textbook HBO 'yes, but at a devastating price': Vice Chancellor Morrison quashes Hannah's deposition cleanly, yet Bradford Keene weaponizes Camila's wet signature within ten minutes to hit Camila, Dennis, and Maya with an emergency Monday 1:00 PM Delaware Rule 65 asset freeze requiring $14,000 by Saturday noon.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Arthur Glick wants Hannah's deposition quashed cleanly; Bradford Keene wants to bleed Camila, Dennis, Maya, and Ray before Monday's Gaming Control vote.",
                    "what_if_they_fail": "Default federal asset freeze slams Camila, Dennis, and Maya's LLC on Monday afternoon while Ray gets evicted in Scottsdale.",
                    "why_now": "Thursday 3:15 PM EST, ten minutes after Vice Chancellor Morrison quashed Wilmington's subpoena.",
                },
                "value_charge_flip": "Hannah's legal safety: threatened -> cleared in Delaware Chancery (+), immediately offset by Monday 1 PM federal Rule 65 asset-freeze ambush on Camila, Dennis, and Maya (-)",
                "active_opposition_and_clock": "Saturday noon $14,000 Delaware local-counsel bond/filing gap; Friday 9:00 AM Scottsdale inspection; Friday 2:22 PM EST 72-hour ombudsman verdict; Monday 1:00 PM EST Delaware Rule 65 hearing.",
                "someone_behaves_badly": "Bradford Keene twists the knife smoothly on the federal notice bridge, explicitly reminding Roman about Ray Mendoza's 9:00 AM Scottsdale inspection right after triggering Camila's asset-freeze motion.",
            },
            "core_problem": "IS: Saving Hannah in Chancery immediately armed Bradford Keene's federal Rule 65 strike on Camila, Dennis, and Maya with a $14,000 Saturday noon barrier. SHOULD: Sit straight across from Camila without excuses and face the exact corridor price.",
            "pressure_and_dilemma": "Roman has $3,740 left in checking after driving to Vegas, facing a $14,000 Delaware emergency wall by Saturday noon.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Public Nevada Gaming Control freeze corroborates Pacific Monthly's reporting in Chancery.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Zero private contact with Hannah until Friday's 2:22 PM EST ombudsman ruling.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Vice Chancellor Morrison's bench rebuke removes the judicial threat hovering over Claire's 72-hour hold.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Keene pivots straight from defeated Chancery discovery into federal Rule 65 enforcement.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Hannah's deposition is dead, setting up Friday's 2:22 PM EST restoration of PM-27-014.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Tightens violently across both Delaware (Monday 1 PM Rule 65) and Scottsdale (Friday 9 AM inspection).",
                },
                {
                    "trigger_id": "trg_s2_burner_tip_attribution",
                    "status": "firing",
                    "targets": ["npc_camila_duarte", "npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Factual burden satisfied for Ruth Alvarez and Chancery, yet directly triggers Keene's federal motion against Camila.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "firing",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "Nadia Osei's freeze directly enabled Arthur Glick's Chancery victory while provoking Solis's counter-strike.",
                },
            ],
            "who_knows_what": {
                "npc_arthur_glick": {
                    "knows": ["Vice Chancellor Morrison quashed Hannah's deposition cleanly under Delaware Reporter's Privilege Act", "Ombudsman Ruth Alvarez now holds NGC-27-0118, Levin's proffer transcript, and Camila's wet affidavit"],
                    "falsely_believes": ["Solis's main remaining battle is strictly Nevada Gaming Control rather than a Saturday morning server wipe"],
                    "hides": ["Genuine satisfaction watching Claire prepare to restore Hannah's solo byline tomorrow"],
                    "must_not_know": ["About Roman's $3,740 checking balance or Camila's $14,000 Saturday noon bond gap"],
                    "nested_tom": ["Glick believes Claire will pair Hannah's restored byline with an upfront Editor's Transparency Note to bury The Media Ledger permanently."],
                },
                "npc_camila_duarte": {
                    "knows": ["Her wet affidavit helped quash Hannah's deposition", "Bradford Keene immediately weaponized her signature into a Monday 1 PM federal Rule 65 asset-freeze motion requiring $14,000 by Saturday noon"],
                    "falsely_believes": ["She still has until Monday afternoon to keep her Quincy medical funds safe"],
                    "hides": ["Bitter, cold surge of regret mixed with fierce stubborn refusal to break in front of Keene"],
                    "must_not_know": ["That Solis's team is also preparing to frame her for Friday night's Strip server wipe"],
                    "nested_tom": ["Camila believes Roman owes her complete blunt honesty over coffee right now about how they survive Saturday noon."],
                },
            },
            "cause_and_effect": "Beat 106 Nadia Osei's Suitability Freeze -> Because Arthur Glick pairs NGC-27-0118 with Camila's affidavit to quash Hannah's deposition, Bradford Keene weaponizes Camila's signature into a Monday 1 PM federal Rule 65 asset freeze requiring $14,000 by Saturday noon -> Forces a raw, unsentimental reckoning with Camila, Miriam, and off-shift Valeria at an off-Strip coffee counter.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_bradford_keene",
                    "obvious_cliche_reaction": "Stammer in defeat and retreat from Wilmington after losing Chancery.",
                    "original_chosen_reaction": "Pivot instantaneously from Chancery defeat into federal District Court Rule 65 leverage using Camila's own wet signature ten minutes after it was signed.",
                    "new_light_reframe": "Demonstrates why big-firm corporate litigation stays lethal even after regulatory setbacks.",
                    "voice_fingerprint_check": "Razor Wilmington litigator voice ('completely different judge', 'default asset freezes Monday afternoon', 'nine sharp').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Relief that Hannah's deposition is dead gets hit instantly by the brutal weight of what Camila just paid for it.",
                    "whole_life_pressure": "Checking balance down to $3,740 after gas and Vegas motel; $14,000 Delaware bond wall 48 hours away.",
                    "sensory_perceptions": {
                        "sight": "Camila staring motionless at pale annex floor tile while Miriam scribbles emergency Delaware fee notes.",
                        "hearing": "The quiet click of Keene disconnecting.",
                        "touch_and_kinesthetics": "Warm tablet resting across Miriam's knee.",
                        "smell": "Floor wax and stale air conditioning.",
                        "taste": "Dry tension.",
                    },
                    "triggered_memories": ["Beat 92 sitting in Miriam's Manhattan office staring at the $35,000 retainer wall."],
                    "emotions": {
                        "surface_emotion": "stark_clear_eyed_vigilance",
                        "hidden_underlying_emotion": "heavy_indebtedness_toward_camila_refusing_to_leave_her_hanging_on_monday",
                    },
                    "needs": ["Walk two blocks to an off-Strip coffee counter with Miriam, Camila, and off-shift Valeria to confront the exact cash and Strip-lender calendar"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s107},
        "player_handoff": {
            "active_dilemma": "Hannah's Thursday deposition is quashed, yet Bradford Keene just turned Camila's affidavit into a Monday 1:00 PM federal Rule 65 asset-freeze motion requiring $14,000 by Saturday noon—while your checking account sits at $3,740.",
            "prompt": "Sit across an off-Strip coffee counter two blocks from the Annex at 1:40 PM PST with Camila Duarte, Miriam Cho, and off-shift Valeria to absorb Camila's unfiltered pushback and map Coral Gables's Friday Strip lender calendar.",
        },
    }
    beats.append((p107, b107))

    # =========================================================================
    # BEAT 108: Friction & Real Cash Wall - The Corridor Price
    # (Thu Jan 21, 2027, 1:40 PM PST / 4:40 PM EST / 21:40 UTC - Off-Strip Coffee Counter, Las Vegas)
    # =========================================================================
    p108 = (
        "An hour and twenty-five minutes later at 1:40 PM PST (4:40 PM EST), Miriam Cho, Camila Duarte, and I sit along a scarred Formica counter two blocks east of the Gaming Control Annex where Valeria joins us off-shift in plain jeans and a dark jacket with her compliance badge tucked safely inside her purse. "
        "I lay my banking app screen flat on the counter showing three thousand seven hundred forty dollars after Highway Ninety-Three gas and two motel nights so nobody wastes breath pretending I have hidden Strip cash, and face Camila's stare without flinching: "
        "\"Three thousand seven hundred forty dollars, Camila. "
        "Miriam says even with the Boston clinic covering lead briefs, we are staring at fourteen thousand dollars in Delaware local-counsel bond fees by Saturday noon because you signed that affidavit for Hannah ten minutes before Nadia walked in. "
        "You have every right to curse my name across this counter right now, so don't hold back a syllable. "
        "And Valeria, keeping your badge one hundred percent clean without leaking one internal Gaming Control word, tell us strictly what public Strip banking calendar hits Rafael Solis between now and Monday morning.\""
    )
    s108 = "\n".join([
        "INT. OFF-STRIP COFFEE COUNTER, LAS VEGAS - AFTERNOON",
        "",
        "Afternoon traffic blurs past dusty plate glass. Roman lays his phone face-up on scarred Formica between CAMILA DUARTE, MIRIAM CHO, and off-shift VALERIA.",
        "",
        "ROMAN",
        f"Three thousand seven hundred forty dollars, Camila. Miriam says even with the Boston clinic covering lead briefs, we are staring at fourteen thousand dollars in Delaware local-counsel bond fees by Saturday noon because you signed that affidavit for Hannah ten minutes before Nadia walked in. You have every right to curse my name across this counter right now, so don't hold back a syllable. And Valeria, keeping your badge one hundred percent clean without leaking one internal Gaming Control word, tell us strictly what public Strip banking calendar hits Rafael Solis between now and Monday morning. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'vegas_off_strip_coffee_counter', 'knowledge_gained': 'checking_balance_3740_facing_14k_delaware_rule_65_bond_by_saturday_noon'}, 'Roman lays his exact $3,740 balance transparently before Camila, Miriam, and Valeria')}",
        "",
        "Camila pushes her untouched paper cup two inches away, eyes dark and fiercely unsentimental.",
        "",
        "CAMILA DUARTE",
        f"Do not flatter yourself that cursing you pays my mother's eight-thousand-four-hundred-dollar Quincy bill, Halek. Yeah, I am furious, mostly at myself for thinking a clean affidavit meant clean justice. Your reporter gets her Manhattan career back tomorrow afternoon, and I get an emergency federal asset freeze aimed straight at my checking account Monday at one. If Bradford Keene freezes my account before February first, South Shore Rehabilitation drops my mother onto county waitlists. Do not offer me noble gratitude; tell me how we survive Saturday noon. {sc('M', 'person_or_agent', 'npc_camila_duarte', 50, {'emotional': 'crisp_sworn_authority -> bitter_unvarnished_pressure'}, 'Camila confronts Roman bluntly over the devastating personal cost of her unilateral affidavit')}",
        "",
        "MIRIAM CHO",
        "I am already calling Dennis and Maya in San Jose plus two Boston clinic litigation-fund trustees tonight, Camila, and I am putting three thousand from my own firm reserve into escrow so nobody defaults Monday. Still, we stay short unless Coral Gables's lenders force Rafael Solis to blink before Monday morning.",
        "",
        "Valeria stirs plain sugar into her mug, keeping her tone strictly grounded in public Strip finance.",
        "",
        "VALERIA",
        f"Zero Gaming Control secrets here, Roman, because every Strip credit analyst already has this circled in red ink. Coral Gables's three mezzanine hotel lenders hold an emergency covenant-waiver call tomorrow, Friday, at four p.m. Eastern to decide whether Nadia Osei's seventy-two-hour freeze triggers an immediate technical default on three hundred million in Strip debt. If Pacific Monthly's ombudsman lifts that hold and publishes PM-27-014 before four o'clock tomorrow afternoon, those Manhattan bankers pull Solis's waiver before he even sees Saturday morning. {sc('M', 'person_or_agent', 'npc_valeria', 25, {'emotional': 'disciplined_tactical_precision -> sharp_public_market_clarity', 'knowledge_gained': 'coral_gables_lenders_hold_friday_4pm_est_covenant_waiver_call_on_300m_strip_debt'}, 'Valeria identifies public Friday 4 PM EST Strip lender covenant-waiver call without breaching compliance badge')}",
        "",
        "Camila lifts her mug slowly, studying Miriam Cho.",
        "",
        "CAMILA DUARTE",
        "Then tomorrow at two-twenty-two Eastern decides whether Rafael Solis folds or goes feral. And Miriam? Tonight I need twenty minutes alone with you to verify an offline payroll backup I kept in encrypted cold storage before I ever left Brickell.",
    ])
    b108 = {
        "turn_metadata": {
            "beat_id": 108,
            "scene_title": "The Corridor Price",
            "location_id": "loc_vegas_off_strip_coffee_counter",
            "in_world_timestamp": "2027-01-21T21:40:00Z",
            "in_world_day_label": "Thursday, Jan 21, 2027 | 1:40 PM PST / 4:40 PM EST (21:40 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 25 minutes",
            "calendar_check": "Advances monotonically +1h25m from Beat 107 (2027-01-21T20:15:00Z) to 2027-01-21T21:40:00Z (Thu 1:40 PM PST).",
            "why_cut_here": "Keeps financial realism razor-sharp ($3,740 checking, $14k Delaware bond wall, South Shore Rehabilitation county-waitlist stakes), gives Camila an earned, jagged confrontation with Roman, has Valeria drop the Friday 4:00 PM EST Strip lender-covenant clock strictly via public Strip finance, and cleanly plants Camila's encrypted offline Brickell backup (paying off in Beat 112!).",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Camila demands concrete survival math instead of noble gratitude; Valeria points strictly to Friday's 4:00 PM EST Strip lender covenant-waiver call.",
                    "what_if_they_fail": "If PM-27-014 misses Friday's 4:00 PM EST lender call, Solis locks an emergency banker waiver and crushes Delaware and Scottsdale Monday.",
                    "why_now": "Thursday 4:40 PM EST: 21 hours 42 minutes until Claire's 72-hour ombudsman hold expires, 23 hours 20 minutes until Coral Gables's 4:00 PM EST lender call.",
                },
                "value_charge_flip": "ally morale: bruised by Keene's Rule 65 ambush -> locked onto a single razor-thin Friday afternoon window (2:22 PM ombudsman vs. 4:00 PM Strip lenders)",
                "active_opposition_and_clock": "Friday 2:22 PM EST 72-hour ombudsman verdict; Friday 4:00 PM EST Strip lender covenant call; Saturday noon $14k Delaware filing gap.",
                "someone_behaves_badly": "Camila shuts down Roman's sympathy flatly across the coffee counter, voicing real bitterness that Hannah gets her career back while Camila's mother faces county rehab waitlists.",
            },
            "core_problem": "IS: Roman's $3,740 balance cannot fund Monday's Delaware defense alone, and Camila's mother sits directly in Keene's crosshairs. SHOULD: Hold through tomorrow's 2:22 PM EST ombudsman verdict so PM-27-014 hits the front page before Coral Gables's 4:00 PM EST Strip lender call.",
            "pressure_and_dilemma": "Everything now compresses onto a 98-minute window Friday afternoon between 2:22 PM EST and 4:00 PM EST.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Publication of PM-27-014 before 4 PM Friday threatens Solis's entire institutional debt stack.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman still does not phone or text Hannah directly.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "72-hour ombudsman hold expires tomorrow at 2:22 PM EST.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Friday 5 PM Paragraph 7 deadline approaches one hour after Solis's 4 PM lender call.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Pending tomorrow's 2:22 PM EST verdict and digital publication lock.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "$3,740 checking vs. $14k Saturday noon bond and Camila's Feb 1 Quincy rehab deadline.",
                },
                {
                    "trigger_id": "trg_s2_burner_tip_attribution",
                    "status": "firing",
                    "targets": ["npc_camila_duarte", "npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Camila carries the painful civil price of clearing Hannah's ombudsman threshold.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "firing",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "Friday 4 PM Strip lender covenant-waiver call turns Nadia Osei's 72-hour freeze into an immediate financing crisis.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Coral Gables's Strip lenders hold an emergency covenant-waiver call Friday at 4 PM EST", "Roman has $3,740 left and Camila faces a Monday Rule 65 motion"],
                    "falsely_believes": ["Publishing PM-27-014 before 4 PM Friday will force Solis to negotiate cleanly before Saturday's server inspection"],
                    "hides": ["Quiet worry about what a cornered Rafael Solis might try overnight before Saturday's inspection"],
                    "must_not_know": ["What Camila keeps inside her encrypted offline Brickell backup"],
                    "nested_tom": ["Valeria believes Roman caught immediately that Friday between 2:22 PM and 4:00 PM EST is the exact hinge of the entire week."],
                },
                "npc_camila_duarte": {
                    "knows": ["Roman has $3,740 left and Miriam is putting $3,000 from firm reserve toward Delaware escrow", "She still holds an encrypted offline Brickell backup containing raw January Palisade wire data"],
                    "falsely_believes": ["She can turn that offline backup over quietly to Miriam without needing federal witness custody"],
                    "hides": ["Fierce determination never to let South Shore Rehabilitation drop her mother onto county waitlists"],
                    "must_not_know": ["That Solis is preparing to frame her for a 2:14 AM Strip server wipe"],
                    "nested_tom": ["Camila believes Miriam Cho is sharp enough to route her cold-storage backup straight to Marcus Levin safely."],
                },
            },
            "cause_and_effect": "Beat 107 Keene's Monday Rule 65 ambush -> Because Valeria identifies Coral Gables's public Friday 4:00 PM EST Strip lender covenant call while Camila quietly flags her offline Brickell backup to Miriam -> Compresses the entire season onto Friday 2:22 PM EST when Claire Bennett's 72-hour ombudsman hold finally expires.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camila_duarte",
                    "obvious_cliche_reaction": "Pat Roman's shoulder cheerfully and say 'don't worry about my mother, justice is worth it!'",
                    "original_chosen_reaction": "Voice genuine, biting anger over her mother's Quincy rehab risk, refuse empty gratitude, and pivot practically into protecting her encrypted offline Brickell backup with Miriam.",
                    "new_light_reframe": "Grounds Camila as a three-dimensional adult survivor rather than a plot dispenser.",
                    "voice_fingerprint_check": "Blunt, practical Boston engineer ('county waitlists', 'folds or goes feral', 'encrypted cold storage').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Absorbing Camila's unfiltered bitterness cleanly without trying to talk her out of it feels like the exact price of leading honestly.",
                    "whole_life_pressure": "$3,740 checking balance; waiting 22 hours until Friday 2:22 PM EST ombudsman verdict while Ray faces Friday 9 AM Scottsdale inspection.",
                    "sensory_perceptions": {
                        "sight": "His banking screen glowing small against scratched Formica beside Camila's dark eyes.",
                        "hearing": "Espresso grinder whining behind the counter and cars rushing down Flamingo.",
                        "touch_and_kinesthetics": "Warm ceramic mug rim against his thumb.",
                        "smell": "Burnt diner drip and dry desert dust through the open door.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Beat 44 checking into a $79 Phoenix motel with $2,810 in checking and calling Dennis with zero spin."],
                    "emotions": {
                        "surface_emotion": "steady_accountable_grit",
                        "hidden_underlying_emotion": "fierce_determination_to_keep_camila_dennis_maya_and_ray_standing_past_monday",
                    },
                    "needs": ["Hold steady through tomorrow morning's Scottsdale inspection check-in and dial onto Pacific Monthly's 11:25 AM PST (2:25 PM EST) ombudsman verdict bridge"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s108},
        "player_handoff": {
            "active_dilemma": "Everything compresses onto a 98-minute Friday window: Claire's 72-hour ombudsman hold expires at 2:22 PM EST, Coral Gables's Strip lenders hold their covenant-waiver call at 4:00 PM EST, and Solis's Paragraph 7 ultimatum hits at 5:00 PM EST.",
            "prompt": "Time-skip twenty-one hours and forty-five minutes to Friday, January 22 at 11:25 AM PST (2:25 PM EST) inside your Las Vegas motor hotel room to receive Ombudsman Ruth Alvarez's formal 72-hour verdict and Claire Bennett's publication call on Docket PM-27-014.",
        },
    }
    beats.append((p108, b108))

    # =========================================================================
    # BEAT 109: Exact 72-Hour Hold Expiration - The Seventy-Two-Hour Verdict
    # (Fri Jan 22, 2027, 11:25 AM PST / 2:25 PM EST / 19:25 UTC - Off-Strip Motor Hotel Room)
    # =========================================================================
    p109 = (
        "Time-skip twenty-one hours and forty-five minutes to Friday, January 22 at 11:25 AM PST (2:25 PM EST), exactly seventy-two hours and three minutes after Claire Bennett froze Docket PM-27-014 on Tuesday noon. "
        "Sitting beside the humming wall unit of my Flamingo Road motor hotel room after checking in with Ray Mendoza about Sonoran Palm's tense morning inspection crew in Scottsdale, I join Pacific Monthly's formal closing ombudsman bridge with Ombudsman Ruth Alvarez, Claire Bennett, Arthur Glick, and Hannah Cole. "
        "With Coral Gables's Strip lender covenant call ticking ninety-five minutes away at four p.m. Eastern and Rafael Solis's Paragraph Seven ultimatum looming at five, I keep my voice steady and strictly on the recorded institutional line: "
        "\"Seventy-two hours to the minute, Ms. Alvarez, Ms. Bennett. "
        "You have Vice Chancellor Morrison's bench order quashing Wilmington's deposition, Chief Levin's proffer tape, Camila Duarte's notarized unilateral affidavit, and Nadia Osei's public Nevada Gaming Control freeze on your table. "
        "Give me the board's formal ruling on Hannah's byline and Docket PM-27-014 straight, because Coral Gables's three Strip mezzanine lenders sit down for their covenant-waiver call in ninety-five minutes.\""
    )
    s109 = "\n".join([
        "INT. OFF-STRIP MOTOR HOTEL ROOM, LAS VEGAS - LATE MORNING",
        "",
        "Bright desert noon leaks past beige slats. Roman sits beside his phone as RUTH ALVAREZ (V.O.), CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), and HANNAH (V.O.) speak on the closing Manhattan bridge.",
        "",
        "ROMAN",
        f"Seventy-two hours to the minute, Ms. Alvarez, Ms. Bennett. You have Vice Chancellor Morrison's bench order quashing Wilmington's deposition, Chief Levin's proffer tape, Camila Duarte's notarized unilateral affidavit, and Nadia Osei's public Nevada Gaming Control freeze on your table. Give me the board's formal ruling on Hannah's byline and Docket PM-27-014 straight, because Coral Gables's three Strip mezzanine lenders sit down for their covenant-waiver call in ninety-five minutes. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'vegas_off_strip_motel', 'emotional': 'steady_accountable_grit -> taut_focused_expectation'}, 'Roman attends formal 72-hour closing ombudsman verdict bridge')}",
        "",
        "RUTH ALVAREZ (V.O.)",
        f"My written audit is signed and filed with the publisher's board, Mr. Halek. Every subway log, dinner memo, state proffer transcript, and sworn affidavit corroborates zero editorial breach by Hannah Cole. The seventy-two-hour ombudsman hold is lifted unconditionally effective right now. {sc('N', 'rule_or_effect', 'trg_s2_burner_tip_attribution', 100, {'activation_status': 'expired', 'intensity_level': 'cleared_unconditionally_by_camila_affidavit_levin_tape_and_chancery_order'}, 'Ombudsman Ruth Alvarez clears 9:30 AM burner-tip audit unconditionally', trigger_id='trg_s2_burner_tip_attribution', targets=['npc_camila_duarte', 'npc_hannah', 'npc_claire', 'pc_roman'])}",
        "",
        "CLAIRE BENNETT (V.O.)",
        f"Hannah's solo byline is restored in full on Docket PM-27-014, Mr. Halek, and we are not hiding behind whispers. Arthur and I placed an upfront Editor's Transparency Note at the top of page one disclosing your personal relationship, our written firewall log, and the independent New York and Nevada regulatory records corroborating every fact. PM-27-014 publishes digitally at three-forty-five Eastern today, fifteen minutes before Coral Gables's Strip lenders dial in, and The Media Ledger can choke on our transparency note. {sc('N', 'rule_or_effect', 'trg_s2_byline_victim_paradox', 100, {'activation_status': 'expired', 'intensity_level': 'pm_27_014_cleared_and_locked_for_345pm_est_digital_publication_with_solo_byline'}, 'Claire Bennett restores Hannah solo byline and locks PM-27-014 for 3:45 PM EST publication', trigger_id='trg_s2_byline_victim_paradox', targets=['npc_hannah', 'npc_claire', 'pc_roman'])}",
        "",
        "CLAIRE BENNETT (V.O.)",
        f"Furthermore, I am assigning Hannah onto the four o'clock JFK flight to Las Vegas to cover tomorrow's public Nevada Gaming Control server inspection and Monday's full-board vote from the public press gallery. Our transparency note is already on the record, so nobody owns a camera over our heads anymore. {sc('N', 'rule_or_effect', 'trg_s2_brooklyn_firewall_fracture', 75, {'activation_status': 'suppressed', 'intensity_level': 'upfront_editors_transparency_note_and_pm_27_014_publication_disarm_surveillance_smear'}, 'Upfront Editor Transparency Note and publication suppress the Manhattan firewall fracture', trigger_id='trg_s2_brooklyn_firewall_fracture', targets=['pc_roman', 'npc_hannah', 'npc_claire'])}",
        "",
        "HANNAH (V.O.)",
        f"Thank you for keeping your word and staying spotless on your side, Roman. PM-27-014 goes live at three-forty-five Eastern, Rafael Solis's five o'clock Paragraph Seven ultimatum can rot unsigned, and my plane lands at Reid International at seven-forty-five tonight. Once my piece hits the front page, I am not asking permission from a private investigator to walk through your motel door. {sc('W', 'object', 'obj_published_feature_s2', 100, {'spatial_location': 'pacific_monthly_front_page_digital_queue', 'functional_or_digital_state': 'pm_27_014_cleared_solo_byline_with_transparency_note_locked_for_friday_345pm_est_drop'}, 'PM-27-014 clears legal lock with solo byline for 3:45 PM EST drop ahead of 4 PM lender call')}",
    ])
    b109 = {
        "turn_metadata": {
            "beat_id": 109,
            "scene_title": "The Seventy-Two-Hour Verdict",
            "location_id": "loc_vegas_off_strip_motel",
            "in_world_timestamp": "2027-01-22T19:25:00Z",
            "in_world_day_label": "Friday, Jan 22, 2027 | 11:25 AM PST / 2:25 PM EST (19:25 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 45 minutes",
            "calendar_check": "Advances monotonically +21h45m from Beat 108 (2027-01-21T21:40:00Z) to 2027-01-22T19:25:00Z (Fri 11:25 AM PST / 2:25 PM EST, exactly 72h 3m after Beat 96's hold).",
            "why_cut_here": "Pays off the exact 72-hour ombudsman hold with real-world prestige-journalism discipline: Ruth Alvarez clears Hannah cleanly, Claire Bennett disarms Solis's paparazzi smear permanently with an upfront Editor's Transparency Note, locks PM-27-014 for 3:45 PM EST (15 minutes before Solis's 4:00 PM Strip lender call!), and sends Hannah to Las Vegas on the public press desk.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want clean institutional exoneration without compromising journalism; Claire wants PM-27-014 live before Coral Gables's 4:00 PM lender call using total daylight transparency.",
                    "what_if_they_fail": "Solis's lenders sign a waiver at 4:00 PM and Solis retains full Strip refinancing armor.",
                    "why_now": "Friday 2:25 PM EST: exact expiration of Tuesday's 72-hour ombudsman hold and 95 minutes before Coral Gables's Strip lender call.",
                },
                "value_charge_flip": "Hannah's byline & public leverage: frozen under smear -> restored with transparent armor and locked for 3:45 PM EST publication ahead of Solis's 4 PM lender call",
                "active_opposition_and_clock": "Coral Gables's 4:00 PM EST Strip lender call; 5:00 PM EST Paragraph 7 deadline; Saturday morning Gaming Control Strip server inspection; Ray's tense Scottsdale inspection.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Solis's paparazzi weapon relied on secrecy and shame. SHOULD: Publish upfront institutional transparency on page one fifteen minutes before his bankers dial in, and welcome Hannah to Las Vegas cleanly once the piece is live.",
            "pressure_and_dilemma": "Even as PM-27-014 hits the front page, Monday's three-state war (Scottsdale, Delaware, Nevada) is still alive and Rafael Solis is cornered into extreme escalation overnight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Exposed publicly on Pacific Monthly's front page at 3:45 PM EST alongside Nevada's $300M freeze.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Both adults honored every inch of the firewall without shrinking either craft, earning clean daylight parity.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Suppressed cleanly once the 72-hour ombudsman clears and Claire prints the upfront Editor's Transparency Note.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Solis's Friday 5:00 PM Paragraph 7 deadline is now set to expire unsigned.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "expired_explicitly",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Expires explicitly per its built-in scope exception as PM-27-014 clears legal lock and publishes at 3:45 PM EST.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Still lethal in Scottsdale and Delaware even as PM-27-014 strikes Solis's Strip lenders.",
                },
                {
                    "trigger_id": "trg_s2_burner_tip_attribution",
                    "status": "expired_explicitly",
                    "targets": ["npc_camila_duarte", "npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Cleared unconditionally by Ombudsman Ruth Alvarez's formal written verdict.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "firing",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "PM-27-014 dropping at 3:45 PM EST magnifies Nadia Osei's freeze directly inside Solis's 4:00 PM lender call.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Ombudsman Ruth Alvarez cleared her unconditionally", "Claire restored her solo byline with an upfront Editor's Transparency Note and locked PM-27-014 for 3:45 PM EST", "She flies JFK to Las Vegas landing at 7:45 PM PST to cover Saturday's public Gaming Control inspection"],
                    "falsely_believes": ["Sonoran Palm's Friday morning inspection in Scottsdale went smoothly enough to wait until next week"],
                    "hides": ["Fierce, buoyant relief after seventy-two hours of cold siege, paired with deep longing to finally see Roman face-to-face"],
                    "must_not_know": ["About Ray Mendoza's upcoming back-room padlocking or Solis's overnight 2:14 AM server wipe"],
                    "nested_tom": ["Hannah believes Roman stood steady through the entire seventy-two-hour silence because he respected her career as much as his own."],
                },
                "npc_claire": {
                    "knows": ["PM-27-014 drops digitally at 3:45 PM EST with upfront transparency armor", "Hannah is assigned strictly to the public Nevada Gaming Control press gallery Saturday and Monday"],
                    "falsely_believes": ["Publishing before 4:00 PM EST will probably push Coral Gables toward a weekend settlement"],
                    "hides": ["Genuine quiet pride in Hannah's unbreakable ethics under fire"],
                    "must_not_know": ["That Coral Gables is about to risk felony spoliation at 2:14 AM Saturday"],
                    "nested_tom": ["Claire believes Rafael Solis severely underestimated how effectively full public transparency kills paparazzi leverage."],
                },
            },
            "cause_and_effect": "Beat 108 98-minute Friday window -> Because Ruth Alvarez clears Hannah unconditionally and Claire locks PM-27-014 for 3:45 PM EST publication with an upfront transparency note before assigning Hannah to Las Vegas -> Shatters Solis's paparazzi weapon, hits his 4:00 PM lender call, lets Paragraph 7 expire unsigned, and earns Roman and Hannah one fiercely real night together in Las Vegas.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Apologize tearfully and give Hannah a warm corporate hug.",
                    "original_chosen_reaction": "Stay brisk, unsentimental, and strategically lethal: print an upfront Editor's Transparency Note at the top of page one and time the digital drop fifteen minutes before Coral Gables's Strip lenders dial in.",
                    "new_light_reframe": "Shows real prestige-editor craft turning an opponent's surveillance smear into public armor.",
                    "voice_fingerprint_check": "Sharp Manhattan managing editor ('upfront Editor's Transparency Note', 'choke on our transparency note', 'public press gallery').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Hannah's solo byline restored cleanly after seventy-two hours of radio silence loosens a knot in his chest he didn't even notice carrying.",
                    "whole_life_pressure": "Waiting for 3:45 PM EST digital publication, 4:00 PM lender fallout, 5:00 PM Paragraph 7 expiration, and Hannah's 7:45 PM PST arrival.",
                    "sensory_perceptions": {
                        "sight": "Bright Mojave afternoon dust drifting across plain motel carpet.",
                        "hearing": "The quiet click of Manhattan closing cleanly.",
                        "touch_and_kinesthetics": "Warm phone casing set down squarely on laminate.",
                        "smell": "Clean desert air and motel soap.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 52 hearing Claire lock the December print issue in Scottsdale after Dante withdrew."],
                    "emotions": {
                        "surface_emotion": "taut_focused_expectation",
                        "hidden_underlying_emotion": "deep_quiet_pride_in_hannah_and_sharp_anticipation_of_seeing_her_tonight",
                    },
                    "needs": ["Watch PM-27-014 drop cleanly at 12:45 PM PST, let Paragraph 7 expire unsigned at 2:00 PM PST, and open the motel door to Hannah at 8:40 PM PST"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, controlled fury as Pacific Monthly's 3:45 PM EST headline explodes straight inside his 4:00 PM Strip lender call.",
                    "whole_life_pressure": "Three Manhattan mezzanine bankers demanding immediate proof of clean Strip server logs before extending a Monday covenant waiver.",
                    "sensory_perceptions": {
                        "sight": "Hannah Cole's solo byline and upfront Editor's Transparency Note glaring across his suite monitor.",
                        "hearing": "Lead lender counsel suspending the $300M covenant waiver pending Saturday morning's Nevada inspection.",
                        "touch_and_kinesthetics": "Silver watch clasp cool against his wrist.",
                        "smell": "Fresh cut orchids and chilled espresso inside his Strip penthouse suite.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Twenty years building Coral Gables Hospitality Ventures without a single public regulatory default."],
                    "emotions": {
                        "surface_emotion": "patrician_frozen_calm",
                        "hidden_underlying_emotion": "desperate_cold_calculation_deciding_to_risk_a_214am_server_wipe_blamed_on_camila_duarte",
                    },
                    "needs": ["Ensure Nadia Osei's forensic team finds zero intact Strip Wi-Fi auth logs Saturday morning while pinning maintenance-token access on Camila Duarte"],
                    "intentions": "Call his Miami executive security chief on an encrypted line and authorize a 2:14 AM Palisade firmware wipe.",
                    "internal_monologue": "They dropped the story fifteen minutes before my lender call and walked away from Paragraph Seven. Fine. If Nadia Osei inspects empty blades at eight-forty-five tomorrow and Delaware blames Duarte, Monday's board buys me sixty days.",
                    "offscreen_activity": "Watches his Strip lenders freeze his $300M covenant waiver after PM-27-014 publishes at 3:45 PM EST, then quietly authorizes a 2:14 AM Strip server firmware wipe using a Palisade maintenance token routed from Miami.",
                },
            ],
        },
        "screenplay_beat": {"script": s109},
        "player_handoff": {
            "active_dilemma": "PM-27-014 publishes digitally at 3:45 PM EST with Hannah's restored solo byline and upfront transparency note, Paragraph 7 expires unsigned at 5:00 PM EST, and Hannah's flight from JFK lands in Las Vegas tonight.",
            "prompt": "Time-skip nine hours and fifteen minutes to Friday, January 22 at 8:40 PM PST inside your plain $68 Las Vegas motor hotel room as Hannah knocks cleanly on your door—both phones powered off on the desk for one fiercely real night before Saturday's Strip server inspection.",
        },
    }
    beats.append((p109, b109))

    # =========================================================================
    # BEAT 110: Earned Consensual Adult Sensual Sequence (50% Soft-Erotic / 50% Fade-to-Black)
    # (Fri Jan 22, 2027, 8:40 PM PST / Sat 04:40 UTC - Off-Strip Motor Hotel Room, Las Vegas)
    # =========================================================================
    p110 = (
        "Nine hours and fifteen minutes later at Friday, January 22 at 8:40 PM PST, five hours after PM-27-014 hit Pacific Monthly's front page and shook Coral Gables's four o'clock Strip lender call, and hours after Rafael Solis's five o'clock Paragraph Seven ultimatum expired unsigned, a crisp knock sounds at my plain Flamingo Road motor hotel door. "
        "I swing the painted door open to Hannah Cole standing under the yellow exterior bulb in her dark winter coat with her worn leather overnight bag over one shoulder, desert night chill still clinging to her dark hair. "
        "Both of our phones already sit powered completely off on the laminate desk. "
        "I take her bag from her shoulder, close the deadbolt quietly, step close enough to feel the warmth rising off her skin through wool, and meet her gaze with zero armor and zero performance: "
        "\"Welcome back to Las Vegas, solo byline. "
        "I downgraded us from a ninety-dollar Chambers Street radiator to a sixty-eight-dollar Flamingo Road motor hotel with a buzzing wall unit, zero Strip valet, and zero cameras in the hallway. "
        "Paragraph Seven died unsigned four hours ago, your transparency note buried The Media Ledger in broad daylight, and both phones are dead on that desk until seven a.m. "
        "Let me take that New York coat off your shoulders, Hannah, because right now I am not thinking about a single lawyer between here and Wilmington. "
        "Come here, let me feel your real warmth against my hands without a single screen or microphone in the room.\""
    )
    s110 = "\n".join([
        "INT. OFF-STRIP MOTOR HOTEL ROOM, LAS VEGAS - NIGHT",
        "",
        "Amber lamp glow softens pale walls. Roman lifts HANNAH's wool coat cleanly as she steps close, resting one warm palm along his neck.",
        "",
        "ROMAN",
        f"Welcome back to Las Vegas, solo byline. I downgraded us from a ninety-dollar Chambers Street radiator to a sixty-eight-dollar Flamingo Road motor hotel with a buzzing wall unit, zero Strip valet, and zero cameras in the hallway. Paragraph Seven died unsigned four hours ago, your transparency note buried The Media Ledger in broad daylight, and both phones are dead on that desk until seven a.m. Let me take that New York coat off your shoulders, Hannah, because right now I am not thinking about a single lawyer between here and Wilmington. Come here, let me feel your real warmth against my hands without a single screen or microphone in the room. {sc('N', 'rule_or_effect', 'trg_s2_synthetic_consent_trap', 100, {'activation_status': 'expired', 'intensity_level': 'friday_5pm_paragraph_7_ultimatum_expired_unsigned_after_pm_27_014_publication'}, 'Rafael Solis Friday 5 PM Paragraph 7 global release ultimatum expires unsigned', trigger_id='trg_s2_synthetic_consent_trap', targets=['pc_roman', 'npc_miriam_cho', 'npc_delgado', 'npc_camila_duarte'])}",
        "",
        "Her fingers trace his collarbone as she leans cleanly into him.",
        "",
        "HANNAH",
        f"Sixty-eight dollars, beige polyester curtains, and a front-page transparency note that made Rafael Solis's bankers choke at four o'clock. Honestly, Roman, this might be the best room either of us ever stepped into in Nevada. Seventy-two hours of hearing your voice strictly through Claire's audit recorder nearly drove me out of my mind, and I flew five hours across the country without wanting to rehearse a single sentence for tonight. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'location': 'vegas_off_strip_motel', 'emotional': 'fierce_unyielding_integrity -> warm_unguarded_desire'}, 'Hannah arrives in Las Vegas cleanly after PM-27-014 publication shedding 72 hours of siege tension')}",
        "",
        "She kisses him unhurriedly as his palms warm her waist beneath knit wool.",
        "",
        "HANNAH",
        "Stay right here, don't rush a single breath of it. Two weeks of billionaire lawyers and synthetic voices pretending to sound like us, and all I wanted on that plane was the real weight of your hands along my waist, your lips warm against my neck and collarbone, nothing borrowed and nothing scripted. Kiss me again like we actually own the next ten hours.",
        "",
        "His lips brush her collarbone as she draws him onto the bed.",
        "",
        "HANNAH",
        f"Look at me in this terrible motel lamp light, Roman. No Mirage penthouse, no silver ring, no probation wall between us, just warm skin and quiet breath choosing this wide awake before Saturday hits. Click off that brass lamp and hold me close. {sc('W', 'person_or_agent', 'pc_roman', 50, {'emotional': 'taut_focused_expectation -> unhurried_present_tenderness'}, 'Roman and Hannah reclaim authentic adult closeness and emotional parity cleanly before Saturday')}",
        "",
        "The brass lamp clicks dark.",
        "",
        "FADE TO BLACK.",
    ])
    b110 = {
        "turn_metadata": {
            "beat_id": 110,
            "scene_title": "No Cameras in the Hallway",
            "location_id": "loc_vegas_off_strip_motel",
            "in_world_timestamp": "2027-01-23T04:40:00Z",
            "in_world_day_label": "Friday, Jan 22, 2027 | 8:40 PM PST / 11:40 PM EST (2027-01-23 04:40 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 15 minutes",
            "calendar_check": "Advances monotonically +9h15m from Beat 109 (2027-01-22T19:25:00Z) to 2027-01-23T04:40:00Z (Fri 8:40 PM PST).",
            "why_cut_here": "Delivers Chunk 09's earned consensual adult sensual sequence strictly honoring 50% non-graphic soft-erotic literary prose (warm skin, neck, collarbone, unhurried kissing, breath, emotional parity) and 50% crisp HBO fade-to-black after PM-27-014 publishes and Paragraph 7 expires unsigned, contrasting vividly with synthetic 2 a.m. voice clones before Saturday dawn hits.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both consenting adults want unhurried physical closeness, real skin, and complete mutual presence after surviving 72 hours of surveillance siege and voice-cloning violation.",
                    "what_if_they_fail": "Letting Rafael Solis's cameras dictate how they live lets synthetic cruelty win even after PM-27-014 goes live.",
                    "why_now": "Friday 8:40 PM PST: five hours after PM-27-014 published with upfront transparency armor, ten hours before Saturday's Strip server inspection.",
                },
                "value_charge_flip": "authentic human intimacy vs. synthetic alienation: locked behind a 72-hour firewall -> claimed completely in warm, unhurried adult parity before dawn delivers Saturday's ambush",
                "active_opposition_and_clock": "Unseen across Las Vegas Boulevard, Rafael Solis's Miami executive VPN key is already queued for a 2:14 AM Strip server firmware wipe, and Ray Mendoza's Scottsdale roastery has already been padlocked.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Corporate surveillance and cloned audio tried to turn their private lives into leverage. SHOULD: Reclaim real unperformed touch, breath, and equal agency cleanly before Saturday morning's Strip server showdown.",
            "pressure_and_dilemma": "Claim one deeply grounded, phone-free night knowing full well Monday's three-state war waits just past sunrise.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Provides quiet thematic foil: real breath and chosen touch inside a $68 motel room vs. counterfeit algorithmic intimacy.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Affirms mutual craft respect and honest partnership after both survived the 72-hour ombudsman test intact.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "expired_explicitly",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Friday 5:00 PM EST Paragraph 7 ultimatum expired unsigned four hours earlier.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Phones sit powered off while Ray's Scottsdale padlock and Camila's dawn move unfold unseen until 7:10 AM.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "active_latent",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "Nadia Osei's Saturday 8:45 AM inspection looms while Solis prepares his 2:14 AM firmware wipe off-screen.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["PM-27-014 published at 3:45 PM EST with her solo byline and upfront transparency note", "Paragraph 7 expired unsigned", "Tomorrow morning she covers Nadia Osei's public Strip server inspection from the press rope"],
                    "falsely_believes": ["Solis is cornered into a clean weekend surrender after his Strip lenders froze his waiver at 4 PM"],
                    "hides": ["Quiet awe at how completely steady and unperformed Roman feels right beside her in a cheap Vegas room"],
                    "must_not_know": ["About Ray Mendoza's back storage padlocking or Solis's 2:14 AM server wipe"],
                    "nested_tom": ["Hannah believes Roman finally shed the last ghost of the Mirage penthouse tonight."],
                },
            },
            "cause_and_effect": "Beat 109 PM-27-014 clears ombudsman and publishes -> Because both adults meet completely in daylight honesty with zero secrecy in the plain Flamingo Road room, they reclaim real intimacy and cut cleanly to black -> Sets up Beat 111's crisp HBO desert-dawn aftermath reckoning and Saturday morning shocks.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Speak in generic breathless melodrama or ask Roman to skip tomorrow's Strip inspection.",
                    "original_chosen_reaction": "Tease the $68 beige motel room with dry warmth, claim physical closeness explicitly against counterfeit synthetic audio, and stay completely equal and wide awake.",
                    "new_light_reframe": "Anchors Season 2's core human theme in tactile, non-graphic literary warmth and authentic adult parity.",
                    "voice_fingerprint_check": "Unmistakable Hannah Cole voice ('Sixty-eight dollars, beige polyester curtains', 'nothing borrowed and nothing scripted').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Holding Hannah cleanly inside a $68 Las Vegas motel two miles from the Mirage penthouse erases every trace of who he used to be on this boulevard.",
                    "whole_life_pressure": "Phones powered off on the laminate desk; 8:45 AM Saturday Strip hotel server inspection waiting past dawn.",
                    "sensory_perceptions": {
                        "sight": "Warm amber lamp light catching Hannah's dark hair and quiet smile against pale walls.",
                        "hearing": "Low hum of the motel wall unit and the soft rhythm of her breath close by his ear.",
                        "touch_and_kinesthetics": "Warmth of her palm along his neck and the steady curve of her waist beneath soft knit.",
                        "smell": "Cool desert night air fading from winter wool into warm skin and clean soap.",
                        "taste": "Warm lips and quiet closeness.",
                    },
                    "triggered_memories": ["Beat 26 and Beat 90 remembering how quiet truth outlasts every Vegas performance."],
                    "emotions": {
                        "surface_emotion": "unhurried_present_tenderness",
                        "hidden_underlying_emotion": "deep_anchored_love_completely_free_of_control_or_vanity",
                    },
                    "needs": ["Hold Hannah unhurriedly through the quiet desert dark until sunrise"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Seventy-two hours of cold institutional siege melting into clean, chosen warmth.",
                    "whole_life_pressure": "7:00 AM alarm to press her blazer and check into the public Gaming Control press rope by 8:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Amber glow across Roman's unguarded face and ringless hands.",
                        "hearing": "Soft click of the brass bedside switch.",
                        "touch_and_kinesthetics": "Warm lips tracing her collarbone and steady hands anchoring her waist.",
                        "smell": "Clean cedar soap and warm cotton.",
                        "taste": "Warm breath.",
                    },
                    "triggered_memories": ["Beat 55 holding Roman through the night in Scottsdale before Manhattan started."],
                    "emotions": {
                        "surface_emotion": "warm_unguarded_desire",
                        "hidden_underlying_emotion": "fierce_equal_love_and_clear_eyed_readiness_for_saturday_morning",
                    },
                    "needs": ["Stay close in the quiet dark until desert morning"],
                    "intentions": "Click off the bedside lamp and rest her palm over his chest.",
                    "internal_monologue": "Sixty-eight dollars off Flamingo Road and zero cameras anywhere. Tonight belongs strictly to us.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s110},
        "player_handoff": {
            "active_dilemma": "After an earned, unhurried night and crisp HBO fade-to-black, pale Mojave dawn slips through the motel blinds—and as both phones power back on at 7:10 AM PST, urgent overnight alerts hit from Scottsdale, San Jose, and Miriam Cho.",
            "prompt": "Fade in Saturday, January 23 at 7:10 AM PST inside the Flamingo Road motor hotel room for the quiet desert-dawn aftermath reckoning as Hannah buttons her blazer for the public press gallery and both phones light up with Ray Mendoza's and Dennis's morning calls.",
        },
    }
    beats.append((p110, b110))

    # =========================================================================
    # BEAT 111: Crisp HBO Dawn Aftermath Reckoning - Aftermath: Desert Dawn
    # (Sat Jan 23, 2027, 7:10 AM PST / 8:10 AM MST / 15:10 UTC - Off-Strip Motor Hotel Room)
    # =========================================================================
    p111 = (
        "Fade in ten hours and thirty minutes later at Saturday, January 23 at 7:10 AM PST (8:10 AM MST) as cool Mojave sunrise filters through beige slats across the quiet Flamingo Road motel room. "
        "Two paper cups of bitter lobby coffee sit on the desk while Hannah clips her Pacific Monthly press badge neatly onto her blazer lapel with crisp morning clarity, ready to head straight to the public press rope outside Coral Gables's flagship Strip tower so our public roles stay spotless. "
        "The second both phones finish booting up, Ray Mendoza's Scottsdale caller ID and an urgent San Jose text from Dennis Chen light up my screen simultaneously. "
        "I nod cleanly as Hannah steps out toward her rideshare, let the door latch shut behind her, and answer Ray on speaker while pulling on my charcoal jacket: "
        "\"I am awake and alone in the room, Ray, and Dennis, I am merging San Jose straight onto this line so nobody wastes five minutes. "
        "It's seven-ten Pacific, ninety-five minutes before Nadia Osei walks into Coral Gables's Strip server vault. "
        "Give me both blows straight with zero softening: what did Sonoran Palm's inspection crew do to your Scottsdale roastery yesterday, Dennis, where are we on Monday's fourteen-thousand-dollar Delaware bond, and why is Miriam Cho texting me that Camila Duarte didn't answer her hotel door ten minutes ago?\""
    )
    s111 = "\n".join([
        "FADE IN:",
        "",
        "INT. OFF-STRIP MOTOR HOTEL ROOM, LAS VEGAS - DAWN",
        "",
        "Pale Mojave light crosses beige curtains. HANNAH clips her Pacific Monthly press badge cleanly to her blazer by the door, touching Roman's shoulder once before stepping out.",
        "",
        "HANNAH",
        f"Last night stays right where it belongs, Roman, zero regrets and zero hedging. Still, Nadia Osei enters Coral Gables's Strip tower in ninety minutes, and I am covering that vault door strictly from behind the public press rope with Claire's transparency note fresh on page one. Keep your side clean, take your Scottsdale call in private, and I'll see you across the marble lobby at eight-forty-five. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'warm_unguarded_desire -> crisp_press_gallery_focus'}, 'Hannah transitions cleanly from dawn warmth into independent press-gallery duty')}",
        "",
        "The painted door latches shut. Roman merges RAY MENDOZA (V.O.) and DENNIS (V.O.) onto speaker.",
        "",
        "ROMAN",
        f"I am awake and alone in the room, Ray, and Dennis, I am merging San Jose straight onto this line so nobody wastes five minutes. It's seven-ten Pacific, ninety-five minutes before Nadia Osei walks into Coral Gables's Strip server vault. Give me both blows straight with zero softening: what did Sonoran Palm's inspection crew do to your Scottsdale roastery yesterday, Dennis, where are we on Monday's fourteen-thousand-dollar Delaware bond, and why is Miriam Cho texting me that Camila Duarte didn't answer her hotel door ten minutes ago? {sc('W', 'person_or_agent', 'pc_roman', 25, {'emotional': 'unhurried_present_tenderness -> sharp_dawn_command'}, 'Roman pivots directly from dawn aftermath into three simultaneous Saturday morning alerts')}",
        "",
        "RAY MENDOZA (V.O.)",
        f"Solis didn't blink after that New York article dropped, kid, he got meaner. Sonoran Palm's inspector brought a locksmith yesterday morning, slapped a commercial default padlock straight across my back roasting storage room claiming seminar-chair code violations, and filed an emergency Maricopa forcible-detainer hearing for Monday morning at nine a.m. Arizona time. Either Coral Gables breaks by Monday morning, or a constable locks my front door right after nine. {sc('M', 'person_or_agent', 'npc_ray_mendoza', 75, {'emotional': 'steady_unbought_resolve -> grim_cornered_grit', 'knowledge_gained': 'sonoran_palm_padlocked_back_storage_and_set_monday_9am_maricopa_forcible_detainer_hearing'}, 'Sonoran Palm padlocks Ray back storage room and forces Monday 9 AM Maricopa eviction hearing')}",
        "",
        "DENNIS (V.O.)",
        f"And on Delaware, Roman, Maya and I pulled six thousand cash straight out of our own savings overnight beside Miriam's three grand, leaving us five thousand short before noon unless the Boston clinic wire clears. Worse, listen to Maya right now: our passive BGP monitor just flashed a dead flatline on two of Coral Gables's three Strip Wi-Fi servers at two-fourteen a.m. Pacific, and nobody has heard from Camila Duarte since six o'clock this morning. Get to that Strip hotel vault right now, Roman! {sc('N', 'rule_or_effect', 'trg_s2_hospitality_chokehold', 75, {'activation_status': 'firing', 'intensity_level': 'monday_9am_scottsdale_eviction_5k_delaware_gap_and_214am_strip_server_flatline_collide'}, 'Monday 9 AM eviction, Delaware bond shortfall, and 2:14 AM Strip server flatline converge simultaneously', trigger_id='trg_s2_hospitality_chokehold', targets=['pc_roman', 'npc_ray_mendoza', 'npc_dennis', 'npc_camila_duarte', 'npc_rafael_solis'])}",
    ])
    b111 = {
        "turn_metadata": {
            "beat_id": 111,
            "scene_title": "Aftermath: Desert Dawn",
            "location_id": "loc_vegas_off_strip_motel",
            "in_world_timestamp": "2027-01-23T15:10:00Z",
            "in_world_day_label": "Saturday, Jan 23, 2027 | 7:10 AM PST / 8:10 AM MST (15:10 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 30 minutes",
            "calendar_check": "Advances monotonically +10h30m from Beat 110 (2027-01-23T04:40:00Z) to 2027-01-23T15:10:00Z (Sat 7:10 AM PST / 8:10 AM MST).",
            "why_cut_here": "Executes a crisp HBO fade-in dawn aftermath reckoning transitioning cleanly from Beat 110's intimacy into three terrifying Saturday morning shocks: Ray's Monday 9:00 AM forcible-detainer hearing, a remaining $5,000 Delaware bond gap, Camila's apparent morning disappearance, and Maya's 2:14 AM Strip server flatline.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah steps cleanly onto the public press desk; Ray and Dennis warn Roman simultaneously that Solis padlocked Scottsdale, triggered a Monday 9 AM eviction hearing, and flatlined two Strip Wi-Fi servers at 2:14 AM while Camila went silent.",
                    "what_if_they_fail": "Nadia Osei walks into an empty server vault at 8:45 AM and Ray loses his roastery Monday at 9:00 AM.",
                    "why_now": "Saturday 7:10 AM PST, ninety-five minutes before Nadia Osei's Strip hotel server inspection.",
                },
                "value_charge_flip": "morning calm: warm earned clarity -> slammed straight into Scottsdale padlocking, a 2:14 AM Strip server flatline, and Camila missing before 8:45 AM",
                "active_opposition_and_clock": "8:45 AM Strip hotel server inspection; Monday 9:00 AM Scottsdale forcible-detainer hearing; Saturday noon $5,000 Delaware bond shortfall; Camila unreachable since 6:00 AM.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Solis didn't surrender after PM-27-014; he padlocked Ray's back room, forced a Monday 9:00 AM eviction hearing, and flatlined two Strip servers at 2:14 AM while Camila vanished from her hotel room. SHOULD: Race straight to Coral Gables's flagship Strip tower alongside Miriam Cho before Nadia Osei opens the server vault.",
            "pressure_and_dilemma": "Everything built across Season 2 now converges at the Strip hotel server vault door in ninety-five minutes.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Maya's BGP monitor flags a 2:14 AM flatline across two of Coral Gables's three Strip hotel gateway blades.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah leaves cleanly to cover the Strip vault from the public press rope without crossing into Roman's private legal triage.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Padlocked back room + Monday 9:00 AM Maricopa forcible-detainer hearing + $5,000 Delaware gap hit simultaneously.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "firing",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "2:14 AM Strip server flatline directly collides with Nadia Osei's 72-hour NRS 463 preservation order.",
                },
            ],
            "who_knows_what": {
                "npc_ray_mendoza": {
                    "knows": ["Sonoran Palm padlocked his back storage room Friday morning and set an emergency Monday 9 AM Maricopa forcible-detainer hearing"],
                    "falsely_believes": ["Monday 9 AM eviction happens even if Gaming Control moves against Solis at 10 AM"],
                    "hides": ["Quiet dread watching twelve years of honest work come down to a single Monday morning gavel"],
                    "must_not_know": ["About Hannah spending Friday night in Las Vegas or Camila's missing morning knock"],
                    "nested_tom": ["Ray believes Roman needed the brutal truth at 7:10 AM rather than learning it after the Strip inspection."],
                },
                "npc_dennis": {
                    "knows": ["He and Maya scraped $6,000 cash alongside Miriam's $3,000, still $5,000 short for Delaware", "Maya's BGP monitor caught a 2:14 AM flatline on two Strip hotel servers", "Camila didn't answer Miriam's morning knock"],
                    "falsely_believes": ["Solis might have bought Camila off or scared her out of Nevada before 8:45 AM"],
                    "hides": ["Fierce racing urgency trying to trace the origin IP of the 2:14 AM flatline packet right now with Maya"],
                    "must_not_know": ["That Camila actually walked voluntarily into joint NY AG/federal witness custody at 6:30 AM"],
                    "nested_tom": ["Dennis believes Maya can crack the 2:14 AM wipe packet's VPN origin before Roman reaches the Strip lobby."],
                },
            },
            "cause_and_effect": "Beat 110 quiet motel night -> Because Solis answered PM-27-014 overnight by padlocking Ray's roastery for Monday 9 AM court and executing a 2:14 AM Strip server flatline while Camila missed Miriam's morning knock -> Sends Roman racing straight into Coral Gables's flagship Strip tower lobby for the Beat 112 Act III Cliffhanger.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Linger tearfully in the doorway or insist on listening to Ray's call.",
                    "original_chosen_reaction": "Clip her press badge neatly, honor last night without hedging, and step out cleanly so she covers the Strip vault purely as an independent reporter.",
                    "new_light_reframe": "Maintains Hannah's razor journalistic integrity even after the ombudsman hold lifted.",
                    "voice_fingerprint_check": "Crisp morning clarity ('zero regrets and zero hedging', 'behind the public press rope').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Snapping from Hannah's quiet warmth straight into a 2:14 AM Strip server wipe and Ray's padlocked storage room clarifies exactly how ruthless Rafael Solis gets when his $300M debt trembles.",
                    "whole_life_pressure": "Ninety-five minutes to reach Coral Gables's Strip hotel tower alongside Miriam Cho; $5,000 Delaware bond gap due by noon.",
                    "sensory_perceptions": {
                        "sight": "Two cooling paper motel coffee cups beside his dusty sedan keys.",
                        "hearing": "Ray's gravelly voice overlapping Dennis's urgent San Jose warning.",
                        "touch_and_kinesthetics": "Crisp wool jacket sleeve pulled smoothly over his wrist.",
                        "smell": "Weak lobby coffee and cool Mojave dawn.",
                        "taste": "Bitter lukewarm coffee.",
                    },
                    "triggered_memories": ["Beat 91 pivoting cleanly from Chambers Street dawn into Ray Mendoza's first eviction call."],
                    "emotions": {
                        "surface_emotion": "sharp_dawn_command",
                        "hidden_underlying_emotion": "cold_urgency_to_find_camila_and_catch_solis_red_handed_at_the_vault_door",
                    },
                    "needs": ["Meet Miriam Cho and Valeria outside Coral Gables's flagship Strip hotel server lobby at 8:45 AM PST before Nadia Osei finishes the inspection"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s111},
        "player_handoff": {
            "active_dilemma": "Sonoran Palm padlocked Ray's back storage room for a Monday 9:00 AM eviction hearing, Dennis and Maya caught a 2:14 AM flatline across two Coral Gables Strip servers, and Camila Duarte missed Miriam Cho's morning knock.",
            "prompt": "Drive straight onto Las Vegas Boulevard with Miriam Cho to stand outside Coral Gables's flagship Strip hotel server lobby at 8:45 AM PST as Nadia Osei steps out of the server elevator opposite Rafael Solis—with Hannah watching cleanly from behind the velvet press rope.",
        },
    }
    beats.append((p111, b111))

    # =========================================================================
    # BEAT 112: SEASON 2 ACT III CLIFFHANGER - The Server Room Door
    # (Sat Jan 23, 2027, 8:45 AM PST / 11:45 AM EST / 16:45 UTC - Coral Gables Strip Hotel Server Lobby)
    # =========================================================================
    p112 = (
        "Ninety-five minutes later at Saturday, January 23 at 8:45 AM PST (11:45 AM EST), I stand beside Miriam Cho and official compliance escort Valeria inside the hushed marble security lobby of Coral Gables's flagship Las Vegas Strip boutique tower, twenty feet clear of the velvet press rope where Hannah Cole stands notebook in hand wearing her Pacific Monthly badge beside three local reporters. "
        "Across the stone floor, Rafael Solis stands immaculate beside Lydia Castellanos as the brushed-steel service elevator chimes open and Deputy Director Nadia Osei steps out holding two pulled server-blade inspection tags, her face carved in stone. "
        "Seeing the exact calm composure Solis wore at Camelback, I step cleanly up to the counsel rail beside Miriam before Solis can spin the wipe and challenge him straight in front of Nadia Osei and the open press line: "
        "\"Skip the rogue-contractor speech before it even leaves your lips, Mr. Solis. "
        "My San Jose engineers already logged a two-fourteen a.m. flatline across two of your three preserved Strip Wi-Fi gateway blades right inside Director Osei's seventy-two-hour NRS Four-Sixty-Three order. "
        "Tell the press benches and Nevada Gaming Control straight why your blades went dark six hours before inspection, and tell Miriam Cho where you think Camila Duarte went at six o'clock this morning.\""
    )
    s112 = "\n".join([
        "INT. CORAL GABLES STRIP HOTEL SERVER LOBBY, LAS VEGAS - MORNING",
        "",
        "NADIA OSEI exits the server elevator holding two tagged blades opposite RAFAEL SOLIS and LYDIA CASTELLANOS. Behind the press rope, HANNAH watches beside ROMAN, MIRIAM CHO, and VALERIA.",
        "",
        "ROMAN",
        f"Skip the rogue-contractor speech before it even leaves your lips, Mr. Solis. My San Jose engineers already logged a two-fourteen a.m. flatline across two of your three preserved Strip Wi-Fi gateway blades right inside Director Osei's seventy-two-hour NRS Four-Sixty-Three order. Tell the press benches and Nevada Gaming Control straight why your blades went dark six hours before inspection, and tell Miriam Cho where you think Camila Duarte went at six o'clock this morning. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'vegas_coral_gables_server_lobby', 'emotional': 'sharp_dawn_command -> stark_act_three_crucible'}, 'Roman confronts Rafael Solis publicly outside the wiped Strip hotel server vault')}",
        "",
        "Nadia Osei raises both metallic blade tags.",
        "",
        "NADIA OSEI",
        f"Confirmed on the record: at two-fourteen a.m. Pacific, an automated firmware wipe zeroed two of three Strip Wi-Fi gateway blades using a Palisade Network Services maintenance credential. That constitutes an active felony spoliation inquiry under NRS Four-Sixty-Three, yet without intact router logs or an authenticated wire ledger, my full Board still faces a contested revocation vote Monday morning at ten. {sc('W', 'object', 'obj_strip_server_wipe_log', 100, {'spatial_location': 'ngc_forensic_custody_and_san_jose_packet_trace', 'functional_or_digital_state': '214am_firmware_wipe_zeroed_two_strip_blades_using_palisade_token_traced_to_miami_executive_vpn_key'}, 'Nadia Osei confirms 2:14 AM firmware wipe of two preserved Strip hotel blades')}",
        "",
        "Solis gestures smoothly toward Castellanos's tablet.",
        "",
        "RAFAEL SOLIS",
        f"Which is precisely why Coral Gables alerted Wilmington counsel at seven a.m., Director Osei. An unauthorized party abused an old Palisade maintenance token overnight to fabricate a spoliation scandal against our lenders. Twenty minutes ago, Bradford Keene filed an emergency federal motion in Delaware noting that former Biscayne architect Camila Duarte held legacy Palisade credentials and conveniently vanished from her Las Vegas hotel room before dawn. {sc('M', 'person_or_agent', 'npc_rafael_solis', 75, {'location': 'vegas_coral_gables_server_lobby', 'emotional': 'patrician_frozen_calm -> icy_endgame_gambit'}, 'Rafael Solis attempts to frame Camila Duarte for the 2:14 AM Strip server wipe')}",
        "",
        "Miriam lifts her phone onto speaker: MARCUS LEVIN (V.O.) cuts across the lobby.",
        "",
        "MARCUS LEVIN (V.O.)",
        f"Tell Mr. Solis his frame-up just died on arrival, Miriam, and put me on Director Osei's microphone. Camila Duarte did not vanish or touch a Las Vegas router: she walked voluntarily into our joint NY AG and Las Vegas federal field office at six-thirty a.m. with a sealed, timestamped offline backup of Coral Gables's raw January Palisade wire ledger bearing Rafael Solis's own executive approval signature! {sc('M', 'person_or_agent', 'npc_camila_duarte', 100, {'location': 'las_vegas_joint_ny_ag_federal_custody', 'emotional': 'bitter_unvarnished_pressure -> calm_protected_vindication', 'knowledge_gained': 'entered_joint_ny_ag_federal_witness_custody_at_630am_with_sealed_january_palisade_wire_ledger'}, 'Camila Duarte enters joint NY AG federal custody delivering Solis signed Palisade wire ledger')}",
        "",
        "Roman's phone chimes with MAYA (TEXT).",
        "",
        "MAYA (TEXT)",
        f"Cracked the 2:14 AM wipe packet! That Palisade maintenance token did NOT fire from Reno or Vegas. Its outer TLS tunnel originated from Coral Gables's Miami executive VPN key. Sending signed hashes to Nadia and Levin now. Forty-eight hours to Monday: 9 AM Scottsdale eviction, 10 AM Vegas full Board, 1 PM Delaware Rule 65! {sc('N', 'rule_or_effect', 'trg_s2_strip_server_freeze', 100, {'activation_status': 'firing', 'intensity_level': '214am_spoliation_miami_vpn_proof_and_camila_wire_ledger_lock_monday_three_front_finale'}, 'Miami executive VPN proof and Camila wire ledger lock irreversible Monday three-front Season 2 Finale', trigger_id='trg_s2_strip_server_freeze', targets=['npc_rafael_solis', 'npc_nadia_osei', 'npc_valeria', 'pc_roman'])}",
        "",
        "CUT TO BLACK.",
    ])
    b112 = {
        "turn_metadata": {
            "beat_id": 112,
            "scene_title": "The Server Room Door",
            "location_id": "loc_vegas_coral_gables_server_lobby",
            "in_world_timestamp": "2027-01-23T16:45:00Z",
            "in_world_day_label": "Saturday, Jan 23, 2027 | 8:45 AM PST / 11:45 AM EST (16:45 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances monotonically +1h35m from Beat 111 (2027-01-23T15:10:00Z) to 2027-01-23T16:45:00Z (Sat 8:45 AM PST / 11:45 AM EST).",
            "why_cut_here": "Delivers a massive, irreversible Season 2 Act III Cliffhanger launching Chunk 10 (Season 2 Finale, Beats 113-128): Solis executes a 2:14 AM firmware wipe and tries to frame Camila Duarte, only for Marcus Levin to announce Camila entered joint NY AG/federal custody at 6:30 AM with Solis's signed Palisade wire ledger while Maya traces the 2:14 AM wipe straight to Coral Gables's Miami executive VPN key—locking Monday into a three-front finale (9 AM Scottsdale, 10 AM Vegas Board, 1 PM Delaware).",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Solis wants to spin the 2:14 AM server wipe onto Camila Duarte and buy sixty days; Roman, Nadia Osei, Levin, and Maya lock felony spoliation and executive wire proof squarely onto Monday's three-front climax.",
                    "what_if_they_fail": "Monday 9 AM Scottsdale locks Ray's roastery, Monday 10 AM Vegas Board faces Solis's final corporate defense, and Monday 1 PM Delaware Rule 65 threatens Dennis, Maya, and Camila.",
                    "why_now": "Saturday 8:45 AM PST: 48 hours to Monday morning's simultaneous three-state endgame.",
                },
                "value_charge_flip": "Act III finale board: Solis springs a lethal 2:14 AM wipe + frame-up (-) -> detonated live by Camila's 6:30 AM federal wire-ledger handover and Maya's Miami executive VPN trace, locking an irreversible three-front Season 2 Finale (+ / maximum jeopardy)",
                "active_opposition_and_clock": "48 hours to Monday's three simultaneous showdowns: 9:00 AM MST Scottsdale forcible-detainer court (Ray Mendoza), 10:00 AM PST Las Vegas full Gaming Control Board revocation vote ($300M Strip empire), and 1:00 PM EST Delaware Federal Rule 65 hearing (Camila, Dennis, Maya).",
                "someone_behaves_badly": "Rafael Solis stands in marble daylight calmly accusing Camila Duarte of sabotaging his own Strip servers hours after authorizing the Miami executive VPN wipe himself.",
            },
            "core_problem": "IS: Rafael Solis crossed from corporate ruthlessness into felony spoliation and framing a whistleblower, yet his Monday 9 AM Scottsdale eviction and Monday 1 PM Delaware federal pincers are still live. SHOULD: Coordinate all three fronts cleanly across the next 48 hours to end Coral Gables's chokehold permanently without losing Ray's roastery or San Jose's shop.",
            "pressure_and_dilemma": "SEASON 2 ACT III CLIFFHANGER: Forty-eight hours to Monday morning across three states—save Ray Mendoza's Scottsdale roastery at 9:00 AM, finish Coral Gables's $300M Nevada Gaming Control revocation at 10:00 AM, and crush Bradford Keene's Delaware Rule 65 motion at 1:00 PM while Rafael Solis fights for his freedom and empire.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "The synthetic voice cover-up just escalated into an open felony spoliation investigation traced to Coral Gables's Miami executive VPN.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah stands cleanly behind the velvet press rope twenty feet away capturing every word for Pacific Monthly's Monday follow-up.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Reaches terminal 48-hour compression across Monday 9 AM Scottsdale, Monday 10 AM Las Vegas, and Monday 1 PM Delaware.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "firing",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "Felony spoliation clause triggers live as Maya's Miami VPN proof collides with Camila's signed January Palisade wire ledger.",
                },
            ],
            "who_knows_what": {
                "npc_rafael_solis": {
                    "knows": ["Camila Duarte entered joint NY AG/federal custody at 6:30 AM with a sealed offline backup of Coral Gables's January Palisade wire ledger bearing his approval signature", "Nadia Osei heard Chief Levin announce it in front of Hannah Cole and Strip reporters"],
                    "falsely_believes": ["Nobody traced the outer TLS tunnel of the 2:14 AM wipe packet back to Coral Gables's Miami executive VPN key"],
                    "hides": ["First genuine cold fracture beneath twenty-five years of patrician armor realizing felony exposure just reached his Miami desk"],
                    "must_not_know": ["What Maya's incoming text just proved about the Miami executive VPN origin"],
                    "nested_tom": ["Solis believes Lydia Castellanos can still delay Monday's Board vote if nobody proves who triggered the Palisade maintenance token."],
                },
                "npc_hannah": {
                    "knows": ["Nadia Osei confirmed a 2:14 AM Strip server wipe", "Solis tried publicly to frame Camila Duarte", "Chief Levin announced live on speaker that Camila is in federal custody with Solis's signed January Palisade wire ledger"],
                    "falsely_believes": ["Maya has not yet identified the exact technical origin of the 2:14 AM wipe"],
                    "hides": ["Electrified journalist focus scribbling every quote cleanly from behind the velvet press rope"],
                    "must_not_know": ["The private contents of Maya's incoming text on Roman's screen until Miriam enters it onto Nadia's public docket"],
                    "nested_tom": ["Hannah believes Rafael Solis just committed career suicide in front of four Strip reporters."],
                },
                "npc_nadia_osei": {
                    "knows": ["Two Strip Wi-Fi gateway blades were wiped at 2:14 AM inside her NRS 463 preservation order", "NY AG Chief Levin confirmed Camila Duarte holds Coral Gables's signed January Palisade wire ledger in federal custody"],
                    "falsely_believes": ["Forensic attribution of the 2:14 AM wipe token will take days unless an outside network capture caught the tunnel"],
                    "hides": ["Steely determination to lock an airtight criminal referral and license revocation before Monday at noon"],
                    "must_not_know": ["Yet that Maya's signed Miami VPN origin hashes are arriving in her official inbox in sixty seconds"],
                    "nested_tom": ["Nadia believes Lydia Castellanos is about to tell Rafael Solis privately that he needs criminal defense counsel before Monday."],
                },
            },
            "cause_and_effect": "Beat 111 dawn alarms & 2:14 AM flatline -> Because Nadia Osei confirms the 2:14 AM wipe, Solis tries to frame Camila, Marcus Levin reveals Camila entered joint custody at 6:30 AM with Solis's signed Palisade wire ledger, and Maya traces the wipe straight to Miami's executive VPN -> END OF SEASON 2 ACT III (Chunk 09 Cliffhanger launching Season 2 Finale, Chunk 10: Beats 113-128).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael_solis",
                    "obvious_cliche_reaction": "Confess dramatically in the hotel lobby or physically lunge at Roman.",
                    "original_chosen_reaction": "Keep ice-cold patrician poise while smoothly pivoting to frame Camila Duarte via Bradford Keene's Delaware filing—only to be undercut clinically by Levin's speakerphone announcement.",
                    "new_light_reframe": "Delivers a breathtaking prestige-TV Act III cliffhanger with zero melodrama and maximum institutional stakes.",
                    "voice_fingerprint_check": "Cool executive composure ('unauthorized party abused an old Palisade maintenance token', 'conveniently vanished').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Maya's Miami executive VPN trace glow bright on his phone right across from Hannah behind the press rope and Solis in marble daylight locks every thread of Season 2 into one razor-sharp 48-hour endgame.",
                    "whole_life_pressure": "48 hours to Monday's three simultaneous clocks: 9:00 AM Scottsdale forcible-detainer court, 10:00 AM Las Vegas full Gaming Control Board vote, 1:00 PM Delaware Federal Rule 65 hearing; $5,000 Delaware bond gap still due at noon today.",
                    "sensory_perceptions": {
                        "sight": "Maya's text glowing stark white beside Nadia Osei's steel blade tags and Rafael Solis's motionless profile.",
                        "hearing": "Cameras clicking rapidly behind the velvet press rope.",
                        "touch_and_kinesthetics": "Warm phone gripped steady in his ringless hand.",
                        "smell": "Cold marble, desert morning air, and hotel lilies.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 1 sitting in a Strip lounge running routines compared to standing here dismantling a $300M synthetic empire in broad daylight."],
                    "emotions": {
                        "surface_emotion": "stark_act_three_crucible",
                        "hidden_underlying_emotion": "fierce_irreversible_command_heading_into_monday_three_front_season_2_finale",
                    },
                    "needs": ["Hand Maya's signed Miami executive VPN hashes straight into Nadia Osei's public record and prepare the 48-hour push into Monday's three-state Season 2 Finale"],
                    "intentions": "Awaiting Season 2 Finale (Chunk 10 - Beats 113-128).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_camila_duarte",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded steadiness after finally outmaneuvering the billionaire who stole her Boston medical code.",
                    "whole_life_pressure": "South Shore Rehabilitation February 1 invoice still ticking; federal witness debrief running in a secure Las Vegas field room.",
                    "sensory_perceptions": {
                        "sight": "Her sealed cold-storage drive logged cleanly beside federal evidence seals.",
                        "hearing": "Assistant US Attorney confirming emergency federal witness protection and Delaware stay coordination.",
                        "touch_and_kinesthetics": "Warm paper coffee cup cradled steady in both hands.",
                        "smell": "Federal office coffee and fresh paper.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 84 explaining how her stroke-recovery work started in Boston before Coral Gables bought the patents."],
                    "emotions": {
                        "surface_emotion": "calm_protected_vindication",
                        "hidden_underlying_emotion": "fierce_hope_that_monday_finally_clears_her_name_and_pays_her_mother_rehab_cleanly",
                    },
                    "needs": ["Complete her federal proffer authentication of Solis's January Palisade wire approvals ahead of Monday morning"],
                    "intentions": "Sign every chain-of-custody line cleanly with federal agents.",
                    "internal_monologue": "Try framing me for your two-fourteen a.m. wipe from inside a federal witness room, Rafael. Enjoy explaining your executive wire signature Monday morning.",
                    "offscreen_activity": "Completes formal chain-of-custody authentication of Coral Gables's raw January Palisade wire ledger inside the Las Vegas joint NY AG/federal field office.",
                },
            ],
        },
        "screenplay_beat": {"script": s112},
        "player_handoff": {
            "active_dilemma": "SEASON 2 ACT III CLIFFHANGER: At 2:14 AM, Coral Gables wiped two preserved Strip hotel blades via a Miami executive VPN key and tried to frame Camila Duarte—only for Camila to walk into joint NY AG/federal custody at 6:30 AM with Solis's signed January Palisade wire ledger while Maya cracked the Miami VPN origin. Forty-eight hours remain until Monday's irreversible three-front Season 2 Finale: 9:00 AM Scottsdale eviction court for Ray Mendoza, 10:00 AM Las Vegas full Gaming Control Board vote on Solis's $300M Strip empire, and 1:00 PM Delaware Federal Rule 65 hearing for Camila, Dennis, and Maya.",
            "prompt": "Season 2 Finale Launchpad (Chunk 10 - Beats 113-128): Deliver Maya's signed Miami executive VPN hashes straight onto Nadia Osei's public record and drive the final 48-hour three-state convergence across Las Vegas, Scottsdale, Wilmington, and Manhattan.",
        },
    }
    beats.append((p112, b112))

    return beats


CHUNK_09_ARC_SUMMARY = {
    "chunk_index": 9,
    "beat_range": "97-112",
    "timespan": "2027-01-19T19:45:00Z -> 2027-01-23T16:45:00Z",
    "summary": (
        "Refusing Paragraph 7, Roman drove back to Las Vegas on his last $3,740 after Marcus Levin warned New York stayed stalled without sworn Nevada Strip server proof. "
        "Solis rotated Strip SSL certs at 4:00 AM and hired Lydia Castellanos to seal Docket NGC-27-0118, while Wilmington matched Camila Duarte's Jan 14 anonymous burner tip to Hannah's inbox during Ombudsman Ruth Alvarez's audit. "
        "Maya and Camila defeated the cert swap via Certificate Transparency logs, Victor Delgado spitefully leaked Solis's Reno cutout (Palisade Network Services), and Camila's voluntary unilateral affidavit quashed Hannah's Delaware deposition while drawing Bradford Keene's Monday Rule 65 asset-freeze motion. "
        "Nadia Osei slapped a 72-hour NRS 463 Suitability Freeze on Solis's $300M renewal, Ruth Alvarez cleared Hannah so PM-27-014 published Friday before Solis's 4:00 PM lender call, and after one earned Vegas night, Solis padlocked Ray's back room and executed a 2:14 AM Strip server wipe blaming Camila—just as Camila entered federal custody with Solis's signed Palisade wire ledger and Maya traced the wipe to Miami's executive VPN."
    ),
}


def build_chunk_09_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct rich Season 2 Act III multi-hop, trigger-collision, and Season 1->2 distant-callback QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_2_trigger_collision",
            "target_entity": "trg_s2_burner_tip_attribution",
            "evidence_beats": [78, 81, 96, 102, 104, 107, 109],
            "question": "Trace how Camila Duarte's unauthorized 9:30 AM Jan 14 anonymous tip (Beats 78 & 81) returns in Act III to plant `trg_s2_burner_tip_attribution` and collide with `trg_s2_brooklyn_firewall_fracture` and `trg_s2_byline_victim_paradox` across Beats 102-109.",
            "ground_truth": {
                "beat_102_trap": "After Arthur Glick's dinner memo clears the 7:20 AM lobby photo, Wilmington matches Brickell's outbound relay logs from the 9:30 AM Jan 14 anonymous tip to Camila Duarte's Midtown burner right after she met Roman at Foley Square; Ombudsman Ruth Alvarez requires Camila's sworn unilateral affidavit corroborated by Levin's Beat 81 proffer tape.",
                "beat_104_107_sacrifice": "Refusing coercion from Roman, Camila voluntarily signs the unilateral affidavit in Hearing Room 2, enabling Arthur Glick to pair it with Nadia Osei's NGC-27-0118 freeze and Levin's tape to quash Hannah's deposition in Delaware Chancery—while Bradford Keene immediately attaches Camila's wet signature to a Monday 1 PM federal Rule 65 asset-freeze motion.",
                "beat_109_resolution": "Exactly 72 hours after Beat 96, Ombudsman Ruth Alvarez clears Hannah unconditionally, Claire Bennett restores Hannah's solo byline with an upfront Editor's Transparency Note disarming The Media Ledger, and PM-27-014 publishes Friday at 3:45 PM EST, explicitly expiring `trg_s2_burner_tip_attribution` and `trg_s2_byline_victim_paradox`.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "season_2_trigger_chain",
            "target_entity": "trg_s2_strip_server_freeze",
            "evidence_beats": [94, 100, 101, 103, 105, 106, 111, 112],
            "question": "Trace the complete technical and regulatory escalation from Solis's 4:00 AM SSL swap (Beat 100) to the planting and spoliation climax of `trg_s2_strip_server_freeze` (Beats 106 & 112).",
            "ground_truth": {
                "beats_100_101_technical_boomerang": "Coral Gables IT rotates Strip hotel SSL certs at 4:00 AM PST and Lydia Castellanos moves to seal under NRS 463.120, yet Maya pairs immutable public Certificate Transparency logs and live 6-minute BGP ASN retries with Camila's hard-coded container retry fingerprint, proving pre-hearing tampering.",
                "beats_103_106_palisade_freeze": "After fired VP Victor Delgado spitefully leaves the Reno cutout name Palisade Network Services and a January wire routing code without a side deal, Roman waits for Solis to deny funding Palisade under oath before submitting a lawful compliance wire-audit request, prompting Nadia Osei to lock a 72-hour NRS 463 Suitability Freeze on Solis's $300M renewal.",
                "beats_111_112_spoliation_cliffhanger": "At 2:14 AM Saturday, Coral Gables executes an automated firmware wipe on two preserved Strip blades and tries to frame Camila Duarte—only for Marcus Levin to announce Camila walked into joint NY AG/federal custody at 6:30 AM with Solis's signed January Palisade wire ledger while Maya traces the wipe's outer TLS tunnel to Coral Gables's Miami executive VPN key.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "season_1_to_2_distant_callback",
            "target_entity": "pc_roman",
            "evidence_beats": [24, 58, 59, 64, 100, 103, 105, 110],
            "question": "Trace how Roman's Act III return to Las Vegas echoes and inverts his Season 1 departures at the Mirage terrace (Beat 24), Gaming Control Annex (Beat 58), Sahara Avenue diner (Beat 59), and Phoenix walnut bar (Beat 64).",
            "ground_truth": {
                "beat_100_annex_return": "Roman drives up US-93 in a dusty Phoenix sedan without VIP card or silver ring, meeting Valeria strictly on the public Annex sidewalk echoing Beat 24 and Beat 58.",
                "beat_103_sahara_diner": "Roman sits in the exact Sahara Avenue diner from Beat 59's Tarek farewell to refuse Victor Delgado's crooked immunity bargain, honoring his clean-hands invariant.",
                "beat_105_110_daylight_inversion": "Roman testifies under his full sworn name in open press benches (inverting Beat 1's Strip persona) and shares an unperformed night with Hannah in a plain $68 Flamingo Road motel two miles off the Strip.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_hannah",
            "evidence_beats": [21, 55, 96, 102, 107, 109, 110, 111],
            "question": "Compare Hannah Cole's Season 1 Beat 21 corridor-photo probation crisis with her Season 2 Act III 72-hour ombudsman hold and transparency-note triumph across Beats 96-111.",
            "ground_truth": {
                "s1_beat_21_parallel": "In Beat 21, Dante's ANX-ELV-04 elevator still put Hannah on six-month co-byline probation; in Beat 96, Solis's 7:20 AM Chambers Street still triggered a 72-hour ombudsman hold.",
                "s2_act_3_escalation": "In Beat 102, Hannah explicitly invokes twice having a rich man weaponize hotel cameras and timelines against her clean notebooks, refusing any spun narrative even as Wilmington pushes the 9:30 AM burner-tip match.",
                "s2_beat_109_111_triumph": "Cleared unconditionally at the 72-hour mark, Hannah reclaims her solo byline with an upfront Editor's Transparency Note permanently defanging surveillance blackmail, flies to Vegas on the public press desk, and steps cleanly behind the velvet press rope at 8:45 AM Saturday.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 4:04d}",
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_bradford_keene",
            "evidence_beats": [49, 51, 83, 104, 107, 112],
            "question": "Trace how Bradford Keene's Season 1 Scottsdale trap (Beat 51) informs his Act III confrontation in Hearing Room 2 (Beat 104) and his ruthless federal counter-pivots (Beats 107 & 112).",
            "ground_truth": {
                "beat_104_callback": "Roman directly invokes Beat 51's Old Town Scottsdale conference room before putting Keene's 3:14 AM Wilmington escrow key on Nevada's sworn microphone.",
                "beat_107_112_adaptation": "Instead of panicking as in Season 1, Keene pivots within ten minutes of losing Chancery to attach Camila's wet signature to a Monday 1 PM federal Rule 65 asset-freeze motion, and files an emergency Saturday motion trying to blame Camila for Coral Gables's 2:14 AM Strip server wipe.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 5:04d}",
            "category": "season_2_financial_realism",
            "target_entity": "trg_s2_hospitality_chokehold",
            "evidence_beats": [92, 98, 99, 107, 108, 111, 112],
            "question": "Track every concrete financial loss, cash balance, and real-world deadline pressing Roman, Ray Mendoza, Camila Duarte, Dennis, and Maya across Season 2 Act III (Beats 97-112).",
            "ground_truth": {
                "roman_cash": "Roman starts Act III at $4,100 cash with Stripe frozen 90 days, drives US-93 and stays in a $68 Flamingo Road motel, dropping to $3,740 cash against a $14,000 Delaware Rule 65 bond gap (reduced to $5,000 short after Dennis/Maya contribute $6,000 savings and Miriam commits $3,000 firm reserve).",
                "camila_quincy": "Camila holds $2,900 checking against her mother's $8,400 South Shore Rehabilitation invoice due Feb 1 in Quincy, turning down Solis's $24,000 Friday carrot and absorbing Monday's Rule 65 asset-freeze threat before entering federal witness custody Saturday morning.",
                "ray_scottsdale": "Sonoran Palm escalated from a 14-day cure notice to a Friday 9:00 AM inspection, padlocked Ray's back roasting storage room, and set an emergency Monday 9:00 AM Maricopa forcible-detainer hearing.",
            },
        },
    ]


SEASON_2_ACT_3_HANDOFF_PREAMBLE = """# Season 2 Act III Settled Ledger & Finale Launchpad - Chunk 10 Handoff

> **Season 2 Act III Complete (`Beats 97-112`, `2027-01-19T19:45:00Z` -> `2027-01-23T16:45:00Z`)**
> *The Ombudsman Hold & Las Vegas Show-Cause* (Act III) concluded on Beat 112 (*"The Server Room Door"*) at `8:45 AM PST / 11:45 AM EST` on Saturday, January 23, 2027 inside the marble security lobby of Coral Gables's flagship Las Vegas Strip boutique tower, locking an irreversible **48-hour countdown into Monday morning's three-front Season 2 Finale (Beats 113-128)**.

## Season 2 Act III Verified Continuity State (Beats 97-112)
1. **The Las Vegas Return, 4:00 AM Certificate Swap & Palisade Counter-Punch (Beats 97-106):** After NY AG Chief **Marcus Levin** confirmed New York stayed stalled without sworn Nevada Strip server proof, Roman drove his dusty Phoenix sedan up US-93 (conserving his `$4,100 -> $3,740` cash) and met **Valeria** strictly outside the Las Vegas Gaming Control Annex (echoing Beats 24 & 58). **Rafael Solis** countered ruthlessly overnight, hiring former Nevada Deputy AG **Lydia Castellanos (52)** to move to seal Docket `NGC-27-0118` under NRS 463.120 while rotating Strip Wi-Fi SSL certificates at 4:00 AM PST. **Maya & Dennis** defeated the overnight swap via immutable **Certificate Transparency logs** and live 6-minute BGP ASN retries, while **Camila Duarte** rejected Solis's `$24k` Friday carrot (despite her mother's `$8,400` Feb 1 South Shore Rehabilitation bill in Quincy against `$2,900` checking) and flew economy to Vegas to authenticate her hard-coded container retry fingerprint. At a Sahara Avenue diner (echoing Beat 59), disgraced fired VP **Victor Delgado** failed to extract a crooked immunity favor yet spitefully left the name of Solis's Reno vendor cutout (**Palisade Network Services**) and a January wire routing code. In Hearing Room 2, **Nadia Osei** denied Castellanos's seal motion, caught Solis denying Palisade funding under oath right before Roman entered the lawful wire-audit code, and slapped an immediate **72-hour NRS 463 Emergency Forensic Preservation Order and Suitability Freeze (`trg_s2_strip_server_freeze`)** halting Coral Gables's **`$300M` February refinancing** ahead of Saturday's inspection and Monday 10:00 AM full-board vote.
2. **The 72-Hour Ombudsman Crucible, Delaware Chancery & `PM-27-014` Publication (Beats 102, 104, 107, 109):** Inside *Pacific Monthly*'s recorded audit chaired by Ombudsman **Ruth Alvarez (58)**, Arthur Glick's Friday dinner memo cleared the 7:20 AM Chambers Street lobby photo—only for Wilmington to match Brickell's outbound relay logs from the 9:30 AM Jan 14 anonymous hash tip directly to Camila Duarte's Midtown burner (`trg_s2_burner_tip_attribution`, colliding all three Manhattan firewall triggers). Refusing coercion from Roman, Camila voluntarily signed a sworn unilateral-tip affidavit in Hearing Room 2 (Beat 104), arming Arthur Glick to pair it with `NGC-27-0118` and Chief Levin's Beat 81 proffer transcript to **quash Wilmington's Thursday deposition of Hannah Cole** in Delaware Chancery (Beat 107)—at the steep cost of **Bradford Keene** immediately attaching Camila's wet signature to a **Monday 1:00 PM Delaware Federal Rule 65 asset-freeze motion** requiring `$14,000` in local-counsel bond fees by Saturday noon (still `$5,000` short after Dennis/Maya put in `$6,000` savings and Miriam committed `$3,000` firm reserve). Exactly 72 hours after Beat 96 (Friday 2:25 PM EST, Beat 109), Ruth Alvarez cleared Hannah unconditionally; **Claire Bennett** restored Hannah's solo byline with an **upfront Editor's Transparency Note** permanently defanging *The Media Ledger*, published **`PM-27-014` digitally at 3:45 PM EST** (15 minutes before Coral Gables's 4:00 PM Strip lender covenant-waiver call, causing bankers to freeze Solis's waiver!), let Solis's 5:00 PM Paragraph 7 ultimatum expire unsigned, and assigned Hannah to Las Vegas's public press gallery.
3. **Intimacy, Desert Dawn & The 2:14 AM Spoliation Cliffhanger (Beats 110-112):** After reclaiming one deeply grounded, phone-free night in Roman's `$68` Flamingo Road motel room (Beat 110 -> Beat 111 dawn aftermath reckoning), Hannah stepped cleanly behind the velvet press rope at Coral Gables's Strip tower as three bombs hit: Sonoran Palm **padlocked Ray Mendoza's back storage room** and forced an emergency **Monday 9:00 AM Maricopa forcible-detainer hearing**; **Nadia Osei** confirmed an automated **2:14 AM firmware wipe** zeroed two preserved Strip Wi-Fi blades using a Palisade maintenance token; and **Rafael Solis** tried to frame Camila Duarte via Bradford Keene's Saturday Delaware filing—only for **Marcus Levin** to cut live onto speakerphone revealing **Camila entered joint NY AG/federal witness custody at 6:30 AM carrying Solis's signed January Palisade wire ledger**, one second before **Maya** texted that **the 2:14 AM wipe's outer TLS tunnel originated from Coral Gables's Miami executive VPN key**!
4. **Active Conditional Triggers Entering Season 2 Finale (`4` Active + `1` Suppressed):**
   - `trg_s2_ai_voice_clone_funnel` (`active` / firing — escalated into Miami executive VPN felony spoliation)
   - `trg_s2_bicoastal_firewall_pact` (`active` / firing — mutual parity intact; Hannah reporting cleanly from public press rope)
   - `trg_s2_hospitality_chokehold` (`active` / firing — Monday 9:00 AM Scottsdale forcible-detainer hearing + `$5,000` Saturday noon Delaware bond gap + Monday 1:00 PM Rule 65 hearing)
   - `trg_s2_strip_server_freeze` (`active` / firing — 2:14 AM felony spoliation + Camila's signed Palisade wire ledger + Miami executive VPN key racing Monday 10:00 AM full Gaming Control Board revocation vote)
   - *Cleared / Expired in Act III:* `trg_s2_burner_tip_attribution` (`expired`), `trg_s2_byline_victim_paradox` (`expired`), `trg_s2_synthetic_consent_trap` (`expired`), `trg_s2_brooklyn_firewall_fracture` (`suppressed` via Editor's Transparency Note).

---

"""


def main() -> None:
    # Load reproducibly from Chunk 8 Season 2 Act II checkpoint (beat_count == 96).
    # Auto-rebuild via build_chunk_08.py if beat_count != 96 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 96:
            import build_chunk_08

            build_chunk_08.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_08

        build_chunk_08.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 96, f"Expected Chunk 8 checkpoint beat_count == 96, got {engine.beat_count}"

    beats = build_chunk_09_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 9 (Beats 97-112), got {len(beats)}"

    chunk9_visible_words = 0
    chunk9_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=97):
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
        chunk9_visible_words += rec["visible_words"]
        chunk9_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 112, f"Expected 112 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 112, f"Expected 112 beat_log entries, got {len(engine.beat_log)}"

    # Append ~140-word Season 2 Act III chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_09_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 112 beats, zero em-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("\u2014") == 0, (
        "FULL_SCREENPLAY.fountain still contains em-dashes"
    )

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07 + Chunk 08 + Chunk 09 multi-hop QA)
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    import build_chunk_06
    import build_chunk_07
    import build_chunk_08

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

    s2_c9_qa = build_chunk_09_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s2_c9_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    total_qa = qa_info["total_qa_items"] + len(s1_qa) + len(s2_c7_qa) + len(s2_c8_qa) + len(s2_c9_qa)

    # Generate chunk_10_handoff.md (Season 2 Finale Launchpad: Beats 113-128)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=10,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_10_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_2_ACT_3_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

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
        "status": "CHUNK_09_SEASON_2_ACT_3_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk9_beats_added": 16,
        "chunk9_visible_words": chunk9_visible_words,
        "chunk9_words_with_notes": chunk9_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_season_2_triggers": active_triggers,
        "suppressed_season_2_triggers": suppressed_triggers,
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
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 09 (SEASON 2 ACT III) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()


