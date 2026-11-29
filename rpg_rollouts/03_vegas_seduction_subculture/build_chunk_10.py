#!/usr/bin/env python3
"""Build & Validate Chunk 10 - Season 2 Finale: 'Monday Morning Across Three Jurisdictions' (Beats 113-128) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 9 Season 2 Act III checkpoint (beat_count == 112)
- Auto-rebuilds via build_chunk_09.py if beat_count != 112 for 100% deterministic reproducibility
- Advances 16 sequential Season 2 Finale beats (Beats 113-128, Jan 23 - Jan 27, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Resolves all three Monday morning fronts with permanent financial/legal realism and zero windfall resets:
  1. 9:00 AM MST Maricopa County forcible-detainer hearing (Sonoran Palm padlock cut, Ray eats $4,200 weekend loss)
  2. 10:00 AM PST Las Vegas full Nevada Gaming Control Board 5-0 revocation vote on Coral Gables's $300M empire
  3. 1:00 PM EST Delaware Federal Rule 65 hearing (Keene dismissed with prejudice + Bar referral, $14k bond returned)
- Closes and retires all completed Season 2 triggers (`trg_s2_strip_server_freeze`, `trg_s2_ai_voice_clone_funnel`,
  `trg_s2_hospitality_chokehold`, `trg_s2_brooklyn_firewall_fracture`) while evolving `trg_s2_bicoastal_firewall_pact`
  and planting 2 grounded Season 3 triggers (`trg_s3_dating_app_algorithm_probe` & `trg_s3_loneliness_franchise_audit`)
- Includes 1 earned consensual adult sensual sequence (Beat 125, 50% non-graphic soft-erotic literary prose /
  50% crisp HBO fade-to-black) cutting directly into Beat 126 morning aftermath reckoning
- Delivers an understated Season 2 Final Curtain Image (Beat 128) mirroring Beat 1/2/3 & Beat 64
- Appends ~150-word Season 2 Finale chronicle summary to engine.arc_summaries
- Saves world_state.json & beats.jsonl (128 cumulative beats)
- Regenerates FULL_SCREENPLAY.fountain (all 128 beats, 0 em-dashes), benchmark_qa.jsonl (auto +
  Season 1 + Chunk 07 + Chunk 08 + Chunk 09 + Chunk 10 Beat 1->128 multi-hop/trigger-closure QA), and
  chunk_11_handoff.md (Season 3 Launchpad: Beats 129-144)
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


def build_chunk_10_beats() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 113: Immediate Cliffhanger Payoff - The Miami Executive Key
    # (Sat Jan 23, 2027, 8:48 AM PST / 11:48 AM EST / 16:48 UTC - Strip Tower Lobby)
    # =========================================================================
    p113 = (
        "Three minutes later at 8:48 AM PST (11:48 AM EST), with twelve minutes left before Bradford Keene's Saturday noon Delaware bond cutoff, I do not whisper a word across the velvet press rope toward Hannah Cole. "
        "Instead, I tap Miriam Cho's official docket forward button so Maya's signed Miami executive VPN origin hashes land live inside Deputy Director Nadia Osei's Gaming Control inbox and Chief Marcus Levin's federal speaker bridge simultaneously, then look straight at Rafael Solis and Lydia Castellanos across the cold marble floor: "
        "\"Check your state tablet right now, Deputy Director Osei, and Chief Levin, check your federal queue. "
        "That two-fourteen a.m. firmware wipe did not come from Camila Duarte or a stray Reno contractor. "
        "The outer TLS tunnel carrying that Palisade maintenance token terminated straight at Coral Gables's Miami executive VPN key twelve minutes after Rafael Solis stepped off his Friday lender call. "
        "Ms. Castellanos, you were a Nevada Deputy Attorney General, so tell your client on this public floor whether your bar license survives defending felony spoliation on Monday morning.\""
    )
    s113 = "\n".join([
        "INT. CORAL GABLES STRIP TOWER LOBBY - MORNING",
        "",
        "Camera shutters click behind the velvet rope where HANNAH scribbles steadily. NADIA OSEI scans her tablet as LYDIA CASTELLANOS stiffens beside RAFAEL SOLIS.",
        "",
        "ROMAN",
        "Check your state tablet right now, Deputy Director Osei, and Chief Levin, check your federal queue. That two-fourteen a.m. firmware wipe did not come from Camila Duarte or a stray Reno contractor. The outer TLS tunnel carrying that Palisade maintenance token terminated straight at Coral Gables's Miami executive VPN key twelve minutes after Rafael Solis stepped off his Friday lender call. Ms. Castellanos, you were a Nevada Deputy Attorney General, so tell your client on this public floor whether your bar license survives defending felony spoliation on Monday morning. "
        + sc("W", "object", "obj_strip_server_wipe_log", 75, {"spatial_location": "ngc_public_docket_27_0118_and_federal_queue", "functional_or_digital_state": "miami_executive_vpn_origin_hashes_entered_live_on_ngc_docket"}, "Roman routes Maya signed Miami VPN origin hashes directly into Nadia Osei official docket and Levin federal bridge"),
        "",
        "NADIA OSEI",
        "Packet hashes received and time-stamped onto Docket NGC-27-0118, Mr. Halek. My forensic lead is locking the physical vault doors under Nevada Gaming seal right now, and I am issuing an immediate criminal spoliation referral to the United States Attorney and Chief Levin's office. Ms. Castellanos, under Nevada Rule of Professional Conduct Three-Point-Three, you have an affirmative duty right now. "
        + sc("M", "person_or_agent", "npc_nadia_osei", 50, {"emotional": "stern_public_accountability -> crisp_criminal_enforcement", "knowledge_gained": "verified_miami_executive_vpn_key_origin_for_214am_strip_blade_wipe"}, "Nadia Osei logs Maya signed VPN hashes and executes immediate criminal spoliation referral"),
        "",
        "Lydia Castellanos closes her leather folio cleanly and steps half a pace away from Solis.",
        "",
        "LYDIA CASTELLANOS",
        "Deputy Director, my firm represented Coral Gables strictly on regulatory suitability prior to two-fourteen this morning. Effective immediately, I am filing formal notice of mandatory withdrawal from Docket NGC-27-0118, and I advise Mr. Solis on the record to retain independent federal criminal counsel before noon. "
        + sc("W", "person_or_agent", "npc_lydia_castellanos", 75, {"emotional": "sharp_procedural_push -> icy_ethical_severance", "social_relational": "files_mandatory_withdrawal_from_coral_gables_over_felony_spoliation"}, "Lydia Castellanos withdraws from representing Coral Gables on the public record"),
        "",
        "Solis does not raise his voice. His gaze locks cleanly onto Roman across the marble.",
        "",
        "RAFAEL SOLIS",
        "Enjoy the theater while the cameras click, Mr. Halek. Your Nevada board does not vote until ten o'clock Pacific Monday morning. That leaves Bradford Keene twelve minutes to default your friends in Delaware at noon Eastern today, and it leaves Sonoran Palm two full hours ahead of Nevada to throw your coffee-shop landlord onto Scottsdale pavement Monday at nine a.m. Arizona time. Let us see how much room your righteousness buys when both clocks drop first. "
        + sc("M", "person_or_agent", "npc_rafael_solis", 50, {"emotional": "icy_endgame_gambit -> cornered_predatory_venom", "knowledge_gained": "lydia_castellanos_withdrew_and_miami_vpn_hashes_are_live_on_public_docket"}, "Solis absorbs Castellanos withdrawal and pivots to Monday 9 AM Maricopa and Saturday noon Delaware clocks"),
        "",
        "MARCUS LEVIN (V.O.)",
        "Save your calendar math for your criminal lawyer, Mr. Solis. Mr. Halek, get outside and clear your Delaware bond in eleven minutes, then bring Ms. Cho straight to our Vegas field office at ten-thirty. "
        + sc("N", "rule_or_effect", "trg_s2_strip_server_freeze", 75, {"activation_status": "firing", "intensity_level": "lydia_castellanos_withdrew_and_criminal_spoliation_referral_issued_ahead_of_monday_10am_vote"}, "Felony spoliation referral locks Monday 10 AM Board revocation vote", trigger_id="trg_s2_strip_server_freeze", targets=["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"]),
    ])
    b113 = {
        "turn_metadata": {
            "beat_id": 113,
            "scene_title": "The Miami Executive Key",
            "location_id": "vegas_coral_gables_server_lobby",
            "in_world_timestamp": "2027-01-23T16:48:00Z",
            "in_world_day_label": "Saturday, Jan 23, 2027 - 8:48 AM PST",
        },
        "author_simulation": {
            "time_step_duration": "3 minutes",
            "calendar_check": "Advances monotonically +3m from Beat 112 (2027-01-23T16:45:00Z -> 16:48:00Z); twelve minutes left to Saturday noon EST Delaware bond deadline.",
            "why_cut_here": "Cuts right as Castellanos severs ties and SolisWeaponizes the 9 AM MST vs 10 AM PST timezone gap plus the 11-minute Delaware clock.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Nadia Osei to lock felony spoliation on the public record; Solis wants to survive long enough to crush Scottsdale and Delaware first.",
                    "what_if_they_fail": "Keene defaults Delaware in 11 minutes and Sonoran Palm locks Ray out Monday at 9 AM MST before Vegas votes at 10 AM PST.",
                    "why_now": "Saturday noon EST is twelve minutes away and reporters are standing behind the velvet rope.",
                },
                "value_charge_flip": "solis_legal_shield: + -> shattered; clock_pressure: high -> terminal",
                "active_opposition_and_clock": "12-minute Delaware Rule 65 bond deadline (12:00 PM EST) + 48-hour timezone squeeze between 9:00 AM MST Maricopa and 10:00 AM PST Las Vegas.",
                "someone_behaves_badly": "Solis coldly threatens Ray Mendoza's Monday 9 AM eviction in front of federal regulators even as his own lawyer walks out.",
            },
            "core_problem": "IS: Solis's Nevada counsel just quit over felony spoliation, yet his two-state pincers still trigger before Monday's Vegas vote. SHOULD: Roman must close the Delaware gap in 11 minutes without letting Solis drag Ray under.",
            "pressure_and_dilemma": "Celebrating Nevada's spoliation referral for even ten minutes causes an automatic Saturday noon default against Dennis, Maya, and Camila in Delaware.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Miami executive VPN key proof directly binds Coral Gables's executive suite to the offshore Aurelia and Strip blade spoliation.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman routes Maya's hashes exclusively to Nadia Osei's public docket so Hannah captures them cleanly from behind the press rope.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Solis explicitly weaponizes the 12-minute Delaware noon clock and the 2-hour MST/PST gap before Monday's Vegas vote.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "firing",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "Felony spoliation referral executes live and forces Lydia Castellanos into mandatory withdrawal.",
                },
            ],
            "who_knows_what": {
                "npc_rafael_solis": {
                    "knows": ["Nadia Osei logged Maya's Miami executive VPN origin hashes on Docket NGC-27-0118", "Lydia Castellanos withdrew on the record", "Criminal spoliation referral just went to US Attorney and NY AG"],
                    "falsely_believes": ["Roman cannot raise the remaining $5,000 Delaware bond in eleven minutes or stop Monday 9 AM Maricopa eviction"],
                    "hides": ["Acute calculation of his own criminal exposure and immediate need to wire criminal defense retainers"],
                    "must_not_know": ["That Camila's Palisade wire ledger also contains Coral Gables's $180,000 Jan 14 transfer into Sonoran Palm"],
                    "nested_tom": ["Solis believes Roman is still tapped out at $3,740 and will default Delaware at noon Eastern."],
                },
                "npc_hannah": {
                    "knows": ["Maya's Miami VPN origin hashes entered Nadia's public record", "Lydia Castellanos withdrew live", "Solis threatened Ray's Monday 9 AM eviction in front of the press"],
                    "falsely_believes": ["Miriam already has the full $14,000 Delaware bond sitting ready in Wilmington"],
                    "hides": ["Urgent journalistic adrenaline filing a Saturday bulletin to West 23rd Street"],
                    "must_not_know": ["Roman's exact $3,740 balance or the missing $5,000 Delaware gap"],
                    "nested_tom": ["Hannah believes Solis's Nevada empire just collapsed on live tape."],
                },
                "npc_lydia_castellanos": {
                    "knows": ["Her client lied to her about the 2:14 AM wipe and burned his own Miami executive VPN key under an active NRS 463 order"],
                    "falsely_believes": ["Withdrawing cleanly on the floor insulates her completely from federal grand jury subpoenas regarding pre-wipe strategy"],
                    "hides": ["Furious professional outrage at Rafael Solis for risking her former Deputy AG reputation"],
                    "must_not_know": ["What Camila Duarte is authenticating inside the Vegas federal field office right now"],
                    "nested_tom": ["Castellanos believes Nadia Osei respected her immediate ethical severance."],
                },
            },
            "cause_and_effect": "Beat 112 Maya VPN text -> Because Roman submits Maya's signed Miami VPN hashes directly onto Nadia Osei's public record, Castellanos withdraws over felony spoliation and Nadia refers Solis criminally -> Solis weaponizes the 11-minute Saturday noon Delaware cutoff and Monday 9 AM MST Maricopa gap.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lydia_castellanos",
                    "obvious_cliche_reaction": "Argue louder and insist the VPN hashes are fabricated without reading them.",
                    "original_chosen_reaction": "Invoke Nevada Rule of Professional Conduct 3.3 immediately and withdraw on the record to protect her own bar license.",
                    "new_light_reframe": "Shows real-world white-collar ethics pressure: top regulatory lawyers dump billionaires the second felony spoliation hits a public docket.",
                    "voice_fingerprint_check": "Crisp statutory severance ('Rule of Professional Conduct Three-Point-Three', 'mandatory withdrawal').",
                },
                {
                    "character_id": "npc_rafael_solis",
                    "obvious_cliche_reaction": "Scream threats or flee out the lobby doors.",
                    "original_chosen_reaction": "Stay patrician and immediately point out the exact 11-minute Delaware clock and two-hour Arizona timezone lead before Nevada votes.",
                    "new_light_reframe": "Keeps opposition lethal even after losing his Nevada counsel.",
                    "voice_fingerprint_check": "Cold executive calendar math ('twelve minutes to default', 'two full hours ahead of Nevada').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Solis's elite counsel walk off the floor without Roman ever using a single Strip bluff validates every hard choice since Beat 1.",
                    "whole_life_pressure": "Eleven minutes to wire Delaware bond money out of $3,740 checking while still owing gas back to Phoenix.",
                    "sensory_perceptions": {
                        "sight": "Lydia Castellanos stepping physically away from Rafael Solis under bright marble chandeliers.",
                        "hearing": "Rapid shutter clicks behind the velvet rope and Marcus Levin's crisp voice on speaker.",
                        "touch_and_kinesthetics": "Warm phone gripped steady as he turns toward the lobby glass doors.",
                        "smell": "Cold stone and hotel lilies.",
                        "taste": "Dry desert morning air.",
                    },
                    "triggered_memories": ["Beat 30 watching Kowalski distance himself from Tarek's perjury in Clark County Courtroom 14."],
                    "emotions": {
                        "surface_emotion": "razor_focused_command",
                        "hidden_underlying_emotion": "urgent_protective_drive_to_beat_the_11_minute_delaware_clock",
                    },
                    "needs": ["Step outside and solve the $5,000 Delaware bond gap before noon Eastern"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rafael_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-five years of untouchable wealth just met an unbribable state timestamp.",
                    "whole_life_pressure": "Manhattan mezzanine lenders already drafting technical default acceleration notices back East.",
                    "sensory_perceptions": {
                        "sight": "Four Strip reporters scribbling as his own counsel closes her folio.",
                        "hearing": "Nadia Osei announcing a federal criminal spoliation referral.",
                        "touch_and_kinesthetics": "Crisp wool cuffs feeling suddenly stiff at his wrists.",
                        "smell": "Fresh-cut lobby lilies.",
                        "taste": "Bitter espresso residue.",
                    },
                    "triggered_memories": ["Building Coral Gables's first Brickell hotel tower without ever answering to a state board."],
                    "emotions": {
                        "surface_emotion": "cornered_predatory_venom",
                        "hidden_underlying_emotion": "cold_unfamiliar_fear_of_federal_indictment",
                    },
                    "needs": ["Retain white-collar criminal counsel and keep Scottsdale and Delaware pincers tight enough to force leverage"],
                    "intentions": "Keep his voice arctic until he reaches his private SUV outside.",
                    "internal_monologue": "Castellanos ran the second the VPN key hit the tablet. Fine. If Halek defaults Delaware in eleven minutes and loses Scottsdale Monday at nine, I still hold trading chips before the US Attorney calls.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Pure litigator adrenaline racing a twelve-minute federal filing clock.",
                    "whole_life_pressure": "Wilmington local counsel standing by the electronic portal demanding $5,000 wire confirmation before 12:00 PM EST.",
                    "sensory_perceptions": {
                        "sight": "Delaware ECF upload queue pulsing on her laptop screen outside the Strip tower.",
                        "hearing": "Boston whistleblower clinic trustee confirming a $2,500 emergency repayable bridge wire.",
                        "touch_and_kinesthetics": "Fingers poised over her phone keypad.",
                        "smell": "Cold Las Vegas exhaust.",
                        "taste": "Paper-cup coffee.",
                    },
                    "triggered_memories": ["First solo emergency TRO she filed as a junior litigator in Manhattan."],
                    "emotions": {
                        "surface_emotion": "electric_urgency",
                        "hidden_underlying_emotion": "fierce_refusal_to_let_keene_win_on_a_noon_technicality",
                    },
                    "needs": ["Close the final $2,500 gap with Roman in the next ten minutes"],
                    "intentions": "Catch Roman at the Strip curb the instant he clears the lobby doors.",
                    "internal_monologue": "Boston just came through for half of it, twenty-five hundred repayable. That leaves twenty-five hundred between Roman and a Monday afternoon asset freeze.",
                    "offscreen_activity": "Confirms the Boston clinic's $2,500 repayable emergency bridge loan and prepares the Delaware ECF bond packet on the Strip sidewalk.",
                },
            ],
        },
        "screenplay_beat": {"script": s113},
        "player_handoff": {
            "active_dilemma": "Lydia Castellanos just quit over felony spoliation and Nadia Osei referred Solis criminally, yet Bradford Keene's Saturday noon Delaware bond cutoff strikes in eight minutes with $5,000 still short.",
            "prompt": "Step out to the Strip curb with Miriam Cho, Dennis, and Maya to close the Saturday noon Delaware bond gap before Keene takes a default.",
        },
    }
    beats.append((p113, b113))

    # =========================================================================
    # BEAT 114: Time Compression & Financial Cost - Four Minutes to Noon
    # (Sat Jan 23, 2027, 8:56 AM PST / 11:56 AM EST / 16:56 UTC - Strip Curb)
    # =========================================================================
    p114 = (
        "Eight minutes later at 8:56 AM PST (11:56 AM EST), I push through the heavy glass doors onto the bright Las Vegas sidewalk beside Miriam Cho's idling rental sedan while Dennis and Maya stay live on speakerphone from San Jose with four minutes left before noon Eastern. "
        "My banking app glows stark white on my palm showing three thousand seven hundred forty dollars, zero Stripe payouts clearing for thirty days, and a five-hour drive back to Phoenix tomorrow. "
        "I do not hesitate or ask anyone else to bleed first: "
        "\"Four minutes to noon Eastern, Miriam, give me the exact number after Boston's trustee call. "
        "If Boston put up twenty-five hundred as a repayable bridge loan, I am wiring the last twenty-five hundred straight out of my checking account right now onto Wilmington's escrow sheet, leaving me twelve hundred forty dollars for highway gas and February groceries. "
        "Dennis, Maya, confirm your signed Miami VPN spoliation affidavit is attached to that Delaware brief, because Bradford Keene does not get one millimeter of a Saturday default.\""
    )
    s114 = "\n".join([
        "EXT. CORAL GABLES STRIP TOWER CURB - MORNING",
        "",
        "Winter sun glares off parked sedans. MIRIAM CHO balances her open laptop on the hood beside Roman as DENNIS (V.O.) and MAYA (V.O.) cut in crisp on speaker.",
        "",
        "ROMAN",
        "Four minutes to noon Eastern, Miriam, give me the exact number after Boston's trustee call. If Boston put up twenty-five hundred as a repayable bridge loan, I am wiring the last twenty-five hundred straight out of my checking account right now onto Wilmington's escrow sheet, leaving me twelve hundred forty dollars for highway gas and February groceries. Dennis, Maya, confirm your signed Miami VPN spoliation affidavit is attached to that Delaware brief, because Bradford Keene does not get one millimeter of a Saturday default. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "vegas_coral_gables_sidewalk", "knowledge_gained": "wired_2500_to_delaware_rule_65_bond_leaving_1240_cash_with_stripe_frozen"}, "Roman wires $2,500 out of $3,740 checking to close the Saturday noon Delaware bond gap, dropping to $1,240 liquid cash"),
        "",
        "MIRIAM CHO",
        "Boston clinic wired twenty-five hundred three minutes ago on a twelve-month zero-interest repayment note, Roman, and your wire confirmation just cleared local counsel's Wilmington escrow screen at eleven-fifty-seven Eastern. Fourteen thousand even, posted on the docket with three minutes to spare. Understand the ugly math, though: even if we win Monday, federal clerk bond refunds take three to four weeks to clear, so you are living on twelve hundred forty dollars until late February.",
        "",
        "MAYA (V.O.)",
        "Signed declaration uploaded, Miriam, with every TLS handshake timestamp and certificate log hashed cleanly to my acoustics lab key. And Roman, stop pretending you didn't just empty your own wallet for our LLC and Camila's checking account. My Palo Alto client just emailed officially cancelling our fifteen-thousand-dollar Q-one retainer over Keene's suit, so we all just took real blood this week, and I am glad you didn't blink at the line. "
        + sc("M", "person_or_agent", "npc_maya", 25, {"knowledge_gained": "palo_alto_client_formally_cancelled_15k_q1_acoustics_retainer"}, "Maya confirms permanent Q1 cancellation of her $15,000 Palo Alto client contract"),
        "",
        "DENNIS (V.O.)",
        "Eleven-fifty-eight Eastern, Miriam, refresh Delaware ECF! Tell me Bradford Keene just got our Miami VPN spoliation declaration slapped straight on top of his Saturday emergency motion.",
        "",
        "Miriam hits refresh, staring at the green federal filing stamp.",
        "",
        "MIRIAM CHO",
        "Stamped, docketed, and served electronically on Bradford Keene at eleven-fifty-eight Eastern. No default Monday, full Rule Sixty-Five evidentiary hearing locked for one p.m. Eastern, and our cross-motion for Rule Eleven sanctions is live on Judge Margaret Holloway's chambers screen right now. "
        + sc("W", "object", "obj_delaware_federal_complaint", 50, {"functional_or_digital_state": "14k_bond_posted_at_1158am_est_with_maya_spoliation_declaration_and_rule_11_sanctions_cross_motion"}, "Miriam posts the full $14,000 Delaware bond and files Maya spoliation proof ahead of Saturday noon"),
        "",
        "Miriam shuts her laptop cleanly and nods toward her rental car.",
        "",
        "MIRIAM CHO",
        "Get in the passenger seat, Roman. Marcus Levin expects us at the Las Vegas federal field office at ten-thirty, and Camila Duarte has something inside that January Palisade wire ledger she refused to read over an open phone line.",
    ])
    b114 = {
        "turn_metadata": {
            "beat_id": 114,
            "scene_title": "Four Minutes to Noon",
            "location_id": "vegas_coral_gables_sidewalk",
            "in_world_timestamp": "2027-01-23T16:56:00Z",
            "in_world_day_label": "Saturday, Jan 23, 2027 - 8:56 AM PST",
        },
        "author_simulation": {
            "time_step_duration": "8 minutes",
            "calendar_check": "Advances monotonically +8m from Beat 113 (16:48Z -> 16:56Z); closes the 12:00 PM EST Delaware bond deadline at 11:58 AM EST.",
            "why_cut_here": "Cuts cleanly once the $14,000 bond posts with real permanent scars ($1,240 checking left, Maya's $15k Q1 contract lost) and pivots straight to Camila's federal debrief.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Miriam want the $14,000 bond stamped before 12:00 PM EST so Keene cannot default Camila, Dennis, and Maya.",
                    "what_if_they_fail": "Immediate Monday afternoon default asset freezes wiping out Camila's mother's rehab money and Dennis/Maya's savings.",
                    "why_now": "Four minutes remain until Saturday noon Eastern.",
                },
                "value_charge_flip": "delaware_default_risk: critical -> blocked; liquidity: $3,740 -> $1,240",
                "active_opposition_and_clock": "12:00 PM EST Delaware court portal deadline + 3-4 week clerk refund lag + permanent Q1 loss of Maya's $15,000 contract.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning takes real unglamorous cash sacrifice with slow bureaucratic refunds and lost clients. SHOULD: Roman must bleed his checking down to $1,240 without romanticizing it.",
            "pressure_and_dilemma": "Wire $2,500 now and survive February on $1,240 with Stripe frozen, or hold cash and watch Keene freeze Camila and Dennis Monday.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Maya's signed VPN spoliation affidavit now sits directly before Federal Judge Margaret Holloway in Wilmington.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "All legal bond funding stays strictly inside counsel and litigant channels with zero bleed to Hannah inside the lobby.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Delaware Saturday default trap is neutralized at 11:58 AM EST, yet real costs hit hard ($1,240 checking, Maya's $15k Q1 cancellation) and Monday 9 AM Scottsdale remains live.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "firing",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "Strip server spoliation proof now interlocks with Delaware's Rule 11 sanctions cross-motion.",
                },
            ],
            "who_knows_what": {
                "npc_maya": {
                    "knows": ["Her Palo Alto client formally cancelled the $15,000 Q1 contract", "Roman wired $2,500 dropping to $1,240 to clear Delaware at 11:58 AM EST"],
                    "falsely_believes": ["Winning Monday's Rule 65 hearing will immediately unlock Roman's Stripe reserve too"],
                    "hides": ["Quiet sting over losing a full quarter's engineering revenue for standing beside strangers"],
                    "must_not_know": ["What Camila found inside the January Palisade wire ledger regarding Scottsdale"],
                    "nested_tom": ["Maya believes Dennis sees how rare it is for a guy like Roman to wire his own rent cushion without boasting."],
                },
                "npc_miriam_cho": {
                    "knows": ["Full $14,000 bond posted at 11:58 AM EST", "Boston clinic bridge is a $2,500 12-month repayable note", "Camila wants to show them an entry in the Palisade wire ledger at 10:30 AM"],
                    "falsely_believes": ["The hidden ledger entry only involves Reno or Cayman payouts"],
                    "hides": ["Genuine exhaustion running three jurisdictions simultaneously on a tiny firm reserve"],
                    "must_not_know": ["Yet that Coral Gables wired $180,000 directly into Sonoran Palm on January 14"],
                    "nested_tom": ["Miriam believes Judge Holloway will react brutally Monday once she reads Keene's Saturday filing beside Maya's Miami VPN proof."],
                },
            },
            "cause_and_effect": "Beat 113 Solis's 12-minute threat -> Because Roman wires $2,500 beside Boston's $2,500 repayable bridge loan, Miriam stamps the $14,000 Delaware bond and spoliation proof at 11:58 AM EST -> Keene's Saturday default fails, Roman drops to $1,240 cash, Maya eats a permanent Q1 contract loss, and they head to the federal field office for Camila's ledger.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maya",
                    "obvious_cliche_reaction": "Deliver a triumphant speech about how justice always pays back double.",
                    "original_chosen_reaction": "Confirm flatly that her $15,000 Palo Alto client just formally cancelled Q1, owning the real cost without whining or asking for rescue.",
                    "new_light_reframe": "Anchors Season 2's anti-windfall realism right at the moment of tactical success.",
                    "voice_fingerprint_check": "Crisp engineer realism ('hashed cleanly to my acoustics lab key', 'officially cancelling our fifteen-thousand-dollar Q-one retainer').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Wiring two-thirds of his last cash to protect an engineer he met three weeks ago feels lighter than any four-thousand-dollar Strip suite ever did.",
                    "whole_life_pressure": "$1,240 remaining in checking for the next three weeks; five-hour desert drive back to Phoenix looming.",
                    "sensory_perceptions": {
                        "sight": "Green Delaware ECF confirmation glowing on Miriam's laptop across the dusty hood.",
                        "hearing": "Strip Boulevard traffic humming past Maya's steady voice on speaker.",
                        "touch_and_kinesthetics": "Cool aluminum hood under his forearm, ringless fingers relaxed.",
                        "smell": "Warm asphalt and car exhaust.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 37 wiring $6,500 to Rafael Moura in Rio without demanding an NDA."],
                    "emotions": {
                        "surface_emotion": "unsentimental_steadiness",
                        "hidden_underlying_emotion": "fierce_quiet_pride_that_nobody_in_their_circle_folded",
                    },
                    "needs": ["Reach the Las Vegas federal field office at 10:30 AM and find out how to save Ray Mendoza before Monday 9 AM"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Relief colliding with sharp litigator focus on Monday's double clock.",
                    "whole_life_pressure": "Three thousand of her own firm reserve tied up in Wilmington for a month.",
                    "sensory_perceptions": {
                        "sight": "Timestamp 11:58 AM EST locked cleanly in green.",
                        "hearing": "Dennis cheering faintly from San Jose.",
                        "touch_and_kinesthetics": "Stiff shoulders loosening half an inch as she shuts the laptop.",
                        "smell": "Dry Mojave dust.",
                        "taste": "Stale hotel coffee.",
                    },
                    "triggered_memories": ["Checking escrow balances during her first solo year on Chambers Street."],
                    "emotions": {
                        "surface_emotion": "crisp_operational_focus",
                        "hidden_underlying_emotion": "deep_respect_for_roman_and_maya_absorbing_real_losses_cleanly",
                    },
                    "needs": ["Review Camila's Palisade wire ledger with Marcus Levin at 10:30 AM"],
                    "intentions": "Drive straight to the Vegas federal field office.",
                    "internal_monologue": "Eleven-fifty-eight Eastern. Bradford Keene's cheap Saturday ambush just missed by two minutes and earned himself a Rule Eleven sanctions motion.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Pure investigative sharpness watching a billionaire's legal fortress crack in real time.",
                    "whole_life_pressure": "Claire Bennett waiting on her 600-word Saturday spoliation update before 1:00 PM EST.",
                    "sensory_perceptions": {
                        "sight": "Nadia Osei's forensic technicians taping red Nevada Gaming seals across the server room doors.",
                        "hearing": "Strip reporters scrambling for quotes as Solis exits into a black SUV.",
                        "touch_and_kinesthetics": "Thumb flying across her notes on a quiet lobby bench.",
                        "smell": "Hotel lilies and espresso.",
                        "taste": "Cold seltzer.",
                    },
                    "triggered_memories": ["Beat 56 Monday morning after The Loneliness Invoice dropped."],
                    "emotions": {
                        "surface_emotion": "cool_reporter_discipline",
                        "hidden_underlying_emotion": "sharp_admiration_watching_roman_stay_completely_on_his_side_of_the_rope",
                    },
                    "needs": ["File her verified Saturday spoliation bulletin cleanly to West 23rd Street"],
                    "intentions": "Confirm Nadia Osei's exact docket citation and Lydia Castellanos's withdrawal timestamp.",
                    "internal_monologue": "Former Deputy AG walking off a billionaire's case on a Saturday morning over felony spoliation. Claire is going to put this right above the fold before lunch.",
                    "offscreen_activity": "Confirms Nadia Osei's official press citation for the 2:14 AM spoliation referral and files a breaking Saturday bulletin to Claire Bennett.",
                },
            ],
        },
        "screenplay_beat": {"script": s114},
        "player_handoff": {
            "active_dilemma": "Delaware's Saturday noon default trap is blocked at the price of Roman's last $2,500 (leaving $1,240 cash) and Maya's cancelled $15k Q1 client; now Camila Duarte is waiting at the Las Vegas federal field office with an unseen entry inside Solis's Palisade wire ledger.",
            "prompt": "Sit down at 10:30 AM inside the Las Vegas federal field office with Marcus Levin, Miriam Cho, and Camila Duarte to face Camila's real legal terms and check whether Solis's wire ledger gives you ammunition for Monday 9:00 AM in Scottsdale.",
        },
    }
    beats.append((p114, b114))

    # =========================================================================
    # BEAT 115: Reframing Reveal & Real Consequences - The Federal Witness Room
    # (Sat Jan 23, 2027, 10:30 AM PST / 1:30 PM EST / 18:30 UTC - Vegas Federal Office)
    # =========================================================================
    p115 = (
        "One hour and thirty-four minutes later at 10:30 AM PST (1:30 PM EST), Miriam Cho and I sit across a gray laminate table inside the Las Vegas federal field office opposite NY AG Chief Marcus Levin, who flew in overnight to execute joint federal coordination, and Camila Duarte, who wears a plain charcoal crewneck with a sealed evidence envelope sitting beside her coffee cup. "
        "Before touching a single spreadsheet, I look straight at Camila and Marcus without dressing up the trade: "
        "\"I am glad you did not wait around your hotel room for Rafael Solis's lawyers at six-thirty this morning, Camila. "
        "Before we look at one line of that wire ledger, Marcus, tell me straight what federal custody actually costs Camila, because nobody in this room gets a fairy-tale pass. "
        "And Camila, Miriam said you spotted one January wire entry you refused to read over an open cell line. "
        "Tell me plainly if Coral Gables left a clean paper bridge into Sonoran Palm Commercial Partners before Ray Mendoza walks into Maricopa court at nine a.m. Arizona time Monday.\""
    )
    s115 = "\n".join([
        "INT. LAS VEGAS FEDERAL FIELD OFFICE - MORNING",
        "",
        "Gray acoustic walls quiet the corridor outside. MARCUS LEVIN slides a stamped ledger sheet beside CAMILA DUARTE's paper cup while MIRIAM CHO takes crisp notes.",
        "",
        "ROMAN",
        "I am glad you did not wait around your hotel room for Rafael Solis's lawyers at six-thirty this morning, Camila. Before we look at one line of that wire ledger, Marcus, tell me straight what federal custody actually costs Camila, because nobody in this room gets a fairy-tale pass. And Camila, Miriam said you spotted one January wire entry you refused to read over an open cell line. Tell me plainly if Coral Gables left a clean paper bridge into Sonoran Palm Commercial Partners before Ray Mendoza walks into Maricopa court at nine a.m. Arizona time Monday. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "las_vegas_federal_field_office"}, "Roman enters the Las Vegas federal field office with Miriam Cho for Camila Duarte authenticated ledger review"),
        "",
        "MARCUS LEVIN",
        "Zero fairy tales here, Mr. Halek. Because Ms. Duarte built unauthorized biometric voice pipelines before blowing the whistle, our joint agreement with the US Attorney requires a twenty-four-month deferred-prosecution compliance decree, a two-year bar from commercial voice-synthesis work, and permanent forfeiture of her twenty-four-thousand-dollar Brickell bonus. In exchange, she avoids indictment, her Quincy bank account stays unfrozen under federal witness stay notice to Wilmington, and she keeps her clean record if she completes compliance. "
        + sc("M", "person_or_agent", "npc_camila_duarte", 50, {"social_relational": "accepts_24_month_federal_deferred_prosecution_compliance_decree_and_forfeits_24k_bonus", "knowledge_gained": "federal_witness_stay_notice_shields_quincy_checking_account_from_keene"}, "Marcus Levin lays out Camila Duarte permanent legal and financial consequences alongside federal witness protection"),
        "",
        "Camila meets Roman's eyes calmly, sliding a highlighted wire-transfer sheet across the gray table.",
        "",
        "CAMILA DUARTE",
        "I built the clone engine for four months knowing the voices weren't clean, Halek, so twenty-four months of compliance supervision is math I earned. I am not asking for a halo, and Boston's clinic already lined up a clinical speech-pathology fellowship plus a payment schedule with South Shore Rehabilitation so my mother keeps her bed February first. Now read line fourteen on Solis's January treasury ledger, dated January fourteenth at four-twelve p.m. Eastern, two hours after we walked out of Twenty-Eight Liberty Street.",
        "",
        "Miriam lifts the certified printout, whistling softly once.",
        "",
        "MIRIAM CHO",
        "One hundred eighty thousand dollars wired straight from Coral Gables Hospitality Ventures' operating treasury to Sonoran Palm Commercial Partners LLC, memo line 'Scottsdale parcel note acquisition,' countersigned by Rafael Solis himself. Marcus, if your office certifies that single redacted page for Arizona state court today, we walk into Maricopa County at nine a.m. Monday proving retaliatory commercial lockout ordered directly by a criminal spoliation target! "
        + sc("W", "object", "obj_sonoran_palm_filing", 75, {"spatial_location": "miriam_cho_arizona_court_binder", "functional_or_digital_state": "certified_jan_14_180k_coral_gables_wire_links_solis_directly_to_sonoran_palm_note_purchase"}, "Camila wire ledger exposes Coral Gables $180,000 Jan 14 purchase of Ray Mendoza Scottsdale note via Sonoran Palm"),
        "",
        "MARCUS LEVIN",
        "My deputy is stamping a certified public-record extract of line fourteen for Ms. Cho right now. Take it back down Highway Ninety-Three tonight, Mr. Halek, because Monday morning runs across three time zones and nobody gets to drop a single gavel.",
    ])
    b115 = {
        "turn_metadata": {
            "beat_id": 115,
            "scene_title": "The Federal Witness Room",
            "location_id": "las_vegas_federal_field_office",
            "in_world_timestamp": "2027-01-23T18:30:00Z",
            "in_world_day_label": "Saturday, Jan 23, 2027 - 10:30 AM PST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 34 minutes",
            "calendar_check": "Advances monotonically +1h34m from Beat 114 (16:56Z -> 18:30Z); Saturday morning federal debrief in Las Vegas.",
            "why_cut_here": "Cuts right as Levin certifies line fourteen ($180k Coral Gables -> Sonoran Palm wire) solving the Monday 9 AM MST vs 10 AM PST timezone trap honestly.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants verifiable proof linking Sonoran Palm to Solis ahead of Monday 9 AM Scottsdale; Levin wants Camila's cooperation locked on honest legal consequences.",
                    "what_if_they_fail": "Without certified beneficial-ownership proof, Maricopa court treats Ray's padlock as a routine private commercial default Monday at 9 AM MST.",
                    "why_now": "Roman must drive five hours south to Scottsdale before Sunday to prep Ray's Monday 9 AM defense.",
                },
                "value_charge_flip": "scottsdale_defense: hopeless -> armed; camila_future: free_pass -> real_24_month_cost",
                "active_opposition_and_clock": "Monday 9:00 AM MST Maricopa hearing ticking 45.5 hours away + Camila's permanent 2-year voice-synthesis industry bar.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Accountability means Camila absorbs real regulatory punishment even while her ledger hands Roman the key to Scottsdale. SHOULD: Nobody gets a cheap Hollywood exoneration.",
            "pressure_and_dilemma": "Camila gives up her $24,000 bonus and two years in commercial voice tech to avoid felony exposure and protect her mother honestly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Camila's signed deferred-prosecution proffer seals the federal consumer-fraud case against Biscayne and Cayman shell Aurelia.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Zero disclosure to Hannah of federal grand-jury materials; she reports strictly off public court filings.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Line 14's $180,000 Jan 14 Coral Gables -> Sonoran Palm wire directly triggers the built-in Scottsdale exception exposing beneficial ownership.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "firing",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "Palisade wire ledger and Miami VPN proof interlock seamlessly ahead of Monday 10 AM Nevada Board vote.",
                },
            ],
            "who_knows_what": {
                "npc_camila_duarte": {
                    "knows": ["She faces a 24-month deferred-prosecution compliance decree and permanent loss of her $24k bonus", "Boston clinic arranged a clinical speech-pathology fellowship and South Shore payment plan", "Line 14 proves Coral Gables wired $180,000 to Sonoran Palm on Jan 14"],
                    "falsely_believes": ["She will never see Roman Halek again after Monday's hearings"],
                    "hides": ["Quiet relief that the worst morning of her life still left her mother's rehab bed safe"],
                    "must_not_know": ["That Maya just lost her $15,000 Palo Alto Q1 contract"],
                    "nested_tom": ["Camila believes Roman respects people who own their bill instead of asking for sympathy."],
                },
                "npc_marcus_levin": {
                    "knows": ["Coral Gables wired $180,000 to Sonoran Palm two hours after the Jan 14 proffer", "Nadia Osei referred criminal spoliation on the 2:14 AM Strip wipe"],
                    "falsely_believes": ["Solis will surrender voluntarily through criminal counsel before Monday afternoon"],
                    "hides": ["Quiet professional satisfaction coordinating an airtight three-state takedown"],
                    "must_not_know": ["About Roman's $1,240 checking balance"],
                    "nested_tom": ["Levin believes Miriam Cho will shred Bradford Keene in Wilmington Monday afternoon."],
                },
            },
            "cause_and_effect": "Beat 114 Delaware bond cleared -> Because Roman and Miriam meet Marcus Levin and Camila Duarte at the federal field office, Camila accepts a real 24-month compliance decree and hands over line 14 exposing Coral Gables's $180,000 Jan 14 wire to Sonoran Palm -> Roman now holds certified proof to fight Monday 9:00 AM Maricopa eviction court.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camila_duarte",
                    "obvious_cliche_reaction": "Cry tears of relief and receive a massive federal whistleblower reward check on the spot.",
                    "original_chosen_reaction": "Accept a 24-month deferred-prosecution compliance decree and permanent loss of her $24k bonus with dry unsentimental clarity, solving her mother's bill via a modest Boston clinical fellowship and payment plan.",
                    "new_light_reframe": "Honors real white-collar accountability while turning Camila into a genuinely dignified adult survivor.",
                    "voice_fingerprint_check": "Dry engineer accountability ('twenty-four months of compliance supervision is math I earned', 'I am not asking for a halo').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Camila own her four months of bad code without flinching mirrors his own Season 1 refusal to blur the March 2024 Rio quote.",
                    "whole_life_pressure": "Five-hour drive back down US-93 to Scottsdale ahead of him; Ray Mendoza waiting anxiously by a padlocked roaster.",
                    "sensory_perceptions": {
                        "sight": "Yellow highlighter cutting straight across line fourteen: $180,000 to Sonoran Palm Commercial Partners LLC.",
                        "hearing": "The crisp metallic stamp of Levin's deputy certifying the Arizona court extract.",
                        "touch_and_kinesthetics": "Heavy paper folder tucked firm under his wrist.",
                        "smell": "Institutional floor wax and burnt office coffee.",
                        "taste": "Plain tap water.",
                    },
                    "triggered_memories": ["Beat 45 sitting across from Ray Mendoza when Ray refused to fold his twelve-year roastery quietly."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_resolve",
                        "hidden_underlying_emotion": "deep_respect_for_camila_and_sharp_urgency_to_get_back_to_ray",
                    },
                    "needs": ["Get the certified Sonoran Palm wire extract back to Scottsdale and confront any last back-channel squeeze from Solis"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_camila_duarte",
                    "entity_type": "human",
                    "unconscious_effects": "Stepping out from under Rafael Solis's thumb finally lets her breathe without watching her phone every ten minutes.",
                    "whole_life_pressure": "February 1 South Shore Rehabilitation payment schedule paperwork waiting in her email.",
                    "sensory_perceptions": {
                        "sight": "Her own signature drying neatly along the bottom line of the compliance decree.",
                        "hearing": "Miriam Cho reading line fourteen aloud with crisp triumph.",
                        "touch_and_kinesthetics": "Warm cardboard coffee cup steadying her fingers.",
                        "smell": "Fresh printer toner.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Her mother's physical therapist in Quincy showing her the first time she lifted a spoon again."],
                    "emotions": {
                        "surface_emotion": "composed_unsentimental_clarity",
                        "hidden_underlying_emotion": "quiet_gratitude_that_her_mother_keeps_her_bed_without_dirty_money",
                    },
                    "needs": ["Finish federal authentication and return to Boston cleanly once Monday's hearings wrap"],
                    "intentions": "Make sure Miriam has every wire timestamp she needs for Scottsdale and Wilmington.",
                    "internal_monologue": "Two years out of commercial voice synthesis and goodbye to twenty-four grand. Steep price, and still cheaper than spending another month building ghosts for Rafael Solis.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet stubbornness refusing to let a brass padlock ruin twelve years of craft.",
                    "whole_life_pressure": "Three hundred sixty pounds of green coffee beans locked behind Sonoran Palm's chain with wholesale accounts calling.",
                    "sensory_perceptions": {
                        "sight": "Padlock glinting harsh against the back storage steel door.",
                        "hearing": "Marcus cleaning the espresso group heads to keep busy.",
                        "touch_and_kinesthetics": "Calloused fingers gripping an invoice clipboard.",
                        "smell": "Yesterday's cold roast.",
                        "taste": "Plain dark coffee.",
                    },
                    "triggered_memories": ["Signing his original Scottsdale commercial lease twelve years ago with borrowed tools."],
                    "emotions": {
                        "surface_emotion": "grim_stubborn_grit",
                        "hidden_underlying_emotion": "quiet_worry_that_monday_9am_comes_too_early_for_vegas_to_help",
                    },
                    "needs": ["Concrete Arizona legal ammunition before Monday 9:00 AM"],
                    "intentions": "Call his wholesale cafes honestly to warn them of a forty-eight-hour roasting delay.",
                    "internal_monologue": "Four grand in wholesale orders already circling the drain because of that brass lock. Kid better bring something heavier than speeches back from Vegas.",
                    "offscreen_activity": "Calls two local Scottsdale cafe accounts transparently to cover weekend bean delays while tallying his $4,200 weekend loss.",
                },
            ],
        },
        "screenplay_beat": {"script": s115},
        "player_handoff": {
            "active_dilemma": "Camila accepted a real 24-month compliance decree and gave you certified proof that Coral Gables wired $180,000 directly into Sonoran Palm on January 14; before driving five hours back down US-93 to Scottsdale, Valeria flags breaking Strip bond-market news and Bradford Keene dials Miriam's line with one last venomous back-channel offer.",
            "prompt": "Meet Valeria off-shift on your way out of Las Vegas and take Bradford Keene's desperate Saturday afternoon carve-out call squarely on Miriam Cho's recorded line.",
        },
    }
    beats.append((p115, b115))

    # =========================================================================
    # BEAT 116: Friction & Back-Channel Trap - The Mezzanine Default
    # (Sat Jan 23, 2027, 1:15 PM PST / 4:15 PM EST / 21:15 UTC - Off-Strip Coffee Bench)
    # =========================================================================
    p116 = (
        "Two hours and forty-five minutes later at 1:15 PM PST (4:15 PM EST), with my dusty Phoenix sedan gassed up beside an off-strip coffee stand on Boulder Highway and Miriam Cho heading to Reid International for her Wilmington red-eye, Valeria stops by off-shift in plain denim with her public Bloomberg bond screen open right as Bradford Keene dials straight onto Miriam's recorded speakerphone. "
        "I keep my hands flat on the weathered picnic bench, let Hannah's freshly published Saturday spoliation bulletin sit unmentioned, and cut through Keene's silky voice before he finishes his opening sentence: "
        "\"Skip the courtesies, Bradford, you are on Miriam Cho's recorded line with a witness beside me. "
        "Valeria just showed me the public Manhattan credit wire: Coral Gables's three mezzanine lenders issued a formal default-acceleration notice on Solis's three-hundred-million-dollar Strip debt twenty minutes after Pacific Monthly's Saturday spoliation bulletin hit the wire. "
        "So stop pretending you called out of neighborly concern for Ray Mendoza's padlock, put your sleazy carve-out offer straight on the tape, and watch how fast I turn it down.\""
    )
    s116 = "\n".join([
        "EXT. BOULDER HIGHWAY COFFEE STAND, LAS VEGAS - AFTERNOON",
        "",
        "Desert wind lifts napkins across a cedar bench. VALERIA holds her public market tablet beside Roman and MIRIAM CHO as BRADFORD KEENE (V.O.) cuts cold across speakerphone.",
        "",
        "ROMAN",
        "Skip the courtesies, Bradford, you are on Miriam Cho's recorded line with a witness beside me. Valeria just showed me the public Manhattan credit wire: Coral Gables's three mezzanine lenders issued a formal default-acceleration notice on Solis's three-hundred-million-dollar Strip debt twenty minutes after Pacific Monthly's Saturday spoliation bulletin hit the wire. So stop pretending you called out of neighborly concern for Ray Mendoza's padlock, put your sleazy carve-out offer straight on the tape, and watch how fast I turn it down. "
        + sc("W", "group_or_faction", "grp_velvet_cohort", 25, {"external_stance": "coral_gables_mezzanine_lenders_issue_formal_default_acceleration_on_300m_strip_debt"}, "Manhattan mezzanine lenders trigger formal default acceleration on Coral Gables $300M Strip debt after Saturday spoliation bulletin"),
        "",
        "BRADFORD KEENE (V.O.)",
        "Drop the sanctimonious tone, Halek, because you are still down to pocket lint and your landlord's roastery stays chained until Monday morning unless I sign a Saturday release. Here is a grown-up proposal for Ms. Cho's tape: withdraw your Delaware Rule Eleven sanctions motion and stipulate out Exhibit Four-C's Wilmington escrow metadata before Monday morning, and Sonoran Palm cuts Mr. Mendoza's padlock tonight at six p.m. and dismisses our Arizona eviction with zero fee claims. Keep fighting my bar card, and I tie your coffee shop up in appellate stays until Easter. "
        + sc("M", "person_or_agent", "npc_bradford_keene", 50, {"emotional": "sharp_predatory_calculation -> desperate_self_protective_venom", "knowledge_gained": "coral_gables_lenders_accelerated_300m_debt_and_miriam_filed_rule_11_sanctions"}, "Bradford Keene tries to trade Ray Mendoza padlock for suppressing Exhibit 4-C Wilmington escrow-key sanctions"),
        "",
        "MIRIAM CHO",
        "Wait a second, Bradford, did you just attempt to trade an Arizona commercial eviction owned by Coral Gables to bury a Delaware federal Rule Eleven sanctions motion targeting your own forged escrow key? Thank you for recording your own ethics complaint in stereo. We hold Marcus Levin's certified wire showing Coral Gables paid one hundred eighty thousand dollars to Sonoran Palm on January fourteenth, and Judge Holloway reads this transcript Monday at one. "
        + sc("M", "person_or_agent", "npc_miriam_cho", 25, {"emotional": "crisp_operational_focus -> razor_litigator_certainty"}, "Miriam captures Keene self-serving quid pro quo on recorded line"),
        "",
        "Keene clicks off abruptly without a single parting word. Valeria slips her tablet inside her canvas bag, smiling thinly.",
        "",
        "VALERIA",
        "He isn't even protecting Rafael Solis anymore, Roman. He's protecting Bradford Keene's law license, which tells you Coral Gables's three-hundred-million-dollar refinancing is already a corpse on Wall Street. My compliance shift starts Monday at eight, zero leaks and zero favors, and I'll be sitting in row three when Nadia Osei calls the full Board vote at ten. Drive straight down Ninety-Three, keep your eyes on the highway, and don't let a cornered lawyer scare you off Monday morning. "
        + sc("M", "person_or_agent", "npc_valeria", 25, {"emotional": "sharp_public_market_clarity -> steady_unsentimental_closure", "social_relational": "bids_roman_clean_farewell_before_monday_board_vote"}, "Valeria confirms Wall Street default acceleration and keeps spotless compliance distance ahead of Monday"),
        "",
        "MIRIAM CHO",
        "My Wilmington flight boards in seventy minutes, Roman. Get back to Scottsdale tonight, hand Ray that certified line-fourteen wire, and I will see Bradford Keene in Delaware federal court right after Nevada drops its gavel Monday.",
    ])
    b116 = {
        "turn_metadata": {
            "beat_id": 116,
            "scene_title": "The Mezzanine Default",
            "location_id": "vegas_boulder_highway_stand",
            "in_world_timestamp": "2027-01-23T21:15:00Z",
            "in_world_day_label": "Saturday, Jan 23, 2027 - 1:15 PM PST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h45m from Beat 115 (18:30Z -> 21:15Z); Saturday afternoon departure out of Las Vegas.",
            "why_cut_here": "Cuts right as Keene reveals he is now bargaining purely to save his own bar license, confirming Solis's $300M financing is dead.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Keene wants Miriam and Roman to suppress Exhibit 4-C's escrow metadata to save his law license; Roman wants the threat recorded and dead.",
                    "what_if_they_fail": "Taking Keene's dirty carve-out saves Ray a weekend yet leaves Bradford Keene's forged escrow key unpunished and compromises their clean-hands record.",
                    "why_now": "Coral Gables's lenders just accelerated default on the $300M Strip debt, leaving Keene scrambling for personal survival.",
                },
                "value_charge_flip": "keene_leverage: menacing -> exposed_self_preservation",
                "active_opposition_and_clock": "Keene threatening appellate delays on Scottsdale + 5-hour drive down US-93 to prep Monday 9:00 AM court.",
                "someone_behaves_badly": "Bradford Keene shamelessly tries to trade Ray Mendoza's commercial padlock specifically to save his own bar license from Rule 11 sanctions, hanging up mid-call when caught.",
            },
            "core_problem": "IS: Even in defeat, corporate fixers try to cut one last dirty side deal to save their own skin. SHOULD: Roman and Miriam refuse every shortcut and hold the full line.",
            "pressure_and_dilemma": "Unlock Ray's roastery tonight at 6 PM by letting Keene walk away from a forged instrument, or absorb the weekend padlock loss and crush him cleanly Monday.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Exhibit 4-C's 3:14 AM Wilmington escrow key now threatens Keene's personal law license directly.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah's independently reported Saturday spoliation bulletin triggered Wall Street's mezzanine default acceleration without a single private leak from Roman.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Keene attempts one last Scottsdale-for-Wilmington hostage trade and crashes straight into Levin's certified $180k Sonoran Palm wire.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "firing",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "Mezzanine lenders accelerate default on $300M Strip debt ahead of Monday's 10 AM full Board vote.",
                },
            ],
            "who_knows_what": {
                "npc_bradford_keene": {
                    "knows": ["Coral Gables's $300M Strip debt just hit default acceleration", "Miriam holds Marcus Levin's certified $180,000 Coral Gables-to-Sonoran-Palm wire", "His self-serving quid pro quo was recorded"],
                    "falsely_believes": ["He can still plead attorney-client privilege in Delaware Monday to avoid a Bar disciplinary referral"],
                    "hides": ["Genuine career terror realizing Exhibit 4-C may cost him his Wilmington and Arizona licenses"],
                    "must_not_know": ["Exactly what Judge Margaret Holloway already flagged on her chambers docket"],
                    "nested_tom": ["Keene believes Rafael Solis is about to throw his outside lawyers under the bus to save himself from federal indictment."],
                },
                "npc_valeria": {
                    "knows": ["Manhattan mezzanine lenders accelerated default on Coral Gables's $300M debt", "Roman is driving straight back to Scottsdale tonight", "Keene is now fighting strictly for his own license"],
                    "falsely_believes": ["Roman has enough cash reserve left to cover Monday's Maricopa lawyer fees easily"],
                    "hides": ["Warm quiet pride seeing how cleanly Roman played Las Vegas without slipping back into old habits"],
                    "must_not_know": ["Roman's $1,240 checking balance or any internal federal witness terms"],
                    "nested_tom": ["Valeria believes Nadia Osei's Monday 10 AM vote will be unanimous."],
                },
            },
            "cause_and_effect": "Beat 115 certified $180k wire -> Because Wall Street accelerates default after Hannah's Saturday bulletin, Keene tries to trade Ray's padlock to bury Rule 11 sanctions on his forged escrow key -> Roman and Miriam refuse cleanly on tape and split for Scottsdale and Wilmington.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_bradford_keene",
                    "obvious_cliche_reaction": "Defend Rafael Solis loyally to the bitter end like a cartoon henchman.",
                    "original_chosen_reaction": "Quietly abandon Solis's broader strategy and try to trade Scottsdale specifically to erase Exhibit 4-C's metadata targeting his own bar card.",
                    "new_light_reframe": "Classic Succession/Wire realism: when the ship tilts, elite corporate lawyers protect their own license first.",
                    "voice_fingerprint_check": "Slick litigator cynicism ('pocket lint', 'tie your coffee shop up in appellate stays until Easter').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Refusing Keene's quick unlock feels sharp because Ray is paying real money every hour that padlock stays shut, yet buying peace with a dirty deal would rot everything.",
                    "whole_life_pressure": "Three hundred miles of desert highway south on US-93 ahead of him; tank just cost $48 out of $1,240.",
                    "sensory_perceptions": {
                        "sight": "Red default-acceleration ticker glowing on Valeria's public market screen.",
                        "hearing": "The dead click of Keene's line cutting off.",
                        "touch_and_kinesthetics": "Car keys cool inside his palm beside Miriam's Arizona binder.",
                        "smell": "Creosote wind and highway coffee.",
                        "taste": "Dry winter dust.",
                    },
                    "triggered_memories": ["Beat 51 Old Town Scottsdale conference room watching Bradford Keene sweat over Tarek's page two."],
                    "emotions": {
                        "surface_emotion": "cool_unblinking_resolve",
                        "hidden_underlying_emotion": "sharp_urgency_to_reach_ray_mendoza_before_dusk",
                    },
                    "needs": ["Drive straight down US-93 to Scottsdale and put the certified wire in Ray's hands tonight"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Coral Gables's lenders pull the plug brings deep, unsentimental closure to a decade on the Strip.",
                    "whole_life_pressure": "Nevada Gaming compliance shift starts Monday 8:00 AM sharp.",
                    "sensory_perceptions": {
                        "sight": "Roman's dusty Phoenix sedan parked neatly beside the highway curb.",
                        "hearing": "Miriam's quiet triumph as Keene hangs up.",
                        "touch_and_kinesthetics": "Wind brushing loose hair across her jacket collar.",
                        "smell": "Fresh roasted espresso from the roadside window.",
                        "taste": "Plain iced black tea.",
                    },
                    "triggered_memories": ["Beat 24 Mirage terrace when Roman slid his VIP host card across the marble."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_closure",
                        "hidden_underlying_emotion": "quiet_respect_for_how_permanently_roman_changed",
                    },
                    "needs": ["Keep her compliance posture spotless heading into Monday morning's full Board vote"],
                    "intentions": "See Roman off cleanly toward Highway 93 and prep her Monday binder.",
                    "internal_monologue": "Keene hung up trying to save his own bar card. Monday at ten o'clock, Rafael Solis's three-hundred-million-dollar Strip empire stops existing in Nevada.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Watching twenty-five years of credit relationships freeze in one afternoon.",
                    "whole_life_pressure": "Three Manhattan credit officers refusing his direct calls while his new criminal lawyer flies in from Miami.",
                    "sensory_perceptions": {
                        "sight": "Default-acceleration PDF open across his private suite monitor.",
                        "hearing": "Quiet chime of a fourth lender declining to reschedule.",
                        "touch_and_kinesthetics": "Cold glass of water untouched beside his silver pen.",
                        "smell": "Stale suite lilies.",
                        "taste": "Chalky antacid.",
                    },
                    "triggered_memories": ["Signing the original Strip tower acquisition ten years ago in a packed Manhattan boardroom."],
                    "emotions": {
                        "surface_emotion": "patrician_stone_stillness",
                        "hidden_underlying_emotion": "acute_realization_that_criminal_exposure_now_overshadows_money",
                    },
                    "needs": ["Prepare a last-ditch Monday corporate step-down proposal with new counsel to avoid immediate arrest"],
                    "intentions": "Review Nevada licensing statutes with his newly hired criminal defense partner tonight.",
                    "internal_monologue": "Castellanos walked, the mezzanine desk pulled the plug, and Keene is probably already protecting himself. Monday morning I offer a full management step-down and pray the Board blinks before the US Attorney moves.",
                    "offscreen_activity": "Meets emergency criminal-defense counsel inside his Strip tower suite drafting a desperate Monday management step-down pitch.",
                },
            ],
        },
        "screenplay_beat": {"script": s116},
        "player_handoff": {
            "active_dilemma": "Wall Street just accelerated default on Coral Gables's $300M Strip debt and Keene hung up after trying to trade Ray's padlock for his own bar license; now five hours of US-93 lie between you and Ray Mendoza's padlocked Scottsdale roastery.",
            "prompt": "Drive straight back down Highway 93 to Scottsdale at dusk, face the real weekend damage inside Ray Mendoza's padlocked roastery, and hand Ray and Marcus the certified January 14 wire for Monday's 9:00 AM Maricopa hearing.",
        },
    }
    beats.append((p116, b116))

    # =========================================================================
    # BEAT 117: Ground-Level Cost - Padlock on the Roaster
    # (Sat Jan 23, 2027, 6:40 PM MST / 5:40 PM PST / 2027-01-24T01:40:00Z - Scottsdale Roastery)
    # =========================================================================
    p117 = (
        "Time-skip four hours and twenty-five minutes to Saturday, January 23 at 6:40 PM MST (2027-01-24T01:40:00Z) after pushing my dusty sedan straight down Highway Ninety-Three across Hoover Dam and through Wickenburg dusk to Ray Mendoza's Scottsdale roastery. "
        "Inside, the espresso bar sits quiet under warm hanging bulbs while a thick brass Sonoran Palm padlock hangs ugly across the back green-bean storage steel door, with Ray Mendoza, Marcus, and Evan Prieto standing beside stacks of canceled wholesale order slips. "
        "I set Marcus Levin's certified federal wire extract squarely on the cedar counter, refuse to pretty up the weekend damage, and lay both the cost and Monday's ammunition straight before Ray: "
        "\"I am not going to stand here and tell you this didn't cost you real money, Ray, because I can read those canceled cafe slips from the door. "
        "Bradford Keene called me four hours ago offering to cut that brass padlock tonight if we buried his forged escrow key in Delaware, and I told him to go to hell on tape. "
        "Instead, read line fourteen of this certified New York Attorney General wire extract: Rafael Solis wired one hundred eighty thousand dollars from Coral Gables straight into Sonoran Palm two hours after my January fourteenth proffer. "
        "Give me the exact dollar bleed from this weekend padlock, and tell me straight whether our Arizona counsel is ready for Maricopa Courtroom Four at nine a.m. Monday.\""
    )
    s117 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - EVENING",
        "",
        "Amber bulbs glow over twelve empty folding chairs and a heavy brass padlock chaining the back storage door. RAY MENDOZA studies the certified wire sheet beside MARCUS and EVAN PRIETO.",
        "",
        "ROMAN",
        "I am not going to stand here and tell you this didn't cost you real money, Ray, because I can read those canceled cafe slips from the door. Bradford Keene called me four hours ago offering to cut that brass padlock tonight if we buried his forged escrow key in Delaware, and I told him to go to hell on tape. Instead, read line fourteen of this certified New York Attorney General wire extract: Rafael Solis wired one hundred eighty thousand dollars from Coral Gables straight into Sonoran Palm two hours after my January fourteenth proffer. Give me the exact dollar bleed from this weekend padlock, and tell me straight whether our Arizona counsel is ready for Maricopa Courtroom Four at nine a.m. Monday. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "scottsdale_roastery_studio", "emotional": "cool_unblinking_resolve -> grounded_accountable_grit"}, "Roman drives back from Las Vegas and delivers the certified Jan 14 Sonoran Palm wire extract directly to Ray Mendoza"),
        "",
        "RAY MENDOZA",
        "Four thousand two hundred dollars, Roman. Three hundred sixty pounds of washed Guatemalan green beans locked behind that steel door, two Sunday bakery accounts I had to send to a competitor in Tempe, plus our local eviction lawyer's weekend filing fee. That money does not magically reappear when a judge bangs a gavel Monday morning, either. Still, if you had taken Bradford Keene's rotten little side deal just to unlock my back door twelve hours early, I would have thrown your folding chairs into the alley myself. "
        + sc("M", "person_or_agent", "npc_ray_mendoza", 50, {"emotional": "grim_cornered_grit -> fierce_unbought_resolve", "knowledge_gained": "holds_certified_180k_coral_gables_wire_proving_sonoran_palm_retaliation_and_faces_4200_weekend_loss"}, "Ray Mendoza tallies his real $4,200 weekend loss and backs Roman refusing Keene dirty side deal"),
        "",
        "Ray taps line fourteen once with a stained thumbnail, sliding Roman a plain ceramic mug of dark roast.",
        "",
        "RAY MENDOZA",
        "Our Arizona counsel already scanned Miriam's packet and Judge David Okafor's clerk put our retaliatory-lockout brief on top of Monday's nine a.m. forcible-detainer calendar. With Rafael Solis's own signature on a hundred-eighty-grand transfer two hours after your proffer, Sonoran Palm's little chair-code story won't survive ten minutes in Courtroom Four.",
        "",
        "EVAN PRIETO",
        "Good, because half of Tuesday's twelve chairs already texted saying they are sitting on the public gallery bench behind Ray Monday at nine o'clock sharp. Oh, and Halek, Diane and I went back to that Gilbert taco place last night, zero synthetic voice notes in my ear, and she laughed when I showed her Pacific Monthly's Saturday update. Don't look so guilty about the padlock; Ray isn't the only guy in this room who got tired of billionaires thinking working people fold on cue. "
        + sc("M", "person_or_agent", "npc_evan_prieto", 25, {"social_relational": "mobilizes_scottsdale_workshop_regulars_to_sit_behind_ray_at_monday_9am_court"}, "Evan confirms workshop regulars are showing up publicly in Maricopa Courtroom 4 Monday morning"),
        "",
        "MARCUS",
        "Sit down and drink Ray's coffee before you fall over, Roman. You drove five hours on fumes, you are sitting on twelve hundred bucks until Stripe unfreezes, and tomorrow we prep every single exhibit so Monday nine a.m. finishes clean before Nevada even opens its doors.",
    ])
    b117 = {
        "turn_metadata": {
            "beat_id": 117,
            "scene_title": "Padlock on the Roaster",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-01-24T01:40:00Z",
            "in_world_day_label": "Saturday, Jan 23, 2027 - 6:40 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 25 minutes",
            "calendar_check": "Advances monotonically +4h25m from Beat 116 (2027-01-23T21:15Z -> 2027-01-24T01:40Z = Sat 6:40 PM MST); spatial drive US-93 Vegas->Scottsdale verified.",
            "why_cut_here": "Cuts on real community grounding and unvarnished $4,200 math before Sunday's quiet pre-battle pause.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Ray's unvarnished loss count and honest confirmation that Arizona court prep is airtight for Monday 9 AM.",
                    "what_if_they_fail": "Ray loses twelve years of honest business to a two-hour timezone gap before Las Vegas even votes.",
                    "why_now": "Saturday night is the final window to lock exhibits before Monday 9:00 AM MST Courtroom Four.",
                },
                "value_charge_flip": "scottsdale_morale: isolated_dread -> grounded_solidarity",
                "active_opposition_and_clock": "$4,200 permanent weekend roasting loss + 38 hours to Monday 9:00 AM MST Maricopa Courtroom 4.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Standing on principle still costs working people $4,200 in spoiled orders and real sleep. SHOULD: Nobody hides the cost behind inspirational slogans.",
            "pressure_and_dilemma": "Ray absorbs $4,200 of permanent damage to refuse a dirty back-channel release, trusting Judge Okafor's Monday calendar.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Evan Prieto's grounded dinner with Diane stands as living rebuttal to the synthetic $199/month voice funnel.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah stays in Las Vegas on the press beat while Roman preps Scottsdale; zero docket overlap.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Ray's $4,200 weekend loss proves the chokehold drew real blood even as line 14 arms Monday 9 AM Courtroom 4.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "active_latent",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "Nadia Osei's Saturday spoliation referral reinforces Ray's retaliatory-eviction defense in Arizona.",
                },
            ],
            "who_knows_what": {
                "npc_ray_mendoza": {
                    "knows": ["Weekend padlock already cost him $4,200 in wholesale orders and legal fees", "Roman refused Keene's dirty carve-out", "Line 14 proves Coral Gables wired $180,000 to Sonoran Palm on Jan 14"],
                    "falsely_believes": ["Judge Okafor might award punitive damages right from the bench Monday morning"],
                    "hides": ["Quiet exhaustion watching twelve years of work hinge on one Monday hearing"],
                    "must_not_know": ["About Hannah's Las Vegas motel night or Camila's Quincy rehab clinic"],
                    "nested_tom": ["Ray believes Roman feels personally responsible for the padlock even though Solis pulled the trigger."],
                },
                "npc_evan_prieto": {
                    "knows": ["Half of Tuesday's twelve chairs are showing up in Maricopa Courtroom 4 Monday at 9 AM", "Pacific Monthly's Saturday spoliation update went live"],
                    "falsely_believes": ["Roman's studio finances are comfortable once Stripe unlocks"],
                    "hides": ["Quiet pride that his dinner with Diane went warmly without a single scripted line"],
                    "must_not_know": ["Roman's $1,240 checking balance"],
                    "nested_tom": ["Evan believes Roman needed to hear that ordinary guys in the room have his back."],
                },
            },
            "cause_and_effect": "Beat 116 refusal of Keene's carve-out -> Because Roman drives straight back down US-93 with Levin's certified Jan 14 $180k wire, Ray owns his real $4,200 weekend loss and locks Monday 9:00 AM Maricopa exhibits with twelve-chair solidarity -> Sets up Sunday's honest bi-coastal friction call before Monday's three-front storm.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Wave off the padlock cheerfully and say money doesn't matter among friends.",
                    "original_chosen_reaction": "Name the exact $4,200 loss in washed Guatemalan beans, Tempe accounts, and lawyer fees bluntly, then still back Roman's refusal of Keene's rotten deal.",
                    "new_light_reframe": "Working-class dignity with real ledgers instead of sentimental speeches.",
                    "voice_fingerprint_check": "Plain small-business grit ('Three hundred sixty pounds of washed Guatemalan green beans', 'thrown your folding chairs into the alley myself').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Sitting among twelve plain folding chairs after three weeks of marble lobbies and federal offices reminds him exactly what he refuses to lose.",
                    "whole_life_pressure": "Stiff lower back from five hours on US-93; $1,240 cash balance.",
                    "sensory_perceptions": {
                        "sight": "Heavy brass padlock hanging incongruously against Ray's hand-chalked roast board.",
                        "hearing": "Low hum of the espresso boiler and Marcus's steady voice.",
                        "touch_and_kinesthetics": "Warm ceramic mug thawing tired fingers.",
                        "smell": "Dark Guatemalan roast and cedar counters.",
                        "taste": "Rich unsweetened black coffee.",
                    },
                    "triggered_memories": ["Beat 60 telling Greg Halvorsen to keep his $45,000 luxury charisma check in this exact room."],
                    "emotions": {
                        "surface_emotion": "grounded_accountable_grit",
                        "hidden_underlying_emotion": "fierce_determination_to_cut_that_padlock_legally_monday_morning",
                    },
                    "needs": ["Prep Monday 9:00 AM exhibits cleanly and check in with Hannah tomorrow strictly off-docket"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Twelve years of honest coffee work refuse to bow to a Miami hotelier.",
                    "whole_life_pressure": "Two wholesale accounts waiting on Tuesday morning roast deliveries.",
                    "sensory_perceptions": {
                        "sight": "Rafael Solis's countersignature stamped clearly on line fourteen.",
                        "hearing": "Evan promising half the workshop cohort will sit in Courtroom 4 Monday.",
                        "touch_and_kinesthetics": "Warmth of the mug press against his calloused palm.",
                        "smell": "Roasted coffee oil.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Fixing his first secondhand cast-iron roaster at midnight in 2015."],
                    "emotions": {
                        "surface_emotion": "fierce_unbought_resolve",
                        "hidden_underlying_emotion": "quiet_gratitude_that_roman_never_sold_out_their_integrity",
                    },
                    "needs": ["Get that brass padlock cut by noon Monday so Tuesday roasting runs on schedule"],
                    "intentions": "Deliver the certified wire sheet to his Arizona eviction counsel at 8:00 AM Sunday.",
                    "internal_monologue": "Four thousand two hundred bucks gone either way. Fine. Watching Judge Okafor read a billionaire's hundred-eighty-grand transfer Monday at nine will be worth half of it.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Professional exhilaration tempered by the hollow silence of a Las Vegas press hotel room after Roman drove south.",
                    "whole_life_pressure": "Her Saturday spoliation bulletin just passed 1.8 million reads; Monday 10 AM Board coverage looms.",
                    "sensory_perceptions": {
                        "sight": "Bright neon Strip skyline shimmering beyond a quiet fourteenth-floor press hotel window.",
                        "hearing": "Muted traffic and Slack notifications from West 23rd Street.",
                        "touch_and_kinesthetics": "Notebook edge resting against her knee.",
                        "smell": "Hotel soap and desert air.",
                        "taste": "Lemon seltzer.",
                    },
                    "triggered_memories": ["Beat 110 quiet Flamingo Road motel lamp light barely twenty-four hours ago."],
                    "emotions": {
                        "surface_emotion": "focused_editorial_command",
                        "hidden_underlying_emotion": "sharp_quiet_ache_covering_his_endgame_from_behind_a_velvet_rope",
                    },
                    "needs": ["One brutally honest off-docket phone call with Roman Sunday morning before Monday hits"],
                    "intentions": "Finish outlining her Monday Gaming Control Board sequence and call Roman tomorrow morning.",
                    "internal_monologue": "One point eight million reads by dinner, Claire thrilled, and he is five hours south staring at a padlocked coffee shop while I sit alone in a press hotel. Tomorrow morning we drop the polite check-in act for ten minutes.",
                    "offscreen_activity": "Wraps her Saturday update edits for Claire Bennett and drafts her Monday 10:00 AM Gaming Control Board press gallery coverage plan.",
                },
            ],
        },
        "screenplay_beat": {"script": s117},
        "player_handoff": {
            "active_dilemma": "Ray absorbed a real $4,200 weekend loss without wavering and Arizona counsel has line fourteen queued for Monday 9:00 AM; Sunday morning arrives bright and tense before Monday's three-jurisdiction reckoning, and Hannah calls from her Las Vegas press hotel with real distance friction surfacing.",
            "prompt": "Step into the sunlit Scottsdale alley Sunday morning at 10:30 AM MST to take Hannah's strictly off-docket call without smoothing over the real friction of 280 miles and a velvet press rope.",
        },
    }
    beats.append((p117, b117))

    # =========================================================================
    # BEAT 118: Relational Friction (Someone Behaves Badly / Honest Crack) - Two Hundred Miles Apart
    # (Sun Jan 24, 2027, 10:30 AM MST / 9:30 AM PST / 17:30 UTC - Scottsdale Roastery Alley)
    # =========================================================================
    p118 = (
        "Time-skip fifteen hours and fifty minutes to Sunday, January 24 at 10:30 AM MST (9:30 AM PST) out in the sunlit brick alley behind Ray's roastery after finishing our final exhibit review with Arizona counsel. "
        "My phone rings with Hannah calling from her Las Vegas press hotel strictly off-docket, twenty-two hours before Monday's three gavels start falling across Phoenix, Las Vegas, and Wilmington. "
        "Hearing the clipped, wired edge in her voice the instant I pick up, I do not try to charm her or run calm stoic theater across two hundred eighty miles of desert; I lean against the warm brick wall and speak straight: "
        "\"Zero dockets, zero witnesses, zero exhibits on this call, Hannah, so your firewall stays spotless. "
        "I can hear that tight rhythm in your voice from Nevada, so do not give me the polite magazine-desk check-in where we both pretend Friday night didn't just turn back into a velvet rope twelve hours later. "
        "Tell me plainly what is actually chewing at you in that Vegas hotel room right now, because I am not going to smooth it over or pretend twenty-four hundred miles back to Brooklyn looks easy from where I am standing.\""
    )
    s118 = "\n".join([
        "EXT. SCOTTSDALE ROASTERY ALLEY - MORNING",
        "",
        "Bright winter sun warms brick behind the locked storage door. Roman leans against the wall as HANNAH (V.O.) cuts sharp across the line from Las Vegas.",
        "",
        "ROMAN",
        "Zero dockets, zero witnesses, zero exhibits on this call, Hannah, so your firewall stays spotless. I can hear that tight rhythm in your voice from Nevada, so do not give me the polite magazine-desk check-in where we both pretend Friday night didn't just turn back into a velvet rope twelve hours later. Tell me plainly what is actually chewing at you in that Vegas hotel room right now, because I am not going to smooth it over or pretend twenty-four hundred miles back to Brooklyn looks easy from where I am standing.",
        "",
        "A brisk scrape of a ceramic saucer echoes from Nevada before Hannah answers without softening a word.",
        "",
        "HANNAH (V.O.)",
        "Fine, since you asked for unvarnished: I hated watching you stand twenty feet across a marble floor yesterday morning while I had to act like a polite stranger behind a velvet rope, and I hated even more watching your dusty car disappear south while I sat here filing one point eight million reads on your crisis. And yes, part of me got petty and snapped at a desk editor ten minutes ago because I realized that even if every judge rules our way tomorrow, I still board a Tuesday flight back to Brooklyn and you still stay right there in Arizona. "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "focused_editorial_command -> raw_unguarded_friction", "social_relational": "voices_bi_coastal_resentment_honestly_under_daylight_pact"}, "Hannah drops polite distance and voices raw frustration over velvet-rope separation and Brooklyn miles"),
        "",
        "HANNAH (V.O.)",
        "Do not tell me 'we knew the geography in December,' Roman. Knowing the math in December is not the same thing as standing in an empty hotel room in January realizing we only get ten unguarded hours at a time between two different cities and two different jobs we both refuse to shrink. Tell me you haven't stared at that highway once this week wondering if two stubborn adults just signed up for a very classy slow fade.",
        "",
        "Silence hangs cleanly over sunlit brick for three seconds before Hannah exhales quietly.",
        "",
        "HANNAH (V.O.)",
        "Look, I am not asking you to pack up twelve folding chairs and move to Crown Heights, and I am sure as hell not giving up West Twenty-Third Street. That's the whole problem, isn't it? Neither of us wants the other person smaller. So here is my honest deal: survive Maricopa at nine tomorrow, dial into Nevada at ten, and if Claire signs off on my Monday follow-up by four o'clock, I am switching my Tuesday JFK flight to fly out of Phoenix instead of Las Vegas. Give me one night without a docket or a press rope before I go back east, and we put our real calendar math on your kitchen table wide awake. Deal? "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 50, {"activation_status": "firing", "intensity_level": "raw_honesty_clause_honored_setting_up_post_verdict_phoenix_reckoning"}, "Hannah honors the Daylight Pact brutal-honesty clause and proposes a post-verdict Phoenix reckoning night", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
    ])
    b118 = {
        "turn_metadata": {
            "beat_id": 118,
            "scene_title": "Two Hundred Miles Apart",
            "location_id": "scottsdale_roastery_alley",
            "in_world_timestamp": "2027-01-24T17:30:00Z",
            "in_world_day_label": "Sunday, Jan 24, 2027 - 10:30 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 50 minutes",
            "calendar_check": "Advances monotonically +15h50m from Beat 117 (2027-01-24T01:40Z -> 17:30Z = Sun 10:30 AM MST); 22.5 hours before Monday 9:00 AM Maricopa.",
            "why_cut_here": "Cuts cleanly on Hannah's honest offer—flying through Phoenix Monday evening after the verdicts to face their real calendar math awake.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Hannah's unvarnished truth instead of polite distance; Hannah wants Roman to admit the 2,400-mile cost hurts without trying to fix or minimize it.",
                    "what_if_they_fail": "Polite stoicism hardens into quiet bi-coastal resentment right after the external enemy falls.",
                    "why_now": "Sunday morning is the last quiet breath before Monday's three-jurisdiction reckoning.",
                },
                "value_charge_flip": "relational_tension: polite_suppression -> raw_adult_parity",
                "active_opposition_and_clock": "2,400 miles between Phoenix and Brooklyn + 22.5 hours to Monday 9:00 AM MST Maricopa Courtroom 4.",
                "someone_behaves_badly": "Hannah admits she snapped unfairly at a desk editor ten minutes earlier and pushes sharply at Roman's stoic armor instead of playing composed.",
            },
            "core_problem": "IS: Even winning Monday does not erase 2,400 miles between two fiercely independent careers. SHOULD: Under the Bi-Coastal Daylight Pact, neither hides real doubt behind polite calls.",
            "pressure_and_dilemma": "Admit the real sting of distance without asking either person to shrink their craft.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Strictly excluded from this personal off-docket call.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Brutal-honesty clause fires cleanly: Hannah voices distance resentment directly and proposes Monday night in Phoenix once PM-27-014 closes.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Monday 9:00 AM MST Maricopa and 1:00 PM EST Delaware clocks tick silently underneath their personal negotiation.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "active_latent",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "Hannah stays strictly inside Las Vegas press coverage for Monday 10:00 AM PST before routing through Phoenix.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Her Saturday update crossed 1.8M reads", "She snapped at an editor from distance fatigue", "She can rebook her Tuesday JFK flight through Phoenix if Claire closes PM-27-014 Monday afternoon"],
                    "falsely_believes": ["Roman rarely questions whether the 2,400 miles might wear him down too"],
                    "hides": ["Genuine vulnerability underneath her sharp tone hoping he says yes without hesitation"],
                    "must_not_know": ["About Levin's certified $180,000 Sonoran Palm wire until it enters Maricopa's public record Monday at 9 AM"],
                    "nested_tom": ["Hannah believes Roman respected her immediately by catching the tight edge in her voice instead of offering smooth reassurance."],
                },
            },
            "cause_and_effect": "Beat 117 Scottsdale night -> Because Hannah honors the Daylight Pact's brutal-honesty clause on Sunday morning instead of hiding distance fatigue, they set a clean post-verdict Phoenix reckoning once Monday's follow-up goes to press -> Cleared emotional air entering Monday morning's three-front climax.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Declare she is quitting Manhattan to move to Phoenix as soon as the case ends.",
                    "original_chosen_reaction": "Refuse to shrink either career while admitting bluntly how hard the miles sting and proposing a concrete Monday Phoenix stopover to put real calendar math on the kitchen table.",
                    "new_light_reframe": "Preserves fierce adult parity while delivering genuine romantic tension.",
                    "voice_fingerprint_check": "Dry, incisive reporter candor ('a very classy slow fade', 'two stubborn adults', 'put our real calendar math on your kitchen table wide awake').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing her name the exact slow-fade fear he drove five hours down US-93 thinking about hits far deeper than any legal threat.",
                    "whole_life_pressure": "Monday 9:00 AM MST Maricopa hearing twenty-two hours away; $1,240 checking balance.",
                    "sensory_perceptions": {
                        "sight": "Warm desert sun striping red alley brick beside Ray's parked delivery van.",
                        "hearing": "The slight scrape of Hannah's hotel saucer over a crisp cell line.",
                        "touch_and_kinesthetics": "Warm brick steady behind his shoulder blades.",
                        "smell": "Dry Scottsdale dust and faint roasted coffee through the vent.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Beat 57 standing at Sky Harbor Terminal 4 curb backing her Manhattan desk without flinching."],
                    "emotions": {
                        "surface_emotion": "steady_unguarded_candor",
                        "hidden_underlying_emotion": "fierce_hope_to_finish_monday_clean_and_pick_her_up_at_terminal_4",
                    },
                    "needs": ["Win all three Monday fronts cleanly so Tuesday's kitchen-table conversation starts on solid ground"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Saying the ugly part aloud instead of playing cool finally drops the knot between her shoulder blades.",
                    "whole_life_pressure": "Airline change fee for rerouting Tuesday's JFK ticket through Phoenix; Monday 10 AM Board briefing.",
                    "sensory_perceptions": {
                        "sight": "Las Vegas sunlight bouncing off hotel towers across the Strip.",
                        "hearing": "Three clean seconds of quiet respect on Roman's end of the line.",
                        "touch_and_kinesthetics": "Cool ceramic saucer beside her press badge.",
                        "smell": "Hotel linen and coffee.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 79 standing in Brooklyn sleet outside Franklin Avenue subway watching his duffel bag."],
                    "emotions": {
                        "surface_emotion": "raw_unguarded_friction",
                        "hidden_underlying_emotion": "warm_steady_relief_that_they_still_refuse_polite_lies",
                    },
                    "needs": ["Hear Roman meet her honestly and survive Monday's three-jurisdiction storm"],
                    "intentions": "Lock her Monday morning press seat at the Gaming Control Board and check Phoenix evening flights.",
                    "internal_monologue": "No slow fade and no shrinking either desk. Survive tomorrow morning, Halek, and let me walk into your apartment without a press rope between us.",
                    "offscreen_activity": "Checks late Monday afternoon Las Vegas-to-Phoenix flights and confirms her front-row press credential for Monday 10:00 AM PST.",
                },
            ],
        },
        "screenplay_beat": {"script": s118},
        "player_handoff": {
            "active_dilemma": "You agree cleanly to Hannah's Monday night Phoenix reckoning; now Monday morning arrives across three time zones, starting two hours ahead of Las Vegas at 9:00 AM MST inside Maricopa County Justice Courtroom 4.",
            "prompt": "Walk into Maricopa County Courtroom 4 Monday at 9:05 AM MST beside Ray Mendoza and your twelve-chair gallery to confront Sonoran Palm's forcible-detainer attorney with Rafael Solis's certified January 14 wire.",
        },
    }
    beats.append((p118, b118))

    # =========================================================================
    # BEAT 119: Front One of Three - Maricopa Courtroom Four
    # (Mon Jan 25, 2027, 9:05 AM MST / 8:05 AM PST / 11:05 AM EST / 16:05 UTC)
    # =========================================================================
    p119 = (
        "Time-skip twenty-two hours and thirty-five minutes to Monday, January 25 at 9:05 AM MST (8:05 AM PST, two full hours ahead of Las Vegas's Gaming Control Board vote) inside fluorescent Maricopa County Justice Courtroom Four. "
        "Ray Mendoza sits steady beside our Arizona eviction counsel at the defense table while Evan Prieto, Kyle, Marcus, and five other Scottsdale workshop men fill the wooden public bench behind us. "
        "Across the aisle, Sonoran Palm Commercial Partners' local attorney Keith Lindstrom finishes arguing that Ray's twelve folding chairs violated commercial storage covenants and demands immediate forcible detainer before noon. "
        "When Judge David Okafor swears me in as Ray's material witness and asks why an Arizona commercial lease dispute belongs anywhere near a Las Vegas casino investigation, I place Marcus Levin's certified wire extract flat on the witness lectern and answer plainly: "
        "\"Because Sonoran Palm is not an independent Scottsdale landlord enforcing fire code, Your Honor. "
        "Exhibit A on your bench is a certified New York Attorney General treasury extract proving Coral Gables Hospitality Ventures wired one hundred eighty thousand dollars directly into Sonoran Palm Commercial Partners at four-twelve p.m. Eastern on January fourteenth, exactly two hours after I testified against Coral Gables's chairman Rafael Solis at Twenty-Eight Liberty Street. "
        "Exhibit B is Saturday's public Nevada Gaming Control criminal spoliation referral against Mr. Solis, whose outside counsel called my attorney forty hours ago offering to cut Ray Mendoza's padlock early if I suppressed a forged Delaware document. "
        "This lockout is witness retaliation wearing a brass padlock.\""
    )
    s119 = "\n".join([
        "INT. MARICOPA COUNTY JUSTICE COURTROOM FOUR - MORNING",
        "",
        "Fluorescent light washes oak benches packed with EVAN PRIETO, KYLE, and MARCUS. JUDGE DAVID OKAFOR, 57, lifts Exhibit A while KEITH LINDSTROM, 44, adjusts his collar beside RAY MENDOZA's defense table.",
        "",
        "ROMAN",
        "Because Sonoran Palm is not an independent Scottsdale landlord enforcing fire code, Your Honor. Exhibit A on your bench is a certified New York Attorney General treasury extract proving Coral Gables Hospitality Ventures wired one hundred eighty thousand dollars directly into Sonoran Palm Commercial Partners at four-twelve p.m. Eastern on January fourteenth, exactly two hours after I testified against Coral Gables's chairman Rafael Solis at Twenty-Eight Liberty Street. Exhibit B is Saturday's public Nevada Gaming Control criminal spoliation referral against Mr. Solis, whose outside counsel called my attorney forty hours ago offering to cut Ray Mendoza's padlock early if I suppressed a forged Delaware document. This lockout is witness retaliation wearing a brass padlock. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "maricopa_justice_courtroom_4", "emotional": "steady_unguarded_candor -> crisp_sworn_precision"}, "Roman testifies under oath in Maricopa Courtroom 4 entering Levin certified $180,000 Coral Gables-to-Sonoran-Palm wire"),
        "",
        "KEITH LINDSTROM",
        "Objection, Your Honor, pure hearsay theatre from a Nevada regulatory side-show! Regardless of who funded Sonoran Palm's LLC acquisition, Mr. Mendoza operated unlicensed group seminars adjacent to commercial roasting equipment and refused Friday's cure demand. Forcible detainer statutes in Maricopa County turn strictly on lease terms, not New York press clippings.",
        "",
        "Judge Okafor taps the certified blue seal on Exhibit A without blinking.",
        "",
        "JUDGE DAVID OKAFOR",
        "Overruled, Mr. Lindstrom. This is a certified state Attorney General treasury record bearing Rafael Solis's own wire approval on the exact afternoon Mr. Halek entered a New York proffer room, paired with twelve years of zero prior code citations and timely rent receipts from Mr. Mendoza. Arizona courts do not rubber-stamp retaliatory commercial lockouts engineered to intimidate witnesses in sister-state enforcement actions.",
        "",
        "Judge Okafor signs the minute order briskly and slides it to his clerk.",
        "",
        "JUDGE DAVID OKAFOR",
        "Sonoran Palm's petition for forcible detainer is denied. I am entering a ninety-day equitable injunction barring lockout or lease interference while Coral Gables's receivership unwinds, and I order Sonoran Palm's agent to cut that storage padlock under deputy supervision by twelve noon today. Be clear on the flip side, Mr. Mendoza: summary court does not award punitive damages for spoiled weekend coffee beans or attorney fees, and you continue escrowing full monthly market rent on the first of every month without exception. Next case. "
        + sc("W", "object", "obj_sonoran_palm_filing", 75, {"spatial_location": "maricopa_court_minute_order", "functional_or_digital_state": "forcible_detainer_denied_padlock_ordered_cut_by_noon_90_day_equitable_injunction_ray_absorbs_4200_weekend_loss"}, "Judge Okafor denies Sonoran Palm eviction, orders padlock cut by noon, and leaves Ray absorbing his $4,200 weekend loss"),
        "",
        "RAY MENDOZA",
        "Fair rent on the first and the lock off by noon, Your Honor. I'll eat the weekend beans and keep my keys. Come on, Roman, grab your laptop; Las Vegas opens its full Board doors in fifty minutes. "
        + sc("M", "person_or_agent", "npc_ray_mendoza", 50, {"emotional": "fierce_unbought_resolve -> gruff_relieved_dignity", "social_relational": "retains_12_year_scottsdale_roastery_under_90_day_injunction_eating_4200_weekend_loss"}, "Ray Mendoza saves his roastery cleanly at 9:05 AM MST while accepting the $4,200 weekend loss"),
    ])
    b119 = {
        "turn_metadata": {
            "beat_id": 119,
            "scene_title": "Front One: Maricopa Courtroom Four",
            "location_id": "maricopa_justice_courtroom_4",
            "in_world_timestamp": "2027-01-25T16:05:00Z",
            "in_world_day_label": "Monday, Jan 25, 2027 - 9:05 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 35 minutes",
            "calendar_check": "Advances monotonically +22h35m from Beat 118 (Sun 17:30Z -> Mon 16:05Z = 9:05 AM MST / 8:05 AM PST / 11:05 AM EST); Front 1 lands 2 hours before Vegas 10 AM PST.",
            "why_cut_here": "Cuts right as Front One closes cleanly (yes, but Ray still eats $4,200 and pays full market rent) and the 55-minute race to Front Two (Vegas 10 AM PST) begins.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Ray want Judge Okafor to deny forcible detainer and cut the brass padlock; Sonoran Palm wants Ray locked out two hours before Las Vegas votes.",
                    "what_if_they_fail": "Constables lock Ray's twelve-year roastery before Nevada even calls its roll.",
                    "why_now": "Monday 9:00 AM MST court calendar runs two hours ahead of Las Vegas 10:00 AM PST.",
                },
                "value_charge_flip": "scottsdale_roastery: locked_out -> saved_with_real_scar",
                "active_opposition_and_clock": "Keith Lindstrom pushing strict lease forfeiture + 55 minutes until Las Vegas 10:00 AM PST full Gaming Control Board vote.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning Arizona eviction court saves Ray's doors, yet summary court refuses to hand back his $4,200 weekend loss. SHOULD: Real justice stops the theft without handing out magic windfalls.",
            "pressure_and_dilemma": "Even with Front One won cleanly, two more jurisdictions (Las Vegas 10 AM PST and Wilmington 1 PM EST) decide whether Solis and Keene stay buried permanently.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Exhibit B's spoliation referral connects Scottsdale's lockout directly back to Coral Gables's synthetic voice empire.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Maricopa order enters public Arizona court records cleanly ahead of Las Vegas's 10 AM press call.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Scottsdale half of the chokehold snaps under Judge Okafor's 90-day injunction, leaving Delaware Rule 65 at 1 PM EST as the final leg.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "firing",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "Fifty-five minutes remain until Nadia Osei convenes the full five-member Nevada Gaming Control Board.",
                },
            ],
            "who_knows_what": {
                "npc_ray_mendoza": {
                    "knows": ["Judge Okafor denied forcible detainer and ordered the padlock cut by noon", "He gets zero punitive damages and absorbs the $4,200 weekend loss while keeping market rent current"],
                    "falsely_believes": ["Las Vegas's 10 AM Board vote is a mere formality now"],
                    "hides": ["Deep quiet emotion seeing seven of Roman's workshop students pack the bench behind him"],
                    "must_not_know": ["What Solis's new criminal defense lawyer plans to propose at 10 AM PST"],
                    "nested_tom": ["Ray believes Roman finally saw how deeply this ordinary Scottsdale room stands behind him."],
                },
            },
            "cause_and_effect": "Beat 117 certified Jan 14 wire -> Because Roman testifies under oath with Levin's $180,000 Coral Gables-to-Sonoran-Palm extract, Judge Okafor denies eviction and orders the padlock cut by noon while denying punitive windfalls -> Front One is secured cleanly, sending Roman straight back to the roastery terminal for Front Two (Las Vegas 10 AM PST).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Cheer loudly in court and hug Roman while the judge awards $50,000 in damages.",
                    "original_chosen_reaction": "Accept Judge Okafor's dry refusal of punitive damages without whining, claiming his keys and telling Roman to grab his laptop for Nevada.",
                    "new_light_reframe": "Preserves working-class realism and crisp procedural momentum into Front Two.",
                    "voice_fingerprint_check": "Unsentimental pragmatic grit ('Fair rent on the first and the lock off by noon', 'eat the weekend beans').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Evan Prieto, Kyle, and Marcus fill the gallery bench behind Ray gives him quieter steadiness than any Vegas win ever did.",
                    "whole_life_pressure": "Fifty-five minutes to drive back to the roastery and connect onto Nadia Osei's sworn Nevada Board witness link.",
                    "sensory_perceptions": {
                        "sight": "Judge Okafor's fountain pen signing the minute order beneath bright courtroom tubes.",
                        "hearing": "Keith Lindstrom snapping his briefcase shut in stiff silence.",
                        "touch_and_kinesthetics": "Cool oak rail under his hand stepping down from the witness box.",
                        "smell": "Floor polish and damp winter wool.",
                        "taste": "Dry courthouse air.",
                    },
                    "triggered_memories": ["Beat 30 Clark County Courtroom 14 watching Judge Castellano dissolve Tarek's perjury freeze."],
                    "emotions": {
                        "surface_emotion": "crisp_sworn_precision",
                        "hidden_underlying_emotion": "fierce_gratitude_that_ray_kept_his_twelve_year_room",
                    },
                    "needs": ["Connect cleanly onto Las Vegas's 10:00 AM PST full Gaming Control Board witness feed"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Twelve years of early mornings survived a billionaire's padlock intact.",
                    "whole_life_pressure": "Deputy scheduled to supervise the bolt-cutter removal by noon.",
                    "sensory_perceptions": {
                        "sight": "Signed minute order tucked crisp inside his breast pocket.",
                        "hearing": "Evan and Kyle offering quiet congratulations at the courtroom door.",
                        "touch_and_kinesthetics": "Stiff knees straightening easily as he stands.",
                        "smell": "Old courtroom oak.",
                        "taste": "Plain coffee from his thermos.",
                    },
                    "triggered_memories": ["Opening the roastery shutters on his very first Scottsdale Saturday."],
                    "emotions": {
                        "surface_emotion": "gruff_relieved_dignity",
                        "hidden_underlying_emotion": "deep_pride_that_they_won_without_bending_once",
                    },
                    "needs": ["Get back to the shop before noon to watch the padlock come off"],
                    "intentions": "Unlock the front door and set up the laptop for Roman's 10:00 AM PST Nevada witness call.",
                    "internal_monologue": "Four grand out of pocket and my back door opens by noon. Cheap price to keep my name clean.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia_osei",
                    "entity_type": "human",
                    "unconscious_effects": "Iron statutory focus finalizing the five-member Board revocation packet.",
                    "whole_life_pressure": "Packed Las Vegas press gallery and Wall Street credit analysts dialing into the livestream.",
                    "sensory_perceptions": {
                        "sight": "Red criminal-spoliation binder centered neatly beside the Board microphone.",
                        "hearing": "Staff clerks testing remote sworn-witness audio from Scottsdale.",
                        "touch_and_kinesthetics": "Steel pen resting cool beside her printed motion.",
                        "smell": "Hearing-room carpet and dry Nevada air.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 58 signing Dante Morales's revocation order on Docket NGC-26-4092."],
                    "emotions": {
                        "surface_emotion": "icy_statutory_precision",
                        "hidden_underlying_emotion": "quiet_resolve_to_reject_any_cosmetic_corporate_step_down",
                    },
                    "needs": ["Put Roman's final sworn verification alongside Maya's VPN proof and Camila's wire ledger before the five-member Board"],
                    "intentions": "Call Docket NGC-27-0118 to order at 10:00 AM PST sharp.",
                    "internal_monologue": "Solis's new Miami criminal counsel just circulated a voluntary step-down memo. Too late by forty-eight hours and two wiped Strip blades.",
                    "offscreen_activity": "Receives the public Maricopa minute order onto her supplemental docket and prepares to gavel open the 10:00 AM PST full Gaming Control Board vote.",
                },
            ],
        },
        "screenplay_beat": {"script": s119},
        "player_handoff": {
            "active_dilemma": "Front One is won cleanly: Judge Okafor denied forcible detainer and ordered Ray's padlock cut by noon (with Ray absorbing the $4,200 weekend loss). Now Front Two opens in Las Vegas at 10:00 AM PST as Rafael Solis tries a slick last-minute management step-down before the five-member Gaming Control Board.",
            "prompt": "Dial onto Nevada Gaming Control's sworn remote witness link at 10:05 AM PST (11:05 AM MST) from Scottsdale as Rafael Solis makes his final patrician play before Deputy Director Nadia Osei and the full five-member Board.",
        },
    }
    beats.append((p119, b119))

    # =========================================================================
    # BEAT 120: Front Two of Three - Revocation at Ten O'Clock (EXPIRES trg_s2_strip_server_freeze)
    # (Mon Jan 25, 2027, 10:05 AM PST / 11:05 AM MST / 1:05 PM EST / 18:05 UTC)
    # =========================================================================
    p120 = (
        "Two hours later at 11:05 AM MST (10:05 AM PST / 1:05 PM EST), seated at Ray's scarred cedar table in Scottsdale with Marcus and Ray listening silently off-camera, I connect live onto the official sworn remote witness monitor inside Nevada Gaming Control Hearing Room One in Las Vegas. "
        "On the wide chamber screen, Hannah Cole sits crisp in the packed front press row with her notebook open, Valeria sits straight-backed in the compliance gallery, and Rafael Solis sits opposite the five-member Board beside his newly retained Miami criminal counsel Pauline O'Hara, who just offered a smooth 'voluntary executive step-down into blind trust' to salvage Coral Gables's three-hundred-million-dollar Strip hotel licenses. "
        "When Deputy Director Nadia Osei invites my final sworn confirmation on the public microphone before calling the roll, I keep my voice flat, unhurried, and completely stripped of Strip theater: "
        "\"Under penalty of perjury, Deputy Director Osei and Members of the Board, I confirm that every exhibit bearing my signature on Docket NGC-27-0118 stands unaltered. "
        "Two hours ago in Maricopa County Courtroom Four, Judge David Okafor reviewed certified New York Attorney General wire records proving Mr. Solis personally approved one hundred eighty thousand dollars to acquire my landlord's commercial note two hours after my January fourteenth proffer. "
        "That wire sits beside Saturday's two-fourteen a.m. Miami executive VPN firmware wipe and Ms. Duarte's authenticated Palisade wire ledger. "
        "A blind trust does not erase a deliberate spoliation order under an active Nevada seal, and I have nothing further to add.\""
    )
    s120 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO / NEVADA GAMING CONTROL HEARING ROOM ONE - DAY",
        "",
        "On screen, HANNAH writes in the press row while VALERIA watches behind RAFAEL SOLIS, PAULINE O'HARA, 55, and NADIA OSEI.",
        "",
        "ROMAN",
        "Under penalty of perjury, Deputy Director Osei and Members of the Board, I confirm that every exhibit bearing my signature on Docket NGC-27-0118 stands unaltered. Two hours ago in Maricopa County Courtroom Four, Judge David Okafor reviewed certified New York Attorney General wire records proving Mr. Solis personally approved one hundred eighty thousand dollars to acquire my landlord's commercial note two hours after my January fourteenth proffer. That wire sits beside Saturday's two-fourteen a.m. Miami executive VPN firmware wipe and Ms. Duarte's authenticated Palisade wire ledger. A blind trust does not erase a deliberate spoliation order under an active Nevada seal, and I have nothing further to add.",
        "",
        "PAULINE O'HARA (ON SCREEN)",
        "Board Members, Mr. Solis reserves all Fifth Amendment privileges regarding Saturday's network anomaly and offers immediate permanent resignation from operational control so three thousand Strip hotel employees and three hundred million in institutional credit are not punished for an unverified software dispute.",
        "",
        "Nadia Osei leans cleanly into her lectern microphone.",
        "",
        "NADIA OSEI (ON SCREEN)",
        "Counsel, NRS Four-Sixty-Three does not bargain suitability behind a cosmetic step-down after a licensee zeroes two preserved Strip gateway blades using an executive Miami VPN key, lies under oath regarding Palisade Network Services, and finances retaliatory eviction in Arizona. We have Maya's signed TLS origin hashes, Camila Duarte's authenticated wire ledger bearing Mr. Solis's signature, and certified Exhibit Four-C. Chairwoman, I move for immediate permanent revocation of Coral Gables Hospitality Ventures' Nevada gaming suitability clearance, placement of the Strip tower licenses into state-supervised receivership so hourly hotel staff keep their paychecks, and execution of formal criminal referrals to the United States Attorney and New York Attorney General.",
        "",
        "Five hands rise in unison as the gavel drops once.",
        "",
        "NADIA OSEI (ON SCREEN)",
        "The vote is five to zero. Coral Gables Hospitality Ventures' suitability clearance is permanently revoked effective ten-twelve a.m. Pacific. The emergency preservation freeze is hereby converted into permanent revocation and receivership. Docket NGC-27-0118 is closed. "
        + sc("W", "person_or_agent", "npc_rafael_solis", 100, {"emotional": "cornered_predatory_venom -> hollowed_silent_collapse", "social_relational": "stripped_permanently_of_nevada_gaming_suitability_300m_refinancing_dead_criminal_referral_active"}, "Nevada Gaming Control Board votes 5-0 revoking Coral Gables suitability clearance and executing criminal referrals")
        + " " + sc("W", "object", "obj_ngc_suitability_calendar", 100, {"functional_or_digital_state": "5_0_permanent_revocation_entered_strip_properties_in_state_receivership_criminal_referral_transmitted"}, "Docket NGC-27-0118 closes in 5-0 permanent revocation")
        + " " + sc("N", "rule_or_effect", "trg_s2_strip_server_freeze", 100, {"activation_status": "active -> expired", "intensity_level": "resolved_by_5_0_permanent_revocation_and_federal_criminal_referral"}, "NRS 463 Suitability Freeze explicitly resolved and retired by unanimous Board revocation", trigger_id="trg_s2_strip_server_freeze", targets=["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"]),
        "",
        "Solis stands silent as Roman's phone rings with Miriam Cho.",
        "",
        "MARCUS",
        "Five to zero, Roman, and the hourly hotel workers keep their jobs under receivership while Solis walks out into federal subpoenas. Answer Miriam right now; Delaware just called Bradford Keene to the podium.",
    ])
    b120 = {
        "turn_metadata": {
            "beat_id": 120,
            "scene_title": "Front Two: Revocation at Ten O'Clock",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-01-25T18:05:00Z",
            "in_world_day_label": "Monday, Jan 25, 2027 - 11:05 AM MST / 10:05 AM PST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours",
            "calendar_check": "Advances monotonically +2h from Beat 119 (16:05Z -> 18:05Z = 10:05 AM PST / 11:05 AM MST / 1:05 PM EST); Front Two hits exactly at 10 AM PST.",
            "why_cut_here": "Cuts right as the 5-0 revocation gavel drops, expiring `trg_s2_strip_server_freeze`, and Miriam calls live from Front Three (Wilmington Federal Court).",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Solis wants the five-member Board to accept a blind-trust step-down saving his $300M licenses; Nadia Osei and Roman want permanent revocation on the verified record.",
                    "what_if_they_fail": "Coral Gables restructures cosmetically, refinances $300M, and crushes every witness in civil appeals.",
                    "why_now": "Monday 10:00 AM PST is the statutory 72-hour revocation vote deadline.",
                },
                "value_charge_flip": "coral_gables_empire: 300m_leverage -> permanently_revoked_in_receivership",
                "active_opposition_and_clock": "Pauline O'Hara invoking Fifth Amendment + 3,000 Strip worker jobs as shield; Front Three (Wilmington 1 PM EST) ringing immediately.",
                "someone_behaves_badly": "Solis hides behind hourly Strip hotel workers' paychecks to beg for a cosmetic blind trust after wiping servers from Miami.",
            },
            "core_problem": "IS: Solis uses 3,000 hotel employees as human shields for his $300M equity. SHOULD: State-supervised receivership protects the workers while permanently stripping Solis.",
            "pressure_and_dilemma": "Revoking suitability without destroying hourly hotel workers—solved cleanly by statutory Nevada receivership.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Nevada's 5-0 revocation destroys Coral Gables's capital backbone powering Biscayne and Aurelia.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah captures the entire 5-0 Board vote cleanly from the Las Vegas public press gallery with zero private contact.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Only Bradford Keene's Delaware Rule 65 hearing (ringing live right now) remains standing.",
                },
                {
                    "trigger_id": "trg_s2_strip_server_freeze",
                    "status": "expired_explicitly",
                    "targets": ["npc_rafael_solis", "npc_nadia_osei", "npc_valeria", "pc_roman"],
                    "interaction_or_collision": "Explicitly expired by 5-0 permanent revocation, receivership order, and federal criminal referral.",
                },
            ],
            "who_knows_what": {
                "npc_rafael_solis": {
                    "knows": ["Nevada Gaming Control voted 5-0 permanently revoking Coral Gables's suitability clearance", "His Strip properties entered state-supervised receivership", "Criminal spoliation and wire-fraud referrals went to US Attorney and NY AG"],
                    "falsely_believes": ["His private jet waiting at Reid International FBO can still carry him back to Miami before federal agents move"],
                    "hides": ["Total interior shock as twenty-five years of patrician immunity evaporate under camera flashbulbs"],
                    "must_not_know": ["That Marcus Levin already coordinated federal agents to serve him a grand-jury target letter at the private FBO"],
                    "nested_tom": ["Solis believes Pauline O'Hara can at least buy him forty-eight hours in Miami before arraignment."],
                },
                "npc_hannah": {
                    "knows": ["Nevada Gaming Control voted 5-0 revoking Coral Gables permanently", "Maricopa County already ruled for Ray Mendoza two hours ago", "Roman's sworn remote testimony stood spotless on the public mic"],
                    "falsely_believes": ["Delaware's 1 PM EST Rule 65 hearing might still drag into Tuesday"],
                    "hides": ["Electrified journalist triumph knowing this follow-up closes PM-27-014 definitively"],
                    "must_not_know": ["That Miriam Cho is about to secure a Rule 11 Bar referral against Bradford Keene in thirty minutes"],
                    "nested_tom": ["Hannah believes Claire Bennett will greenlight her follow-up before four o'clock so she can make that evening flight to Phoenix."],
                },
            },
            "cause_and_effect": "Beat 119 Maricopa victory -> Because Roman enters the Maricopa wire confirmation alongside Maya's VPN hashes and Camila's Palisade ledger, the full Nevada Gaming Control Board votes 5-0 to permanently revoke Coral Gables and place its Strip licenses into receivership -> Expires `trg_s2_strip_server_freeze` and feeds straight into Miriam Cho's live Wilmington Federal Court call.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael_solis",
                    "obvious_cliche_reaction": "Launch into a villainous tirade at the Board microphone.",
                    "original_chosen_reaction": "Sit completely silent under Fifth Amendment advice while his Miami criminal lawyer tries to use 3,000 hotel jobs as leverage for a blind trust, then stand in cold silence as the gavel falls.",
                    "new_light_reframe": "Authentic white-collar tragedy: when the numbers fail, billionaires invoke the Fifth and walk out without a speech.",
                    "voice_fingerprint_check": "Criminal-counsel formality ('reserves all Fifth Amendment privileges', 'three thousand Strip hotel employees').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Solis stand in total silence while Hannah writes cleanly in the front row closes the entire Strip chapter without a single word of gloating.",
                    "whole_life_pressure": "Miriam Cho's Wilmington call buzzing right beside his laptop; Front Three starts now.",
                    "sensory_perceptions": {
                        "sight": "Five raised hands on the Vegas livestream and Hannah's dark head bent over her notebook behind the rail.",
                        "hearing": "The crisp single thud of the Nevada gavel followed immediately by Miriam's incoming ring.",
                        "touch_and_kinesthetics": "Warm laptop rim under his fingertips, breathing slow and even.",
                        "smell": "Fresh Scottsdale espresso from Ray's bar.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 58 standing in the Las Vegas Annex corridor watching Dante Morales walk out in silence."],
                    "emotions": {
                        "surface_emotion": "calm_unsentimental_clarity",
                        "hidden_underlying_emotion": "sharp_focus_turning_immediately_to_wilmington_for_camila_dennis_and_maya",
                    },
                    "needs": ["Pick up Miriam Cho's Wilmington federal court line and finish Front Three cleanly"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Pure razor focus stepping into Wilmington Federal Court with Nevada's 5-0 revocation order hot off the clerk's wire.",
                    "whole_life_pressure": "Twenty minutes until Judge Margaret Holloway calls Bradford Keene's emergency Rule 65 motion.",
                    "sensory_perceptions": {
                        "sight": "PDF of Nevada's 5-0 revocation order loading crisp onto her courthouse tablet.",
                        "hearing": "Federal court bailiff announcing the 1:30 PM calendar call after lunch recess.",
                        "touch_and_kinesthetics": "Leather briefcase strap cutting across her shoulder.",
                        "smell": "Wilmington federal corridor marble and winter rain.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Beat 83 staring down Bradford Keene on Chambers Street after he threatened her clients."],
                    "emotions": {
                        "surface_emotion": "razor_litigator_triumph",
                        "hidden_underlying_emotion": "fierce_determination_to_return_every_dollar_of_the_14k_bond_and_nail_keene",
                    },
                    "needs": ["Put Nevada's 5-0 revocation and Keene's Saturday quid-pro-quo transcript straight before Judge Holloway"],
                    "intentions": "Patch Roman, Dennis, and Maya onto the public Wilmington court teleconference bridge.",
                    "internal_monologue": "Five to zero at ten-twelve Pacific, and Bradford Keene is standing ten feet from me looking like he wants to withdraw his motion quietly. Not a chance, Bradford.",
                    "offscreen_activity": "Downloads Nadia Osei's certified 5-0 revocation order inside Wilmington Federal Courthouse and connects Roman onto Judge Holloway's 1:35 PM EST hearing bridge.",
                },
            ],
        },
        "screenplay_beat": {"script": s120},
        "player_handoff": {
            "active_dilemma": "Front Two is won 5-0: Coral Gables Hospitality Ventures' Nevada suitability clearance is permanently revoked and `trg_s2_strip_server_freeze` is retired! Now Miriam Cho patches you live onto Front Three—Judge Margaret Holloway's Delaware Federal Rule 65 hearing in Wilmington.",
            "prompt": "Step onto the live Wilmington Federal Court teleconference at 1:35 PM EST (11:35 AM MST) as Bradford Keene scrambles to withdraw his Saturday filing before Judge Holloway rules on Camila, Dennis, Maya, and Cayman shell Aurelia.",
        },
    }
    beats.append((p120, b120))

    # =========================================================================
    # BEAT 121: Front Three of Three - Wilmington Rule 65 (EXPIRES trg_s2_ai_voice_clone_funnel & trg_s2_hospitality_chokehold)
    # (Mon Jan 25, 2027, 1:35 PM EST / 11:35 AM MST / 10:35 AM PST / 18:35 UTC)
    # =========================================================================
    p121 = (
        "Thirty minutes later at 11:35 AM MST (1:35 PM EST), with Dennis and Maya patched silently onto the public courtroom audio bridge from San Jose and Ray leaning near the cedar counter, I listen cleanly as United States District Judge Margaret Holloway convenes Bradford Keene's emergency Rule 65 asset-freeze motion inside Wilmington Federal Courtroom Six. "
        "The second Keene tries to mumble a quiet voluntary dismissal without prejudice after Nevada's five-to-zero revocation hit the wire twenty minutes ago, Miriam Cho objects firmly and asks the bench to swear in my brief factual authentication of Saturday's recorded Boulder Highway phone call. "
        "When Judge Holloway grants two minutes on the courtroom speaker, I keep my tone utterly plain and precise: "
        "\"Confirmed under penalty of perjury, Your Honor. "
        "At one-fifteen p.m. Pacific on Saturday, January twenty-third, Mr. Keene dialed Ms. Cho's recorded line and offered to cut my landlord's Arizona padlock and drop Maricopa eviction proceedings in exchange for stipulating out Exhibit Four-C's three-fourteen a.m. Wilmington escrow metadata and withdrawing Rule Eleven sanctions. "
        "My own studio cash is down to twelve hundred forty dollars because we posted fourteen thousand in bond fees two minutes before Saturday noon to keep Ms. Duarte, Mr. Chen, and Ms. Maya's San Jose business from being frozen on a fabricated spoliation motion. "
        "We ask strictly for dismissal with prejudice, return of our bond, and documented legal costs, nothing extra.\""
    )
    s121 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO / U.S. DISTRICT COURT WILMINGTON - DAY",
        "",
        "Static clears on Miriam's federal court bridge. JUDGE MARGARET HOLLOWAY, 61, presides coolly over BRADFORD KEENE and MIRIAM CHO in Delaware while Roman speaks into the speakerphone.",
        "",
        "ROMAN",
        "Confirmed under penalty of perjury, Your Honor. At one-fifteen p.m. Pacific on Saturday, January twenty-third, Mr. Keene dialed Ms. Cho's recorded line and offered to cut my landlord's Arizona padlock and drop Maricopa eviction proceedings in exchange for stipulating out Exhibit Four-C's three-fourteen a.m. Wilmington escrow metadata and withdrawing Rule Eleven sanctions. My own studio cash is down to twelve hundred forty dollars because we posted fourteen thousand in bond fees two minutes before Saturday noon to keep Ms. Duarte, Mr. Chen, and Ms. Maya's San Jose business from being frozen on a fabricated spoliation motion. We ask strictly for dismissal with prejudice, return of our bond, and documented legal costs, nothing extra.",
        "",
        "BRADFORD KEENE (V.O.)",
        "Your Honor, Coral Gables Hospitality Ventures just entered Nevada receivership twenty minutes ago, and my client instructed me to withdraw our Rule Sixty-Five motion voluntarily to conserve judicial resources. There is zero reason to burden this docket with collateral fee disputes or out-of-state audio recordings.",
        "",
        "JUDGE MARGARET HOLLOWAY (V.O.)",
        "Sit down, Mr. Keene. You do not file an emergency Saturday asset freeze accusing a federal witness of a two-fourteen a.m. server wipe while your own client executed that wipe from a Miami executive VPN key, attempt an off-docket quid pro quo to bury a forged three-fourteen a.m. Wilmington escrow signature, and then whisper 'voluntary dismissal' once Nevada revokes your client five to zero.",
        "",
        "Paper rustles sharply beside the Delaware bench microphone.",
        "",
        "JUDGE MARGARET HOLLOWAY (V.O.)",
        "Biscayne Signal Labs and Coral Gables's CFAA complaint and Rule Sixty-Five motion against Camila Duarte, Dennis Chen, and San Jose Acoustics LLC are dismissed with prejudice. Parallel federal and New York Attorney General emergency injunctions shutting down Velvet Live, Ghost Roster Two-Point-One, and Cayman shell Aurelia are entered on consent of the receiver effective immediately. The Clerk shall refund the fourteen-thousand-dollar defense bond within fifteen to thirty business days, I award strictly verified Rule Eleven attorney fees covering actual documented defense expenses with zero windfall damages, and I am referring Bradford Keene's Wilmington escrow-key execution and Saturday conduct directly to the Delaware Office of Disciplinary Counsel and the Arizona State Bar. Court is adjourned. "
        + sc("W", "person_or_agent", "npc_bradford_keene", 100, {"emotional": "desperate_self_protective_venom -> ruined_stunned_silence", "social_relational": "dismissed_with_prejudice_hit_with_rule_11_fees_and_referred_to_delaware_and_arizona_bars"}, "Judge Holloway dismisses Keene CFAA suit with prejudice and refers him to Delaware and Arizona Bar disciplinary boards")
        + " " + sc("W", "object", "obj_delaware_federal_complaint", 100, {"functional_or_digital_state": "dismissed_with_prejudice_14k_bond_refund_ordered_in_15_to_30_days_aurelia_and_ghost_roster_permanently_enjoined"}, "Delaware Federal Court dismisses CFAA action with prejudice and permanently enjoins Velvet Live, Ghost Roster v2.1, and Cayman shell Aurelia")
        + " " + sc("N", "rule_or_effect", "trg_s2_ai_voice_clone_funnel", 100, {"activation_status": "active -> expired", "intensity_level": "velvet_live_ghost_roster_and_cayman_aurelia_permanently_enjoined_and_shuttered"}, "Synthetic Velvet Clone Funnel explicitly destroyed and retired by coordinated federal/NY AG injunction", trigger_id="trg_s2_ai_voice_clone_funnel", targets=["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"])
        + " " + sc("N", "rule_or_effect", "trg_s2_hospitality_chokehold", 100, {"activation_status": "active -> expired", "intensity_level": "scottsdale_eviction_denied_and_delaware_cfaa_dismissed_with_prejudice_permanent_costs_retained"}, "Coral Gables Chokehold explicitly resolved and retired across Arizona and Delaware", trigger_id="trg_s2_hospitality_chokehold", targets=["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"]),
        "",
        "MIRIAM CHO (V.O.)",
        "Three jurisdictions, three gavels before two o'clock Eastern, Roman, and Bradford Keene's bar card is officially on life support. Wait for your clerk refund check in three weeks, pay Boston back cleanly, and go watch that Maricopa deputy cut Ray's brass padlock off right now.",
    ])
    b121 = {
        "turn_metadata": {
            "beat_id": 121,
            "scene_title": "Front Three: Wilmington Rule 65",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-01-25T18:35:00Z",
            "in_world_day_label": "Monday, Jan 25, 2027 - 11:35 AM MST / 1:35 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "30 minutes",
            "calendar_check": "Advances monotonically +30m from Beat 120 (18:05Z -> 18:35Z = 1:35 PM EST / 11:35 AM MST); completes the Monday morning three-jurisdiction sweep.",
            "why_cut_here": "Cuts cleanly on complete three-front legal victory with realistic 15-30 day clerk bond lag, zero windfalls, and explicit retirement of both `trg_s2_ai_voice_clone_funnel` and `trg_s2_hospitality_chokehold`.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Keene wants a quiet voluntary dismissal without prejudice to save his law license; Roman and Miriam want dismissal with prejudice, bond return, Aurelia's death, and Bar accountability.",
                    "what_if_they_fail": "Keene walks away clean and refiles harassment claims while Aurelia migrates offshore again.",
                    "why_now": "Monday 1:35 PM EST Rule 65 hearing immediately follows Nevada's 5-0 revocation.",
                },
                "value_charge_flip": "keene_career: untouchable -> referred_to_two_bars; synthetic_clone_empire: active -> permanently_enjoined",
                "active_opposition_and_clock": "Keene attempting last-second voluntary withdrawal; realistic 15-30 business day federal clerk refund lag.",
                "someone_behaves_badly": "Bradford Keene shamelessly tries to whisper 'voluntary dismissal to conserve judicial resources' after filing a fabricated Saturday spoliation motion.",
            },
            "core_problem": "IS: Three fronts fell cleanly without a single dirty shortcut, yet Roman still waits three weeks for a clerk refund check while living on $1,240. SHOULD: Victory costs real endurance.",
            "pressure_and_dilemma": "Even refusing windfalls, Roman insists strictly on documented costs and clean dismissal with prejudice.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "expired_explicitly",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis"],
                    "interaction_or_collision": "Explicitly expired as federal/NY AG injunctions permanently shutter Velvet Live, Ghost Roster v2.1, and Cayman shell Aurelia.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Only remaining active Season 2 trigger as all external legal wars conclude cleanly.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "expired_explicitly",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Explicitly expired across Maricopa County and Delaware Federal Court, retaining real permanent financial costs.",
                },
            ],
            "who_knows_what": {
                "npc_bradford_keene": {
                    "knows": ["CFAA suit and Rule 65 motion dismissed with prejudice", "Judge Holloway awarded verified Rule 11 defense fees", "His Wilmington escrow-key forgery and Saturday conduct were referred to Delaware and Arizona Bar disciplinary boards"],
                    "falsely_believes": ["He might still resign from his Wilmington partnership quietly before public suspension"],
                    "hides": ["Total career ruin remembering Roman's Beat 51 Scottsdale warning"],
                    "must_not_know": ["About Roman's $1,240 checking balance or Maya's lost Q1 client"],
                    "nested_tom": ["Keene realizes Roman beat him twice in three months strictly on paper he signed himself."],
                },
                "npc_miriam_cho": {
                    "knows": ["All three fronts closed cleanly", "$14,000 bond returns in 15-30 business days", "Documented Rule 11 fee award covers actual legal bills without windfall"],
                    "falsely_believes": ["Roman will celebrate quietly with Ray before catching up with Hannah"],
                    "hides": ["Fierce satisfaction watching Bradford Keene's face drop under Judge Holloway's bench order"],
                    "must_not_know": ["About Hannah switching her JFK flight through Phoenix tonight"],
                    "nested_tom": ["Miriam believes Dennis and Maya will finally sleep tonight after three weeks under federal threat."],
                },
            },
            "cause_and_effect": "Beat 120 Nevada 5-0 revocation -> Because Miriam pairs Nevada's revocation with Roman's sworn Boulder Highway testimony and Exhibit 4-C's metadata, Judge Holloway dismisses Keene with prejudice, permanently enjoins Velvet Live and Aurelia, orders the $14k bond refunded in 15-30 business days, and refers Keene to two state Bars -> Expires `trg_s2_ai_voice_clone_funnel` and `trg_s2_hospitality_chokehold` permanently.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_bradford_keene",
                    "obvious_cliche_reaction": "Shout at the federal judge and get held in contempt.",
                    "original_chosen_reaction": "Try a silk-smooth procedural dodge ('voluntary dismissal to conserve judicial resources') right up until Judge Holloway cuts his legs out with two Bar referrals.",
                    "new_light_reframe": "True federal courtroom voice: ruthless lawyers never yell at federal judges, they try procedural camouflage and get dissected clinically.",
                    "voice_fingerprint_check": "Cool appellate dodge ('conserve judicial resources', 'collateral fee disputes').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing 'Velvet Live, Ghost Roster Two-Point-One, and Cayman shell Aurelia permanently enjoined' finally buries the synthetic ghost of his old Strip voice for good.",
                    "whole_life_pressure": "Twenty-five minutes until the Maricopa deputy supervises cutting Ray's brass padlock; still $1,240 cash until clerk refunds clear.",
                    "sensory_perceptions": {
                        "sight": "Bright Scottsdale noon light pouring across the twelve empty folding chairs.",
                        "hearing": "Miriam's crisp laugh through the phone beside Ray's quiet exhale.",
                        "touch_and_kinesthetics": "Ringless fingers resting flat against the scarred cedar counter.",
                        "smell": "Fresh-ground coffee beans waiting behind the locked back door.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 65 hearing Evan Prieto blast the synthetic 2:14 AM voice clip across these exact twelve chairs three weeks ago."],
                    "emotions": {
                        "surface_emotion": "quiet_irreversible_closure",
                        "hidden_underlying_emotion": "deep_exhausted_relief_that_nobody_in_his_orbit_got_crushed",
                    },
                    "needs": ["Watch Ray's back storage padlock come off cleanly and check in on Dennis, Maya, and Camila"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Three weeks of federal CFAA dread lifting off his shoulders in one crisp judicial sentence.",
                    "whole_life_pressure": "Maya's Q1 client cancellation still sits on their kitchen spreadsheet even as the $6,000 bond check enters the clerk queue.",
                    "sensory_perceptions": {
                        "sight": "Maya leaning back against their San Jose redwood table exhaling slowly.",
                        "hearing": "Judge Holloway saying 'dismissed with prejudice' over speakerphone.",
                        "touch_and_kinesthetics": "Maya's warm hand squeezing his wrist briefly.",
                        "smell": "San Jose lunch toast and soldering flux.",
                        "taste": "Green tea.",
                    },
                    "triggered_memories": ["Beat 1 standing on a Vegas lounge staircase holding an untouched club soda wondering what he paid four grand for."],
                    "emotions": {
                        "surface_emotion": "grounded_exhilarated_relief",
                        "hidden_underlying_emotion": "deep_pride_standing_as_roman_equal_all_the_way_through_federal_court",
                    },
                    "needs": ["Call Roman right after Ray's padlock comes off to share the honest Q1 math"],
                    "intentions": "Pour two cups of tea for Maya and dial Scottsdale at one o'clock.",
                    "internal_monologue": "Dismissed with prejudice. Six grand coming back in three weeks, Maya's LLC clear, and we never handed Rafael Solis an inch.",
                    "offscreen_activity": "Logs Judge Holloway's dismissal docket number for Maya's acoustics LLC bank and prepares to call Roman once Ray's storage padlock is cut.",
                },
            ],
        },
        "screenplay_beat": {"script": s121},
        "player_handoff": {
            "active_dilemma": "All three Monday fronts fell cleanly before 2:00 PM EST: Maricopa enjoined eviction, Nevada revoked Coral Gables 5-0, and Delaware dismissed Keene with prejudice, enjoined Aurelia permanently, and referred Keene to two Bars. Now the county deputy arrives at Ray's back door with bolt cutters as Dennis and Maya dial in from San Jose.",
            "prompt": "Stand beside Ray Mendoza at 1:10 PM MST as Sonoran Palm's brass padlock snaps open on the roastery back door and take Dennis and Maya's honest post-verdict call from San Jose.",
        },
    }
    beats.append((p121, b121))

    # =========================================================================
    # BEAT 122: Tactile Aftermath & Honest Scars - The Padlock Comes Off
    # (Mon Jan 25, 2027, 1:10 PM MST / 12:10 PM PST / 3:10 PM EST / 20:10 UTC)
    # =========================================================================
    p122 = (
        "One hour and thirty-five minutes later at 1:10 PM MST (12:10 PM PST), a quiet Maricopa deputy signs his clip-board while Sonoran Palm's red-faced property manager snaps heavy blue bolt cutters clean through the brass padlock on Ray's back storage room and retreats to the alley without a word. "
        "Ray swings the steel door wide to winter sun and checks his burlap stacks of Guatemalan green beans while Dennis and Maya dial in live on speakerphone from their San Jose kitchen. "
        "I pick the severed brass shackle up off the concrete, drop it straight into the trash bin beside the espresso bar, and speak bluntly to both rooms without romanticizing the bruise: "
        "\"The padlock is in the trash, Dennis, Maya, and Ray's back door is open again. "
        "Before anyone pops fake champagne, give me the unvarnished San Jose balance sheet: your six grand clears Wilmington's clerk office in three weeks, your acoustics LLC is spotless, and you still ate a fifteen-thousand-dollar Q-one client cancellation because of this mess. "
        "And Ray, stop waving me off; once Stripe unfreezes my February tuition deposits, let me split half of that forty-two-hundred-dollar weekend roasting loss with you so you are not carrying my Miami ghost alone.\""
    )
    s122 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - EARLY AFTERNOON",
        "",
        "Desert sunlight spills through the unlocked back storage doorway. RAY MENDOZA inspects burlap coffee sacks while Roman drops the cut brass padlock into a metal bin beside speakerphone voices from DENNIS (V.O.) and MAYA (V.O.).",
        "",
        "ROMAN",
        "The padlock is in the trash, Dennis, Maya, and Ray's back door is open again. Before anyone pops fake champagne, give me the unvarnished San Jose balance sheet: your six grand clears Wilmington's clerk office in three weeks, your acoustics LLC is spotless, and you still ate a fifteen-thousand-dollar Q-one client cancellation because of this mess. And Ray, stop waving me off; once Stripe unfreezes my February tuition deposits, let me split half of that forty-two-hundred-dollar weekend roasting loss with you so you are not carrying my Miami ghost alone.",
        "",
        "RAY MENDOZA",
        "Keep your twelve hundred forty dollars in your own pocket, kid, and do not insult me in my own shop. I knew exactly who Rafael Solis was last week when I turned down his five-year sweetheart lease, and I signed my name next to yours anyway. Eighty pounds of these bagged beans are damp near the alley vent, two Tempe bakeries already reordered for Thursday, and we eat the forty-two hundred cleanly and move on. Just pay your regular Tuesday studio rent on the first and keep twelve real chairs in here. "
        + sc("W", "person_or_agent", "npc_ray_mendoza", 25, {"location": "scottsdale_roastery_studio", "emotional": "gruff_relieved_dignity -> quiet_everyday_steadiness"}, "Ray Mendoza reopens his back storage room, accepts the permanent $4,200 weekend loss, and refuses charity from Roman"),
        "",
        "MAYA (V.O.)",
        "Same answer from San Jose, Roman. Yes, my Palo Alto client stayed gone for Q-one, and yes, that fifteen-grand hole stings our spring budget until April. Funny side effect of Pacific Monthly's transparency note and your federal dismissal, though: two audio engineers in Sunnyvale who read how we caught Coral Gables's four a.m. certificate swap emailed my lab twenty minutes ago asking to book April acoustic-forensics consultations. Turns out standing straight costs you nervous clients and brings you smarter ones. "
        + sc("M", "person_or_agent", "npc_maya", 25, {"emotional": "razor_fighting_clarity -> dry_earned_pride", "knowledge_gained": "two_sunnyvale_engineers_booked_april_acoustics_consultations_after_pm_27_014"}, "Maya owns her permanent Q1 $15k loss while noting two organic April Sunnyvale leads"),
        "",
        "DENNIS (V.O.)",
        "And I'm putting my original Beat One notepad away for good tonight, Roman. Think about where we started three months ago on a Vegas staircase with me shaking over a four-thousand-dollar script, and today we just shut down a three-hundred-million-dollar voice-clone syndicate without running a single cheap trick. Take care of yourself down there, pay Boston back when Wilmington mails our checks, and tell Hannah we owe her dinner in Brooklyn or Phoenix whenever your crazy calendar lands. "
        + sc("M", "person_or_agent", "npc_dennis", 50, {"emotional": "sharp_tactical_readiness -> grounded_permanent_graduation", "social_relational": "stands_as_roman_full_peer_closing_season_1_and_2_arc"}, "Dennis marks the full arc from Beat 1 intimidated student to Roman trusted equal"),
        "",
        "MARCUS",
        "Hey, Roman, Marcus Levin's office just pinged your phone with Camila Duarte on a brief closing line before she boards her evening flight back to Boston.",
    ])
    b122 = {
        "turn_metadata": {
            "beat_id": 122,
            "scene_title": "The Padlock Comes Off",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-01-25T20:10:00Z",
            "in_world_day_label": "Monday, Jan 25, 2027 - 1:10 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances monotonically +1h35m from Beat 121 (18:35Z -> 20:10Z = Mon 1:10 PM MST); right after court-ordered noon padlock removal.",
            "why_cut_here": "Cuts cleanly on genuine permanent scars ($4,200 Ray loss, $15,000 Maya Q1 loss, $1,240 Roman checking) paired with authentic human dignity before Camila's closing farewell.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to absorb half of Ray's weekend loss out of guilt; Ray and Maya refuse charity and insist on adult parity.",
                    "what_if_they_fail": "Roman slips back into fixer-martyr guilt instead of letting equals own their chosen stands.",
                    "why_now": "The brass padlock just snapped off Ray's back door under court order.",
                },
                "value_charge_flip": "martyr_guilt: lingering -> released_into_peer_parity",
                "active_opposition_and_clock": "Permanent Q1 financial bruises across all three households ($4,200 Ray, $15k Maya, $1,240 Roman cash).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Nobody gets a magic windfall check to erase what standing straight cost them. SHOULD: Honest adults own their bruises without whining or demanding rescue.",
            "pressure_and_dilemma": "Accepting that Ray and Maya chose this fight freely as equals rather than victims Roman must reimburse.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Dennis notes their bi-coastal rhythm cleanly while Hannah finishes her Las Vegas follow-up for Claire.",
                },
            ],
            "who_knows_what": {
                "npc_dennis": {
                    "knows": ["Ray's padlock is off", "Maya lost $15k Q1 permanently but gained two organic Sunnyvale leads for April", "Their $6,000 bond check returns in 3 weeks"],
                    "falsely_believes": ["Season 2 ends their brush with Silicon Valley behavioral tech permanently"],
                    "hides": ["Quiet pride looking back at Beat 1's terrified engineer on the Vegas stairs"],
                    "must_not_know": ["Yet that a former San Jose peer from his engineering circle is about to surface in Claire's Alder Social Systems probe"],
                    "nested_tom": ["Dennis believes Roman finally stopped trying to carry everyone else's invoice alone."],
                },
                "npc_ray_mendoza": {
                    "knows": ["Back storage door is unlocked and two Tempe accounts reordered for Thursday", "80 pounds of beans got damp near the vent, sealing the $4,200 loss"],
                    "falsely_believes": ["Scottsdale real estate sharks are finally done circling his block"],
                    "hides": ["Quiet warmth hearing Roman respect his refusal without pushing"],
                    "must_not_know": ["That Meridian Brotherhood Collective is already leasing a flagship five miles down Scottsdale Road"],
                    "nested_tom": ["Ray believes Roman needs a quiet night off the clock with Hannah tonight."],
                },
            },
            "cause_and_effect": "Beat 121 Delaware dismissal -> Because Judge Okafor's noon order cuts Ray's padlock and Wilmington clears Dennis and Maya, all three households take honest stock of their permanent Q1 scars and refuse pity -> Sets up Roman's closing federal debrief with Marcus Levin and Camila Duarte.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Accept Roman's offer tearfully or discover the beans were magically unharmed.",
                    "original_chosen_reaction": "Confirm 80 pounds got damp near the alley vent, tell Roman to keep his $1,240, and ask only for regular Tuesday rent on the first.",
                    "new_light_reframe": "Elevates Ray from plot landlord to dignified peer.",
                    "voice_fingerprint_check": "Grounded small-business voice ('Eighty pounds of these bagged beans are damp near the alley vent', 'regular Tuesday studio rent on the first').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Dropping the severed brass padlock into the trash bin feels quieter and heavier than any courtroom gavel.",
                    "whole_life_pressure": "Levin and Camila Duarte calling from Las Vegas; Hannah's evening Phoenix arrival pending Claire's sign-off.",
                    "sensory_perceptions": {
                        "sight": "Bright winter sunlight hitting stacked burlap sacks through the open steel back door.",
                        "hearing": "The metallic clank of the cut padlock hitting the bin and Maya's dry laugh on speaker.",
                        "touch_and_kinesthetics": "Cool dust on his palms wiping clean against his jeans.",
                        "smell": "Dry Guatemalan green beans and desert cedar.",
                        "taste": "Plain espresso.",
                    },
                    "triggered_memories": ["Beat 1 hearing Dennis complain on the Vegas terrace about paying $4,000 to feel like he was selling timeshares."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_parity",
                        "hidden_underlying_emotion": "warm_earned_respect_for_everyone_who_stood_their_ground",
                    },
                    "needs": ["Take Marcus Levin and Camila Duarte's closing call before her Boston flight"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_camila_duarte",
                    "entity_type": "human",
                    "unconscious_effects": "Calm, unsentimental readiness to leave Nevada and Miami behind forever.",
                    "whole_life_pressure": "6:30 PM flight to Boston Logan; South Shore Rehabilitation February 1 payment schedule signed in her bag.",
                    "sensory_perceptions": {
                        "sight": "Her signed 24-month federal compliance copy folded crisp beside her boarding pass.",
                        "hearing": "Marcus Levin confirming federal agents just intercepted Solis at the Reid private FBO.",
                        "touch_and_kinesthetics": "Worn leather tote resting steady across her lap.",
                        "smell": "Federal field office coffee.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 75 Foley Square coffee counter when Roman spoke to her like an engineer instead of a villain."],
                    "emotions": {
                        "surface_emotion": "calm_unsentimental_closure",
                        "hidden_underlying_emotion": "quiet_gratitude_that_her_mother_keeps_her_quincy_bed_cleanly",
                    },
                    "needs": ["Say one straight unvarnished goodbye to Roman before flying home to Boston"],
                    "intentions": "Dial Scottsdale alongside Marcus Levin and Miriam Cho.",
                    "internal_monologue": "No bonus, two-year compliance bar, and my mother stays in Quincy on clean wages. Good trade. Time to say goodbye to Halek straight.",
                    "offscreen_activity": "Completes final federal witness sign-out beside Marcus Levin ahead of her evening flight to Boston.",
                },
            ],
        },
        "screenplay_beat": {"script": s122},
        "player_handoff": {
            "active_dilemma": "Ray's padlock is off and Dennis, Maya, and Ray have each owned their permanent Q1 scars as equals; now Marcus Levin and Camila Duarte dial in for the closing federal update on Rafael Solis and Camila's departure back to Boston.",
            "prompt": "Step into the afternoon alley at 3:45 PM MST to take Marcus Levin, Miriam Cho, and Camila Duarte's closing call confirming Rafael Solis's endgame and Camila's honest terms heading home to Quincy.",
        },
    }
    beats.append((p122, b122))

    # =========================================================================
    # BEAT 123: Institutional & Human Accountability - The Cost of Going Straight
    # (Mon Jan 25, 2027, 3:45 PM MST / 2:45 PM PST / 5:45 PM EST / 22:45 UTC)
    # =========================================================================
    p123 = (
        "Two hours and thirty-five minutes later at 3:45 PM MST (2:45 PM PST / 5:45 PM EST), I step out into the cooling late-afternoon brick alley behind Ray's roastery as NY AG Chief Marcus Levin, Miriam Cho, and Camila Duarte connect one final time before Camila boards her flight back to Boston Logan. "
        "I skip victory speeches and ask both Chief Levin and Camila for the exact unvarnished bottom line on Solis, Cayman shell Aurelia, and Quincy: "
        "\"Give me the final ledger cleanly, Marcus, because I want zero loose Miami threads floating back into Phoenix next month: where is Rafael Solis right now, and are Cayman shell Aurelia's payout accounts actually dead? "
        "And Camila, before you board that plane to Boston, tell me straight that your Quincy checking account is unfrozen, South Shore Rehabilitation's February first invoice is covered without a cent of dirty money, and tell me honestly whether you still regret walking through those federal doors at six-thirty Saturday morning.\""
    )
    s123 = "\n".join([
        "EXT. SCOTTSDALE ROASTERY ALLEY - LATE AFTERNOON",
        "",
        "Long winter shadows cross warm brick. Roman stands quiet beside the open storage door as MARCUS LEVIN (V.O.), MIRIAM CHO (V.O.), and CAMILA DUARTE (V.O.) speak clear over speakerphone.",
        "",
        "ROMAN",
        "Give me the final ledger cleanly, Marcus, because I want zero loose Miami threads floating back into Phoenix next month: where is Rafael Solis right now, and are Cayman shell Aurelia's payout accounts actually dead? And Camila, before you board that plane to Boston, tell me straight that your Quincy checking account is unfrozen, South Shore Rehabilitation's February first invoice is covered without a cent of dirty money, and tell me honestly whether you still regret walking through those federal doors at six-thirty Saturday morning.",
        "",
        "MARCUS LEVIN (V.O.)",
        "Done and sealed, Mr. Halek. Federal agents met Rafael Solis on the private tarmac at Reid International ninety minutes ago before his Miami jet could file wheels-up, served a grand-jury target letter for obstruction and wire fraud, and froze his domestic transfer accounts pending indictment. Simultaneously, Cayman financial authorities honored our mutual-legal-assistance treaty freeze on Aurelia Holdings, and Victor Delgado's lawyer called my office twenty minutes ago begging for a cooperation proffer from a Motel Six off Tropicana. Your synthetic ghost is legally dead in every time zone. "
        + sc("W", "person_or_agent", "npc_rafael_solis", 100, {"location": "las_vegas_private_fbo_federal_service", "knowledge_gained": "served_federal_grand_jury_target_letter_and_cayman_aurelia_frozen_under_mlat"}, "Federal agents serve Solis a grand-jury target letter on the Reid FBO tarmac while Cayman freezes Aurelia under MLAT")
        + " " + sc("W", "person_or_agent", "npc_delgado", 50, {"social_relational": "counsel_seeks_belated_cooperation_proffer_from_off_strip_motel"}, "Victor Delgado lawyer contacts Levin seeking belated cooperation"),
        "",
        "MIRIAM CHO (V.O.)",
        "My Wilmington closing order is filed, Roman, and my retainer ledger with you is closed at zero balance due once Judge Holloway's verified Rule Eleven fee check clears next month. Pay Boston back when your bond refund arrives, rebuild your Stripe balance quietly, and try not to pick another fight with a hospitality billionaire until at least July.",
        "",
        "A faint boarding-gate announcement chimes behind Camila Duarte's steady, unsentimental voice.",
        "",
        "CAMILA DUARTE (V.O.)",
        "My two thousand nine hundred dollars in Quincy stayed untouched, Halek, my Boston speech-pathology fellowship signed a modest advance beside South Shore Rehabilitation's monthly payment plan, and my mother keeps her exact room February first. Do I love losing twenty-four thousand in frozen Brickell bonus money and serving a twenty-four-month federal compliance bar from commercial voice work? Hell no. Still, I am walking onto a Boston plane under my own name instead of running Miami's dirty servers in the dark, and thank you for never once trying to talk to me like a charity case or a mark. Good luck with your twelve chairs, Roman. "
        + sc("M", "person_or_agent", "npc_camila_duarte", 50, {"location": "las_vegas_airport_boston_gate", "emotional": "calm_unsentimental_closure -> grounded_dignified_release", "social_relational": "departs_for_boston_clinical_fellowship_under_24_month_compliance_decree"}, "Camila Duarte departs for Boston under her 24-month compliance decree with her mother rehab covered honestly"),
        "",
        "The line clicks off cleanly as Roman's screen lights with a single short text from Hannah: 'PM-27-014 follow-up just cleared Claire's desk. Landing Sky Harbor Terminal 4 at 5:25 PM.'",
    ])
    b123 = {
        "turn_metadata": {
            "beat_id": 123,
            "scene_title": "The Cost of Going Straight",
            "location_id": "scottsdale_roastery_alley",
            "in_world_timestamp": "2027-01-25T22:45:00Z",
            "in_world_day_label": "Monday, Jan 25, 2027 - 3:45 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances monotonically +2h35m from Beat 122 (20:10Z -> 22:45Z = Mon 3:45 PM MST); ninety minutes before Hannah lands at Sky Harbor at 5:25 PM MST.",
            "why_cut_here": "Cuts cleanly as Solis's criminal endgame, Aurelia's freeze, Delgado's collapse, and Camila's honest Boston departure settle permanently, handing off to Hannah's Sky Harbor arrival.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants verifiable closure on Solis, Aurelia, and Camila's Quincy bill without soft illusions.",
                    "what_if_they_fail": "Unfrozen Cayman accounts or unaddressed witness costs would make Season 2's victory hollow.",
                    "why_now": "Camila is boarding her evening Boston flight and Hannah lands at Sky Harbor in ninety minutes.",
                },
                "value_charge_flip": "season_2_antagonists: active_threats -> federal_custody_and_frozen_accounts",
                "active_opposition_and_clock": "Permanent 24-month federal compliance bar for Camila + 30-day Stripe/bond lag for Roman.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Going straight costs Camila $24k and two years out of commercial synthesis, yet gives her back her own name and her mother's room cleanly. SHOULD: Real redemption carries a receipt.",
            "pressure_and_dilemma": "Closing the legal war without sentimentality before facing the personal distance question with Hannah tonight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah's text confirms Claire just cleared her Monday Las Vegas follow-up, paving the way to officially retire `trg_s2_brooklyn_firewall_fracture` at Sky Harbor.",
                },
            ],
            "who_knows_what": {
                "npc_marcus_levin": {
                    "knows": ["Solis was served a federal grand-jury target letter at Reid FBO", "Cayman authorities froze Aurelia under MLAT", "Delgado's lawyer is begging for a belated proffer"],
                    "falsely_believes": ["Roman will probably expand into public consulting after this case"],
                    "hides": ["Genuine respect for how cleanly Roman played every regulatory wall"],
                    "must_not_know": ["About Roman's $1,240 balance or Hannah's 5:25 PM flight to Phoenix"],
                    "nested_tom": ["Levin believes Miriam Cho is one of the sharpest solo litigators he has worked alongside in ten years."],
                },
                "npc_camila_duarte": {
                    "knows": ["Her Quincy checking stayed untouched", "Her Boston speech-pathology fellowship and South Shore payment plan secure her mother's Feb 1 bed", "She serves 24 months federal compliance supervision without her $24k bonus"],
                    "falsely_believes": ["She is completely done with media headlines once she lands in Boston"],
                    "hides": ["Quiet enduring gratitude that Roman never talked down to her"],
                    "must_not_know": ["About Hannah landing in Phoenix in ninety minutes"],
                    "nested_tom": ["Camila believes Roman meant every single word about twelve honest chairs."],
                },
            },
            "cause_and_effect": "Beat 122 padlock removal -> Because federal agents intercept Solis at Reid FBO, Cayman freezes Aurelia under MLAT, and Camila boards for Boston under real 24-month compliance terms, every Season 2 legal villain is settled cleanly -> Roman heads to Sky Harbor Terminal 4 to pick up Hannah as Claire publishes the final PM-27-014 follow-up.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camila_duarte",
                    "obvious_cliche_reaction": "Deliver a tearful speech promising lifelong friendship.",
                    "original_chosen_reaction": "Admit bluntly she hates losing $24,000 and serving 24 months compliance, yet say dryly it beats running dirty Miami servers in the dark and thank Roman for never treating her like a charity case.",
                    "new_light_reframe": "Gives Camila a fiercely grounded, unforgettable Season 2 exit.",
                    "voice_fingerprint_check": "Unsentimental Boston engineer voice ('Hell no', 'running Miami's dirty servers in the dark', 'never once trying to talk to me like a charity case or a mark').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing Hannah's plain flight text right after the last legal line clicks off turns three weeks of courtroom posture into simple, sharp anticipation.",
                    "whole_life_pressure": "Ninety minutes to clean up, drive his dusty sedan to Sky Harbor Terminal 4, and face both Claire's final docket closure and Hannah's honest calendar math.",
                    "sensory_perceptions": {
                        "sight": "Late desert gold slanting across brick and Hannah's arrival time glowing on his screen.",
                        "hearing": "The quiet click of Camila's gate line disconnecting.",
                        "touch_and_kinesthetics": "Warm phone tucked easily into his jacket pocket.",
                        "smell": "Cool desert dusk and fresh roasted Guatemalan beans inside the open doorway.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 57 watching Hannah walk through Sky Harbor Terminal 4 doors two months ago toward her Manhattan desk."],
                    "emotions": {
                        "surface_emotion": "steady_unburdened_focus",
                        "hidden_underlying_emotion": "warm_unguarded_eagerness_to_meet_hannah_without_a_velvet_rope",
                    },
                    "needs": ["Meet Hannah at Sky Harbor Terminal 4 curb at 5:30 PM MST"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Deep exhaling relief filing her final Las Vegas revocation follow-up and stepping onto the short hop south to Phoenix.",
                    "whole_life_pressure": "Tuesday 4:00 PM return flight to JFK already booked; Claire Bennett already hinting at a new Q1 Silicon Valley investigative pitch waiting in Manhattan.",
                    "sensory_perceptions": {
                        "sight": "Red desert dusk lighting Camelback Mountain outside her descending window seat.",
                        "hearing": "Seatbelt chime echoing down the cabin.",
                        "touch_and_kinesthetics": "Worn leather overnight bag tucked steady beneath her boots.",
                        "smell": "Cabin air and wool coat.",
                        "taste": "Plain club soda.",
                    },
                    "triggered_memories": ["Beat 57 leaving Terminal 4 in November wondering whether they would survive two coasts."],
                    "emotions": {
                        "surface_emotion": "crisp_satisfied_calm",
                        "hidden_underlying_emotion": "warm_unguarded_desire_for_one_quiet_night_off_the_record",
                    },
                    "needs": ["Confirm Claire officially closed Docket PM-27-014 and retire the Witness-Privilege Split cleanly at the curb"],
                    "intentions": "Walk out to Terminal 4 arrivals curb and take Claire's closing publication call right beside Roman.",
                    "internal_monologue": "Five-to-zero revocation published, transparency note intact, and no velvet rope waiting at Terminal Four. Tonight we finally drop the briefcases.",
                    "offscreen_activity": "Touches down at Phoenix Sky Harbor Terminal 4 as Claire Bennett hits publish on the closing PM-27-014 Las Vegas revocation follow-up.",
                },
            ],
        },
        "screenplay_beat": {"script": s123},
        "player_handoff": {
            "active_dilemma": "Rafael Solis has been served a federal grand-jury target letter, Aurelia is frozen under MLAT, and Camila flew home to Boston under honest 24-month compliance terms. Now Hannah touches down at Sky Harbor Terminal 4 as Claire Bennett publishes the closing PM-27-014 follow-up.",
            "prompt": "Meet Hannah Cole outside Phoenix Sky Harbor Terminal 4 arrivals curb at 5:30 PM MST (mirroring Beat 57) as Claire Bennett officially closes Docket PM-27-014 and retires the Witness-Privilege Split.",
        },
    }
    beats.append((p123, b123))

    # =========================================================================
    # BEAT 124: Firewall Closure (EXPIRES trg_s2_brooklyn_firewall_fracture) - The Follow-Up Goes to Press
    # (Mon Jan 25, 2027, 5:30 PM MST / 7:30 PM EST / 2027-01-26T00:30:00Z - Sky Harbor Terminal 4 Curb)
    # =========================================================================
    p124 = (
        "One hour and forty-five minutes later at 5:30 PM MST (7:30 PM EST), dusk turns lavender above Phoenix Sky Harbor Terminal Four arrivals curb, echoing the exact concrete island where I watched Hannah fly east in November. "
        "She steps through the sliding glass doors in her dark wool coat with her worn leather overnight bag slung over one shoulder and Claire Bennett live on speakerphone from West Twenty-Third Street. "
        "I stop two paces back beside my dusty sedan without touching her bag until Claire signs off the final docket line, smiling once in the cool desert breeze: "
        "\"Welcome back to Terminal Four, Ms. Cole, and hello, Ms. Bennett. "
        "Before I touch one strap of that overnight bag or offer your lead investigative reporter a ride out of an Arizona airport, give us the formal institutional stamp on West Twenty-Third Street: confirm Hannah's Monday Las Vegas revocation follow-up just published clean under her solo byline, and confirm Docket PM-27-014 and our Witness-Privilege Split are officially closed on your ledger.\""
    )
    s124 = "\n".join([
        "EXT. SKY HARBOR TERMINAL 4 ARRIVALS CURB - DUSK",
        "",
        "Desert twilight settles over airport concrete. HANNAH stops beside Roman's dusty sedan holding her phone on speaker as CLAIRE BENNETT (V.O.) speaks crisp from Manhattan.",
        "",
        "ROMAN",
        "Welcome back to Terminal Four, Ms. Cole, and hello, Ms. Bennett. Before I touch one strap of that overnight bag or offer your lead investigative reporter a ride out of an Arizona airport, give us the formal institutional stamp on West Twenty-Third Street: confirm Hannah's Monday Las Vegas revocation follow-up just published clean under her solo byline, and confirm Docket PM-27-014 and our Witness-Privilege Split are officially closed on your ledger. "
        + sc("W", "person_or_agent", "pc_roman", 25, {"location": "sky_harbor_terminal_4_curb"}, "Roman meets Hannah at Sky Harbor Terminal 4 curb echoing Beat 57"),
        "",
        "CLAIRE BENNETT (V.O.)",
        "Published seven minutes ago at seven-twenty-three Eastern, Mr. Halek. Solo byline, zero corrections, zero recusal, and the front-page transparency note holding solid past three point two million cumulative reads across both installments. Docket PM-27-014 is formally closed on Pacific Monthly's ethics ledger effective right now, and your Witness-Privilege Split is retired. Well handled on your side of the glass wall, Roman, though I still hope never to sit across from your lawyer in Conference Room B again. "
        + sc("W", "object", "obj_published_feature_s2", 75, {"spatial_location": "pacific_monthly_front_page_archive", "functional_or_digital_state": "pm_27_014_and_las_vegas_5_0_revocation_followup_published_solo_byline_docket_formally_closed"}, "Claire Bennett confirms final publication of PM-27-014 Las Vegas follow-up and formal closure of docket")
        + " " + sc("N", "rule_or_effect", "trg_s2_brooklyn_firewall_fracture", 100, {"activation_status": "suppressed -> expired", "intensity_level": "docket_pm_27_014_formally_closed_witness_privilege_split_retired_cleanly"}, "Witness-Privilege Split explicitly retired upon final PM-27-014 publication", trigger_id="trg_s2_brooklyn_firewall_fracture", targets=["pc_roman", "npc_hannah", "npc_claire"]),
        "",
        "HANNAH",
        "Give Arthur Glick my thanks for keeping Wilmington off my notebooks, Claire, and tell Ruth Alvarez I appreciate how fair she ran that audit under fire. I am taking my Tuesday four o'clock direct back to JFK and I will be at my desk on West Twenty-Third Street Wednesday at nine sharp.",
        "",
        "CLAIRE BENNETT (V.O.)",
        "Good, because enjoy your quiet twenty-two hours in Arizona while you have them. An anonymous Silicon Valley telemetry packet hit our encrypted drop desk this afternoon regarding a major behavioral dating-app group in San Francisco, and I am sending you the preliminary Q-one pitch brief tomorrow morning before you board. Good night, Hannah. Good night, Mr. Halek. "
        + sc("M", "person_or_agent", "npc_claire", 25, {"knowledge_gained": "received_anonymous_silicon_valley_behavioral_dating_app_telemetry_tip_for_q1_probe"}, "Claire Bennett flags an incoming Silicon Valley behavioral dating-app tip for Hannah Q1 desk"),
        "",
        "Hannah powers her phone dark and hands Roman her overnight bag.",
        "",
        "HANNAH",
        "Docket closed, solo byline intact, and not a single velvet rope between here and your apartment door. Three weeks since Franklin Avenue sleet and we didn't drop one honest inch on either side of the wall. Put my bag in the trunk, Halek, and drive me somewhere with zero courthouses, zero casino carpets, and zero lawyers on speakerphone. "
        + sc("W", "person_or_agent", "npc_hannah", 50, {"location": "sky_harbor_terminal_4_curb", "emotional": "crisp_satisfied_calm -> warm_unburdened_anticipation", "social_relational": "reunites_with_roman_in_phoenix_with_pm_27_014_officially_retired"}, "Hannah arrives in Phoenix off-docket as PM-27-014 closes permanently"),
    ])
    b124 = {
        "turn_metadata": {
            "beat_id": 124,
            "scene_title": "The Follow-Up Goes to Press",
            "location_id": "sky_harbor_terminal_4_curb",
            "in_world_timestamp": "2027-01-26T00:30:00Z",
            "in_world_day_label": "Monday, Jan 25, 2027 - 5:30 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1h45m from Beat 123 (2027-01-25T22:45Z -> 2027-01-26T00:30Z = Mon 5:30 PM MST / 7:30 PM EST); directly mirrors Beat 57 Sky Harbor curb.",
            "why_cut_here": "Cuts cleanly as Claire closes Docket PM-27-014, retires `trg_s2_brooklyn_firewall_fracture`, and drops a grounded first breadcrumb of Q1's Silicon Valley dating-app probe.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want Claire's clean formal closure of Docket PM-27-014 so tonight carries zero institutional shadow.",
                    "what_if_they_fail": "Lingering editorial hold would keep the velvet rope standing inside Roman's own apartment.",
                    "why_now": "Hannah just landed from Las Vegas seven minutes after her final follow-up hit West 23rd Street's front page.",
                },
                "value_charge_flip": "witness_privilege_wall: suppressed -> permanently_retired",
                "active_opposition_and_clock": "22-hour window before Hannah's Tuesday 4:00 PM return flight to JFK + Claire's incoming Q1 Silicon Valley assignment.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 2's ethical crucible closes cleanly with both careers intact, yet Claire's next Q1 story is already knocking. SHOULD: Enjoy one genuine unperformed night without pretending Monday solved geography.",
            "pressure_and_dilemma": "Claiming twenty-two honest hours together knowing Tuesday 4:00 PM still carries her back to Brooklyn.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Bi-coastal parity holds intact as Claire retires Docket PM-27-014 and frees their Phoenix evening.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "expired_explicitly",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Explicitly expired upon final solo-byline publication of the Las Vegas 5-0 revocation follow-up.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["PM-27-014 and her Monday Las Vegas follow-up cleared 3.2M reads and closed cleanly", "Claire has an anonymous Silicon Valley behavioral dating-app telemetry tip waiting for her tomorrow morning"],
                    "falsely_believes": ["The San Francisco dating-app tip has no personal connection to anyone in Roman's circle"],
                    "hides": ["Deep physical and emotional relief finally stepping off the clock beside Roman"],
                    "must_not_know": ["That the anonymous San Jose telemetry source comes from Dennis's former engineering circle"],
                    "nested_tom": ["Hannah believes Roman's refusal to touch her bag until Claire officially closed the docket showed exactly why they survived this month."],
                },
                "npc_claire": {
                    "knows": ["Docket PM-27-014 closed at 3.2M cumulative reads with spotless transparency armor", "A San Francisco behavioral dating-app telemetry packet just hit her drop desk"],
                    "falsely_believes": ["Roman Halek will stay completely outside her Q1 Silicon Valley investigation"],
                    "hides": ["Genuine quiet pride in Hannah becoming West 23rd Street's strongest investigative voice"],
                    "must_not_know": ["That Roman's Scottsdale studio is about to collide with a male-loneliness wellness franchise tied to the same venture ecosystem"],
                    "nested_tom": ["Claire believes Hannah earned twenty-two quiet hours in Phoenix before Wednesday's desk."],
                },
            },
            "cause_and_effect": "Beat 123 federal closure -> Because Claire formally publishes Hannah's Las Vegas revocation follow-up and retires Docket PM-27-014 at Sky Harbor curb, `trg_s2_brooklyn_firewall_fracture` expires permanently -> Roman and Hannah head home for one completely unguarded night off every docket.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Give a sentimental toast praising Roman and Hannah's romance.",
                    "original_chosen_reaction": "Close the ethics ledger crisply, tell Roman dryly she hopes never to see his lawyer in Conference Room B again, and drop her next Q1 Silicon Valley assignment before hanging up.",
                    "new_light_reframe": "Pure Claire Bennett institutional sharpness while organically seeding Season 3.",
                    "voice_fingerprint_check": "Dry Manhattan managing-editor crispness ('zero corrections, zero recusal', 'hope never to sit across from your lawyer in Conference Room B again').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Lifting her worn overnight bag into his trunk under the exact Sky Harbor lamps where she left in November feels like earning back real gravity.",
                    "whole_life_pressure": "Twenty-two hours until her Tuesday 4:00 PM JFK flight; morning kitchen-table calendar honesty still ahead.",
                    "sensory_perceptions": {
                        "sight": "Lavender Phoenix twilight behind Terminal 4 glass and Hannah's warm unguarded smile.",
                        "hearing": "Claire Bennett closing Docket PM-27-014 cleanly over speaker.",
                        "touch_and_kinesthetics": "Soft worn leather handle settling easy into his hand.",
                        "smell": "Cool desert dusk and winter wool.",
                        "taste": "Dry evening air.",
                    },
                    "triggered_memories": ["Beat 57 watching her disappear into Terminal 4 two months ago."],
                    "emotions": {
                        "surface_emotion": "steady_warm_ease",
                        "hidden_underlying_emotion": "deep_unhurried_desire_to_hold_her_without_a_clock_ticking",
                    },
                    "needs": ["Bring Hannah home to his quiet Phoenix apartment with both phones left in the kitchen"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Turning her phone completely off for the first time since Tuesday morning dissolves three weeks of shoulder tension.",
                    "whole_life_pressure": "Tuesday 4:00 PM flight back to Brooklyn and Wednesday 9:00 AM Manhattan desk.",
                    "sensory_perceptions": {
                        "sight": "Roman's dusty sedan idling peacefully at the curb without a press photographer in sight.",
                        "hearing": "The quiet click of her phone powering down.",
                        "touch_and_kinesthetics": "Cool Phoenix air against her cheeks after Vegas hotel AC.",
                        "smell": "Desert dusk and eucalyptus trees along the airport drive.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 71 Crown Heights bedroom in freezing rain."],
                    "emotions": {
                        "surface_emotion": "warm_unburdened_anticipation",
                        "hidden_underlying_emotion": "deep_gratitude_that_neither_of_them_had_to_shrink_to_stand_here",
                    },
                    "needs": ["Share one completely unperformed night in Roman's own apartment before facing morning's real calendar math"],
                    "intentions": "Slide into the passenger seat and leave every courtroom behind tonight.",
                    "internal_monologue": "Three point two million reads, solo byline clean, and zero cameras between here and his front door. Tonight belongs strictly to us.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s124},
        "player_handoff": {
            "active_dilemma": "Docket PM-27-014 is officially closed, `trg_s2_brooklyn_firewall_fracture` is retired, and every Season 2 legal battle is over; you have one quiet, unhurried evening together in your Phoenix apartment before morning's honest bi-coastal calendar talk.",
            "prompt": "Bring Hannah home to your quiet Phoenix apartment at 9:15 PM MST with both phones silent on the kitchen counter and claim one completely unguarded, unperformed night together.",
        },
    }
    beats.append((p124, b124))

    # =========================================================================
    # BEAT 125: Earned Adult Sensual Sequence (50% Soft-Erotic Literary Prose / 50% HBO Fade-to-Black)
    # - No Static Left in the Room
    # (Mon Jan 25, 2027, 9:15 PM MST / 2027-01-26T04:15:00Z - Roman's Phoenix Apartment)
    # =========================================================================
    p125 = (
        "Three hours and forty-five minutes later at 9:15 PM MST, after sharing simple tacos at my tiny kitchen table and leaving both phones powered off beside the sink, low amber light from a single ceramic bedside lamp warms my quiet Phoenix bedroom. "
        "No buzzing Flamingo Road wall unit, no Chambers Street radiator rattle, no velvet rope, and zero dockets waiting for morning. "
        "I step behind Hannah beside the rumpled cotton quilt, draw the dark wool sweater softly off her shoulders onto the wooden chair, and let my fingertips linger gently along the warm curve of her neck and collarbone as she leans back into my chest. "
        "My lips brush slowly behind her ear where her pulse beats steady and warm, and I speak low against her skin without a single practiced cadence: "
        "\"No motel carpet tonight, Hannah, no silver ring on a coaster, and nobody between New York and Las Vegas listening through a glass wall. "
        "Yesterday on the phone you asked if I ever stared down that desert highway wondering about twenty-four hundred miles, and the plain answer is yes, every single mile south. "
        "Tomorrow morning at seven we put our real dates and our real bank balances straight on my kitchen table wide awake. "
        "Tonight, turn around and let me hold you slow without leaving a single breath of distance between us.\""
    )
    s125 = "\n".join([
        "INT. ROMAN'S PHOENIX APARTMENT, BEDROOM - NIGHT",
        "",
        "Amber lamp light warms cotton sheets as Roman eases HANNAH's sweater away, lips brushing her neck and collarbone.",
        "",
        "ROMAN",
        "No motel carpet tonight, Hannah, no silver ring on a coaster, and nobody between New York and Las Vegas listening through a glass wall. Yesterday on the phone you asked if I ever stared down that desert highway wondering about twenty-four hundred miles, and the plain answer is yes, every single mile south. Tomorrow morning at seven we put our real dates and our real bank balances straight on my kitchen table wide awake. Tonight, turn around and let me hold you slow without leaving a single breath of distance between us. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "phoenix_roman_apartment", "emotional": "steady_warm_ease -> unhurried_unguarded_desire"}, "Roman drops all courtroom posture into warm unperformed sensual closeness with Hannah"),
        "",
        "Hannah turns smoothly, kissing him deeply as his palms warm her waist.",
        "",
        "HANNAH",
        "Thank you for saying yes instead of giving me a speech about how easy two coasts are, Roman. Look at this plain quiet bedroom, warm cotton sheets, your hands steady along my ribs and shoulders, zero lawyers and zero fake voices anywhere in the dark. Kiss me again right there along my collarbone, slowly, because I am not thinking about JFK or West Twenty-Third Street for the next ten hours. "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"location": "phoenix_roman_apartment", "emotional": "warm_unburdened_anticipation -> deep_unguarded_surrender_in_parity"}, "Hannah meets Roman with complete adult sensual parity free of every Season 2 firewall"),
        "",
        "She eases him onto the mattress, kissing his lips and throat softly.",
        "",
        "HANNAH",
        "Take your time, don't hurry a single second of this. Three weeks of watching you across conference tables and hotel lobbies wanting to pull your collar open and feel your skin warm against mine without checking a single clock. Your breath warm against my neck, your fingertips tracing slow down my spine, your mouth unhurried along my shoulder, nothing borrowed and nothing performed for any room. Stay close, keep your hands right where they are, and let tonight be completely ours before sunrise shows up.",
        "",
        "She draws the quilt close and clicks the ceramic lamp dark.",
        "",
        "HANNAH",
        "No static left in the room, Roman. No synthetic ghosts, no velvet ropes, no miles between us tonight. Just warm skin, quiet breath, your hands steady along my waist, and two grown adults choosing this wide awake without keeping score. Hold me right here until morning.",
        "",
        "FADE TO BLACK.",
    ])
    b125 = {
        "turn_metadata": {
            "beat_id": 125,
            "scene_title": "No Static Left in the Room",
            "location_id": "phoenix_roman_apartment",
            "in_world_timestamp": "2027-01-26T04:15:00Z",
            "in_world_day_label": "Monday, Jan 25, 2027 - 9:15 PM MST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h45m from Beat 124 (00:30Z -> 04:15Z = Mon 9:15 PM MST); earned adult intimacy cutting via crisp HBO fade-to-black to Tuesday dawn.",
            "why_cut_here": "Executes the 50% non-graphic soft-erotic sensual prose / 50% HBO fade-to-black rhythm cleanly before Tuesday morning's kitchen-table aftermath reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want completely unguarded physical and emotional closeness free of every Season 2 performance and legal shadow.",
                    "what_if_they_fail": "Unspoken distance anxiety would hollow out their hard-won victory.",
                    "why_now": "All four Season 2 war triggers are dead and Tuesday 4:00 PM's JFK flight stands eighteen hours away.",
                },
                "value_charge_flip": "bi_coastal_guard: raised -> completely_unarmed_in_parity",
                "active_opposition_and_clock": "Tuesday morning sunrise and the 4:00 PM JFK departure still ticking quietly beyond the closed door.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Tomorrow brings 2,400 miles and $1,240 in checking. SHOULD: Tonight belongs wholly to two consenting adults choosing each other without armor.",
            "pressure_and_dilemma": "Letting themselves feel the full warmth of tonight knowing tomorrow's flight is real.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman answers Hannah's Beat 118 highway question honestly upfront, honoring the Daylight Pact's zero-illusion core before intimacy.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman honestly wrestled with the 2,400-mile question driving south on US-93", "Tomorrow at 7 AM they put real dates and real finances on the kitchen table", "Both phones are powered off in the kitchen"],
                    "falsely_believes": ["Claire's morning Q1 brief will wait comfortably until Wednesday in Manhattan"],
                    "hides": ["Nothing tonight; complete unguarded warmth and parity"],
                    "must_not_know": ["What Claire's 7:20 AM brief reveals about Dennis's San Jose engineering circle"],
                    "nested_tom": ["Hannah knows Roman finally trusts her enough to admit distance scares him without retreating behind stoicism."],
                },
            },
            "cause_and_effect": "Beat 124 docket closure -> Because all four Season 2 legal triggers are retired and Roman meets Hannah's Sunday honesty with plain candor, they claim a deeply earned unperformed night ending in crisp fade-to-black -> Cuts directly into Tuesday 7:20 AM morning aftermath reckoning and Season 3's first hook.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Use melodramatic romance tropes or vow to relocate to Phoenix in the heat of the moment.",
                    "original_chosen_reaction": "Thank Roman warmly for admitting distance scares him too, claim ten unhurried hours of physical warmth and closeness cleanly, and leave morning's math for sunrise.",
                    "new_light_reframe": "Models grounded, adult, non-graphic prestige intimacy where candor deepens desire.",
                    "voice_fingerprint_check": "Warm, direct adult candor ('Thank you for saying yes instead of giving me a speech', 'No static left in the room').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Zero performance, zero silver ring, zero room scoring—just warm skin and quiet breath in his own plain bedroom.",
                    "whole_life_pressure": "7:00 AM kitchen-table calendar honesty and 11:00 AM Tuesday Scottsdale workshop tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Soft amber lamp glow warming Hannah's collarbones and dark hair across pale cotton.",
                        "hearing": "Quiet evening desert wind outside and her steady breath close beside his ear.",
                        "touch_and_kinesthetics": "Warm skin along her neck, shoulders, and waist beneath unhurried palms.",
                        "smell": "Clean cotton linen, warm skin, and faint cedar.",
                        "taste": "Soft warmth of her lips.",
                    },
                    "triggered_memories": ["Beat 3 sitting at a walnut bar admitting he hated the sound of his own practiced voice by midnight."],
                    "emotions": {
                        "surface_emotion": "unhurried_unguarded_desire",
                        "hidden_underlying_emotion": "deep_quiet_certainty_that_honest_presence_outlasts_every_stage",
                    },
                    "needs": ["Stay completely present through the night before sunrise arrives"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Being met without a single guarded line or stoic mask dissolves every ounce of Manhattan tension.",
                    "whole_life_pressure": "4:00 PM Tuesday Sky Harbor flight back to JFK.",
                    "sensory_perceptions": {
                        "sight": "Amber glow softening Roman's unguarded face inches away.",
                        "hearing": "The quiet click of the ceramic lamp switching dark.",
                        "touch_and_kinesthetics": "Warm hands resting steady along her ribs, back, and hip.",
                        "smell": "Clean soap, warm skin, and desert night air.",
                        "taste": "Warm lips along hers.",
                    },
                    "triggered_memories": ["Beat 55 Scottsdale motel night when they first dropped every score between them."],
                    "emotions": {
                        "surface_emotion": "deep_unguarded_surrender_in_parity",
                        "hidden_underlying_emotion": "fierce_quiet_love_grounded_in_total_adult_equality",
                    },
                    "needs": ["Hold Roman close through the night with zero clocks running"],
                    "intentions": "Click off the bedside lamp and stay right beside him until sunrise.",
                    "internal_monologue": "No velvet rope, no borrowed cadence, no pretending two coasts are simple. Just warm skin and real breath choosing each other wide awake.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s125},
        "player_handoff": {
            "active_dilemma": "FADE TO BLACK cuts straight to Tuesday 7:20 AM morning aftermath in your sunlit Phoenix kitchen—time to lay out your real $1,240 bank balance, lock your evolved bi-coastal calendar on paper, and see Claire Bennett's Q1 Silicon Valley assignment hit Hannah's phone.",
            "prompt": "Fade in at 7:20 AM MST over two mugs of kitchen coffee to put your real finances and bi-coastal calendar dates cleanly on paper with Hannah as Claire Bennett's Q1 assignment arrives.",
        },
    }
    beats.append((p125, b125))

    # =========================================================================
    # BEAT 126: Morning Aftermath + Season 3 Hook #1 (PLANTS trg_s3_dating_app_algorithm_probe)
    # - Aftermath: Two Thousand Miles of Math
    # (Tue Jan 26, 2027, 7:20 AM MST / 9:20 AM EST / 14:20 UTC - Roman's Phoenix Apartment)
    # =========================================================================
    p126 = (
        "Fade in ten hours and five minutes later at Tuesday, January 26 at 7:20 AM MST (9:20 AM EST) as crisp winter morning light crosses my tiny Phoenix kitchen table. "
        "Two mismatched ceramic mugs of Ray's dark roast steam beside a plain paper wall calendar and my open checking statement while Hannah sits across from me in my oversized flannel shirt, her dark hair still sleep-rumpled and her phone freshly powered on beside her packed overnight bag. "
        "Keeping my word from last night, I lay my honest numbers and concrete calendar dates straight between us without dressing up a cent: "
        "\"Full kitchen-table math before your four o'clock flight to JFK, Hannah. "
        "My checking account sits at twelve hundred forty dollars right now, Stripe takes thirty days to unwind my hold, Wilmington mails my twenty-five-hundred-dollar bond check in three weeks, and I pay Boston's clinic bridge note cleanly out of our Rule Eleven fee return. "
        "I am keeping my twelve folding chairs in Scottsdale, you are keeping your lead desk on West Twenty-Third Street, and I already circled February eighteenth through twenty-fifth in Brooklyn plus March nineteenth through twenty-sixth here in Phoenix. "
        "If twenty-four hundred miles ever starts turning sour on either side, we say it out loud in broad daylight the same week, and if your desk ever crosses my world again, the firewall clicks back up automatically. "
        "Now tell me what just lit up your phone from Claire Bennett.\""
    )
    s126 = "\n".join([
        "FADE IN:",
        "",
        "INT. ROMAN'S PHOENIX APARTMENT, KITCHEN - MORNING",
        "",
        "Winter sun warms two coffee mugs and a paper calendar circled in black ink. HANNAH, wearing Roman's flannel shirt, lifts her buzzing phone beside her packed bag.",
        "",
        "ROMAN",
        "Full kitchen-table math before your four o'clock flight to JFK, Hannah. My checking account sits at twelve hundred forty dollars right now, Stripe takes thirty days to unwind my hold, Wilmington mails my twenty-five-hundred-dollar bond check in three weeks, and I pay Boston's clinic bridge note cleanly out of our Rule Eleven fee return. I am keeping my twelve folding chairs in Scottsdale, you are keeping your lead desk on West Twenty-Third Street, and I already circled February eighteenth through twenty-fifth in Brooklyn plus March nineteenth through twenty-sixth here in Phoenix. If twenty-four hundred miles ever starts turning sour on either side, we say it out loud in broad daylight the same week, and if your desk ever crosses my world again, the firewall clicks back up automatically. Now tell me what just lit up your phone from Claire Bennett.",
        "",
        "Hannah taps February eighteenth on the paper calendar with her pen, smiling warmly before glancing down at Claire's encrypted email.",
        "",
        "HANNAH",
        "February eighteenth in Brooklyn, locked in ink, and I am buying my own seltzer when you land at LaGuardia. You just survived a three-hundred-million-dollar hospitality machine on twelve hundred forty dollars without selling a single inch of your craft, Halek, so yes, our Daylight Pact holds cleanly into spring on exact dates and zero polite lies. "
        + sc("N", "rule_or_effect", "trg_s2_bicoastal_firewall_pact", 50, {"activation_status": "active", "intensity_level": "evolved_for_season_3_locked_feb_18_brooklyn_and_mar_19_phoenix_dates_with_standing_firewall"}, "Roman and Hannah evolve Bi-Coastal Daylight Pact into grounded peacetime rhythm with fixed calendar dates and standing ethics wall", trigger_id="trg_s2_bicoastal_firewall_pact", targets=["pc_roman", "npc_hannah", "npc_claire"]),
        "",
        "Hannah scrolls once on her phone screen, her expression shifting cleanly into sharp investigative focus.",
        "",
        "HANNAH",
        "Speaking of that standing firewall, do not ask a single follow-up question after I read Claire's public subject line. West Twenty-Third Street just greenlit my Q-one flagship series auditing Alder Social Systems in San Francisco, the behavioral dating-app conglomerate whose leaked internal telemetry models allegedly throttle real human matches on purpose to maximize lonely-user subscription renewals. Wait, read Claire's last line: an anonymous San Jose acoustic and engagement-telemetry engineer just messaged our tip desk claiming they know Dennis Chen from his old lab. "
        + sc("W", "object", "obj_alder_ethics_brief", 75, {"spatial_location": "hannah_phone_manhattan_q1_queue", "functional_or_digital_state": "claire_bennett_greenlit_q1_behavioral_dating_app_ethics_probe_into_alder_social_systems"}, "Claire Bennett formally opens Season 3 Silicon Valley behavioral dating-app investigation into Alder Social Systems")
        + " " + sc("N", "rule_or_effect", "trg_s3_dating_app_algorithm_probe", 75, {"name": "The Algorithmic Loneliness Audit", "activation_status": "active", "condition": "Claire Bennett formally assigns Hannah Cole to investigate Silicon Valley behavioral dating-app conglomerate Alder Social Systems over leaked retention algorithms that ration genuine human matches to extend paid loneliness, with an anonymous San Jose telemetry source tied to Dennis Chen's former engineering circle, threatening a fresh Season 3 firewall collision across Brooklyn, San Jose, and Phoenix.", "exceptions": ["Roman remains strictly outside editorial sourcing unless Alder's behavioral ecosystem directly overlaps his Scottsdale workshop clients", "Requires independent technical verification without repeating Biscayne source-overlap vulnerabilities"], "hard_invariants": ["Hannah preserves strict West 23rd Street investigative independence", "Roman refuses to leak or steer Dennis or Maya's private San Jose contacts"], "intensity_driver": "anonymous_san_jose_telemetry_whistleblower_references_dennis_chen_former_engineering_circle", "cooldown_or_timer_hours": 336.0}, "Plants Season 3 Hook #1: Silicon Valley behavioral dating-app ethics audit into Alder Social Systems", trigger_id="trg_s3_dating_app_algorithm_probe", targets=["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"]),
        "",
        "Hannah flips her phone face-down cleanly on the kitchen wood and lifts her coffee mug.",
        "",
        "HANNAH",
        "And just like that, our firewall already knows its job for February. Do not call Dennis about Alder, Roman. Go teach your eleven-o'clock twelve-chair workshop in Scottsdale while I pack for JFK, and meet me at the curb before three so I don't miss my plane.",
    ])
    b126 = {
        "turn_metadata": {
            "beat_id": 126,
            "scene_title": "Aftermath: Two Thousand Miles of Math",
            "location_id": "phoenix_roman_apartment",
            "in_world_timestamp": "2027-01-26T14:20:00Z",
            "in_world_day_label": "Tuesday, Jan 26, 2027 - 7:20 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 5 minutes",
            "calendar_check": "Advances monotonically +10h05m from Beat 125 (04:15Z -> 14:20Z = Tue 7:20 AM MST / 9:20 AM EST); crisp morning aftermath after FADE TO BLACK.",
            "why_cut_here": "Cuts cleanly once the Bi-Coastal Daylight Pact evolves onto real paper dates and Season 3 Hook #1 (`trg_s3_dating_app_algorithm_probe`) plants organically.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want sustainable adult terms across 2,400 miles without shrinking either life.",
                    "what_if_they_fail": "Unspoken financial or geographic drift erodes their earned parity before spring.",
                    "why_now": "Morning aftermath before Hannah boards her 4:00 PM return flight to JFK and Claire sends her Q1 brief.",
                },
                "value_charge_flip": "future_uncertainty: looming -> grounded_in_concrete_dates_plus_new_season_3_horizon",
                "active_opposition_and_clock": "30-day Stripe hold + $1,240 checking + Alder Social Systems Q1 Silicon Valley probe already ticking.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Love does not erase 2,400 miles or slow federal clerk checks, and Manhattan's next major story already echoes the loneliness economy. SHOULD: Face both cleanly over morning coffee.",
            "pressure_and_dilemma": "Honoring strict boundaries instantly the moment Dennis's San Jose engineering circle surfaces inside Hannah's new Q1 lead.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Evolved cleanly into Season 3 peacetime structure: Feb 18 Brooklyn & Mar 19 Phoenix dates locked, zero polite lies, automatic firewall.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Newly planted Season 3 hook colliding Silicon Valley behavioral dating-app retention engineering with Dennis's San Jose circle.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman has $1,240 cash with 30-day Stripe lag and Feb 18 Brooklyn / Mar 19 Phoenix dates locked", "Claire greenlit her Q1 probe into Alder Social Systems", "An anonymous San Jose telemetry source referenced Dennis Chen's old lab"],
                    "falsely_believes": ["Roman's Tuesday morning Scottsdale workshop will be completely quiet and ordinary"],
                    "hides": ["Quiet electric thrill at chasing a national Silicon Valley behavioral-tech story from West 23rd Street"],
                    "must_not_know": ["That Meridian Brotherhood Collective is about to walk straight into Ray's Scottsdale roastery at 11:10 AM"],
                    "nested_tom": ["Hannah trusts Roman implicitly not to call Dennis about Alder after she set the wall cleanly."],
                },
            },
            "cause_and_effect": "Beat 125 unguarded night -> Because Roman lays his $1,240 ledger and real dates cleanly on the kitchen table, they evolve `trg_s2_bicoastal_firewall_pact` for spring right as Claire's brief plants `trg_s3_dating_app_algorithm_probe` -> Roman heads to his 11:00 AM Scottsdale workshop where Season 3's second front waits at the door.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Ask Roman to help brainstorm questions for her new Silicon Valley story over breakfast.",
                    "original_chosen_reaction": "Put her phone face-down instantly after reading the public subject line and tell Roman straight not to call Dennis about Alder, proving their Season 2 lessons actually stuck.",
                    "new_light_reframe": "Shows genuine institutional growth while making Season 3's new collision feel utterly earned.",
                    "voice_fingerprint_check": "Crisp journalist boundary ('And just like that, our firewall already knows its job for February', 'Do not call Dennis about Alder').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Hannah lock February eighteenth in ink beside his plain $1,240 checking balance feels infinitely sturdier than any Strip fantasy.",
                    "whole_life_pressure": "11:00 AM Tuesday twelve-chair workshop in Scottsdale; driving Hannah to Terminal 4 before 3:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Bright morning light across Hannah's rumpled hair, his flannel cuffs, and black ink circling Feb 18.",
                        "hearing": "The crisp buzz of Claire's email followed by the solid tap of Hannah's phone going face-down.",
                        "touch_and_kinesthetics": "Warm ceramic mug cradled easy between ringless palms.",
                        "smell": "Ray's fresh dark roast and morning toast.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Beat 62 Noe Valley apartment putting their original January bi-coastal pact on paper."],
                    "emotions": {
                        "surface_emotion": "grounded_unhurried_clarity",
                        "hidden_underlying_emotion": "quiet_amused_recognition_that_the_loneliness_industry_never_sleeps",
                    },
                    "needs": ["Honor the Alder firewall completely and get back to his twelve folding chairs in Scottsdale"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Warm physical afterglow seamlessly meeting sharp West 23rd Street investigative instinct.",
                    "whole_life_pressure": "Packing her leather bag cleanly before Roman drives her to Sky Harbor at 2:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Twelve hundred forty dollars written plainly on Roman's checking printout beside two circled calendar weeks.",
                        "hearing": "Quiet morning traffic outside the Phoenix apartment window.",
                        "touch_and_kinesthetics": "Soft cotton flannel warm across her shoulders.",
                        "smell": "Dark coffee and warm morning air.",
                        "taste": "Unsweetened espresso.",
                    },
                    "triggered_memories": ["Beat 2 sitting at the Strip bar telling Roman she buys her own seltzer."],
                    "emotions": {
                        "surface_emotion": "warm_razor_clarity",
                        "hidden_underlying_emotion": "deep_confidence_that_this_adult_rhythm_can_actually_hold",
                    },
                    "needs": ["Pack cleanly for Brooklyn and hit West 23rd Street ready for Alder Social Systems tomorrow"],
                    "intentions": "Finish her coffee, kiss Roman goodbye at the door for his workshop, and wait for his airport ride at two-thirty.",
                    "internal_monologue": "February eighteenth locked in ink, zero polite lies, and Alder Social Systems waiting on West Twenty-Third Street tomorrow. We actually built something real out of the wreckage.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s126},
        "player_handoff": {
            "active_dilemma": "Your evolved bi-coastal pact is locked in ink and Claire Bennett just launched Hannah's Q1 behavioral dating-app probe (`trg_s3_dating_app_algorithm_probe`). Now return to Ray Mendoza's unlocked Scottsdale roastery at 11:10 AM for your twelve-chair workshop—where a polished interstate visitor is already waiting by the espresso bar.",
            "prompt": "Walk into Ray Mendoza's unlocked Scottsdale roastery at 11:10 AM MST beside Marcus, Evan Prieto, and Kyle as a slick regional director from Meridian Brotherhood Collective pitches a $1,400/month male-loneliness wellness franchise five miles down Scottsdale Road.",
        },
    }
    beats.append((p126, b126))

    # =========================================================================
    # BEAT 127: Thematic Resolution & Season 3 Hook #2 (PLANTS trg_s3_loneliness_franchise_audit)
    # - Twelve Folding Chairs
    # (Tue Jan 26, 2027, 11:10 AM MST / 1:10 PM EST / 18:10 UTC - Scottsdale Roastery)
    # =========================================================================
    p127 = (
        "Three hours and fifty minutes later at 11:10 AM MST, I step into Ray Mendoza's sun-bright, freshly roasting Scottsdale studio where the back storage door stands wide open, twelve folding chairs form a clean circle on the concrete floor, and Evan Prieto, Kyle, and Marcus stack plain clipboards beside fresh mugs of coffee. "
        "Before our session begins, a tailored thirty-nine-year-old stranger in crisp linen slacks, Brent Gallagher, regional director for a venture-backed interstate 'men's belonging & wellness franchise' called Meridian Brotherhood Collective, slides an embossed glossy brochure across Ray's cedar counter announcing a new fourteen-hundred-dollar-a-month flagship opening five miles up Scottsdale Road with wearable stress-biometrics and scripted vulnerability circles, offering Marcus an eighty-five-thousand-dollar salary and me a licensing royalty to scale our format nationwide. "
        "I glance once at my twelve plain chairs, slide his glossy brochure cleanly back across the wood without raising my voice, and answer flatly: "
        "\"Take your brochure back up Scottsdale Road, Mr. Gallagher. "
        "Three days ago we just buried a three-hundred-million-dollar syndicate that tried to scale loneliness through an app, and back in November I turned down forty-five grand from Greg Halvorsen's resort circle right at this exact counter. "
        "You cannot package honest human presence into a fourteen-hundred-dollar monthly membership with a wrist sensor and twelve scripted prompts. "
        "Marcus speaks for himself, Ray owns this counter, and our eleven-fifteen circle starts in four minutes, so show yourself cleanly out the front door.\""
    )
    s127 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE MORNING",
        "",
        "Sun warms twelve folding chairs beside RAY MENDOZA, MARCUS, EVAN PRIETO, KYLE, and BRENT GALLAGHER, 39.",
        "",
        "ROMAN",
        "Take your brochure back up Scottsdale Road, Mr. Gallagher. Three days ago we just buried a three-hundred-million-dollar syndicate that tried to scale loneliness through an app, and back in November I turned down forty-five grand from Greg Halvorsen's resort circle right at this exact counter. You cannot package honest human presence into a fourteen-hundred-dollar monthly membership with a wrist sensor and twelve scripted prompts. Marcus speaks for himself, Ray owns this counter, and our eleven-fifteen circle starts in four minutes, so show yourself cleanly out the front door. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "scottsdale_roastery_studio", "emotional": "grounded_unhurried_clarity -> irreversible_unscalable_craft_conviction"}, "Roman rejects Meridian Brotherhood Collective $1,400/month wellness-franchise licensing pitch proving unscalable craft endures"),
        "",
        "MARCUS",
        "Keep your eighty-five grand and your biometric wristbands too, Gallagher. I watched Roman eat twelve hundred bucks in his checking account rather than sell out twelve working guys for two seventy-five a chair. Take your venture-capital therapy club five miles north and leave our coffee shop alone. "
        + sc("M", "person_or_agent", "npc_marcus", 25, {"emotional": "gritty_grassroots_resolve -> fierce_unbought_craft_pride"}, "Marcus rejects Meridian Brotherhood Collective $85,000 poaching salary cleanly"),
        "",
        "Gallagher tucks his glossy brochure calmly inside his linen jacket.",
        "",
        "BRENT GALLAGHER",
        "Suit yourselves, gentlemen. Funny thing about the post-Vegas market, Mr. Halek: your Pacific Monthly articles proved pickup bootcamps are dead, which means lonely thirty-something men with disposable income aren't buying velvet ropes anymore. They are buying curated 'authentic vulnerability' lounges backed by clean institutional investors, including some of Mr. Halvorsen's old Phoenix syndicate. Meridian already signed twelve flagship leases across Scottsdale, Austin, and Brooklyn, and if you won't license your workshop method, we will happily recruit your sharpest alumni for our facilitator tracks at triple what you charge. Enjoy your twelve folding chairs. "
        + sc("W", "person_or_agent", "npc_brent_gallagher", 75, {"location": "scottsdale_roastery_studio", "age": 39, "role": "regional_director_meridian_brotherhood_collective", "emotional": "smooth_corporate_poise -> predatory_polite_warning"}, "Brent Gallagher reveals Meridian Brotherhood Collective 12-city rollout across Scottsdale, Austin, and Brooklyn backed by Halvorsen former investors")
        + " " + sc("N", "rule_or_effect", "trg_s3_loneliness_franchise_audit", 75, {"name": "The Male-Loneliness Wellness Franchise", "activation_status": "active", "condition": "Venture-backed interstate 'male-loneliness wellness franchise' Meridian Brotherhood Collective (funded partly by Greg Halvorsen's former Scottsdale syndicate) opens a $1,400/month biometric flagship five miles from Ray's roastery across a 12-city rollout (Scottsdale, Austin, Brooklyn), marketing a sanitized corporate parody of Roman's honest workshop method while poaching alumni and co-facilitators.", "exceptions": ["Operates completely legally with glossy wellness disclaimers and NDAs, making Nevada Gaming Control or fraud prosecution useless", "Cannot be defeated by preaching; forces Roman to defend genuine unscalable craft against industrialized 'authenticity'"], "hard_invariants": ["Roman refuses to scale or franchise his twelve-chair Scottsdale practice into a luxury subscription brand", "Ray Mendoza keeps the roastery independent and solvent"], "intensity_driver": "meridian_twelve_city_rollout_targets_scottsdale_austin_and_brooklyn_alumni", "cooldown_or_timer_hours": 336.0}, "Plants Season 3 Hook #2: Interstate male-loneliness wellness franchise Meridian Brotherhood Collective", trigger_id="trg_s3_loneliness_franchise_audit", targets=["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"]),
        "",
        "The glass door clicks shut behind Gallagher. Ray pours fresh dark roast.",
        "",
        "EVAN PRIETO",
        "Fourteen hundred bucks a month for a wrist sensor to tell me I'm nervous talking to a nurse? Yeah, good luck poaching me, pal. Come on, Roman, Kyle brought two guys from his warehouse crew who actually want to learn how to listen without memorizing a brochure.",
        "",
        "RAY MENDOZA",
        "Coffee's fresh, the Guatemalan roast is back on schedule, and that back door is wide open, gentlemen. Pull up your twelve chairs and let's earn our keep honestly without a single wrist sensor.",
    ])
    b127 = {
        "turn_metadata": {
            "beat_id": 127,
            "scene_title": "Twelve Folding Chairs",
            "location_id": "scottsdale_roastery_studio",
            "in_world_timestamp": "2027-01-26T18:10:00Z",
            "in_world_day_label": "Tuesday, Jan 26, 2027 - 11:10 AM MST",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 50 minutes",
            "calendar_check": "Advances monotonically +3h50m from Beat 126 (14:20Z -> 18:10Z = Tue 11:10 AM MST); directly echoes Beat 60 Halvorsen refusal and settles Season 2's thematic core.",
            "why_cut_here": "Cuts cleanly on Evan Prieto and Kyle grounding the twelve-chair room right after planting Season 3 Hook #2 (`trg_s3_loneliness_franchise_audit`).",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gallagher wants to license Roman's honest reputation and poach Marcus into a $1,400/month franchise; Roman and Marcus defend unscalable honest craft cleanly.",
                    "what_if_they_fail": "Roman's own post-Vegas authenticity becomes the next shiny corporate product packaged for lonely men.",
                    "why_now": "The day after PM-27-014 kills pickup scams permanently, venture capital pivots immediately to commodifying 'authentic vulnerability.'",
                },
                "value_charge_flip": "old_enemy: dead_pua_scam -> new_season_3_adversary: corporate_authenticity_franchise",
                "active_opposition_and_clock": "Meridian Brotherhood Collective opening five miles north across Scottsdale, Austin, and Brooklyn.",
                "someone_behaves_badly": "Brent Gallagher smoothly uses Hannah's own Pacific Monthly exposes as market research to announce poaching Roman's alumni at triple wages.",
            },
            "core_problem": "IS: Destroying sleazy pickup artists didn't end the commercialization of loneliness—it merely upgraded the packaging to $1,400/month 'wellness' clubs. SHOULD: Unscalable honest craft holds its ground one room at a time.",
            "pressure_and_dilemma": "Defeating a completely legal, venture-backed 'authenticity' franchise that cannot be shut down by gaming boards or fraud prosecutors.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Meridian's 12-city rollout includes Brooklyn alongside Scottsdale, setting up organic bi-coastal overlap in Season 3.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Meridian's biometric wellness clubs and Alder's match-rationing algorithms represent twin arms of the modern loneliness economy.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Planted live on Ray's cedar counter echoing Beat 60's Halvorsen refusal.",
                },
            ],
            "who_knows_what": {
                "npc_brent_gallagher": {
                    "knows": ["Roman and Marcus rejected Meridian's licensing check and $85k salary", "Meridian already signed 12 flagship leases across Scottsdale, Austin, and Brooklyn backed by Halvorsen's former syndicate"],
                    "falsely_believes": ["Roman's twelve-chair shop will fold within six months once Meridian recruits his sharpest alumni"],
                    "hides": ["Cold venture-backed confidence that sanitized wellness beats gritty honesty on scale every time"],
                    "must_not_know": ["About Hannah's Pacific Monthly Q1 probe into Alder Social Systems"],
                    "nested_tom": ["Gallagher believes Roman is an idealistic relic whose own articles accidentally cleared the market for Meridian."],
                },
                "npc_marcus": {
                    "knows": ["Meridian offered $85,000/year to poach him and plans to open five miles north", "Twelve honest chairs are filled today with Kyle's two warehouse friends joining"],
                    "falsely_believes": ["Meridian is just another Halvorsen joke that locals will ignore"],
                    "hides": ["Fierce pride standing shoulder to shoulder beside Roman and Ray"],
                    "must_not_know": ["That Meridian is also opening a Brooklyn flagship near Hannah's neighborhood"],
                    "nested_tom": ["Marcus believes Roman won the hardest war of his life by keeping this exact room small."],
                },
            },
            "cause_and_effect": "Beat 126 morning clarity -> Because Roman and Marcus reject Meridian Brotherhood Collective's $1,400/month franchise pitch in front of Ray, Evan, and Kyle, Season 2's thematic proof of unscalable craft completes cleanly while planting `trg_s3_loneliness_franchise_audit` -> Leads straight into Beat 128's unforgettable Season 2 Final Curtain at the Phoenix walnut bar.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_brent_gallagher",
                    "obvious_cliche_reaction": "Sneer like a cartoon villain and threaten to burn down the roastery.",
                    "original_chosen_reaction": "Stay impeccably polite and explain how Roman and Hannah's own Pacific Monthly articles accidentally cleared the market for venture-backed 'authentic vulnerability' clubs.",
                    "new_light_reframe": "Brilliant HBO Season 3 pivot: the next antagonist isn't a criminal casino boss, it's completely legal venture-backed weaponized empathy.",
                    "voice_fingerprint_check": "Polished venture-wellness jargon ('curated authentic vulnerability lounges', 'facilitator tracks', 'disposable income').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Kyle walk in with two ordinary warehouse friends right after a venture-wellness exec leaves crystallizes everything Season 2 was worth.",
                    "whole_life_pressure": "Run the 11:15 AM workshop cleanly, drive Hannah to Sky Harbor before 3:00 PM, and unwind quietly tonight.",
                    "sensory_perceptions": {
                        "sight": "Twelve plain metal folding chairs arranged in bright winter sun across concrete.",
                        "hearing": "Evan Prieto's easy dry laugh and the hiss of Ray's steam wand.",
                        "touch_and_kinesthetics": "Plain wooden clipboard steady in his ringless hand.",
                        "smell": "Fresh Guatemalan roast pouring out of the unlocked back room.",
                        "taste": "Clean morning coffee.",
                    },
                    "triggered_memories": ["Beat 60 refusing Greg Halvorsen's $45,000 check in this exact spot two months ago."],
                    "emotions": {
                        "surface_emotion": "irreversible_unscalable_craft_conviction",
                        "hidden_underlying_emotion": "quiet_amused_alertness_at_meridian_twelve_city_rollout",
                    },
                    "needs": ["Teach twelve honest men without a single shortcut, see Hannah off cleanly at Sky Harbor, and take one quiet evening drink at the walnut bar"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s127},
        "player_handoff": {
            "active_dilemma": "You finished your Tuesday workshop cleanly, saw Hannah onto her 4:00 PM JFK flight, and now evening settles over the exact neighborhood Phoenix walnut bar from Beat 64—ready for the Season 2 Final Curtain Image.",
            "prompt": "Take your stool at the quiet Phoenix neighborhood walnut bar at 7:50 PM MST (mirroring Beats 1, 2, 3, and 64) with Hannah's folded cocktail napkin beside your untouched neat rye as an unexpected familiar face steps up to the dark wood before Hannah calls from Brooklyn.",
        },
    }
    beats.append((p127, b127))

    # =========================================================================
    # BEAT 128: Season 2 Final Curtain Image (Mirrors Beat 1/2/3 & Beat 64)
    # - Season 2 Curtain: The Quiet Wood
    # (Tue Jan 26, 2027, 7:50 PM MST / 9:50 PM EST / 2027-01-27T02:50:00Z - Phoenix Walnut Bar)
    # =========================================================================
    p128 = (
        "Time-skip eight hours and forty minutes to Tuesday, January 26 at 7:50 PM MST (9:50 PM EST), three hours after seeing Hannah off cleanly at Sky Harbor Terminal Four and exactly one month after our Season 1 finale night at this exact quiet Phoenix neighborhood walnut bar. "
        "Warm brass lamps pool low amber light across dark wood with zero blackjack pit, zero velvet rope, and zero watch-glances; my left hand rests open and ringless beside an untouched neat rye and a plain folded cocktail napkin bearing Hannah's quick pen line: 'Brooklyn, Feb 18. Buy your own seltzer.' "
        "Echoing that first Vegas night in emerald silk, Valeria steps calmly up to the walnut bar in a plain navy wool coat with no VIP host card anywhere on her, in town for a Nevada-Arizona gaming compliance panel, orders her own tonic water with lime, and leans lightly on the wood right before my phone rings from Brooklyn. "
        "I lift my glass an inch off the coaster without a flicker of Strip armor and greet her dryly: "
        "\"No emerald silk, no velvet booth slip, and you are buying your own tonic water in Phoenix, Valeria. "
        "Coral Gables is in state receivership, Bradford Keene's bar cards are on fire, and my checking account is sitting at twelve hundred forty dollars. "
        "Tell me cleanly what brought Nevada Gaming Compliance down to Maricopa County today, and tell me straight if you already heard whose money just landed five miles up Scottsdale Road.\""
    )
    s128 = "\n".join([
        "INT. PHOENIX NEIGHBORHOOD WALNUT BAR - NIGHT",
        "",
        "Amber lamps pool across dark walnut beside Roman's untouched rye and HANNAH's folded napkin. VALERIA, in navy wool, buys tonic water.",
        "",
        "ROMAN",
        "No emerald silk, no velvet booth slip, and you are buying your own tonic water in Phoenix, Valeria. Coral Gables is in state receivership, Bradford Keene's bar cards are on fire, and my checking account is sitting at twelve hundred forty dollars. Tell me cleanly what brought Nevada Gaming Compliance down to Maricopa County today, and tell me straight if you already heard whose money just landed five miles up Scottsdale Road. "
        + sc("W", "person_or_agent", "pc_roman", 50, {"location": "phoenix_neighborhood_walnut_bar", "emotional": "irreversible_unscalable_craft_conviction -> serene_unperformed_presence"}, "Roman closes Season 2 at the Beat 64 walnut bar echoing Beats 1-3 completely stripped of Strip costume"),
        "",
        "VALERIA",
        "Interstate receivership briefing at the Maricopa Capitol, Roman, completely public and off shift. Coral Gables's Strip hotel payroll cleared on time under state oversight this afternoon, and Nadia Osei closed her binder with zero leaks on either side. And yes, since public corporate filings are my hobby now: Greg Halvorsen's old Scottsdale investment group just wired seed equity into Meridian Brotherhood Collective five miles north of Ray's shop. Funny town, isn't it? You bury the casino hustlers, and they put on linen slacks and sell fourteen-hundred-dollar wellness circles instead. Good luck with twelve chairs, Roman; glad we both made it out of the neon with our names clean. "
        + sc("W", "person_or_agent", "npc_valeria", 50, {"location": "phoenix_neighborhood_walnut_bar", "emotional": "steady_unsentimental_closure -> warm_equal_respect", "knowledge_gained": "confirmed_halvorsen_syndicate_wired_seed_equity_into_meridian_brotherhood_collective"}, "Valeria mirrors Beat 3 bar arrival stripped of all Vegas glamour and confirms Halvorsen investors back Meridian Brotherhood Collective"),
        "",
        "Valeria nods once and exits cleanly. Roman's phone rings with HANNAH (V.O.) over Brooklyn wind.",
        "",
        "HANNAH (V.O.)",
        "Just stepped off the 2 train at Franklin Avenue in sleet, Halek, and our transparency note is sitting right on the newsstand stack under the corner lamp. Do not tell me a single word about Scottsdale if it touches an ethics line, and I won't tell you a single word about Alder Social Systems once Claire opens our San Jose telemetry folder tomorrow at nine. Tell me honestly, though: ringless left hand flat on that dark walnut bar right now, no watch-glance, twelve honest chairs waiting Thursday, was burning every Strip costume down to twelve hundred forty dollars worth it?",
        "",
        "A ceramic mug clinks gently across two thousand four hundred miles.",
        "",
        "HANNAH (V.O.)",
        "Thought so. Keep your napkin dry, Halek. February eighteenth in Brooklyn, buy your own seltzer, and fly without instruments until I see you. Good night, Roman. "
        + sc("M", "person_or_agent", "npc_hannah", 50, {"location": "franklin_ave_brooklyn_sidewalk", "emotional": "warm_razor_clarity -> enduring_adult_parity_across_two_coasts"}, "Hannah closes Season 2 from Franklin Avenue honoring their evolved bi-coastal pact ahead of Season 3"),
        "",
        "Roman's ringless hand rests calm beside the folded napkin and untouched rye.",
        "",
        "FADE OUT.",
    ])
    b128 = {
        "turn_metadata": {
            "beat_id": 128,
            "scene_title": "Season 2 Curtain: The Quiet Wood",
            "location_id": "phoenix_neighborhood_walnut_bar",
            "in_world_timestamp": "2027-01-27T02:50:00Z",
            "in_world_day_label": "Tuesday, Jan 26, 2027 - 7:50 PM MST / 9:50 PM EST",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 40 minutes",
            "calendar_check": "Advances monotonically +8h40m from Beat 127 (2027-01-26T18:10Z -> 2027-01-27T02:50Z = Tue 7:50 PM MST / 9:50 PM EST); exact evening mirror of Beat 1/2/3 & Beat 64.",
            "why_cut_here": "Delivers an unforgettable, understated HBO Season 2 Final Curtain uniting Beat 1/2/3/64 visual geometry, complete Season 2 closure, and twin Season 3 triggers.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman, Valeria, and Hannah each claim unsentimental parity after burying the synthetic Vegas ghost, standing ready for Season 3's modernized loneliness economy.",
                    "what_if_they_fail": "Complacency would let Meridian and Alder repackage the exact hunger they fought without anyone noticing.",
                    "why_now": "Tuesday 7:50 PM closes Season 2 exactly three months after Beat 1 and one month after Beat 64.",
                },
                "value_charge_flip": "season_2_arc: haunted_by_synthetic_past -> grounded_in_quiet_enduring_craft",
                "active_opposition_and_clock": "Meridian Brotherhood Collective (Scottsdale/Austin/Brooklyn) + Alder Social Systems (San Francisco/San Jose) + Feb 18 Brooklyn bi-coastal clock.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: The synthetic Strip ghost is buried forever at permanent financial cost ($1,240 checking), yet the loneliness industry already pivoted to linen-slack wellness franchises and match-rationing apps. SHOULD: Unperformed honesty holds the quiet wood.",
            "pressure_and_dilemma": "Holding unscalable human craft and bi-coastal adult love steady as Season 3's twin corporate fronts take shape.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Thriving adult rhythm across 2,400 miles: Feb 18 Brooklyn locked on a folded napkin, zero off-limits leaks between Scottsdale and Manhattan.",
                },
                {
                    "trigger_id": "trg_s3_dating_app_algorithm_probe",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis", "pc_roman"],
                    "interaction_or_collision": "Claire opens the San Jose Alder Social Systems telemetry folder tomorrow at 9:00 AM EST.",
                },
                {
                    "trigger_id": "trg_s3_loneliness_franchise_audit",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_marcus", "npc_ray_mendoza", "npc_brent_gallagher"],
                    "interaction_or_collision": "Valeria confirms Halvorsen's former Scottsdale syndicate wired seed equity into Meridian Brotherhood Collective five miles north.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Coral Gables Strip hotel workers got paid under state receivership", "Greg Halvorsen's old Scottsdale investment group wired seed equity into Meridian Brotherhood Collective five miles north of Ray's shop"],
                    "falsely_believes": ["Meridian is merely an amusing Scottsdale quirk rather than Roman's next major collision"],
                    "hides": ["Deep, unsentimental fondness seeing Roman completely free of Vegas armor"],
                    "must_not_know": ["About Hannah's upcoming Alder Social Systems probe"],
                    "nested_tom": ["Valeria believes Roman will never trade twelve honest chairs for linen-slack wellness money."],
                },
                "npc_hannah": {
                    "knows": ["Her transparency note is sitting on Franklin Avenue newsstands", "Claire opens the Alder Social Systems San Jose telemetry folder tomorrow at 9 AM EST", "Roman sits ringless at the Phoenix walnut bar holding Feb 18 on a folded napkin"],
                    "falsely_believes": ["Meridian Brotherhood Collective is not yet anywhere near Brooklyn"],
                    "hides": ["Quiet enduring certainty that choosing honest parity beat every Vegas routine ever written"],
                    "must_not_know": ["That Meridian already signed a Brooklyn flagship lease right alongside Scottsdale and Austin"],
                    "nested_tom": ["Hannah knows Roman answered her question cleanly without needing a single rehearsed line."],
                },
            },
            "cause_and_effect": "Beat 127 Meridian arrival & craft affirmation -> Because Valeria closes the Beat 3 mirror cleanly while confirming Halvorsen's money behind Meridian and Hannah calls from Franklin Avenue ahead of tomorrow's Alder probe, Season 2 closes in quiet, unforgettable parity -> Launches Season 3 (Chunk 11, Beats 129-144) cleanly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Deliver a dramatic warning about a secret mastermind pulling all strings from the shadows.",
                    "original_chosen_reaction": "Buy her own tonic water in plain navy wool, confirm hotel workers got paid under receivership, and laugh dryly that hustlers just swapped velvet ropes for linen slacks and wellness circles.",
                    "new_light_reframe": "Mirrors Beat 3's emerald-silk entrance with total adult maturity and understated Season 2 finality.",
                    "voice_fingerprint_check": "Dry Strip-veteran realism ('put on linen slacks and sell fourteen-hundred-dollar wellness circles instead', 'made it out of the neon with our names clean').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Three months after leaning over a Strip blackjack rail betting Carbone prime rib, sitting ringless on quiet walnut with $1,240 in checking and zero ghosts left in the speakers feels like the first true peace of his adult life.",
                    "whole_life_pressure": "Rebuilding checking slowly off honest $275 workshops; February 18 Southwest ticket to Brooklyn; Meridian opening five miles up Scottsdale Road.",
                    "sensory_perceptions": {
                        "sight": "Warm brass lamp pools over dark walnut, Hannah's handwritten cocktail napkin, and an untouched neat rye.",
                        "hearing": "The crisp clink of Hannah's ceramic mug over Franklin Avenue wind and quiet neighborhood bar murmur.",
                        "touch_and_kinesthetics": "Open ringless left hand resting calm and warm against polished wood.",
                        "smell": "Aged walnut, citrus peel, and desert winter night.",
                        "taste": "Clean rye warmth.",
                    },
                    "triggered_memories": ["Beat 1 leaning over the blackjack rail, Beat 3 twisting off the silver ring, Beat 64 watching a young man drop page forty-two."],
                    "emotions": {
                        "surface_emotion": "serene_unperformed_presence",
                        "hidden_underlying_emotion": "quiet_unshakeable_readiness_for_season_3",
                    },
                    "needs": ["End of Season 2 — ready for Season 3 Launchpad (Chunk 11, Beats 129-144)"],
                    "intentions": "AWAITING_PLAYER_INPUT",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Walking home through Brooklyn sleet with zero probation shadows and zero cameras overhead feels cleaner than anything she ever wrote in Nevada.",
                    "whole_life_pressure": "9:00 AM Wednesday meeting on West 23rd Street opening the Alder Social Systems San Jose telemetry folder.",
                    "sensory_perceptions": {
                        "sight": "Pacific Monthly's front-page transparency note stacked neatly under Franklin Avenue's corner streetlamp.",
                        "hearing": "Sleet ticking softly against her wool hood and Roman's calm silence across 2,400 miles.",
                        "touch_and_kinesthetics": "Warm ceramic mug inside her coat pocket as she reaches her stoop.",
                        "smell": "Wet Brooklyn pavement and winter snow.",
                        "taste": "Cold evening air.",
                    },
                    "triggered_memories": ["Beat 2 telling Marco to leave her seltzer off Valeria's booth slip."],
                    "emotions": {
                        "surface_emotion": "enduring_adult_parity_across_two_coasts",
                        "hidden_underlying_emotion": "warm_steady_anticipation_for_february_18_and_alder_social_systems",
                    },
                    "needs": ["Get inside out of the sleet and prepare for tomorrow morning's Season 3 kickoff on West 23rd Street"],
                    "intentions": "Climb her Crown Heights stairs and open Claire's Alder Social Systems brief at 9:00 AM.",
                    "internal_monologue": "Twelve hundred forty dollars, twelve honest chairs, and zero synthetic voices left on the air. Worth every mile, Halek. See you February eighteenth.",
                    "offscreen_activity": "Walks up to her Crown Heights walk-up with the printed Pacific Monthly transparency edition tucked under her arm ahead of tomorrow's Alder Social Systems kickoff.",
                },
            ],
        },
        "screenplay_beat": {"script": s128},
        "player_handoff": {
            "active_dilemma": "SEASON 2 FINALE COMPLETE (Beat 128): Rafael Solis's $300M Strip empire is permanently revoked in Nevada receivership under a federal grand-jury target letter, Cayman shell Aurelia and Velvet Live are dead forever, Bradford Keene faces Delaware and Arizona Bar referrals, Ray Mendoza's unlocked roastery thrives despite its $4,200 weekend scar, Camila Duarte walks straight into Boston under a 24-month compliance decree, and Roman sits ringless at $1,240 cash beside Hannah's Feb 18 Brooklyn napkin—as Season 3's twin corporate loneliness fronts (`trg_s3_dating_app_algorithm_probe` & `trg_s3_loneliness_franchise_audit`) step onto the board.",
            "prompt": "Season 3 Launchpad (Chunk 11 - Beats 129-144): Decide how Roman defends his twelve-chair Scottsdale craft against Meridian Brotherhood Collective's $1,400/month biometric wellness franchise while honoring his strict bi-coastal firewall as Hannah opens West 23rd Street's Alder Social Systems Silicon Valley dating-algorithm audit.",
        },
    }
    beats.append((p128, b128))

    return beats


CHUNK_10_ARC_SUMMARY = {
    "chunk_index": 10,
    "beat_range": "113-128",
    "timespan": "2027-01-23T16:48:00Z -> 2027-01-27T02:50:00Z",
    "summary": (
        "Submitting Maya's Miami executive VPN origin hashes onto Nadia Osei's public record forced Lydia Castellanos's mandatory withdrawal and a federal spoliation referral, while Roman wired $2,500 of his last $3,740 beside Boston's repayable bridge loan to beat Saturday's noon Delaware bond cutoff (leaving $1,240 cash and Maya absorbing a permanent $15k Q1 client loss). "
        "Inside the Vegas federal field office, Camila Duarte accepted a 24-month deferred-prosecution compliance decree forfeiting her $24k bonus while delivering line 14 proving Coral Gables wired $180,000 to Sonoran Palm on Jan 14. "
        "Monday's three-jurisdiction sweep hit cleanly: Maricopa Judge Okafor cut Ray's padlock under a 90-day injunction (Ray eating $4,200 in weekend losses), Nevada's Board voted 5-0 permanently revoking Coral Gables into receivership, and Delaware Judge Holloway dismissed Keene with prejudice, permanently enjoined Velvet Live and Aurelia, refunded the $14k bond, and referred Keene to two Bars. "
        "After federal agents served Solis at Reid FBO and Claire closed PM-27-014 retiring the Witness-Privilege Split, Roman and Hannah shared an unguarded Phoenix night, locked Feb 18/Mar 19 bi-coastal dates, rejected Meridian Brotherhood Collective's $1,400/month wellness franchise, and closed Season 2 at the Beat 64 walnut bar as Alder Social Systems and Meridian launched Season 3."
    ),
}


def build_chunk_10_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct rich Season 2 Finale & Cross-Season (Beat 1->128) multi-hop, trigger-closure, and financial-realism QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_2_finale_three_front_convergence",
            "target_entity": "trg_s2_strip_server_freeze",
            "evidence_beats": [106, 112, 113, 115, 119, 120, 121, 123],
            "question": "Trace the exact Monday morning three-jurisdiction timezone convergence across Scottsdale (9:00 AM MST), Las Vegas (10:00 AM PST), and Wilmington (1:00 PM EST) in Beats 113-123, including how Roman solved the two-hour Arizona lead ahead of Nevada's Board vote.",
            "ground_truth": {
                "saturday_hinge_beats_113_115": "Roman entered Maya's Miami executive VPN origin hashes on Nadia Osei's public docket forcing Lydia Castellanos's withdrawal (Beat 113), closed the Saturday noon Delaware bond gap down to $1,240 cash (Beat 114), and obtained Marcus Levin's certified extract of line 14 from Camila's Palisade wire ledger showing Coral Gables wired $180,000 directly into Sonoran Palm on January 14 (Beat 115).",
                "monday_three_gavels_beats_119_121": "At 9:05 AM MST (two hours before Vegas), Judge David Okafor used the certified $180k wire to deny forcible detainer and cut Ray's padlock by noon; at 10:05 AM PST, Nevada's full Board voted 5-0 permanently revoking Coral Gables into state-supervised receivership; at 1:35 PM EST, Delaware Judge Margaret Holloway dismissed Keene's CFAA/Rule 65 action with prejudice, permanently enjoined Velvet Live/Ghost Roster/Aurelia, refunded the $14k bond, and referred Keene to Delaware and Arizona Bars.",
                "federal_endgame_beat_123": "Federal agents served Rafael Solis a grand-jury target letter on the Reid International private FBO tarmac while Cayman authorities froze Aurelia under MLAT and Victor Delgado's counsel sought a belated proffer.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "season_2_trigger_ledger_closure",
            "target_entity": "trg_s2_ai_voice_clone_funnel",
            "evidence_beats": [65, 80, 96, 106, 120, 121, 124, 126, 127],
            "question": "List every Season 2 trigger retired during the Season 2 Finale (Beats 113-128), the exact beat and mechanism retiring each, which Season 2 trigger stayed active/evolved, and the two new Season 3 triggers planted.",
            "ground_truth": {
                "retired_season_2_triggers": [
                    "trg_s2_strip_server_freeze -> expired Beat 120 via 5-0 Nevada Gaming Control Board permanent revocation and receivership order",
                    "trg_s2_ai_voice_clone_funnel -> expired Beat 121 via federal/NY AG permanent injunctions shutting down Velvet Live, Ghost Roster v2.1, and Cayman shell Aurelia",
                    "trg_s2_hospitality_chokehold -> expired Beat 121 after Maricopa denied Ray's eviction (Beat 119) and Delaware dismissed Keene's CFAA/Rule 65 action with prejudice",
                    "trg_s2_brooklyn_firewall_fracture -> expired Beat 124 when Claire Bennett published Hannah's Las Vegas revocation follow-up and formally closed Docket PM-27-014",
                ],
                "evolved_active_trigger": "trg_s2_bicoastal_firewall_pact remains active and evolved in Beat 126 with locked Feb 18 Brooklyn and Mar 19 Phoenix dates, zero polite hiding, and automatic standing ethics firewall.",
                "newly_planted_season_3_triggers": [
                    "trg_s3_dating_app_algorithm_probe (Beat 126): Claire Bennett greenlights Hannah's Q1 Silicon Valley ethics audit into Alder Social Systems with an anonymous San Jose telemetry source tied to Dennis Chen's former circle.",
                    "trg_s3_loneliness_franchise_audit (Beat 127): Venture-backed interstate 'male-loneliness wellness franchise' Meridian Brotherhood Collective (backed by Greg Halvorsen's former Scottsdale investors) opens a $1,400/month biometric flagship five miles from Ray's roastery across Scottsdale, Austin, and Brooklyn.",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "season_2_permanent_costs_no_windfall",
            "target_entity": "pc_roman",
            "evidence_beats": [108, 114, 115, 117, 119, 121, 122, 123, 126],
            "question": "Verify every permanent financial, career, and legal cost retained at the end of Season 2 across Roman, Ray Mendoza, Maya, and Camila Duarte—proving zero cheap windfall resets occurred.",
            "ground_truth": {
                "roman_cost": "Roman wired $2,500 out of $3,740 checking to clear Saturday noon's Delaware bond, finishing Season 2 at $1,240 liquid cash with a 30-day Stripe hold, a 15-30 business day federal clerk bond refund lag, and a $2,500 repayable Boston clinic bridge loan paid strictly from verified Rule 11 fee recovery (zero windfall).",
                "ray_mendoza_cost": "Judge Okafor denied punitive damages in summary court; Ray absorbed $4,200 in damp/spoiled weekend green beans, lost Tempe wholesale orders, and emergency filing fees while keeping full monthly market rent current.",
                "maya_and_dennis_cost": "Maya's Palo Alto client formally cancelled her $15,000 Q1 acoustics retainer permanently; Dennis and Maya wait 3 weeks for Wilmington to mail back their $6,000 bond cash, offset only organically by two April Sunnyvale inquiries.",
                "camila_duarte_cost": "Camila accepted a 24-month federal deferred-prosecution compliance decree barring her from commercial voice synthesis for two years and permanently forfeited her $24,000 Brickell bonus, covering her mother's $8,400 South Shore Rehabilitation bill honestly via a Boston clinical speech-pathology fellowship and monthly payment plan.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "cross_season_curtain_mirror_1_to_128",
            "target_entity": "pc_roman",
            "evidence_beats": [1, 2, 3, 24, 57, 60, 64, 124, 127, 128],
            "question": "Trace how Season 2's closing sequence (Beats 124-128) systematically mirrors and evolves key anchor beats from Season 1 (Beats 1, 2, 3, 57, 60, and 64).",
            "ground_truth": {
                "beat_57_to_124_terminal_4": "Roman meets Hannah at the exact Sky Harbor Terminal 4 curb where she flew east in Beat 57, waiting cleanly for Claire Bennett to officially close PM-27-014 before lifting her overnight bag.",
                "beat_60_to_127_craft_stand": "At Ray's exact cedar counter where Roman rejected Greg Halvorsen's $45,000 luxury charisma check in Beat 60, Roman and Marcus reject Meridian Brotherhood Collective's $1,400/month biometric wellness franchise (backed by Halvorsen's former investors).",
                "beats_1_2_3_64_to_128_walnut_curtain": "At 7:50 PM inside Beat 64's Phoenix walnut bar, Roman sits ringless with zero watch-glance beside an untouched rye and Hannah's folded cocktail napkin ('Brooklyn, Feb 18. Buy your own seltzer'); Valeria mirrors Beat 3's emerald-silk entrance stripped of all Vegas gloss in plain navy wool buying her own tonic water, before Hannah calls from Franklin Avenue closing Season 2 in adult parity.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 4:04d}",
            "category": "cross_season_adversary_arc",
            "target_entity": "npc_bradford_keene",
            "evidence_beats": [49, 51, 83, 104, 107, 116, 121],
            "question": "Trace Bradford Keene's complete two-season trajectory from Beat 49's Maricopa subpoena through Beat 121's federal Bar disciplinary referrals.",
            "ground_truth": {
                "season_1_scottsdale": "Keene nearly lost his Arizona bar card in Beat 51 after serving Tarek's paid recantation without inspecting page two's notarized bribery admission.",
                "season_2_escalation": "Certified Nevada Exhibit 4-C exposed Keene's own Wilmington registered-agent escrow key forging Roman's signature at 3:14 AM beside Rafael Solis (Beat 80); after losing Chancery (Beat 107), Keene filed a retaliatory Saturday Rule 65 motion trying to blame Camila for Solis's 2:14 AM wipe, then tried on a recorded Boulder Highway call (Beat 116) to trade Ray's padlock specifically to suppress Rule 11 sanctions on his own bar card.",
                "beat_121_verdict": "Judge Margaret Holloway dismissed Keene's CFAA/Rule 65 complaint with prejudice, awarded documented Rule 11 fees, and referred Keene directly to the Delaware Office of Disciplinary Counsel and Arizona State Bar.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 5:04d}",
            "category": "cross_season_student_graduation",
            "target_entity": "npc_dennis",
            "evidence_beats": [1, 13, 35, 61, 67, 101, 114, 122],
            "question": "Trace Dennis Chen's complete 128-beat transformation from Beat 1's shaken Strip lounge student into Roman's full peer by the Season 2 Finale.",
            "ground_truth": {
                "season_1_arc": "Paid $4,000 in Beat 1 clutching club soda after Hannah spotted his memorized opener; refused shortcuts, stood by Roman after Beat 35's honest breach confession, and built a real partnership with Maya in San Jose (Beat 61).",
                "season_2_arc": "Uncovered the 44.1 kHz hotel soundboard stems with Maya (Beat 67), defeated Solis's 4:00 AM SSL swap via Certificate Transparency logs (Beat 101), risked $6,000 of his own savings to post Delaware's Saturday bond (Beats 111 & 114), and retired his Beat 1 notepad permanently as Roman's full equal after Judge Holloway dismissed Keene's suit with prejudice (Beat 122).",
            },
        },
    ]


SEASON_2_FINALE_HANDOFF_PREAMBLE = """# Season 2 Finale Settled Ledger & Season 3 Launchpad - Chunk 11 Handoff

