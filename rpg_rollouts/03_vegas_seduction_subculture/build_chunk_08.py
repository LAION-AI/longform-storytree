#!/usr/bin/env python3
"""Build & Validate Chunk 8 - Season 2 Act II: 'Ghost Roster & Prior Restraint' (Beats 81-96) of 'The Velvet Routine'.

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 7 Season 2 Act I checkpoint (beat_count == 80)
- Auto-rebuilds via build_chunk_07.py if beat_count != 80 for 100% deterministic reproducibility
- Advances 16 sequential Season 2 Act II beats (Beats 81-96, Jan 14 - Jan 19, 2027)
- Validates EVERY beat via validate_beat() asserting 0 errors, 0 warnings, 350-500 visible words,
  true dialogue ratio >= 0.80, 0 em-dashes, 0 cliches, 0 rolling tics, 0 promptonyms, 0 PERMA
- Collides all 4 active Season 2 triggers live and plants 2 intricate new conditional triggers:
  `trg_s2_byline_victim_paradox` (Beat 82) and `trg_s2_hospitality_chokehold` (Beat 91)
- Introduces grounded adult figures Marcus Levin (46, NY AG Internet Bureau Chief) and
  Rafael Solis (54, Chairman of Coral Gables Hospitality Ventures)
- Weaves concrete Season 1 callbacks (Bradford Keene & Tarek's Beat 49-51 page-two trap,
  Valeria & NGC-26-4092 Beats 17-19/58, Dennis & Maya San Jose Beats 1/27/35/61,
  Ray Mendoza & Halvorsen $45k refusal Beat 60, Claire Bennett probation shadow Beat 21)
- Includes 1 earned consensual adult sensual sequence (Beat 90, 50% soft-erotic literary prose /
  50% crisp HBO fade-to-black) cutting directly into Beat 91 dawn psychological reckoning
- Delivers a costly Season 2 Midpoint Reversal & Cliffhanger (Beats 91-96)
- Appends ~140-word Chunk 08 chronicle summary to engine.arc_summaries
- Saves world_state.json & beats.jsonl (96 cumulative beats)
- Regenerates FULL_SCREENPLAY.fountain (all 96 beats, 0 em-dashes), benchmark_qa.jsonl (auto +
  Season 1 + Chunk 07 + Chunk 08 multi-hop/trigger-collision/distant-callback QA), and
  chunk_09_handoff.md (Beats 97-112)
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


def build_chunk_08_beats() -> list[tuple[str, dict[str, Any]]]:
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 81: Hook / Immediate Payoff - The Glass Doors
    # (Thu Jan 14, 2027, 2:02 PM EST / 19:02 UTC - NY AG Proffer Room, 28 Liberty St)
    # =========================================================================
    p81 = (
        "Twelve minutes later at 2:02 PM EST, I lock my phone face-down without replying a single word to Hannah's text and walk straight through the glass security doors beside Miriam Cho and Camila Duarte into a fluorescent windowless proffer room on the twentieth floor of 28 Liberty Street. "
        "Internet Bureau Chief Marcus Levin (forty-six, rolled white cuffs, reading glasses pushed halfway down his nose) sits across the scarred oak table beside an active stenographic recorder and an unsealed yellow legal pad. "
        "I lay certified Nevada Exhibit 4-C squarely beside Camila's encrypted drive, disclose my personal conflict upfront without hedging, and demand official AG victim notice so I never breach Claire Bennett's firewall: "
        "\"Before Ms. Duarte unlocks that drive, Mr. Levin, put one disclosure clean on your proffer tape. "
        "Line four of Rafael Solis's Ghost Roster deck lists forty hours of scraped audio belonging to Pacific Monthly reporter Hannah Cole, who is also someone I care about personally and who operates under a strict Manhattan conflict firewall. "
        "Biscayne just served her magazine an emergency Delaware prior-restraint motion, so I am not calling her or leaking one page from this room. "
        "Sign Camila's proffer immunity before five o'clock, verify these SHA-256 hashes against Evan Prieto's receipts, and have your office deliver formal victim notice directly to Pacific Monthly counsel Arthur Glick this afternoon.\""
    )
    s81 = "\n".join([
        "INT. NY AG PROFFER ROOM, 28 LIBERTY STREET - AFTERNOON",
        "",
        "Fluorescent light hums above an oak table. MARCUS LEVIN, 46, studies certified Exhibit 4-C beside CAMILA DUARTE's steel drive and MIRIAM CHO's binder.",
        "",
        "ROMAN",
        f"Before Ms. Duarte unlocks that drive, Mr. Levin, put one disclosure clean on your proffer tape. Line four of Rafael Solis's Ghost Roster deck lists forty hours of scraped audio belonging to Pacific Monthly reporter Hannah Cole, who is also someone I care about personally and who operates under a strict Manhattan conflict firewall. Biscayne just served her magazine an emergency Delaware prior-restraint motion, so I am not calling her or leaking one page from this room. Sign Camila's proffer immunity before five o'clock, verify these SHA-256 hashes against Evan Prieto's receipts, and have your office deliver formal victim notice directly to Pacific Monthly counsel Arthur Glick this afternoon. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'ny_ag_proffer_room', 'emotional': 'razor_pre_proffer_focus -> disciplined_institutional_resolve'}, 'Roman honors Claire firewall cleanly by routing Ghost Roster disclosure strictly through NY AG victim notice')}",
        "",
        "Levin signs Camila's narrow proffer letter and slides it across the oak.",
        "",
        "MARCUS LEVIN",
        f"Your immunity covers state criminal and consumer-enforcement testimony, Ms. Duarte, not private Delaware contract claims. And let us be blunt since you like cards on the table: sending an anonymous hash to West Twenty-Third Street at nine-thirty this morning burned half my investigative surprise for cheap press insurance. Put the drive in my deputy's reader now before I reconsider how generous New York feels today. {sc('M', 'person_or_agent', 'npc_marcus_levin', 50, {'location': 'ny_ag_proffer_room', 'age': 46, 'role': 'ny_ag_internet_bureau_chief', 'emotional': 'clinical_prosecutor_control -> irritated_blunt_authority'}, 'Marcus Levin signs narrow proffer immunity while rebuking Camila Duarte for her 9:30 AM press tip')}",
        "",
        "Camila plugs the drive into the court clerk's isolated terminal without blinking.",
        "",
        "CAMILA DUARTE",
        f"Every SHA-256 checksum matches the raw November 2023 Rio board stems and Mr. Prieto's billing logs, Mr. Levin. Look at directory four: forty hours of Hannah Cole's public podcast panels fed into an unlicensed female voice model scheduled for February beta. You can scold my insurance policy all afternoon, Chief, as long as your preservation fax hits Wilmington before my five o'clock four-hundred-thousand-dollar deadline. {sc('W', 'object', 'obj_sha256_training_manifest', 75, {'spatial_location': 'ny_ag_28_liberty_evidence_vault', 'functional_or_digital_state': 'verified_under_written_ny_ag_proffer_immunity_linking_rio_stems_and_40_hours_of_hannah_cole_audio'}, 'Camila delivers verified SHA-256 training manifest and Ghost Roster v2.1 into NY AG custody')}",
        "",
        "MIRIAM CHO",
        f"And look at certified Nevada Exhibit Four-C right beside those hashes, Marcus. Bradford Keene's Delaware escrow key executed a three-fourteen a.m. forgery countersigned by Coral Gables Hospitality Ventures chair Rafael Solis. Fax formal victim notice to Arthur Glick at Pacific Monthly right now, and Delaware's emergency prior-restraint motion collapses in open court. {sc('N', 'rule_or_effect', 'trg_s2_synthetic_consent_trap', 50, {'activation_status': 'firing', 'intensity_level': 'ny_ag_proffer_and_certified_exhibit_4c_fracture_biscayne_schedule_c_waiver_shield'}, 'NY AG proffer immunity and certified Exhibit 4-C break Biscayne 5 PM clawback leverage', trigger_id='trg_s2_synthetic_consent_trap', targets=['pc_roman', 'npc_miriam_cho', 'npc_delgado', 'npc_camila_duarte'])}",
        "",
        "Levin pulls his desk handset off the hook, eyeing Roman sharply.",
        "",
        "MARCUS LEVIN",
        f"Stay out of West Twenty-Third Street until Arthur Glick summons your counsel formally, Mr. Halek. I am calling Pacific Monthly's general counsel in two minutes. {sc('M', 'person_or_agent', 'npc_camila_duarte', 25, {'location': 'ny_ag_proffer_room', 'emotional': 'cool_unflinching_readiness -> taut_partial_relief'}, 'Camila secures written state proffer immunity though civil Delaware exposure remains live')}",
    ])
    b81 = {
        "turn_metadata": {
            "beat_id": 81,
            "scene_title": "The Glass Doors",
            "location_id": "loc_ny_ag_proffer_room",
            "in_world_timestamp": "2027-01-14T19:02:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 | 2:02 PM EST (19:02 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "12 minutes",
            "calendar_check": "Advances monotonically +12m from Beat 80 (2027-01-14T18:50:00Z) to 2027-01-14T19:02:00Z (2:02 PM EST).",
            "why_cut_here": "Pays off the Beat 80 cliffhanger immediately with disciplined institutional execution: Roman refuses to breach the firewall privately, Camila locks state proffer immunity before 5 PM, and Marcus Levin initiates official victim notice to Arthur Glick.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Miriam want NY AG Chief Marcus Levin to grant Camila proffer immunity and notify Pacific Monthly General Counsel Arthur Glick officially; Levin wants verifiable hashes without press interference.",
                    "what_if_they_fail": "Camila gets crushed by Biscayne's 5 PM $400k Delaware clawback and Hannah enters Delaware prior-restraint court completely blind to Ghost Roster v2.1.",
                    "why_now": "2:02 PM EST, less than three hours before Biscayne's 5:00 PM Wilmington ultimatum.",
                },
                "value_charge_flip": "criminal/regulatory leverage: + (Camila immunity & official AG notice locked), but Camila's civil Delaware exposure remains unshielded",
                "active_opposition_and_clock": "Biscayne's 5:00 PM $400k Delaware clawback deadline; emergency prior-restraint docket moving in Wilmington.",
                "someone_behaves_badly": "Marcus Levin snaps harshly at Camila Duarte over her 9:30 AM anonymous press tip and explicitly refuses to shield her from private Delaware contract litigation.",
            },
            "core_problem": "IS: Roman knows Rafael Solis scraped 40 hours of Hannah's own voice while trying to gag her magazine, yet calling her privately violates Claire's Witness-Privilege Split. SHOULD: Official AG victim notice delivers the truth to West 23rd Street cleanly without contaminating PM-27-014.",
            "pressure_and_dilemma": "Trust a sharp, unsentimental NY AG bureaucrat to route the bombshell cleanly to Arthur Glick while leaving Camila exposed to private Delaware civil retaliation.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Camila uploads cryptographic SHA-256 proof of both Roman's Rio stems and Hannah's 40 hours of scraped audio into NY AG custody.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman holds his daylight vow strictly, disclosing the personal tie on the AG tape instead of sending Hannah a private text.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Routing notice through Levin to Arthur Glick preserves the firewall technically, yet forces an explosive West 23rd Street collision within two hours.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Certified Exhibit 4-C plus Camila's verified SHA-256 manifest shatter Biscayne's Schedule C defense under the AG consumer-fraud exception.",
                },
            ],
            "who_knows_what": {
                "npc_marcus_levin": {
                    "knows": ["Camila Duarte delivered verified SHA-256 hashes linking 2023 Rio stems and 40 hours of Hannah Cole's audio to Biscayne", "Certified Exhibit 4-C ties Bradford Keene's Delaware escrow key and Rafael Solis to the 3:14 AM forged signature", "Roman disclosed a personal tie to Hannah Cole and refused to break her firewall"],
                    "falsely_believes": ["Serving formal NY AG preservation notice on Wilmington will force Coral Gables Hospitality Ventures to negotiate quietly"],
                    "hides": ["Sharp annoyance that Camila tipped Pacific Monthly before walking into 28 Liberty Street"],
                    "must_not_know": ["Private details of Roman and Hannah's Crown Heights weekend or Dennis's San Jose workstation details"],
                    "nested_tom": ["Levin believes Miriam Cho knows his proffer letter cannot stop Rafael Solis from filing private Delaware civil retaliation."],
                },
                "npc_camila_duarte": {
                    "knows": ["She holds written NY AG criminal/regulatory proffer immunity", "Levin explicitly excluded private Delaware contract protection"],
                    "falsely_believes": ["The NY AG preservation fax will scare Rafael Solis off suing her personally"],
                    "hides": ["Cold tightness in her shoulders realizing Solis still controls her unpaid $24,000 bonus and Boston consulting trail"],
                    "must_not_know": ["About Roman's prior Vegas history with Bradford Keene in Season 1"],
                    "nested_tom": ["Camila believes Levin thinks she leaked to the press out of vanity rather than self-preservation."],
                },
            },
            "cause_and_effect": "Beat 80 lobby bombshells -> Because Roman walks straight into 28 Liberty Street without calling Hannah privately, Levin grants Camila state proffer immunity and places an official victim-notice call straight to Pacific Monthly counsel Arthur Glick -> Triggers an emergency formal meeting on West 23rd Street.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcus_levin",
                    "obvious_cliche_reaction": "Applaud Camila as a heroic whistleblower and promise total federal protection immediately.",
                    "original_chosen_reaction": "Sign strictly narrow state proffer immunity, scold her bluntly for burning half his investigative surprise on a press tip, and explicitly carve out private civil suits.",
                    "new_light_reframe": "Grounds the NY AG in realistic prosecutorial self-interest while leaving real civil jeopardy open for Act II's midpoint.",
                    "voice_fingerprint_check": "Dry Lower Manhattan prosecutor precision ('cheap press insurance', 'private Delaware contract claims', 'isolated terminal').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Keeping his phone silent while knowing someone scraped forty hours of Hannah's laugh tests every protective reflex he has.",
                    "whole_life_pressure": "7:30 PM JFK-to-PHX economy flight almost certainly missed now, meaning an unplanned $310 change fee and another night at the $90 Chambers Street hotel.",
                    "sensory_perceptions": {
                        "sight": "Fluorescent glare reflecting off laminated Exhibit 4-C and the clerk's muted hash terminal.",
                        "hearing": "The low mechanical buzz of the stenographic drive and Levin's crisp pen stroke.",
                        "touch_and_kinesthetics": "Cool oak table edge steady beneath his forearms.",
                        "smell": "Dusty government radiator air and bitter break-room coffee.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 42 joining Arthur Glick's recorded counsel bridge strictly as an independent witness to protect Hannah's wall."],
                    "emotions": {
                        "surface_emotion": "disciplined_institutional_resolve",
                        "hidden_underlying_emotion": "cold_fury_at_rafael_solis_tempered_by_iron_restraint",
                    },
                    "needs": ["Get formal AG victim notice onto Arthur Glick's desk before Delaware Chancery rules on prior restraint"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_marcus_levin",
                    "entity_type": "human",
                    "unconscious_effects": "Institutional irritation at press leaks clashing with genuine prosecutorial appetite seeing a hospitality billionaire's signature on a forged waiver.",
                    "whole_life_pressure": "4:00 PM budget briefing with the Deputy AG; missed his daughter's dentist confirmation call.",
                    "sensory_perceptions": {
                        "sight": "Red Nevada certification seal beside Camila's scrolling SHA-256 terminal output.",
                        "hearing": "Click of the clerk's verification chime confirming hash match.",
                        "touch_and_kinesthetics": "Heavy office handset solid in his right hand.",
                        "smell": "Stale paper folders and ozone.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": ["Watching a crypto founder slip an emergency freeze in 2024 because a witness tipped a reporter six hours early."],
                    "emotions": {
                        "surface_emotion": "irritated_blunt_authority",
                        "hidden_underlying_emotion": "sharp_prosecutorial_satisfaction_at_catching_coral_gables_cold",
                    },
                    "needs": ["Lock the evidence chain cleanly and notify Arthur Glick before Wilmington rules"],
                    "intentions": "Call Pacific Monthly General Counsel Arthur Glick immediately.",
                    "internal_monologue": "Camila Duarte is too clever by half, tipping West Twenty-Third Street before walking in here. Still, Rafael Solis's signature on a three-fourteen a.m. Nevada waiver is gold. Let's call Arthur Glick.",
                },
                {
                    "character_id": "npc_camila_duarte",
                    "entity_type": "human",
                    "unconscious_effects": "Analytical relief over criminal immunity shadowed immediately by Levin's cold carve-out on private civil claims.",
                    "whole_life_pressure": "Three hours until 5:00 PM Wilmington deadline; $24,000 quarterly bonus still unpaid in Brickell payroll.",
                    "sensory_perceptions": {
                        "sight": "Her SHA-256 directory lines scrolling clean green across the state clerk's monitor.",
                        "hearing": "Levin's brusque reprimand echoing off bare cinderblock.",
                        "touch_and_kinesthetics": "Crisp signed proffer sheet folded once inside her blazer pocket.",
                        "smell": "Cold paper and wool.",
                        "taste": "Flat water.",
                    },
                    "triggered_memories": ["Reading the liquidation email when Biscayne bought her Boston speech-therapy startup out of Chapter 11."],
                    "emotions": {
                        "surface_emotion": "taut_partial_relief",
                        "hidden_underlying_emotion": "sharp_awareness_that_rafael_solis_still_has_civil_teeth",
                    },
                    "needs": ["Watch Levin's preservation fax hit Wilmington before 5:00 PM"],
                    "intentions": "Complete hash sign-off cleanly without giving Levin another inch of attitude.",
                    "internal_monologue": "Criminal shield signed. Civil exposure still wide open. Solis won't swallow this without biting back through Delaware.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "High-wire journalistic focus battling Delaware prior-restraint papers on West 23rd Street.",
                    "whole_life_pressure": "4:30 PM First Amendment opposition filing deadline; cold untouched lunch beside her keyboard.",
                    "sensory_perceptions": {
                        "sight": "Arthur Glick freezing mid-sentence as his desk line flashes 'NY Office of the Attorney General.'",
                        "hearing": "Claire Bennett closing the glass conference door sharply.",
                        "touch_and_kinesthetics": "Pen cap clicking steady against her thumb.",
                        "smell": "Printer toner and strong black tea.",
                        "taste": "Cold seltzer.",
                    },
                    "triggered_memories": ["Beat 42 waiting for Arthur Glick to read Bradford Keene's Maricopa subpoena."],
                    "emotions": {
                        "surface_emotion": "razor_first_amendment_defiance",
                        "hidden_underlying_emotion": "sudden_electric_chill_seeing_ny_ag_on_glick_caller_id",
                    },
                    "needs": ["Hear what Marcus Levin just called Arthur Glick about"],
                    "intentions": "Step straight into Glick's office beside Claire.",
                    "internal_monologue": "The NY AG Internet Bureau doesn't cold-call Arthur Glick at two-fifteen unless something just detonated.",
                    "offscreen_activity": "Steps into Arthur Glick's office with Claire Bennett as Marcus Levin delivers formal victim notice on Ghost Roster Beta v2.1.",
                },
            ],
        },
        "screenplay_beat": {"script": s81},
        "player_handoff": {
            "active_dilemma": "Marcus Levin verified the hashes and formally notified Pacific Monthly General Counsel Arthur Glick, who immediately summoned Miriam Cho and you to West 23rd Street Conference Room B on the record for 4:15 PM.",
            "prompt": "Walk into Pacific Monthly Conference Room B at 4:15 PM EST beside Miriam Cho across from Claire Bennett, Arthur Glick, and Hannah Cole as Glick plays a twelve-second NY AG sample of Ghost Roster Beta v2.1 using Hannah's own scraped voice.",
        },
    }
    beats.append((p81, b81))

    # =========================================================================
    # BEAT 82: Pinch Point & Trigger Plant #1 - Forty Hours of Her Own Voice
    # (Thu Jan 14, 2027, 4:15 PM EST / 21:15 UTC - Pacific Monthly Conf Room B)
    # (PLANTS NEW TRIGGER: trg_s2_byline_victim_paradox)
    # =========================================================================
    p82 = (
        "Two hours and thirteen minutes later at 4:15 PM EST, Miriam Cho and I sit formally across the polished mahogany table inside Pacific Monthly's glass Conference Room B while two red recording lights glow between us and Claire Bennett, Arthur Glick, and Hannah Cole. "
        "Arthur Glick taps a laptop spacebar, and twelve eerie seconds of synthetic audio fill the room: a smooth artificial voice wearing Hannah's exact dry cadence and clipped laugh, coaching a paying subscriber on how to bypass a woman's skepticism at a hotel bar. "
        "Hannah does not flinch or look away from the speaker. I keep my hands flat on the mahogany on Miriam's side of the table, refusing to soften the facts or cross her firewall: "
        "\"For the transcript, Ms. Bennett, I learned about directory four at one-fifty p.m. in the lobby of Twenty-Eight Liberty Street. "
        "I did not call Ms. Cole, text her, or send one byte across your wall. "
        "My attorney routed the verified SHA-256 hashes straight to Chief Levin so your general counsel received formal state victim notice ahead of Delaware's prior-restraint hearing. "
        "What Pacific Monthly does with that evidence, and whether Hannah stays on this byline or joins a claim, belongs strictly on your side of this table.\""
    )
    s82 = "\n".join([
        "INT. PACIFIC MONTHLY CONFERENCE ROOM B - LATE AFTERNOON",
        "",
        "Two red recorder lights glow across mahogany. A laptop plays twelve crisp seconds of synthetic audio mimicking HANNAH's dry laugh before ARTHUR GLICK hits pause.",
        "",
        "ROMAN",
        f"For the transcript, Ms. Bennett, I learned about directory four at one-fifty p.m. in the lobby of Twenty-Eight Liberty Street. I did not call Ms. Cole, text her, or send one byte across your wall. My attorney routed the verified SHA-256 hashes straight to Chief Levin so your general counsel received formal state victim notice ahead of Delaware's prior-restraint hearing. What Pacific Monthly does with that evidence, and whether Hannah stays on this byline or joins a claim, belongs strictly on your side of this table. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'manhattan_pacific_monthly_office', 'emotional': 'disciplined_institutional_resolve -> taut_guarded_restraint'}, 'Roman places his complete firewall compliance on the formal West 23rd St record')}",
        "",
        "CLAIRE BENNETT",
        f"Clean procedure, Mr. Halek. Which leaves us with a surgical problem, Hannah. Rafael Solis's Delaware shell scraped forty hours of your public panels to build a counterfeit version of you while simultaneously moving to gag this magazine. If you file a civil right-of-publicity claim beside Miriam Cho and Mr. Halek, you step off Docket PM-27-014 tonight. If you keep your lead byline, you waive personal civil damages until after publication, disclose the scraping transparently in print, and sign every affidavit strictly through Arthur Glick. {sc('N', 'rule_or_effect', 'trg_s2_byline_victim_paradox', 75, {'name': 'The Target-or-Reporter Razor', 'activation_status': 'active', 'condition': 'Because Rafael Solis scraped 40 hours of Hannah Cole public audio for Ghost Roster Beta v2.1 while fighting PM-27-014 in Delaware, Hannah can keep her Manhattan lead byline ONLY by waiving personal civil damages litigation alongside Roman and routing all legal declarations strictly through Pacific Monthly counsel Arthur Glick; joining Miriam Cho civil suit or coordinating privately with Roman triggers immediate removal from PM-27-014 and hands Delaware counsel an actual-malice vendetta motion.', 'exceptions': ['Allows Hannah to comply with mandatory NY AG subpoena testimony without forfeiting her byline', 'Expires once PM-27-014 clears legal lock and publishes'], 'hard_invariants': ['Hannah refuses to let Rafael Solis intimidate her off her own investigative byline', 'Claire Bennett refuses to compromise Pacific Monthly First Amendment armor for personal revenge'], 'intensity_driver': 'hannah_hears_12_second_synthetic_clone_of_her_own_laugh_and_chooses_byline_over_damages', 'cooldown_or_timer_hours': 96.0}, 'Claire formalizes the Target-or-Reporter Razor forcing Hannah to choose between personal civil standing and her Manhattan byline', trigger_id='trg_s2_byline_victim_paradox', targets=['npc_hannah', 'npc_claire', 'pc_roman'])}",
        "",
        "Hannah stares once at the silent speaker, then directly across the wood at Roman.",
        "",
        "HANNAH",
        f"Do not look at me like a wounded witness, Mr. Halek. Keep your sympathy on your lawyer's side of the mahogany. You sat on line four for two hours inside Liberty Street, and I know why you did it, and it still makes my skin crawl hearing a Miami software shell sell a plastic echo of my laugh to lonely men. {sc('M', 'person_or_agent', 'npc_hannah', 75, {'location': 'manhattan_pacific_monthly_office', 'emotional': 'aching_resolute_distance -> icily_stung_defiance', 'knowledge_gained': 'heard_12_second_ghost_roster_v2_1_clone_of_her_own_scraped_voice'}, 'Hannah reacts with sharp stung defiance after hearing her own synthetic voice clone in front of Claire and Roman')}",
        "",
        "Hannah turns smoothly to Claire Bennett, signing Glick's disclosure memo with one brisk stroke.",
        "",
        "HANNAH",
        f"I am waiving personal civil damages, Claire. I am not handing Rafael Solis a recusal headline so his lawyers can bury Docket PM-27-014 behind a vendetta claim. Disclose the forty hours right in paragraph three, let Arthur blow their Delaware prior-restraint motion off the calendar tomorrow morning, and keep my name on the masthead where I earned it. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'social_relational': 'waives_personal_civil_standing_to_retain_pm_27_014_lead_byline_under_claire_razor'}, 'Hannah chooses her Manhattan investigative byline over personal civil damages')}",
        "",
        "ARTHUR GLICK",
        f"Good. Ms. Cho, your client's record is spotless so far. Tomorrow morning at ten-thirty, Delaware Chancery hears emergency prior restraint, and their Wilmington counsel is going to swing hard at Ms. Cole's personal ties to Mr. Halek. Stay completely off West Twenty-Third Street until that gavel drops. {sc('M', 'person_or_agent', 'npc_claire', 25, {'emotional': 'measured_impressed_respect -> razor_institutional_command'}, 'Claire locks Hannah disclosure memo into PM-27-014 legal armor')}",
    ])
    b82 = {
        "turn_metadata": {
            "beat_id": 82,
            "scene_title": "Forty Hours of Her Own Voice",
            "location_id": "loc_manhattan_pacific_monthly_office",
            "in_world_timestamp": "2027-01-14T21:15:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 | 4:15 PM EST (21:15 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 13 minutes",
            "calendar_check": "Advances monotonically +2h13m from Beat 81 (2027-01-14T19:02:00Z) to 2027-01-14T21:15:00Z (4:15 PM EST).",
            "why_cut_here": "Collides `trg_s2_brooklyn_firewall_fracture` directly with Ghost Roster v2.1's theft of Hannah's own voice, planting intricate conditional trigger #1 (`trg_s2_byline_victim_paradox`) as Hannah chooses her craft over personal legal retaliation.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire Bennett demands Hannah choose cleanly between her Manhattan byline and personal civil standing; Hannah refuses both Roman's pity and Solis's intimidation.",
                    "what_if_they_fail": "Joining Roman's civil suit hands Delaware counsel an instant actual-malice/vendetta hook to kill PM-27-014.",
                    "why_now": "4:15 PM EST, eighteen hours before Delaware Chancery's Friday 10:30 AM emergency prior-restraint hearing.",
                },
                "value_charge_flip": "Hannah's journalistic standing: reporter -> personally violated target forced to sacrifice civil standing to save her byline",
                "active_opposition_and_clock": "Friday 10:30 AM Delaware Chancery prior-restraint teleconference; 5:00 PM Wilmington clawback deadline forty-five minutes away.",
                "someone_behaves_badly": "Stung by hearing a synthetic clone of her own laugh in a room full of lawyers, Hannah cuts Roman off sharply across the mahogany table ('Do not look at me like a wounded witness, Mr. Halek').",
            },
            "core_problem": "IS: Hannah's own voice was scraped into a predatory AI app by the very company trying to gag her magazine. SHOULD: She must sacrifice personal legal redress to preserve First Amendment armor for PM-27-014.",
            "pressure_and_dilemma": "Waive personal civil standing so Solis cannot call her a conflicted plaintiff, OR join Miriam Cho's lawsuit and surrender her earned Manhattan flagship byline.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Playing the 12-second audio clone makes the synthetic exploitation visceral inside West 23rd Street.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Neither adult asks the other to shrink their craft, even when the firewall hurts brutally in open room.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman passes Claire's formal audit cleanly, yet the two-hour silence stings Hannah raw across the table.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Official AG notice gives Arthur Glick certified Exhibit 4-C leverage for tomorrow's Chancery hearing.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Newly planted trigger locking Hannah into waiving personal damages to defend PM-27-014 from Delaware actual-malice attacks.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Biscayne scraped 40 hours of her own podcast/panel audio for Ghost Roster Beta v2.1", "Roman obeyed Claire's wall strictly and routed notice via NY AG", "She waived personal civil damages to hold PM-27-014"],
                    "falsely_believes": ["Winning tomorrow's Delaware prior-restraint hearing will prevent Solis from attacking her personal credibility directly"],
                    "hides": ["Genuine visceral revulsion hearing her own laugh mimicked by software in front of her boss"],
                    "must_not_know": ["About Bradford Keene's Season 1 Scottsdale panic link beyond the public AG notice, or Camila Duarte's exact identity"],
                    "nested_tom": ["Hannah believes Roman understands her sharp snap across the table was self-defense against feeling pitied in front of Claire."],
                },
                "npc_claire": {
                    "knows": ["Roman followed firewall protocol impeccably", "Hannah signed the civil-damages waiver without flinching", "NY AG confirmed Biscayne forged Schedule C and scraped Hannah's voice"],
                    "falsely_believes": ["Solis's Delaware lawyers will retreat once prior restraint fails Friday morning"],
                    "hides": ["Fierce protective pride watching Hannah refuse to fold in front of Arthur Glick"],
                    "must_not_know": ["That Roman and Hannah will meet privately off-docket after Friday's hearing"],
                    "nested_tom": ["Claire believes Arthur Glick can crush Delaware prior restraint cleanly now that NY AG notice is in hand."],
                },
                "npc_arthur_glick": {
                    "knows": ["NY AG confirmed Exhibit 4-C forgery and 40 hours of scraped audio of Hannah Cole", "Biscayne's Delaware counsel will still try to exploit Roman's personal ties to Hannah"],
                    "falsely_believes": ["The Vice Chancellor will dismiss Biscayne's discovery requests completely alongside prior restraint"],
                    "hides": ["Alert legal wariness regarding how much private opposition research a Miami hospitality chair can fund"],
                    "must_not_know": ["About Dennis Chen's San Jose workstation or Valeria's Nevada licensing calendar"],
                    "nested_tom": ["Glick believes Miriam Cho knows Wilmington's 5:00 PM deadline is about to trigger a nasty counter-move."],
                },
            },
            "cause_and_effect": "Beat 81 NY AG official notice -> Because Glick plays the 12-second Ghost Roster clone of Hannah's laugh live in Conference Room B, Claire enforces `trg_s2_byline_victim_paradox` and Hannah waives civil standing to protect her byline -> Sets up Friday's Delaware Chancery showdown while raising the emotional temperature between Roman and Hannah.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Break down crying over her stolen voice and let Roman comfort her across the table.",
                    "original_chosen_reaction": "Listen dry-eyed, snap crisply at Roman's protective look so Claire never sees weakness, and sign away civil damages in one stroke to keep her lead byline.",
                    "new_light_reframe": "Reinforces Hannah's fierce independence and gives `trg_s2_byline_victim_paradox` real teeth.",
                    "voice_fingerprint_check": "Sharp investigative grit ('plastic echo of my laugh', 'wounded witness', 'keep my name on the masthead').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing an artificial replica of Hannah's laugh makes his hands stay deliberately flat on the mahogany so he never gives Claire or Glick a single twitch to log.",
                    "whole_life_pressure": "Forty-five minutes to Biscayne's 5:00 PM Delaware clawback deadline; Miriam's office expecting a call from Wilmington counsel.",
                    "sensory_perceptions": {
                        "sight": "Hannah's steady pen gliding across Arthur Glick's waiver sheet under bright glass-room lights.",
                        "hearing": "The flat metallic echo of that twelve-second counterfeit laugh lingering in the quiet room.",
                        "touch_and_kinesthetics": "Cool lacquered mahogany under his motionless palms.",
                        "smell": "Lemon polish and hot coffee.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 74 surviving Hannah's impartial on-record questioning inside this exact Conference Room B."],
                    "emotions": {
                        "surface_emotion": "taut_guarded_restraint",
                        "hidden_underlying_emotion": "fierce_admiration_for_hannah_steel_paired_with_icy_resolve_against_solis",
                    },
                    "needs": ["Get back to Miriam Cho's office before 5:00 PM Wilmington deadline to confront Biscayne's counsel"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Violation of hearing her own private cadence sold as software bait triggers an immediate armor reflex against being pitied in front of Claire.",
                    "whole_life_pressure": "Drafting the transparent paragraph-three disclosure for PM-27-014 before Glick's 6:00 PM Delaware brief upload.",
                    "sensory_perceptions": {
                        "sight": "Roman's hands flat and disciplined on Miriam's side of the mahogany table.",
                        "hearing": "The scrape of Glick's chair sliding back as he seals the disclosure folder.",
                        "touch_and_kinesthetics": "Cold barrel of her felt-tip pen firm in her fingers.",
                        "smell": "Fresh toner and cold wool.",
                        "taste": "Metallic dryness.",
                    },
                    "triggered_memories": ["Beat 21 refusing to fold under Claire's hotel ultimatum."],
                    "emotions": {
                        "surface_emotion": "icily_stung_defiance",
                        "hidden_underlying_emotion": "raw_disgust_at_solis_and_aching_awareness_of_how_wide_the_mahogany_table_feels",
                    },
                    "needs": ["Crush Biscayne's Delaware prior-restraint brief tomorrow morning without surrendering one inch of her byline"],
                    "intentions": "Draft the sworn First Amendment affidavit with Arthur Glick immediately after Roman exits.",
                    "internal_monologue": "Forty hours of my own voice turned into a chatbot for guys who don't want to hear 'no.' I am not crying in front of Claire, and I am sure as hell not handing Rafael Solis my byline.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Institutional memory of prior-restraint fights sharpening her insistence on spotless conflict rules.",
                    "whole_life_pressure": "Board chair calling at 5:30 PM about Delaware litigation insurance costs.",
                    "sensory_perceptions": {
                        "sight": "Two steady adults holding a brutal boundary across six feet of wood.",
                        "hearing": "Hannah's crisp signature scratching ink onto Glick's memo.",
                        "touch_and_kinesthetics": "Gold watch clasp resting cold on her wrist.",
                        "smell": "Earl Grey tea.",
                        "taste": "Bergamot.",
                    },
                    "triggered_memories": ["Fighting a 2019 private-equity prior-restraint threat that nearly bankrupted her former desk."],
                    "emotions": {
                        "surface_emotion": "razor_institutional_command",
                        "hidden_underlying_emotion": "deep_respect_for_both_hannah_grit_and_roman_restraint",
                    },
                    "needs": ["Lock Glick's Delaware opposition brief cleanly before 6:00 PM"],
                    "intentions": "Escort Roman and Miriam out formally and prep for tomorrow's 10:30 AM hearing.",
                    "internal_monologue": "She didn't blink once. Neither did he. Now let's see what Coral Gables Hospitality Ventures looks like when Arthur reads Exhibit Four-C into a Delaware courtroom.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s82},
        "player_handoff": {
            "active_dilemma": "Hannah signed away civil damages to protect PM-27-014 under Claire's Target-or-Reporter Razor, leaving forty-five minutes until Biscayne's 5:00 PM Delaware clawback deadline.",
            "prompt": "Return to Miriam Cho's office at 5:05 PM EST as Bradford Keene himself dials onto the recorded line from Wilmington, and confront him with Exhibit 4-C's 3:14 AM escrow key alongside Season 1's Old Town Scottsdale notarized page-two trap.",
        },
    }
    beats.append((p82, b82))

    # =========================================================================
    # BEAT 83: Season 1 Distant Callback #1 - Five O'Clock in Wilmington
    # (Thu Jan 14, 2027, 5:05 PM EST / 22:05 UTC - Miriam Cho's Office)
    # =========================================================================
    p83 = (
        "Fifty minutes later at 5:05 PM EST, five minutes past Biscayne's clawback deadline, rain lashes Miriam Cho's sixth-floor Chambers Street glass as Bradford Keene dials onto her recorded speakerphone from Wilmington instead of Victor Delgado. "
        "Miriam emails two stamped PDFs straight into Keene's inbox live: Chief Levin's NY AG proffer preservation letter neutralizing the four-hundred-thousand-dollar demand on Camila Duarte, and certified Nevada Exhibit 4-C exposing Keene's own Wilmington registered-agent escrow key on the 3:14 AM forged Schedule C signature. "
        "I lean slightly toward the speakerphone, keep my voice dry and unhurried, and pull Season 1's Old Town Scottsdale conference room straight across the wire: "
        "\"Long time no see, Bradford. Back in November in Old Town Scottsdale, you told Arthur Glick you never read page two of Tarek's paid recantation before faxing it to New York, and you barely walked out with your Arizona bar card intact. "
        "Now certified Nevada Gaming Exhibit Four-C shows your own Wilmington escrow key forging my name at three-fourteen in the morning beside Rafael Solis's countersignature. "
        "Tell me on Miriam Cho's recorded line how you plan to explain a second forged instrument to both the Delaware Chancery bench and the Arizona State Bar tomorrow at ten-thirty.\""
    )
    s83 = "\n".join([
        "INT. MIRIAM CHO OFFICE - EARLY EVENING",
        "",
        "Rain streaks dark Manhattan glass. MIRIAM CHO slides stamped NY AG and Nevada PDFs beside a glowing speakerphone as BRADFORD KEENE (V.O.) answers from Wilmington.",
        "",
        "ROMAN",
        f"Long time no see, Bradford. Back in November in Old Town Scottsdale, you told Arthur Glick you never read page two of Tarek's paid recantation before faxing it to New York, and you barely walked out with your Arizona bar card intact. Now certified Nevada Gaming Exhibit Four-C shows your own Wilmington escrow key forging my name at three-fourteen in the morning beside Rafael Solis's countersignature. Tell me on Miriam Cho's recorded line how you plan to explain a second forged instrument to both the Delaware Chancery bench and the Arizona State Bar tomorrow at ten-thirty. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'miriam_cho_manhattan_office', 'emotional': 'taut_guarded_restraint -> cool_surgical_command'}, 'Roman confronts Bradford Keene directly with Season 1 Scottsdale history and certified Exhibit 4-C')}",
        "",
        "Three icy seconds pass on the Wilmington line. A lighter clicks softly off-mic.",
        "",
        "BRADFORD KEENE (V.O.)",
        f"Careful with the word 'forged' on a recorded line, Mr. Halek. A third-party Wilmington filing contractor held batch DocuSign credentials for our registered-agent desk in November twenty twenty-three, and an internal audit will sort out his authorization cleanly. As for Ms. Duarte's little visit to Twenty-Eight Liberty Street, your attorney knows perfectly well that state proffer immunity does not touch private federal trade-secret claims or unauthorized API scraping. {sc('M', 'person_or_agent', 'npc_bradford_keene', 50, {'location': 'wilmington_delaware_law_office', 'emotional': 'horrified_bar_license_panic -> icy_corporate_counterattack', 'knowledge_gained': 'ny_ag_holds_camila_proffer_and_certified_exhibit_4c_escrow_key'}, 'Keene pivots instantly to a contractor-scapegoat defense and signals private federal retaliation')}",
        "",
        "MIRIAM CHO",
        f"Spare us the phantom paralegal speech, Mr. Keene. Your escrow hash sits next to Rafael Solis's countersignature on an active Nevada Gaming Control exhibit, and Pacific Monthly's general counsel holds Chief Levin's notice right now. Drop tomorrow's Delaware prior-restraint circus before the Vice Chancellor sanctions your firm before lunch. {sc('M', 'person_or_agent', 'npc_miriam_cho', 25, {'location': 'miriam_cho_manhattan_office', 'emotional': 'brisk_cutting_authority -> razor_litigator_press'}, 'Miriam Cho presses Keene on Exhibit 4-C and Chancery sanctions risk')}",
        "",
        "BRADFORD KEENE (V.O.)",
        f"You still think you are fighting Dante Morales in a strip-mall office, Roman. Dante was a noisy middleman with a five-hundred-dollar Zelle receipt. Rafael Solis chairs five luxury hotel syndicates and has never lost a multi-state venue war in twenty-five years. Ask your San Jose audio friend how fast a federal CFAA subpoena drains a small acoustics partnership, and ask Ray Mendoza how long twelve folding chairs last when real capital stops being polite. See your journalist's counsel at ten-thirty. {sc('W', 'object', 'obj_rio_av_exhibit_4c', 25, {'functional_or_digital_state': 'keene_notified_live_of_exhibit_4c_and_pivots_to_contractor_alibi_plus_phoenix_san_jose_retaliation_threat'}, 'Keene threatens Dennis San Jose LLC and Ray Mendoza Scottsdale lease directly')}",
        "",
        "The line clicks dead. Miriam caps her pen slowly, staring at the silent speaker.",
        "",
        "MIRIAM CHO",
        "He just named San Jose and your Phoenix landlord by name, Mr. Halek. He didn't panic. That means Rafael Solis already signed off on the counter-punch.",
    ])
    b83 = {
        "turn_metadata": {
            "beat_id": 83,
            "scene_title": "Five O'Clock in Wilmington",
            "location_id": "loc_miriam_cho_office",
            "in_world_timestamp": "2027-01-14T22:05:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 | 5:05 PM EST (22:05 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "50 minutes",
            "calendar_check": "Advances monotonically +50m from Beat 82 (2027-01-14T21:15:00Z) to 2027-01-14T22:05:00Z (5:05 PM EST).",
            "why_cut_here": "Delivers a chilling Season 1->2 distant callback to Beat 51's Bradford Keene confrontation while escalating the stakes sharply: unlike Dante Morales, Keene doesn't fold, and names both Dennis's San Jose acoustics partnership and Ray Mendoza's Scottsdale studio directly.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Miriam want Keene to drop Delaware prior restraint and capitulate on Exhibit 4-C; Keene wants to insulate his bar card behind a contractor alibi while warning Roman that Solis is targeting Dennis and Ray.",
                    "what_if_they_fail": "Dennis, Maya, Camila, and Ray Mendoza absorb real multi-state corporate litigation and commercial eviction pressure.",
                    "why_now": "5:05 PM EST, five minutes past Biscayne's expired clawback ultimatum.",
                },
                "value_charge_flip": "tactical momentum: + (5 PM clawback neutralized) -> abruptly darkened as Keene targets Dennis, Maya, and Ray Mendoza",
                "active_opposition_and_clock": "Keene's Wilmington firm already moving on CFAA subpoenas in San Jose and commercial-note pressure in Scottsdale; Friday 10:30 AM Chancery hearing.",
                "someone_behaves_badly": "Bradford Keene coldly pivots to blaming an unnamed 2023 contractor and casually threatens Roman's innocent San Jose and Scottsdale allies on a recorded line.",
            },
            "core_problem": "IS: Season 1's sloppy promoter playbook won't break Rafael Solis; Solis fights through clean multi-state corporate attrition targeting Roman's allies. SHOULD: Warn Camila and Dennis immediately before Keene's papers hit their doorsteps.",
            "pressure_and_dilemma": "Roman realizes winning the legal high ground in Manhattan exposes his modest Phoenix landlord and his San Jose friend's small acoustics business to billionaire litigation attrition.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Keene pivots from defending Velvet Live's waiver to weaponizing federal CFAA reverse-engineering threats against Dennis.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman cannot mention Keene's threats to Hannah ahead of tomorrow's Chancery hearing.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Strict silence holds between Chambers Street and West 23rd Street ahead of Friday 10:30 AM.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Exhibit 4-C breaks the $500k fee-shifting trap, forcing Keene to shift venue to private trade-secret/CFAA retaliation.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Keene's reference to tomorrow's 10:30 AM Chancery hearing signals Wilmington will attack Hannah's credibility directly.",
                },
            ],
            "who_knows_what": {
                "npc_bradford_keene": {
                    "knows": ["NY AG holds Camila's SHA-256 manifest and certified Exhibit 4-C", "His Wilmington escrow key appears on the Nov 19, 2023 signature", "Solis authorized CFAA pressure on Dennis and commercial-note pressure on Ray Mendoza"],
                    "falsely_believes": ["Threatening Roman's modest friends will make Roman settle before Solis's Nevada gaming licenses come up in February"],
                    "hides": ["Genuine cold sweat over his own 2023 escrow audit trail if Solis ever throws him under the bus"],
                    "must_not_know": ["That Valeria already flagged Solis's Nevada gaming-suitability exposure"],
                    "nested_tom": ["Keene believes Roman thinks Rafael Solis will fold as fast as Dante Morales did in November."],
                },
                "npc_miriam_cho": {
                    "knows": ["Keene didn't flinch and explicitly named Dennis's San Jose acoustics partnership and Ray Mendoza", "Solis already pre-authorized multi-state civil counter-moves"],
                    "falsely_believes": ["Solis will wait until after Friday's Chancery ruling to serve federal CFAA papers on San Jose"],
                    "hides": ["Real worry about Roman's thin cash balance if this turns into a three-state defense war"],
                    "must_not_know": ["About Roman's exact checking balance ($4,100) yet"],
                    "nested_tom": ["Miriam believes Keene's calm tone proves Rafael Solis is already pulling corporate levers in Arizona and California."],
                },
            },
            "cause_and_effect": "Beat 82 Conference Room B -> Because Miriam serves Exhibit 4-C and Levin's proffer letter on Wilmington at 5:05 PM, Bradford Keene pivots from defense to warning Roman that Solis is targeting Dennis in San Jose and Ray Mendoza in Scottsdale -> Forces Roman to meet Camila and warn Dennis immediately tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_bradford_keene",
                    "obvious_cliche_reaction": "Stammer in terror like Season 1 Beat 51 and immediately beg for a plea deal.",
                    "original_chosen_reaction": "Having learned from Beat 51, stay ice-cold, drop a smooth contractor-credential alibi, and calmly name Dennis's San Jose LLC and Ray Mendoza's roastery.",
                    "new_light_reframe": "Proves Season 2's institutional opposition is genuinely smarter and deadlier than Season 1's Vegas hustlers.",
                    "voice_fingerprint_check": "Silk-lined Delaware corporate menace ('batch DocuSign credentials', 'multi-state venue war', 'real capital stops being polite').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Ray Mendoza and Dennis named aloud hits ten times harder than any threat aimed at himself.",
                    "whole_life_pressure": "Missed his 7:30 PM Phoenix flight; needs to pay $310 to rebook Sunday economy while meeting Camila at Chambers Street Diner.",
                    "sensory_perceptions": {
                        "sight": "Dark winter rain running down sixth-floor office glass past neon deli signs below.",
                        "hearing": "The dead click of Keene's Wilmington line and Miriam's pen tapping once.",
                        "touch_and_kinesthetics": "Cold leather armrest beneath his fingers.",
                        "smell": "Wet wool and legal paper.",
                        "taste": "Plain tap water.",
                    },
                    "triggered_memories": ["Beat 35 swearing to Dennis in the empty Vegas penthouse that he would never again hide incoming danger from him."],
                    "emotions": {
                        "surface_emotion": "cool_surgical_command",
                        "hidden_underlying_emotion": "sharp_protective_alarm_for_dennis_maya_and_ray_mendoza",
                    },
                    "needs": ["Debrief Camila Duarte immediately and call Dennis in San Jose tonight with zero secrecy"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Former prosecutor instincts recognizing immediately when an opponent stops playing defense and shifts to attrition.",
                    "whole_life_pressure": "Drafting an emergency Delaware appearance letter while managing three paying Manhattan commercial clients.",
                    "sensory_perceptions": {
                        "sight": "Keene's delivery receipt flashing 'READ 5:04 PM' on her dual monitor.",
                        "hearing": "Rain drumming hard against Chambers Street glass.",
                        "touch_and_kinesthetics": "Cool brass fountain pen balanced across her knuckles.",
                        "smell": "Cold rain and warm printer paper.",
                        "taste": "Green tea.",
                    },
                    "triggered_memories": ["Watching a private-equity fund bleed a whistleblower dry in Chancery back in 2022 before the AG ever indicted."],
                    "emotions": {
                        "surface_emotion": "razor_litigator_press",
                        "hidden_underlying_emotion": "sober_concern_over_the_three_state_cost_coming_at_roman",
                    },
                    "needs": ["Prep Dennis's defense checklist and monitor tomorrow's 10:30 AM Chancery stream"],
                    "intentions": "Draft a protective-order template tonight while Roman warns Dennis and debriefs Camila.",
                    "internal_monologue": "He named Ray Mendoza and San Jose without raising his pitch half an octave. Rafael Solis isn't bluffing. Roman needs to call California tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_bradford_keene",
                    "entity_type": "human",
                    "unconscious_effects": "Survival dread beneath smooth corporate armor knowing Rafael Solis expects results by tomorrow afternoon.",
                    "whole_life_pressure": "6:00 PM briefing call with Coral Gables Hospitality Ventures general counsel.",
                    "sensory_perceptions": {
                        "sight": "Red Nevada certification stamp glowing on his Wilmington monitor.",
                        "hearing": "Quiet hum of his 18th-floor office HVAC.",
                        "touch_and_kinesthetics": "Silver desk lighter cool between his fingertips.",
                        "smell": "Cedar cologne and leather.",
                        "taste": "Dry scotch.",
                    },
                    "triggered_memories": ["Beat 51 burning with humiliation in Scottsdale when Roman dropped Tarek's pink courier slip."],
                    "emotions": {
                        "surface_emotion": "icy_corporate_counterattack",
                        "hidden_underlying_emotion": "tight_bar_license_dread_masked_by_vindictive_precision",
                    },
                    "needs": ["Verify overnight FedEx delivery of the San Jose preservation subpoena and align Solis's Scottsdale real-estate shell"],
                    "intentions": "Dial Rafael Solis's Brickell office immediately.",
                    "internal_monologue": "Not a second Scottsdale humiliation, Halek. Let's see how righteous you feel when your engineer friend's acoustics shop gets served tonight.",
                    "offscreen_activity": "Confirms overnight FedEx tracking on the Delaware CFAA preservation demand headed for Dennis Chen and Maya's San Jose LLC.",
                },
            ],
        },
        "screenplay_beat": {"script": s83},
        "player_handoff": {
            "active_dilemma": "Bradford Keene didn't fold; he blamed a 2023 Wilmington contractor and calmly threatened both Dennis's San Jose acoustics partnership and Ray Mendoza's Scottsdale studio.",
            "prompt": "Meet Camila Duarte at Chambers Street Diner at 7:30 PM EST after rebooking your Sunday economy flight out of pocket ($310), and ask straight how Brickell traced Dennis's San Jose IP and why she stayed inside Biscayne as long as she did.",
        },
    }
    beats.append((p83, b83))

    # =========================================================================
    # BEAT 84: Character Depth & Reversal Clue - The Price of Insurance
    # (Thu Jan 14, 2027, 7:30 PM EST / Fri 00:30 UTC - Chambers Street Diner)
    # =========================================================================
    p84 = (
        "Two hours and twenty-five minutes later at 7:30 PM EST, after swallowing a three-hundred-ten-dollar airline change fee to push my Phoenix flight to Sunday morning, I slide into a cracked red vinyl booth at Chambers Street Diner opposite Camila Duarte over two bowls of plain chicken noodle soup. "
        "Her phone sits screen-up beside a paper napkin showing a frozen Brickell payroll notice for twenty-four thousand dollars. "
        "I keep my tone practical, zero speeches, and put Keene's San Jose threat squarely between us: "
        "\"I just paid three hundred ten dollars I barely had to push my Phoenix flight to Sunday, and Bradford Keene just named my San Jose engineer's acoustics business on a recorded line from Wilmington. "
        "Skip the polite armor for two minutes, Camila. "
        "Tell me exactly how Biscayne's Brickell forensics crew traced Dennis's public audio queries back to San Jose, and tell me straight why an engineer sharp enough to build low-latency voice models ever sat inside Victor Delgado's shop in the first place.\""
    )
    s84 = "\n".join([
        "INT. CHAMBERS STREET DINER - NIGHT",
        "",
        "Steam curls from two white soup bowls. CAMILA DUARTE sets her phone face-down over a frozen Brickell payroll notice.",
        "",
        "ROMAN",
        f"I just paid three hundred ten dollars I barely had to push my Phoenix flight to Sunday, and Bradford Keene just named my San Jose engineer's acoustics business on a recorded line from Wilmington. Skip the polite armor for two minutes, Camila. Tell me exactly how Biscayne's Brickell forensics crew traced Dennis's public audio queries back to San Jose, and tell me straight why an engineer sharp enough to build low-latency voice models ever sat inside Victor Delgado's shop in the first place. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'chambers_street_diner', 'knowledge_gained': 'paid_310_change_fee_pushing_phx_flight_to_sunday'}, 'Roman absorbs flight rebooking cost and presses Camila on Brickell IP trace')}",
        "",
        "Camila spoons broth once, eyes flat and unsentimental.",
        "",
        "CAMILA DUARTE",
        f"Because in Boston two years ago, I built that low-latency voice stack for stroke-recovery patients who lost their speech, Mr. Halek. Eighteen-hour days, clean clinical data, zero scams. Then our Series A lead collapsed, Coral Gables Hospitality Ventures bought our patents out of bankruptcy for pennies, and Rafael Solis offered to keep my three junior engineers employed plus clear my mother's medical debt if I ported the model to Miami. I told myself building clean software for a sleazy marketer was still clean craft. {sc('M', 'person_or_agent', 'npc_camila_duarte', 50, {'location': 'chambers_street_diner', 'emotional': 'taut_partial_relief -> bitter_unsentimental_candor', 'social_relational': 'discloses_boston_stroke_recovery_origin_and_24k_frozen_bonus'}, 'Camila reveals the grounded Boston bankruptcy origin behind her Biscayne job')}",
        "",
        "She taps her locked phone screen once.",
        "",
        "CAMILA DUARTE",
        "They just froze my twenty-four-thousand-dollar Q4 bonus ten minutes ago, and my Boston landlord doesn't care about NY AG proffer letters. So don't confuse us being stuck in the same ditch with friendship, Halek. I am here because Rafael Solis put my name on a felony pipeline without telling me.",
        "",
        "Camila pulls a receipt from her coat pocket and writes three server lines on the back.",
        "",
        "CAMILA DUARTE",
        f"As for your San Jose friend: last Tuesday, right after Delgado checked our ingestion logs, Brickell's security contractor pulled every public PyTorch query and API token ping against Velvet Live's audio bucket. Your friend used a clean public client, nothing illegal, except his billing lookup pinged from a static IP registered to his partner's San Jose acoustics LLC. Keene can't win a CFAA criminal charge on that, Mr. Halek, not in a million years. He doesn't have to win. He just has to serve an overnight preservation subpoena that scares their clients off until they run out of cash. Call California tonight. {sc('W', 'object', 'obj_forensic_spectrogram', 25, {'functional_or_digital_state': 'brickell_security_traced_dennis_static_ip_to_maya_san_jose_acoustics_llc'}, 'Camila explains exact static-IP trace enabling Keene CFAA intimidation tactic')}",
    ])
    b84 = {
        "turn_metadata": {
            "beat_id": 84,
            "scene_title": "The Price of Insurance",
            "location_id": "loc_chambers_street_diner",
            "in_world_timestamp": "2027-01-15T00:30:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 | 7:30 PM EST (2027-01-15 00:30 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h25m from Beat 83 (2027-01-14T22:05:00Z) to 2027-01-15T00:30:00Z (7:30 PM EST).",
            "why_cut_here": "Deepens Camila Duarte into a complex, non-cartoonish HBO adult (stroke-recovery speech craft corrupted by bankruptcy acquisition) while delivering the exact technical mechanism of Keene's San Jose strike.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants the exact technical trail behind Keene's San Jose threat; Camila wants zero sentimental sermons while warning Roman that Keene's weapon is attrition, not winning in court.",
                    "what_if_they_fail": "Dennis and Maya's small consulting business gets blindsided by a Delaware CFAA preservation demand.",
                    "why_now": "7:30 PM EST, right after Biscayne froze Camila's $24,000 bonus and overnight FedEx trucks are already moving west.",
                },
                "value_charge_flip": "understanding of Camila & Biscayne's weapon: guarded suspicion -> stark clarity that Solis buys quiet craft and weaponizes legal attrition",
                "active_opposition_and_clock": "Biscayne froze Camila's $24k bonus; overnight preservation subpoena already en route to Dennis and Maya in San Jose.",
                "someone_behaves_badly": "Camila refuses cheap camaraderie bluntly ('don't confuse us being stuck in the same ditch with friendship, Halek').",
            },
            "core_problem": "IS: Clean engineering craft (speech synthesis for stroke recovery) was swallowed by Coral Gables capital and turned into a loneliness siphon, and now clean public forensics is being answered with punitive CFAA attrition. SHOULD: Warn Dennis and Maya immediately with zero sugarcoating.",
            "pressure_and_dilemma": "Both Roman ($310 flight fee on a tight account) and Camila ($24k frozen bonus) feel the real monetary pinch of standing against Coral Gables Hospitality Ventures.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Reveals the thematic shadow of the app: stolen clinical speech-restoration craft weaponized into synthetic loneliness extraction.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman eats dinner strictly with his own legal witness in Lower Manhattan, keeping West 23rd Street completely clean.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Firewall remains intact ahead of Friday's Delaware hearing.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Blocked from enforcing the $400k gag, Biscayne retaliates financially by freezing Camila's $24,000 bonus.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Hannah remains isolated on West 23rd Street prepping Glick's Delaware opposition brief.",
                },
            ],
            "who_knows_what": {
                "npc_camila_duarte": {
                    "knows": ["Biscayne froze her $24,000 Q4 bonus", "Brickell traced Dennis's API lookup to a San Jose acoustics LLC static IP", "Keene uses CFAA subpoenas to bleed small businesses dry rather than win on merits"],
                    "falsely_believes": ["Her proffer immunity keeps Biscayne from naming her personally in a federal civil suit"],
                    "hides": ["Quiet grief over watching her Boston stroke-recovery work twisted into Velvet Live"],
                    "must_not_know": ["About Roman and Hannah's Brooklyn weekend"],
                    "nested_tom": ["Camila believes Roman respects direct financial honesty more than moral speeches."],
                },
            },
            "cause_and_effect": "Beat 83 Keene names San Jose -> Because Roman debriefs Camila honestly, she reveals the exact static-IP trace hitting Maya's San Jose acoustics LLC -> Sends Roman straight back to his Chambers Street hotel room to call Dennis and Maya tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camila_duarte",
                    "obvious_cliche_reaction": "Confess tearfully that she was always secretly good and vow eternal loyalty to Roman.",
                    "original_chosen_reaction": "State the unsentimental bankruptcy math behind her Boston medical-speech tech, note her frozen $24k bonus dryly, reject false camaraderie, and hand Roman the exact technical trace.",
                    "new_light_reframe": "Deepens Season 2's implicit theme (authentic craft vs. extractive scale) through an unsentimental adult lens.",
                    "voice_fingerprint_check": "Crisp Boston/Miami engineer pragmatism ('clean clinical data', 'static IP', 'stuck in the same ditch').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Recognizing how easily honest craft gets bought out and repurposed by capital resonates uncomfortably with his own Vegas years.",
                    "whole_life_pressure": "$310 flight fee subtracted from tight Phoenix checking balance; urgent need to reach Dennis before FedEx lands.",
                    "sensory_perceptions": {
                        "sight": "Cracked red vinyl booth seat and Camila's neat blue handwriting on the diner receipt.",
                        "hearing": "Clink of porcelain mugs and wet tires hissing past Chambers Street.",
                        "touch_and_kinesthetics": "Warm ceramic soup bowl against chilled fingers.",
                        "smell": "Chicken broth, coffee, and wet asphalt.",
                        "taste": "Salty broth.",
                    },
                    "triggered_memories": ["Beat 60 watching Greg Halvorsen try to buy his honest Scottsdale room for $45,000."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_focus",
                        "hidden_underlying_emotion": "quiet_respect_for_camila_candor_and_urgent_concern_for_dennis_and_maya",
                    },
                    "needs": ["Call Dennis and Maya from Chambers Street Hotel immediately"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_camila_duarte",
                    "entity_type": "human",
                    "unconscious_effects": "Refusing pity protects her dignity while the $24k freeze hits her Boston rent math.",
                    "whole_life_pressure": "Mother's physical therapy invoice in Quincy due February 1; frozen $24k bonus.",
                    "sensory_perceptions": {
                        "sight": "Neon diner glow reflecting off Roman's calm, unblinking attention.",
                        "hearing": "Short-order cook sliding a plate onto the pass.",
                        "touch_and_kinesthetics": "Cold phone casing under her palm.",
                        "smell": "Diner toast and rain.",
                        "taste": "Plain broth.",
                    },
                    "triggered_memories": ["Hearing her first Boston stroke-recovery test patient speak his granddaughter's name cleanly."],
                    "emotions": {
                        "surface_emotion": "bitter_unsentimental_candor",
                        "hidden_underlying_emotion": "quiet_resolve_to_reclaim_her_engineering_reputation_without_begging",
                    },
                    "needs": ["Get back to her Midtown hotel and secure her local bank accounts ahead of tomorrow"],
                    "intentions": "Finish soup, pay her own half of the check, and leave cleanly.",
                    "internal_monologue": "Twenty-four grand frozen with one click in Brickell. At least Halek didn't feed me a speech about doing the right thing. Call your friend in California, Roman.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s84},
        "player_handoff": {
            "active_dilemma": "Camila just confirmed Brickell traced Dennis's static IP straight to Maya's San Jose acoustics LLC so Keene can bleed them with CFAA preservation subpoenas.",
            "prompt": "Return to your plain $90 Chambers Street hotel room at 8:45 PM EST (5:45 PM PST) and video-call Dennis and Maya immediately with zero secrecy.",
        },
    }
    beats.append((p84, b84))

    # =========================================================================
    # BEAT 85: Season 1 Distant Callback #2 - San Jose Static
    # (Thu Jan 14, 2027, 8:45 PM EST / 5:45 PM PST / Fri 01:45 UTC - Chambers St Hotel)
    # =========================================================================
    p85 = (
        "An hour and fifteen minutes later at 8:45 PM EST (5:45 PM PST), sitting on the narrow bed inside my ninety-dollar Chambers Street hotel room with rain tapping the air-shaft glass, I open a video call straight to Dennis and Maya's sunlit San Jose kitchen table. "
        "Too late for a head start: an open white FedEx priority envelope stamped from Bradford Keene's Wilmington law firm already lies flat beside Maya's laptop and an acoustic test rig. "
        "Remembering my Beat 35 promise in the empty Vegas penthouse never to hide a single hit from Dennis again, I skip every excuse and put the exact truth on screen: "
        "\"I am not going to spin this or waste your time with apologies, Dennis, Maya. "
        "Bradford Keene named your San Jose acoustics LLC on a recorded line three hours ago, and Camila Duarte confirmed Biscayne traced your public API lookup straight to your static office IP. "
        "They know they cannot win a criminal CFAA charge on a public audio check, they are trying to scare your consulting clients off so you pressure me to settle. "
        "Read me the exact return date on that Wilmington letter so Miriam Cho can file a protective shield for Maya's shop first thing tomorrow morning.\""
    )
    s85 = "\n".join([
        "INT. CHAMBERS STREET HOTEL ROOM - NIGHT",
        "",
        "Narrow radiator hiss. On Roman's laptop screen, DENNIS and MAYA sit at their San Jose table beside an open Wilmington FedEx envelope.",
        "",
        "ROMAN",
        f"I am not going to spin this or waste your time with apologies, Dennis, Maya. Bradford Keene named your San Jose acoustics LLC on a recorded line three hours ago, and Camila Duarte confirmed Biscayne traced your public API lookup straight to your static office IP. They know they cannot win a criminal CFAA charge on a public audio check, they are trying to scare your consulting clients off so you pressure me to settle. Read me the exact return date on that Wilmington letter so Miriam Cho can file a protective shield for Maya's shop first thing tomorrow morning. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'chambers_street_hotel', 'emotional': 'steady_unsentimental_focus -> stark_accountable_guilt'}, 'Roman honors Beat 35 vow of zero secrecy confronting Keene San Jose strike head-on')}",
        "",
        "Maya leans cleanly into the frame, cutting across Dennis before he can soften the blow.",
        "",
        "MAYA (ON SCREEN)",
        f"Save the 'protective shield' reassuring tone, Roman. Look at this letter: a Delaware Rule Forty-Five preservation demand copied to our registered business agent claiming my three-person acoustics LLC conspired in trade-secret theft. Dennis worked two years to stop shrinking in rooms because of old Vegas garbage, built a real life out here, and the second your ghost knocks on the door, a Wilmington firm threatens the shop I spent six years building. {sc('M', 'person_or_agent', 'npc_maya', 50, {'location': 'san_jose_apartment', 'emotional': 'sharp_amused_ease -> furious_protective_indignation', 'knowledge_gained': 'keene_served_delaware_cfaa_preservation_demand_on_maya_acoustics_llc'}, 'Maya confronts Roman sharply over Keene Delaware subpoena threatening her six-year acoustics business')}",
        "",
        "Dennis sets one steady palm beside Maya's wrist, completely unlike his nervous Beat 1 self.",
        "",
        "DENNIS (ON SCREEN)",
        f"Maya is right to be furious, Roman, and I am not glossing over it either. Return date is January twenty-second, next Friday, demanding complete workstation images from both of us. I don't regret pulling that spectrogram for Evan Prieto, because two years ago I was the lonely guy buying scripts off a screen, and watching someone sell a fake ghost of you made my stomach turn. {sc('M', 'person_or_agent', 'npc_dennis', 50, {'location': 'san_jose_apartment', 'emotional': 'crisp_forensic_excitement -> steady_adult_steel', 'knowledge_gained': 'delaware_cfaa_preservation_demand_sets_jan_22_workstation_deadline'}, 'Dennis stands firmly beside Maya refusing to fold while demanding immediate legal shielding')}",
        "",
        "DENNIS (ON SCREEN)",
        f"Still, hear me clearly as an equal, not a student: Maya's shop cannot eat a twenty-thousand-dollar Delaware discovery bill. I am scanning every page of Keene's envelope to Miriam Cho tonight. You make sure your lawyer gets Maya's LLC severed off this docket before our two hardware clients hear a whisper about Wilmington. {sc('W', 'object', 'obj_keene_cfaa_subpoena', 75, {'spatial_location': 'san_jose_kitchen_table_and_miriam_cho_inbox', 'functional_or_digital_state': 'delaware_rule_45_cfaa_preservation_demand_targeting_dennis_workstation_and_maya_acoustics_llc_return_jan_22'}, 'Keene Wilmington preservation demand creates live Jan 22 deadline on Dennis and Maya')}",
        "",
        "MAYA (ON SCREEN)",
        "And Roman? Next time a billionaire hospitality chair starts hunting static IPs, tell your lawyer to swing first.",
    ])
    b85 = {
        "turn_metadata": {
            "beat_id": 85,
            "scene_title": "San Jose Static",
            "location_id": "loc_chambers_street_hotel",
            "in_world_timestamp": "2027-01-15T01:45:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 | 8:45 PM EST / 5:45 PM PST (2027-01-15 01:45 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 15 minutes",
            "calendar_check": "Advances monotonically +1h15m from Beat 84 (2027-01-15T00:30:00Z) to 2027-01-15T01:45:00Z (8:45 PM EST / 5:45 PM PST).",
            "why_cut_here": "Pays off Keene's threat immediately with sharp, earned interpersonal friction: Maya rightly calls Roman out for the collateral damage hitting her six-year acoustics business, while Dennis stands as an unshakeable adult equal echoing Beat 1 and Beat 35.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Maya and Dennis demand Miriam Cho sever Maya's three-person acoustics LLC from Wilmington before clients bolt; Roman owns the blow cleanly without spinning.",
                    "what_if_they_fail": "Maya loses consulting contracts and faces a $20k Delaware discovery bill by January 22.",
                    "why_now": "FedEx overnight preservation demand already arrived at 5:15 PM PST with a hard January 22 return date.",
                },
                "value_charge_flip": "San Jose alliance: warm peer camaraderie -> strained by real financial jeopardy to Maya's six-year business",
                "active_opposition_and_clock": "January 22 return date on Bradford Keene's Delaware Rule 45 / CFAA preservation demand.",
                "someone_behaves_badly": "Maya cuts right through Roman's lawyerly phrasing and blasts him bluntly for dragging Vegas/Delaware legal fire onto the small acoustics shop she spent six years building.",
            },
            "core_problem": "IS: Fighting Rafael Solis legally puts innocent allies' real livelihoods in the crossfire. SHOULD: Keep zero secrets from Dennis and mobilize Miriam Cho immediately without making false promises about free money.",
            "pressure_and_dilemma": "Miriam Cho's bandwidth and Roman's checking account are already stretched thin before Friday's Delaware Chancery hearing even begins.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Dennis's clean public audio forensics triggers Keene's punitive Delaware CFAA preservation strike.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman sits alone in his $90 Chambers Street room absorbing the blow without leaking a syllable to Brooklyn.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Complete separation holds ahead of tomorrow's 10:30 AM Delaware prior-restraint hearing.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Keene replaces the broken Schedule C fee-shifting threat with a January 22 CFAA subpoena against Dennis.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Hannah remains strictly siloed on West 23rd Street ahead of Friday's hearing.",
                },
            ],
            "who_knows_what": {
                "npc_dennis": {
                    "knows": ["Bradford Keene served a Delaware Rule 45 / CFAA preservation demand with a Jan 22 return date targeting his workstation and Maya's LLC", "Roman called immediately without hiding anything"],
                    "falsely_believes": ["Miriam Cho can easily sever Maya's LLC with one motion before clients notice"],
                    "hides": ["Fierce guilt seeing Maya's six-year business dragged into a fight he volunteered for"],
                    "must_not_know": ["About Ghost Roster v2.1 scraping 40 hours of Hannah Cole's voice or Claire's prior-restraint fight"],
                    "nested_tom": ["Dennis believes Maya knows he won't let Roman's legal battle bankrupt her shop."],
                },
                "npc_maya": {
                    "knows": ["Wilmington counsel threatened her three-person acoustics LLC over Dennis's static-IP spectrogram lookup"],
                    "falsely_believes": ["Roman underestimated how fast corporate lawyers move when cornered"],
                    "hides": ["Genuine respect that Roman didn't make excuses or dodge the video call"],
                    "must_not_know": ["About Rafael Solis's five Vegas hotel groups or Hannah's Manhattan firewall"],
                    "nested_tom": ["Maya believes Dennis still carries too much loyalty toward Roman and needed her to draw the hard financial line."],
                },
            },
            "cause_and_effect": "Beat 84 Camila's static-IP warning -> Because Roman calls San Jose immediately, he learns Keene's Jan 22 preservation demand already landed on Maya's acoustics LLC -> Raises the personal cost dramatically heading into Friday morning's Delaware Chancery prior-restraint ruling.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maya",
                    "obvious_cliche_reaction": "Cheerfully say 'we're all in this together!' despite facing a $20,000 federal subpoena.",
                    "original_chosen_reaction": "Cut straight across Roman's reassuring lawyer talk and call out the real six-year livelihood risk to her small acoustics shop.",
                    "new_light_reframe": "Honors People-Not-Puppets realism: allies have whole lives and real financial ceilings.",
                    "voice_fingerprint_check": "Crisp hardware-founder practicality ('three-person acoustics LLC', 'six years building', 'swing first').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Maya's blunt anger lands clean without triggering old defensive pride because she is completely right.",
                    "whole_life_pressure": "Narrow $90 hotel mattress; 10:30 AM Delaware Chancery prior-restraint audio stream tomorrow morning; Ray Mendoza's studio still exposed in Scottsdale.",
                    "sensory_perceptions": {
                        "sight": "Bright California kitchen sun on his laptop contrasting against dark Lower Manhattan rain outside.",
                        "hearing": "The clank of the cheap hotel radiator beneath Maya's sharp voice.",
                        "touch_and_kinesthetics": "Warm laptop shell resting on his knees.",
                        "smell": "Cheap hotel bleach and damp wool.",
                        "taste": "Flat hotel tap water.",
                    },
                    "triggered_memories": ["Beat 1 watching Dennis fidget nervously in a Strip lounge, contrasting starkly with the grounded adult sitting beside Maya tonight."],
                    "emotions": {
                        "surface_emotion": "stark_accountable_guilt",
                        "hidden_underlying_emotion": "quiet_pride_in_dennis_growth_mixed_with_cold_determination_to_find_solis_pressure_point",
                    },
                    "needs": ["Monitor Friday 10:30 AM Delaware Chancery hearing with Miriam Cho and find Rafael Solis's own institutional pressure point in Nevada"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded adult pride holding his boundary cleanly with both Maya and Roman.",
                    "whole_life_pressure": "Acoustic calibration contract delivery due Monday for a Palo Alto client.",
                    "sensory_perceptions": {
                        "sight": "Keene's Wilmington FedEx envelope lying crisp beneath his scanner lid.",
                        "hearing": "Scanner hum copying pages straight to Miriam Cho's secure portal.",
                        "touch_and_kinesthetics": "Maya's hand steady over his shoulder.",
                        "smell": "Solder rosin and toasted sourdough.",
                        "taste": "Sparkling water.",
                    },
                    "triggered_memories": ["Beat 35 hearing Roman tell him the ugly truth about Miami with zero spin."],
                    "emotions": {
                        "surface_emotion": "steady_adult_steel",
                        "hidden_underlying_emotion": "protective_determination_to_shield_maya_shop_without_betraying_evan_prieto",
                    },
                    "needs": ["Upload Keene's preservation letter to Miriam Cho tonight and prep clean audit logs"],
                    "intentions": "Scan every page and double-check his own server query timestamps.",
                    "internal_monologue": "We didn't break a single law checking public audio headers. Still, Maya's shop comes first. Scan every page to Miriam right now.",
                    "offscreen_activity": "Scans Bradford Keene's Jan 22 Delaware Rule 45 preservation demand straight to Miriam Cho's secure portal and backs up his clean public-query timestamps.",
                },
            ],
        },
        "screenplay_beat": {"script": s85},
        "player_handoff": {
            "active_dilemma": "Keene's Delaware CFAA preservation demand already landed on Dennis and Maya with a January 22 deadline, raising the stakes hours before Delaware Chancery rules on Biscayne's emergency prior-restraint motion against Pacific Monthly.",
            "prompt": "Time-skip to Friday, January 15 at 10:30 AM EST in Miriam Cho's conference room to listen live to the Delaware Chancery prior-restraint ruling and Arthur Glick's immediate post-hearing briefing.",
        },
    }
    beats.append((p85, b85))

    # =========================================================================
    # BEAT 86: Yes, But At A Steep Cost - Chancery Courtroom 12A
    # (Fri Jan 15, 2027, 10:30 AM EST / 15:30 UTC - Miriam Cho's Conference Room)
    # =========================================================================
    p86 = (
        "Thirteen hours and forty-five minutes later at Friday, January 15 at 10:30 AM EST, cold winter daylight cuts through Miriam Cho's conference room blinds as the public Delaware Chancery audio bridge clicks off after a blistering forty-minute emergency hearing. "
        "Two minutes later, Pacific Monthly General Counsel Arthur Glick and Managing Editor Claire Bennett dial onto Miriam's formal recorded counsel bridge straight from West Twenty-Third Street. "
        "The Vice Chancellor just denied Biscayne's emergency prior-restraint motion from the bench, yet granted Wilmington narrow expedited discovery into source coordination and Camila's NDA breach. "
        "I sit beside Miriam holding Dennis's scanned Wilmington preservation letter flat against the table and cut straight to the real cost of the ruling: "
        "\"Congratulations on crushing prior restraint, Arthur, Ms. Bennett. "
        "Now skip the victory lap and read me the ugly second paragraph of that Vice Chancellor's bench order. "
        "Biscayne's Delaware counsel just won expedited discovery into whether Pacific Monthly coordinated off-record with me or induced Camila Duarte's leak, and Keene already served my San Jose engineer's small acoustics shop overnight. "
        "Tell Miriam cleanly where your First Amendment shield holds next week, and where Rafael Solis's discovery order just left an open door.\""
    )
    s86 = "\n".join([
        "INT. MIRIAM CHO CONFERENCE ROOM - MORNING",
        "",
        "Winter glare crosses the table. MIRIAM CHO sets Dennis's scanned subpoena beside a glowing speakerphone linking ARTHUR GLICK (V.O.) and CLAIRE BENNETT (V.O.).",
        "",
        "ROMAN",
        f"Congratulations on crushing prior restraint, Arthur, Ms. Bennett. Now skip the victory lap and read me the ugly second paragraph of that Vice Chancellor's bench order. Biscayne's Delaware counsel just won expedited discovery into whether Pacific Monthly coordinated off-record with me or induced Camila Duarte's leak, and Keene already served my San Jose engineer's small acoustics shop overnight. Tell Miriam cleanly where your First Amendment shield holds next week, and where Rafael Solis's discovery order just left an open door. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'miriam_cho_manhattan_office', 'emotional': 'stark_accountable_guilt -> crisp_tactical_vigilance'}, 'Roman immediately probes the expedited discovery cost hidden inside the Delaware prior-restraint victory')}",
        "",
        "ARTHUR GLICK (V.O.)",
        f"Sharp ear, Mr. Halek. Prior restraint is dead in Wilmington because Chief Levin's Exhibit Four-C letter and the forty hours of Hannah's own scraped audio made Biscayne's gag demand laughable under First Amendment precedent. The bad news is Vice Chancellor Morrison left one sliver open: Biscayne gets seven days of narrow expedited civil discovery strictly on whether our reporter traded unlogged leads with you or solicited a stolen trade secret after January eighth. {sc('W', 'object', 'obj_delaware_prior_restraint_order', 75, {'spatial_location': 'delaware_chancery_docket_and_manhattan_legal_desk', 'functional_or_digital_state': 'emergency_prior_restraint_denied_but_7_day_expedited_discovery_granted_on_source_coordination'}, 'Delaware Chancery denies prior restraint while granting 7-day expedited discovery into Roman-Hannah coordination')}",
        "",
        "CLAIRE BENNETT (V.O.)",
        f"Which means our conflict wall just turned from an internal editorial policy into a live federal subpoena target, Ms. Cho. Hannah keeps Docket PM-27-014, our story stays on track for next week, and Arthur will fight any deposition of her notebooks to the Delaware Supreme Court. Do not hand Rafael Solis one unlogged phone call, one shared receipt, or one sloppy dinner tab he can wave in front of a judge. {sc('M', 'person_or_agent', 'npc_claire', 25, {'emotional': 'razor_institutional_command -> steely_defensive_vigilance'}, 'Claire enforces strict discovery-proof discipline under expedited Chancery scrutiny')}",
        "",
        "MIRIAM CHO",
        f"Understood, Claire. On my side, I am filing a motion to quash Bradford Keene's California preservation demand on Dennis Chen and Maya's LLC before five o'clock today, and I am copying Chief Levin on Keene's witness intimidation. You keep your West Twenty-Third Street side spotless, Arthur, and we keep ours clean. {sc('N', 'rule_or_effect', 'trg_s2_byline_victim_paradox', 50, {'activation_status': 'firing', 'intensity_level': 'delaware_expedited_discovery_turns_hannah_personal_ties_into_subpoena_target'}, 'Expedited Chancery discovery tightens the Target-or-Reporter Razor around Hannah byline', trigger_id='trg_s2_byline_victim_paradox', targets=['npc_hannah', 'npc_claire', 'pc_roman'])}",
        "",
        "ARTHUR GLICK (V.O.)",
        "One last warning before we drop off the bridge, Mr. Halek. Biscayne's Wilmington counsel didn't look angry walking out of that call. He looked like a lawyer who already bought himself seven days for something else to land.",
    ])
    b86 = {
        "turn_metadata": {
            "beat_id": 86,
            "scene_title": "Chancery Courtroom 12A",
            "location_id": "loc_miriam_cho_office",
            "in_world_timestamp": "2027-01-15T15:30:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 | 10:30 AM EST (15:30 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 45 minutes",
            "calendar_check": "Advances monotonically +13h45m from Beat 85 (2027-01-15T01:45:00Z) to 2027-01-15T15:30:00Z (10:30 AM EST).",
            "why_cut_here": "Pays off Biscayne's emergency Delaware prior-restraint motion with a textbook HBO 'yes, but at a steep cost': prior restraint dies, yet 7-day expedited civil discovery turns Roman and Hannah's personal link into a live court-ordered target.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to know the exact vulnerability inside the Delaware bench order; Claire and Arthur Glick want absolute discovery-proof discipline from Roman and Miriam.",
                    "what_if_they_fail": "One sloppy contact hands Solis's lawyers an expedited deposition into Hannah's notebooks and personal calendar.",
                    "why_now": "10:30 AM EST, moments after Vice Chancellor Morrison ruled from the bench in Wilmington.",
                },
                "value_charge_flip": "First Amendment safety: threatened -> prior restraint defeated (+), yet 7-day expedited discovery exposes Roman-Hannah coordination (-)",
                "active_opposition_and_clock": "7-day Delaware expedited discovery window; Keene's suspiciously calm exit hinting Solis's real counter-strike is already underway.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Beating prior restraint did not stop Rafael Solis; it gave his lawyers a 7-day discovery microscope aimed squarely at Hannah's firewall. SHOULD: Find Solis's own institutional pressure point in Las Vegas before his seven-day trap snaps shut.",
            "pressure_and_dilemma": "Hold airtight discovery discipline in Manhattan while finding a lawful lever big enough to make a billionaire hospitality chair flinch.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Prior restraint falls directly because of the 40 hours of scraped Hannah audio and Exhibit 4-C.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Personal contact now sits under potential Delaware civil discovery scrutiny unless cleanly disclosed off-docket.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Upgraded from internal editorial policy to a court-supervised 7-day expedited discovery line.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Schedule C is discredited in Chancery, shifting Biscayne wholly onto trade-secret and conflict-of-interest warfare.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Hannah's personal waiver saved prior restraint, yet expedited discovery keeps her byline directly in Wilmington's crosshairs.",
                },
            ],
            "who_knows_what": {
                "npc_arthur_glick": {
                    "knows": ["Prior restraint is denied in Delaware", "Vice Chancellor Morrison granted 7 days of narrow discovery on source coordination", "Wilmington counsel looked eerily unbothered leaving the hearing"],
                    "falsely_believes": ["Solis's counter-move is solely aimed at delaying PM-27-014 in court"],
                    "hides": ["Sharp unease over why Wilmington counsel smiled at the end of a lost prior-restraint hearing"],
                    "must_not_know": ["That Solis is simultaneously preparing to fire Victor Delgado and buy Ray Mendoza's Scottsdale commercial note"],
                    "nested_tom": ["Glick believes Roman caught the exact warning in his voice about Wilmington buying seven days."],
                },
                "npc_claire": {
                    "knows": ["Prior restraint is dead and Hannah retains PM-27-014", "Expedited discovery puts any unlogged Roman-Hannah overlap under legal microscope"],
                    "falsely_believes": ["Strict compliance with Arthur Glick's disclosure log will completely neutralize Solis's discovery fishing"],
                    "hides": ["Real worry over what a well-funded opposition-research team might dig up about January 8-13"],
                    "must_not_know": ["That Solis's private investigators are already logging Chambers Street lobby cameras"],
                    "nested_tom": ["Claire believes Miriam Cho will keep Roman cleanly on his side of Chambers Street."],
                },
            },
            "cause_and_effect": "Beat 85 Keene's San Jose strike -> Because Arthur Glick uses NY AG notice and Exhibit 4-C to defeat prior restraint while losing a 7-day discovery sliver, Glick's warning about Wilmington buying time pushes Roman to call Valeria in Las Vegas immediately to inspect Rafael Solis's Strip hospitality holdings.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_arthur_glick",
                    "obvious_cliche_reaction": "Celebrate loudly as if beating prior restraint ended the entire season's conflict.",
                    "original_chosen_reaction": "State the victory clinically in one sentence, immediately pivot to the 7-day discovery sliver, and flag the eerie calm of Wilmington counsel.",
                    "new_light_reframe": "Foreshadows Rafael Solis's imminent corporate pivot without breaking Fog of War.",
                    "voice_fingerprint_check": "Seasoned First Amendment litigator dryness ('laughable under First Amendment precedent', 'one sliver open', 'bought himself seven days').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Recognizing the exact cadence of a high-stakes player buying time triggers immediate strategic focus on Solis's real balance sheet: five Vegas hotel groups.",
                    "whole_life_pressure": "Miriam filing Dennis's protective motion by 5:00 PM; checking account down to $4,100; needing a lawful Vegas compliance check from Valeria.",
                    "sensory_perceptions": {
                        "sight": "Cold Manhattan winter glare striping Miriam's stacked legal folders.",
                        "hearing": "The dry click of Arthur Glick's West 23rd Street bridge disconnecting.",
                        "touch_and_kinesthetics": "Crisp edge of Dennis's scanned subpoena under his thumb.",
                        "smell": "Black coffee and warm radiator dust.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Beat 58 watching Nadia Osei's Nevada Gaming Enforcement docket bring down Dante Morales in one clean public order."],
                    "emotions": {
                        "surface_emotion": "crisp_tactical_vigilance",
                        "hidden_underlying_emotion": "sharp_strategic_clarity_pointing_straight_toward_solis_nevada_hotel_licenses",
                    },
                    "needs": ["Call Valeria on a clean daylight compliance line to check Coral Gables Hospitality Ventures' Nevada Gaming Control exposure"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Litigator instinct immediately cross-checking Delaware discovery rules against Chief Levin's afternoon timetable.",
                    "whole_life_pressure": "Motion to quash Dennis's subpoena due before 5 PM; afternoon meeting at 28 Liberty Street with Marcus Levin at 3:15 PM.",
                    "sensory_perceptions": {
                        "sight": "Three legal pads open in parallel across her oak table.",
                        "hearing": "Siren wailing faintly down Broadway six floors below.",
                        "touch_and_kinesthetics": "Cold glass water tumbler resting near her wrist.",
                        "smell": "Paper ink and coffee.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Seeing a hospitality conglomerate pivot out of a failing subsidiary cleanly in 2021."],
                    "emotions": {
                        "surface_emotion": "focused_defensive_precision",
                        "hidden_underlying_emotion": "uneasy_sense_that_solis_is_already_two_moves_ahead_of_levin",
                    },
                    "needs": ["File Dennis's motion to quash and get Roman to 28 Liberty Street at 3:15 PM"],
                    "intentions": "Draft the California/Delaware protective motion while Roman steps downstairs for air and calls Las Vegas.",
                    "internal_monologue": "Arthur is right. Wilmington didn't fight hard enough for prior restraint. That means Rafael Solis is about to flip the board somewhere else before three o'clock.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Electric relief from crushing prior restraint sharpened by Claire's warning about 7-day discovery.",
                    "whole_life_pressure": "Fact-checking PM-27-014's Coral Gables corporate ownership table before 5:00 PM legal read.",
                    "sensory_perceptions": {
                        "sight": "Her paragraph-three disclosure glowing crisp on her West 23rd Street monitor.",
                        "hearing": "Claire closing the office blinds against bright January sun.",
                        "touch_and_kinesthetics": "Stiff neck loosening one inch after forty-eight hours of tension.",
                        "smell": "Black tea and newsroom paper.",
                        "taste": "Lemon seltzer.",
                    },
                    "triggered_memories": ["Beat 48 walking into Roman's cheap Phoenix motel room after another brutal legal day."],
                    "emotions": {
                        "surface_emotion": "sharp_vindicated_focus",
                        "hidden_underlying_emotion": "quiet_ache_wanting_one_honest_hour_with_roman_once_the_clock_clears_tonight",
                    },
                    "needs": ["Log any personal contact cleanly with Arthur Glick if she sees Roman tonight after work"],
                    "intentions": "Finish the Coral Gables corporate tree check and clear tonight's personal disclosure rule with Glick.",
                    "internal_monologue": "Prior restraint is dead. Now let's see if Arthur lets me have one plain dinner with the man without putting my notebooks on a platter.",
                    "offscreen_activity": "Completes fact-checking the Delaware shell hierarchy for PM-27-014 and formally asks Arthur Glick for written confirmation of off-docket personal dinner boundaries.",
                },
            ],
        },
        "screenplay_beat": {"script": s86},
        "player_handoff": {
            "active_dilemma": "Prior restraint is dead, yet Wilmington won 7 days of expedited discovery and looked suspiciously calm leaving court. You need Rafael Solis's own institutional pressure point before his counter-move lands.",
            "prompt": "Step out to the Chambers Street coffee kiosk at 1:10 PM EST (10:10 AM PST in Vegas) and call Valeria strictly on public compliance terms to ask what certified Exhibit 4-C does to Coral Gables Hospitality Ventures' Nevada hotel licenses.",
        },
    }
    beats.append((p86, b86))

    # =========================================================================
    # BEAT 87: Season 1 Distant Callback #3 - The Suitability Calendar
    # (Fri Jan 15, 2027, 1:10 PM EST / 10:10 AM PST / 18:10 UTC - Chambers St Sidewalk)
    # =========================================================================
    p87 = (
        "Two hours and forty minutes later at 1:10 PM EST (10:10 AM PST in Las Vegas), bitter wind whips down Chambers Street as I hold a paper cup of black coffee outside a corner kiosk and dial Valeria's compliance office in Las Vegas strictly on daylight terms. "
        "Bradford Keene's Wilmington brag keeps echoing: Rafael Solis chairs Coral Gables Hospitality Ventures backing five luxury hotel groups, including Strip properties. "
        "I keep my voice brisk above downtown traffic, asking zero favors and zero internal leaks: "
        "\"Morning, Valeria. Strictly public-record math again, zero Strip back-channels. "
        "My lawyer pulled certified Nevada Exhibit Four-C from your public index yesterday, and the countersignature on that forged three-fourteen a.m. Schedule C audio waiver belongs to Rafael Solis, chairman of Coral Gables Hospitality Ventures. "
        "Bradford Keene bragged yesterday that Solis backs five Vegas and Miami hotel syndicates. "
        "Tell me strictly what public Nevada Gaming Control suitability rules say when an equity principal of licensed Strip properties countersigns a forged vendor waiver inside an active NGC docket.\""
    )
    s87 = "\n".join([
        "EXT. CHAMBERS STREET COFFEE KIOSK - DAY",
        "",
        "Cold Manhattan wind pulls steam off Roman's paper cup. VALERIA (V.O.) goes utterly still for two beats on the Las Vegas line.",
        "",
        "ROMAN",
        f"Morning, Valeria. Strictly public-record math again, zero Strip back-channels. My lawyer pulled certified Nevada Exhibit Four-C from your public index yesterday, and the countersignature on that forged three-fourteen a.m. Schedule C audio waiver belongs to Rafael Solis, chairman of Coral Gables Hospitality Ventures. Bradford Keene bragged yesterday that Solis backs five Vegas and Miami hotel syndicates. Tell me strictly what public Nevada Gaming Control suitability rules say when an equity principal of licensed Strip properties countersigns a forged vendor waiver inside an active NGC docket. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'manhattan_sidewalk_chambers', 'emotional': 'crisp_tactical_vigilance -> razor_strategic_focus'}, 'Roman queries Valeria strictly on public Nevada Gaming suitability rules targeting Rafael Solis')}",
        "",
        "VALERIA (V.O.)",
        f"Hold on, Roman. Say that fund name one more time so I am sure my coffee didn't lie to me. Coral Gables Hospitality Ventures? Rafael Solis isn't just a passive Miami landlord, Roman. Public Nevada Gaming Commission licensing filings show Coral Gables holds minority equity and mezzanine debt across three boutique Strip towers, and their five-year suitability renewal packet hits Nadia Osei's licensing review panel next month, February twenty twenty-seven. {sc('M', 'person_or_agent', 'npc_valeria', 50, {'location': 'vegas_gaming_control_annex', 'emotional': 'amused_clinical_focus -> sharp_electrified_alertness', 'knowledge_gained': 'exhibit_4c_forged_waiver_bears_rafael_solis_countersignature_threatening_february_ngc_suitability_renewal'}, 'Valeria identifies Coral Gables February 2027 Nevada Gaming Control suitability renewal exposure')}",
        "",
        "A muted office door clicks shut on Valeria's Vegas end.",
        "",
        "VALERIA (V.O.)",
        f"Listen to me like an adult, Roman, because this is not Dante Morales losing a vendor badge. Under Nevada Revised Statutes Chapter Four Sixty-Three, any equity principal tied to a forged instrument inside a public Gaming Control enforcement exhibit like NGC-26-4092 triggers a mandatory suitability show-cause hearing. If Nadia Osei freezes Coral Gables's February suitability clearance, three hundred million dollars in Strip refinancing locks up overnight. {sc('W', 'object', 'obj_ngc_suitability_calendar', 75, {'spatial_location': 'nevada_gaming_control_public_licensing_calendar', 'functional_or_digital_state': 'coral_gables_hospitality_ventures_february_2027_strip_suitability_renewal_vulnerable_to_exhibit_4c_show_cause'}, 'Public Nevada Gaming suitability calendar reveals Solis $300M Strip refinancing pressure point')}",
        "",
        "VALERIA (V.O.)",
        "Which also means you need to hear my warning cleanly before you smile. Rafael Solis does not fight with Yelp bots or clumsy Strip couriers. The second he suspects Exhibit Four-C is walking toward Nevada Gaming Control, he will cut Victor Delgado loose as a sacrificial idiot and come straight at your landlord, your friends, and your reporter with clean corporate knives. Do not pull Nadia Osei's public filing lever unless you are ready to fly back to Las Vegas and swear to it under your own name.",
    ])
    b87 = {
        "turn_metadata": {
            "beat_id": 87,
            "scene_title": "The Suitability Calendar",
            "location_id": "loc_manhattan_sidewalk_chambers",
            "in_world_timestamp": "2027-01-15T18:10:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 | 1:10 PM EST / 10:10 AM PST (18:10 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 40 minutes",
            "calendar_check": "Advances monotonically +2h40m from Beat 86 (2027-01-15T15:30:00Z) to 2027-01-15T18:10:00Z (1:10 PM EST).",
            "why_cut_here": "Weaves Season 1's Nevada Gaming Control / Nadia Osei / Valeria thread straight into Season 2's core leverage point: Coral Gables's $300M February 2027 Strip suitability renewal, paired with Valeria's chillingly accurate prophecy of how Solis fights back.",
            "dramaturgy_pulse": {
                "beat_function": "information_reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to know Rafael Solis's lawful institutional vulnerability in Nevada; Valeria gives him the public NRS 463 suitability rule and warns him of the brutal price of pulling it.",
                    "what_if_they_fail": "Solis bleeds Roman, Dennis, Camila, and Ray dry in multi-state civil litigation while launching Ghost Roster offshore.",
                    "why_now": "1:10 PM EST, two hours before Roman's 3:15 PM follow-up with Marcus Levin at 28 Liberty Street.",
                },
                "value_charge_flip": "leverage against Rafael Solis: seemingly untouchable billionaire -> exposed to a $300M February 2027 Nevada Gaming suitability freeze, at the cost of total corporate retaliation",
                "active_opposition_and_clock": "February 2027 NGC suitability renewal window; Solis's imminent corporate counter-strike already moving off-screen.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Rafael Solis's true crown jewel isn't a $199/month dating app; it is $300M in Nevada Strip hotel refinancing up for February suitability review. SHOULD: Verify whether Solis is already cutting Victor Delgado loose to protect his Nevada licenses.",
            "pressure_and_dilemma": "Pulling the Nevada Gaming Control suitability lever forces Roman to walk back onto the Las Vegas Strip under his own sworn name while triggering Solis's full corporate fury.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Connects the Miami AI voice-clone funnel directly back to Season 1's Las Vegas Gaming Control jurisdiction via Exhibit 4-C.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman keeps Valeria's Nevada suitability insight completely separate from Hannah's desk.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Firewall holds cleanly on both coasts.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Certified Exhibit 4-C now carries $300M suitability consequences far beyond a $500k Delaware fee-shifting suit.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Valeria explicitly warns that Solis will come after Roman's reporter with clean institutional knives.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Certified Exhibit 4-C bears Rafael Solis's countersignature", "Coral Gables Hospitality Ventures faces a February 2027 NRS 463 suitability renewal across three Strip boutique towers", "A show-cause hearing could freeze $300M in refinancing"],
                    "falsely_believes": ["Solis hasn't yet moved to dump Victor Delgado as a sacrificial scapegoat"],
                    "hides": ["Sharp thrill mixed with genuine concern for Roman's quiet Scottsdale life"],
                    "must_not_know": ["About Hannah's 40 hours of scraped audio or Dennis's San Jose CFAA subpoena"],
                    "nested_tom": ["Valeria believes Roman understands that touching Nadia Osei's suitability docket drags him straight back to Las Vegas."],
                },
            },
            "cause_and_effect": "Beat 86 Glick's warning about Wilmington buying time -> Because Roman calls Valeria strictly on public compliance rules, she uncovers Coral Gables's $300M February 2027 Strip suitability renewal and warns Solis will sacrifice Delgado -> Sets up Beat 88's chilling confirmation inside 28 Liberty Street.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Offer to leak Nadia Osei's confidential licensing files to Roman immediately.",
                    "original_chosen_reaction": "Stay 100% lawful citing public NRS Chapter 463 suitability calendars, diagnose Solis's exact corporate playbook coldly, and warn Roman he'll have to testify in Las Vegas under his own name.",
                    "new_light_reframe": "Elevates Valeria into a sharp institutional ally while setting up Season 2 Act III's inevitable return to Las Vegas.",
                    "voice_fingerprint_check": "Crisp Las Vegas gaming-compliance command ('NRS Chapter Four Sixty-Three', 'sacrificial idiot', 'clean corporate knives').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "The thought of stepping back into Las Vegas after swearing it off in Beat 64 sits heavy and ironic, yet NRS 463 is the first real leverage big enough to make Rafael Solis bleed.",
                    "whole_life_pressure": "3:15 PM follow-up at 28 Liberty Street with Miriam Cho, Camila, and Marcus Levin; freezing wind numbing his coffee hand.",
                    "sensory_perceptions": {
                        "sight": "Gray steam curling off a Chambers Street manhole cover past hurried financial-district coats.",
                        "hearing": "Valeria's crisp Vegas caution cutting clean over city bus brakes.",
                        "touch_and_kinesthetics": "Warm cardboard coffee cup clutched against winter chill.",
                        "smell": "Roasted street pretzels, wet asphalt, and dark coffee.",
                        "taste": "Hot bitter coffee.",
                    },
                    "triggered_memories": ["Beat 59 shaking Tarek's hand off Sahara Avenue thinking he was done with Nevada forever."],
                    "emotions": {
                        "surface_emotion": "razor_strategic_focus",
                        "hidden_underlying_emotion": "grim_recognition_that_vegas_never_fully_lets_go_until_the_ledger_is_settled",
                    },
                    "needs": ["Walk into 28 Liberty Street at 3:15 PM ready for Solis's first corporate counter-move"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Compliance instincts firing on all cylinders seeing a Strip mezzanine lender linked to a forged vendor waiver.",
                    "whole_life_pressure": "11:00 AM Mirage executive licensing briefing; pulling public Coral Gables filing numbers legally.",
                    "sensory_perceptions": {
                        "sight": "Bright Nevada winter light reflecting off the Strip skyline beyond her compliance blinds.",
                        "hearing": "Soft hum of her desktop printer spitting out public Nevada Gaming Commission hearing dates.",
                        "touch_and_kinesthetics": "Laminated senior badge cool against her blazer.",
                        "smell": "Clean cedar and fresh toner.",
                        "taste": "Mineral water.",
                    },
                    "triggered_memories": ["Beat 58 watching Nadia Osei stamp Dante Morales's revocation order in two minutes flat."],
                    "emotions": {
                        "surface_emotion": "sharp_electrified_alertness",
                        "hidden_underlying_emotion": "quiet_respect_that_roman_never_asked_her_to_bend_a_single_rule",
                    },
                    "needs": ["Keep her inquiry strictly logged as public-calendar research and watch Nadia Osei's February docket"],
                    "intentions": "Flag the public February suitability docket dates quietly on her own desk calendar.",
                    "internal_monologue": "Rafael Solis countersigned a forged waiver inside NGC-26-4092 one month before his Strip suitability renewal. God help him if Nadia Osei gets sworn proof.",
                    "offscreen_activity": "Checks the public Nevada Gaming Control Commission February 2027 suitability hearing schedule for Coral Gables Hospitality Ventures.",
                },
            ],
        },
        "screenplay_beat": {"script": s87},
        "player_handoff": {
            "active_dilemma": "Valeria just uncovered Coral Gables's $300M February 2027 Nevada Gaming suitability vulnerability AND warned that Rafael Solis will sacrifice Victor Delgado to hit back with clean corporate knives.",
            "prompt": "Step into 28 Liberty Street at 3:20 PM EST beside Miriam Cho and Camila Duarte as Marcus Levin walks in grim-faced holding Rafael Solis's first Midpoint Reversal strike.",
        },
    }
    beats.append((p87, b87))

    # =========================================================================
    # BEAT 88: Midpoint Reversal Strike #1 - The Sacrificial Pawn
    # (Fri Jan 15, 2027, 3:20 PM EST / 20:20 UTC - 28 Liberty St Conference Room)
    # =========================================================================
    p88 = (
        "Two hours and ten minutes later at 3:20 PM EST, back inside 28 Liberty Street's fluorescent conference room beside Miriam Cho and Camila Duarte, Chief Marcus Levin drops two fresh legal filings onto the oak table while a live business-wire alert glows on Camila's phone. "
        "Valeria's warning came true to the minute: at 2:00 PM, Biscayne Holdings publicly terminated Victor Delgado for cause as a 'rogue product VP,' voluntarily shut down Velvet Live's U.S. app, and issued automatic Chase refunds to Evan Prieto and the two New York complainants. "
        "Simultaneously, Camila's phone buzzes with an actual Delaware federal civil complaint filed by Bradford Keene naming both Camila Duarte and Dennis Chen for $1.2 million. "
        "I stare flatly across the oak table at Marcus Levin without raising my voice: "
        "\"Don't let Rafael Solis's white-shoe firm play you with a Friday afternoon press release, Marcus. "
        "Firing Victor Delgado and refunding Evan Prieto's Chase card is textbook regulatory theater designed to kill your emergency injunction while Solis spins Ghost Roster Beta Two-Point-One's trained weights offshore beyond your subpoena reach. "
        "Tell me straight whether those voluntary refunds just delayed your emergency TRO by six months, and Camila, read me every name sitting on that new Delaware federal caption.\""
    )
    s88 = "\n".join([
        "INT. 28 LIBERTY STREET CONFERENCE ROOM - AFTERNOON",
        "",
        "MARCUS LEVIN drops a thick letterhead brief from Sloane, Park & Heller onto the oak table while CAMILA DUARTE reads a federal PACER alert on her phone.",
        "",
        "ROMAN",
        f"Don't let Rafael Solis's white-shoe firm play you with a Friday afternoon press release, Marcus. Firing Victor Delgado and refunding Evan Prieto's Chase card is textbook regulatory theater designed to kill your emergency injunction while Solis spins Ghost Roster Beta Two-Point-One's trained weights offshore beyond your subpoena reach. Tell me straight whether those voluntary refunds just delayed your emergency TRO by six months, and Camila, read me every name sitting on that new Delaware federal caption. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'ny_ag_proffer_room', 'emotional': 'razor_strategic_focus -> stark_cold_urgency'}, 'Roman diagnoses Rafael Solis sacrificial-VP corporate pivot immediately inside 28 Liberty Street')}",
        "",
        "MARCUS LEVIN",
        f"Yes, Mr. Halek, it just kneecapped my emergency injunction completely. Sloane, Park & Heller represented on the record at two-thirty that Biscayne fired Victor Delgado for unauthorized scraping, shut Velvet Live's U.S. billing down voluntarily, and refunded every New York complainant in full. No judge in Manhattan grants an emergency TRO against a shuttered app making voluntary restitution. My docket just stretched from a Tuesday raid into a nine-month civil audit. {sc('M', 'person_or_agent', 'npc_delgado', 75, {'location': 'brickell_miami_glass_office', 'emotional': 'rattled_vindictive_venom -> publicly_disgraced_scapegoat_fury', 'social_relational': 'fired_for_cause_by_rafael_solis_as_sacrificial_rogue_vp'}, 'Rafael Solis fires Victor Delgado publicly and shutters Velvet Live U.S. storefront to stall NY AG TRO')}",
        "",
        "Camila turns her phone screen flat across the oak, pale but razor-steady.",
        "",
        "CAMILA DUARTE",
        f"And while they played choirboy for your office, Chief, Bradford Keene filed a real federal civil complaint in Delaware fifteen minutes ago: trade-secret misappropriation and CFAA conspiracy demanding one-point-two million dollars in damages. Named defendants: Camila Duarte, Dennis Chen, and Maya's San Jose acoustics LLC. Plus an emergency asset-freeze notice hitting my Boston consulting retainer. Look at the offshore assignment footnote on page nine, Mr. Halek: Biscayne already transferred the Ghost Roster Beta Two-Point-One model weights yesterday to a Cayman licensing shell called Aurelia Voice Systems. {sc('W', 'object', 'obj_delaware_federal_complaint', 100, {'spatial_location': 'us_district_court_delaware_and_camila_inbox', 'functional_or_digital_state': '1_2m_federal_cfaa_trade_secret_suit_naming_camila_duarte_dennis_chen_and_maya_llc_while_ghost_roster_weights_shift_to_cayman_aurelia_shell'}, 'Keene files $1.2M federal suit against Camila, Dennis, and Maya while Solis moves Ghost Roster weights offshore')}",
        "",
        "MIRIAM CHO",
        f"That is why Wilmington didn't sweat losing prior restraint at ten-thirty. Solis threw Victor Delgado under the bus, took the U.S. storefront offline to freeze Marcus's office, moved Hannah's scraped voice weights to the Caymans, and dropped a million-dollar federal hammer on your two technical witnesses before five o'clock Friday. {sc('M', 'person_or_agent', 'npc_marcus_levin', 50, {'emotional': 'irritated_blunt_authority -> grim_outmaneuvered_frustration'}, 'Levin recognizes Solis white-shoe counsel just stalled the NY AG emergency injunction')}",
        "",
        "MARCUS LEVIN",
        "Get your witnesses local Delaware counsel by Monday, Miriam. Unless someone hands me sworn proof that Cayman shell is still piping data through U.S. hospitality servers, my hands are tied until spring.",
    ])
    b88 = {
        "turn_metadata": {
            "beat_id": 88,
            "scene_title": "The Sacrificial Pawn",
            "location_id": "loc_ny_ag_proffer_room",
            "in_world_timestamp": "2027-01-15T20:20:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 | 3:20 PM EST (20:20 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 10 minutes",
            "calendar_check": "Advances monotonically +2h10m from Beat 87 (2027-01-15T18:10:00Z) to 2027-01-15T20:20:00Z (3:20 PM EST).",
            "why_cut_here": "Delivers the first devastating institutional blow of the Season 2 Midpoint Reversal: Rafael Solis sacrifices Victor Delgado cleanly, voluntarily shutters Velvet Live to kneecap Marcus Levin's TRO, moves Ghost Roster v2.1 offshore to Cayman shell Aurelia Voice Systems, and slaps Camila, Dennis, and Maya with a $1.2M Delaware federal lawsuit.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Miriam want Marcus Levin to hold emergency enforcement pressure on Coral Gables; Levin admits Solis's voluntary shutdown and refunds legally stripped his TRO.",
                    "what_if_they_fail": "Solis buries Camila, Dennis, and Maya under $1.2M federal litigation while launching Hannah's scraped voice offshore.",
                    "why_now": "3:20 PM EST Friday, minutes after Solis's press release and Keene's federal PACER filing dropped simultaneously.",
                },
                "value_charge_flip": "regulatory & civil momentum: rising -> brutally inverted as Solis stalls the AG and hits Roman's allies with $1.2M federal litigation",
                "active_opposition_and_clock": "$1.2M Delaware federal complaint against Camila, Dennis, and Maya; Ghost Roster weights already transferred to Cayman shell Aurelia Voice Systems; NY AG stalled until spring unless a U.S. server link is proved.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Rafael Solis just executed a textbook white-collar corporate pivot that freezes state enforcement while crushing Roman's technical witnesses in private federal court. SHOULD: Prove Aurelia Voice Systems still touches U.S. hospitality servers and hit Solis's Nevada gaming licenses.",
            "pressure_and_dilemma": "Watch his friends absorb a $1.2 million federal lawsuit over a weekend while the NY AG's hands sit legally tied until spring.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Velvet Live shutters domestically as a decoy while Ghost Roster Beta v2.1 (including Hannah's 40 hours) transfers offshore to Aurelia Voice Systems.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "The sudden shutdown of Velvet Live threatens to blunt PM-27-014's headline urgency on West 23rd Street too.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman still cannot share Levin's stall or Camila's federal caption with Hannah.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Schedule C is abandoned in favor of a $1.2M federal trade-secret & CFAA suit exploiting Levin's civil carve-out.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Moving Hannah's scraped audio to Cayman shell Aurelia Voice Systems leaves her voice unshielded even after she waived civil standing.",
                },
            ],
            "who_knows_what": {
                "npc_marcus_levin": {
                    "knows": ["Solis fired Delgado, shuttered Velvet Live U.S., and refunded complainants to kill the NY AG TRO", "Ghost Roster weights shifted to Cayman shell Aurelia Voice Systems", "He needs sworn proof of a U.S. server link to reopen emergency enforcement"],
                    "falsely_believes": ["Solis actually severed all U.S. hotel network pipes when transferring the weights to Cayman"],
                    "hides": ["Sharp professional sting at getting outmaneuvered on a Friday afternoon by Sloane, Park & Heller"],
                    "must_not_know": ["About Valeria's February 2027 Nevada Gaming Control suitability renewal lead"],
                    "nested_tom": ["Levin believes Miriam Cho knows Roman will need serious private defense money before Monday."],
                },
                "npc_camila_duarte": {
                    "knows": ["She, Dennis Chen, and Maya's LLC are named in a $1.2M Delaware federal complaint", "Her Boston consulting retainer is targeted by an asset-freeze notice", "Ghost Roster weights moved to Aurelia Voice Systems"],
                    "falsely_believes": ["She is completely ruined financially unless Miriam finds pro-bono Delaware counsel"],
                    "hides": ["Ice-cold shock staring at the $1.2 million demand on her phone screen"],
                    "must_not_know": ["That Rafael Solis is about to offer Roman a global release trading her $24k bonus for Roman's silence"],
                    "nested_tom": ["Camila believes Levin regrets lecturing her yesterday now that Sloane, Park & Heller just boxed his bureau in."],
                },
            },
            "cause_and_effect": "Beat 87 Valeria's warning -> Because Rafael Solis executes a clean corporate pivot firing Delgado, refunding users, shifting Ghost Roster offshore, and suing Camila/Dennis/Maya for $1.2M, the NY AG emergency injunction stalls -> Leaves both Roman and Hannah reeling by Friday evening.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcus_levin",
                    "obvious_cliche_reaction": "Pound the table and vow to arrest Rafael Solis tonight regardless of jurisdiction.",
                    "original_chosen_reaction": "Admit clinically that voluntary refunds and a shuttered U.S. storefront legally stripped his emergency TRO, setting a precise evidentiary bar (proof of a U.S. server pipe) to reopen action.",
                    "new_light_reframe": "Demonstrates why institutional white-collar opposition is genuinely terrifying in prestige drama.",
                    "voice_fingerprint_check": "Grounded NY AG institutional realism ('kneecapped my emergency injunction', 'voluntary restitution', 'my hands are tied until spring').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching a billion-dollar hospitality firm effortlessly flip a winning hand into a $1.2M federal hammer on Dennis, Maya, and Camila drives home the exact scale of what he stepped into.",
                    "whole_life_pressure": "Dennis and Maya's defense costs; Ray Mendoza still exposed in Scottsdale; Hannah texting strictly off-docket after Glick approved a logged personal dinner.",
                    "sensory_perceptions": {
                        "sight": "The crisp $1,200,000 caption glowing white on Camila's dark phone glass.",
                        "hearing": "Levin's folder slapping flat onto the oak table.",
                        "touch_and_kinesthetics": "Cold chill settling across his shoulders beneath his charcoal suit.",
                        "smell": "Stale fluorescent air and dry paper.",
                        "taste": "Bitter dry mouth.",
                    },
                    "triggered_memories": ["Beat 85 hearing Maya's anger over her six-year acoustics business."],
                    "emotions": {
                        "surface_emotion": "stark_cold_urgency",
                        "hidden_underlying_emotion": "heavy_guilt_over_dennis_maya_and_camila_paired_with_stubborn_refusal_to_fold",
                    },
                    "needs": ["Coordinate emergency defense triage with Miriam Cho, then meet Hannah strictly off-docket tonight after she logs the personal contact with Arthur Glick"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_camila_duarte",
                    "entity_type": "human",
                    "unconscious_effects": "Survival intellect locking down hard against panic as her Boston consulting retainer freezes.",
                    "whole_life_pressure": "Mother's Quincy medical bill; $1.2M Delaware federal caption bearing her name.",
                    "sensory_perceptions": {
                        "sight": "Page nine's offshore assignment to 'Aurelia Voice Systems' glaring under fluorescent bulbs.",
                        "hearing": "Miriam's fast pen scratching Delaware local-counsel phone numbers.",
                        "touch_and_kinesthetics": "Phone edge pressed stiffly between her thumb and forefinger.",
                        "smell": "Cold wool and office toner.",
                        "taste": "Flat water.",
                    },
                    "triggered_memories": ["Watching her Boston startup's bankruptcy judge sign over her speech-recovery patents in ninety seconds."],
                    "emotions": {
                        "surface_emotion": "ice_cold_controlled_shock",
                        "hidden_underlying_emotion": "burning_fury_that_solis_stole_her_code_offshore_and_billed_her_a_million_dollars_for_telling_the_truth",
                    },
                    "needs": ["Retain Delaware defense counsel and trace Aurelia Voice Systems' U.S. server endpoints"],
                    "intentions": "Stay at Miriam Cho's office until 6:30 PM mapping Aurelia's public API gateways.",
                    "internal_monologue": "One-point-two million dollars and an offshore transfer to Aurelia Voice Systems. Fine, Rafael. You didn't scrub the hotel-gateway handshakes before firing me.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "Humiliation and venomous shock after Coral Gables security escorted him out of Brickell at 2:00 PM.",
                    "whole_life_pressure": "Cardboard box of desk items in his trunk; corporate severance withheld pending 'internal review.'",
                    "sensory_perceptions": {
                        "sight": "His own termination press release trending on Miami tech feeds.",
                        "hearing": "Rain pounding his sedan roof in a Brickell garage.",
                        "touch_and_kinesthetics": "Steering wheel hot beneath his stiff palms.",
                        "smell": "Leather upholstery and cologne.",
                        "taste": "Warm lukewarm espresso.",
                    },
                    "triggered_memories": ["Beat 76 grinning on screen telling Roman he had three thousand subscribers paying two hundred bucks a month."],
                    "emotions": {
                        "surface_emotion": "publicly_disgraced_scapegoat_fury",
                        "hidden_underlying_emotion": "terrified_realization_that_rafael_solis_just_hung_every_felony_around_his_neck",
                    },
                    "needs": ["Hire a Miami criminal-defense lawyer before Marcus Levin comes after him personally"],
                    "intentions": "Call his Miami defense counsel and pull his personal backup copies of Solis's 2023 emails.",
                    "internal_monologue": "Rogue product VP? Solis countersigned Schedule C himself and hung me out to dry on the wire. He thinks I didn't keep my own copies?",
                    "offscreen_activity": "Calls a Miami criminal defense lawyer from his parked car in Brickell after Coral Gables security escorts him out of his office.",
                },
            ],
        },
        "screenplay_beat": {"script": s88},
        "player_handoff": {
            "active_dilemma": "Rafael Solis just sacrificed Victor Delgado, froze the NY AG's TRO, shifted Ghost Roster offshore, and slapped Camila, Dennis, and Maya with a $1.2M federal suit. At 6:45 PM, Hannah texts that Arthur Glick logged a strictly off-docket personal dinner near Chambers Street.",
            "prompt": "Meet Hannah at 7:15 PM EST in a quiet Tribeca corner booth near Chambers Street with both phones off the table and zero work folders, ready for raw, unvarnished honesty after three brutal days behind the wall.",
        },
    }
    beats.append((p88, b88))

    # =========================================================================
    # BEAT 89: Interpersonal Friction & Emotional Parity - Strictly Off the Docket
    # (Fri Jan 15, 2027, 7:15 PM EST / Sat 00:15 UTC - Quiet Tribeca Corner Booth)
    # =========================================================================
    p89 = (
        "Three hours and fifty-five minutes later at 7:15 PM EST, wet snow drifts past steamed front glass inside a quiet, unglamorous Tribeca corner booth three blocks from my Chambers Street hotel. "
        "Arthur Glick logged this personal dinner in writing under the firewall exception, so zero notebooks sit on the scarred wood and both phones lie silenced inside our coat pockets. "
        "Hannah sits across from me in a dark charcoal turtleneck, tired shadows under her eyes after seeing Biscayne's press release try to turn her flagship investigation into yesterday's rogue-VP footnote, and I can feel three days of formal glass-wall stiffness vibrating between us. "
        "I set my glass of water down plainly and meet her guarded stare without softening a single syllable: "
        "\"Zero case talk, zero names, zero witnesses, and Arthur Glick has the exact restaurant receipt logged in writing. "
        "Before we order two bowls of pasta and pretend we are polite adults who barely survived a normal Friday, say whatever you have been biting back since four-fifteen yesterday afternoon. "
        "You snapped across Claire's mahogany table like I owed you an apology for staying silent, and if you are furious at how ugly this wall feels, put it on the wood right now instead of freezing me out across dinner.\""
    )
    s89 = "\n".join([
        "INT. TRIBECA CORNER BOOTH - NIGHT",
        "",
        "Wet snow sticks to steamed front glass. HANNAH wraps her hands around a warm porcelain mug across from Roman, zero phones on the wood.",
        "",
        "ROMAN",
        f"Zero case talk, zero names, zero witnesses, and Arthur Glick has the exact restaurant receipt logged in writing. Before we order two bowls of pasta and pretend we are polite adults who barely survived a normal Friday, say whatever you have been biting back since four-fifteen yesterday afternoon. You snapped across Claire's mahogany table like I owed you an apology for staying silent, and if you are furious at how ugly this wall feels, put it on the wood right now instead of freezing me out across dinner. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'tribeca_corner_booth', 'emotional': 'stark_cold_urgency -> raw_direct_candor'}, 'Roman refuses polite tension and invites Hannah unvarnished friction strictly off-docket')}",
        "",
        "Hannah sets her mug down sharply enough to slosh tea across the saucer.",
        "",
        "HANNAH",
        f"You want it on the wood? Fine. I wasn't mad you kept your mouth shut at Liberty Street, Roman. I was furious because I sat there listening to a fake machine imitate my own laugh in front of my boss, looked up, and saw you sitting stone-still on the far side of the table like a martyr absorbing every hit alone! You packed your duffel in freezing sleet without asking me, booked a ninety-dollar shoebox on Chambers Street, and every time the heat climbs ten degrees your shoulders go rigid and you lock me outside the door to protect me! {sc('M', 'person_or_agent', 'npc_hannah', 50, {'location': 'tribeca_corner_booth', 'emotional': 'icily_stung_defiance -> fierce_unguarded_friction'}, 'Hannah confronts Roman sharply over his lone-protector withdrawal reflex')}",
        "",
        "She leans forward an inch, lowering her voice as a waiter passes.",
        "",
        "HANNAH",
        "Don't sit there nodding politely either, Halek. Tell me you didn't feel that same sick helplessness today watching big money try to scrub our work off the front page by firing one idiot on a Friday afternoon. Because I spent twelve hours trying to look completely untouched for Claire and Arthur, and the only person in this whole freezing city who actually knows what my real voice sounds like has been standing behind six inches of legal glass since Tuesday.",
        "",
        "Hannah exhales slowly, her fingers uncurling flat against the scarred table.",
        "",
        "HANNAH",
        f"There. Nothing about dockets, nothing about filings, zero breach of Arthur's precious memo. Just me admitting I hated hearing a synthetic ghost wear my name, and I hated walking past your quiet chair in Conference Room B pretending I didn't want to grab your collar the second Claire shut the door. So drop the calm stoic statue act for tonight, Roman. Eat dinner with me like a real man who is tired too. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'fierce_unguarded_friction -> raw_stripped_warmth', 'social_relational': 'breaks_four_day_firewall_chill_through_mutual_honesty_without_leaking_work'}, 'Hannah raw honesty dissolves four days of cold formal distance while honoring every firewall rule')}",
    ])
    b89 = {
        "turn_metadata": {
            "beat_id": 89,
            "scene_title": "Strictly Off the Docket",
            "location_id": "loc_tribeca_corner_booth",
            "in_world_timestamp": "2027-01-16T00:15:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 | 7:15 PM EST (2027-01-16 00:15 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 55 minutes",
            "calendar_check": "Advances monotonically +3h55m from Beat 88 (2027-01-15T20:20:00Z) to 2027-01-16T00:15:00Z (7:15 PM EST).",
            "why_cut_here": "Delivers raw, earned adult friction honoring both `trg_s2_brooklyn_firewall_fracture` exception #1 (zero work talk, Glick-logged personal dinner) and genuine relational honesty, clearing the emotional ground for Beat 90's consensual intimacy.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Hannah to drop cold polite distance and name her anger plainly; Hannah wants Roman to drop his stoic lone-martyr armor and admit he is bruised too.",
                    "what_if_they_fail": "They survive the legal firewall only to let unspoken resentment hollow out their partnership.",
                    "why_now": "7:15 PM EST Friday, hours after Biscayne's press release and thirty hours after Hannah heard her own synthetic laugh.",
                },
                "value_charge_flip": "relational distance: cold formal guard -> cracked wide open into stripped, mutual adult parity",
                "active_opposition_and_clock": "7-day Delaware expedited discovery shadow (kept clean via Glick's written log); Rafael Solis's private opposition-research team quietly watching Lower Manhattan off-screen.",
                "someone_behaves_badly": "Hannah sloshes tea onto the saucer and calls out Roman's stoic lone-protector armor sharply ('every time the heat climbs ten degrees your shoulders go rigid and you lock me outside the door').",
            },
            "core_problem": "IS: Protecting each other's craft behind a legal firewall has left both adults bruised and isolated under Solis's pressure. SHOULD: Honesty without leaking a single case fact lets them stand as equals instead of polite witnesses.",
            "pressure_and_dilemma": "Claim one real, unperformed human evening strictly off the docket knowing Monday's war is already bearing down on both of them.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Emotional fallout of hearing her own counterfeit laugh drives Hannah's craving for real, unperformed human presence.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Honors the Season 2 pact's core clause: zero polite distance hiding real doubt.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Operates strictly inside exception #1 (logged personal non-work contact with zero leads exchanged).",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Kept completely off the dinner table per firewall rules.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Hannah vents the human toll of waiving personal standing without mentioning a single legal strategy.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Arthur Glick logged this personal dinner in writing", "Biscayne publicly fired Victor Delgado to blunt news urgency", "She hates feeling locked outside Roman's stoic armor"],
                    "falsely_believes": ["Logging the dinner cleanly with Arthur Glick prevents Solis's team from twisting a night at Chambers Street into a media scandal"],
                    "hides": ["How badly she wants to stay with him tonight after thirty hours of hearing a counterfeit version of her own voice"],
                    "must_not_know": ["About Keene's $1.2M federal suit against Camila/Dennis/Maya or Valeria's February 2027 Nevada suitability lead"],
                    "nested_tom": ["Hannah believes Roman thinks she only snapped yesterday because of Claire's scrutiny rather than missing his actual presence."],
                },
            },
            "cause_and_effect": "Beat 88 Solis's corporate pivot -> Because both adults refuse polite firewall distance while obeying Glick's zero-work-talk rule, Hannah's candid challenge dissolves four days of chill -> Leads directly into Beat 90's consensual adult night at Chambers Street.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Apologize meekly for snapping yesterday and let Roman play quiet gallant protector.",
                    "original_chosen_reaction": "Slosh her tea, diagnose Roman's stoic lone-martyr reflex with surgical accuracy, and demand he stop acting untouched when they are both taking real hits.",
                    "new_light_reframe": "Creates genuine adult parity so Beat 90's intimacy feels earned, fierce, and mutual.",
                    "voice_fingerprint_check": "Pure Hannah Cole edge ('ninety-dollar shoebox', 'synthetic ghost wear my name', 'calm stoic statue act').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hannah calling out his stoic withdrawal hits an old, unguarded nerve cleanly, letting tension drain from his shoulders for the first time since Tuesday.",
                    "whole_life_pressure": "Knowing Dennis, Maya, and Camila were just sued for $1.2M while unable to breathe a word of it across this booth.",
                    "sensory_perceptions": {
                        "sight": "Snowflakes melting into bright silver beads down steamed Tribeca glass behind Hannah's dark turtleneck.",
                        "hearing": "Low clatter of forks and Hannah's candid, lowered voice.",
                        "touch_and_kinesthetics": "Warm wooden booth seat after hours in freezing streets.",
                        "smell": "Garlic, olive oil, and wet winter wool.",
                        "taste": "Clean cold water.",
                    },
                    "triggered_memories": ["Beat 53 sitting on the Scottsdale courtyard bench swearing off noble martyr theater."],
                    "emotions": {
                        "surface_emotion": "raw_direct_candor",
                        "hidden_underlying_emotion": "deep_relief_being_seen_cleanly_without_armor_or_performance",
                    },
                    "needs": ["Meet Hannah honestly without stoic armor and walk back through the snow to Chambers Street together"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Saying the blunt truth aloud finally breaks the sick claustrophobia left behind by hearing her own scraped audio yesterday.",
                    "whole_life_pressure": "Saturday morning fact-check pass on PM-27-014; Crown Heights laundry waiting; snow soaking through her boots.",
                    "sensory_perceptions": {
                        "sight": "Roman's steady eyes actually softening out of legal-warfare stillness across the wood.",
                        "hearing": "Soft jazz murmur behind kitchen clatter.",
                        "touch_and_kinesthetics": "Heat from her tea mug warming chilled fingertips.",
                        "smell": "Fresh basil, bread, and snow air every time the door opens.",
                        "taste": "Earl Grey.",
                    },
                    "triggered_memories": ["Beat 71 clicking the paper lamp dark in Brooklyn before Monday ever arrived."],
                    "emotions": {
                        "surface_emotion": "raw_stripped_warmth",
                        "hidden_underlying_emotion": "fierce_unguarded_desire_to_reclaim_real_human_closeness_tonight",
                    },
                    "needs": ["Eat unhurried dinner and leave the synthetic noise of Manhattan behind for one real night"],
                    "intentions": "Watch Roman's reaction and walk back to his plain Chambers Street room through the snow.",
                    "internal_monologue": "Good. He didn't flinch or feed me a smooth line. One plain dinner, zero work folders, and tonight I am not taking the 2 train home alone.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s89},
        "player_handoff": {
            "active_dilemma": "Four days of firewall chill just broke cleanly over dinner without leaking a single case fact. Outside, snow falls quiet across Chambers Street.",
            "prompt": "Step into Beat 90 at 9:30 PM EST inside your narrow $90 Chambers Street hotel room, both phones face-down across the dresser, claiming an unhurried, deeply consensual adult sensual sequence (50% non-graphic soft-erotic prose / 50% crisp HBO fade-to-black).",
        },
    }
    beats.append((p89, b89))

    # =========================================================================
    # BEAT 90: Consensual Adult Intimacy - Real Breath, Zero Clone
    # (Fri Jan 15, 2027, 9:30 PM EST / Sat 02:30 UTC - Chambers St Hotel Room)
    # (50% Non-Graphic Soft-Erotic Literary Prose / 50% Crisp HBO Fade-to-Black)
    # =========================================================================
    p90 = (
        "Two hours and fifteen minutes later at 9:30 PM EST (Saturday 02:30 UTC), snow drifts silently past the narrow brick air-shaft window of my plain ninety-dollar Chambers Street hotel room while the corner radiator ticks warm against the winter draft. "
        "Both phones rest face-down on the scarred dresser ten feet away, every briefcase and folder zipped shut in the closet. "
        "I peel off my damp wool coat beside the small bedside lamp, step close as Hannah unbuttons hers, and rest my warm palms gently along the sides of her neck while my thumb brushes the soft skin below her ear, speaking low against her cheek: "
        "\"No penthouse suite, no glass conference table, and no software anywhere on earth that knows the heat of your skin right here. "
        "You don't have to hold your shoulders up for Claire or Wilmington or me tonight, Hannah. "
        "Stay right here against me, slow and real, and let me kiss every ounce of that ugly week off your throat.\""
    )
    s90 = "\n".join([
        "INT. CHAMBERS STREET HOTEL ROOM - NIGHT",
        "",
        "Low bedside lamp glow warms plaster walls as Roman's palms cradle HANNAH's neck and jaw.",
        "",
        "ROMAN",
        f"No penthouse suite, no glass conference table, and no software anywhere on earth that knows the heat of your skin right here. You don't have to hold your shoulders up for Claire or Wilmington or me tonight, Hannah. Stay right here against me, slow and real, and let me kiss every ounce of that ugly week off your throat. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'chambers_street_hotel', 'emotional': 'raw_direct_candor -> unhurried_present_desire'}, 'Roman sheds stoic armor into warm unperformed sensual closeness with Hannah')}",
        "",
        "Hannah slides warm palms beneath his sweater along his ribs and draws him to her mouth.",
        "",
        "HANNAH",
        f"Stop talking like a poet in a ninety-dollar room and kiss me, Roman. God, do you know how good it feels to have real palms steady on my waist instead of fluorescent lights and speakerphones? No machine anywhere knows how slow your breath turns right here along my collarbone, or how my skin answers the second your lips stop holding back. Keep your hands warm right there against my ribs and take your time with me, because I spent thirty hours listening to synthetic software steal my laugh and I want every single second of tonight to feel unmistakably real. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'location': 'chambers_street_hotel', 'emotional': 'raw_stripped_warmth -> fierce_unguarded_desire', 'social_relational': 'claims_physical_human_reality_with_full_mutual_agency_against_synthetic_exploitation'}, 'Hannah claims unhurried consensual intimacy on equal adult terms')}",
        "",
        "He kisses slowly down her jawline to her collarbone as her knit turtleneck slips free.",
        "",
        "HANNAH",
        "Right there, Roman. Stay slow right there while the radiator hisses and the snow keeps falling against the air shaft. Pull me back against the pillows with you, keep your mouth warm along my neck, and don't let one single lawyer from Wilmington or Manhattan inside this room until daylight. I want your palms tracing my shoulders, your forehead resting against mine, real breath warming my ear, nothing borrowed and nothing counterfeit between two people who actually chose to be right here.",
        "",
        "Her fingers caress his warm back as his lips return unhurried to hers.",
        "",
        "HANNAH",
        f"Look at us, Halek: ninety bucks a night, peeling radiator paint, zero Vegas stagecraft, and I have never felt more completely myself than right here under your hands. Monday can bring whatever Delaware subpoena or boardroom threat it wants, because nobody can clone the weight of your arm holding me close in the dark. Reach back and click the lamp off, then stay against me until winter light hits the brick. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'fierce_unguarded_desire -> deeply_grounded_afterglow_trust'}, 'Hannah anchors mutual adult trust before the bedside lamp clicks off')}",
        "",
        "He clicks the lamp dark beside her cheek.",
        "",
        "FADE TO BLACK.",
    ])
    b90 = {
        "turn_metadata": {
            "beat_id": 90,
            "scene_title": "Real Breath, Zero Clone",
            "location_id": "loc_chambers_street_hotel",
            "in_world_timestamp": "2027-01-16T02:30:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 | 9:30 PM EST (2027-01-16 02:30 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h15m from Beat 89 (2027-01-16T00:15:00Z) to 2027-01-16T02:30:00Z (9:30 PM EST).",
            "why_cut_here": "Delivers Season 2 Act II's deeply earned consensual adult sensual sequence honoring 50% non-graphic soft-erotic literary prose (kissing, caressing, skin warmth, jawline/collarbone/neck, breath, mutual agency) paired with 50% crisp HBO fade-to-black directly into Beat 91's dawn reckoning and shock.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both consenting adults want to reclaim authentic physical presence and emotional parity after synthetic software tried to counterfeit them both.",
                    "what_if_they_fail": "Letting corporate surveillance and synthetic clones steal their unguarded humanity lets Rafael Solis win psychologically before trial.",
                    "why_now": "9:30 PM EST Friday after Beat 89 dissolved four days of formal coldness, hours before Saturday dawn's brutal Scottsdale ambush.",
                },
                "value_charge_flip": "human presence vs. synthetic isolation: strained by firewalls -> reclaimed cleanly in warm, unperformed intimacy before dawn shatters the calm",
                "active_opposition_and_clock": "Unbeknownst to either adult, Rafael Solis's Scottsdale commercial note-holder notice and Lower Manhattan opposition-research camera log are already ticking toward Saturday morning.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: A synthetic industry is trying to counterfeit human warmth at scale while legal walls separate two real people. SHOULD: Reclaim real skin, real breath, and equal agency cleanly before the storm hits at dawn.",
            "pressure_and_dilemma": "Claim one deeply real night knowing full well neither of them can soften Monday's institutional war.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Provides implicit thematic contrast: authentic adult intimacy vs. algorithmic counterfeit warmth.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Proves their partnership endures real exhaustion and legal walls without shrinking either craft.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Zero work talk crosses the room; yet Hannah's dawn exit from this exact hotel lobby will later be weaponized by Solis's surveillance leak in Beat 96.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "suppressed_by_context",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Locked completely outside the bedroom.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Hannah claims personal joy cleanly off-docket, unaware Solis's PIs are filming the Chambers Street lobby entrance.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Zero work facts were traded all evening", "This night is completely real, unperformed, and freely chosen by two consenting adults"],
                    "falsely_believes": ["Leaving at dawn Saturday cleanly keeps her personal life separate from Solis's Delaware discovery team"],
                    "hides": ["Quiet awe at how thoroughly Roman shed every trace of his old Strip armor"],
                    "must_not_know": ["About Ray Mendoza's incoming 5:15 AM Arizona lease crisis or the PI parked across Chambers Street"],
                    "nested_tom": ["Hannah believes Roman knows she isn't asking him to soften Monday's fight by staying tonight."],
                },
            },
            "cause_and_effect": "Beat 89 stripped dinner candor -> Because both adults meet with full mutual agency and zero case talk in the snowbound Chambers Street room, they reclaim real human closeness -> Sets up Beat 91's crisp HBO dawn aftermath reckoning and sudden Scottsdale shock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Deliver breathless romance-novel cliches or swear to abandon Manhattan forever.",
                    "original_chosen_reaction": "Tease his ninety-dollar room with dry warmth, claim physical closeness explicitly as an antidote to synthetic counterfeit audio, and stay fiercely herself.",
                    "new_light_reframe": "Anchors the season's core human theme in tactile, non-graphic literary sensuality and emotional equality.",
                    "voice_fingerprint_check": "Unmistakable Hannah Cole voice ('ninety bucks a night, peeling radiator paint', 'nothing borrowed and nothing counterfeit').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Every last reflex of performance or scorekeeping drops away completely against the quiet warmth of Hannah's skin and breath.",
                    "whole_life_pressure": "Phones resting silent across the dresser; Saturday morning legal triage waiting ten hours away.",
                    "sensory_perceptions": {
                        "sight": "Amber bedside lamplight warming Hannah's collarbone and dark hair against pale linen.",
                        "hearing": "Soft hiss of steam in the corner radiator and snow ticking against window glass.",
                        "touch_and_kinesthetics": "Warmth of Hannah's palms steady along his ribs and her lips unhurried against his.",
                        "smell": "Cold winter snow fading from wool into warm skin and clean soap.",
                        "taste": "Warm lips and lingering red wine from dinner.",
                    },
                    "triggered_memories": ["Beat 64 realizing at the walnut bar that quiet real presence outweighs every Strip penthouse ever built."],
                    "emotions": {
                        "surface_emotion": "unhurried_present_desire",
                        "hidden_underlying_emotion": "deep_anchored_tenderness_completely_free_of_control_games",
                    },
                    "needs": ["Hold Hannah slowly and completely in the quiet dark until winter dawn"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Physical realness erases the sterile violation of hearing her synthetic voice clone yesterday.",
                    "whole_life_pressure": "7:00 AM alarm to catch the downtown subway before Saturday fact-checking.",
                    "sensory_perceptions": {
                        "sight": "Warm yellow lamp glow over peeling plaster and Roman's steady, unguarded face.",
                        "hearing": "Slow rhythm of his breathing close beside her ear.",
                        "touch_and_kinesthetics": "Steady warmth of his hands cradling her waist and neck.",
                        "smell": "Clean wool, cedar soap, and winter steam heat.",
                        "taste": "Warm breath and wine.",
                    },
                    "triggered_memories": ["Beat 71 clicking the paper lamp dark in Brooklyn."],
                    "emotions": {
                        "surface_emotion": "deeply_grounded_afterglow_trust",
                        "hidden_underlying_emotion": "fierce_adult_love_paired_with_clear_eyed_readiness_for_morning",
                    },
                    "needs": ["Stay warm beside him until dawn without losing a millimeter of who she is"],
                    "intentions": "Rest her palm over his collarbone as the bedside lamp clicks dark.",
                    "internal_monologue": "Peeling radiator paint, ninety dollars a night, and not one counterfeit syllable in the room. Let Monday wait outside the glass.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s90},
        "player_handoff": {
            "active_dilemma": "After an unhurried, deeply real night and crisp fade-to-black, pale winter dawn breaks over Chambers Street, and Ray Mendoza's phone call from Scottsdale is already ringing.",
            "prompt": "Fade in Saturday, January 16 at 7:15 AM EST inside the Chambers Street room for the quiet dawn aftermath reckoning as Hannah buttons her wool coat cleanly, just as Ray Mendoza calls from Arizona at 5:15 AM MST with Rafael Solis's second Midpoint Reversal blow.",
        },
    }
    beats.append((p90, b90))

    # =========================================================================
    # BEAT 91: Dawn Aftermath Reckoning & Trigger Plant #2 - The Dawn Notice
    # (Sat Jan 16, 2027, 7:15 AM EST / 5:15 AM MST / 12:15 UTC - Chambers St Hotel)
    # (PLANTS NEW TRIGGER: trg_s2_hospitality_chokehold)
    # =========================================================================
    p91 = (
        "Fade in nine hours and forty-five minutes later at Saturday, January 16 at 7:15 AM EST (5:15 AM MST in Arizona) as pale gray winter dawn filters past snow-rimmed air-shaft brick inside my ninety-dollar Chambers Street room. "
        "Hannah already stands beside the dresser buttoning her dark wool coat with clear-eyed morning composure, zero sentimental clinging, honoring our quiet night cleanly before stepping out onto Chambers Street at seven-twenty. "
        "Just as she reaches the door, my phone buzzes sharply against the scarred wood with Ray Mendoza's Scottsdale caller ID at five-fifteen in the morning Arizona time. "
        "I nod once toward the hallway door so zero Phoenix work bleeds across her firewall, let the lock click shut cleanly behind her, and pick up Ray's call on speaker while pulling on my sweater: "
        "\"I'm here, Ray, and the room is completely empty. "
        "You don't call New York at five-fifteen in the morning Arizona time unless something just hit the roastery door before sunrise. "
        "Give it to me straight, no softening it: did Bradford Keene send an Arizona process server, or did somebody come after your commercial lease?\""
    )
    s91 = "\n".join([
        "FADE IN:",
        "",
        "INT. CHAMBERS STREET HOTEL ROOM - DAWN",
        "",
        "Gray winter light hits peeling plaster. HANNAH buttons her dark coat cleanly by the door, pausing as Roman's phone buzzes on the dresser.",
        "",
        "HANNAH",
        f"Last night was real, Roman, and I am not taking a single minute of it back. Still, Wilmington didn't go to sleep while that radiator clicked, and neither of us gets to act soft at seven-fifteen when Arthur's expedited discovery clock is ticking. I am walking out onto Chambers Street cleanly before your Phoenix call connects, zero overlap and zero loose ends. Fly home safe tomorrow, watch your back with those Delaware lawyers, and call me strictly when the legal dust clears. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'location': 'chambers_street_hotel', 'emotional': 'deeply_grounded_afterglow_trust -> clear_eyed_dawn_resolve', 'social_relational': 'departs_at_720am_preserving_strict_firewall_after_unperformed_night'}, 'Hannah closes the dawn aftermath cleanly without sentimental clinging or firewall leakage')}",
        "",
        "The hotel door clicks shut behind her. Roman lifts the buzzing phone.",
        "",
        "ROMAN",
        f"I'm here, Ray, and the room is completely empty. You don't call New York at five-fifteen in the morning Arizona time unless something just hit the roastery door before sunrise. Give it to me straight, no softening it: did Bradford Keene send an Arizona process server, or did somebody come after your commercial lease? {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'chambers_street_hotel', 'emotional': 'unhurried_present_desire -> cold_instant_alertness'}, 'Roman pivots instantly from quiet dawn aftermath into Scottsdale crisis mode')}",
        "",
        "RAY MENDOZA (V.O.)",
        f"Worse than a process server, kid. My strip-mall landlord sold the building's commercial mortgage note yesterday afternoon to a Scottsdale holding shell called Sonoran Palm Commercial Partners, and their courier taped a certified fourteen-day cure-or-vacate notice to my roastery glass before sunrise. They cite unpermitted commercial seminar occupancy plus pending federal trade-secret litigation as an insurance default under paragraph twelve of my master lease, giving me until February first to shut your twelve chairs down or lose the entire storefront. {sc('M', 'person_or_agent', 'npc_ray_mendoza', 50, {'location': 'scottsdale_roastery_studio', 'emotional': 'quiet_settled_pride -> grim_jaw_set_alarm', 'knowledge_gained': 'sonoran_palm_commercial_partners_bought_strip_mall_note_and_served_14_day_eviction_cure'}, 'Ray Mendoza reports coordinated 14-day commercial lease-cure ambush on the Scottsdale roastery')}",
        "",
        "RAY MENDOZA (V.O.)",
        f"And check your studio Stripe portal right now, Roman. Marcus just sent me a screenshot from his kitchen at five o'clock: Stripe slapped a ninety-day rolling reserve freeze on your two-hundred-seventy-five-dollar tuition receipts twenty minutes ago after a coordinated flood of bot-generated fraud disputes. Twelve years I roasted coffee in this strip mall without one late check, and whoever you pissed off in Miami just moved straight onto our lease and our bank pipe in fourteen days flat. Get back to Phoenix, Roman. {sc('N', 'rule_or_effect', 'trg_s2_hospitality_chokehold', 100, {'name': 'The Coral Gables Chokehold', 'activation_status': 'active', 'condition': 'Rafael Solis Coral Gables network pairs a $1.2M Delaware federal CFAA suit on Camila, Dennis, and Maya with a 14-day Scottsdale commercial lease-cure eviction threat on Ray Mendoza roastery and a 90-day Stripe reserve freeze on Roman studio, forcing a 336-hour survival clock unless Roman signs a global silence stipulation destroying Exhibit 4-C and PM-27-014.', 'exceptions': ['Cannot legally extinguish NY AG consumer-fraud docket or Nevada Gaming Control NRS 463 suitability jurisdiction once sworn U.S. server links are filed', 'Breaks if Sonoran Palm Commercial Partners ties to Coral Gables Hospitality Ventures are exposed before Nevada Gaming Control'], 'hard_invariants': ['Roman refuses to sign any hush stipulation that betrays Evan Prieto, Camila, or Hannah story', 'Ray Mendoza refuses to sell out Roman quietly without laying the real twelve-year roastery math straight on the table'], 'intensity_driver': '14_day_eviction_cure_plus_stripe_90_day_freeze_plus_1_2m_delaware_suit_hit_simultaneously', 'cooldown_or_timer_hours': 336.0}, 'Rafael Solis triggers The Coral Gables Chokehold across Scottsdale real estate, Stripe processing, and Delaware federal court', trigger_id='trg_s2_hospitality_chokehold', targets=['pc_roman', 'npc_ray_mendoza', 'npc_dennis', 'npc_camila_duarte', 'npc_rafael_solis'])}",
    ])
    b91 = {
        "turn_metadata": {
            "beat_id": 91,
            "scene_title": "Aftermath: The Dawn Notice",
            "location_id": "loc_chambers_street_hotel",
            "in_world_timestamp": "2027-01-16T12:15:00Z",
            "in_world_day_label": "Saturday, Jan 16, 2027 | 7:15 AM EST / 5:15 AM MST (12:15 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 45 minutes",
            "calendar_check": "Advances monotonically +9h45m from Beat 90 (2027-01-16T02:30:00Z) to 2027-01-16T12:15:00Z (7:15 AM EST).",
            "why_cut_here": "Cuts cleanly from Beat 90's fade-to-black into grounded HBO dawn psychological reckoning, then detonates the second blow of the Midpoint Reversal by planting conditional trigger #2 (`trg_s2_hospitality_chokehold`) against Ray Mendoza's roastery and Roman's Stripe account.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah leaves cleanly preserving both dignity and firewall; Ray Mendoza alerts Roman that an acquired commercial mortgage note just put a 14-day eviction clock on his twelve-year roastery.",
                    "what_if_they_fail": "Ray loses his 12-year roastery lease, Roman's 12 folding chairs close permanently, and Stripe starves Roman's cash flow.",
                    "why_now": "7:15 AM EST Saturday (5:15 AM MST), right as Hannah walks through the Chambers Street lobby past an unseen opposition-research camera.",
                },
                "value_charge_flip": "dawn calm & studio solvency: warm afterglow -> slammed into a 14-day commercial eviction threat and 90-day Stripe freeze",
                "active_opposition_and_clock": "14-day (336-hour) Scottsdale lease-cure notice from Sonoran Palm Commercial Partners; 90-day Stripe reserve hold; unseen lobby surveillance logging Hannah's 7:20 AM exit.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Rafael Solis is using legal commercial real-estate acquisition and merchant-processor fraud flags to choke Roman's honest Scottsdale studio in 14 days. SHOULD: Verify the exact cost with Miriam Cho this morning and fly straight back to Phoenix.",
            "pressure_and_dilemma": "Roman's quiet twelve-chair studio and his landlord's twelve-year livelihood just got placed directly in Rafael Solis's vise.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Fraud flags tied to Biscayne's synthetic voice confusion trigger Stripe's 90-day reserve freeze on Roman's real studio.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah leaves at dawn cleanly respecting both their night and the professional divide.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Hannah exits before Ray speaks a single word, preserving strict compliance even though Solis's PI logs her 7:20 AM lobby exit off-screen.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Subsumed into Solis's wider multi-state corporate chokehold.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Hannah walks out cleanly onto Chambers Street completely unaware Solis's PR team just captured her 7:20 AM lobby timestamp.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Newly planted trigger locking a 336-hour Scottsdale eviction clock + Stripe freeze + $1.2M federal suit simultaneously.",
                },
            ],
            "who_knows_what": {
                "npc_ray_mendoza": {
                    "knows": ["Sonoran Palm Commercial Partners bought the strip-mall commercial note yesterday and taped a 14-day cure-or-vacate notice to his roastery glass", "Stripe slapped a 90-day reserve freeze on Roman's $275 tuition receipts"],
                    "falsely_believes": ["This is still Victor Delgado's work out of Miami rather than billionaire equity chair Rafael Solis"],
                    "hides": ["Genuine cold knot in his stomach realizing twelve years of roasting business is suddenly on a 14-day fuse"],
                    "must_not_know": ["About Hannah's Manhattan firewall, Ghost Roster v2.1, or Dennis's $1.2M Delaware lawsuit"],
                    "nested_tom": ["Ray believes Roman needs the blunt truth at 5:15 AM rather than polite reassurance."],
                },
                "npc_hannah": {
                    "knows": ["She left Roman's Chambers Street room cleanly at 7:20 AM before his Phoenix call connected", "Zero work talk passed between them"],
                    "falsely_believes": ["Her 7:20 AM departure through the hotel lobby went completely unobserved"],
                    "hides": ["Lingering warm tenderness beneath her sharp morning focus"],
                    "must_not_know": ["About Ray Mendoza's 14-day lease-cure notice, Stripe's freeze, or the surveillance lens across Chambers Street"],
                    "nested_tom": ["Hannah believes Roman is flying smoothly home to his solvent twelve-chair studio tomorrow."],
                },
            },
            "cause_and_effect": "Beat 90 intimate night & fade-to-black -> Because Hannah departs cleanly at dawn just as Ray Mendoza calls with Solis's 14-day Scottsdale eviction cure and 90-day Stripe freeze, `trg_s2_hospitality_chokehold` locks onto Roman -> Forces an emergency Saturday morning retainer reckoning at Miriam Cho's office.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Linger tearfully in bed begging Roman to stay in New York or eavesdrop on his phone call.",
                    "original_chosen_reaction": "Own the realness of their night with zero regret, refuse morning softness, and step out cleanly before Ray's call connects so the firewall stays spotless.",
                    "new_light_reframe": "Heightens the tragedy of Beat 96's lobby-photo smear: she followed every rule impeccably and Solis still weaponizes her 7:20 AM exit.",
                    "voice_fingerprint_check": "Crisp morning clarity ('Wilmington didn't go to sleep while that radiator clicked', 'not taking a single minute of it back').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "The brutal snap from Hannah's warm skin to Ray Mendoza's twelve-year roastery on a fourteen-day eviction clock crystallizes Rafael Solis's exact ruthlessness.",
                    "whole_life_pressure": "Stripe reserve freeze locking studio cash flow; $4,100 personal checking balance; Sunday flight home to Scottsdale.",
                    "sensory_perceptions": {
                        "sight": "Gray snowlight across the unmade hotel bed and the red Stripe freeze notification popping onto his screen.",
                        "hearing": "The clean click of the hotel latch behind Hannah followed instantly by Ray's gravelly Phoenix voice.",
                        "touch_and_kinesthetics": "Cold floorboards under his bare heels as he stands by the dresser.",
                        "smell": "Lingering cedar soap and dry radiator dust.",
                        "taste": "Dry morning mouth.",
                    },
                    "triggered_memories": ["Beat 45 sitting across from Ray Mendoza when he unfroze Roman's $1,200 roastery deposit out of earned trust."],
                    "emotions": {
                        "surface_emotion": "cold_instant_alertness",
                        "hidden_underlying_emotion": "fierce_protective_loyalty_to_ray_mendoza_clashing_with_stark_financial_pressure",
                    },
                    "needs": ["Meet Miriam Cho and Camila Duarte at 11:40 AM to face the real retainer arithmetic and see what Solis demands"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded warm clarity energizing her brisk walk toward the Chambers Street subway.",
                    "whole_life_pressure": "Saturday morning line-edit pass on PM-27-014 with Claire Bennett's fact-checker.",
                    "sensory_perceptions": {
                        "sight": "Slushy snow along Chambers Street sidewalk as she pushes through the plain glass hotel door at 7:20 AM.",
                        "hearing": "Cabs splashing slush down Broadway.",
                        "touch_and_kinesthetics": "Warm wool scarf pulled high over her collar.",
                        "smell": "Cold exhaust and bakery bread from the corner deli.",
                        "taste": "Sharp winter air.",
                    },
                    "triggered_memories": ["Roman's unhurried hands along her ribs in the dark two hours ago."],
                    "emotions": {
                        "surface_emotion": "clear_eyed_dawn_resolve",
                        "hidden_underlying_emotion": "quiet_anchored_happiness_completely_unaware_of_the_telephoto_lens_across_the_street",
                    },
                    "needs": ["Catch the uptown 2 train and finish PM-27-014's Coral Gables table"],
                    "intentions": "Head straight back to Crown Heights to shower before West 23rd Street.",
                    "internal_monologue": "Seven-twenty sharp, zero work talk, zero regrets. Now let's finish locking Rafael Solis onto the front page.",
                    "offscreen_activity": "Walks out of the Chambers Street hotel lobby at 7:20 AM into cold slush, unknowingly photographed by a private investigator hired by Solis's opposition-research firm.",
                },
            ],
        },
        "screenplay_beat": {"script": s91},
        "player_handoff": {
            "active_dilemma": "The Coral Gables Chokehold just snapped shut: Ray Mendoza faces a 14-day commercial lease-cure eviction, Stripe froze your tuition receipts for 90 days, and Camila/Dennis/Maya face a $1.2M Delaware federal suit.",
            "prompt": "Sit down at Miriam Cho's office at 11:40 AM EST beside Camila Duarte to face the brutal $35,000 retainer wall—and read the Global Mutual Release envelope Rafael Solis's firm just couriered across Manhattan.",
        },
    }
    beats.append((p91, b91))

    # =========================================================================
    # BEAT 92: Narrowing Options & Friction - The Retainer Wall
    # (Sat Jan 16, 2027, 11:40 AM EST / 16:40 UTC - Miriam Cho's Office)
    # =========================================================================
    p92 = (
        "Four hours and twenty-five minutes later at Saturday, January 16 at 11:40 AM EST, Miriam Cho spreads two brutal documents side by side across her oak conference table while Camila Duarte sits opposite me in dark wool with a legal pad turned sideways. "
        "On the left sits Miriam's honest multi-state defense estimate: thirty-five thousand dollars in local Delaware and Arizona retainers needed by Wednesday to defend Dennis, Maya, Camila, and Ray Mendoza's commercial lease, while my own checking account stands at four thousand one hundred dollars with Stripe frozen for ninety days. "
        "On the right lies a thick ivory envelope couriered at eleven a.m. from Sloane, Park & Heller offering Rafael Solis's Global Mutual Release. "
        "I keep my eyes steady on both women, refusing to lie about a single dollar in my account: "
        "\"Don't dress up the math for me, Miriam. "
        "My checking account reads four thousand one hundred dollars after Thursday's flight change, Stripe locked my January tuition payouts for ninety days, and I do not have thirty-five grand sitting behind a Vegas couch anymore. "
        "Read Camila and me the exact poison pill inside Rafael Solis's ivory envelope right now, word for word, and tell me honestly what happens to Ray Mendoza, Dennis, and Camila if I refuse to put ink on paragraph seven by Friday at five.\""
    )
    s92 = "\n".join([
        "INT. MIRIAM CHO OFFICE - DAY",
        "",
        "Saturday daylight gleams off an ivory Sloane, Park & Heller envelope beside MIRIAM CHO's handwritten retainer sheet. CAMILA DUARTE watches Roman steadily.",
        "",
        "ROMAN",
        f"Don't dress up the math for me, Miriam. My checking account reads four thousand one hundred dollars after Thursday's flight change, Stripe locked my January tuition payouts for ninety days, and I do not have thirty-five grand sitting behind a Vegas couch anymore. Read Camila and me the exact poison pill inside Rafael Solis's ivory envelope right now, word for word, and tell me honestly what happens to Ray Mendoza, Dennis, and Camila if I refuse to put ink on paragraph seven by Friday at five. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'miriam_cho_manhattan_office', 'knowledge_gained': 'checking_balance_4100_stripe_frozen_35k_multi_state_retainer_wall'}, 'Roman confronts realistic $4,100 cash constraint against $35,000 multi-state defense wall')}",
        "",
        "MIRIAM CHO",
        f"Here is Solis's velvet noose, word for word. Sign this Global Mutual Release by Friday, January twenty-second at five p.m., and Coral Gables dismisses the one-point-two-million-dollar Delaware federal suit against Camila, Dennis, and Maya with prejudice, releases Camila's frozen twenty-four-thousand-dollar bonus immediately, and hands Ray Mendoza a five-year Scottsdale lease extension. The catch sits in Paragraph Seven: you stipulate under oath that the November twenty twenty-three Rio audio transfer was a good-faith commercial licensing dispute, and agree to strict mutual non-disparagement. {sc('W', 'object', 'obj_solis_global_release', 75, {'spatial_location': 'miriam_cho_manhattan_office', 'functional_or_digital_state': 'friday_5pm_global_release_trading_ray_lease_dennis_dismissal_and_camila_24k_for_paragraph_7_fraud_waiver'}, 'Rafael Solis delivers Friday 5 PM Global Mutual Release with Paragraph 7 poison pill')}",
        "",
        "Miriam taps Paragraph Seven once with her knuckle.",
        "",
        "MIRIAM CHO",
        "Sign that single sentence, Mr. Halek, and Exhibit Four-C loses its criminal-fraud teeth overnight, Claire Bennett's corroboration on Docket PM-27-014 collapses, Rafael Solis sails clean through Nevada Gaming Control in February, and Aurelia Voice Systems launches Hannah's cloned voice offshore untouched. Refuse, and without thirty-five thousand dollars in local counsel, we fight a three-state attrition war on fumes.",
        "",
        "Camila shuts her legal pad hard, leaning squarely toward Roman with zero warmth.",
        "",
        "CAMILA DUARTE",
        f"Hold on before you deliver a noble speech about integrity, Halek. Four thousand one hundred dollars doesn't pay a Delaware federal clerk to stamp an appearance sheet. My twenty-four grand pays my mother's Quincy rehab bill on February first, and your San Jose friend's partner is staring at a million-dollar caption. If you tell me to refuse Solis's deal today, you better fly back to Arizona tomorrow and hand me a real weapon that actually makes Rafael Solis blink, not a coffee-shop pep talk. {sc('M', 'person_or_agent', 'npc_camila_duarte', 50, {'location': 'miriam_cho_manhattan_office', 'emotional': 'ice_cold_controlled_shock -> sharp_cornered_ultimatum'}, 'Camila challenges Roman bluntly over his $4,100 balance and her mother Quincy medical bills')}",
        "",
        "MIRIAM CHO",
        "She is right, Roman. Moral high ground without leverage gets your landlord evicted in fourteen days. Get on that Sunday plane to Phoenix, talk to Ray Mendoza face to face, and find out if Aurelia Voice Systems left a U.S. server footprint we can drop straight onto Nevada Gaming Control.",
    ])
    b92 = {
        "turn_metadata": {
            "beat_id": 92,
            "scene_title": "The Retainer Wall",
            "location_id": "loc_miriam_cho_office",
            "in_world_timestamp": "2027-01-16T16:40:00Z",
            "in_world_day_label": "Saturday, Jan 16, 2027 | 11:40 AM EST (16:40 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 25 minutes",
            "calendar_check": "Advances monotonically +4h25m from Beat 91 (2027-01-16T12:15:00Z) to 2027-01-16T16:40:00Z (11:40 AM EST).",
            "why_cut_here": "Locks the brutal financial and ethical crucible of Season 2 Act II: zero free money ($4,100 checking vs. $35,000 multi-state retainers), Rafael Solis's cunning Paragraph 7 global release, and Camila's fierce, completely justified challenge to Roman.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Solis wants Roman's signature on Paragraph 7 by Friday 5 PM; Camila demands Roman prove he has real institutional leverage instead of noble martyrdom before sacrificing her $24,000 bonus.",
                    "what_if_they_fail": "Either Roman signs away Exhibit 4-C, PM-27-014, and Hannah's voice, OR Ray loses his roastery, Dennis/Maya drown in Delaware fees, and Camila misses her mother's February 1 medical bill.",
                    "why_now": "11:40 AM EST Saturday, less than six days until Friday 5:00 PM's global release deadline and 14 days until Ray's eviction cure.",
                },
                "value_charge_flip": "moral clarity vs. material survival: stark collision leaving zero cheap escape hatches",
                "active_opposition_and_clock": "Friday Jan 22 5:00 PM Global Release deadline; $35,000 multi-state retainer gap vs. $4,100 balance; 14-day Scottsdale lease clock.",
                "someone_behaves_badly": "Camila slams her legal pad shut and confronts Roman coldly ('Four thousand one hundred dollars doesn't pay a Delaware federal clerk... don't hand me a coffee-shop pep talk').",
            },
            "core_problem": "IS: Signing Paragraph 7 saves every innocent ally financially today at the cost of surrendering Hannah's voice, Claire's story, and Evan's fraud case to Rafael Solis. SHOULD: Refuse easy surrender only if Roman can forge a real U.S.-server weapon for Nevada Gaming Control.",
            "pressure_and_dilemma": "Two genuinely brutal horns: sign Paragraph 7 and betray the truth (saving Ray, Dennis, Maya, and Camila instantly), OR fight broke across three states racing to expose Aurelia's U.S. server link before Friday.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Paragraph 7 explicitly buys legal silence so Aurelia Voice Systems can scale Ghost Roster offshore unchallenged.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman refuses to sell out Hannah's voice or craft even under $35k financial strangulation.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman cannot consult Hannah on Paragraph 7 without destroying PM-27-014.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Solis offers to drop all civil claims only if Roman retroactively whitewashes the 2023 Rio Schedule C forgery.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Signing Paragraph 7 would gut Claire Bennett's corroboration on PM-27-014 after Hannah already sacrificed her personal civil standing for it.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "All three chokehold levers ($1.2M suit, $24k bonus freeze, 14-day Scottsdale lease) converge directly onto Friday 5:00 PM.",
                },
            ],
            "who_knows_what": {
                "npc_miriam_cho": {
                    "knows": ["Roman has $4,100 cash and frozen Stripe against a $35,000 multi-state retainer wall", "Solis's Paragraph 7 whitewashes Exhibit 4-C to protect February Nevada Gaming suitability", "Proving Aurelia Voice Systems pings U.S. hospitality servers is the only fast knockout lever"],
                    "falsely_believes": ["Solis won't risk showing up personally in Arizona to press Roman"],
                    "hides": ["Genuine respect that Roman didn't flinch or beg when seeing the $35,000 sheet"],
                    "must_not_know": ["About Roman and Hannah's Chambers Street night"],
                    "nested_tom": ["Miriam believes Camila needed to test Roman's realism directly so nobody walks into Monday on blind hope."],
                },
                "npc_camila_duarte": {
                    "knows": ["Solis will unfreeze her $24,000 bonus and drop the $1.2M suit if Roman signs Paragraph 7 by Friday", "Roman only has $4,100 in checking"],
                    "falsely_believes": ["She can hold off her Quincy medical bills until Wednesday while Roman hunts a U.S. server footprint"],
                    "hides": ["Deep reluctance to let Rafael Solis walk away with her stolen Boston code untouched"],
                    "must_not_know": ["About Hannah's dawn exit from Chambers Street"],
                    "nested_tom": ["Camila believes Roman respects blunt survival arithmetic more than fake optimism."],
                },
            },
            "cause_and_effect": "Beat 91 Scottsdale dawn ambush -> Because Solis pairs a $35k retainer wall with a tempting Friday 5 PM global release hiding Paragraph 7, Camila demands real leverage instead of speeches -> Sends Roman flying coach back to Phoenix Sunday morning to face Ray Mendoza and hunt Coral Gables's U.S. server link.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_camila_duarte",
                    "obvious_cliche_reaction": "Nobly declare 'forget my $24,000 and my mother's bills, justice is worth bankruptcy!'",
                    "original_chosen_reaction": "Slam her legal pad shut, point straight at Roman's $4,100 balance, cite her mother's February 1 Quincy rehab bill, and demand real leverage rather than a coffee-shop pep talk.",
                    "new_light_reframe": "Makes the financial stakes of fighting institutional wealth feel painfully authentic.",
                    "voice_fingerprint_check": "Unsentimental engineering triage ('stamp an appearance sheet', 'Quincy rehab bill', 'coffee-shop pep talk').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Facing $4,100 against $35,000 tests every shred of Season 1's refusal to chase dirty money, yet Paragraph 7's betrayal of Hannah and Evan is a hard line he cannot cross.",
                    "whole_life_pressure": "Sunday morning PHX flight; Ray Mendoza waiting inside an endangered roastery; Dennis and Maya facing Jan 22.",
                    "sensory_perceptions": {
                        "sight": "Thick ivory bond paper from Sloane, Park & Heller gleaming beside Miriam's yellow retainer ledger.",
                        "hearing": "The sharp slap of Camila's cardboard legal pad closing.",
                        "touch_and_kinesthetics": "Heavy stillness across his shoulders under his charcoal coat.",
                        "smell": "Cold coffee and dry winter heat.",
                        "taste": "Flat tap water.",
                    },
                    "triggered_memories": ["Beat 44 checking into a $79 Phoenix motel on his last $2,810 in October."],
                    "emotions": {
                        "surface_emotion": "grim_unflinching_realism",
                        "hidden_underlying_emotion": "fierce_refusal_to_sign_paragraph_7_paired_with_urgent_need_for_a_real_counter_lever",
                    },
                    "needs": ["Fly back to Scottsdale Sunday, sit straight with Ray Mendoza and Marcus, and trace Sonoran Palm plus Aurelia's U.S. server footprint"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_camila_duarte",
                    "entity_type": "human",
                    "unconscious_effects": "Real financial terror over Quincy medical bills sharpening her anger into fierce tactical demand.",
                    "whole_life_pressure": "Mother's rehab due Feb 1; Boston sublease rent; $1.2M federal suit.",
                    "sensory_perceptions": {
                        "sight": "Roman refusing to blink or make fake promises when staring at her numbers.",
                        "hearing": "Miriam's quiet endorsement of her realism.",
                        "touch_and_kinesthetics": "Cool oak table edge under her palms.",
                        "smell": "Paper and wool.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Signing her mother's rehab intake form after the stroke last spring."],
                    "emotions": {
                        "surface_emotion": "sharp_cornered_ultimatum",
                        "hidden_underlying_emotion": "grudging_hope_that_roman_actually_finds_a_way_to_make_solis_bleed",
                    },
                    "needs": ["Send Dennis her server-handshake notes on Aurelia Voice Systems so California and Phoenix can test the U.S. gateway link"],
                    "intentions": "Email Miriam her technical server checklist for Dennis tonight.",
                    "internal_monologue": "He didn't feed me a single fake promise. Fine. I'll send Miriam the Aurelia gateway checklist for San Jose tonight. Give me a real weapon by Wednesday, Halek.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s92},
        "player_handoff": {
            "active_dilemma": "With $4,100 cash against a $35,000 retainer wall and Solis's Paragraph 7 hush deal expiring Friday at 5 PM, you fly coach back to Phoenix Sunday morning to face Ray Mendoza, Marcus, and Evan Prieto inside the threatened Scottsdale roastery.",
            "prompt": "Time-skip to Sunday, January 17 at 3:30 PM MST inside Ray Mendoza's sun-slanting Scottsdale roastery beside twelve folded metal chairs, laying Solis's exact offer straight on the wood for Ray, Marcus, and Evan.",
        },
    }
    beats.append((p92, b92))

    # =========================================================================
    # BEAT 93: Grounded Loyalty & Local Clue - Empty Folding Chairs
    # (Sun Jan 17, 2027, 3:30 PM MST / 22:30 UTC - Scottsdale Roastery Studio)
    # =========================================================================
    p93 = (
        "Time-skip twenty-nine hours and fifty minutes to Sunday, January 17 at 3:30 PM MST (22:30 UTC) after flying coach back to Sky Harbor and driving straight to Ray Mendoza's sun-slanting Scottsdale roastery. "
        "Twelve metal chairs sit folded neatly along the brick wall beside Ray's certified fourteen-day cure notice and Marcus's printout of Stripe's ninety-day reserve freeze. "
        "Evan Prieto stands beside the espresso grinder holding a printed Chase email from Biscayne offering him $1,797 back behind a hidden arbitration click-wrap release. "
        "Honoring Ray's twelve years of honest roasting, I lay Solis's Friday five-o'clock five-year lease offer squarely on the wood without spinning a word: "
        "\"I am not hiding one line of this from you, Ray, Marcus. "
        "Rafael Solis's New York lawyers sent a Friday five-o'clock deal guaranteeing you a clean five-year roastery lease and dropping the federal suit on my San Jose friend if I sign Paragraph Seven calling their forged 2023 Rio audio transfer a good-faith mistake. "
        "Signing kills Pacific Monthly's reporting and lets Solis launch forty hours of a real woman's cloned voice offshore. "
        "Twelve years of your roastery are sitting on that certified notice, Ray, so tell me straight right now what you need from me.\""
    )
    s93 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - LATE AFTERNOON",
        "",
        "Low desert sun crosses twelve folded metal chairs. RAY MENDOZA sets the certified 14-day cure notice flat beside MARCUS and EVAN PRIETO.",
        "",
        "ROMAN",
        f"I am not hiding one line of this from you, Ray, Marcus. Rafael Solis's New York lawyers sent a Friday five-o'clock deal guaranteeing you a clean five-year roastery lease and dropping the federal suit on my San Jose friend if I sign Paragraph Seven calling their forged 2023 Rio audio transfer a good-faith mistake. Signing kills Pacific Monthly's reporting and lets Solis launch forty hours of a real woman's cloned voice offshore. Twelve years of your roastery are sitting on that certified notice, Ray, so tell me straight right now what you need from me. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'scottsdale_roastery_studio', 'emotional': 'grim_unflinching_realism -> quiet_accountable_steadiness'}, 'Roman flies home to Scottsdale and puts Solis five-year lease deal squarely before Ray Mendoza')}",
        "",
        "Ray wipes espresso dust off his apron, studying the notice without melodrama.",
        "",
        "RAY MENDOZA",
        f"You showed this room your ugliest Rio quote in October when nobody forced you, Roman, and I watched you turn down Greg Halvorsen's forty-five-thousand-dollar check right over that counter in November because this room wasn't for sale. Losing this strip-mall lease wrecks twelve years of my roastery, so I am not going to stand here and pretend fourteen days doesn't scare me. Still, I am sixty-two years old and I am not letting some Coral Gables equity fund buy my backbone with my own rent. Tell me if we have a real legal shot before February first. {sc('M', 'person_or_agent', 'npc_ray_mendoza', 50, {'location': 'scottsdale_roastery_studio', 'emotional': 'grim_jaw_set_alarm -> steady_unbought_resolve', 'social_relational': 'refuses_solis_five_year_lease_bribe_while_demanding_honest_legal_plan'}, 'Ray Mendoza echoes Beat 60 Halvorsen refusal and holds firm beside Roman')}",
        "",
        "MARCUS",
        f"And our twelve chairs already chipped in cash at the counter for January rent, Roman, zero Stripe required, so you aren't broke on the floor today. Plus Evan brought something straight out of his commercial HVAC directory you need to read. {sc('M', 'person_or_agent', 'npc_marcus', 25, {'location': 'scottsdale_roastery_studio', 'emotional': 'bristling_protective_alarm -> gritty_grassroots_resolve'}, 'Marcus confirms the twelve chairs paid January room rent directly in cash bypassing Stripe freeze')}",
        "",
        "Evan slides two printed pages across the wood beside his untouched Chase refund email.",
        "",
        "EVAN",
        f"First, tell Miami to shove their seventeen-hundred-ninety-seven-dollar click-wrap waiver. Diane and I had tacos Thursday night, laughed for two hours without one fake line, and I am not clicking 'Accept' on anybody's gag order. Second, I service commercial chillers across Scottsdale, Roman. Look at the Arizona Corporation Commission filing for Sonoran Palm Commercial Partners, the shell that bought Ray's strip-mall note yesterday: its registered suite is the exact Camelback luxury resort where Rafael Solis sits on the hospitality board, and my facility supervisor told me Solis himself flies into Scottsdale tomorrow night for a Tuesday noon board inspection. {sc('W', 'object', 'obj_sonoran_palm_filing', 75, {'spatial_location': 'scottsdale_roastery_counter', 'functional_or_digital_state': 'az_corp_filing_ties_sonoran_palm_eviction_shell_directly_to_rafael_solis_camelback_resort_suite'}, 'Evan Prieto exposes Arizona filing linking Ray eviction shell directly to Rafael Solis Camelback resort')}",
    ])
    b93 = {
        "turn_metadata": {
            "beat_id": 93,
            "scene_title": "Empty Folding Chairs",
            "location_id": "loc_scottsdale_roastery_studio",
            "in_world_timestamp": "2027-01-17T22:30:00Z",
            "in_world_day_label": "Sunday, Jan 17, 2027 | 3:30 PM MST (22:30 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "1 day 5 hours 50 minutes",
            "calendar_check": "Advances monotonically +1d5h50m from Beat 92 (2027-01-16T16:40:00Z) to 2027-01-17T22:30:00Z (3:30 PM MST).",
            "why_cut_here": "Weaves Season 1's Beat 60 Greg Halvorsen callback directly into authentic community belonging (12 chairs paying Ray's modest January room rent in cash, Evan's honest taco night with Diane) while landing a crisp local clue: Sonoran Palm Commercial Partners leads straight to Rafael Solis's Tuesday Camelback visit.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman gives Ray Mendoza full agency over Solis's 5-year lease offer; Ray refuses to be bought with his own rent while Evan drops the exact Camelback corporate link tying Sonoran Palm to Rafael Solis.",
                    "what_if_they_fail": "Ray loses his 12-year roastery lease on February 1 unless Roman breaks Solis's chokehold in Nevada.",
                    "why_now": "3:30 PM MST Sunday, thirty-six hours before Rafael Solis walks onto his Camelback Scottsdale resort terrace.",
                },
                "value_charge_flip": "Scottsdale morale & local intelligence: cornered -> steadied by earned grassroots belonging and a direct corporate link to Solis's Tuesday Camelback arrival",
                "active_opposition_and_clock": "12 days remaining on Ray's lease-cure notice; 5 days until Solis's Friday 5 PM global release deadline; $1.2M Delaware suit ticking on Dennis & Camila.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Solis tried to buy off Evan with a click-wrap refund and starve Ray with a strip-mall mortgage shell. SHOULD: Real human craft and earned trust (unlike synthetic coaching apps) hold firm under real pressure and expose the exact Arizona corporate trail.",
            "pressure_and_dilemma": "Even with January rent covered in cash, Ray's February 1 lease-cure and Dennis/Maya's $1.2M federal suit still require a decisive legal strike against Coral Gables.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Evan rejects Biscayne's click-wrap refund waiver preserving his NY AG consumer-fraud standing.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman keeps Hannah's name completely out of the Scottsdale studio ('a real woman's cloned voice').",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Zero firewall leakage in Scottsdale.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Paragraph 7 remains unsigned.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Refusing Paragraph 7 keeps PM-27-014's evidentiary spine alive.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Evan's Arizona Corporation Commission pull links Sonoran Palm Commercial Partners straight to Rafael Solis's Camelback resort suite.",
                },
            ],
            "who_knows_what": {
                "npc_ray_mendoza": {
                    "knows": ["Solis offered a 5-year lease extension in exchange for Roman whitewashing a 2023 forgery", "Twelve active students paid January studio rent directly in cash", "Sonoran Palm Commercial Partners traces to Rafael Solis's Camelback resort"],
                    "falsely_believes": ["Exposing the Camelback link alone might be enough to void the commercial lease cure"],
                    "hides": ["Quiet pride seeing twelve ordinary guys refuse to abandon a modest honest room"],
                    "must_not_know": ["About Hannah Cole being line four of Ghost Roster v2.1"],
                    "nested_tom": ["Ray believes Roman understands his refusal of Solis's 5-year lease isn't blind heroism—it's refusing to rent dignity from bullies."],
                },
                "npc_evan_prieto": {
                    "knows": ["Biscayne tried to slip a gag waiver inside his $1,797 Chase refund email", "Sonoran Palm Commercial Partners is registered to Rafael Solis's Camelback resort suite", "Solis arrives in Scottsdale Tuesday noon"],
                    "falsely_believes": ["Confronting Solis locally with Arizona filings will settle the lease fight cleanly"],
                    "hides": ["Genuine buoyant warmth after an honest, unscripted Thursday taco night with Diane"],
                    "must_not_know": ["About Hannah's Manhattan docket or Dennis's $1.2M Delaware lawsuit"],
                    "nested_tom": ["Evan believes Roman appreciated seeing him bring a practical HVAC-directory lead instead of empty anger."],
                },
            },
            "cause_and_effect": "Beat 92 retainer wall -> Because Roman lays Solis's 5-year lease offer honestly before Ray Mendoza and Evan rejects Biscayne's click-wrap waiver, Evan exposes Sonoran Palm's Camelback suite and Solis's Tuesday noon arrival -> Sets up Monday morning's San Jose/Manhattan server breakthrough and Tuesday's face-to-face Camelback showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_ray_mendoza",
                    "obvious_cliche_reaction": "Dramatically wave off the 14-day eviction like losing a 12-year business is painless.",
                    "original_chosen_reaction": "Admit plainly that fourteen days scares him at sixty-two, recall Beat 60's Halvorsen refusal dryly, and refuse to let Coral Gables buy his backbone with his own rent.",
                    "new_light_reframe": "Grounds quiet belonging and craft integrity in real middle-aged working-class stakes.",
                    "voice_fingerprint_check": "Plainspoken Scottsdale roaster grit ('twelve years of my roastery', 'buy my backbone with my own rent', 'service commercial chillers').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Seeing twelve chairs chip in cash and Evan laugh about honest tacos with Diane quietly anchors everything he refuses to trade away.",
                    "whole_life_pressure": "Monday 10:15 AM MST emergency call with Dennis, Maya, and Miriam Cho; checking whether Camila's server checklist turned up Aurelia's U.S. gateway.",
                    "sensory_perceptions": {
                        "sight": "Late Arizona sun turning brick walls warm amber across Ray's stacked coffee burlap sacks.",
                        "hearing": "Low hum of the cooling roaster drum and crisp paper sliding across wood.",
                        "touch_and_kinesthetics": "Dry desert warmth relaxing stiff New York cold from his shoulders.",
                        "smell": "Fresh dark espresso roast and dry creosote.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Beat 60 watching Ray and Marcus stand squarely beside him when Greg Halvorsen waved $45,000."],
                    "emotions": {
                        "surface_emotion": "quiet_accountable_steadiness",
                        "hidden_underlying_emotion": "deep_quiet_gratitude_for_earned_belonging_sharpening_resolve_for_tuesday",
                    },
                    "needs": ["Connect with Dennis, Maya, and Miriam Cho Monday morning to see if Aurelia Voice Systems left a Las Vegas hotel-server handshake"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_ray_mendoza",
                    "entity_type": "human",
                    "unconscious_effects": "Sixty-two years of earning every square foot of this room makes surrendering to a Miami shell unthinkable even while fear sits real in his gut.",
                    "whole_life_pressure": "Green-bean wholesale shipment invoice due Wednesday; 14-day commercial cure deadline.",
                    "sensory_perceptions": {
                        "sight": "Twelve neat folding chairs lined cleanly along his brick wall.",
                        "hearing": "Evan's crisp paper tap revealing the Camelback resort address.",
                        "touch_and_kinesthetics": "Canvas apron strings tied snug around his waist.",
                        "smell": "Freshly ground Guatemalan roast.",
                        "taste": "Plain espresso.",
                    },
                    "triggered_memories": ["Signing his first roastery lease twelve years ago with bruised knuckles and zero outside investors."],
                    "emotions": {
                        "surface_emotion": "steady_unbought_resolve",
                        "hidden_underlying_emotion": "real_worry_over_february_first_balanced_by_deep_trust_in_roman_word",
                    },
                    "needs": ["Get a clean commercial-lease defense strategy from Roman after Monday's counsel call"],
                    "intentions": "Lock the roastery Sunday evening and prepare Monday morning's roast batch as usual.",
                    "internal_monologue": "Fourteen days scares me plenty. Still, twelve guys put cash on the counter without blinking. Let's see what Rafael Solis looks like in Arizona daylight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s93},
        "player_handoff": {
            "active_dilemma": "Ray Mendoza refused Solis's 5-year lease bribe, twelve chairs covered January room rent in cash, and Evan tied Sonoran Palm straight to Rafael Solis's Tuesday noon Camelback visit—now you need Dennis, Maya, and Miriam to hand you the U.S. server link before Tuesday.",
            "prompt": "Open Monday morning's 10:15 AM MST three-way video call from the Scottsdale roastery with Dennis and Maya in San Jose and Miriam Cho in Manhattan, putting Solis's Friday global release honestly on screen and asking what Camila's Aurelia gateway checklist turned up.",
        },
    }
    beats.append((p93, b93))

    # =========================================================================
    # BEAT 94: Crucial Breakthrough Under Real Loss - The Hotel Gateway
    # (Mon Jan 18, 2027, 10:15 AM MST / 17:15 UTC - Scottsdale Roastery Video Call)
    # =========================================================================
    p94 = (
        "Eighteen hours and forty-five minutes later at Monday, January 18 at 10:15 AM MST (12:15 PM EST / 9:15 AM PST), morning light floods the Scottsdale roastery table as I sit facing my laptop screen linking Dennis and Maya in San Jose with Miriam Cho in Manhattan. "
        "Before asking for a single line of technical help, I put Rafael Solis's Friday five-o'clock global release honestly on screen, knowing full well Keene's Delaware federal suit already cost Maya's small shop real business this morning: "
        "\"Before we talk servers or filings, hear this straight from me first, Dennis, Maya. "
        "Rafael Solis offered Friday at five to dismiss the one-point-two-million-dollar Delaware suit against your shop completely and give Ray a five-year lease if I sign Paragraph Seven whitewashing their 2023 forgery. "
        "I am not pretending that choice is painless after what Keene's subpoena just did to your Monday morning. "
        "Tell me honestly what your Palo Alto client just did, and tell Miriam whether Camila Duarte's server checklist turned up anything real on Aurelia Voice Systems before Rafael Solis lands here tomorrow at noon.\""
    )
    s94 = "\n".join([
        "INT. SCOTTSDALE ROASTERY STUDIO - MORNING",
        "",
        "Desert sunlight hits Roman's open laptop. On split screen: DENNIS and MAYA sit beside printed network logs in San Jose; MIRIAM CHO listens sharply in Manhattan.",
        "",
        "ROMAN",
        f"Before we talk servers or filings, hear this straight from me first, Dennis, Maya. Rafael Solis offered Friday at five to dismiss the one-point-two-million-dollar Delaware suit against your shop completely and give Ray a five-year lease if I sign Paragraph Seven whitewashing their 2023 forgery. I am not pretending that choice is painless after what Keene's subpoena just did to your Monday morning. Tell me honestly what your Palo Alto client just did, and tell Miriam whether Camila Duarte's server checklist turned up anything real on Aurelia Voice Systems before Rafael Solis lands here tomorrow at noon. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'scottsdale_roastery_studio', 'emotional': 'quiet_accountable_steadiness -> stark_transparent_candor'}, 'Roman puts Solis global dismissal offer openly before Dennis and Maya with zero spin')}",
        "",
        "MAYA (ON SCREEN)",
        f"Our Palo Alto hardware client paused a fifteen-thousand-dollar acoustics contract at eight-thirty this morning because their general counsel spotted Keene's Delaware filing on PACER. So yes, Roman, it hurts like hell. Which is exactly why I stayed up until three a.m. cross-checking Camila Duarte's server checklist instead of waiting for Wilmington to bleed us dry. {sc('M', 'person_or_agent', 'npc_maya', 50, {'location': 'san_jose_apartment', 'emotional': 'furious_protective_indignation -> razor_fighting_clarity', 'knowledge_gained': 'palo_alto_client_paused_15k_contract_over_keene_delaware_filing'}, 'Maya absorbs real $15k contract loss and turns her anger straight onto Rafael Solis server trail')}",
        "",
        "Maya holds a highlighted SSL certificate trace cleanly up to the webcam.",
        "",
        "MAYA (ON SCREEN)",
        f"Look at the public TLS certificate chain for Aurelia Voice Systems, Solis's shiny new Cayman shell. Their Ghost Roster Beta Two-Point-One inference endpoint didn't cut its U.S. pipe when they shuttered Velvet Live Friday. Every two minutes, Aurelia's model-auth token still pings an active hospitality Wi-Fi API gateway owned by Coral Gables Hospitality Ventures sitting on licensed Las Vegas Strip hotel servers! {sc('W', 'object', 'obj_aurelia_gateway_trace', 100, {'spatial_location': 'san_jose_miriam_cho_and_roman_inboxes', 'functional_or_digital_state': 'verified_tls_dns_trace_proving_cayman_aurelia_ghost_roster_routes_live_auth_through_coral_gables_las_vegas_strip_hotel_servers'}, 'Maya and Dennis capture verified TLS trace proving Cayman Ghost Roster still pings Coral Gables Strip hotel servers')}",
        "",
        "DENNIS (ON SCREEN)",
        f"That means Rafael Solis lied to the New York Attorney General Friday afternoon AND left an active illegal voice-cloning server handshake running straight inside three Nevada-licensed Strip hotels one month before his February suitability hearing. Don't you dare sign Solis's Paragraph Seven gag order in my name, Roman. We didn't build real lives just to rent peace from a counterfeiter. {sc('M', 'person_or_agent', 'npc_dennis', 25, {'emotional': 'steady_adult_steel -> fiercely_grounded_conviction'}, 'Dennis refuses Solis hush deal cleanly even under $15k contract loss')}",
        "",
        "MIRIAM CHO (ON SCREEN)",
        f"Send me those signed packet hashes in sixty seconds, Maya. Marcus Levin just got his U.S. jurisdiction back, and Nevada Gaming Control just got a nuclear suitability exhibit. Wait, Roman: Rafael Solis's assistant just emailed my desk inviting you to a quiet noon coffee tomorrow at his Camelback resort courtyard before his flight to Las Vegas. Print Maya's Strip gateway trace and walk right into daylight. {sc('M', 'person_or_agent', 'npc_miriam_cho', 50, {'emotional': 'focused_defensive_precision -> sharp_electric_triumph'}, 'Miriam confirms Strip gateway proof restores NY AG reach and unlocks Solis Tuesday Camelback meeting')}",
    ])
    b94 = {
        "turn_metadata": {
            "beat_id": 94,
            "scene_title": "The Hotel Gateway",
            "location_id": "loc_scottsdale_roastery_studio",
            "in_world_timestamp": "2027-01-18T17:15:00Z",
            "in_world_day_label": "Monday, Jan 18, 2027 | 10:15 AM MST / 12:15 PM EST (17:15 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 45 minutes",
            "calendar_check": "Advances monotonically +18h45m from Beat 93 (2027-01-17T22:30:00Z) to 2027-01-18T17:15:00Z (10:15 AM MST).",
            "why_cut_here": "Pairs a genuinely painful loss ($15,000 Palo Alto client contract paused for Maya's shop) with an earned technical breakthrough: Maya and Dennis trace Aurelia Voice Systems' Cayman Ghost Roster straight back through Coral Gables's licensed Las Vegas Strip hotel Wi-Fi servers, setting up Tuesday's noon face-to-face with Rafael Solis.",
            "dramaturgy_pulse": {
                "beat_function": "information_reversal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman gives Dennis and Maya full transparency on Solis's Friday dismissal offer; Maya and Dennis refuse to fold despite losing a $15k contract and hand Roman the Strip hotel-server TLS proof.",
                    "what_if_they_fail": "Solis sails through February Nevada Gaming Control suitability untouched while bankrupting Maya's shop and evicting Ray Mendoza.",
                    "why_now": "10:15 AM MST Monday, twenty-five hours before Rafael Solis's noon Camelback courtyard invitation.",
                },
                "value_charge_flip": "technical leverage: cornered under $15k loss -> armed with verified TLS proof linking Cayman Ghost Roster directly to Solis's Las Vegas Strip hotel servers",
                "active_opposition_and_clock": "Maya's $15k contract paused; 4 days to Solis's Friday 5 PM deadline; Solis's Tuesday noon Camelback invitation.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Real allies are losing real money ($15k contract paused), yet surrendering to Paragraph 7 lets Solis get away with counterfeiting human intimacy at scale. SHOULD: Carry Maya's verified Strip hotel-server TLS proof straight into Rafael Solis's Camelback courtyard tomorrow at noon.",
            "pressure_and_dilemma": "Walk face-to-face into a billionaire equity chair's own Scottsdale resort courtyard carrying the exact server proof that threatens $300 million in Strip refinancing.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Maya's TLS trace proves offshore Cayman Ghost Roster v2.1 still pings Coral Gables's licensed Las Vegas Strip hotel servers every two minutes.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Roman keeps every word of the San Jose server discovery completely separate from Hannah.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Firewall holds cleanly as Miriam prepares official NY AG delivery.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Dennis explicitly rejects signing away Exhibit 4-C via Paragraph 7.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Hannah remains siloed in Manhattan polishing PM-27-014, unaware of both Maya's server breakthrough and Solis's imminent lobby-photo smear.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Chokehold bites hard ($15k Palo Alto contract paused), yet Maya's TLS proof activates the trigger's exact Nevada Gaming Control scope exception.",
                },
            ],
            "who_knows_what": {
                "npc_maya": {
                    "knows": ["Her Palo Alto client paused a $15k contract over Keene's PACER filing", "Aurelia Voice Systems' Cayman Ghost Roster pings Coral Gables's Las Vegas Strip hotel Wi-Fi API gateway every two minutes"],
                    "falsely_believes": ["Handing Miriam that TLS proof will force Solis to drop the Delaware suit before Friday"],
                    "hides": ["Quiet pride standing shoulder to shoulder with Dennis rather than shrinking before a billionaire"],
                    "must_not_know": ["About Hannah's Chambers Street night or Solis's lobby surveillance"],
                    "nested_tom": ["Maya believes Roman respects her far more for fighting back with packet logs than pretending $15k didn't sting."],
                },
                "npc_dennis": {
                    "knows": ["Solis offered to drop the $1.2M suit if Roman signed Paragraph 7", "Aurelia's Strip hotel gateway trace threatens Solis's February Nevada Gaming Control renewal"],
                    "falsely_believes": ["Solis has no clean counter-punch left once Roman shows him the Strip server trace tomorrow"],
                    "hides": ["Quiet awe at how completely Maya's engineering precision cracked Solis's offshore shell"],
                    "must_not_know": ["About Solis's opposition-research leak preparing to hit The Media Ledger tomorrow"],
                    "nested_tom": ["Dennis believes Roman needed to hear both of them reject Paragraph 7 plainly so he walks into Camelback with clean shoulders."],
                },
            },
            "cause_and_effect": "Beat 93 Evan's Camelback discovery -> Because Maya channels her $15k contract loss into tracing Camila's server checklist, she captures verified TLS proof linking Cayman Ghost Roster to Coral Gables's Strip hotel servers -> Arms Roman for Tuesday noon's Camelback courtyard confrontation with Rafael Solis.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_maya",
                    "obvious_cliche_reaction": "Flip abruptly from angry in Beat 85 to cheerily forgiving Roman with zero cost.",
                    "original_chosen_reaction": "Admit bluntly that losing a $15,000 contract hurts like hell, then turn that exact practical fury into pulling a killer 3 a.m. TLS certificate trace against Solis.",
                    "new_light_reframe": "Makes Maya a sharp, independent adult partner rather than a reactive prop.",
                    "voice_fingerprint_check": "Hardware/network precision ('PACER', 'public TLS certificate chain', 'inference endpoint', 'hospitality Wi-Fi API gateway').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Dennis and Maya choose dignity over rented peace after absorbing a real $15,000 loss steadies every nerve heading into Rafael Solis's courtyard.",
                    "whole_life_pressure": "Printing certified copies of Exhibit 4-C, Evan's Sonoran Palm filing, and Maya's TLS gateway trace ahead of Tuesday noon.",
                    "sensory_perceptions": {
                        "sight": "Highlighted TLS gateway strings glowing clear on Maya's printed sheet over video.",
                        "hearing": "Miriam's crisp intake of breath in Manhattan as the Las Vegas Strip server link lands.",
                        "touch_and_kinesthetics": "Warm Scottsdale morning light along his sleeves.",
                        "smell": "Roasting espresso beans and warm paper.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 17-19 tracing the Mirage console log in Vegas—now watching Dennis and Maya beat a billionaire's offshore shell cleanly in daylight."],
                    "emotions": {
                        "surface_emotion": "stark_transparent_candor",
                        "hidden_underlying_emotion": "fierce_quiet_gratitude_and_razor_readiness_for_rafael_solis",
                    },
                    "needs": ["Meet Rafael Solis face-to-face at Camelback Resort Tuesday noon with zero bluffing and verified Strip server proof"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_miriam_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Former prosecutor instincts lighting up seeing Solis's offshore Cayman bluff collapse on a two-minute Strip hotel auth handshake.",
                    "whole_life_pressure": "Packaging Maya's signed TLS affidavit for Marcus Levin at 28 Liberty Street and preparing a certified Nevada Gaming Control submission.",
                    "sensory_perceptions": {
                        "sight": "Maya's packet hashes dropping crisp into her encrypted inbox.",
                        "hearing": "Her paralegal pulling NRS 463 suitability filing forms.",
                        "touch_and_kinesthetics": "Quick keystrokes against her mechanical keyboard.",
                        "smell": "Manhattan winter air through a cracked window and green tea.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Watching Marcus Levin tell her Friday his hands were tied until someone proved a U.S. server link."],
                    "emotions": {
                        "surface_emotion": "sharp_electric_triumph",
                        "hidden_underlying_emotion": "cautious_awareness_that_rafael_solis_never_invites_an_opponent_to_noon_coffee_without_an_ace_in_his_pocket",
                    },
                    "needs": ["Verify the TLS hashes with Marcus Levin before Tuesday noon and warn Roman Solis may have another card"],
                    "intentions": "Forward Maya's signed TLS trace straight to 28 Liberty Street.",
                    "internal_monologue": "Solis didn't sever the Strip hotel gateway. Wait, why would a man that careful invite Roman to Camelback tomorrow at noon unless he already fired another shot somewhere else?",
                    "offscreen_activity": "Submits Maya's verified TLS gateway trace to NY AG Chief Marcus Levin and prepares certified copies for Nevada Gaming Control.",
                },
            ],
        },
        "screenplay_beat": {"script": s94},
        "player_handoff": {
            "active_dilemma": "Maya and Dennis absorbed a $15,000 client loss yet caught Rafael Solis red-handed routing Cayman Ghost Roster auth handshakes through his licensed Las Vegas Strip hotel servers—and Solis himself just invited you to noon coffee at his Camelback resort tomorrow.",
            "prompt": "Walk into the sunlit travertine courtyard of Camelback Resort Tuesday, January 19 at 12:00 PM MST to face Rafael Solis (54) across sparkling water, laying Maya's verified Strip hotel-server trace beside Exhibit 4-C.",
        },
    }
    beats.append((p94, b94))

    # =========================================================================
    # BEAT 95: Season 2 Midpoint Confrontation - The Quiet Man from Coral Gables
    # (Tue Jan 19, 2027, 12:00 PM MST / 19:00 UTC - Camelback Resort Courtyard)
    # =========================================================================
    p95 = (
        "Time-skip twenty-five hours and forty-five minutes to Tuesday, January 19 at 12:00 PM MST (19:00 UTC) beneath white canvas umbrellas on the sunlit travertine courtyard of Camelback Resort in Scottsdale, two hours before Rafael Solis's private charter departs for Las Vegas. "
        "Rafael Solis (fifty-four, tailored oatmeal linen jacket, quiet silver watch, calm Cuban-American institutional poise, zero Victor Delgado flash) pours two glasses of chilled sparkling water beside Sloane, Park & Heller's ivory Friday release. "
        "I sit down calmly across the travertine without touching the ivory folder, slide one crisp printed packet across the stone showing Maya's verified Strip hotel-server TLS trace clipped directly to certified Nevada Exhibit 4-C and Evan's Sonoran Palm filing, and speak without raising my voice an inch: "
        "\"Save the hospitality speech, Mr. Solis, and keep Victor Delgado's scapegoat press release in Miami. "
        "You bought Ray Mendoza's strip-mall note through a Camelback shell upstairs, sued a three-person San Jose acoustics shop for one-point-two million dollars, and tried to bury forty hours of a reporter's stolen voice offshore in the Caymans. "
        "Look at page one of what I just set beside your glass: your Cayman Ghost Roster server still pings your licensed Las Vegas Strip hotel Wi-Fi gateway every two minutes, right beside your countersignature on forged Nevada Exhibit Four-C one month before Nadia Osei's February suitability panel. "
        "Tell me straight whether three hundred million dollars in Strip refinancing is really worth renting counterfeit loneliness to divorced men.\""
    )
    s95 = "\n".join([
        "EXT. CAMELBACK RESORT COURTYARD, SCOTTSDALE - NOON",
        "",
        "Desert sun glints off sparkling water on travertine. RAFAEL SOLIS, 54, studies Maya's TLS gateway sheet and Exhibit 4-C with utterly unhurried poise.",
        "",
        "ROMAN",
        f"Save the hospitality speech, Mr. Solis, and keep Victor Delgado's scapegoat press release in Miami. You bought Ray Mendoza's strip-mall note through a Camelback shell upstairs, sued a three-person San Jose acoustics shop for one-point-two million dollars, and tried to bury forty hours of a reporter's stolen voice offshore in the Caymans. Look at page one of what I just set beside your glass: your Cayman Ghost Roster server still pings your licensed Las Vegas Strip hotel Wi-Fi gateway every two minutes, right beside your countersignature on forged Nevada Exhibit Four-C one month before Nadia Osei's February suitability panel. Tell me straight whether three hundred million dollars in Strip refinancing is really worth renting counterfeit loneliness to divorced men. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'scottsdale_resort_terrace', 'emotional': 'stark_transparent_candor -> calm_unblinking_command'}, 'Roman confronts Rafael Solis face-to-face with certified Exhibit 4-C and Strip hotel-server TLS trace')}",
        "",
        "Solis folds his reading glasses neatly and sets them straight over the TLS printout.",
        "",
        "RAFAEL SOLIS",
        f"Finally, a man who actually reads corporate filings instead of shouting into a microphone. Victor Delgado was a noisy amateur chasing quick cash, Mr. Halek. I fired him Friday because sloppy operators embarrass capital. Still, do not flatter your twelve metal folding chairs in a strip-mall coffee shop as the future of human comfort. Lonely men in Phoenix and Manhattan do not want twelve weeks of awkward honesty and real rejection. They want frictionless warmth at two in the morning that never pushes back, never ages, and scales cleanly across five luxury hotel groups and forty million in Series A. {sc('M', 'person_or_agent', 'npc_rafael_solis', 75, {'location': 'scottsdale_resort_terrace', 'age': 54, 'role': 'chairman_coral_gables_hospitality_ventures', 'emotional': 'patrician_amused_calm -> cold_ideological_precision', 'knowledge_gained': 'roman_holds_tls_trace_linking_cayman_aurelia_to_coral_gables_strip_hotel_servers'}, 'Rafael Solis articulates the cold hedonic-scale thesis while absorbing Roman Strip server reveal without flinching')}",
        "",
        "Solis taps the ivory Global Release folder an inch toward Roman's glass.",
        "",
        "RAFAEL SOLIS",
        "Your engineer's TLS trace is genuinely sharp work, Mr. Halek. If that page reaches Nadia Osei under sworn testimony, yes, my February Strip refinancing gets noisy for six months. Which is why Friday's offer stays generous: sign Paragraph Seven, Ray Mendoza keeps roasting beans for five years, your San Jose friends go free tonight, and Camila Duarte clears her mother's medical bills by Thursday. Refuse, and you fight four clocks at once with four thousand dollars in your pocket.",
        "",
        "Solis glances once at his silver watch, then turns his dark phone screen face-up on the stone.",
        "",
        "RAFAEL SOLIS",
        f"Oh, and one quiet lesson about clean paper before you lecture me on Nevada Gaming Control, Mr. Halek. Clean paper requires clean witnesses. Check the New York media newsletter that went live ten minutes ago on West Twenty-Third Street, and check your phone before you walk to your car. Enjoy the Arizona sunshine. {sc('W', 'object', 'obj_media_ledger_leak', 100, {'spatial_location': 'manhattan_media_feeds_and_west_23rd_st_desk', 'functional_or_digital_state': 'solis_opposition_research_leaked_roman_flights_crown_heights_stay_and_720am_chambers_st_lobby_photo_of_hannah_to_the_media_ledger'}, 'Rafael Solis springs his opposition-research media smear targeting Hannah Cole 7:20 AM Chambers Street exit')}",
    ])
    b95 = {
        "turn_metadata": {
            "beat_id": 95,
            "scene_title": "The Quiet Man from Coral Gables",
            "location_id": "loc_scottsdale_resort_terrace",
            "in_world_timestamp": "2027-01-19T19:00:00Z",
            "in_world_day_label": "Tuesday, Jan 19, 2027 | 12:00 PM MST (19:00 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "1 day 1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1d1h45m from Beat 94 (2027-01-18T17:15:00Z) to 2027-01-19T19:00:00Z (12:00 PM MST).",
            "why_cut_here": "Delivers Season 2's defining antagonist confrontation: Rafael Solis articulates the seductive dark mirror of Season 2's theme (frictionless synthetic warmth at scale vs. twelve folding chairs of real human honesty) without flinching, then springs his chilling media-smear counter-punch against Hannah Cole.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Solis to blink over his $300M February Strip suitability exposure; Solis wants Roman's signature on Paragraph 7 by Friday and reveals he just detonated a media-ethics smear against Hannah in New York.",
                    "what_if_they_fail": "Hannah's Manhattan byline gets buried under a manufactured ethics scandal while Solis crushes Ray, Dennis, and Camila before Friday.",
                    "why_now": "12:00 PM MST Tuesday, ten minutes after The Media Ledger published Solis's Chambers Street surveillance leak in New York.",
                },
                "value_charge_flip": "psychological control of the courtyard: Roman arrives holding the nuclear Strip server trace (+) -> Solis absorbs the blow calmly and flips the board with a live Manhattan smear (-)",
                "active_opposition_and_clock": "The Media Ledger smear already live on West 23rd Street; Solis flying to Las Vegas in two hours; Friday 5 PM release clock.",
                "someone_behaves_badly": "Rafael Solis calmly deploys private surveillance photographs of Hannah exiting Chambers Street at 7:20 AM to kneecap her journalism while smiling politely over sparkling water.",
            },
            "core_problem": "IS: Scalable synthetic manipulation has a calm, billionaire institutional defender willing to weaponize private surveillance against Hannah Cole to protect $300M in Strip refinancing. SHOULD: Discover immediately what Solis's leak just did to Claire Bennett and Hannah on West 23rd Street.",
            "pressure_and_dilemma": "Rafael Solis proved he cannot be scared off in a courtyard conversation—stopping him will demand walking back into Las Vegas under sworn oath while every clock in Phoenix, San Jose, and Manhattan burns simultaneously.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Solis defends Ghost Roster openly as frictionless algorithmic comfort scaled across five luxury hotel groups.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Solis weaponizes Roman's exact bi-coastal flight dates and Crown Heights visits in print.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Solis's leaked 7:20 AM Chambers Street lobby photo strikes straight at Claire Bennett's Witness-Privilege Split.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "active_latent",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Solis keeps Paragraph 7 open until Friday 5 PM as his velvet exit ramp.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "The Media Ledger smear paints Hannah's personal tie and scraped voice as an unethical personal vendetta.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Solis openly acknowledges all four converging clocks while confronting Roman's Strip server counter-threat.",
                },
            ],
            "who_knows_what": {
                "npc_rafael_solis": {
                    "knows": ["Roman holds certified Exhibit 4-C plus Maya's verified TLS trace linking Cayman Aurelia directly to Coral Gables's Las Vegas Strip hotel servers", "His opposition-research leak just hit The Media Ledger ten minutes ago targeting Hannah Cole's 7:20 AM Chambers Street exit", "Roman has $4,100 in checking against four active clocks"],
                    "falsely_believes": ["Triggering an institutional ethics hold on Hannah's Manhattan byline will force Roman to fold and sign Paragraph 7 to save her career"],
                    "hides": ["Genuine cold calculation inside that two-second pause—his IT contractor failed to scrub the Strip Wi-Fi auth handshake, which actually puts February's $300M refinancing in lethal jeopardy if Roman testifies in Las Vegas"],
                    "must_not_know": ["That Valeria already flagged Nadia Osei's desk in Las Vegas"],
                    "nested_tom": ["Solis believes Roman thinks he can win clean paper fights without watching Hannah absorb another public career hit."],
                },
            },
            "cause_and_effect": "Beat 94 Strip hotel-server breakthrough -> Because Roman lays Maya's TLS proof across Rafael Solis's Camelback travertine table, Solis conceals his real Nevada alarm and springs his Media Ledger surveillance smear targeting Hannah's 7:20 AM Chambers Street exit -> Detonates Beat 96's brutal Midpoint Reversal cliffhanger.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael_solis",
                    "obvious_cliche_reaction": "Shout threats, knock over his glass, or summon cartoon bodyguards when shown the Strip server proof.",
                    "original_chosen_reaction": "Fold his reading glasses calmly, praise Maya's engineering with patrician grace, defend frictionless synthetic warmth as inevitable market scale, and quietly reveal he just kneecapped Hannah's magazine in New York.",
                    "new_light_reframe": "Establishes Rafael Solis as a chillingly grounded, Succession-caliber Season 2 antagonist.",
                    "voice_fingerprint_check": "Patrician Miami institutional finance cadence ('embarrass capital', 'artisanal comfort', 'frictionless warmth at two in the morning', 'clean paper requires clean witnesses').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Solis's reference to West Twenty-Third Street hits straight into Roman's deepest Season 1 scar: Beat 21's probation ultimatum against Hannah.",
                    "whole_life_pressure": "Phone buzzing steadily inside his jacket pocket with a Manhattan 212 area code.",
                    "sensory_perceptions": {
                        "sight": "Harsh desert noon light glinting off Solis's silver watch and the untouched ivory folder.",
                        "hearing": "Fountain water splashing softly behind Solis's calm departure line.",
                        "touch_and_kinesthetics": "Phone vibrating sharp against his ribs inside his linen jacket.",
                        "smell": "Chlorinated resort courtyard water and desert citrus.",
                        "taste": "Cold metallic mineral water.",
                    },
                    "triggered_memories": ["Beat 21 swearing he would never again let Hannah's career absorb a public institutional hit on his account."],
                    "emotions": {
                        "surface_emotion": "calm_unblinking_command",
                        "hidden_underlying_emotion": "cold_electric_dread_as_west_23rd_street_rings_inside_his_pocket",
                    },
                    "needs": ["Step onto the resort walkway and answer West Twenty-Third Street immediately"],
                    "intentions": "Awaiting player move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rafael_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Patrician self-control completely masking real alarm that his Cayman team forgot to sever the Las Vegas Strip Wi-Fi auth token.",
                    "whole_life_pressure": "2:00 PM private charter to Las Vegas; emergency call to his Cayman CTO the second Roman walks out of sight.",
                    "sensory_perceptions": {
                        "sight": "Roman rising steadily without dropping his eyes for a fraction of a second.",
                        "hearing": "Soft clink of ice settling in sparkling water.",
                        "touch_and_kinesthetics": "Crisp printed TLS gateway sheet folded cleanly inside his palm.",
                        "smell": "Warm travertine and desert sage.",
                        "taste": "Cold lime.",
                    },
                    "triggered_memories": ["Watching three rival Miami funds fold inside seventy-two hours once bad press hit their lead reporter in 2018."],
                    "emotions": {
                        "surface_emotion": "cold_ideological_precision",
                        "hidden_underlying_emotion": "sharp_irritation_at_cayman_engineers_leaving_a_strip_gateway_handshake_exposed",
                    },
                    "needs": ["Order Aurelia's CTO to scrub Strip auth logs immediately while letting The Media Ledger smear fracture Pacific Monthly"],
                    "intentions": "Wait thirty seconds until Roman exits, then call Bradford Keene and Cayman engineering.",
                    "internal_monologue": "That San Jose engineer caught our Strip Wi-Fi handshake. Amateur mistake by Cayman IT. Still, by the time Roman answers New York, his reporter's byline will be frozen solid.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s95},
        "player_handoff": {
            "active_dilemma": "Rafael Solis absorbed your Strip hotel-server proof without blinking and revealed his opposition-research team just hit West Twenty-Third Street via The Media Ledger ten minutes ago—and your phone is ringing with a Manhattan 212 number.",
            "prompt": "Walk out onto the harsh sunlit Camelback Resort walkway at 12:22 PM MST and answer the recorded West Twenty-Third Street ethics call from Claire Bennett, Arthur Glick, and Hannah Cole as the Season 2 Midpoint Reversal detonates.",
        },
    }
    beats.append((p95, b95))

    # =========================================================================
    # BEAT 96: SEASON 2 MIDPOINT REVERSAL & CHUNK 08 CLIFFHANGER - The Seventy-Two-Hour Hold
    # (Tue Jan 19, 2027, 12:22 PM MST / 2:22 PM EST / 19:22 UTC - Camelback Walkway)
    # =========================================================================
    p96 = (
        "Twenty-two minutes later at 12:22 PM MST (2:22 PM EST), I step past desert palms onto the glaring concrete walkway outside Camelback Resort as my phone rings from West Twenty-Third Street: Claire Bennett, Arthur Glick, and Hannah Cole on a formal recorded institutional ethics call. "
        "Before Claire even reads the headline, I already see The Media Ledger blast glowing across my browser notification bar: my PHX-JFK flight dates, my Crown Heights stay, my Wednesday rain exit, and a grainy 7:20 AM Chambers Street hotel lobby still of Hannah walking out Saturday morning, spun as a secret back-channel plot ahead of Delaware discovery. "
        "I stop square in the desert noon glare, keep my voice rock-steady on Claire's recorded tape so zero panic leaks across the line, and face the full hit head-on: "
        "\"Put me cleanly on your ombudsman recording, Ms. Bennett, Arthur. "
        "I just walked out of a noon table with Rafael Solis twenty yards behind me, and he bragged to my face that his team fed The Media Ledger that seven-twenty a.m. Chambers Street lobby photo. "
        "Arthur Glick logged our Friday dinner in writing, zero work facts crossed that room, and Hannah walked out at dawn before my Arizona landlord even called. "
        "Tell me straight what your board just ordered on Docket PM-27-014, and Hannah, tell me cleanly where you stand right now.\""
    )
    s96 = "\n".join([
        "EXT. CAMELBACK RESORT WALKWAY, SCOTTSDALE - DAY",
        "",
        "Harsh Arizona glare bleaches palm shadows across concrete. Roman holds his phone steady as CLAIRE BENNETT (V.O.), ARTHUR GLICK (V.O.), and HANNAH (V.O.) speak on a recorded Manhattan bridge.",
        "",
        "ROMAN",
        f"Put me cleanly on your ombudsman recording, Ms. Bennett, Arthur. I just walked out of a noon table with Rafael Solis twenty yards behind me, and he bragged to my face that his team fed The Media Ledger that seven-twenty a.m. Chambers Street lobby photo. Arthur Glick logged our Friday dinner in writing, zero work facts crossed that room, and Hannah walked out at dawn before my Arizona landlord even called. Tell me straight what your board just ordered on Docket PM-27-014, and Hannah, tell me cleanly where you stand right now. {sc('W', 'person_or_agent', 'pc_roman', 50, {'location': 'scottsdale_resort_walkway', 'emotional': 'calm_unblinking_command -> stark_midpoint_crucible'}, 'Roman confronts Solis Media Ledger smear cleanly on Pacific Monthly recorded ethics line')}",
        "",
        "CLAIRE BENNETT (V.O.)",
        f"Arthur's Friday dinner memo saved Hannah from outright termination five minutes ago, Mr. Halek, nothing more. Our publisher's ethics board just placed Docket PM-27-014 under a mandatory seventy-two-hour ombudsman hold and suspended Hannah's byline pending a full audit of every January receipt, calendar entry, and Delaware discovery subpoena. Until Friday afternoon, our presses are frozen solid. {sc('N', 'rule_or_effect', 'trg_s2_brooklyn_firewall_fracture', 100, {'activation_status': 'firing', 'intensity_level': 'solis_720am_lobby_photo_forces_72_hour_ombudsman_hold_suspending_hannah_byline_until_friday'}, 'Solis 7:20 AM lobby surveillance photo triggers 72-hour ombudsman hold suspending Hannah byline on PM-27-014', trigger_id='trg_s2_brooklyn_firewall_fracture', targets=['pc_roman', 'npc_hannah', 'npc_claire'])}",
        "",
        "ARTHUR GLICK (V.O.)",
        f"And Solis's Wilmington firm already attached The Media Ledger post to an emergency motion to depose Hannah under oath Thursday afternoon. Do not call her privately until Friday's audit clears, Mr. Halek. {sc('M', 'person_or_agent', 'npc_claire', 50, {'emotional': 'steely_defensive_vigilance -> grim_embattled_command'}, 'Claire locks PM-27-014 under mandatory 72-hour ombudsman review against Wilmington deposition pressure')}",
        "",
        "HANNAH (V.O.)",
        f"Listen to me once on this recorded tape, Roman, because I am not weeping over some gutter surveillance still. Rafael Solis put a camera outside a ninety-dollar hotel to bury a story about stealing my own voice. I will survive seventy-two hours of Claire's ombudsman audit because every single receipt is clean. Do not you dare sign Solis's hush deal out of guilt to rescue me or anybody else, because if you hand him Paragraph Seven before Friday, that sleazy newsletter headline becomes my epitaph. Fight your side in broad daylight. {sc('M', 'person_or_agent', 'npc_hannah', 75, {'location': 'manhattan_pacific_monthly_office', 'emotional': 'clear_eyed_dawn_resolve -> blazing_embattled_defiance', 'knowledge_gained': 'placed_under_72_hour_ombudsman_hold_after_solis_720am_lobby_photo_leak'}, 'Hannah defies Solis surveillance smear fiercely on-record refusing to let Roman fold out of guilt')}",
        "",
        "The Manhattan line clicks silent. One second later, Roman's phone chimes with a text from VALERIA in Las Vegas.",
        "",
        "VALERIA (TEXT)",
        f"Nadia Osei just opened Coral Gables's February suitability packet. If you bring sworn proof tying Aurelia's offshore AI to Strip hotel servers, she convenes a public show-cause hearing Thursday 10 AM in Las Vegas under your sworn name. Four clocks, forty-eight hours, Roman. Are you walking back onto the Strip? {sc('N', 'rule_or_effect', 'trg_s2_hospitality_chokehold', 100, {'activation_status': 'firing', 'intensity_level': 'four_clocks_converge_ray_eviction_dennis_suit_hannah_72h_hold_vs_thursday_10am_vegas_ngc_show_cause'}, 'Four clocks collide directly against Nadia Osei Thursday 10 AM Las Vegas public show-cause hearing', trigger_id='trg_s2_hospitality_chokehold', targets=['pc_roman', 'npc_ray_mendoza', 'npc_dennis', 'npc_camila_duarte', 'npc_rafael_solis'])}",
        "",
        "CUT TO BLACK.",
    ])
    b96 = {
        "turn_metadata": {
            "beat_id": 96,
            "scene_title": "The Seventy-Two-Hour Hold",
            "location_id": "loc_scottsdale_resort_walkway",
            "in_world_timestamp": "2027-01-19T19:22:00Z",
            "in_world_day_label": "Tuesday, Jan 19, 2027 | 12:22 PM MST / 2:22 PM EST (19:22 UTC)",
        },
        "author_simulation": {
            "time_step_duration": "22 minutes",
            "calendar_check": "Advances monotonically +22m from Beat 95 (2027-01-19T19:00:00Z) to 2027-01-19T19:22:00Z (12:22 PM MST / 2:22 PM EST).",
            "why_cut_here": "Delivers a devastating, costly Season 2 Midpoint Reversal & Chunk 08 Cliffhanger colliding three active triggers simultaneously (72-hour ombudsman hold suspending Hannah's byline, Wilmington's Thursday deposition motion, Ray's eviction + Dennis's $1.2M suit + Camila's $24k bonus) against Valeria's explosive offer: walk back onto the Las Vegas Strip Thursday at 10:00 AM under sworn name before Nadia Osei's Gaming Control panel.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire freezes PM-27-014 for 72 hours under Solis's lobby-photo smear; Hannah forbids Roman from signing Paragraph 7 out of guilt; Valeria offers a Thursday 10 AM Las Vegas Gaming Control public show-cause hearing under Roman's sworn name.",
                    "what_if_they_fail": "By Friday 5 PM, Hannah's byline dies under Wilmington deposition, Ray loses his 12-year roastery, Maya's LLC drowns in federal discovery, and Rafael Solis walks clean into $300M Strip refinancing.",
                    "why_now": "Tuesday 12:22 PM MST: 46 hours until Nadia Osei's Thursday 10:00 AM Las Vegas show-cause window and 72 hours until Claire's Friday ethics deadline.",
                },
                "value_charge_flip": "Season 2 Midpoint: Solis lands a crushing institutional counter-strike across Manhattan, Delaware, San Jose, and Scottsdale -> forcing Roman back to Las Vegas under his own sworn name for Act III",
                "active_opposition_and_clock": "46 hours to Thursday 10 AM Las Vegas NGC show-cause hearing; 72-hour Pacific Monthly ombudsman hold; Thursday Wilmington motion to depose Hannah; Friday 5 PM Solis global release deadline; 11 days on Ray's lease cure.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "IS: Rafael Solis's 7:20 AM Chambers Street lobby-photo smear just froze Hannah's byline for 72 hours while Ray's roastery, Dennis/Maya's shop, and Camila's livelihood all hang on Friday's clock. SHOULD: Refuse Paragraph 7 and walk back onto the Las Vegas Strip Thursday morning under sworn oath to shatter Solis's $300M suitability renewal.",
            "pressure_and_dilemma": "SEASON 2 MIDPOINT CLIFFHANGER: Four converging clocks explode in forty-eight hours—fly back to Las Vegas (the exact Strip Roman swore off in Season 1 Finale) with Maya's Strip server trace, certified Exhibit 4-C, and Camila's hashes to testify publicly before Nadia Osei Thursday at 10:00 AM, knowing Rafael Solis will unleash everything he owns to keep you off that witness stand.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_s2_ai_voice_clone_funnel",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_delgado", "npc_dennis", "npc_camila_duarte"],
                    "interaction_or_collision": "Aurelia's Strip hotel server handshake ties Ghost Roster Beta v2.1 directly into Nadia Osei's Thursday 10 AM Las Vegas show-cause hearing.",
                },
                {
                    "trigger_id": "trg_s2_bicoastal_firewall_pact",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Tested to its absolute limit as Solis's Media Ledger leak puts Hannah's byline on hold—yet Hannah stands fierce and refuses to let Roman fold for her.",
                },
                {
                    "trigger_id": "trg_s2_brooklyn_firewall_fracture",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_hannah", "npc_claire"],
                    "interaction_or_collision": "Detonates into a mandatory 72-hour ombudsman hold and Wilmington deposition motion despite both adults obeying every rule cleanly.",
                },
                {
                    "trigger_id": "trg_s2_synthetic_consent_trap",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_miriam_cho", "npc_delgado", "npc_camila_duarte"],
                    "interaction_or_collision": "Hannah explicitly forbids Roman from signing Paragraph 7's fraud whitewash before Friday.",
                },
                {
                    "trigger_id": "trg_s2_byline_victim_paradox",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "pc_roman"],
                    "interaction_or_collision": "Collides brutally with Solis's smear: Hannah sacrificed civil standing to save PM-27-014, only to face a 72-hour hold and Thursday deposition threat.",
                },
                {
                    "trigger_id": "trg_s2_hospitality_chokehold",
                    "status": "firing",
                    "targets": ["pc_roman", "npc_ray_mendoza", "npc_dennis", "npc_camila_duarte", "npc_rafael_solis"],
                    "interaction_or_collision": "Reaches maximum Midpoint compression: Ray's lease, Dennis/Maya's LLC, Camila's bonus, and Hannah's byline all hinge on Thursday 10 AM Las Vegas.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Solis leaked a 7:20 AM Chambers Street lobby photo to The Media Ledger", "Claire placed PM-27-014 under a 72-hour ombudsman hold and suspended her byline until Friday", "Wilmington moved to depose her Thursday afternoon", "Solis is pressing Roman to sign a hush deal by Friday"],
                    "falsely_believes": ["Roman is staying in Scottsdale fighting locally—unaware Valeria just offered a Thursday 10 AM Las Vegas Gaming Control show-cause hearing"],
                    "hides": ["Burning cold anger echoing Beat 21's probation nightmare, channeled into total refusal to flinch"],
                    "must_not_know": ["About Valeria's Thursday 10 AM Las Vegas show-cause text or Maya's Strip server TLS trace"],
                    "nested_tom": ["Hannah believes Roman's biggest danger right now is guilt tempting him to sign Solis's hush deal to protect her career."],
                },
                "npc_claire": {
                    "knows": ["Arthur Glick's Friday dinner memo saved Hannah from firing", "PM-27-014 sits under mandatory 72-hour ombudsman review until Friday", "Wilmington filed to depose Hannah Thursday"],
                    "falsely_believes": ["Solis's smear might successfully delay PM-27-014 past its print window unless independent regulatory action drops first"],
                    "hides": ["Fierce fury at Solis's gutter surveillance tactics paired with strict institutional rigor"],
                    "must_not_know": ["About Valeria's Thursday 10 AM Las Vegas Gaming Control hearing"],
                    "nested_tom": ["Claire believes Arthur Glick will need an explosive public regulatory filing before Friday afternoon to kill Wilmington's deposition motion cleanly."],
                },
                "npc_valeria": {
                    "knows": ["Nadia Osei just opened Coral Gables Hospitality Ventures' February suitability packet", "Sworn proof tying Aurelia's offshore AI to Strip hotel servers triggers a public Thursday 10 AM show-cause hearing in Las Vegas"],
                    "falsely_believes": ["Roman still has room to weigh whether returning to Las Vegas is worth the personal cost"],
                    "hides": ["Sharp electric anticipation seeing the entire Strip board tilt back toward daylight"],
                    "must_not_know": ["About The Media Ledger's 7:20 AM lobby-photo smear against Hannah in Manhattan"],
                    "nested_tom": ["Valeria believes Roman knows walking back into Las Vegas under his own sworn name is the only move big enough to break Rafael Solis."],
                },
            },
            "cause_and_effect": "Beat 95 Rafael Solis springs Media Ledger leak -> Because Claire freezes PM-27-014 under a 72-hour ombudsman hold and Hannah forbids Roman from signing Paragraph 7 right as Valeria texts Nadia Osei's Thursday 10 AM Las Vegas show-cause window -> END OF SEASON 2 ACT II (Chunk 08 Midpoint Reversal launching Chunk 09, Beats 97-112).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Blame Roman for Chambers Street or beg him to fix her career by folding to Solis.",
                    "original_chosen_reaction": "Stand blazingly steady on Claire's recorded ethics line, own her clean receipts without tears, and strictly forbid Roman from signing Paragraph 7 out of guilt.",
                    "new_light_reframe": "Elevates Hannah's independence at the exact lowest point of Season 2 while locking the thematic spine for Act III.",
                    "voice_fingerprint_check": "Pure steel-edged Manhattan reporter voice ('gutter surveillance still', 'seventy-two hours of Claire's ombudsman audit', 'becomes my epitaph').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Beat 21's career-jeopardy nightmare echo straight across the phone while Valeria summons him back to Las Vegas locks every ounce of doubt into cold, irreversible clarity.",
                    "whole_life_pressure": "46 hours to Thursday 10 AM Las Vegas NGC hearing; Ray's 11-day lease cure; Dennis/Maya's $15k contract loss & $1.2M suit; Camila's $24k bonus; Hannah's 72-hour ethics hold.",
                    "sensory_perceptions": {
                        "sight": "Valeria's Las Vegas text glowing stark white against bright Arizona noon pavement.",
                        "hearing": "Palm fronds rattling dry in desert wind after Manhattan clicks dead.",
                        "touch_and_kinesthetics": "Warm phone casing gripped steady in his ringless left hand.",
                        "smell": "Sun-baked concrete and dry desert dust.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 64 sitting at the Phoenix walnut bar thinking he had closed the book on Las Vegas forever."],
                    "emotions": {
                        "surface_emotion": "stark_midpoint_crucible",
                        "hidden_underlying_emotion": "fierce_irreversible_resolve_to_walk_back_onto_the_strip_in_broad_daylight_and_break_solis_cleanly",
                    },
                    "needs": ["Assemble Miriam Cho, Camila Duarte, Maya's verified TLS proof, and certified Exhibit 4-C to walk into Nadia Osei's Thursday 10 AM Las Vegas Gaming Control hearing"],
                    "intentions": "Awaiting Season 2 Act III (Chunk 09 - Beats 97-112).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Beat 21 scar tissue transforming instantly into razor-cold defiance rather than shame.",
                    "whole_life_pressure": "Compiling every January subway swipe, dinner receipt, and Glick memo for the ombudsman auditor before 6:00 PM.",
                    "sensory_perceptions": {
                        "sight": "The grainy 7:20 AM Chambers Street photo glaring off her monitor beside Claire's stern profile.",
                        "hearing": "Arthur Glick dictating an emergency protective motion against Wilmington's deposition notice.",
                        "touch_and_kinesthetics": "Crisp receipts stacked tight between her thumb and index finger.",
                        "smell": "Newsroom coffee and winter wool.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["Beat 21 refusing to fold in Vegas when Claire put her on six-month probation."],
                    "emotions": {
                        "surface_emotion": "blazing_embattled_defiance",
                        "hidden_underlying_emotion": "fierce_trust_that_roman_heard_every_word_and_will_never_sign_paragraph_7",
                    },
                    "needs": ["Clear Claire's 72-hour ombudsman audit spotless before Friday afternoon"],
                    "intentions": "Hand every logged January receipt straight to the ombudsman auditor without blinking.",
                    "internal_monologue": "A telephoto lens outside a ninety-dollar hotel, Rafael? That's the best you've got? Let's see how your lawyers like an ombudsman audit with zero dirt in it.",
                    "offscreen_activity": "Compiles Arthur Glick's logged dinner memo and every January receipt to submit straight to Pacific Monthly's independent ombudsman auditor.",
                },
            ],
        },
        "screenplay_beat": {"script": s96},
        "player_handoff": {
            "active_dilemma": "SEASON 2 MIDPOINT CLIFFHANGER: Rafael Solis's 7:20 AM Chambers Street lobby-photo smear just locked Docket PM-27-014 under a 72-hour ombudsman hold suspending Hannah's byline, Wilmington moved to depose her Thursday, Ray's roastery sits on an 11-day eviction fuse, Dennis/Maya/Camila face a $1.2M federal suit—and Valeria just texted that Nadia Osei will open a public Las Vegas Gaming Control show-cause hearing Thursday at 10:00 AM under your sworn name.",
            "prompt": "Season 2 Act III Launchpad (Chunk 09 - Beats 97-112): Four clocks colliding in forty-eight hours. Do you drive back into Las Vegas in broad daylight with Maya's Strip hotel-server TLS trace, Camila Duarte, and Miriam Cho to blow Rafael Solis's $300M suitability renewal wide open before Thursday noon—knowing Solis is already boarding his charter for the Strip?",
        },
    }
    beats.append((p96, b96))

    return beats



CHUNK_08_ARC_SUMMARY = {
    "chunk_index": 8,
    "beat_range": "81-96",
    "timespan": "2027-01-14T19:02:00Z -> 2027-01-19T19:22:00Z",
    "summary": (
        "Honoring Claire Bennett's firewall at 28 Liberty Street, Roman routed Camila Duarte's SHA-256 manifest and certified Exhibit 4-C through NY AG Chief Marcus Levin so official victim notice hit West 23rd Street ahead of Biscayne's 5:00 PM clawback. "
        "Hearing a synthetic clone of her own laugh, Hannah waived civil damages under Claire's Target-or-Reporter Razor to keep PM-27-014, defeating Delaware prior restraint while conceding seven days of expedited discovery. "
        "As Valeria flagged Coral Gables's $300M February Nevada Gaming suitability renewal, chair Rafael Solis fired Victor Delgado as a scapegoat, shuttered Velvet Live to stall Levin, shifted Ghost Roster offshore to Cayman shell Aurelia, slapped Camila, Dennis, and Maya with a $1.2M federal suit, froze Roman's Stripe, and bought Ray Mendoza's Scottsdale note for a 14-day eviction cure unless Roman signed Paragraph 7. "
        "After one Chambers Street night and Maya's TLS proof tying Aurelia back to Coral Gables's Strip hotel servers, Solis leaked a 7:20 AM lobby photo of Hannah to The Media Ledger, triggering a 72-hour ombudsman hold as Valeria texted Nadia Osei's Thursday 10 AM Las Vegas show-cause hearing."
    ),
}


def build_chunk_08_multi_hop_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Construct rich Season 2 Act II multi-hop, trigger-collision, and Season 1->2 distant-callback QA items."""
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    start_id = 1
    if qa_path.exists():
        start_id = sum(1 for _ in qa_path.open("r", encoding="utf-8") if _.strip()) + 1

    return [
        {
            "qa_id": f"rpg_qa_{start_id + 0:04d}",
            "category": "season_2_trigger_collision",
            "target_entity": "trg_s2_byline_victim_paradox",
            "evidence_beats": [80, 81, 82, 86, 90, 91, 96],
            "question": "Trace how `trg_s2_brooklyn_firewall_fracture` collides with newly planted `trg_s2_byline_victim_paradox` across Beats 81-96, including how Roman preserves the firewall at 28 Liberty Street yet Rafael Solis still triggers a 72-hour ombudsman hold in Beat 96.",
            "ground_truth": {
                "beat_81_clean_routing": "Roman refuses to text Hannah privately about line four of Ghost Roster v2.1, instead disclosing his personal tie on the NY AG proffer tape so Chief Marcus Levin sends formal victim notice to Pacific Monthly General Counsel Arthur Glick.",
                "beat_82_86_razor": "After hearing 12 seconds of her own cloned laugh in Conference Room B, Hannah waives personal civil damages under Claire Bennett's Target-or-Reporter Razor to keep PM-27-014; that waiver helps defeat Delaware prior restraint Friday morning while leaving 7 days of expedited discovery.",
                "beat_90_91_96_ambush": "Despite Arthur Glick logging their Friday dinner in writing and Hannah exiting Chambers Street cleanly at 7:20 AM before Ray Mendoza calls, Solis's opposition-research team leaks a grainy 7:20 AM lobby surveillance still to The Media Ledger, forcing Claire's publisher board to impose a mandatory 72-hour ombudsman hold and sparking a Wilmington deposition motion.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 1:04d}",
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_bradford_keene",
            "evidence_beats": [42, 49, 51, 80, 83, 85, 88],
            "question": "Compare Bradford Keene's Season 1 Scottsdale confrontation (Beat 51) with his Season 2 Wilmington counter-strategy (Beats 83, 85, and 88), explaining how he adapts after certified Exhibit 4-C exposes his 2023 escrow key.",
            "ground_truth": {
                "s1_beat_51_panic": "In Beat 51, Roman caught Keene off-guard with Tarek's notarized page-two cash-payoff trap, terrifying Keene about Arizona bar sanctions.",
                "s2_beat_83_adaptation": "In Beat 83, confronted with certified Exhibit 4-C's 3:14 AM Wilmington escrow key, Keene refuses to fold: he blames a 2023 batch-filing contractor and coldly threatens Dennis's San Jose acoustics LLC and Ray Mendoza's Scottsdale roastery.",
                "s2_beat_85_88_strike": "Exploiting Chief Levin's civil carve-out, Keene serves an overnight CFAA preservation demand on San Jose (Beat 85) and converts it Friday into a $1.2M Delaware federal lawsuit against Camila Duarte, Dennis Chen, and Maya's LLC (Beat 88).",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 2:04d}",
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_valeria",
            "evidence_beats": [17, 58, 69, 87, 94, 96],
            "question": "Trace how Valeria's Season 1 Nevada Gaming Control work (`NGC-26-4092`, Beats 17-58) escalates in Season 2 Act II (Beats 87, 94, and 96) to create Rafael Solis's $300 million vulnerability and force Roman back toward Las Vegas.",
            "ground_truth": {
                "beat_87_suitability": "Strictly via public NRS Chapter 463 licensing calendars, Valeria reveals Coral Gables Hospitality Ventures holds mezzanine debt and equity in three Strip boutique towers facing February 2027 suitability renewal before Nadia Osei, putting $300M in Strip refinancing at risk.",
                "beat_94_server_link": "Maya and Dennis capture a verified TLS certificate trace proving Solis's Cayman shell Aurelia Voice Systems still routes live Ghost Roster auth handshakes through Coral Gables's licensed Las Vegas Strip hotel Wi-Fi gateway.",
                "beat_96_summons": "Valeria texts that Nadia Osei will convene a public Las Vegas show-cause hearing Thursday at 10:00 AM under Roman's sworn name if he delivers the Strip hotel-server proof in person.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 3:04d}",
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_dennis",
            "evidence_beats": [1, 35, 61, 84, 85, 94],
            "question": "Trace how Dennis and Maya's Season 1 growth (Beats 1, 35, and 61) holds under real financial loss during Season 2 Act II (Beats 85 and 94).",
            "ground_truth": {
                "beat_85_friction": "After Brickell traces Dennis's static office IP to Maya's three-person acoustics LLC, Maya rightfully blasts Roman over Keene's Jan 22 preservation demand, while Dennis stands beside her as an unshakeable equal honoring Roman's Beat 35 vow of zero secrecy.",
                "beat_94_breakthrough": "Even after a Palo Alto hardware client pauses a $15,000 contract over Keene's PACER filing, Maya stays up until 3 a.m. tracing Camila's server checklist to catch Cayman Aurelia pinging Coral Gables's Strip hotel Wi-Fi servers, and Dennis flatly forbids Roman from signing Paragraph 7 in his name.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 4:04d}",
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_ray_mendoza",
            "evidence_beats": [45, 60, 91, 92, 93],
            "question": "How does Ray Mendoza's Season 1 Beat 60 stand against Greg Halvorsen's $45,000 check echo in Beats 91-93 when Rafael Solis acquires his Scottsdale strip-mall commercial note?",
            "ground_truth": {
                "beat_91_92_chokehold": "Solis's shell Sonoran Palm Commercial Partners buys Ray's strip-mall commercial note and tapes a 14-day cure-or-vacate notice on the roastery while Stripe freezes Roman's tuition for 90 days; Solis offers a clean 5-year lease in exchange for Roman signing Paragraph 7.",
                "beat_93_refusal_and_clue": "Recalling Roman's Beat 60 Halvorsen refusal, Ray admits fourteen days scares him at sixty-two yet refuses to let Miami buy his backbone with his own rent, Marcus confirms the twelve chairs paid January room rent in cash, and Evan Prieto links Sonoran Palm's Arizona filing directly to Solis's Camelback resort.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 5:04d}",
            "category": "season_2_trigger_chain",
            "target_entity": "trg_s2_hospitality_chokehold",
            "evidence_beats": [88, 91, 92, 94, 95, 96],
            "question": "Explain the full mechanics, scope exceptions, and hard invariants of `trg_s2_hospitality_chokehold` (The Coral Gables Chokehold) and trace how all four converging clocks lock the Beat 96 Midpoint Cliffhanger.",
            "ground_truth": {
                "mechanics": "Pairs a $1.2M Delaware federal suit on Camila, Dennis, and Maya, a frozen $24k Boston bonus, a 90-day Stripe reserve freeze, and a 14-day Scottsdale lease-cure eviction on Ray Mendoza against Roman's $4,100 balance and $35,000 multi-state retainer wall to coerce signature of Paragraph 7 by Friday 5 PM.",
                "scope_exception": "Cannot legally extinguish NY AG or Nevada Gaming Control NRS 463 jurisdiction once sworn proof ties Aurelia's offshore AI to Coral Gables's licensed Strip hotel servers.",
                "beat_96_convergence": "Ray's eviction fuse, Dennis/Maya's $1.2M suit & $15k contract loss, Camila's $24k bonus, and Hannah's 72-hour ombudsman hold all collide within 48 hours of Nadia Osei's Thursday 10 AM Las Vegas show-cause hearing.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 6:04d}",
            "category": "season_2_antagonist_strategy",
            "target_entity": "npc_rafael_solis",
            "evidence_beats": [80, 88, 92, 95, 96],
            "question": "Analyze Rafael Solis's multi-layered institutional counter-strike across Beats 88-96 and explain how his Camelback courtyard thesis contrasts with Roman's Scottsdale craft.",
            "ground_truth": {
                "corporate_pivot": "Solis fires Victor Delgado as a rogue VP and voluntarily shutters Velvet Live with Chase refunds to legally strip Marcus Levin's NY AG emergency TRO, shifts Ghost Roster offshore to Cayman shell Aurelia Voice Systems, squeezes every ally financially, and leaks a 7:20 AM Chambers Street photo of Hannah to The Media Ledger.",
                "thematic_contrast": "In Beat 95, Solis dismisses Roman's twelve folding chairs as artisanal nostalgia, arguing lonely men prefer frictionless 2 a.m. algorithmic warmth with zero rejection scaled across five hotel groups—pitting scalable synthetic validation directly against quiet craft, real risk, and mutual adult agency.",
            },
        },
        {
            "qa_id": f"rpg_qa_{start_id + 7:04d}",
            "category": "season_2_character_depth",
            "target_entity": "npc_camila_duarte",
            "evidence_beats": [81, 84, 88, 92, 94],
            "question": "Trace Camila Duarte's backstory reveal and unsentimental realism across Beats 81-94.",
            "ground_truth": {
                "origin_story": "Camila originally built her low-latency voice stack in Boston for stroke-recovery patients before bankruptcy let Coral Gables buy her patents and hire her team while clearing her mother's medical debt (Beat 84).",
                "act_2_pressure": "After Levin excludes civil claims from her proffer immunity (Beat 81), Biscayne freezes her $24k Q4 bonus (Beat 84) and names her in a $1.2M Delaware federal suit (Beat 88); she refuses empty pep talks over Roman's $4,100 checking balance (Beat 92) yet supplies the exact Aurelia server checklist enabling Maya's Strip gateway breakthrough (Beat 94).",
            },
        },
    ]


SEASON_2_ACT_2_HANDOFF_PREAMBLE = """# Season 2 Act II Settled Ledger & Act III Launchpad - Chunk 09 Handoff

> **Season 2 Act II Complete (`Beats 81-96`, `2027-01-14T19:02:00Z` -> `2027-01-19T19:22:00Z`)**
> *Ghost Roster & Prior Restraint* (Act II) concluded on Beat 96 (*"The Seventy-Two-Hour Hold"*) at `12:22 PM MST / 2:22 PM EST` on the sunlit concrete walkway outside Camelback Resort in Scottsdale, twenty-two minutes after Roman's face-to-face showdown with Coral Gables Hospitality Ventures chair **Rafael Solis (54)**—with four simultaneous clocks compressing into a 48-hour window ahead of **Nadia Osei's Thursday 10:00 AM Las Vegas Gaming Control public show-cause hearing**.

## Season 2 Act II Verified Continuity State (Beats 81-96)
1. **28 Liberty Street, Delaware Chancery & The Solis Corporate Pivot:** Roman protected Claire Bennett's firewall cleanly in Beat 81 by walking straight into NY AG Chief **Marcus Levin's (46)** proffer room so official state victim notice—not a private call—reached *Pacific Monthly* counsel Arthur Glick ahead of Biscayne's 5:00 PM clawback. Camila Duarte locked narrow state proffer immunity (explicitly excluding private civil claims) and delivered the verified SHA-256 manifest. After hearing 12 seconds of her own cloned laugh in Conference Room B (Beat 82), Hannah waived personal civil damages under Claire's **Target-or-Reporter Razor (`trg_s2_byline_victim_paradox`)** to retain `PM-27-014`, helping Arthur Glick defeat Delaware emergency prior restraint Friday morning while conceding 7 days of expedited source-coordination discovery (Beat 86). Hours later (Beat 88), **Rafael Solis** executed a ruthless corporate pivot: firing **Victor Delgado** publicly as a scapegoat VP, shuttering *Velvet Live*'s U.S. storefront with Chase refunds to legally kneecap Marcus Levin's emergency TRO, shifting *Ghost Roster Beta v2.1* weights offshore to Cayman shell **Aurelia Voice Systems**, and letting Bradford Keene file a **$1.2 million Delaware federal CFAA/trade-secret suit** naming **Camila Duarte, Dennis Chen, and Maya's San Jose acoustics LLC**.
2. **Real Losses, Financial Pressure & Grassroots Resolve:** Zero free money or painless saves: Roman paid `$310` to rebook his Phoenix flight, sitting at **`$4,100` cash** with Stripe locking his tuition receipts under a **90-day reserve freeze** against a **`$35,000` multi-state defense retainer wall** (Beat 92). Camila lost her frozen `$24,000` Q4 bonus needed for her mother's Feb 1 Quincy rehab bill; Maya's San Jose LLC lost a paused `$15,000` Palo Alto hardware contract (Beat 94); and Solis's Scottsdale shell (**Sonoran Palm Commercial Partners**) bought Ray Mendoza's strip-mall commercial note and served a **14-day cure-or-vacate eviction notice** (Beat 91, planting **`trg_s2_hospitality_chokehold`**). Solis offered a Friday 5:00 PM **Global Mutual Release** (5-year lease for Ray, dismissal of the `$1.2M` suit, release of Camila's `$24k`) in exchange for **Paragraph 7** whitewashing Exhibit 4-C and killing `PM-27-014`. Ray Mendoza refused to sell his backbone (echoing Beat 60's Halvorsen stand), Roman's twelve chairs covered January studio rent in cash, Evan Prieto rejected Biscayne's click-wrap refund after an honest taco night with Diane and tied Sonoran Palm to Solis's Camelback suite (Beat 93), and Maya + Dennis traced Camila's checklist to capture a **verified TLS certificate trace proving Cayman Aurelia still pings Coral Gables's licensed Las Vegas Strip hotel Wi-Fi servers every two minutes** (Beat 94).
3. **Intimacy, Surveillance Smear & The Midpoint Reversal (Beats 89-96):** After breaking four days of firewall chill over a Glick-logged Tribeca dinner (Beat 89) and claiming one deeply grounded, phone-free night in Roman's `$90` Chambers Street room (Beat 90 -> Beat 91 dawn reckoning), Hannah exited cleanly at 7:20 AM before Ray Mendoza called—unknowingly photographed by Solis's private investigators. When Roman laid Maya's Strip server trace beside Exhibit 4-C on Rafael Solis's Camelback travertine table Tuesday noon (Beat 95), Solis concealed his Nevada alarm and detonated *The Media Ledger* surveillance smear in New York. In Beat 96, Claire Bennett placed `PM-27-014` under a **mandatory 72-hour ombudsman hold** suspending Hannah's byline while Wilmington moved to depose her Thursday—yet Hannah fiercely forbade Roman from signing Paragraph 7 out of guilt, one second before **Valeria** texted that **Nadia Osei** will convene a public **Thursday 10:00 AM Las Vegas Gaming Control show-cause hearing** threatening Solis's **`$300M` February Strip refinancing** if Roman walks back onto the Strip under his own sworn name.
4. **Active Conditional Triggers (`6` Live Triggers):**
   - `trg_s2_ai_voice_clone_funnel` (`active` / firing — Cayman Aurelia Strip server handshake exposed)
   - `trg_s2_bicoastal_firewall_pact` (`active` / firing)
   - `trg_s2_brooklyn_firewall_fracture` (`active` / firing — 72-hour ombudsman hold & Thursday Wilmington deposition threat)
   - `trg_s2_synthetic_consent_trap` (`active` / firing — Friday 5 PM Paragraph 7 global release ultimatum)
   - `trg_s2_byline_victim_paradox` (`active` / firing — Target-or-Reporter Razor colliding with 72-hour hold)
   - `trg_s2_hospitality_chokehold` (`active` / firing — 336-hour Scottsdale eviction / $1.2M Delaware suit / $24k bonus freeze vs. Thursday 10 AM Las Vegas NRS 463 exception)

---

"""


def main() -> None:
    # Load reproducibly from Chunk 7 Season 2 Act I checkpoint (beat_count == 80).
    # Auto-rebuild via build_chunk_07.py if beat_count != 80 for 100% determinism.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 80:
            import build_chunk_07

            build_chunk_07.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_07

        build_chunk_07.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 80, f"Expected Chunk 7 checkpoint beat_count == 80, got {engine.beat_count}"

    beats = build_chunk_08_beats()
    assert len(beats) == 16, f"Expected 16 beats in Chunk 8 (Beats 81-96), got {len(beats)}"

    chunk8_visible_words = 0
    chunk8_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=81):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics["clean_words"]
        clean_script, _, _ = extract_inline_state_changes(beat_json["screenplay_beat"]["script"])
        strict_dial = true_dialogue_ratio(clean_script)
        print(
            f"Beat {offset:02d} ({beat_json['turn_metadata']['scene_title']}): "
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
        chunk8_visible_words += rec["visible_words"]
        chunk8_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "true_dialogue_ratio": strict_dial,
            **v.metrics,
        })

    assert engine.beat_count == 96, f"Expected 96 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 96, f"Expected 96 beat_log entries, got {len(engine.beat_log)}"

    # Append ~140-word Season 2 Act II chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_08_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)

    # Regenerate FULL_SCREENPLAY.fountain (all 96 beats, zero em-dashes)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    fountain_txt = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_txt:
        fountain_txt = fountain_txt.replace("\u2014", ", ")
        fountain_path.write_text(fountain_txt, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("\u2014") == 0, (
        "FULL_SCREENPLAY.fountain still contains em-dashes"
    )

    # Regenerate benchmark_qa.jsonl (auto + Season 1 + Chunk 07 + Chunk 08 multi-hop/trigger/callback QA)
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    import build_chunk_06
    import build_chunk_07

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    s1_qa = build_chunk_06.build_season_1_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s1_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s2_c7_qa = build_chunk_07.build_chunk_07_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s2_c7_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    s2_c8_qa = build_chunk_08_multi_hop_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in s2_c8_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa = qa_info["total_qa_items"] + len(s1_qa) + len(s2_c7_qa) + len(s2_c8_qa)

    # Generate chunk_09_handoff.md (Season 2 Act III Launchpad: Beats 97-112)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=9,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_09_handoff.md",
    )
    handoff_body = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_2_ACT_2_HANDOFF_PREAMBLE + handoff_body, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    expired_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status == "expired"
    ]

    summary = {
        "status": "CHUNK_08_SEASON_2_ACT_2_VERIFIED_0_ERRORS_0_WARNINGS",
        "beat_count": engine.beat_count,
        "clock_iso": engine.clock_iso,
        "chunk8_beats_added": 16,
        "chunk8_visible_words": chunk8_visible_words,
        "chunk8_words_with_notes": chunk8_words_with_notes,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": int(total_visible_words * 1.33),
        "cumulative_words_with_notes": total_words_with_notes,
        "arc_summaries_count": len(engine.arc_summaries),
        "active_season_2_triggers": active_triggers,
        "expired_season_1_triggers_count": len(expired_triggers),
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "screenplay_export": sp_info,
        "screenplay_em_dashes": fountain_path.read_text(encoding="utf-8").count("\u2014"),
        "benchmark_qa_total": total_qa,
        "benchmark_qa_auto": qa_info["total_qa_items"],
        "benchmark_qa_season1_multihop": len(s1_qa),
        "benchmark_qa_chunk7_multihop": len(s2_c7_qa),
        "benchmark_qa_chunk8_multihop": len(s2_c8_qa),
        "handoff_pack": str(handoff_path),
    }
    print("\n=== CHUNK 08 (SEASON 2 ACT II) SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