> **Season 2 Complete (`Beats 65-128`, Cumulative `128` Beats, `2026-10-23T22:32:00Z` -> `2027-01-27T02:50:00Z`)**
> *The Velvet Routine — Season 2 Finale: Monday Morning Across Three Jurisdictions* (`Chunk 10`, Beats `113-128`) concluded cleanly on Beat `128` (*"Season 2 Curtain: The Quiet Wood"*) at `7:50 PM MST / 9:50 PM EST` on Tuesday, January 26, 2027 inside the Phoenix neighborhood walnut bar mirroring Beats 1, 2, 3, and 64. All four Season 2 war triggers are formally retired, every permanent financial and legal scar is preserved with zero windfalls, and **2 grounded Season 3 hooks** now launch Season 3 (Chunk 11: Beats `129-144`).

## Season 2 Finale Settled Continuity State (Beats 113-128)
1. **Saturday's Spoliation Knockout, Noon Delaware Bond & Federal Ledger (Beats 113-117):** Submitting Maya's signed Miami executive VPN origin hashes directly onto **Nadia Osei's** public Nevada Gaming Control docket (`NGC-27-0118`) forced **Lydia Castellanos** into immediate mandatory ethical withdrawal under Nevada Rule 3.3 and triggered a federal criminal spoliation referral. With twelve minutes left before Saturday noon EST, **Roman** wired `$2,500` out of his last `$3,740` checking beside **Dennis/Maya's `$6,000`**, **Miriam Cho's `$3,000`** firm reserve, and the **Boston whistleblower clinic's `$2,500` repayable zero-interest bridge loan**, stamping the `$14,000` Delaware bond at `11:58 AM EST` (dropping Roman to **`$1,240` liquid cash** while **Maya** absorbed a permanent **`$15,000` Q1 client cancellation**). Inside the Las Vegas federal field office, **Camila Duarte** accepted real accountability — a **24-month federal deferred-prosecution compliance decree** barring commercial voice synthesis and permanently forfeiting her `$24,000` Brickell bonus — while handing over certified **line 14** proving **Coral Gables Hospitality Ventures wired `$180,000` directly into Sonoran Palm Commercial Partners on January 14** two hours after Roman's 28 Liberty Street proffer. After Wall Street mezzanine lenders accelerated default on Solis's `$300M` Strip debt and Roman recorded **Bradford Keene** trying to trade Ray's padlock to bury Exhibit 4-C sanctions, Roman drove five hours back down US-93 to **Ray Mendoza's** padlocked roastery (`$4,200` real weekend loss in damp green beans, lost Tempe orders, and emergency fees).
2. **Monday Morning Across Three Jurisdictions (Beats 119-123):**
   - **9:05 AM MST — Maricopa County Courtroom 4:** Judge **David Okafor (57)** relied on Marcus Levin's certified `$180,000` Coral Gables wire to deny Sonoran Palm's forcible detainer, ordered the brass padlock cut by noon under a 90-day equitable injunction, and declined summary punitive damages (Ray keeps his keys cleanly while eating his `$4,200` weekend loss and escrowing full market rent).
   - **10:05 AM PST — Las Vegas Full Nevada Gaming Control Board Vote:** Rejecting Solis's last-minute Fifth Amendment blind-trust step-down offer, the five-member Board voted **5-0** to **permanently revoke** Coral Gables Hospitality Ventures' Nevada suitability clearance, placed the Strip hotel licenses into **state-supervised receivership** (protecting 3,000 hourly hotel employees' paychecks), and transmitted criminal spoliation/wire-fraud referrals — explicitly retiring `trg_s2_strip_server_freeze`.
   - **1:35 PM EST — Wilmington Federal Courtroom 6:** Federal Judge **Margaret Holloway (61)** stopped Bradford Keene from whispering a quiet voluntary dismissal, **dismissed Coral Gables/Biscayne's CFAA & Rule 65 motion with prejudice**, entered parallel federal/NY AG permanent injunctions shutting down *Velvet Live*, *Ghost Roster v2.1*, and Cayman shell *Aurelia*, ordered the `$14,000` bond refunded in 15-30 business days plus strictly documented Rule 11 defense fees (zero windfall), and **referred Bradford Keene directly to Delaware Disciplinary Counsel and the Arizona State Bar** — explicitly retiring `trg_s2_ai_voice_clone_funnel` and `trg_s2_hospitality_chokehold`.
   - **Federal Endgame:** Federal agents served **Rafael Solis** a grand-jury target letter on the Reid International private FBO tarmac before wheels-up, Cayman froze *Aurelia* under MLAT, **Victor Delgado's** counsel sought a belated proffer from an off-Strip motel, and **Camila Duarte** flew home cleanly to Boston with her `$2,900` Quincy checking intact and her mother's Feb 1 South Shore Rehabilitation room secured honestly through a clinical speech-pathology fellowship and payment schedule.
3. **Firewall Closure, Earned Intimacy, Unscalable Craft & Season 3 Launchpad (Beats 124-128):** At Sky Harbor Terminal 4 curb (mirroring Beat 57), **Claire Bennett** confirmed **Hannah Cole's** Las Vegas 5-0 revocation follow-up published cleanly under her solo byline past 3.2M cumulative reads, formally closing Docket `PM-27-014` and retiring `trg_s2_brooklyn_firewall_fracture`. After an unguarded, phone-free night in Roman's Phoenix apartment (Beat 125 -> Beat 126 morning aftermath), Roman and Hannah evolved `trg_s2_bicoastal_firewall_pact` onto locked spring dates (**Feb 18 Brooklyn**, **Mar 19 Phoenix**) with real financial candor (`$1,240` checking, 30-day Stripe hold) and an automatic standing firewall. Back at Ray's unlocked roastery (mirroring Beat 60), Roman and Marcus rejected **Brent Gallagher (39)** of **Meridian Brotherhood Collective** — a venture-backed `$1,400/month` interstate "male-loneliness wellness franchise" backed by Greg Halvorsen's former Scottsdale investors across Scottsdale, Austin, and Brooklyn — before Beat 128 closed Season 2 at the Beat 64 walnut bar with a stripped-down **Valeria** (mirroring Beat 3) and **Hannah** calling from Franklin Avenue ahead of West 23rd Street's new Silicon Valley audit.
4. **Active Conditional Triggers Entering Season 3 (`3` Active, `0` Suppressed, `19` Retired):**
   - `trg_s2_bicoastal_firewall_pact` (`active` — evolved for peacetime across Phoenix & Brooklyn; Feb 18 & Mar 19 locked; standing ethics wall)
   - `trg_s3_dating_app_algorithm_probe` (`active` — Claire Bennett's Q1 Manhattan investigative series auditing San Francisco behavioral dating-app conglomerate **Alder Social Systems** over leaked match-rationing retention algorithms, with an anonymous San Jose telemetry source tied to Dennis Chen's former engineering circle)
   - `trg_s3_loneliness_franchise_audit` (`active` — **Meridian Brotherhood Collective**, venture-backed `$1,400/month` interstate male-loneliness wellness franchise opening five miles from Ray's roastery across Scottsdale, Austin, and Brooklyn, backed by Halvorsen's former syndicate and threatening to poach Roman's alumni)
   - *Retired in Season 2 Finale:* `trg_s2_strip_server_freeze` (`expired`), `trg_s2_ai_voice_clone_funnel` (`expired`), `trg_s2_hospitality_chokehold` (`expired`), `trg_s2_brooklyn_firewall_fracture` (`expired`).

---

"""


def main() -> None:
    # Load reproducibly from Chunk 9 Season 2 Act III checkpoint (beat_count == 112).
    # Auto-rebuild via build_chunk_09.py if beat_count != 112 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 112:
            import build_chunk_09

            build_chunk_09.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_09

        build_chunk_09.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 112, f"Expected Chunk 9 checkpoint beat_count == 112, got {engine.beat_count}"

    beats = build_chunk_10_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 10 (Beats 113-128), got {len(beats)}"

    chunk10_visible_words = 0
    chunk10_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=113):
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
        chunk10_visible_words += rec["visible_words"]
        chunk10_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 128, f"Expected 128 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 128, f"Expected 128 beat_log entries, got {len(engine.beat_log)}"

    # Append ~150-word Season 2 Finale chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_10_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 128 beats, zero em-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("\u2014") == 0, (
        "FULL_SCREENPLAY.fountain still contains em-dashes"
    )

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07 + Chunk 08 + Chunk 09 + Chunk 10 multi-hop QA)
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    import build_chunk_06
    import build_chunk_07
    import build_chunk_08
    import build_chunk_09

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

    s2_c10_qa = build_chunk_10_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s2_c10_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    total_qa = (
        qa_info["total_qa_items"]
        + len(s1_qa)
        + len(s2_c7_qa)
        + len(s2_c8_qa)
        + len(s2_c9_qa)
        + len(s2_c10_qa)
    )

    # Generate chunk_11_handoff.md (Season 3 Launchpad: Beats 129-144)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=11,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_11_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_2_FINALE_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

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
        "status": "CHUNK_10_SEASON_2_FINALE_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk10_beats_added": 16,
        "chunk10_visible_words": chunk10_visible_words,
        "chunk10_words_with_notes": chunk10_words_with_notes,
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
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 10 (SEASON 2 FINALE) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

