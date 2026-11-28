#!/usr/bin/env python3
"""Build & Validate Chunk 3 (Beats 17-28) of 'The Velvet Routine' (03_vegas_seduction_subculture).

Runs in Subscription-Mode RPG Pipeline:
- Resumes reproducibly from the verified Chunk 2 checkpoint (beat_count == 16)
- Validates every beat (Beats 17-28) via validate_beat() asserting 0 errors, 0 warnings, and 350-500 clean words
- Applies 12 sequential beats across Monday dawn -> Monday noon Strip showdown -> Monday evening fallout
- Plants 2 new complex conditional social/status triggers (trg_surveillance_chain_gambit, trg_disclosure_firewall_pact)
- Appends a crisp ~120-word factual chronicle entry to engine.arc_summaries
- Saves updated world_state.json & beats.jsonl (28 cumulative beats)
- Exports FULL_SCREENPLAY.fountain (all 28 beats), benchmark_qa.jsonl, and chunk_04_handoff.md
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


def build_chunk_03_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return the 12 sequential (player_input, beat_json) turns for Chunk 3 (Beats 17-28)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 17: Progressive Complication — Fourteen Gigabytes in the Dark
    # =========================================================================
    p17 = (
        "I leave the silver ring untouched on the coaster, walk to the bedroom dresser, open my laptop to the raw March 2024 Rio accounting folder, "
        "and turn the screen toward Hannah beside Claire's glowing email without softening a single figure: "
        "\"Start with what's ugly, Hannah. On those fourteen gigabytes you'll find three Rio booth videos, four wire receipts under my name for hired club promoters, and two cash vouchers Tarek co-signed for his twenty percent cut. "
        "Now zoom into the top-right corner of your elevator still. That camera code is Annex Elevator Four. Valeria didn't burn her own compliance license at eight-fifteen. Dante bought a clerk on her floor, and Valeria locks her office at twelve-thirty. Come downstairs with me right now before that shift walks out.\""
    )
    s17 = "\n".join([
        "INT. PENTHOUSE BEDROOM - NIGHT",
        "",
        "Amber Strip neon cuts across rumpled sheets. Roman turns his open laptop onto the white linen beside Hannah's phone, leaving the hammered silver ring untouched on the coaster across the room.",
        "",
        "ROMAN",
        f"Start with what's ugly, Hannah. On those fourteen gigabytes you'll find three Rio booth videos, four wire receipts under my name for hired club promoters, and two cash vouchers Tarek co-signed for his twenty percent cut. Now zoom into the top-right corner of your elevator still. That camera code is Annex Elevator Four. Valeria didn't burn her own compliance license at eight-fifteen. Dante bought a clerk on her floor, and Valeria locks her office at twelve-thirty. Come downstairs with me right now before that shift walks out. {sc('W', 'object', 'obj_rio_ledger_archive', 50, {'spatial_location': 'penthouse_bedroom_linen', 'functional_or_digital_state': 'unredacted_2024_rio_vouchers_exposed_to_hannah'}, 'Roman opens the raw March 2024 Rio accounting folder beside Claire email')}",
        "",
        "Hannah pinches her phone screen open, zooming tight onto the pale grey timestamp watermark in the corner of the security still.",
        "",
        "HANNAH",
        f"ANX-ELV-zero-four. Twenty-zero-fifteen. You're sure that feed routes through Valeria's side of the Annex console and not the main lobby desk? {sc('M', 'person_or_agent', 'npc_hannah', 25, {'knowledge_gained': 'elevator_still_carries_anx_elv_04_watermark_and_tarek_signed_rio_vouchers', 'emotional': 'razor_alert_betrayal_shock -> cold_forensic_scrutiny'}, 'Hannah verifies the camera watermark and inspects Roman raw Rio folder')}",
        "",
        "She drags two fingers across Roman's laptop trackpad, scrolling fast down the scanned March 2024 PDFs without glancing up at his face.",
        "",
        "HANNAH",
        f"Look at March fourteenth, Roman. Two thousand four hundred dollars cash paid to a Rio hospitality runner, countersigned by Tarek Haddad right underneath your signature. Why didn't you wave that voucher in front of Suite fourteen-oh-eight this morning? {sc('N', 'rule_or_effect', 'trg_hannah_tell_tracker', 25, {'activation_status': 'active -> firing', 'intensity_level': 'forensic_audit_of_rio_vouchers_live'}, 'Hannah tests whether Roman held back Rio vouchers as a hidden trump card', trigger_id='trg_hannah_tell_tracker', targets=['npc_hannah'])}",
        "",
        "She snaps the laptop halfway down, fixing him with cool, unsentimental focus.",
        "",
        "HANNAH",
        "Don't answer like a defense lawyer. Because if you saved Tarek's signature for a neat courtroom comeback while letting me step into your elevator blind at eight-fifteen, we're done talking before we even reach the lobby.",
        "",
        "She pulls her wool coat off the chair back, shoving her notebook, phone, and digital recorder into the pockets without waiting for his nod.",
        "",
        "HANNAH",
        f"And get one thing straight before we knock on Valeria's office door. You don't rescue my byline by cutting a side deal with your old Vegas partner while I wait in the hallway. If Claire pulls my piece at seven a.m., metro desk takes Dennis's interview raw, and Dennis is asleep in San Jose thinking his name is safe. {sc('N', 'rule_or_effect', 'trg_consent_alias_protocol', 50, {'activation_status': 'active -> firing', 'intensity_level': 'dennis_source_shield_threatened_by_7am_byline_pull'}, 'Claire 7 AM byline ultimatum puts Dennis first-name-only shield at acute risk', trigger_id='trg_consent_alias_protocol', targets=['npc_hannah', 'npc_dennis', 'npc_valeria'])}",
        "",
        "Hannah steps into her boots by the bedroom door and checks her watch: 12:04 AM.",
        "",
        "HANNAH",
        f"Twenty-six minutes before Valeria closes her cash books. Put on your shoes, Halek. I'm coming into her back office with you, and my recorder stays in my palm the whole ride down. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'social_relational': 'demands_full_co_presence_for_valeria_confrontation'}, 'Hannah refuses to let Roman negotiate with Valeria alone')}",
    ])
    b17 = {
        "turn_metadata": {
            "beat_id": 17,
            "scene_title": "Fourteen Gigabytes in the Dark",
            "location_id": "loc_penthouse_bedroom",
            "in_world_timestamp": "2026-10-26T00:02:00Z",
            "in_world_day_label": "Monday, Oct 26, 2026 | 12:02 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "7 minutes",
            "calendar_check": "Advances +7m monotonically across midnight from Sunday 2026-10-25T23:55:00Z to Monday 2026-10-26T00:02:00Z; continuous inside penthouse bedroom.",
            "why_cut_here": "Cuts as Hannah pulls on her boots with twenty-six minutes before Valeria locks her VIP office, demanding full co-presence and questioning why Roman sat on Tarek's Rio voucher signature.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Hannah to see the raw Rio ledger and confront Valeria before the night shift ends; Hannah wants unvarnished proof Roman did not manipulate her into an elevator trap.",
                    "what_if_they_fail": "The Annex clerk finishes his shift before they trace the leak, leaving Hannah defenseless at 7:00 AM and exposing Dennis's raw tape to the Manhattan metro desk.",
                    "why_now": "Valeria locks her VIP office at 12:30 AM, twenty-six minutes from now.",
                },
                "value_charge_flip": "suspicion of Valeria: unverified panic -> sharp forensic lead paired with renewed scrutiny of Roman",
                "active_opposition_and_clock": "26 minutes until Valeria locks her office; 6h 58m until Claire Bennett's 7:00 AM ultimatum; 7h 58m until Tarek's 8:00 AM interview.",
                "someone_behaves_badly": "Hannah refuses to grant Roman easy credit for opening the folder, snapping his laptop halfway shut to interrogate why he held back Tarek's voucher signature.",
            },
            "core_problem": "IS: Intimacy just collided head-on with surveillance blackmail and career ruin. SHOULD: Hannah insists truth must stand on verifiable evidence rather than late-night reassurances.",
            "pressure_and_dilemma": "Walk into Valeria's back office together risking a violent blowup over the casino's name, OR let the night-shift clerk vanish before dawn and lose the only chain of custody linking Dante to the leak.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek's March 2024 voucher signature exposes the hypocrisy beneath his tough-honesty whistleblower pitch to Claire.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "firing",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Fires sharply as Hannah audits whether Roman withheld Tarek's signature as a theatrical ace up his sleeve.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Ring remains untouched on the coaster; both adults operate without the toggle prop under live crisis.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Claire's 7:00 AM threat to reassign the piece directly endangers Dennis's first-name-only shield.",
                },
                {
                    "trigger_id": "trg_ledger_inversion_gambit",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_gavin", "npc_dennis"],
                    "interaction_or_collision": "Tarek's scorched-earth Dropbox dump now meets Roman's own raw 2024 accounting records.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Elevator still carries watermark ANX-ELV-04 at 20:15", "Roman's raw Rio folder contains both Roman's wire approvals and Tarek's March 14, 2024 countersigned $2,400 promoter voucher", "Valeria closes her VIP office around 12:30 AM"],
                    "falsely_believes": ["Roman might have intentionally held back Tarek's voucher signature earlier to stage a clean twist"],
                    "hides": ["Fierce relief that Roman did not lie about the contents of the Rio folder, tangled with dread over Claire's 7 AM call"],
                    "must_not_know": ["The name of the night clerk (Devon Reyes) or the exact $500 Zelle amount"],
                    "nested_tom": ["Hannah believes Valeria thinks the weekend is cleanly buried and will panic when confronted with the ANX-ELV-04 stamp."],
                },
                "npc_valeria": {
                    "knows": ["Nothing yet about Claire Bennett's email or the leaked elevator still"],
                    "falsely_believes": ["Her security floor ran cleanly through Sunday night"],
                    "hides": ["Fatigue and anxiety over Tuesday's executive host compliance review"],
                    "must_not_know": ["Roman and Hannah are riding down right now with an ANX-ELV-04 screenshot"],
                    "nested_tom": ["Valeria believes Roman and Hannah are done involving her property."],
                },
                "npc_tarek": {
                    "knows": ["Claire Bennett downloaded the Rio Dropbox link"],
                    "falsely_believes": ["Roman has no surviving copies of the March 14 cash vouchers Tarek co-signed"],
                    "hides": ["His own 20% promoter-booth signatures from March 2024 and Dante's $500 Zelle bribe"],
                    "must_not_know": ["Roman just opened the raw 2024 voucher folder in front of Hannah"],
                    "nested_tom": ["Tarek believes Claire thinks he was a clean bystander blowing the whistle on Roman alone."],
                },
                "npc_dennis": {
                    "knows": ["He is home in San Jose preparing for his Monday sprint review"],
                    "falsely_believes": ["His first-name-only interview is safely locked in Hannah's draft"],
                    "hides": ["Quiet optimism after an honest weekend"],
                    "must_not_know": ["His source shield is at risk if Claire pulls Hannah's byline at 7:00 AM"],
                    "nested_tom": ["Dennis believes Hannah has full control of her story."],
                },
            },
            "cause_and_effect": "Beat 16 midnight email shock -> Because Roman exposes the raw Rio vouchers and identifies the ANX-ELV-04 watermark, Hannah sees a concrete forensic lead -> She refuses to let Roman meet Valeria solo and forces a joint 12:20 AM confrontation before the night shift ends.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Melt with gratitude that Roman opened his laptop and hug him before making a plan.",
                    "original_chosen_reaction": "Audit the camera code coldly, catch Tarek's voucher signature immediately, interrogate Roman on why he held it back, and insist on entering Valeria's office with her recorder live.",
                    "new_light_reframe": "Keeps Hannah's formidable journalist edge intact even minutes after sharing a bed with Roman.",
                    "voice_fingerprint_check": "Forensic investigative cadence ('ANX-ELV-zero-four', 'countersigned', 'metro desk takes Dennis raw').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Old instinct to shield a woman from a messy casino fight yields to letting Hannah stand beside him on equal terms.",
                    "whole_life_pressure": "Running on minimal sleep since Friday night while facing a six-hour countdown to dawn.",
                    "sensory_perceptions": {
                        "sight": "Pale blue laptop glow over white cotton sheets; Hannah zipping her boots beside the doorway.",
                        "hearing": "Sharp snap of the laptop lid lowering; faint elevator chime down the thirty-floor shaft.",
                        "touch_and_kinesthetics": "Cool bedroom floorboards underfoot; linen shirt still warm from earlier.",
                        "smell": "Cold water, faint cedar soap, warm cotton.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Signing those March 2024 Rio vouchers at 4 AM while telling himself everybody in Vegas took a cut."],
                    "emotions": {
                        "surface_emotion": "composed_unsentimental_focus",
                        "hidden_underlying_emotion": "sharp_protectiveness_over_dennis_and_hannah_byline",
                    },
                    "needs": ["Catch Valeria before 12:30 AM and trace the ANX-ELV-04 console export"],
                    "intentions": "Awaiting player move for the VIP back-office confrontation.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hannah_tell_tracker drives her to check every single document for hidden framing even as her body remembers the warmth of two hours ago.",
                    "whole_life_pressure": "Phone battery at twenty-nine percent; charger tangled in her tote.",
                    "sensory_perceptions": {
                        "sight": "Grey watermark digits on her phone screen; Tarek's blocky signature underneath Roman's on the March 14 scan.",
                        "hearing": "Quiet hum of the penthouse air vent.",
                        "touch_and_kinesthetics": "Roman's charcoal shirt still tucked beneath her wool trench coat; cold metal recorder in her palm.",
                        "smell": "His cedar soap on the collar against her skin.",
                        "taste": "Mint toothpaste fading.",
                    },
                    "triggered_memories": ["Pulling courthouse dockets at 1 AM during her first investigative feature in Oakland when an anonymous source tried to burn her lead."],
                    "emotions": {
                        "surface_emotion": "clipped_forensic_command",
                        "hidden_underlying_emotion": "fierce_anger_that_someone_turned_her_private_evening_into_weaponized_surveillance",
                    },
                    "needs": ["Verify who pulled ANX-ELV-04 tonight", "Protect Dennis's anonymity from a Manhattan metro takeover"],
                    "intentions": "Ride down to Valeria's VIP office beside Roman and confront Valeria directly with the watermark.",
                    "internal_monologue": "ANX-ELV-04 isn't a hallway phone snap, it's a console export. And Tarek signed a twenty-four-hundred-dollar Rio voucher himself. If Valeria thinks she can bury a bribed clerk behind a host smile, she picked the wrong midnight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Ready to clock out and sleep; totally blindsided by the breach on her own floor.",
                    "whole_life_pressure": "Early morning dry-cleaning pickup for Tuesday's executive compliance meeting.",
                    "sensory_perceptions": {
                        "sight": "Excel tab totals glowing on her walnut desk monitor.",
                        "hearing": "Distant chimes from the quiet overnight slots.",
                        "touch_and_kinesthetics": "Cool tile under bare soles beside her kicked-off heels.",
                        "smell": "Floor wax and stale lemon peel.",
                        "taste": "Sparkling water.",
                    },
                    "triggered_memories": ["Approving Devon Reyes for overtime on the Annex console without checking his gambling tabs."],
                    "emotions": {
                        "surface_emotion": "weary_relief",
                        "hidden_underlying_emotion": "background_worry_about_tuesday_compliance",
                    },
                    "needs": ["Close the VIP cash drawer and lock the office at 12:30 AM"],
                    "intentions": "Print her Sunday summary sheet and head to the employee garage.",
                    "internal_monologue": "Five more minutes of reconciliation and I'm off this carpet until noon.",
                    "offscreen_activity": "Prints her Sunday host closing sheet inside the VIP back office and reaches for her purse.",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline keeping him awake in his motel room waiting for morning.",
                    "whole_life_pressure": "Motel checkout is 11:00 AM Monday; credit card nearly maxed from binder printing.",
                    "sensory_perceptions": {
                        "sight": "Red glowing clock digits reading 12:02 AM.",
                        "hearing": "Highway traffic humming through cheap motel curtains.",
                        "touch_and_kinesthetics": "Warm plastic of his burner phone in his hand.",
                        "smell": "Bleached sheets.",
                        "taste": "Stale energy drink.",
                    },
                    "triggered_memories": ["Watching Dante count cash at the Rio VIP table while telling Tarek nobody ever keeps paper receipts in Vegas."],
                    "emotions": {
                        "surface_emotion": "wired_triumph",
                        "hidden_underlying_emotion": "uneasy_fear_about_what_claire_might_ask_at_8am",
                    },
                    "needs": ["Nail the 8:00 AM Pacific Monthly call and bury Roman's brand"],
                    "intentions": "Rehearse his whistleblower talking points before catching five hours of sleep.",
                    "internal_monologue": "Claire downloaded the whole folder. By nine tomorrow morning Roman Halek is radioactive from New York to San Jose.",
                    "offscreen_activity": "Jots bullet points on motel stationery framing himself as the disillusioned junior coach who finally walked away from Roman's Rio tactics.",
                },
            ],
        },
        "screenplay_beat": {"script": s17},
        "player_handoff": {
            "active_dilemma": "Hannah verified both the ANX-ELV-04 camera watermark and Tarek's countersigned Rio voucher, and is riding down to Valeria's VIP office with her recorder ready twenty-six minutes before closing.",
            "prompt": "How do you confront Valeria inside her VIP back office at 12:22 AM without blowing up the casino-anonymity truce or letting her bury the Annex security log?",
        },
    }
    beats.append((p17, b17))

    # =========================================================================
    # BEAT 18: Pinch Point — The Annex Console Stamp (VIP Back Office)
    # =========================================================================
    p18 = (
        "At 12:22 AM inside Valeria's VIP back office, I don't accuse Valeria of leaking anything. "
        "I lay Hannah's phone flat over her Sunday closing sheet so the ANX-ELV-04 watermark stares straight up at her, and put a clean chain-of-custody choice on the walnut desk: "
        "\"Nobody here thinks you leaked that frame, Valeria. You're too smart to burn your own compliance review on Tuesday. "
        "Which means Dante Morales bought a night clerk on your Annex console at eight-fifteen and sent that still straight to Pacific Monthly's senior editor in New York. "
        "Pull the badge export log right now and give Hannah proof it was a bribed rogue clerk, and your casino stays off page one. Bury it, and New York prints ANX-ELV-zero-four by noon.\""
    )
    s18 = "\n".join([
        "INT. CASINO VIP BACK OFFICE - NIGHT",
        "",
        "Low amber lamps hum over dark walnut. VALERIA slips back into her black heels behind the desk, stopping cold as Roman enters with HANNAH one pace behind him, charcoal shirt collar visible beneath her wool trench.",
        "",
        "VALERIA",
        "You have ten seconds to explain why a Pacific Monthly reporter is standing on my carpet at twelve-twenty-two wearing your shirt, Roman.",
        "",
        "Roman places Hannah's glowing phone flat across Valeria's printed Sunday closing sheet.",
        "",
        "ROMAN",
        f"Nobody here thinks you leaked that frame, Valeria. You're too smart to burn your own compliance review on Tuesday. Which means Dante Morales bought a night clerk on your Annex console at eight-fifteen and sent that still straight to Pacific Monthly's senior editor in New York. Pull the badge export log right now and give Hannah proof it was a bribed rogue clerk, and your casino stays off page one. Bury it, and New York prints ANX-ELV-zero-four by noon. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'vip_back_office'}, 'Roman confronts Valeria with the ANX-ELV-04 camera watermark')}",
        "",
        "Valeria bends two inches over the glowing screen. Every trace of host polish drains from her posture.",
        "",
        "VALERIA",
        f"That's not a lobby phone shot. That's Annex Elevator Four, south console, exported straight out of our Milestone archive. {sc('M', 'person_or_agent', 'npc_valeria', 50, {'emotional': 'clipped_resentful_realism -> iced_institutional_alarm', 'knowledge_gained': 'annex_clerk_exported_815pm_elevator_still_to_ny_editor'}, 'Valeria recognizes the Milestone console watermark on the leaked still')}",
        "",
        "She pivots sharply toward Hannah, voice slicing clean across the desk.",
        "",
        "VALERIA",
        "Let me guess, Ms. Cole. Five minutes ago you assumed I sold your elevator tape to sabotage your draft. Charming. You spend one night upstairs with Roman and suddenly you think every woman in Vegas runs his playbook.",
        "",
        "Hannah keeps her recorder resting motionless against her notebook, meeting Valeria's glare without blinking.",
        "",
        "HANNAH",
        f"I didn't assume anything, Valeria. I came down here to check the primary log before my editor pulls my byline at seven a.m. You want your property unnamed under our diner terms? Show me which badge pulled ANX-ELV-zero-four between eight-fifteen and eleven-eighteen. {sc('N', 'rule_or_effect', 'trg_surveillance_chain_gambit', 75, {'name': 'The Chain-of-Custody Glass Mirror', 'targets': ['npc_valeria', 'npc_hannah', 'npc_tarek'], 'condition': 'Valeria security audit log proving a bribed Annex clerk sold the 8:15 PM still gives Hannah primary evidence of an illegal smear by Dante and Tarek without naming the casino; however, releasing the signed log exposes Valeria floor breach to Tuesday gaming compliance, while burying it triggers immediate casino naming in Pacific Monthly at noon.', 'exceptions': ['Pauses if Dante Morales confesses or flips first under legal threat', 'Voids immediately if Roman uses the audit log to bargain for his own VIP Strip privileges'], 'hard_invariants': ['Valeria will never sacrifice her gaming host license for Roman conscience', 'Claire Bennett accepts only verifiable primary timestamps, never verbal host assurances'], 'intensity_driver': 'annex_console_export_audit_opened_live', 'cooldown_or_timer_hours': 12.0, 'activation_status': 'active'}, 'Roman and Hannah lock Valeria into a chain-of-custody mirror linking her Annex audit log to casino anonymity', trigger_id='trg_surveillance_chain_gambit', targets=['npc_valeria', 'npc_hannah', 'npc_tarek'])}",
        "",
        "Valeria spins her monitor around and hammers six keystrokes into the casino security portal. A single green line highlights across the export table.",
        "",
        "VALERIA",
        f"Badge four-four-one-eight. Devon Reyes. Twenty-one-oh-four hours, single JPEG export from ANX-ELV-zero-four to an unlogged USB stick. Kid's been covering Annex nights for four months, and he's still sitting in that booth until one a.m. {sc('W', 'object', 'obj_console_audit_log', 50, {'spatial_location': 'vip_back_office_terminal', 'functional_or_digital_state': 'identifies_badge_4418_devon_reyes_2104_export'}, 'Security export table identifies night clerk Devon Reyes as the leaker')}",
        "",
        "Valeria snatches her brass master keycard off the walnut blotter and rounds the desk.",
        "",
        "VALERIA",
        f"Don't celebrate yet, Roman. I'm dragging Devon into the service hall right now, and if Dante's name is on his phone, I'm crucifying both of them. Whether I hand a single printed sheet to New York depends on whether my compliance chief survives Tuesday. Move. {sc('M', 'person_or_agent', 'npc_valeria', 25, {'social_relational': 'forms_razor_edged_tactical_alliance_to_corner_bribed_clerk'}, 'Valeria moves immediately to intercept Devon Reyes before his 1 AM shift change')}",
    ])
    b18 = {
        "turn_metadata": {
            "beat_id": 18,
            "scene_title": "The Annex Console Stamp",
            "location_id": "loc_vip_back_office",
            "in_world_timestamp": "2026-10-26T00:22:00Z",
            "in_world_day_label": "Monday, Oct 26, 2026 | 12:22 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "20 minutes",
            "calendar_check": "Advances +20m monotonically from 00:02:00Z to 00:22:00Z; moved from penthouse bedroom to Valeria's VIP back office.",
            "why_cut_here": "Cuts right as Valeria identifies night clerk Devon Reyes (Badge #4418) on the Milestone export log and grabs her master keycard to confront him before his 1:00 AM shift change.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want Valeria's Milestone console audit log to expose the bribed clerk; Valeria wants to contain a felony breach on her own floor before Tuesday's compliance board.",
                    "what_if_they_fail": "Devon clocks out at 1:00 AM and wipes his phone, leaving Valeria vulnerable to gaming fines and Hannah unable to disprove a voluntary leak.",
                    "why_now": "Devon Reyes finishes his Annex shift in thirty-eight minutes.",
                },
                "value_charge_flip": "Valeria's confidence in her clean floor: secure -> shattered, planting trg_surveillance_chain_gambit",
                "active_opposition_and_clock": "38 minutes until Devon Reyes's 1:00 AM shift change; 6h 38m until Claire's 7:00 AM call; Tuesday morning gaming compliance review.",
                "someone_behaves_badly": "Valeria needles Hannah sharply for walking onto her casino carpet wearing Roman's charcoal shirt under her trench coat.",
            },
            "core_problem": "IS: A bribed clerk inside Valeria's own security booth just bound Valeria's career survival directly to Hannah's New York deadline. SHOULD: Valeria wants total floor control without handing written proof of a breach to a national magazine.",
            "pressure_and_dilemma": "Corner Devon Reyes together right now to catch Dante's payment trail, knowing Valeria still refuses to promise a printed audit sheet for Claire Bennett.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek's back-channel smear now threatens to detonate on casino security turf.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "active_latent",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Hannah stays cool and watches whether Roman tries to leverage the breach for his own Strip standing; he does not.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Valeria's barb about Roman's shirt tests Hannah's poise without reviving the old ring game.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Casino-anonymity clause directly collides with the rogue security clerk's breach.",
                },
                {
                    "trigger_id": "trg_ledger_inversion_gambit",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_gavin", "npc_dennis"],
                    "interaction_or_collision": "Dante's bribery of Devon Reyes is the hidden operational arm of Tarek's scorched-earth retaliation.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "firing",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Newly planted rule: ties Valeria's internal audit log to Hannah's primary-evidence threshold and Tuesday compliance risk.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Badge #4418 Devon Reyes exported ANX-ELV-04 at 21:04 to an unlogged USB", "The still landed in Claire Bennett's inbox at Pacific Monthly", "Hannah spent the evening upstairs with Roman"],
                    "falsely_believes": ["She can still scare Devon into giving up Dante without putting anything in writing for New York"],
                    "hides": ["Genuine professional terror that Tuesday's compliance board will strip her host license if the breach leaks raw"],
                    "must_not_know": ["The exact $500 Zelle transaction details on Devon's phone yet"],
                    "nested_tom": ["Valeria believes Hannah thinks Valeria is bluffing about protecting her compliance board over Roman."],
                },
                "npc_hannah": {
                    "knows": ["Badge #4418 Devon Reyes exported ANX-ELV-04 at 21:04", "Valeria was genuinely blindsided by the breach"],
                    "falsely_believes": ["Valeria might fold and hand over the signed print log once Devon confesses"],
                    "hides": ["Brief sting of embarrassment over Valeria clocking Roman's charcoal shirt collar"],
                    "must_not_know": ["That Dante's burner sent the $500 Zelle until Devon unlocks his phone"],
                    "nested_tom": ["Hannah believes Valeria knows ANX-ELV-04 in print would destroy her Tuesday review."],
                },
                "npc_tarek": {
                    "knows": ["Nothing about Roman and Hannah visiting Valeria at 12:22 AM"],
                    "falsely_believes": ["Devon Reyes is untraceable among dozens of casino shift clerks"],
                    "hides": ["His direct link to Dante's burner payment"],
                    "must_not_know": ["Valeria just pulled Badge #4418 from the Milestone log"],
                    "nested_tom": ["Tarek believes Roman is too busy panicking over Rio to inspect camera watermarks."],
                },
                "npc_dennis": {
                    "knows": ["Asleep in San Jose"],
                    "falsely_believes": ["The Vegas weekend is safely behind him"],
                    "hides": ["Looking forward to telling a coworker about the vintage stereo talk"],
                    "must_not_know": ["Valeria and Hannah are racing to intercept a bribed casino security clerk"],
                    "nested_tom": ["Dennis believes Roman is shutting Velvet down quietly."],
                },
            },
            "cause_and_effect": "Beat 17 forensic watermark check -> Because Roman and Hannah show Valeria the ANX-ELV-04 console stamp without accusing her, Valeria pulls the Milestone log and plants trg_surveillance_chain_gambit -> Badge #4418 Devon Reyes is exposed with thirty-eight minutes left on shift.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Apologize profusely to Hannah and immediately print every confidential casino record for the press.",
                    "original_chosen_reaction": "Slice at Hannah for wearing Roman's shirt, identify Devon Reyes in six keystrokes, and refuse to promise a single written document to New York until she calculates her compliance survival.",
                    "new_light_reframe": "Preserves Valeria's razor-sharp institutional self-interest and keeps tension sizzling.",
                    "voice_fingerprint_check": "Crisp Strip-floor executive syntax ('Milestone archive', 'badge four-four-one-eight', 'compliance chief survives Tuesday').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Refuses to exploit Valeria's panic for a personal Strip favor, respecting the exception he just built.",
                    "whole_life_pressure": "Aware his penthouse lease exit still hangs unresolved on Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Green highlighted Milestone log line across Valeria's monitor; brass master keycard flashing in her fingers.",
                        "hearing": "Sharp clicks of Valeria's heels across the office carpet.",
                        "touch_and_kinesthetics": "Warm air of the back office; steady balance beside the walnut desk.",
                        "smell": "Wood polish, lingering mezcal, rosewood.",
                        "taste": "Dry espresso memory.",
                    },
                    "triggered_memories": ["Watching a floor manager in Atlantic City bury a surveillance tape in 2022 and lose his license six weeks later."],
                    "emotions": {
                        "surface_emotion": "measured_strategic_calm",
                        "hidden_underlying_emotion": "quiet_admiration_for_hannah_standing_toe_to_toe_with_valeria",
                    },
                    "needs": ["Get Dante's payment trail off Devon Reyes's phone before 1:00 AM"],
                    "intentions": "Awaiting player move for the Annex security corridor confrontation.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Institutional survival reflex overrides every personal annoyance the instant she sees the Milestone watermark.",
                    "whole_life_pressure": "Tuesday 9:00 AM compliance board review with senior gaming counsel.",
                    "sensory_perceptions": {
                        "sight": "Hannah's dark wool coat over Roman's charcoal cotton collar; Devon's badge number glowing green.",
                        "hearing": "Mechanical click of her keyboard keys.",
                        "touch_and_kinesthetics": "Cold brass edge of her master keycard against her palm.",
                        "smell": "Dust from the monitor fan.",
                        "taste": "Bitter metallic rush.",
                    },
                    "triggered_memories": ["Signing Devon Reyes's Annex console access form four months ago because the night supervisor called in sick."],
                    "emotions": {
                        "surface_emotion": "iced_command",
                        "hidden_underlying_emotion": "white_hot_betrayal_at_dante_buying_her_own_staff",
                    },
                    "needs": ["Intercept Devon Reyes before 1:00 AM", "Keep her casino's name out of Pacific Monthly without handing gaming counsel a self-incriminating memo"],
                    "intentions": "March straight to the Annex south console and pull Devon into the service hall.",
                    "internal_monologue": "Devon Reyes. Four months on my console and he sells a Milestone export to Dante Morales for pocket change. I'll get Dante's receipt off his phone tonight, and then I decide what New York sees.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Sharpened competitive edge facing Valeria without flinching over the shirt remark.",
                    "whole_life_pressure": "Mental clock counting down every minute toward Claire's 7:00 AM call.",
                    "sensory_perceptions": {
                        "sight": "Badge #4418 highlighted on the terminal; Valeria's sudden rigid posture.",
                        "hearing": "Valeria's sharp heels striding toward the corridor door.",
                        "touch_and_kinesthetics": "Notebook edge braced against her hip; recorder cool in her right palm.",
                        "smell": "Valeria's rosewood perfume sharp in the enclosed room.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Cornering a city clerk in Sacramento who tried to backdate a zoning permit."],
                    "emotions": {
                        "surface_emotion": "cool_unblinking_poise",
                        "hidden_underlying_emotion": "quiet_triumph_that_roman_read_the_camera_code_accurately",
                    },
                    "needs": ["Capture verifiable primary evidence linking the leaked still to Dante and Tarek"],
                    "intentions": "Follow Valeria into the Annex service hall and keep her recorder visible.",
                    "internal_monologue": "She didn't leak it. You can't fake that drop in posture when a floor boss sees her own console compromised. Now let's see what Devon Reyes sold his career for.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_devon",
                    "entity_type": "human",
                    "unconscious_effects": "Jittery guilt trying to act normal during his last thirty-five minutes on shift.",
                    "whole_life_pressure": "Owes $480 in overdue car insurance by Tuesday morning.",
                    "sensory_perceptions": {
                        "sight": "Sixteen grey hallway camera feeds flickering on the Annex console wall.",
                        "hearing": "Hum of cooling fans inside the security booth.",
                        "touch_and_kinesthetics": "Warm phone resting in his uniform trouser pocket.",
                        "smell": "Stale vending-machine pretzels.",
                        "taste": "Flat cola.",
                    },
                    "triggered_memories": ["Dante sliding a matte business card across the valet counter last Friday night."],
                    "emotions": {
                        "surface_emotion": "bored_night_clerk",
                        "hidden_underlying_emotion": "prickling_dread_every_time_the_corridor_latch_clicks",
                    },
                    "needs": ["Reach 1:00 AM shift change without anyone checking the export log"],
                    "intentions": "Wipe his text thread with Dante once he gets to his car.",
                    "internal_monologue": "Thirty-five more minutes. Nobody checks Sunday exports until Wednesday afternoon anyway.",
                    "offscreen_activity": "Checks his Zelle balance one more time inside the Annex security booth and deletes Dante's contact name, leaving the raw incoming transfer receipt still in his banking app.",
                },
            ],
        },
        "screenplay_beat": {"script": s18},
        "player_handoff": {
            "active_dilemma": "Valeria identified night clerk Devon Reyes (Badge #4418) on the Milestone export log and is marching toward the Annex security booth with thirty-eight minutes left on his shift, while refusing to promise a printed log for New York.",
            "prompt": "How do you handle Devon Reyes in the Annex service corridor so Dante's payment trail comes out cleanly without Valeria burying the evidence?",
        },
    }
    beats.append((p18, b18))

    # =========================================================================
    # BEAT 19: Reversal — Five Hundred Dollars on a Burner (Annex Service Hall)
    # =========================================================================
    p19 = (
        "At 12:46 AM in the quiet Mirage Tower Annex service corridor, when Valeria pins Devon Reyes beside the stainless ice machine and threatens immediate gaming-police arrest, "
        "I step half a pace into the fluorescent strip without touching Devon or raising my voice, splitting Valeria's threat cleanly from Dante's felony: "
        "\"Don't lie to her, Devon. Badge four-four-one-eight already flagged your nine-oh-four export on the Milestone server. "
        "Dante Morales paid you pocket change to take a felony hit while he sleeps off-Strip. Show Valeria the incoming payment receipt and the text thread right now so Dante eats the wire fraud instead of you. "
        "Hannah here doesn't want a twenty-eight-year-old clerk's name in a magazine. She wants the promoter who bought the camera.\""
    )
    s19 = "\n".join([
        "INT. MIRAGE TOWER ANNEX SERVICE CORRIDOR - NIGHT",
        "",
        "Fluorescents buzz over concrete tile beside a humming stainless ice machine. VALERIA holds her badge inches from DEVON REYES (28), a pale night clerk clutching his lanyard, while HANNAH waits two paces back with her red recorder light glowing.",
        "",
        "VALERIA",
        "Last chance before I call gaming enforcement up the freight elevator, Devon. Who told you to pull Annex Elevator Four at nine-oh-four?",
        "",
        "Devon glances frantically toward the exit stairwell, shoulders hunched against the stainless steel.",
        "",
        "DEVON",
        "Nobody, Ms. Cruz, I swear, the feed froze and I pulled a diagnostic frame to clear the buffer, that's all!",
        "",
        "Roman steps cleanly into the hallway light without crowding him.",
        "",
        "ROMAN",
        f"Don't lie to her, Devon. Badge four-four-one-eight already flagged your nine-oh-four export on the Milestone server. Dante Morales paid you pocket change to take a felony hit while he sleeps off-Strip. Show Valeria the incoming payment receipt and the text thread right now so Dante eats the wire fraud instead of you. Hannah here doesn't want a twenty-eight-year-old clerk's name in a magazine. She wants the promoter who bought the camera. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'annex_security_corridor'}, 'Roman separates Devon survival from Dante felony bribery')}",
        "",
        "Hannah lifts her recorder slightly, keeping her voice calm and direct.",
        "",
        "HANNAH",
        f"He's right, Devon. Give me the sender handle and timestamp voluntarily, and your name stays completely out of Pacific Monthly. Same first-name glass wall I keep for every non-public source. {sc('N', 'rule_or_effect', 'trg_consent_alias_protocol', 25, {'activation_status': 'active -> firing', 'intensity_level': 'source_shield_extended_to_bribed_clerk_for_dante_trail'}, 'Hannah extends non-naming source protection to Devon in exchange for primary bribery proof', trigger_id='trg_consent_alias_protocol', targets=['npc_hannah', 'npc_dennis', 'npc_valeria'])}",
        "",
        "Devon stares from Valeria's brass keycard to Hannah's steady face, then slowly pulls his cracked smartphone out of his uniform pocket and opens his banking app.",
        "",
        "DEVON",
        f"Five hundred dollars through Zelle at nine-twelve. Sent from Apex Hospitality Scottsdale. My car insurance lapses Tuesday, Ms. Cruz, he said it was just a private cheating-wife check and nobody would ever see it. Here's the text from his burner: 'Send still plus Rio link to Tarek by ten-thirty.' {sc('M', 'person_or_agent', 'npc_devon', 75, {'emotional': 'panicked_evasive -> deflated_confessing', 'social_relational': 'surrenders_dante_zelle_receipt_and_burner_text'}, 'Devon reveals the $500 Apex Hospitality Zelle payment and burner instruction naming Tarek')}",
        "",
        "Valeria snaps three sharp photos of Devon's screen on her own phone, then holds out her open palm.",
        "",
        "VALERIA",
        f"Badge and console keys, Devon. Now. You're terminated effective twelve-forty-eight, and if you text Dante Morales before noon I hand your export hash straight to Clark County prosecutors. Wait by the loading dock for HR. {sc('W', 'object', 'obj_zelle_proof', 75, {'spatial_location': 'valeria_phone_and_hannah_recorder', 'functional_or_digital_state': '500_zelle_apex_hospitality_to_devon_linking_dante_and_tarek'}, 'Primary payment proof linking Dante shell LLC and Tarek captured')}",
        "",
        "Devon drops his badge into her palm and hurries down the service hall. Valeria turns back toward Roman and Hannah, locking her phone face down against her blazer.",
        "",
        "VALERIA",
        f"There's your proof, Ms. Cole. Dante's Scottsdale shell paid five hundred bucks and told him to send it to Tarek. Now hear my boundary loud and clear: I'm keeping the signed casino HR memo locked on my desk until Monday noon. Tell New York your source confirmed a third-party bribe, keep my property's name off the wire, and meet me on the Mirage terrace at eleven-forty-five. Try publishing my console log before noon and my Monday Strip ban hits before lunch. {sc('N', 'rule_or_effect', 'trg_surveillance_chain_gambit', 50, {'activation_status': 'active -> firing', 'intensity_level': 'valeria_holds_signed_memo_hostage_until_monday_noon_showdown'}, 'Valeria withholds the signed HR termination sheet until Monday noon to shield her compliance review', trigger_id='trg_surveillance_chain_gambit', targets=['npc_valeria', 'npc_hannah', 'npc_tarek'])}",
    ])
    b19 = {
        "turn_metadata": {
            "beat_id": 19,
            "scene_title": "Five Hundred Dollars on a Burner",
            "location_id": "loc_annex_security_corridor",
            "in_world_timestamp": "2026-10-26T00:46:00Z",
            "in_world_day_label": "Monday, Oct 26, 2026 | 12:46 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "24 minutes",
            "calendar_check": "Advances +24m monotonically from 00:22:00Z to 00:46:00Z; moved from VIP back office to Mirage Tower Annex service corridor.",
            "why_cut_here": "Cuts as Valeria fires Devon Reyes, locks the primary $500 Zelle photos inside her own phone, and holds the signed casino termination memo hostage until an 11:45 AM Monday Strip showdown.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want the primary bribery proof linking Dante and Tarek; Valeria wants Dante neutralized without handing New York a signed casino security memo.",
                    "what_if_they_fail": "Hannah faces Claire Bennett at 7:00 AM with Devon's audio confession but without Valeria's signed institutional confirmation.",
                    "why_now": "Fourteen minutes before Devon's shift ends and six hours before Claire's Manhattan call.",
                },
                "value_charge_flip": "mystery leak: unknown -> solved ($500 Apex Hospitality Zelle), YET Valeria locks the written memo until Monday noon ('yes, but at a steep cost')",
                "active_opposition_and_clock": "6h 14m until Claire Bennett's 7:00 AM byline ultimatum; Valeria's 11:45 AM Monday terrace deadline; Dante Morales still loose off-Strip.",
                "someone_behaves_badly": "Valeria photographs Devon's banking screen exclusively onto her own phone and refuses to give Hannah the signed casino HR sheet until noon.",
            },
            "core_problem": "IS: They have Devon's taped confession naming Apex Hospitality Scottsdale and Tarek, but Claire Bennett demands primary institutional verification while Valeria withholds the signed log to survive Tuesday. SHOULD: Roman and Hannah must survive 7:00 AM on raw Rio truth first, then pry Valeria's memo loose before noon.",
            "pressure_and_dilemma": "Use the six hours before 7:00 AM to prepare an airtight Rio accounting disclosure for Claire without burning Valeria early, knowing Claire might reject unverified audio alone.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Devon's text proves Tarek coordinated the 8:15 PM smear directly with Dante's shell entity.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "active_latent",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Roman stayed clean and refused to intimidate Devon or cut a secret deal with Valeria.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Remains off the board during active investigative work.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Hannah extends her non-naming source discipline cleanly to Devon while Valeria enforces the casino-anonymity counterweight.",
                },
                {
                    "trigger_id": "trg_ledger_inversion_gambit",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_gavin", "npc_dennis"],
                    "interaction_or_collision": "Dante's Apex Hospitality Scottsdale shell links Suite 1408 directly to the stolen elevator still.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "firing",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Hard invariant fires: Valeria refuses to jeopardize her Tuesday license before Monday noon, setting up the terrace convergence.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Devon Reyes received $500 Zelle at 21:12 from Dante's Apex Hospitality Scottsdale LLC", "Burner text explicitly named Tarek as recipient", "She holds the only signed casino HR termination memo"],
                    "falsely_believes": ["Dante will quietly accept a Strip ban once she summons him to the terrace at 11:45 AM"],
                    "hides": ["She plans to summon both Dante and Tarek to the terrace before noon to force a clean perimeter deal"],
                    "must_not_know": ["Roman is about to send his entire unredacted March 2024 Rio ledger directly to Claire Bennett at 7:00 AM"],
                    "nested_tom": ["Valeria believes Hannah cannot prove the casino link to Claire without her signed HR memo."],
                },
                "npc_hannah": {
                    "knows": ["Devon confessed on tape to taking $500 Zelle from Apex Hospitality Scottsdale with a text naming Tarek", "Valeria is withholding the signed casino memo until 11:45 AM Monday"],
                    "falsely_believes": ["Claire might accept Devon's taped confession alone at 7:00 AM"],
                    "hides": ["Acute tension knowing Claire Bennett rarely accepts audio without paper corroboration when a reporter's own conflict is on the line"],
                    "must_not_know": ["Valeria intends to have Dante Morales waiting near the terrace bar at 11:45 AM"],
                    "nested_tom": ["Hannah believes Claire will suspect every word she says at 7:00 AM unless Roman puts his own neck on the block with the raw Rio ledger."],
                },
                "npc_devon": {
                    "knows": ["He is fired effective 12:48 AM and threatened with Clark County prosecution if he tips off Dante"],
                    "falsely_believes": ["Hannah's recorder will never be subpoenaed"],
                    "hides": ["Deep shame over throwing away his job for five hundred dollars"],
                    "must_not_know": ["About Claire Bennett or Tarek's 8:00 AM interview"],
                    "nested_tom": ["Devon believes Valeria will prosecute him instantly if he makes a single phone call."],
                },
                "npc_tarek": {
                    "knows": ["Sleeping in his motel awaiting 8:00 AM"],
                    "falsely_believes": ["Devon Reyes is safe and quiet on the night shift"],
                    "hides": ["The burner chain back to Dante"],
                    "must_not_know": ["Devon just confessed on Hannah's recorder and got fired by Valeria"],
                    "nested_tom": ["Tarek believes Dante covered their tracks cleanly."],
                },
            },
            "cause_and_effect": "Beat 18 Milestone audit -> Because Roman offers Devon a clean escape from Dante's felony and Hannah extends source protection, Devon confesses the $500 Zelle and Tarek text on tape -> Valeria fires Devon, captures the proof, and locks the signed HR memo behind an 11:45 AM Monday terrace deadline.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_devon",
                    "obvious_cliche_reaction": "Sneer like a cartoon villain and brag that Dante will protect him.",
                    "original_chosen_reaction": "Try a flimsy technical excuse first, then fold under the ordinary mundane pressure of overdue car insurance and felony dread.",
                    "new_light_reframe": "Grounds the surveillance leak in bleak, realistic Vegas economics rather than thriller melodrama.",
                    "voice_fingerprint_check": "Rattled working-shift syntax ('diagnostic frame to clear the buffer', 'car insurance lapses Tuesday').",
                },
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Hand Hannah the casino HR paperwork right there out of sudden loyalty to Roman.",
                    "original_chosen_reaction": "Seize the badge, keep the signed paperwork hostage until Monday noon, and force a formal terrace reckoning on her home turf.",
                    "new_light_reframe": "Enforces Valeria's hard invariant and locks in the Monday-noon Strip showdown.",
                    "voice_fingerprint_check": "Operational host command ('terminated effective twelve-forty-eight', 'export hash', 'before lunch').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Recognizing the ordinary desperation behind Devon's $500 mistake deepens his disgust for the transactional machinery he helped feed.",
                    "whole_life_pressure": "Six hours left until 7:00 AM; needs sleep and a clean Rio ledger export.",
                    "sensory_perceptions": {
                        "sight": "Cracked phone glass glowing with the $500 Apex Hospitality transfer; Valeria tucking Devon's lanyard away.",
                        "hearing": "Low rattle of the stainless ice machine cycling fresh cubes.",
                        "touch_and_kinesthetics": "Cool service-corridor draft against his forearms.",
                        "smell": "Bleach, chilled metal, faint laundry steam.",
                        "taste": "Bitter fatigue.",
                    },
                    "triggered_memories": ["Seeing a nervous barback in Rio take a hundred-dollar fold from Dante to clear a VIP booth."],
                    "emotions": {
                        "surface_emotion": "steady_unsentimental_clarity",
                        "hidden_underlying_emotion": "cold_determination_to_protect_hannah_and_dennis_at_7am",
                    },
                    "needs": ["Prepare the unredacted 2024 Rio accounting package before Claire Bennett's 7:00 AM call"],
                    "intentions": "Awaiting player move for Monday dawn.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Protective anger over her floor collides with razor-sharp calculation to play both sides until Monday noon.",
                    "whole_life_pressure": "Has to call HR at 1:00 AM to log an internal policy termination without triggering an external press leak.",
                    "sensory_perceptions": {
                        "sight": "Devon's slumped back disappearing down the grey service hall.",
                        "hearing": "Hannah's recorder clicking off cleanly.",
                        "touch_and_kinesthetics": "Plastic weight of Devon's confiscated badge in her left hand.",
                        "smell": "Industrial corridor detergent.",
                        "taste": "Dry tension.",
                    },
                    "triggered_memories": ["Surviving a 2023 gaming-floor audit by controlling every paper trail before Monday noon."],
                    "emotions": {
                        "surface_emotion": "cool_territorial_control",
                        "hidden_underlying_emotion": "seething_fury_at_dante_morales_for_crossing_her_floor",
                    },
                    "needs": ["Summon Dante to the Mirage terrace before noon and keep her property out of New York's headline"],
                    "intentions": "Walk Devon to HR, then send Dante Morales a cold 7:00 AM summons.",
                    "internal_monologue": "Apex Hospitality Scottsdale. Dante thinks he can bribe my console clerk for five hundred dollars and walk past my bar smiling. At eleven-forty-five tomorrow I'll bury him myself, and Hannah Cole doesn't get my letterhead until my compliance review is safe.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Journalist adrenaline steadies her nerves while Claire's hard primary-evidence standard looms six hours away.",
                    "whole_life_pressure": "Needs to back up Devon's audio file to encrypted cloud storage immediately.",
                    "sensory_perceptions": {
                        "sight": "Valeria locking her phone face down against her blazer.",
                        "hearing": "The ice machine humming into the silence after Devon leaves.",
                        "touch_and_kinesthetics": "Warmth of the digital recorder resting against her thumb.",
                        "smell": "Clean bleach and concrete.",
                        "taste": "Tiredness.",
                    },
                    "triggered_memories": ["Claire Bennett cutting an entire investigative sidebar in 2024 because a key witness refused written confirmation."],
                    "emotions": {
                        "surface_emotion": "focused_pragmatism",
                        "hidden_underlying_emotion": "sharp_awareness_that_audio_alone_wont_save_her_at_7am",
                    },
                    "needs": ["Build an airtight disclosure strategy for Claire Bennett before 7:00 AM"],
                    "intentions": "Head back upstairs, back up the audio, and review every page of Roman's Rio ledger.",
                    "internal_monologue": "We have Devon on tape, which is huge, and Valeria holding the paper hostage until noon, which Claire is going to hate. That means at seven a.m. the only currency Claire will respect is brutal, unedited honesty from both of us.",
                },
                {
                    "character_id": "npc_devon",
                    "entity_type": "human",
                    "unconscious_effects": "Overwhelming relief mixed with panic over losing his paycheck before rent.",
                    "whole_life_pressure": "Car insurance still due Tuesday, now without a job.",
                    "sensory_perceptions": {
                        "sight": "Harsh overhead corridor bulbs reflecting off scuffed tile.",
                        "hearing": "His own sneakers squeaking toward the loading dock.",
                        "touch_and_kinesthetics": "Empty spot on his shirt collar where his badge clipped.",
                        "smell": "Diesel faint from the dock doors.",
                        "taste": "Sour regret.",
                    },
                    "triggered_memories": ["His mother warning him never to take side cash at a Strip casino."],
                    "emotions": {
                        "surface_emotion": "deflated_compliance",
                        "hidden_underlying_emotion": "terror_of_a_felony_record",
                    },
                    "needs": ["Sign the HR termination cleanly and stay out of jail"],
                    "intentions": "Wait quietly by the loading dock and never answer Dante's number again.",
                    "internal_monologue": "Five hundred dollars. I threw away forty-two grand a year for five hundred dollars and a guy who wouldn't even use his real name.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dante",
                    "entity_type": "human",
                    "unconscious_effects": "Arrogant certainty that a five-hundred-dollar cash-app job buys silence.",
                    "whole_life_pressure": "Three club table tabs still open from Sunday night bottle promos.",
                    "sensory_perceptions": {
                        "sight": "Neon pool lights outside his off-Strip condo balcony.",
                        "hearing": "Low bass from a speaker inside.",
                        "touch_and_kinesthetics": "Heavy gold watch resting against his wrist.",
                        "smell": "Cologne and cigar smoke.",
                        "taste": "Reposado tequila.",
                    },
                    "triggered_memories": ["Cutting promoters loose after a 2023 club raid without ever getting named on a warrant."],
                    "emotions": {
                        "surface_emotion": "breezy_arrogance",
                        "hidden_underlying_emotion": "irritation_at_tarek_blowing_the_suite_1408_upsell",
                    },
                    "needs": ["Keep his Scottsdale LLC off casino legal radar"],
                    "intentions": "Sleep in until 10:00 AM and drop Tarek if the magazine story gets messy.",
                    "internal_monologue": "Tarek gets his eight a.m. hit piece, Roman burns, and nobody traces a five-hundred-dollar Zelle past a shell account.",
                    "offscreen_activity": "Tosses his burner phone into a kitchen drawer and pours a final nightcap, unaware Devon Reyes just exposed Apex Hospitality Scottsdale to Valeria Cruz.",
                },
            ],
        },
        "screenplay_beat": {"script": s19},
        "player_handoff": {
            "active_dilemma": "Devon Reyes confessed on Hannah's recorder to taking $500 Zelle from Dante's Apex Hospitality Scottsdale LLC with a text naming Tarek, but Valeria locked the signed casino HR memo behind an 11:45 AM Monday terrace deadline—and Claire Bennett's 7:00 AM New York ultimatum is six hours away.",
            "prompt": "Time-skip to Monday dawn before the 7:00 AM New York call: how do you prepare Hannah and handle the unredacted Rio archive without triggering her routine detector or trying to choreograph her editorial ethics?",
        },
    }
    beats.append((p19, b19))

    # =========================================================================
    # BEAT 20: Crisis — Eight Minutes Before New York (TIME-SKIP #1: Monday Dawn)
    # =========================================================================
    p20 = (
        "Time-skip six hours and six minutes to Monday 6:52 AM in the pale desert dawn of the bootcamp penthouse. "
        "I set a fresh pot of black coffee beside Hannah's laptop and slide a single USB containing the complete, unredacted 2024 Rio QuickBooks export and every signed promoter wire sheet across the glass without keeping back a single line about myself: "
        "\"Eight minutes until Claire calls, Hannah. Every ugly Rio receipt under my name is on that drive right next to Tarek's two cash signatures, zero redactions. "
        "I'm not going to coach how you talk to your own editor. Tell Claire about last night first, before she brings up the elevator photo, and offer to step off my profile if she demands it. "
        "My only ask is one hard line: demand written source escrow for Dennis before you hand over a single byte, so nobody in Manhattan burns a twenty-seven-year-old engineer to punish us.\""
    )
    s20 = "\n".join([
        "INT. BOOTCAMP PENTHOUSE - DAWN",
        "",
        "Pale pink desert dawn washes over thirty floors of quiet glass. HANNAH sits at the dining table in a crisp navy sweater, laptop queued to Claire Bennett's Manhattan line, dark circles faint beneath steady eyes.",
        "",
        "Roman sets a glass coffee carafe down and slides a plain grey USB beside her notebook, leaving his silver ring untouched on the far terrace coaster.",
        "",
        "ROMAN",
        f"Eight minutes until Claire calls, Hannah. Every ugly Rio receipt under my name is on that drive right next to Tarek's two cash signatures, zero redactions. I'm not going to coach how you talk to your own editor. Tell Claire about last night first, before she brings up the elevator photo, and offer to step off my profile if she demands it. My only ask is one hard line: demand written source escrow for Dennis before you hand over a single byte, so nobody in Manhattan burns a twenty-seven-year-old engineer to punish us. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'bootcamp_penthouse'}, 'Roman delivers unredacted 2024 Rio archive ahead of 7 AM New York call')}",
        "",
        "Hannah lifts the grey USB between two fingers, staring straight across the glass at him.",
        "",
        "HANNAH",
        f"You say you're not going to coach me, Halek, and then you hand me a three-point opening script in the very next breath. Old habits die loud at six-fifty in the morning. {sc('N', 'rule_or_effect', 'trg_hannah_tell_tracker', 25, {'activation_status': 'active -> firing', 'intensity_level': 'catches_roman_protective_choreography_reflex'}, 'Hannah flags Roman framing reflex even in crisis', trigger_id='trg_hannah_tell_tracker', targets=['npc_hannah'])}",
        "",
        "She plugs the USB into her laptop anyway, scanning the raw QuickBooks CSV and signed wire PDFs for five quiet seconds.",
        "",
        "HANNAH",
        f"You didn't scrub a cent. Not the eighty percent split, not the four-thousand-dollar hospitality wire to Rio, not your own signature at the bottom. If I upload this to Pacific Monthly's fact-check server, every clean workshop you ever try to build after Velvet gets Googled next to this PDF forever. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'cold_forensic_scrutiny -> sober_unflinching_respect', 'cognitive_beliefs': 'verifies_roman_left_his_own_worst_rio_receipts_unredacted'}, 'Hannah confirms Roman handed over his own worst financial liabilities cleanly')}",
        "",
        "She pours two inches of black coffee into her mug without adding sugar.",
        "",
        "HANNAH",
        f"And just so we're clear, I already drafted my voluntary conflict disclosure at four a.m. while you were asleep on the couch. I don't need you telling me to protect Dennis either. If Claire tries handing Dennis's raw tape to Samira Patel on the metro desk without binding first-name-only escrow, I'll burn my own contract before I upload his file. {sc('N', 'rule_or_effect', 'trg_consent_alias_protocol', 25, {'activation_status': 'active -> firing', 'intensity_level': 'hannah_commits_contract_to_dennis_source_escrow'}, 'Hannah places her own contract behind Dennis first-name-only protection', trigger_id='trg_consent_alias_protocol', targets=['npc_hannah', 'npc_dennis', 'npc_valeria'])}",
        "",
        "Her wall clock clicks to 6:57 AM. Hannah rests one fingertip over the green dial icon on her screen, looking up at Roman with crisp, unsentimental warmth breaking through the tension.",
        "",
        "HANNAH",
        f"Three minutes early. Claire hates waiting for bad news. Sit on the other side of the table, stay silent unless she puts a direct question in your lap, and let's find out whether truth actually buys anything in New York. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'social_relational': 'reclaims_full_editorial_command_while_trusting_roman_beside_her'}, 'Hannah dials Claire Bennett three minutes early on her own terms')}",
        "",
        "She taps the speakerphone icon. The Manhattan line rings once, twice, then clicks open.",
    ])
    b20 = {
        "turn_metadata": {
            "beat_id": 20,
            "scene_title": "Eight Minutes Before New York",
            "location_id": "loc_bootcamp_penthouse",
            "in_world_timestamp": "2026-10-26T06:52:00Z",
            "in_world_day_label": "Monday, Oct 26, 2026 | 6:52 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 6 minutes",
            "calendar_check": "TIME-SKIP #1: Advances +6h 06m monotonically from 00:46:00Z to 06:52:00Z (Monday Oct 26 dawn); returned to sunlit bootcamp penthouse.",
            "why_cut_here": "Cuts on the exact click of Claire Bennett's Manhattan line opening three minutes ahead of the 7:00 AM ultimatum.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Dennis's source shield secured using his unredacted Rio archive; Hannah wants to own her editorial disclosure without Roman choreographing her call.",
                    "what_if_they_fail": "Claire strips Hannah's byline, hands Dennis's raw files to metro reporter Samira Patel, and lets Tarek control the 8:00 AM narrative unchallenged.",
                    "why_now": "Eight minutes until Claire's 7:00 AM deadline, and Hannah dials three minutes early.",
                },
                "value_charge_flip": "pre-call tension: guarded -> crisp mutual respect with sharp professional autonomy intact",
                "active_opposition_and_clock": "Claire Bennett answering live in Manhattan; Tarek's 8:00 AM interview sixty-three minutes away; Valeria's 11:45 AM terrace deadline.",
                "someone_behaves_badly": "Hannah immediately calls out Roman's protective coaching reflex ('hand me a three-point opening script in the very next breath') rather than letting it slide.",
            },
            "core_problem": "IS: Roman's unredacted Rio archive is permanent career poison if published, yet withholding a single line destroys Hannah's credibility. SHOULD: Both adults insist on paying their own real costs cleanly without hiding behind each other.",
            "pressure_and_dilemma": "Upload unredacted Rio records that permanently scar Roman's public name in order to secure Dennis's escrow and neutralize Tarek's 8:00 AM whistleblower spin, OR hold back and watch Claire burn Hannah's byline.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek is waking up across town preparing to weaponize Rio at 8:00 AM.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "firing",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Fires briefly on Roman's protective framing reflex, then eases as she verifies the zero-redaction QuickBooks CSV.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Silver ring stays untouched on the far coaster; honesty no longer depends on a prop.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Hannah explicitly stakes her own Pacific Monthly contract on keeping Dennis's first-name-only wall intact.",
                },
                {
                    "trigger_id": "trg_ledger_inversion_gambit",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_gavin", "npc_dennis"],
                    "interaction_or_collision": "Roman extends the open-book philosophy from $4,000 refunds all the way to his own 2024 tax records.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "active_latent",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Devon's taped confession is ready, though Valeria's written casino HR memo remains withheld until 11:45 AM.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman's USB contains complete, unredacted 2024 Rio QuickBooks CSVs and signed promoter wires", "She drafted her own conflict disclosure at 4:00 AM", "Claire Bennett is answering live right now"],
                    "falsely_believes": ["Claire might let her retain solo byline if she discloses cleanly upfront"],
                    "hides": ["Quiet fear that six months of career fallout is unavoidable no matter how clean this call goes"],
                    "must_not_know": ["That Tarek is currently texting alumni chat claiming Pacific Monthly is about to dox every student's full name"],
                    "nested_tom": ["Hannah believes Claire thinks she hid last night's elevator visit until caught."],
                },
                "npc_claire": {
                    "knows": ["Received 14GB of Rio 2024 footage/sheets and an 8:15 PM elevator still of Hannah at 11:18 PM Sunday", "Has Tarek Haddad booked for an 8:00 AM on-the-record call"],
                    "falsely_believes": ["Hannah may have traded soft coverage of Rio for personal access to Roman"],
                    "hides": ["Already placed metro reporter Samira Patel on standby in Manhattan if Hannah dodges a single question"],
                    "must_not_know": ["That Roman already confessed Rio on Hannah's Sunday 10:08 AM tape", "That Dante Morales bribed a night clerk for the elevator still"],
                    "nested_tom": ["Claire believes Hannah expects sympathy because they have worked together for five years."],
                },
                "npc_dennis": {
                    "knows": ["Waking up in San Jose checking his phone before Monday standup"],
                    "falsely_believes": ["Everything from Vegas is quietly closed"],
                    "hides": ["Mild nervousness before his 9:00 AM team review"],
                    "must_not_know": ["Hannah is on the phone with Claire Bennett right now fighting to lock his source escrow"],
                    "nested_tom": ["Dennis believes Tarek lost all credibility after Suite 1408."],
                },
                "npc_tarek": {
                    "knows": ["His 8:00 AM call with Claire Bennett is confirmed"],
                    "falsely_believes": ["Roman has no proof of his March 14 voucher signature and no trace on Devon"],
                    "hides": ["Desperation to salvage his reputation among the alumni list"],
                    "must_not_know": ["Roman just put Tarek's signed Rio vouchers onto Hannah's laptop"],
                    "nested_tom": ["Tarek believes stirring panic in the alumni group chat will force Dennis to pull his consent from Hannah."],
                },
            },
            "cause_and_effect": "Beat 19 service-hall confession -> Because Valeria withheld the written memo until noon, Roman brings complete unredacted Rio financial truth to Monday dawn -> Hannah rejects being scripted, verifies his zero-redaction sacrifice, and dials Claire Bennett three minutes early.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Thank Roman emotionally for his nobility and ask him to lead the call with Claire.",
                    "original_chosen_reaction": "Call out his subtle coaching reflex on the spot, show she already wrote her own 4 AM disclosure, and command the speakerphone three minutes ahead of schedule.",
                    "new_light_reframe": "Reinforces equality between two formidable adults rather than a savior-rescuer arc.",
                    "voice_fingerprint_check": "Sharp editorial autonomy ('three-point opening script', 'zero redactions', 'burn my own contract').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Protective urge briefly slipped into tactical framing before Hannah checked it cleanly.",
                    "whole_life_pressure": "Three hours of sleep on the living-room sofa left a dull stiffness across his left shoulder.",
                    "sensory_perceptions": {
                        "sight": "Pink desert sunrise catching the rim of Hannah's coffee mug; raw CSV columns on her screen.",
                        "hearing": "Two crisp Manhattan ringtones echoing over the glass table.",
                        "touch_and_kinesthetics": "Stiffness in his shoulder from sleeping on the sofa; warm coffee steam.",
                        "smell": "Fresh dark roast coffee.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Standing outside a bank branch in 2024 realizing how much cleaner life felt before he built a persona to sell."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_readiness",
                        "hidden_underlying_emotion": "genuine_relief_that_hannah_never_lets_him_slip_into_patronizing_her",
                    },
                    "needs": ["Hold silence until directly addressed by Claire Bennett and lock Dennis's escrow"],
                    "intentions": "Awaiting player move during the live call with Claire Bennett.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Sleep deprivation sharpens her impatience with anything resembling stage management, even well-intended.",
                    "whole_life_pressure": "Her 3:15 PM flight back to San Francisco is still on her calendar; suitcase sits half-packed in the foyer.",
                    "sensory_perceptions": {
                        "sight": "Roman's unredacted wire PDFs open beside her conflict memo.",
                        "hearing": "The phone line clicking live in Manhattan.",
                        "touch_and_kinesthetics": "Warm porcelain mug under her left palm; cool aluminum trackpad.",
                        "smell": "Fresh black coffee and cool morning glass.",
                        "taste": "Bitter black roast.",
                    },
                    "triggered_memories": ["Her first front-of-book correction meeting with Claire Bennett four years ago, learning Claire respects blunt speed above excuses."],
                    "emotions": {
                        "surface_emotion": "steady_executive_nerve",
                        "hidden_underlying_emotion": "quiet_gratitude_that_roman_did_not_scrub_a_single_line_of_his_own_guilt",
                    },
                    "needs": ["Deliver her conflict disclosure cleanly before Claire speaks", "Lock Dennis's source shield in writing"],
                    "intentions": "Take the hit upfront on the phone and put the primary evidence on Claire's desk.",
                    "internal_monologue": "Four a.m. disclosure ready, Sunday ten a.m. confession timestamped, Devon's audio backed up, and Roman's raw Rio ledger right here. Claire's going to rake me over the coals for last night, and she's right to. Let's take the hit clean.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Institutional radar tuned to maximum suspicion after viewing the 8:15 PM elevator still.",
                    "whole_life_pressure": "Print lock for the December issue is ten days away; publisher already edgy over defamation insurance.",
                    "sensory_perceptions": {
                        "sight": "Rain streaking her fourteenth-floor Midtown office window at 9:57 AM Eastern.",
                        "hearing": "Desk phone ringing three minutes early.",
                        "touch_and_kinesthetics": "Red editing pen capped between her fingers.",
                        "smell": "Cold rain and paper proofs.",
                        "taste": "Green tea.",
                    },
                    "triggered_memories": ["Killing a star reporter's tech profile in 2021 after an undisclosed weekend affair nearly cost the magazine a libel suit."],
                    "emotions": {
                        "surface_emotion": "icy_editorial_discipline",
                        "hidden_underlying_emotion": "sharp_disappointment_fearing_one_of_her_best_writers_blew_her_own_story",
                    },
                    "needs": ["Determine in five minutes whether Hannah compromised Pacific Monthly's reporting"],
                    "intentions": "Press speakerphone and test whether Hannah leads with the truth or spins.",
                    "internal_monologue": "Three minutes early. Good sign or rehearsed damage control. We'll know in thirty seconds.",
                    "offscreen_activity": "Answers Hannah's call from her Midtown Manhattan office with legal-audit notes open on her desk.",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Spiteful eagerness to spook Roman's remaining loyal student before 8:00 AM.",
                    "whole_life_pressure": "One hour until his Manhattan interview; coffee cup shaking faintly from three espressos.",
                    "sensory_perceptions": {
                        "sight": "Alumni group chat glowing on his phone.",
                        "hearing": "Motel shower pipes rattling in the next room.",
                        "touch_and_kinesthetics": "Thumb tapping rapidly over cracked screen glass.",
                        "smell": "Cheap motel coffee.",
                        "taste": "Burnt caffeine.",
                    },
                    "triggered_memories": ["Dennis calmly telling Gavin to cash the check if Roman lied."],
                    "emotions": {
                        "surface_emotion": "spiteful_calculation",
                        "hidden_underlying_emotion": "restless_need_to_control_the_narrative_before_claire_asks_hard_questions",
                    },
                    "needs": ["Rattle Dennis into revoking his interview consent so Roman looks exposed alone"],
                    "intentions": "Drop a warning rumor into the Velvet alumni chat claiming Pacific Monthly is naming every paying student.",
                    "internal_monologue": "Let Dennis panic in San Jose before he even gets to his desk. Nobody stays loyal when their HR department is on the line.",
                    "offscreen_activity": "Posts a rumor in the Velvet student chat claiming Pacific Monthly's New York metro desk just took over the story and is printing full student names and employers.",
                },
            ],
        },
        "screenplay_beat": {"script": s20},
        "player_handoff": {
            "active_dilemma": "Claire Bennett just picked up the Manhattan line three minutes ahead of her 7:00 AM deadline, with Hannah staking her contract on Dennis's source escrow and your unredacted Rio USB ready on the glass.",
            "prompt": "How do you handle your part on the live speakerphone with Claire Bennett once she challenges whether your Sunday night with Hannah was designed to bury the Rio story?",
        },
    }
    beats.append((p20, b20))
    # =========================================================================
    # BEAT 21: Pinch Point — The Manhattan Line (Bootcamp Penthouse)
    # =========================================================================
    p21 = (
        "When Claire Bennett cuts straight through Hannah's voluntary disclosure and challenges me directly over speakerphone, accusing me of staging last night to bury March 2024 Rio, "
        "I keep my voice flat, unhurried, and completely stripped of charm: "
        "\"You have my full confession about March twenty twenty-four Rio already sitting on Hannah's Sunday ten a.m. timestamped recorder, Ms. Bennett, ten hours before she stepped into any elevator. "
        "I'll upload the complete unredacted Rio QuickBooks ledger, every promoter wire under my signature, and the two cash vouchers Tarek Haddad co-signed for his twenty percent cut before seven-forty-five. "
        "Keep my worst pages in print. One condition only: move Dennis's first-name-only source protection into binding editorial escrow before anyone else touches that audio file.\""
    )
    s21 = "\n".join([
        "INT. BOOTCAMP PENTHOUSE - MORNING",
        "",
        "Bright desert light cuts across the glass table. CLAIRE BENNETT (44, V.O.) comes through the laptop speaker crisp and clipped over faint Midtown rain. HANNAH sits upright beside the grey USB.",
        "",
        "HANNAH",
        "Before you say a word, Claire, I'm filing a formal conflict disclosure. After my recorder went off at ten-forty Sunday morning and Roman announced he was shutting Velvet down, I stayed at his penthouse last night. That elevator still from eight-fifteen wasn't a covert tip, it was a bribed casino console export we already traced on tape.",
        "",
        "CLAIRE (V.O.)",
        "You stayed in the suite of your lead subject eleven hours before deadline, Hannah. Don't lead with who bought the camera until you explain why I shouldn't pull your byline right now and hand the raw Rio files to Samira Patel.",
        "",
        "CLAIRE (V.O.)",
        "And since Mr. Halek is clearly sitting across that table listening to my line, let's hear it straight from him. Did you invite my reporter upstairs to soften fourteen gigabytes of hired Rio club girls?",
        "",
        "Roman leans two inches closer to the laptop microphone without looking away from Hannah.",
        "",
        "ROMAN",
        f"You have my full confession about March twenty twenty-four Rio already sitting on Hannah's Sunday ten a.m. timestamped recorder, Ms. Bennett, ten hours before she stepped into any elevator. I'll upload the complete unredacted Rio QuickBooks ledger, every promoter wire under my signature, and the two cash vouchers Tarek Haddad co-signed for his twenty percent cut before seven-forty-five. Keep my worst pages in print. One condition only: move Dennis's first-name-only source protection into binding editorial escrow before anyone else touches that audio file. {sc('W', 'object', 'obj_rio_ledger_archive', 50, {'functional_or_digital_state': 'committed_for_745am_manhattan_fact_check_upload'}, 'Roman commits unredacted 2024 Rio ledger to Pacific Monthly fact-check desk')}",
        "",
        "Three seconds of quiet Midtown rain hiss across the speakerphone. Papers shuffle crisply on Claire's desk.",
        "",
        "CLAIRE (V.O.)",
        f"Bold play demanding source terms when your own signature is sitting on four Rio promoter wires, Mr. Halek. Fine. Here are Pacific Monthly's terms, non-negotiable. {sc('M', 'person_or_agent', 'npc_claire', 50, {'emotional': 'icy_editorial_discipline -> sharp_evaluating_skepticism', 'knowledge_gained': 'roman_confessed_rio_at_10am_sunday_and_tarek_signed_rio_vouchers'}, 'Claire weighs Roman pre-elevator confession and Tarek voucher claim')}",
        "",
        "CLAIRE (V.O.)",
        f"Hannah, you're off solo byline immediately. Senior checker David Alvarez takes co-byline oversight on every paragraph touching Halek personally, and you take six months editorial probation with a published disclosure note. In exchange, I lock Dennis's first-name-only source escrow in writing right now, provided Halek's complete unredacted Rio ledger hits my server by seven-forty-five sharp. Miss a single page, and Samira takes the whole archive raw at eight-thirty. {sc('N', 'rule_or_effect', 'trg_disclosure_firewall_pact', 75, {'name': 'The Dual-Byline Firewall', 'targets': ['npc_hannah', 'npc_claire', 'npc_dennis'], 'condition': 'Hannah accepts mandatory ethics recusal on Roman personal profile and six-month co-byline probation while keeping Dennis first-name-only tape locked inside independent editorial escrow, provided Roman delivers the complete unredacted 2024 Rio ledger before 7:45 AM; if any page is scrubbed or withheld, Claire transfers the raw archive to metro reporter Samira Patel and removes Hannah from the feature.', 'exceptions': ['Does not shield Roman from full on-the-record scrutiny over March 2024 Rio', 'Suspends automatically if Tarek withdraws his 8:00 AM statement prior to verification'], 'hard_invariants': ['Claire Bennett prioritizes institutional credibility above every personal loyalty', 'Hannah refuses to let Roman buy her career by hiding his own guilt'], 'intensity_driver': '745am_raw_rio_upload_and_8am_tarek_call_armed', 'cooldown_or_timer_hours': 8.0, 'activation_status': 'active'}, 'Claire Bennett enforces a dual-byline ethics firewall binding Roman raw Rio upload to Dennis source escrow', trigger_id='trg_disclosure_firewall_pact', targets=['npc_hannah', 'npc_claire', 'npc_dennis'])}",
        "",
        "Hannah exhales evenly and taps two keys, queuing the grey USB upload bar across her screen.",
        "",
        "HANNAH",
        f"Accepted, Claire. Send the written escrow memo for Dennis now. And keep your recorder hot at eight a.m., because Tarek Haddad doesn't know you're about to hold his March fourteenth signature in your hand. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'steady_executive_nerve -> steeled_professional_acceptance', 'social_relational': 'accepts_six_month_probation_to_protect_source_and_story'}, 'Hannah accepts the real career penalty without bargaining')}",
        "",
        "CLAIRE (V.O.)",
        f"Escrow memo hits your inbox in two minutes, Hannah. Seven-forty-five on those files, Mr. Halek. And yes, I'm still calling Tarek at eight sharp to see which coach blinks first. {sc('M', 'person_or_agent', 'npc_claire', 25, {'social_relational': 'locks_745am_upload_deadline_and_keeps_8am_tarek_call_live'}, 'Claire sets strict 7:45 AM audit deadline ahead of Tarek interview')}",
    ])
    b21 = {
        "turn_metadata": {
            "beat_id": 21,
            "scene_title": "The Manhattan Line",
            "location_id": "loc_bootcamp_penthouse",
            "in_world_timestamp": "2026-10-26T07:01:00Z",
            "in_world_day_label": "Monday, Oct 26, 2026 | 7:01 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "9 minutes",
            "calendar_check": "Advances +9m monotonically from 06:52:00Z to 07:01:00Z; continuous at penthouse dining table during live speakerphone call with Manhattan.",
            "why_cut_here": "Cuts as Claire locks in the Dual-Byline Firewall (six-month probation for Hannah, written source escrow for Dennis, 7:45 AM unredacted Rio upload deadline) while keeping Tarek's 8:00 AM interview live.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants Dennis's source shield preserved and fair verification of the leak; Claire wants institutional airtightness and primary Rio records before Tarek speaks at 8:00 AM.",
                    "what_if_they_fail": "Any missing Rio voucher transfers the entire story raw to Samira Patel at 8:30 AM, burning both Hannah's byline and Dennis's protection.",
                    "why_now": "Forty-four minutes until the 7:45 AM fact-check deadline and fifty-nine minutes until Tarek's 8:00 AM call.",
                },
                "value_charge_flip": "byline survival: threatened -> salvaged ONLY at real career cost ('yes, but' with 6-month probation and co-byline oversight)",
                "active_opposition_and_clock": "44m to 7:45 AM raw Rio audit; 59m to Tarek's 8:00 AM Manhattan interview; 4h 44m to Valeria's terrace deadline.",
                "someone_behaves_badly": "Claire refuses any warmth or benefit of the doubt, immediately stripping Hannah's solo byline and putting her on six-month probation even after voluntary upfront disclosure.",
            },
            "core_problem": "IS: Institutional journalism punishes real personal entanglement even when the reporting is clean. SHOULD: Hannah and Roman accept the real penalty cleanly rather than buying off truth with charm.",
            "pressure_and_dilemma": "Transmit every damaging page of Roman's 2024 Rio ledger within forty-four minutes and let Claire test Tarek live at 8:00 AM without interference.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek's 8:00 AM press offensive is now walking straight into Claire's audit of his own March 14 voucher signature.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "active_latent",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Roman stayed silent until addressed and refused to beg for softer coverage, keeping Hannah's suspicion from spiking.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Uninvoked; real institutional stakes eclipse symbolic props.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis's first-name-only clause is formally bound into Pacific Monthly's written escrow memo.",
                },
                {
                    "trigger_id": "trg_ledger_inversion_gambit",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_gavin", "npc_dennis"],
                    "interaction_or_collision": "Roman's unredacted accounting turns Tarek's Rio weapon back toward Tarek's own 20% promoter cut.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "active_latent",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Claire noted the bribed-clerk claim but still expects primary written corroboration before noon.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Newly planted institutional rule: binds Hannah's probation and Dennis's escrow to Roman's 7:45 AM zero-redaction upload.",
                },
            ],
            "who_knows_what": {
                "npc_claire": {
                    "knows": ["Hannah stayed at Roman's penthouse Sunday night after her recorder stopped", "Roman confessed Rio on Sunday's 10 AM tape and pledged full unredacted 2024 vouchers by 7:45 AM", "Tarek allegedly co-signed March 14 Rio cash vouchers"],
                    "falsely_believes": ["Roman might still attempt to hold back one or two worst personal invoices before 7:45 AM"],
                    "hides": ["Quiet respect that Hannah led with the conflict in sentence one instead of hiding behind the camera leak"],
                    "must_not_know": ["The exact casino property name where ANX-ELV-04 sits"],
                    "nested_tom": ["Claire believes Tarek thinks she hasn't seen any independent financial records from March 2024."],
                },
                "npc_hannah": {
                    "knows": ["She lost solo byline and took six-month probation", "Dennis's first-name-only escrow memo is incoming in two minutes", "Claire is still taking Tarek's 8:00 AM call"],
                    "falsely_believes": ["Dennis is safely unaware of the morning's drama in San Jose"],
                    "hides": ["Sharp personal sting at losing her solo byline on the best feature she has written in two years"],
                    "must_not_know": ["Tarek just dropped a doxing rumor into the Velvet alumni chat to rattle Dennis"],
                    "nested_tom": ["Hannah believes Claire will catch Tarek lying within ninety seconds once the March 14 scan clears fact-check."],
                },
                "npc_tarek": {
                    "knows": ["His alumni chat rumor just landed on Dennis's phone in San Jose"],
                    "falsely_believes": ["Claire Bennett just fired Hannah off the piece at 7:00 AM"],
                    "hides": ["His signed March 14 Rio promoter vouchers"],
                    "must_not_know": ["Roman is uploading those exact vouchers to Claire's fact-check server right now"],
                    "nested_tom": ["Tarek believes Claire thinks he is the sole clean whistleblower inside Velvet."],
                },
                "npc_dennis": {
                    "knows": ["Just read Tarek's alarming alumni chat message claiming Pacific Monthly's metro desk is printing full student names and employers"],
                    "falsely_believes": ["Hannah's first-name-only promise may have just been overruled by New York"],
                    "hides": ["Surging anxiety sitting in his car outside his San Jose office parking lot"],
                    "must_not_know": ["Claire Bennett is emailing his written source escrow right this minute"],
                    "nested_tom": ["Dennis believes Roman might be trying to spin the press panic unless he hears straight from Hannah."],
                },
            },
            "cause_and_effect": "Beat 20 pre-call alignment -> Because Hannah leads with clean disclosure and Roman commits unredacted Rio receipts, Claire installs trg_disclosure_firewall_pact -> Dennis's shield is locked in writing at the steep price of Hannah's solo byline, setting up Tarek's 8:00 AM ambush.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Dramatically forgive Hannah out of admiration for her romance with Roman, or scream and fire her on the spot.",
                    "original_chosen_reaction": "Impose cold, realistic institutional penalties (co-byline oversight, six-month probation, strict 7:45 AM upload) while ruthlessly using Roman's raw records to pressure-test Tarek at 8:00 AM.",
                    "new_light_reframe": "Grounds Pacific Monthly as a real prestige publication rather than a plot convenience.",
                    "voice_fingerprint_check": "Crisp Manhattan editor economy ('non-negotiable', 'six months editorial probation', 'which coach blinks first').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Hannah absorb a six-month career scar without flinching deepens his determination not to waste what she just risked.",
                    "whole_life_pressure": "Must monitor the encrypted upload progress bar so every voucher clears before 7:45 AM.",
                    "sensory_perceptions": {
                        "sight": "Progress bar crawling green across Hannah's screen; her steady fingers resting beside the coffee mug.",
                        "hearing": "Click of Claire ending the Manhattan line; quiet morning desert wind against the glass.",
                        "touch_and_kinesthetics": "Warm ceramic handle in his hand; cool tabletop under his wrists.",
                        "smell": "Black coffee cooling slightly.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Watching a poker player accept a brutal table ruling without arguing a single word with the floor director."],
                    "emotions": {
                        "surface_emotion": "steady_unflinching_accountability",
                        "hidden_underlying_emotion": "heavy_quiet_ache_seeing_hannah_pay_a_real_professional_price_for_last_night",
                    },
                    "needs": ["Verify the 7:45 AM upload clears fact-check and prepare for Tarek's 8:00 AM call"],
                    "intentions": "Awaiting player move for the 8:00 AM convergence.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Professional pride absorbs the six-month probation cleanly because the story and Dennis both survived intact.",
                    "whole_life_pressure": "Needs to email senior checker David Alvarez her raw Sunday audio timestamps before 7:45 AM.",
                    "sensory_perceptions": {
                        "sight": "Claire's written escrow memo popping into her inbox with a soft chime.",
                        "hearing": "Low hum of the laptop fan uploading 410 megabytes of Rio PDFs.",
                        "touch_and_kinesthetics": "Cool aluminum palm rest; faint tremor of caffeine in her fingertips.",
                        "smell": "Coffee and clean morning air.",
                        "taste": "Dry roast.",
                    },
                    "triggered_memories": ["Seeing her first solo feature byline on a newsstand rack in San Francisco three years ago."],
                    "emotions": {
                        "surface_emotion": "cool_collected_resolve",
                        "hidden_underlying_emotion": "sharp_quiet_grief_over_losing_solo_byline_balanced_by_relief_for_dennis",
                    },
                    "needs": ["Verify the upload completes cleanly", "Listen closely when Claire tests Tarek at 8:00 AM"],
                    "intentions": "Download Claire's written escrow memo and keep the conference line ready for 8:00 AM.",
                    "internal_monologue": "Six months probation and a co-byline. Steep, fair, and completely survivable. Dennis's escrow memo just hit my inbox. Now let's watch Tarek Haddad walk straight into his own March fourteenth signature.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Editorial instinct shifting from suspicion toward forensic excitement over Tarek's potential perjury.",
                    "whole_life_pressure": "Morning editorial budget huddle starts at 11:30 AM Eastern.",
                    "sensory_perceptions": {
                        "sight": "Raw QuickBooks PDFs beginning to populate her Manhattan fact-check queue.",
                        "hearing": "Rain tapping steadily against Midtown glass.",
                        "touch_and_kinesthetics": "Crisp yellow legal pad beneath her pen.",
                        "smell": "Green tea and printer ink.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Catching a hedge-fund whistleblower lying about his own side account in 2019."],
                    "emotions": {
                        "surface_emotion": "clinical_control",
                        "hidden_underlying_emotion": "sharp_investigative_focus_aimed_straight_at_tarek_haddad",
                    },
                    "needs": ["Verify the March 14 voucher scan with fact-check before dialing Tarek at 8:00 AM Pacific"],
                    "intentions": "Send Hannah a muted listen-in link for the 8:00 AM call once the Rio scans clear.",
                    "internal_monologue": "He didn't redact a single wire under his own name. If that March fourteenth voucher checks out, Tarek Haddad is about to have a very short eight o'clock phone call.",
                    "offscreen_activity": "Emails Hannah the signed Dennis escrow memo and assigns senior fact-checker David Alvarez to verify the March 2024 Rio voucher signatures before 8:00 AM.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Sudden jolt of HR panic triggered by Tarek's rumor in the alumni chat.",
                    "whole_life_pressure": "Sitting in his Honda outside his San Jose office building twenty minutes before Monday standup.",
                    "sensory_perceptions": {
                        "sight": "Tarek's group-chat message glowing across his dashboard mount.",
                        "hearing": "Turn-signal clicks from commuter cars pulling into adjacent bays.",
                        "touch_and_kinesthetics": "Cool steering-wheel leather under his thumb.",
                        "smell": "Damp Bay Area morning air.",
                        "taste": "Toasted bagel.",
                    },
                    "triggered_memories": ["An engineer on his floor getting quietly sidelined after a viral LinkedIn embarrassment last spring."],
                    "emotions": {
                        "surface_emotion": "alarmed_urgent",
                        "hidden_underlying_emotion": "refusal_to_panic_before_checking_directly_with_roman_and_hannah",
                    },
                    "needs": ["Verify immediately whether his first-name-only escrow still holds"],
                    "intentions": "Call Roman's cell directly before walking into his office.",
                    "internal_monologue": "Tarek says New York metro desk took over and is printing full names. Either he's lying like he lied about Dante's fifty percent cut, or I need to hear the truth from Hannah right now.",
                    "offscreen_activity": "Sits inside his parked car in San Jose reading Tarek's alumni chat blast and dials Roman's phone directly.",
                },
            ],
        },
        "screenplay_beat": {"script": s21},
        "player_handoff": {
            "active_dilemma": "Claire Bennett locked Dennis's written escrow and imposed a six-month co-byline probation on Hannah, giving you until 7:45 AM to clear the full Rio upload before she dials Tarek Haddad at 8:00 AM.",
            "prompt": "At 8:04 AM, just as Claire patches Hannah onto a muted listen-in for Tarek's interview, Dennis calls your phone rattled by a rumor Tarek planted in the alumni chat. How do you honor your zero-coaching rule with Dennis while letting Tarek step onto his own Rio landmine?",
        },
    }
    beats.append((p21, b21))

    # =========================================================================
    # BEAT 22: Information Reversal — The Whistleblower's Invoice (8:04 AM)
    # =========================================================================
    p22 = (
        "At 8:04 AM, with the raw Rio archive verified in Manhattan and Claire's muted listen-in running on Hannah's laptop, my phone buzzes with Dennis calling panicked from San Jose over Tarek's alumni-chat doxing rumor. "
        "I don't feed Dennis a single reassuring spin line or coach how he should feel, strictly honoring our glass-wall rule. I put Dennis on clear speaker, keep my mouth shut on his consent, and slide Devon's five-hundred-dollar Zelle timestamp note across the table beside Hannah's keyboard: "
        "\"Dennis, I'm putting Hannah straight on the line without saying a word for her. Check your email for the written escrow memo from Pacific Monthly's senior editor, and decide for yourself whether Tarek's group-chat rumor is worth a dime. "
        "Hannah, talk to Dennis directly while Claire finishes her eight o'clock call.\""
    )
    s22 = "\n".join([
        "INT. BOOTCAMP PENTHOUSE - MORNING",
        "",
        "Sunlight hits the marble counter. Two voices run in parallel: HANNAH monitors Claire's muted Manhattan conference feed on her laptop while Roman answers DENNIS (V.O.) on his phone.",
        "",
        "DENNIS (V.O.)",
        "Roman, Tarek just blasted the whole alumni thread saying Pacific Monthly fired Hannah and metro desk is printing our full names and employers! Tell me straight, did New York blow up our deal?",
        "",
        "Roman slides Devon's $500 Zelle timestamp note beside Hannah's laptop without speaking over the call.",
        "",
        "ROMAN",
        f"Dennis, I'm putting Hannah straight on the line without saying a word for her. Check your email for the written escrow memo from Pacific Monthly's senior editor, and decide for yourself whether Tarek's group-chat rumor is worth a dime. Hannah, talk to Dennis directly while Claire finishes her eight o'clock call. {sc('N', 'rule_or_effect', 'trg_consent_alias_protocol', 25, {'activation_status': 'active -> firing', 'intensity_level': 'zero_coaching_clause_honored_under_live_panic'}, 'Roman refuses to coach Dennis and hands direct verification straight to Hannah', trigger_id='trg_consent_alias_protocol', targets=['npc_hannah', 'npc_dennis', 'npc_valeria'])}",
        "",
        "Hannah shifts Roman's phone to her left ear while keeping her right eye locked on the Manhattan waveform.",
        "",
        "HANNAH",
        f"Dennis, it's Hannah. Tarek is lying to scare you into pulling consent. Check your inbox right now: Claire Bennett signed a binding first-name-only source escrow memo at seven-oh-four. Zero employer, zero San Jose details, locked even under co-byline review. If you still want out, say the word and I delete your track right now. {sc('M', 'person_or_agent', 'npc_dennis', 50, {'emotional': 'alarmed_urgent -> grounded_relieved_trust', 'knowledge_gained': 'pacific_monthly_issued_written_first_name_escrow_memo'}, 'Dennis verifies written source escrow directly with Hannah')}",
        "",
        "DENNIS (V.O.)",
        "Wait... yeah, I see the PDF from Claire Bennett right here. Okay. Keep my tape in, Hannah. And Roman, thanks for not bullshitting me when I panicked. Gotta walk into standup.",
        "",
        "Dennis clicks off cleanly. Instantly, TAREK (V.O.) bursts loud across Hannah's laptop speaker from Manhattan.",
        "",
        "TAREK (V.O.)",
        "Like I told you, Ms. Bennett, I'm the guy who finally got sick of watching Roman rig booths at the Rio and run games on lonely engineers. I want zero part of his fraud.",
        "",
        "CLAIRE (V.O.)",
        f"That's a very clean story, Mr. Haddad. Which makes it awkward that I'm holding a verified March fourteenth, twenty twenty-four Rio cash voucher for two thousand four hundred dollars to a club runner, countersigned in blue ink by Tarek Haddad for a twenty percent partner draw. Want to explain that signature on the record, or should we discuss Apex Hospitality Scottsdale paying five hundred dollars via Zelle for a casino elevator still last night? {sc('N', 'rule_or_effect', 'trg_disclosure_firewall_pact', 50, {'activation_status': 'active -> firing', 'intensity_level': 'tarek_whistleblower_cover_shattered_live_on_tape'}, 'Claire confronts Tarek live with his verified March 14 voucher signature and bribery query', trigger_id='trg_disclosure_firewall_pact', targets=['npc_hannah', 'npc_claire', 'npc_dennis'])}",
        "",
        "Static crackles for two lethal seconds. Tarek's slick cadence breaks into ragged fury.",
        "",
        "TAREK (V.O.)",
        f"Roman fed you doctored scans! That whole thing is a setup between him and your compromised little writer! Ask Valeria Cruz at the Mirage terrace at noon who owns this town, lady, because I'm done giving you free quotes! {sc('M', 'person_or_agent', 'npc_tarek', 75, {'emotional': 'scorched_earth_counterattack -> cornered_explosive_panic', 'knowledge_gained': 'claire_bennett_holds_march_14_signed_voucher_and_knows_apex_hospitality_zelle'}, 'Tarek whistleblower cover collapses on live Manhattan tape')}",
        "",
        "The line slams dead. Hannah taps mute off and sets her mug down softly, eyes dark and alert.",
        "",
        "HANNAH",
        f"He just hung up on Pacific Monthly's senior editor and dropped Valeria's name on tape, Roman. Three hours and thirty-eight minutes until noon on the Mirage terrace, and Tarek is going to walk onto that patio with nothing left to lose. {sc('N', 'rule_or_effect', 'trg_status_mirror', 50, {'activation_status': 'active -> firing', 'intensity_level': 'tarek_brand_collapsed_heading_into_noon_strip_showdown'}, 'Tarek brand retaliation implodes on tape pushing him toward noon confrontation', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
    ])
    b22 = {
        "turn_metadata": {
            "beat_id": 22,
            "scene_title": "The Whistleblower's Invoice",
            "location_id": "loc_bootcamp_penthouse",
            "in_world_timestamp": "2026-10-26T08:04:00Z",
            "in_world_day_label": "Monday, Oct 26, 2026 | 8:04 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 3 minutes",
            "calendar_check": "Advances +1h 03m monotonically from 07:01:00Z to 08:04:00Z; continuous inside penthouse as 7:45 AM upload cleared and 8:00 AM Manhattan interview reached climax.",
            "why_cut_here": "Cuts right as Tarek slams the phone dead on Claire Bennett after accidentally shouting Valeria Cruz's name on Pacific Monthly's tape, priming the Monday noon Mirage terrace showdown.",
            "dramaturgy_pulse": {
                "beat_function": "information_reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dennis wants confirmation his name isn't burned; Tarek wants hero-whistleblower immunity from Claire; Claire wants the truth on tape.",
                    "what_if_they_fail": "If Roman coaches Dennis, trg_consent_alias_protocol voids instantly; if Tarek's cover survives, Roman eats Rio alone.",
                    "why_now": "Both phone lines peak simultaneously at 8:04 AM.",
                },
                "value_charge_flip": "Tarek's whistleblower offensive: dominant -> detonated live on tape, YET Tarek just spoke Valeria's name into Claire's microphone!",
                "active_opposition_and_clock": "3h 38m until Monday noon Strip showdown; Valeria's casino now directly named on Claire's raw recording; Tarek cornered and volatile.",
                "someone_behaves_badly": "Tarek tried to spook Dennis via alumni-chat disinformation and explodes into personal insults on Claire's recorded line when caught.",
            },
            "core_problem": "IS: Tarek's press offensive just imploded, but his parting shout put Valeria Cruz and the Mirage terrace straight onto Claire Bennett's recorder. SHOULD: Roman and Hannah must navigate the noon terrace collision before Dante and Tarek drag Valeria's floor into print.",
            "pressure_and_dilemma": "Walk onto the Mirage terrace at 11:42 AM facing Valeria's lifetime trespass notice, Dante Morales's cold self-preservation, and a cornered Tarek.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek's rumor campaign fails to rattle Dennis once Dennis sees the written escrow, and Tarek's tough-honesty facade shatters on tape.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "active_latent",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Roman passed the zero-coaching test cleanly under live stress, keeping Hannah's trust steady.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Uninvoked while operational crisis runs live.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Zero-coaching scope exception strictly honored; Dennis stays voluntarily on record, while Tarek's parting shout threatens Valeria's anonymity clause.",
                },
                {
                    "trigger_id": "trg_ledger_inversion_gambit",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_gavin", "npc_dennis"],
                    "interaction_or_collision": "Tarek's hard invariant fires: caught with his own signed Rio voucher, he screams setup rather than admit guilt.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "firing",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Claire now knows about the $500 Apex Hospitality Scottsdale Zelle and heard Valeria's name on tape; Valeria's noon decision is now make-or-break.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Roman met the 7:45 AM raw upload condition in full, locking Dennis's escrow and arming Claire for Tarek's call.",
                },
            ],
            "who_knows_what": {
                "npc_tarek": {
                    "knows": ["Claire Bennett holds his March 14, 2024 signed Rio cash voucher", "Claire already knows about the $500 Apex Hospitality Scottsdale Zelle", "Valeria summoned Dante and him to the Mirage terrace before noon"],
                    "falsely_believes": ["Dante Morales will stand beside him on the terrace and deny the burner payment together"],
                    "hides": ["Panic over potential Clark County wire-fraud fallout and thirty unsold binders in his trunk"],
                    "must_not_know": ["Dante is already planning to throw Tarek under the bus the second Valeria mentions prosecutors"],
                    "nested_tom": ["Tarek believes Roman forged or cherry-picked the Rio ledger to save Hannah's byline."],
                },
                "npc_dennis": {
                    "knows": ["Pacific Monthly's Claire Bennett issued his written first-name-only escrow memo", "Tarek lied in the alumni chat"],
                    "falsely_believes": ["The main storm is now completely over for Roman and Hannah"],
                    "hides": ["Genuine gratitude that Roman never tried to script his reaction"],
                    "must_not_know": ["About the noon Mirage terrace confrontation with Dante and Valeria"],
                    "nested_tom": ["Dennis believes Hannah genuinely kept her diner word."],
                },
                "npc_hannah": {
                    "knows": ["Tarek hung up on Claire after shouting Valeria Cruz's name on tape", "Dennis confirmed he stays on record", "Valeria's noon terrace deadline is 3h 38m away"],
                    "falsely_believes": ["Valeria might fold smoothly once she hears Tarek named her on Claire's tape"],
                    "hides": ["Sharp focus knowing Claire will demand either Valeria's redacted breach memo or print the casino name"],
                    "must_not_know": ["That Tarek is already calling a Clark County civil lawyer as backup if noon goes sideways"],
                    "nested_tom": ["Hannah believes Dante will betray Tarek the second real felony risk hits the table."],
                },
                "npc_valeria": {
                    "knows": ["Summoned Dante Morales and Tarek Haddad to the Mirage terrace at 11:45 AM", "Has Roman's drafted lifetime trespass notice ready in her compliance folder"],
                    "falsely_believes": ["Her name has not yet crossed Claire Bennett's tape in New York"],
                    "hides": ["Tight-wired preparation for both noon and Tuesday's compliance review"],
                    "must_not_know": ["Tarek just shouted 'Valeria Cruz at the Mirage terrace' onto Claire Bennett's recorded line"],
                    "nested_tom": ["Valeria believes she holds all the leverage walking into 11:45 AM."],
                },
            },
            "cause_and_effect": "Beat 21 Dual-Byline Firewall -> Because Roman cleared the 7:45 AM unredacted upload and respected Dennis's zero-coaching boundary, Dennis confirms consent and Claire shatters Tarek's whistleblower story live -> Tarek blurts Valeria Cruz's name onto tape before slamming down the line, converging every player on the Mirage terrace before Monday noon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Deliver an inspirational speech thanking Roman for changing his life.",
                    "original_chosen_reaction": "Check the PDF directly, verify the terms like a pragmatic engineer, thank Roman briefly for not bullshitting him, and hang up because his Monday standup starts in two minutes.",
                    "new_light_reframe": "Keeps Dennis grounded in his real ordinary life outside Vegas drama.",
                    "voice_fingerprint_check": "Concise engineer realism ('I see the PDF right here', 'gotta walk into standup').",
                },
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Break down crying and admit he stole the list because he was jealous of Roman.",
                    "original_chosen_reaction": "Honor his hard invariant by screaming setup, attacking Hannah's ethics, accidentally dropping Valeria's name on tape, and slamming the line dead.",
                    "new_light_reframe": "Makes Tarek genuinely dangerous and self-destructive at the exact same moment.",
                    "voice_fingerprint_check": "Combative hustler deflection ('doctored scans', 'compromised little writer', 'who owns this town').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Stepping back and letting Dennis decide without a word of spin feels cleaner than any room he ever closed.",
                    "whole_life_pressure": "Penthouse checkout and lease-termination paperwork still need signing after noon.",
                    "sensory_perceptions": {
                        "sight": "Red end-call icon flashing on Hannah's laptop; pale blue sky above the Mirage Annex tower across the Strip.",
                        "hearing": "Sharp dial-tone silence after Tarek hangs up.",
                        "touch_and_kinesthetics": "Phone resting cool against the glass table.",
                        "smell": "Fresh morning air from the cracked terrace slider.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["The first time he watched Tarek double down on a busted poker bluff in Reno instead of folding."],
                    "emotions": {
                        "surface_emotion": "cool_forensic_clarity",
                        "hidden_underlying_emotion": "quiet_pride_in_dennis_standing_steady_in_san_jose",
                    },
                    "needs": ["Prepare for the 11:42 AM Mirage terrace confrontation with Valeria, Dante, and Tarek"],
                    "intentions": "Awaiting player move for the Monday noon Strip showdown.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Journalist composure locking tight as Tarek's outburst raises the stakes on Valeria's noon memo.",
                    "whole_life_pressure": "Her 3:15 PM flight check-in reminder just pinged on her phone.",
                    "sensory_perceptions": {
                        "sight": "Waveform stopping dead on her laptop screen; Roman's calm silhouette against the morning glass.",
                        "hearing": "City traffic humming thirty floors below.",
                        "touch_and_kinesthetics": "Ceramic warmth fading from her mug.",
                        "smell": "Coffee and desert sun warming the glass.",
                        "taste": "Bitter espresso finish.",
                    },
                    "triggered_memories": ["Walking into a county board hearing knowing the loudest man in the room already incriminated himself."],
                    "emotions": {
                        "surface_emotion": "razor_alert_calm",
                        "hidden_underlying_emotion": "relieved_warmth_watching_dennis_trust_the_written_word",
                    },
                    "needs": ["Secure Valeria's redacted breach memo at 11:45 AM so Claire has primary paper proof on Dante without burning the casino unnecessarily"],
                    "intentions": "Draft the conditional casino-anonymity paragraph on her tablet before heading down to the Mirage terrace.",
                    "internal_monologue": "Tarek just handed Claire his own rope and shouted Valeria's name on the way down. If Valeria tries to bluff us on that terrace at eleven-forty-five, she's going to find out how fast New York verifies a console stamp.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Cornered ego refusing to concede an inch even as his financial floor gives way.",
                    "whole_life_pressure": "Three hours until motel checkout and thirty unsold binders weighing down his trunk.",
                    "sensory_perceptions": {
                        "sight": "Cracked burner phone lying on the cheap motel bedspread.",
                        "hearing": "Air conditioner rattling against the window frame.",
                        "touch_and_kinesthetics": "Sweat cooling along his collar.",
                        "smell": "Stale motel air.",
                        "taste": "Sour coffee.",
                    },
                    "triggered_memories": ["Roman signing the Velvet LLC operating agreement in 2023 while Tarek took the twenty percent junior line."],
                    "emotions": {
                        "surface_emotion": "furious_defiance",
                        "hidden_underlying_emotion": "cold_dread_that_dante_wont_cover_the_zelle_trail",
                    },
                    "needs": ["Confront Dante before noon and prepare a legal fallback against Roman's Velvet operating account"],
                    "intentions": "Call a Clark County business-dispute attorney on the drive over to ask about freezing Velvet's LLC account, then meet Valeria and Dante on the terrace.",
                    "internal_monologue": "Roman wants to play saint after pocketing eighty percent for three years. Fine. If Valeria sides with him at noon, I'll freeze every dollar sitting in Velvet's bank account before tonight.",
                    "offscreen_activity": "Checks out of his motel early, leaves a frantic voicemail for a Clark County civil-litigation attorney regarding a Velvet Bootcamp LLC partnership dispute, and drives toward the Mirage terrace.",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Steel-nerved preparation for noon, convinced she holds the upper hand over all three men.",
                    "whole_life_pressure": "Legal counsel asked for her Annex incident summary by 2:00 PM Monday.",
                    "sensory_perceptions": {
                        "sight": "Two folders stacked cleanly on her desk: Roman's lifetime trespass notice and Devon's redacted termination memo.",
                        "hearing": "Housekeeping carts rolling softly outside her office.",
                        "touch_and_kinesthetics": "Crisp charcoal blazer buttoned smoothly.",
                        "smell": "Fresh espresso.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Banning a loud Los Angeles promoter from three Strip properties in twenty minutes flat."],
                    "emotions": {
                        "surface_emotion": "ice_cold_executive_readiness",
                        "hidden_underlying_emotion": "tight_unease_about_what_hannah_told_new_york_at_7am",
                    },
                    "needs": ["Force Dante off property permanently and keep her casino invisible in Pacific Monthly"],
                    "intentions": "Reserve a quiet corner cabana on the Mirage terrace for 11:40 AM.",
                    "internal_monologue": "Two folders. One buries Dante quietly, one bans Roman for life. By twelve o'clock somebody is signing my terms.",
                    "offscreen_activity": "Prints both Roman's lifetime trespass notice and a redacted HR termination memo for Devon Reyes, then reserves the corner VIP cabana on the Mirage terrace for 11:40 AM.",
                },
            ],
        },
        "screenplay_beat": {"script": s22},
        "player_handoff": {
            "active_dilemma": "Tarek's 8:00 AM whistleblower gambit just imploded on Claire Bennett's tape, but he shouted Valeria Cruz's name before hanging up—setting up an explosive Monday noon convergence on the Mirage terrace with Valeria, Dante Morales, and Tarek.",
            "prompt": "Time-skip to Monday 11:42 AM on the Mirage VIP terrace cabana eighteen minutes before Valeria's Strip ban deadline: how do you pit Dante's self-preservation against Tarek and give Valeria a clean off-ramp for her redacted breach memo?",
        },
    }
    beats.append((p22, b22))

    # =========================================================================
    # BEAT 23: Crisis — Eighteen Minutes to Noon (TIME-SKIP #2: Monday Noon Showdown)
    # =========================================================================
    p23 = (
        "Time-skip three hours and thirty-eight minutes to Monday 11:42 AM at the sunlit Mirage terrace cabana overlooking the Strip pool deck. "
        "Valeria sits behind a white marble table with my lifetime trespass notice on her left and her compliance folder on her right; Dante Morales leans smooth in sunglasses ten yards away near the glass bar while Tarek paces beside the stone rail. "
        "I walk straight to the marble table beside Hannah without glancing at the trespass notice and drop Claire's fact-check verification beside Devon's five-hundred-dollar Zelle timestamp: "
        "\"Eighteen minutes to noon, Valeria, and Tarek already shouted your full name onto Pacific Monthly's recorded line at eight-oh-six. "
        "Banning me doesn't erase Apex Hospitality Scottsdale paying your night clerk five hundred dollars for stolen security footage. "
        "Give Hannah the redacted termination memo targeting Dante's shell entity alone so your casino stays invisible in New York. And Dante, before Valeria hands that Zelle hash to gaming enforcement, tell Tarek right here whose idea the elevator still really was.\""
    )
    s23 = "\n".join([
        "EXT. MIRAGE TERRACE CABANA - DAY",
        "",
        "Bright Vegas noon glare cuts across white marble and blue pool water. VALERIA sits crisp in a charcoal suit behind two folders: Roman's trespass notice and a sealed HR packet. DANTE MORALES (38) leans smoothly near the glass bar; TAREK paces tight beside the rail. HANNAH stands calmly beside Roman, Pacific Monthly lanyard visible, tablet glowing.",
        "",
        "Roman places Claire's verification header beside Devon's Zelle timestamp note directly across Valeria's marble table.",
        "",
        "ROMAN",
        f"Eighteen minutes to noon, Valeria, and Tarek already shouted your full name onto Pacific Monthly's recorded line at eight-oh-six. Banning me doesn't erase Apex Hospitality Scottsdale paying your night clerk five hundred dollars for stolen security footage. Give Hannah the redacted termination memo targeting Dante's shell entity alone so your casino stays invisible in New York. And Dante, before Valeria hands that Zelle hash to gaming enforcement, tell Tarek right here whose idea the elevator still really was. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'mirage_terrace_cabana'}, 'Roman triggers four-way convergence eighteen minutes before Monday noon')}",
        "",
        "Valeria's gaze slices straight from Roman's printout over to Tarek by the stone rail.",
        "",
        "VALERIA",
        f"You put my full name on a Manhattan magazine tape at eight a.m., Tarek? After I kept security out of your mess all weekend? {sc('M', 'person_or_agent', 'npc_valeria', 50, {'emotional': 'ice_cold_executive_readiness -> lethal_controlled_fury', 'knowledge_gained': 'tarek_shouted_valeria_name_onto_pacific_monthly_tape'}, 'Valeria learns Tarek burned her name onto Claire Bennett recorded line')}",
        "",
        "Dante removes his mirrored sunglasses slowly and steps up to the marble edge with an easy, bloodless promoter smile.",
        "",
        "DANTE",
        f"Hold everything, Valeria. Let's keep business clean. I had zero part in any Rio Dropbox leak and zero beef with Pacific Monthly. Tarek called my phone Saturday night begging for a favor because Roman was cutting him out. If an independent runner sent five hundred bucks to a clerk, that was Tarek's errand, not Apex Hospitality. {sc('M', 'person_or_agent', 'npc_dante', 50, {'emotional': 'breezy_arrogance -> cold_self_preserving_betrayal', 'social_relational': 'cuts_tarek_loose_publicly_to_shield_scottsdale_shell'}, 'Dante immediately throws Tarek under the bus to protect his own promoter shell')}",
        "",
        "Tarek wheels around from the marble rail, color draining from his cheeks as his voice cracks sharp across the patio.",
        "",
        "TAREK",
        f"My errand?! You used your own Scottsdale shell card to rent Suite fourteen-oh-eight, Dante, and you texted me from your burner at ten-fifteen bragging you bought the Annex desk for five bills! Now you're standing here acting like you don't know my name?! {sc('N', 'rule_or_effect', 'trg_surveillance_chain_gambit', 50, {'activation_status': 'active -> firing', 'intensity_level': 'dante_and_tarek_incriminate_each_other_live_before_valeria_and_hannah'}, 'Dante betrayal provokes Tarek into exposing the Suite 1408 shell card and burner text aloud', trigger_id='trg_surveillance_chain_gambit', targets=['npc_valeria', 'npc_hannah', 'npc_tarek'])}",
        "",
        "Hannah lifts her tablet two inches, holding her expression completely level.",
        "",
        "HANNAH",
        f"Thank you both. That's on the record. Valeria, it's eleven-fifty-four. You just heard Dante's Scottsdale shell tied straight to a bribed casino clerk in front of four witnesses. Hand me the redacted HR termination memo naming only the outside bribery entity, and your lounge never appears in Pacific Monthly. Hold it past noon, and Claire runs the Annex camera code plus Tarek's eight a.m. quote. {sc('N', 'rule_or_effect', 'trg_consent_alias_protocol', 50, {'activation_status': 'active -> firing', 'intensity_level': 'final_six_minute_ultimatum_on_casino_anonymity'}, 'Hannah enforces the final six-minute deadline on Valeria casino anonymity terms', trigger_id='trg_consent_alias_protocol', targets=['npc_hannah', 'npc_dennis', 'npc_valeria'])}",
        "",
        "Valeria taps her silver pen once against Roman's lifetime trespass notice, staring hard at Dante's suddenly stiff shoulders, then straight back at Roman.",
        "",
        "VALERIA",
        f"Six minutes left, gentlemen. Dante, your lawyers are getting a permanent Strip exclusion notice before two p.m. And Roman, before I slide a single sheet across this marble, look at your ex-partner standing right there and tell me what you're doing about the rest of Velvet. {sc('M', 'person_or_agent', 'npc_valeria', 25, {'social_relational': 'pivots_permanent_exclusion_onto_dante_while_testing_roman_final_move'}, 'Valeria turns her full exclusion machinery onto Dante and tests Roman closure with Tarek')}",
    ])
    b23 = {
        "turn_metadata": {
            "beat_id": 23,
            "scene_title": "Eighteen Minutes to Noon",
            "location_id": "loc_mirage_terrace_cabana",
            "in_world_timestamp": "2026-10-26T11:42:00Z",
            "in_world_day_label": "Monday, Oct 26, 2026 | 11:42 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 38 minutes",
            "calendar_check": "TIME-SKIP #2: Advances +3h 38m monotonically from 08:04:00Z to 11:42:00Z (Monday Oct 26, 18 minutes before Valeria's noon deadline); moved to sunlit Mirage terrace cabana.",
            "why_cut_here": "Cuts at 11:54 AM with six minutes to noon: Dante just betrayed Tarek, Tarek just incriminated Dante's shell card on Hannah's record, and Valeria turns her exclusion notice onto Dante while demanding Roman's final move toward Tarek.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman and Hannah want Valeria's redacted breach memo before noon; Valeria wants her casino off page one and Dante crushed; Dante wants to escape felony exposure by sacrificing Tarek.",
                    "what_if_they_fail": "At 12:00 PM Claire runs the casino camera code, triggering Valeria's three-property Strip ban and permanent compliance war.",
                    "why_now": "Six minutes left before Monday noon.",
                },
                "value_charge_flip": "Dante-Tarek alliance: united -> cannibalized live on marble while Valeria pivots onto Dante",
                "active_opposition_and_clock": "6 minutes until Monday noon deadline; Tarek cornered and furious; Valeria still holding both folders.",
                "someone_behaves_badly": "Dante smoothly cuts Tarek's throat in front of four witnesses with a club-promoter smile, claiming the $500 Zelle was Tarek's private errand.",
            },
            "core_problem": "IS: Transactional Vegas allies instantly devour each other the second real liability lands on the table. SHOULD: Roman must close the circle with Tarek and Valeria cleanly without sinking to triumphalist humiliation.",
            "pressure_and_dilemma": "Offer Tarek an unsentimental off-ramp and surrender Roman's own VIP Strip privileges voluntarily so Valeria releases the redacted memo cleanly before noon.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek's transactional Vegas worldview collapses right in front of him as Dante demonstrates how transactional loyalty actually ends.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "active_latent",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Roman uses zero personal flattery or fake sympathy; Hannah watches how he closes with both Valeria and Tarek.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Public terrace confrontation; ring remains untouched upstairs.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Hannah invokes the exact noon deadline tying Valeria's casino anonymity to delivery of the redacted breach memo.",
                },
                {
                    "trigger_id": "trg_ledger_inversion_gambit",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_gavin", "npc_dennis"],
                    "interaction_or_collision": "Suite 1408 shell-card scheme is exposed aloud by Tarek himself in fury at Dante.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "firing",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Scope exception nearly triggers as Dante tries to flip first, forcing Valeria to choose between banning Roman or executing Dante's exclusion.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Claire awaits primary paper corroboration of the third-party bribery before final co-byline draft sign-off.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Tarek shouted her name on Claire Bennett's 8 AM tape", "Dante used Apex Hospitality Scottsdale for both Suite 1408 and the $500 clerk bribe", "Hannah will shield the casino if she hands over the redacted termination memo before noon"],
                    "falsely_believes": ["Dante will slink quietly off the Strip after receiving a permanent exclusion notice"],
                    "hides": ["Quiet grim satisfaction watching Dante's smooth mask crack"],
                    "must_not_know": ["Dante plans to retaliate off-Strip by selling Tarek's mirrored alumni CSV to a Miami syndicate"],
                    "nested_tom": ["Valeria believes Roman is finally done playing the Strip game for good."],
                },
                "npc_dante": {
                    "knows": ["Valeria is issuing a permanent Strip exclusion notice before 2 PM", "Tarek just incriminated his Scottsdale shell on Hannah's record"],
                    "falsely_believes": ["He can still monetize the mirrored Velvet alumni CSV off-Strip to cover his losses"],
                    "hides": ["Cold vindictive calculation to dump the alumni list to Miami buyers tonight"],
                    "must_not_know": ["Valeria already has Devon's Zelle screenshots ready for gaming counsel if he crosses her again"],
                    "nested_tom": ["Dante believes Tarek is finished and irrelevant."],
                },
                "npc_tarek": {
                    "knows": ["Dante just betrayed him publicly", "His 8 AM call and Suite 1408 coup are both dead"],
                    "falsely_believes": ["He can still cripple Roman financially by filing a Velvet LLC partnership freeze before tonight"],
                    "hides": ["He already retained a Clark County civil attorney on the drive over"],
                    "must_not_know": ["His own October 21 Apex Social LLC filing date will expose perjury inside his upcoming civil affidavit"],
                    "nested_tom": ["Tarek believes Roman thinks the war ends when he walks off this terrace."],
                },
                "npc_hannah": {
                    "knows": ["Dante and Tarek just incriminated each other on the record", "Six minutes remain until noon"],
                    "falsely_believes": ["Once Valeria hands over the redacted memo, the Vegas legal mess is largely resolved"],
                    "hides": ["A brief flash of pity for how hollow Dante and Tarek look in bright noon daylight"],
                    "must_not_know": ["Tarek already contacted a Clark County civil lawyer to freeze Velvet's escrow account tonight"],
                    "nested_tom": ["Hannah believes Valeria will hand over the redacted memo at 11:59 AM."],
                },
            },
            "cause_and_effect": "Beat 22 Manhattan blowup -> Because Roman drops Claire's verification and the Zelle proof in front of all four players, Dante immediately betrays Tarek and Tarek blurts out the shell-card trail -> Valeria pivots permanent exclusion onto Dante with six minutes left before noon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dante",
                    "obvious_cliche_reaction": "Threaten violence or scream in rage like a movie mobster.",
                    "original_chosen_reaction": "Remove his sunglasses with club-promoter smoothness and calmly deny everything while shoving Tarek straight into the bus.",
                    "new_light_reframe": "Exposes the true cold geometry of Vegas transactional loyalty.",
                    "voice_fingerprint_check": "Sleek promoter deflection ('keep business clean', 'independent runner', 'Tarek's errand').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Dante drop Tarek in ten flat seconds strips away the last shred of nostalgia Roman ever carried for Vegas status.",
                    "whole_life_pressure": "Six minutes to noon; penthouse lease exit waiting upstairs.",
                    "sensory_perceptions": {
                        "sight": "Harsh noon sunlight glittering off blue pool water; Dante's stiff shoulders; Tarek's pale face beside the rail.",
                        "hearing": "Distant splash from the pool deck below; Hannah's tablet tapping lightly.",
                        "touch_and_kinesthetics": "Warm desert sun across his collar; cool marble edge near his knuckles.",
                        "smell": "Chlorine, sunscreen, sharp desert heat.",
                        "taste": "Dry warmth.",
                    },
                    "triggered_memories": ["Standing on a Strip terrace three years ago believing the VIP rope meant you had finally arrived."],
                    "emotions": {
                        "surface_emotion": "unsentimental_clarity",
                        "hidden_underlying_emotion": "hollow_sadness_seeing_tarek_learn_too_late_what_dante_is_worth",
                    },
                    "needs": ["Close Velvet cleanly with Tarek and let Valeria release the redacted memo without triumphalism"],
                    "intentions": "Awaiting player move for the final two minutes to noon.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Cold professional precision overrides every impulse once she confirms Dante is the real threat to her floor.",
                    "whole_life_pressure": "2:00 PM legal-counsel deadline for her Annex incident report.",
                    "sensory_perceptions": {
                        "sight": "Two manila folders resting under her fingers; Dante tightening his grip on his sunglasses.",
                        "hearing": "Tarek shouting about Suite 1408 across the open cabana.",
                        "touch_and_kinesthetics": "Cool silver barrel of her pen.",
                        "smell": "Sun-warmed marble and pool chlorine.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Watching two VIP whales turn on each other over a twenty-grand marker in 2024."],
                    "emotions": {
                        "surface_emotion": "razor_executive_control",
                        "hidden_underlying_emotion": "quiet_respect_that_roman_didnt_try_to_bargain_for_his_own_vip_privileges",
                    },
                    "needs": ["Get Dante off her property, verify Roman is truly exiting the Strip, and protect her lounge's anonymity"],
                    "intentions": "Release the redacted HR memo at 11:59 AM once Roman states his final line.",
                    "internal_monologue": "Dante's done on this Strip by two o'clock. Now let's hear Roman finish burying Velvet cleanly so I can close this folder and survive Tuesday.",
                },
                {
                    "character_id": "npc_dante",
                    "entity_type": "human",
                    "unconscious_effects": "Pure survival reflex cutting every burning tie in seconds.",
                    "whole_life_pressure": "Three casino table markers coming due Friday.",
                    "sensory_perceptions": {
                        "sight": "Valeria's merciless glare; Hannah's glowing press tablet.",
                        "hearing": "Tarek losing his composure three yards away.",
                        "touch_and_kinesthetics": "Warm metal temples of his sunglasses folded in his fist.",
                        "smell": "Poolside citrus and desert heat.",
                        "taste": "Acidic bitterness.",
                    },
                    "triggered_memories": ["Closing a shell LLC overnight in Scottsdale before a state audit."],
                    "emotions": {
                        "surface_emotion": "polished_detachment",
                        "hidden_underlying_emotion": "vicious_spite_already_planning_how_to_monetize_the_mirrored_alumni_list_off_strip",
                    },
                    "needs": ["Walk off the Mirage terrace without talking to gaming enforcement"],
                    "intentions": "Step back toward the valet elevator the second Valeria finishes speaking and call a Miami buyer for Tarek's mirrored alumni CSV.",
                    "internal_monologue": "Permanent exclusion at Mirage. Fine. I still have Tarek's mirrored alumni CSV on my laptop, and Miami pays fifteen grand cash for warm credit-card leads.",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Humiliation colliding straight into his hard invariant: he will burn everything down before admitting weakness.",
                    "whole_life_pressure": "Clark County civil lawyer awaiting his green light to file an emergency Velvet account freeze.",
                    "sensory_perceptions": {
                        "sight": "Dante's cold half-smile; Roman standing calm beside Hannah.",
                        "hearing": "His own ragged breathing against the pool deck chatter.",
                        "touch_and_kinesthetics": "Hot stone rail under his palm.",
                        "smell": "Hot concrete and sunscreen.",
                        "taste": "Bitter bile.",
                    },
                    "triggered_memories": ["Shaking hands with Dante at the valet stand Friday night thinking he finally had an equal partner."],
                    "emotions": {
                        "surface_emotion": "blistering_betrayal_rage",
                        "hidden_underlying_emotion": "crushing_isolation_realizing_nobody_in_vegas_stands_behind_him",
                    },
                    "needs": ["Refuse to beg or concede in front of Roman and Hannah"],
                    "intentions": "Reject whatever off-ramp Roman offers and greenlight his attorney's civil freeze filing the minute he reaches his car.",
                    "internal_monologue": "Dante just sold me out in ten seconds flat. Let Roman play noble all he wants on this terrace. By tonight his bank account is frozen solid.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Every journalist instinct locked on securing Valeria's written memo before 12:00 PM.",
                    "whole_life_pressure": "Boarding for her 3:15 PM San Francisco flight opens in less than three hours.",
                    "sensory_perceptions": {
                        "sight": "Valeria's hand resting over the sealed HR packet; Roman standing utterly still beside her.",
                        "hearing": "Dante's quiet retreat half a pace toward the glass bar.",
                        "touch_and_kinesthetics": "Warm aluminum tablet case under her fingers.",
                        "smell": "Clean desert heat and chlorine.",
                        "taste": "Mineral water.",
                    },
                    "triggered_memories": ["Closing her notebook after a tense city-hall vote realizing the real aftermath always begins after the cameras leave."],
                    "emotions": {
                        "surface_emotion": "crisp_investigative_command",
                        "hidden_underlying_emotion": "quiet_reluctance_at_the_thought_of_boarding_a_315pm_plane_away_from_roman",
                    },
                    "needs": ["Walk off the terrace with Valeria's redacted memo cleanly in hand"],
                    "intentions": "Hold her ground until 11:59 AM without letting anyone blur the line.",
                    "internal_monologue": "Both men just walked right onto my tape. One signature from Valeria and Claire has everything she needs to lock the bribery sidebar cleanly.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s23},
        "player_handoff": {
            "active_dilemma": "With six minutes left until Monday noon, Dante just betrayed Tarek live on Hannah's record and Valeria is turning permanent exclusion onto Dante while demanding to hear how you are closing Velvet with Tarek.",
            "prompt": "With two minutes left before noon, what final offer do you place in front of Tarek and Valeria on the marble table without gloating or bargaining for your old VIP life?",
        },
    }
    beats.append((p23, b23))

    # =========================================================================
    # BEAT 24: Climax — Noon on the Marble (Mirage Terrace Cabana)
    # =========================================================================
    p24 = (
        "At 11:58 AM with two minutes left until noon, I refuse to gloat over Tarek or bargain for a single VIP privilege from Valeria. "
        "I look straight at Tarek first, then drop my velvet VIP host card calmly onto Valeria's unsigned trespass notice: "
        "\"Tarek, Dante just showed you what transactional loyalty buys when the bill comes due. "
        "Delete the mirrored alumni CSV, sign a clean dissolution release for Velvet Bootcamp LLC, and neither of us wastes a dollar dragging the other through Clark County court. "
        "And Valeria, save the ink on your trespass notice. There's my VIP host card. I'm done renting Strip rooms for theater anyway. Slide Hannah the redacted memo before noon, keep your lounge off page one, and we're settled for good.\""
    )
    s24 = "\n".join([
        "EXT. MIRAGE TERRACE CABANA - DAY",
        "",
        "Two minutes to noon. Dante already slips smoothly past the glass bar toward the valet elevator without looking back. TAREK stands rigid beside the stone rail; VALERIA watches Roman's hands as he drops his black VIP host card cleanly atop her unsigned trespass notice.",
        "",
        "ROMAN",
        f"Tarek, Dante just showed you what transactional loyalty buys when the bill comes due. Delete the mirrored alumni CSV, sign a clean dissolution release for Velvet Bootcamp LLC, and neither of us wastes a dollar dragging the other through Clark County court. And Valeria, save the ink on your trespass notice. There's my VIP host card. I'm done renting Strip rooms for theater anyway. Slide Hannah the redacted memo before noon, keep your lounge off page one, and we're settled for good. {sc('W', 'object', 'obj_vip_host_card', 50, {'spatial_location': 'mirage_terrace_marble_table', 'ownership_possession': 'surrendered_voluntarily_to_valeria'}, 'Roman surrenders his Strip VIP host card voluntarily')}",
        "",
        "Silence settles over the marble. Tarek lets out a harsh laugh and buttons his collar without moving toward the table.",
        "",
        "TAREK",
        f"Sign a clean dissolution? Rich, Halek. You pocket eighty percent for three years, burn the company down to impress a writer, and now hand me a bus ticket like a monk? Keep your mercy speech. I'm not signing a damn sheet on a casino patio. You want to settle Velvet's ledger, talk to my attorney instead of playing therapist. {sc('N', 'rule_or_effect', 'trg_ledger_inversion_gambit', 75, {'activation_status': 'active -> expired', 'intensity_level': 'suite_1408_coup_dead_hard_invariant_refusal_triggers_legal_pivot'}, 'Tarek hard invariant holds as he rejects concession and pivots toward legal retaliation while the upsell coup expires completely', trigger_id='trg_ledger_inversion_gambit', targets=['npc_tarek', 'npc_gavin', 'npc_dennis'])}",
        "",
        "Tarek turns on his heel and strides past the cabanas without glancing back.",
        "",
        "Valeria watches him go, exhales dryly, pockets Roman's VIP card, drops the unsigned trespass notice into her shred folder, and slides the redacted Annex HR memo across the marble to Hannah at 11:59 AM.",
        "",
        "VALERIA",
        f"There's your primary paper, Ms. Cole. Confirms Apex Hospitality Scottsdale bribed a terminated clerk for an unauthorized guest still. Zero casino name, zero console code. Keep your end of the diner wall through Tuesday's print lock. {sc('W', 'object', 'obj_redacted_breach_memo', 75, {'spatial_location': 'hannah_possession', 'functional_or_digital_state': 'signed_redacted_termination_memo_targeting_dante_shell'}, 'Valeria delivers signed redacted breach memo before Monday noon deadline')}",
        "",
        "Hannah verifies the corporate stamp and timestamp on the sheet, then slides it neatly into her leather folio.",
        "",
        "HANNAH",
        f"Clean and verifiable. Your property stays completely off the page, Valeria. Word kept. {sc('N', 'rule_or_effect', 'trg_surveillance_chain_gambit', 50, {'activation_status': 'active -> firing', 'intensity_level': 'redacted_memo_exchanged_casino_shield_locked'}, 'Chain-of-custody exchange completes cleanly before Monday noon', trigger_id='trg_surveillance_chain_gambit', targets=['npc_valeria', 'npc_hannah', 'npc_tarek'])}",
        "",
        "Valeria stands, buttoning her charcoal blazer cleanly, and pauses beside Roman for one brief, unsentimental second.",
        "",
        "VALERIA",
        f"You actually gave back the card without blinking. Alright, Halek. Maybe it wasn't an act after all. Still think you're crazy, and our professional number is permanently retired. Good luck building whatever comes next without bottle minimums. {sc('M', 'person_or_agent', 'npc_valeria', 50, {'emotional': 'lethal_controlled_fury -> cool_unsentimental_closure', 'social_relational': 'permanent_professional_closure_with_grudging_respect'}, 'Valeria closes her professional chapter with Roman cleanly')}",
        "",
        "She walks off toward the Mirage tower doors as noon bells chime faintly down the Strip. Hannah looks down at the watch on her wrist, then up at Roman in the bright desert sun.",
        "",
        "HANNAH",
        f"Noon sharp, Roman. Claire has her paper, Dennis is safe, Valeria's done, and Tarek walked out talking about lawyers. My flight to San Francisco boards in two hours and forty-five minutes. Help me carry my notebook upstairs before we decide what happens next. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'crisp_investigative_command -> quiet_reflective_exhale'}, 'Hannah steps past the noon deadline with her flight looming')}",
    ])
    b24 = {
        "turn_metadata": {
            "beat_id": 24,
            "scene_title": "Noon on the Marble",
            "location_id": "loc_mirage_terrace_cabana",
            "in_world_timestamp": "2026-10-26T11:58:00Z",
            "in_world_day_label": "Monday, Oct 26, 2026 | 11:58 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "16 minutes",
            "calendar_check": "Advances +16m monotonically from 11:42:00Z to 11:58:00Z (crossing 12:00 PM noon at beat exit); continuous at Mirage terrace cabana.",
            "why_cut_here": "Cuts at noon sharp after Valeria hands over the redacted breach memo and closes her chapter with Roman, Tarek exits refusing to concede and threatening lawyers, and Hannah notes her 3:15 PM flight.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants a clean end to Velvet and Valeria's memo; Valeria wants her casino invisible and closure; Tarek wants to preserve his pride at all costs.",
                    "what_if_they_fail": "Noon expires without paper corroboration, destroying the casino-anonymity pact.",
                    "why_now": "Two minutes before Monday noon.",
                },
                "value_charge_flip": "Monday noon Strip crisis: lethal -> resolved cleanly for Hannah, Dennis, and Valeria, YET Roman surrenders his Strip network and Tarek leaves promising legal war",
                "active_opposition_and_clock": "Tarek pivoting to his Clark County civil lawyer; Dante walking off-Strip with the mirrored alumni CSV; Hannah's 3:15 PM flight in 2h 45m.",
                "someone_behaves_badly": "Tarek rejects the clean off-ramp with bitter sarcasm ('call yourself a monk') and walks off promising attorneys rather than admitting defeat.",
            },
            "core_problem": "IS: Winning cleanly in Vegas means surrendering your VIP status and walking away while bitter rivals nurse fresh grudges. SHOULD: Roman refuses both triumphalism and panic, paying the real price of leaving Velvet behind.",
            "pressure_and_dilemma": "Return to the half-packed penthouse as Velvet's era ends, knowing Hannah's San Francisco flight departs at 3:15 PM and Claire's final ruling is hours away.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek exits refusing to surrender his cynical Vegas frame, pivoting the brand war toward legal retaliation.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "active_latent",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Roman surrenders his VIP host card without drama or performance, eroding Hannah's last doubts.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Uninvoked; Valeria explicitly acknowledges Roman's change wasn't an act.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "All three legs of the diner glass wall hold at noon: Dennis protected, Valeria's lounge invisible, Hannah's primary proof secured.",
                },
                {
                    "trigger_id": "trg_ledger_inversion_gambit",
                    "status": "expired_explicitly",
                    "targets": ["npc_tarek", "npc_gavin", "npc_dennis"],
                    "interaction_or_collision": "Hard invariant respected to the end as Tarek refuses concession; the Suite 1408 refund-mirror gambit expires explicitly as Velvet shuts down.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "firing",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Valeria delivers the redacted HR memo at 11:59 AM while Roman honors the non-bargaining exception by surrendering his own VIP card.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Hannah now holds primary written corroboration to send Claire Bennett.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Roman voluntarily surrendered his VIP host card", "Hannah has the redacted breach memo naming only Apex Hospitality Scottsdale", "Dante is permanently excluded from her Strip properties"],
                    "falsely_believes": ["Her interaction with Roman's fallout is finished after noon"],
                    "hides": ["Genuine, unsentimental respect that Roman walked away without begging for his old privileges"],
                    "must_not_know": ["Dante is about to flip the mirrored alumni list off-Strip and send a PI after old Rio receipts"],
                    "nested_tom": ["Valeria believes Roman and Hannah might actually have something real once Vegas clears out."],
                },
                "npc_tarek": {
                    "knows": ["Velvet Bootcamp's Strip chapter is dead", "He refused to sign any dissolution release"],
                    "falsely_believes": ["Freezing Velvet's $18,400 operating account will trap Roman in Las Vegas and ruin his lease exit"],
                    "hides": ["He is calling his civil lawyer right now from the parking garage"],
                    "must_not_know": ["His October 21 Apex Social LLC filing will contradict his sworn civil affidavit"],
                    "nested_tom": ["Tarek believes Roman won't have the cash or stomach to fight a Clark County partnership freeze."],
                },
                "npc_hannah": {
                    "knows": ["She has Valeria's redacted breach memo in hand", "Tarek threatened lawyers on his way out", "Her 3:15 PM San Francisco flight is less than three hours away"],
                    "falsely_believes": ["Tarek's lawyer threat is mostly bruised-ego bluster"],
                    "hides": ["Growing realization that she does not want to walk onto a 3:15 PM plane before talking to Roman without a single clock ticking"],
                    "must_not_know": ["That an emergency civil freeze on Velvet's account will hit tonight"],
                    "nested_tom": ["Hannah believes Roman expects her to fly out at 3:15 PM cleanly."],
                },
            },
            "cause_and_effect": "Beat 23 terrace convergence -> Because Roman surrenders his Strip host card and offers a clean exit without gloating, Valeria delivers the redacted HR memo at 11:59 AM and closes their chapter cleanly -> Tarek refuses concession under his hard invariant and walks out to launch a legal freeze, while Hannah faces her 3:15 PM flight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Accept Roman's handshake with sudden remorse and agree to split amicably.",
                    "original_chosen_reaction": "Mock Roman's 'mercy speech', refuse to sign a single line on a casino patio, and walk out promising attorneys.",
                    "new_light_reframe": "Honors Tarek's hard invariant and organically seeds the Monday-evening legal cliffhanger.",
                    "voice_fingerprint_check": "Acidic rival pride ('call yourself a monk', 'playing therapist', 'talk to my attorney').",
                },
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Hug Roman tearfully and wish him happiness with Hannah.",
                    "original_chosen_reaction": "Shred the trespass notice unsentimentally, deliver the exact redacted memo at 11:59 AM, and retire their professional number cleanly.",
                    "new_light_reframe": "Gives Valeria a dignified, razor-sharp HBO exit true to her character.",
                    "voice_fingerprint_check": "Unsentimental Strip realism ('permanently retired', 'without bottle minimums').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Dropping the black VIP host card onto the marble feels lighter than anything he has done in four years.",
                    "whole_life_pressure": "Must box the remaining penthouse binders and sign the lease-termination notice this afternoon.",
                    "sensory_perceptions": {
                        "sight": "Noon sunlight glaring off the marble table; Valeria's charcoal blazer vanishing through the tower doors.",
                        "hearing": "Faint chime of Strip bells at twelve o'clock; pool water lapping below.",
                        "touch_and_kinesthetics": "Empty slot in his jacket pocket where the VIP card used to sit.",
                        "smell": "Warm desert air and pool water.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Receiving that first black VIP host card in 2023 and thinking it meant nobody could ever tell him no again."],
                    "emotions": {
                        "surface_emotion": "grounded_unsentimental_relief",
                        "hidden_underlying_emotion": "quiet_reluctance_knowing_hannah_flight_boards_in_two_hours",
                    },
                    "needs": ["Finish dismantling the penthouse and face Hannah's afternoon departure honestly"],
                    "intentions": "Awaiting player move for Monday afternoon.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "A genuine flicker of respect breaks through her professional armor before she locks the door on their history cleanly.",
                    "whole_life_pressure": "Two hours to deliver Dante's exclusion packet and her Annex summary to legal counsel.",
                    "sensory_perceptions": {
                        "sight": "Roman's black host card tucked inside her palm; Hannah slipping the redacted memo into her folio.",
                        "hearing": "Noon bells distant over the boulevard.",
                        "touch_and_kinesthetics": "Warmth of the marble fading as she steps into air-conditioned glass doors.",
                        "smell": "Cool casino lobby ozone.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Splitting late-night steak frites with Roman after their first lucrative Vegas weekend years ago."],
                    "emotions": {
                        "surface_emotion": "clipped_professional_finality",
                        "hidden_underlying_emotion": "brief_unsentimental_warmth_seeing_roman_actually_mean_his_exit",
                    },
                    "needs": ["File Dante's exclusion notice and lock down Tuesday's compliance review"],
                    "intentions": "Walk straight to legal counsel and monitor Dante's off-Strip chatter through her security contacts.",
                    "internal_monologue": "He really walked away from the whole table. Good for him, honestly. Now let's make sure Dante Morales stays off my floor—and keep one ear open in case that idiot tries something stupid off-Strip tonight.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Roman give up his Strip status without flinching finally dissolves the remaining static of her journalist skepticism.",
                    "whole_life_pressure": "Needs to scan and email Valeria's redacted memo to Claire Bennett within twenty minutes.",
                    "sensory_perceptions": {
                        "sight": "The clean blue corporate stamp on the redacted HR sheet; sunlight catching Roman's relaxed shoulders.",
                        "hearing": "Faint midday traffic rolling along Las Vegas Boulevard.",
                        "touch_and_kinesthetics": "Cool leather folio held lightly under her arm.",
                        "smell": "Warm stone and desert air.",
                        "taste": "Clear water.",
                    },
                    "triggered_memories": ["Missing a train in Chicago once purely because she knew the conversation at the table mattered more than the schedule."],
                    "emotions": {
                        "surface_emotion": "clear_eyed_exhale",
                        "hidden_underlying_emotion": "quiet_certainty_that_she_is_not_ready_to_board_the_315pm_flight",
                    },
                    "needs": ["Send Valeria's memo to Claire and wait for New York's final confirmation"],
                    "intentions": "Head back upstairs to send the scan—and quietly decide whether to let the 3:15 PM boarding call close.",
                    "internal_monologue": "He dropped the card without looking at me once to check if I noticed. That's the whole difference right there. Let me send Claire this scan and see if I actually want to get on that three-fifteen plane.",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Pride demanding one final counter-strike that hits Roman's wallet where speeches can't reach.",
                    "whole_life_pressure": "Parking ticket already ticking; attorney charging a $1,500 retainer.",
                    "sensory_perceptions": {
                        "sight": "Concrete stairwell leading to the self-park garage.",
                        "hearing": "His own leather heels echoing down the empty concrete.",
                        "touch_and_kinesthetics": "Tight grip on his phone as he dials his attorney back.",
                        "smell": "Hot exhaust and concrete.",
                        "taste": "Dry metallic anger.",
                    },
                    "triggered_memories": ["Watching Roman sign the Velvet bank signature card alone three years ago."],
                    "emotions": {
                        "surface_emotion": "scornful_defiance",
                        "hidden_underlying_emotion": "hollow_fury_at_being_left_empty_handed",
                    },
                    "needs": ["File the partnership-dispute freeze against Velvet Bootcamp LLC before banks close at 5:00 PM"],
                    "intentions": "Meet his Clark County attorney at 1:30 PM to sign the sworn petition and freeze Velvet's escrow.",
                    "internal_monologue": "Let's see how enlightened Roman Halek feels tonight when his bank locks every dollar of his penthouse exit.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s24},
        "player_handoff": {
            "active_dilemma": "Noon passed cleanly: Valeria delivered the redacted breach memo and permanently closed your Strip chapter, while Tarek stalked off promising lawyers and Hannah's 3:15 PM flight to San Francisco looms.",
            "prompt": "Time-skip to Monday 4:30 PM inside the half-packed penthouse after Hannah's 3:15 PM flight has departed without her: how do you meet her across the quiet table with nothing left to sell?",
        },
    }
    beats.append((p24, b24))
    # =========================================================================
    # BEAT 25: Recognition — Missed Flight, Open Ledger (TIME-SKIP #3: Monday Afternoon)
    # =========================================================================
    p25 = (
        "Time-skip four hours and thirty-two minutes to Monday 4:30 PM inside the half-packed bootcamp penthouse as late amber sun crosses cardboard shred boxes and my signed lease-termination letter. "
        "Hannah's 3:15 PM flight to San Francisco just departed without her; her zipped carry-on still sits by the foyer door while Claire Bennett's final email glows open on her laptop. "
        "I set a mug of hot black tea beside her elbow without making a speech about her boarding pass, place the Velvet dissolution draft next to the untouched silver ring still resting on the glass coaster, and ask straight: "
        "\"Three-fifteen already pushed back from the gate, Hannah. Read me what Claire actually put in writing, and tell me without any poker face whether you stayed for one last fact-check or because you weren't ready to fly home yet.\""
    )
    s25 = "\n".join([
        "INT. BOOTCAMP PENTHOUSE - LATE AFTERNOON",
        "",
        "Low desert gold slants across taped cardboard boxes of shredded Velvet workbooks. HANNAH sits cross-legged on the corner of the dining chair in her navy sweater, zipped carry-on resting untouched near the foyer door. Roman's hammered silver ring sits where she left it Sunday night on the far glass coaster.",
        "",
        "Roman places a steaming mug of black tea beside her laptop and sets his signed penthouse lease-termination sheet flat across the glass.",
        "",
        "ROMAN",
        f"Three-fifteen already pushed back from the gate, Hannah. Read me what Claire actually put in writing, and tell me without any poker face whether you stayed for one last fact-check or because you weren't ready to fly home yet. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'bootcamp_penthouse'}, 'Roman signs penthouse lease exit and checks in cleanly after Hannah misses her 3:15 PM flight')}",
        "",
        "Hannah wraps both palms around the warm mug, smiling faintly at the screen before tilting it toward him.",
        "",
        "HANNAH",
        f"First, the paperwork. David Alvarez verified Valeria's redacted breach memo at two-fifteen. Claire confirmed the co-byline ethics note and my six-month probation stay on the record, Dennis's first-name-only escrow is permanently locked into legal archive, and Valeria's casino stays completely invisible in the December print run. {sc('N', 'rule_or_effect', 'trg_disclosure_firewall_pact', 50, {'activation_status': 'active -> firing', 'intensity_level': 'manhattan_fact_check_verified_escrow_locked_probation_finalized'}, 'Claire Bennett finalizes the Dual-Byline Firewall with permanent source escrow for Dennis', trigger_id='trg_disclosure_firewall_pact', targets=['npc_hannah', 'npc_claire', 'npc_dennis'])}",
        "",
        "She taps a second browser tab, nodding once toward the boxed syllabus binders along the wall.",
        "",
        "HANNAH",
        "Also, Marcus from Phoenix forwarded me his short comment for fact-check twenty minutes ago. Said he already emailed you asking when you're running a small twelve-person communication workshop with zero nightclub theater and zero upsells. Looks like burning the circus didn't leave you quite as empty-handed as Valeria predicted.",
        "",
        "Hannah closes her laptop lid softly, leaving the room quiet except for the faint hum of thirty empty floors.",
        "",
        "HANNAH",
        f"As for three-fifteen? I cleared airport check-in on my phone at one-thirty, watched the boarding notification pop up at two-forty, and rebooked myself for seven-thirty tomorrow morning. {sc('N', 'rule_or_effect', 'trg_hannah_tell_tracker', 50, {'activation_status': 'active -> suppressed', 'intensity_level': 'disarmed_cleanly_after_strip_exit_and_raw_rio_disclosure'}, 'Roman transparent accountability and voluntary VIP exit disarm Hannah routine detector cleanly', trigger_id='trg_hannah_tell_tracker', targets=['npc_hannah'])}",
        "",
        "She stands slowly, carrying her tea toward the tall terrace glass where the Strip neon is just beginning to flicker awake against the purple dusk.",
        "",
        "HANNAH",
        f"Eight years of covering gamblers, founders, and hustlers, Roman, and every single time I left a city I only carried a notebook full of other people's mistakes. Today I watched you hand back a Strip VIP card without checking whether I was looking. I wasn't ready to sit in seat fourteen-B pretending this weekend was just an assignment. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'quiet_reflective_exhale -> unguarded_chosen_presence', 'social_relational': 'rebooks_flight_to_stay_one_unscripted_evening_with_roman'}, 'Hannah chooses an unhurried evening with Roman after crisis resolves')}",
        "",
        "She glances back over her shoulder at him with dry, genuine amusement warming her voice.",
        "",
        "HANNAH",
        "Now tell me there's real food left in that kitchen, Halek, because we have twelve hours before my morning flight and zero clocks left on the table.",
    ])
    b25 = {
        "turn_metadata": {
            "beat_id": 25,
            "scene_title": "Missed Flight, Open Ledger",
            "location_id": "loc_bootcamp_penthouse",
            "in_world_timestamp": "2026-10-26T16:30:00Z",
            "in_world_day_label": "Monday, Oct 26, 2026 | 4:30 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 32 minutes",
            "calendar_check": "TIME-SKIP #3: Advances +4h 32m monotonically from 11:58:00Z to 16:30:00Z (Monday Oct 26 late afternoon); returned to half-packed bootcamp penthouse.",
            "why_cut_here": "Cuts as Hannah admits she intentionally rebooked her 3:15 PM flight to 7:30 AM Tuesday so they can share one real, unclocked evening after Claire locked Dennis's escrow and confirmed Marcus's honest rebuild inquiry.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants unguarded honesty about why Hannah let 3:15 PM go; Hannah wants one genuine evening free of deadlines, notebooks, and Vegas theater.",
                    "what_if_they_fail": "They retreat back into safe professional distance and lose the real connection they earned under fire.",
                    "why_now": "Claire's final ruling just cleared, Velvet is boxed up, and Hannah's rescheduled flight leaves in fifteen hours.",
                },
                "value_charge_flip": "post-crisis distance: cautious -> open, unguarded mutual recognition (with trg_hannah_tell_tracker cleanly disarmed)",
                "active_opposition_and_clock": "Quiet breath before storm: offscreen, Tarek's attorney is filing the Velvet account freeze before 5 PM bank close and Dante is shopping the mirrored alumni CSV to Miami.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Both have paid steep real costs over seventy-two hours (a dismantled business, a six-month editorial probation). SHOULD: Instead of retreating into Vegas cynicism or hollow distraction, they claim one honest, unhurried evening.",
            "pressure_and_dilemma": "Step into genuine closeness tonight knowing morning brings a 7:30 AM flight to San Francisco and an uncertain future outside Nevada.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Marcus's honest workshop inquiry proves an unscripted model has real traction even as Tarek builds his offscreen legal retaliation.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Cleanly disarms from active to suppressed after Roman surrendered his VIP card without checking her reaction.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Silver ring sits untouched on the glass coaster; neither reaches for the old game.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Dennis's first-name-only escrow is now permanently archived in Manhattan and Valeria's casino remains unnamed.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "active_latent",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Fact-checker David Alvarez verified Valeria's redacted memo at 2:15 PM, satisfying Claire's primary-paper threshold.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Acute editorial crisis resolves into binding six-month probation plus permanent source escrow.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Claire locked Dennis's escrow permanently and finalized her six-month co-byline probation", "David Alvarez verified Valeria's redacted breach memo at 2:15 PM", "Marcus emailed Roman about an unscripted workshop", "She rebooked her flight for 7:30 AM Tuesday"],
                    "falsely_believes": ["Tarek's lawyer threat at noon has already fizzled out"],
                    "hides": ["Quiet wonder at how deeply grounded she feels standing in a half-empty penthouse with zero story left to chase"],
                    "must_not_know": ["Tarek's attorney is filing a Velvet LLC bank freeze right before 5:00 PM close", "Dante is pitching the mirrored alumni CSV to a Miami syndicate"],
                    "nested_tom": ["Hannah believes Roman finally realizes he doesn't need a persona to hold a room."],
                },
                "npc_tarek": {
                    "knows": ["Just signed a sworn Clark County civil petition alleging Roman breached Velvet LLC partnership accounting"],
                    "falsely_believes": ["Nobody will verify his October 21 Apex Social incorporation date against his sworn statement before the temporary freeze hits"],
                    "hides": ["Bitter satisfaction watching his attorney transmit the emergency bank-hold notice at 4:40 PM"],
                    "must_not_know": ["Hannah already has a timestamped copy of his October 21 Nevada LLC filing in her folder"],
                    "nested_tom": ["Tarek believes the freeze will trap Roman's $14,000 penthouse exit cash before midnight."],
                },
                "npc_valeria": {
                    "knows": ["Her Annex compliance report cleared legal counsel cleanly at 2:30 PM", "Dante's permanent Strip exclusion order was served at 1:55 PM"],
                    "falsely_believes": ["Dante is packing quietly out of town"],
                    "hides": ["Still monitoring one trusted valet source who watches Dante's off-Strip circle"],
                    "must_not_know": ["Until 9:30 PM tonight, that Dante sold the mirrored alumni list to Miami buyers and hired a PI"],
                    "nested_tom": ["Valeria believes Roman has already flown or packed out cleanly."],
                },
            },
            "cause_and_effect": "Beat 24 noon Strip exit -> Because Claire verified Valeria's memo and locked Dennis's escrow, Hannah intentionally rebooks her 3:15 PM flight to Tuesday morning -> Both adults step out of crisis mode into a rare, unperformed evening together while Tarek and Dante move offscreen.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Declare she is quitting Pacific Monthly and moving to Vegas to start a new life with Roman.",
                    "original_chosen_reaction": "Report Claire's probation and Marcus's email with crisp realism, then admit plainly she rebooked to 7:30 AM because she wasn't ready to sit in seat 14B pretending the weekend was only an assignment.",
                    "new_light_reframe": "Grounds deep adult affection in honesty and real-world boundaries rather than fantasy escapism.",
                    "voice_fingerprint_check": "Dry, grounded journalist specificity ('seat fourteen-B', 'notebook full of other people's mistakes').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "First genuine stillness in years: no scripts, no scorecards, no performance left to maintain.",
                    "whole_life_pressure": "Signed penthouse lease exit requires final bank wire tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Late amber light turning the cardboard boxes warm; Hannah standing silhouetted against dusk neon.",
                        "hearing": "Soft clink of her ceramic mug; quiet desert breeze along the window seam.",
                        "touch_and_kinesthetics": "Relaxed shoulders after three days of constant tension.",
                        "smell": "Black tea and warm cardboard.",
                        "taste": "Clean tea.",
                    },
                    "triggered_memories": ["Helping his older brother pack up an old workshop in Reno and noticing how much bigger a room looks once you clear out the junk."],
                    "emotions": {
                        "surface_emotion": "quiet_grounded_warmth",
                        "hidden_underlying_emotion": "deep_unhurried_gratitude_that_she_stayed_by_choice",
                    },
                    "needs": ["Share dinner and an unscripted evening with Hannah free of Velvet's ghost"],
                    "intentions": "Awaiting player move for Monday evening.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "With trg_hannah_tell_tracker disarmed, she lets herself feel real pull without cataloging every gesture as evidence.",
                    "whole_life_pressure": "Needs to set a 5:30 AM alarm later for her rescheduled Tuesday 7:30 AM flight to San Francisco.",
                    "sensory_perceptions": {
                        "sight": "Strip neon winking gold and violet against dusk glass; Roman's untouched silver ring resting across the room.",
                        "hearing": "Faint distant hum of the Las Vegas Strip waking up for Monday night.",
                        "touch_and_kinesthetics": "Warmth of the tea mug wrapping both palms.",
                        "smell": "Earl Grey steam and desert evening air.",
                        "taste": "Crisp black tea.",
                    },
                    "triggered_memories": ["Sitting on a quiet pier in Sausalito at sunset realizing some moments are ruined the second you pull out a notepad."],
                    "emotions": {
                        "surface_emotion": "wry_unguarded_ease",
                        "hidden_underlying_emotion": "quiet_magnetic_wanting_to_close_the_distance_with_zero_armor",
                    },
                    "needs": ["Eat real dinner and stay close to Roman tonight without turning tomorrow morning into melodrama"],
                    "intentions": "Put the laptop away completely and enjoy the evening she chose.",
                    "internal_monologue": "Six months probation is real, the morning flight is real, and standing here watching dusk hit these windows with him feels more real than anything I've written all year. Laptop closed. Let's just be here tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Vindictive fixation driving him straight into a careless perjury trap.",
                    "whole_life_pressure": "Just paid his Clark County lawyer $1,500 on a high-interest credit card.",
                    "sensory_perceptions": {
                        "sight": "Notary stamp pressing wet blue ink onto page four of his civil affidavit.",
                        "hearing": "Law-office copier whirring behind glass.",
                        "touch_and_kinesthetics": "Stiff ballpoint pen between his fingers.",
                        "smell": "Paper toner and lemon cleaner.",
                        "taste": "Dry coffee.",
                    },
                    "triggered_memories": ["Roman tossing the matte-black USB back across the balcony rail."],
                    "emotions": {
                        "surface_emotion": "cold_vindictive_focus",
                        "hidden_underlying_emotion": "desperate_fear_of_walking_away_from_vegas_broke",
                    },
                    "needs": ["Get the temporary bank freeze notice filed before 5:00 PM"],
                    "intentions": "Sign the affidavit claiming zero competing business before Sunday and let his attorney freeze Velvet's $18,400 account.",
                    "internal_monologue": "Sign, stamp, file. By nine tonight his bank portal locks up eighteen grand and we'll see who walks away clean.",
                    "offscreen_activity": "Signs a sworn Clark County civil petition freezing Velvet Bootcamp LLC's $18,400 operating account, recklessly swearing he formed no competing entity before Sunday Oct 25.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, authentic confidence carrying straight through his ordinary Monday in San Jose.",
                    "whole_life_pressure": "Wrapping up sprint tickets before heading to a neighborhood coffee roaster.",
                    "sensory_perceptions": {
                        "sight": "Clean code tests passing green on his dual monitors.",
                        "hearing": "Office espresso machine hissing down the hall.",
                        "touch_and_kinesthetics": "Relaxed hands resting lightly on his mechanical keyboard.",
                        "smell": "Roast coffee and Bay Area rain.",
                        "taste": "Apple slice.",
                    },
                    "triggered_memories": ["Laughing over broken stereo receivers in Vegas without checking a single mental script."],
                    "emotions": {
                        "surface_emotion": "easy_unforced_contentment",
                        "hidden_underlying_emotion": "quiet_pride_at_asking_maya_from_hardware_out_for_coffee_plainly",
                    },
                    "needs": ["Send Roman a quick honest text tonight letting him know the weekend actually meant something"],
                    "intentions": "Meet his coworker Maya for coffee at 5:30 PM and text Roman later tonight.",
                    "internal_monologue": "Asked Maya if she wanted to check out the used record shop after work and didn't grade myself once. Funny how simple it is when you stop running an act.",
                    "offscreen_activity": "Invites a hardware-team coworker to a San Jose coffee shop and vintage record store after work with zero canned scripts, planning to text Roman tonight.",
                },
            ],
        },
        "screenplay_beat": {"script": s25},
        "player_handoff": {
            "active_dilemma": "With Claire's ruling finalized, Velvet boxed up, and Hannah rebooking her flight to Tuesday morning so you can share one unhurried evening without clocks or notebooks, the penthouse grows warm and quiet at dusk.",
            "prompt": "At 8:10 PM after dinner in the copper glow of the penthouse living room, how do you meet Hannah beside the low linen sofa with zero routines left on the table?",
        },
    }
    beats.append((p25, b25))

    # =========================================================================
    # BEAT 26: Denouement — Warm Glass, Zero Routine (50% Soft-Erotic Sensual Prose -> Fade to Black)
    # =========================================================================
    p26 = (
        "Time-skip three hours and forty minutes to Monday 8:10 PM after we've cleared dinner plates and dimmed the overhead lights, leaving only copper Strip glow reflecting softly across the penthouse glass. "
        "Hannah sits barefoot at the corner of the low linen sofa with her navy sweater sleeves pushed to her forearms, watching the city lights. "
        "I stop an arm's length away so every inch is hers to choose, hands loose at my sides, voice low and completely unperformed: "
        "\"No grand Vegas promises, Hannah, and no closing speech. My business is in cardboard boxes, your suitcase is by the door for seven-thirty, and every card between us has already been paid for in daylight. "
        "Come here if you want tonight to belong to us instead of the Strip.\""
    )
    s26 = "\n".join([
        "INT. BOOTCAMP PENTHOUSE - NIGHT",
        "",
        "Copper Strip light washes softly across the quiet living room. Stacked boxes fade into shadow; the silver ring stays forgotten on the far glass coaster. HANNAH sits barefoot on the low linen sofa, navy sweater sleeves pushed past her wrists.",
        "",
        "Roman stops an arm's length away, hands loose at his sides.",
        "",
        "ROMAN",
        f"No grand Vegas promises, Hannah, and no closing speech. My business is in cardboard boxes, your suitcase is by the door for seven-thirty, and every card between us has already been paid for in daylight. Come here if you want tonight to belong to us instead of the Strip. {sc('W', 'person_or_agent', 'pc_roman', 25, {'emotional': 'quiet_grounded_warmth -> unguarded_present_desire'}, 'Roman meets Hannah cleanly with zero performance or leverage')}",
        "",
        "Hannah sets her feet softly onto the rug and rises into his space without rushing, smiling low against the copper light.",
        "",
        "HANNAH",
        "Look at you, Halek. Three days ago you would've angled your shoulder forty degrees and waited for me to chase the silence. Now you just say what you want and stand still.",
        "",
        "She slides both warm palms smoothly over his chest and up the sides of his neck, thumbs tracing slowly along the line of his jaw.",
        "",
        "HANNAH",
        f"Turns out that works much better than four thousand dollars of nightclub theater. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'unguarded_chosen_presence -> warm_sensual_closeness', 'social_relational': 'initiates_unhurried_intimate_closeness_with_roman'}, 'Hannah closes the distance openly with warm tactile certainty')}",
        "",
        "Her lips brush the corner of his mouth first, slow and unhurried, before parting softly against his. Warmth gathers where his palms settle along her waist, pulling her flush against his shirt as she exhales softly into the kiss.",
        "",
        "HANNAH",
        "Wait. Don't move fast. I want to remember how quiet a room feels when nobody's keeping score.",
        "",
        "She tilts her head back as his lips drift slowly down from her mouth to the warm curve of her neck and the hollow of her collarbone, fingers sliding into his hair and guiding him closer against her shoulder.",
        "",
        "HANNAH",
        "Still zero lines in your head, Roman? Tell me the truth.",
        "",
        "Her breath warms softly against his cheek as she eases the knit collar of her sweater off one shoulder, leaning back with him onto the low linen cushions, palms caressing down his spine until the weight of his chest settles warmly over hers.",
        "",
        "HANNAH",
        f"Good. Keep your hands right there. Don't say another word about New York or Las Vegas until morning. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'warm_sensual_closeness -> deeply_grounded_intimacy'}, 'Both adults share unperformed sensual intimacy grounded in mutual choice')}",
        "",
        "Her mouth finds his again, unhurried and deeply warm in the dim copper glow, fingers curling smoothly against his collarbone as her other hand switches the low sofa lamp dark.",
        "",
        "FADE TO BLACK.",
    ])
    b26 = {
        "turn_metadata": {
            "beat_id": 26,
            "scene_title": "Warm Glass, Zero Routine",
            "location_id": "loc_bootcamp_penthouse",
            "in_world_timestamp": "2026-10-26T20:10:00Z",
            "in_world_day_label": "Monday, Oct 26, 2026 | 8:10 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 40 minutes",
            "calendar_check": "Advances +3h 40m monotonically from 16:30:00Z to 20:10:00Z (Monday evening); continuous inside dimmed penthouse living room.",
            "why_cut_here": "Executes the earned non-graphic soft-erotic sensual beat (warm skin, kissing along mouth/jaw/neck/collarbone, caressing, unhurried closeness) before a crisp HBO fade-to-black into the late-evening aftermath.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Both Roman and Hannah want unperformed, mutually chosen intimacy free of Vegas scorekeeping before her 7:30 AM departure.",
                    "what_if_they_fail": "They miss the one quiet window of authentic closeness before outside legal fallout strikes.",
                    "why_now": "Every deadline from Sunday and Monday noon has cleared, leaving one quiet night before Tuesday morning.",
                },
                "value_charge_flip": "cautious post-crisis warmth -> deep, mutually chosen sensual intimacy free of transactional theater",
                "active_opposition_and_clock": "Offscreen: Clark County emergency bank freeze clears Velvet's banking portal at 9:30 PM while Valeria uncovers Dante's Miami syndicate move.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Las Vegas runs on manufactured tension and four-thousand-dollar illusions. SHOULD: Real closeness only arrives when every tactic, prop, and scoreboard is left cold across the room.",
            "pressure_and_dilemma": "Let go of defensive armor completely tonight knowing real life resumes at 7:30 AM tomorrow.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Inactive inside the penthouse while Tarek's civil freeze processes through Clark County banking servers offscreen.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Fully disarmed; Hannah jokes warmly about how Roman used to angle his shoulder forty degrees and chooses him without armor.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Silver ring stays untouched on the far coaster; intimacy requires zero toggle switches.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Holding cleanly in the background as Dennis enjoys an honest evening in San Jose.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "active_latent",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Dormant inside the penthouse while Valeria tracks Dante's off-Strip chatter across town.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Editorial boundaries are already disclosed and paid for; tonight carries zero hidden ethics compromise.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Every card between them has been disclosed to Claire and paid for in daylight", "Her rescheduled flight leaves at 7:30 AM Tuesday"],
                    "falsely_believes": ["The rest of Monday night will remain completely quiet"],
                    "hides": ["A quiet, startling certainty that she wants to see Roman again in San Francisco after the piece runs"],
                    "must_not_know": ["That Velvet's operating bank account is about to freeze at 9:30 PM", "That Valeria is about to send an urgent voice memo"],
                    "nested_tom": ["Hannah believes Roman finally feels what real presence tastes like without an audience."],
                },
                "npc_valeria": {
                    "knows": ["Just received a tip from her valet contact that Dante Morales met a Miami bootcamp broker off-Strip at 7:45 PM with a thumb drive of alumni leads"],
                    "falsely_believes": ["Roman might already have settled his Velvet LLC exit account"],
                    "hides": ["Frustration that Dante refused to walk away quietly"],
                    "must_not_know": ["What Roman and Hannah are doing upstairs right now"],
                    "nested_tom": ["Valeria believes Roman deserves one straight heads-up before Dante's PI digs into old Rio payouts."],
                },
                "npc_tarek": {
                    "knows": ["Bank legal-hold order against Velvet Bootcamp LLC is queued to post at 9:30 PM"],
                    "falsely_believes": ["Roman has zero defense against his sworn partnership petition"],
                    "hides": ["Restless bitterness sitting alone at an off-Strip diner"],
                    "must_not_know": ["Dante is currently selling the mirrored alumni CSV to Miami buyers behind his back too"],
                    "nested_tom": ["Tarek believes Roman will wake up trapped on his penthouse lease."],
                },
            },
            "cause_and_effect": "Beat 25 unhurried choice to stay -> Because every manipulation and secret has been stripped away, Roman and Hannah cross into genuine, non-transactional sensual intimacy -> Fade to black sets up maximum emotional contrast before Beat 27's late-night dual shock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Deliver a melodramatic romance monologue or lapse into breathless clichés.",
                    "original_chosen_reaction": "Tease Roman warmly about his old forty-degree shoulder posture, initiate slow tactile closeness with grounded adult confidence, and ask him to move slowly so they actually feel the quiet room.",
                    "new_light_reframe": "Contrasts authentic human warmth directly against the hollow nightclub routines Velvet used to sell.",
                    "voice_fingerprint_check": "Wry, unhurried adult warmth ('forty degrees', 'nobody keeping score', 'keep your hands right there').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Old performer reflexes stay completely quiet; attention rests fully in real warmth and presence.",
                    "whole_life_pressure": "Penthouse move-out boxes waiting quietly along the wall.",
                    "sensory_perceptions": {
                        "sight": "Copper Strip glow softening Hannah's mouth and collarbone as the sofa lamp clicks dark.",
                        "hearing": "Soft exhale of her breath against his jaw; gentle rustle of linen cushions.",
                        "touch_and_kinesthetics": "Warmth of her palms sliding up his neck and down his spine; smooth warmth of her waist and shoulder under his fingers.",
                        "smell": "Warm skin, faint cedar soap, cool night air.",
                        "taste": "Soft warmth of her lips and faint tea.",
                    },
                    "triggered_memories": ["Realizing for the first time since his twenties that silence with one right person beats a hundred loud VIP rooms."],
                    "emotions": {
                        "surface_emotion": "unhurried_warm_presence",
                        "hidden_underlying_emotion": "quiet_astonishment_at_feeling_genuinely_seen_without_armor",
                    },
                    "needs": ["Stay fully present in this unscripted closeness"],
                    "intentions": "Awaiting player move after the fade to black.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Complete trust in her own agency lets her savor slow physical warmth without checking for exits.",
                    "whole_life_pressure": "7:30 AM flight alarm still needs confirming before sleep.",
                    "sensory_perceptions": {
                        "sight": "Dim copper reflections tracing Roman's steady gaze inches from hers.",
                        "hearing": "Low, quiet steadiness in his voice; soft click of the sofa lamp.",
                        "touch_and_kinesthetics": "Warmth of his mouth along her neck and collarbone; steady weight of his palms along her waist.",
                        "smell": "Clean cotton, cedar soap, warm skin.",
                        "taste": "Warm closeness of his kiss.",
                    },
                    "triggered_memories": ["The sharp difference between every guarded Vegas room she covered this year and the quiet safety of right now."],
                    "emotions": {
                        "surface_emotion": "warm_sensual_ease",
                        "hidden_underlying_emotion": "deep_unforced_affection_she_refuses_to_dress_up_in_cliches",
                    },
                    "needs": ["Share unhurried intimacy completely off the clock"],
                    "intentions": "Switch off the lamp and let tonight belong strictly to the two of them.",
                    "internal_monologue": "No ring on the table, no recorder, no forty-degree posture tricks. Just warm skin, slow breath, and a man who finally stopped trying to win a room. Tomorrow can wait until morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Grudging sense of clean fairness pushing her to send one final warning despite retiring their professional line.",
                    "whole_life_pressure": "Tuesday 9:00 AM compliance board sits twelve hours away.",
                    "sensory_perceptions": {
                        "sight": "Text tip from her valet contact confirming Dante met a Miami broker off-Strip.",
                        "hearing": "Quiet hum of her home kitchen.",
                        "touch_and_kinesthetics": "Cool glass of her phone screen.",
                        "smell": "Herbal tea.",
                        "taste": "Chamomile.",
                    },
                    "triggered_memories": ["Roman dropping his black VIP host card onto the marble without asking for a single favor back."],
                    "emotions": {
                        "surface_emotion": "clipped_annoyance",
                        "hidden_underlying_emotion": "unwilling_respect_motivating_one_clean_heads_up",
                    },
                    "needs": ["Warn Roman once about Dante's Miami buyer and PI without reopening business ties"],
                    "intentions": "Record a terse forty-second voice memo to Roman once she confirms the PI rumor.",
                    "internal_monologue": "Dante never learns. Sold the mirrored list to a Miami broker and hired a strip-mall PI to dig up old Rio payouts. One voice memo, Halek, because you kept my lounge off page one—then I'm deleting your number for real.",
                    "offscreen_activity": "Verifies with her off-Strip valet contact that Dante Morales flipped Tarek's mirrored alumni CSV to a Miami bootcamp broker and hired a private investigator to track unpaid 2024 Rio payouts.",
                },
            ],
        },
        "screenplay_beat": {"script": s26},
        "player_handoff": {
            "active_dilemma": "Fade to black closes an unhurried, genuinely chosen evening free of Velvet's illusions—while outside the penthouse, Tarek's bank freeze and Dante's off-Strip retaliation are about to land simultaneously.",
            "prompt": "Fade in ninety-five minutes later at 9:45 PM in the quiet penthouse bedroom as your phone lights up with both a text from Dennis in San Jose and an urgent legal alert plus voice memo from Valeria: how do you handle the interruption?",
        },
    }
    beats.append((p26, b26))

    # =========================================================================
    # BEAT 27: Reversal / Button — The Salt on the Counter (50% Crisp HBO Fade-to-Black Aftermath)
    # =========================================================================
    p27 = (
        "Fade in ninety-five minutes later at Monday 9:45 PM in the quiet, moonlit penthouse bedroom. "
        "Hannah is resting warm against my shoulder tracing slow lines along my forearm while my phone lights up silently on the walnut dresser with three stacked notifications: a text from Dennis in San Jose, a bank legal-hold notice on Velvet Bootcamp LLC, and a voice memo from Valeria. "
        "I don't hide the screen or pull away sharply. I reach over calmly, hand Hannah the phone opened straight to Dennis's message first so the good news lands clean, and then tap Valeria's voice memo onto speaker between us: "
        "\"Read Dennis's text first before we touch the storm, Hannah. Whatever Valeria just sent at nine-forty-five, you hear every word at the exact same second I do.\""
    )
    s27 = "\n".join([
        "FADE IN:",
        "",
        "INT. PENTHOUSE BEDROOM - NIGHT",
        "",
        "Pale desert moonlight slants across rumpled white linen. HANNAH rests warmly against Roman's shoulder, dark hair loose over the pillow, one fingertip tracing slow idle circles across his forearm. Roman's phone illuminates silently on the walnut dresser with three stacked alerts.",
        "",
        "Roman reaches across the sheets cleanly, opens Dennis's text first, and tilts the lit glass toward Hannah before tapping Valeria's voice memo.",
        "",
        "ROMAN",
        f"Read Dennis's text first before we touch the storm, Hannah. Whatever Valeria just sent at nine-forty-five, you hear every word at the exact same second I do. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'penthouse_bedroom'}, 'Roman shares Dennis update and Valeria voice memo transparently with Hannah')}",
        "",
        "Hannah props herself onto one elbow, pulling the cotton sheet lightly around her shoulders, a genuine soft laugh escaping her as she reads Dennis's message aloud.",
        "",
        "HANNAH",
        f"Listen to this: 'Asked Maya from hardware to check out the used record shop after work. Zero lines, zero grading myself out of ten, talked two hours about speakers. Best four grand I ever wasted.' Okay. That right there makes six months of Claire's probation worth every headache. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'deeply_grounded_intimacy -> warm_moved_amusement', 'knowledge_gained': 'dennis_built_genuine_unscripted_connection_in_san_jose'}, 'Hannah reads Dennis genuine unscripted milestone in San Jose')}",
        "",
        "Then her gaze drops to the red banking banner beneath Dennis's text. She taps play on Valeria's voice memo. VALERIA (V.O.) cuts sharp and clipped through the quiet bedroom.",
        "",
        "VALERIA (V.O.)",
        f"One free heads-up because you kept your diner word on my lounge, Halek, then I'm deleting your number. My off-Strip contact just watched Dante Morales sell Tarek's mirrored alumni database to a Miami bootcamp syndicate for cash an hour ago, and Dante hired a private investigator to track down unpaid twenty twenty-four Rio promoter tabs. Watch your bank accounts tonight. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'warm_moved_amusement -> razor_alert_clarity', 'knowledge_gained': 'dante_sold_mirrored_alumni_list_to_miami_and_hired_rio_pi'}, 'Valeria voice memo exposes Dante Miami sale and private investigator')}",
        "",
        "The memo clicks dead. Hannah taps the red banking notification right beneath it and reads the headline flatly.",
        "",
        "HANNAH",
        f"Eighteen thousand four hundred dollars frozen on Velvet Bootcamp LLC pending an emergency Clark County partnership petition filed by Tarek Haddad at four-forty-five today. Roman, your fourteen-thousand-dollar penthouse lease exit comes out of that exact account tomorrow morning. {sc('W', 'object', 'obj_velvet_bank_freeze', 75, {'spatial_location': 'roman_banking_portal', 'functional_or_digital_state': '18400_escrow_frozen_by_tarek_clark_county_civil_petition'}, 'Tarek attorney freezes Velvet LLC operating account containing penthouse lease exit funds')}",
        "",
        "She swings her legs smoothly off the mattress and reaches for her navy sweater, every journalist instinct snapping cleanly back online without a trace of panic or blame.",
        "",
        "HANNAH",
        f"Pull up the attached PDF of Tarek's civil petition on your laptop at the dining table right now, Roman. Because if Tarek swore an emergency freeze affidavit in Clark County at four-forty-five today, I want to read every word he signed under penalty of perjury before my seven-thirty flight. {sc('N', 'rule_or_effect', 'trg_status_mirror', 50, {'activation_status': 'active -> firing', 'intensity_level': 'tarek_civil_account_freeze_and_dante_miami_syndicate_leak_live'}, 'Tarek legal freeze and Dante Miami syndicate sale open a new off-Strip front', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
    ])
    b27 = {
        "turn_metadata": {
            "beat_id": 27,
            "scene_title": "The Salt on the Counter",
            "location_id": "loc_penthouse_bedroom",
            "in_world_timestamp": "2026-10-26T21:45:00Z",
            "in_world_day_label": "Monday, Oct 26, 2026 | 9:45 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances +1h 35m monotonically from 20:10:00Z to 21:45:00Z via crisp HBO fade-to-black cut; moved from living room to moonlit penthouse bedroom.",
            "why_cut_here": "Cuts as Dennis's authentic San Jose milestone collides head-on with Valeria's warning about Dante's Miami syndicate sale and Tarek's emergency $18,400 Clark County bank freeze—sending both straight to the dining table to inspect Tarek's sworn affidavit.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants total transparency with Hannah; Hannah wants to audit Tarek's civil petition immediately for perjury; Tarek and Dante want to trap Roman financially before dawn.",
                    "what_if_they_fail": "Roman defaults on his $14,000 penthouse lease exit tomorrow morning while Dante's Miami buyers spam every former Velvet student.",
                    "why_now": "The bank freeze just posted at 9:30 PM, twelve hours before the lease wire clears and ten hours before Hannah's flight.",
                },
                "value_charge_flip": "post-intimacy serenity + Dennis joy -> abrupt legal and financial ambush (expanding scope to Clark County court & Miami syndicate)",
                "active_opposition_and_clock": "$18,400 bank hold trapping tomorrow's $14,000 lease exit; Dante's Miami syndicate + PI active off-Strip; Hannah's 7:30 AM San Francisco flight.",
                "someone_behaves_badly": "Offscreen: Tarek froze Roman's lease-exit cash via a reckless civil affidavit while Dante flipped the mirrored alumni list to Miami buyers.",
            },
            "core_problem": "IS: Real human growth (Dennis in San Jose, authentic closeness in the bedroom) does not magically erase legal enemies or unpaid shadows from the old life. SHOULD: Roman and Hannah face the new ambush together with clear eyes and zero secrets.",
            "pressure_and_dilemma": "Inspect Tarek's civil petition right now to see whether he made a fatal legal mistake, while facing the looming morning separation.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Fires in new legal form: Tarek's civil freeze escalates the brand split into Clark County court, while Dennis's San Jose text proves authentic growth beat Tarek's cynicism.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Stays suppressed; Roman handed her the phone immediately with zero secrecy.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Uninvoked; full transparency now runs naturally without any prop.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Valeria explicitly cites Roman keeping his diner word on her lounge as the sole reason she sent the heads-up, while Dante's Miami CSV sale threatens alumni privacy.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "firing",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Dante's off-Strip retaliation (Miami syndicate sale + Rio PI) demonstrates the ongoing collateral fallout of excluding him from the Strip.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Hannah remains bound by ethics recusal on Roman's personal legal battle, even as her sharp journalist eye spots how to audit Tarek's public court filing.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Dennis had a genuine two-hour unscripted talk with a coworker in San Jose", "Dante sold the mirrored alumni list to a Miami syndicate and hired a PI on Rio payouts", "Tarek froze Velvet LLC's $18,400 account via Clark County civil petition at 4:45 PM"],
                    "falsely_believes": ["Tarek's civil filing may only be a routine accounting dispute until she reads page four"],
                    "hides": ["Fierce protective anger on Roman's behalf, tightly disciplined by her own journalistic poise"],
                    "must_not_know": ["What specific perjury line sits on page four until she opens the PDF in Beat 28"],
                    "nested_tom": ["Hannah believes Tarek thinks Roman has no paper trail to break the emergency hold fast."],
                },
                "npc_valeria": {
                    "knows": ["Delivered her one final clean warning to Roman and deleted his direct number"],
                    "falsely_believes": ["Her part in Velvet's story is permanently over"],
                    "hides": ["Quiet satisfaction at keeping her own word cleanly before Tuesday's compliance review"],
                    "must_not_know": ["That Tarek also froze Velvet's $18,400 bank account tonight"],
                    "nested_tom": ["Valeria believes Roman is sharp enough to handle Dante once warned."],
                },
                "npc_dennis": {
                    "knows": ["Just sent Roman a happy update after his two-hour record-shop coffee with Maya"],
                    "falsely_believes": ["Velvet's chaos is cleanly over"],
                    "hides": ["Genuine excitement about seeing Maya again Friday"],
                    "must_not_know": ["Dante just sold the mirrored Velvet alumni database containing Dennis's old email to a Miami syndicate"],
                    "nested_tom": ["Dennis believes Roman is wrapping up Vegas peacefully."],
                },
            },
            "cause_and_effect": "Beat 26 fade-to-black intimacy -> Because Roman shares both Dennis's joy and Valeria's warning with zero secrecy, the emotional contrast sharpens the shock of Tarek's $18,400 freeze and Dante's Miami sale -> Hannah immediately pulls Roman to the dining table to dissect Tarek's sworn Clark County affidavit.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Panic over the bank freeze or blame Roman for dragging her back into Vegas drama.",
                    "original_chosen_reaction": "Savor Dennis's genuine San Jose victory aloud first, then pull on her sweater with crisp investigative poise to hunt for perjury in Tarek's 4:45 PM court filing.",
                    "new_light_reframe": "Shows a real adult partnership under pressure without sacrificing Hannah's sharp independent mind.",
                    "voice_fingerprint_check": "Crisp investigative clarity ('Best four grand I ever wasted', 'under penalty of perjury').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Dennis's text anchors his calm even as $18,400 locks up on his screen.",
                    "whole_life_pressure": "$14,000 penthouse lease exit due tomorrow morning while his business account is frozen.",
                    "sensory_perceptions": {
                        "sight": "Red bank-hold banner glowing across his phone; Hannah pulling her navy sweater over loose hair in the moonlight.",
                        "hearing": "Valeria's clipped voice cutting out; quiet hum of the penthouse air system.",
                        "touch_and_kinesthetics": "Lingering warmth along his forearm where Hannah's fingertips rested seconds ago.",
                        "smell": "Warm linen and cool night air.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["His father reminding him that people who fight dirty always rush their paperwork."],
                    "emotions": {
                        "surface_emotion": "cool_unrattled_focus",
                        "hidden_underlying_emotion": "deep_quiet_warmth_from_dennis_text_standing_tall_against_the_freeze",
                    },
                    "needs": ["Read Tarek's civil petition PDF and face the honest question about tomorrow morning with Hannah"],
                    "intentions": "Awaiting player move at the dining table.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Investigative precision wakes up effortlessly beside real warmth for Roman.",
                    "whole_life_pressure": "Flight to San Francisco departs in less than ten hours.",
                    "sensory_perceptions": {
                        "sight": "Moonlight across rumpled cotton; the red $18,400 legal-hold alert.",
                        "hearing": "Valeria's crisp warning fading into bedroom silence.",
                        "touch_and_kinesthetics": "Soft knit sweater sliding over warm shoulders.",
                        "smell": "Warm cotton and faint cedar.",
                        "taste": "Warmth.",
                    },
                    "triggered_memories": ["Spotting a fatal incorporation-date discrepancy in an Oakland landlord's sworn affidavit three years ago."],
                    "emotions": {
                        "surface_emotion": "crisp_operational_focus",
                        "hidden_underlying_emotion": "fierce_determination_not_to_let_tarek_and_dante_win_by_ambush",
                    },
                    "needs": ["Inspect Tarek's civil petition PDF and give Roman an honest answer about San Francisco before morning"],
                    "intentions": "Walk straight to the dining table laptop and open the Clark County filing PDF.",
                    "internal_monologue": "Dennis actually took someone to a record shop without a single line. And Tarek rushed an emergency freeze through Clark County at four-forty-five on a Monday. People who rush affidavits always lie about dates. Let's open that PDF.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dante",
                    "entity_type": "human",
                    "unconscious_effects": "Cold spite driving him to monetize everything left of Velvet before leaving Nevada.",
                    "whole_life_pressure": "Miami broker wired only half up front; second half pays once alumni emails validate.",
                    "sensory_perceptions": {
                        "sight": "Red desert highway taillights heading east toward his off-Strip loft.",
                        "hearing": "Low hip-hop bass inside his sedan.",
                        "touch_and_kinesthetics": "Leather steering wheel warm under his palm.",
                        "smell": "Cologne and leather.",
                        "taste": "Chewing gum.",
                    },
                    "triggered_memories": ["Valeria's exclusion notice hitting his inbox at 1:55 PM."],
                    "emotions": {
                        "surface_emotion": "smug_vindictiveness",
                        "hidden_underlying_emotion": "bitter_resentment_over_losing_his_mirage_floor_access",
                    },
                    "needs": ["Let the PI dig up old Rio promoter receipts and collect his second wire from Miami"],
                    "intentions": "Forward the PI Roman's 2024 Rio venue contacts before midnight.",
                    "internal_monologue": "Exclude me from the Mirage, fine. Miami paid seven-five up front for that alumni list, and my PI starts knocking on old Rio doors tomorrow morning.",
                    "offscreen_activity": "Confirms receipt of the first $7,500 wire from the Miami bootcamp broker and emails his hired private investigator three 2024 Rio promoter contact names.",
                },
            ],
        },
        "screenplay_beat": {"script": s27},
        "player_handoff": {
            "active_dilemma": "Dennis just shared a genuine unscripted milestone in San Jose, but Valeria warned that Dante flipped Tarek's mirrored alumni CSV to a Miami syndicate and hired a Rio PI—while Tarek's Clark County attorney just froze $18,400 in Velvet's account trapping tomorrow's $14,000 lease exit.",
            "prompt": "Thirty minutes later at the cleared glass dining table as Hannah scans Tarek's civil petition PDF and stops cold on page four, how do you meet both the legal ambush and the unspoken question of tomorrow's 7:30 AM San Francisco flight?",
        },
    }
    beats.append((p27, b27))

    # =========================================================================
    # BEAT 28: Cliffhanger — The Frozen Ledger (Bootcamp Penthouse)
    # =========================================================================
    p28 = (
        "Thirty minutes later at Monday 10:15 PM back at the cleared glass table, my banking portal flashes '$18,400.00 - TEMPORARY LEGAL HOLD' beside Tarek's Clark County civil petition PDF. "
        "I don't reach for the silver ring on the far coaster, don't ask Hannah to touch a single paragraph of her Pacific Monthly piece, and don't pretend losing eighteen grand overnight doesn't sting. "
        "I lay my personal debit card and the penthouse keys flat beside the court PDF and look straight across the glass at her: "
        "\"You stopped scrolling on page four, Hannah, so show me the crack Tarek left in his own affidavit. "
        "And before you zip that carry-on for seven-thirty tomorrow morning, answer one honest question with zero Vegas spin: "
        "are we two people who survived an unforgettable seventy-two hours in Nevada, or is there a version of next month where I knock on a door in San Francisco after this ledger is settled?\""
    )
    s28 = "\n".join([
        "INT. BOOTCAMP PENTHOUSE - NIGHT",
        "",
        "Quiet city light reflects off the cleared glass dining table. Roman's banking portal reads '$18,400.00 - TEMPORARY LEGAL HOLD.' HANNAH sits across from him in her navy sweater, hair still loose, resting one fingertip directly on page four of Tarek's Clark County petition.",
        "",
        "Roman lays his personal debit card and the heavy penthouse keys flat beside the glowing screen without glancing at the silver ring across the room.",
        "",
        "ROMAN",
        f"You stopped scrolling on page four, Hannah, so show me the crack Tarek left in his own affidavit. And before you zip that carry-on for seven-thirty tomorrow morning, answer one honest question with zero Vegas spin: are we two people who survived an unforgettable seventy-two hours in Nevada, or is there a version of next month where I knock on a door in San Francisco after this ledger is settled? {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'bootcamp_penthouse'}, 'Roman lays his keys and debit card on the table facing both the legal freeze and San Francisco squarely')}",
        "",
        "Hannah rotates the laptop smoothly so page four faces him, tapping paragraph twelve twice with her pen.",
        "",
        "HANNAH",
        f"Look right there under penalty of perjury. Tarek swore to a Clark County judge at four-forty-five today that he remained a loyal co-instructor and never incorporated a competing coaching entity prior to Sunday October twenty-fifth. Remember the Nevada Secretary of State filing I laid on that diner Formica Saturday night? Apex Social LLC, filed and paid October twenty-first, four days before he walked out. {sc('W', 'object', 'obj_perjury_affidavit', 75, {'spatial_location': 'bootcamp_penthouse_table', 'functional_or_digital_state': 'page_4_sworn_denial_contradicted_by_oct_21_apex_social_llc_filing'}, 'Hannah spots Tarek fatal perjury contradiction on page four of the civil petition')}",
        "",
        "She slides a clean printed copy of the October 21 LLC timestamp right beside his debit card.",
        "",
        "HANNAH",
        "Walk that into Clark County court tomorrow morning with an attorney, and Tarek's freeze doesn't just dissolve, he eats sanctions and a perjury referral. Or you forfeit the frozen escrow, pay your lease exit out of personal savings, let Velvet die tonight, and walk out of Las Vegas broke and completely free. Only catch? Dante's Miami buyers already have Dennis's old email on that mirrored list, and Dante's PI starts digging into Rio at sunrise.",
        "",
        "She sets her pen down cleanly and picks up Marcus's folded Phoenix business card from beside the tea mugs, flipping it over to write a clean street address and apartment number on the blank white back.",
        "",
        "HANNAH",
        f"Now here's your honest answer with zero Vegas spin, Halek. Tomorrow at seven-thirty I'm getting on my plane to San Francisco, finishing this co-byline cleanly with Claire, and serving my six months of probation without whining once. I'm not moving into a Strip penthouse, and I'm not waiting around for a miracle. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'razor_alert_clarity -> candid_steady_resolve', 'social_relational': 'sets_clean_adult_terms_and_gives_roman_her_real_san_francisco_address'}, 'Hannah gives Roman her real San Francisco address without melodrama or illusion')}",
        "",
        "She slides the card across the glass until it touches his penthouse keys, eyes warm and completely clear.",
        "",
        "HANNAH",
        f"That's my actual apartment in Noe Valley, Roman. Good coffee on the corner, terrible parking, zero bottle service. Decide by morning whether you're fighting Tarek and Dante in Clark County court or burying Velvet for good. When you're actually done with Nevada, you know which bell to ring. {sc('W', 'object', 'obj_sf_address_card', 50, {'spatial_location': 'penthouse_glass_table_beside_keys', 'functional_or_digital_state': 'hannah_real_noe_valley_address_written_on_marcus_card'}, 'Hannah leaves her real San Francisco address on Marcus business card')}",
    ])
    b28 = {
        "turn_metadata": {
            "beat_id": 28,
            "scene_title": "The Frozen Ledger",
            "location_id": "loc_bootcamp_penthouse",
            "in_world_timestamp": "2026-10-26T22:15:00Z",
            "in_world_day_label": "Monday, Oct 26, 2026 | 10:15 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "30 minutes",
            "calendar_check": "Advances +30m monotonically from 21:45:00Z to 22:15:00Z; moved from penthouse bedroom to cleared glass dining table.",
            "why_cut_here": "Cuts on the exact Chunk 3 finale cliffhanger: Hannah hands Roman airtight October 21 perjury leverage against Tarek's $18,400 freeze, flags Dante's Miami alumni-list threat to Dennis and sunrise Rio PI, and slides her real Noe Valley San Francisco address across the glass beside his penthouse keys.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants clarity on both the legal ambush and their future outside Nevada; Hannah wants Roman to choose his exit cleanly without illusion while keeping her own life in San Francisco intact.",
                    "what_if_they_fail": "Walking away leaves Dennis's email exposed to Dante's Miami syndicate and lets Tarek keep $18,400 via perjury; fighting keeps Roman anchored in Nevada fighting an ugly multi-front legal war.",
                    "why_now": "Nine hours before Hannah's 7:30 AM flight and sunrise when Clark County court opens and Dante's PI begins knocking on Rio doors.",
                },
                "value_charge_flip": "trapped by $18,400 freeze -> armed with lethal October 21 perjury weapon AND facing a genuine adult horizon in San Francisco",
                "active_opposition_and_clock": "Clark County court opens 8:30 AM Tuesday; Dante's Miami syndicate validating Dennis's and alumni's emails; Dante's Rio PI starting at sunrise; Hannah's 7:30 AM flight.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Tarek's perjury gives Roman a clean weapon to crush the freeze, yet fighting Dante's Miami syndicate and PI pulls Roman back into Nevada's trenches just as Hannah flies home to San Francisco. SHOULD: Choose whether real integrity means protecting his former students one last time in court or letting Velvet die completely tonight.",
            "pressure_and_dilemma": "Two genuinely costed horns for Chunk 4: (1) Stay in Las Vegas to file a Clark County perjury counter-motion, break the $18,400 freeze, and hunt down Dante's Miami database breach to shield Dennis and Marcus; OR (2) Surrender the frozen escrow, pay the lease exit out of personal savings, and walk out of Nevada broke and clean toward San Francisco.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek's sworn October 25 affidavit directly contradicts his October 21 Apex Social LLC filing, handing Roman lethal counter-leverage while Dante's Miami sale threatens Dennis's privacy.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Fully disarmed; Hannah offers her real Noe Valley address cleanly with zero games or romantic illusion.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Silver ring remains forgotten on the coaster; Marcus's card with Hannah's real address replaces the old Vegas toggle prop.",
                },
                {
                    "trigger_id": "trg_consent_alias_protocol",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Although Pacific Monthly's escrow protects Dennis in print, Dante's Miami sale of the mirrored alumni CSV creates a brand-new off-Strip exposure threat to Dennis's personal email.",
                },
                {
                    "trigger_id": "trg_surveillance_chain_gambit",
                    "status": "active_latent",
                    "targets": ["npc_valeria", "npc_hannah", "npc_tarek"],
                    "interaction_or_collision": "Valeria's redacted memo and Devon's Zelle hash remain live leverage if Roman escalates against Dante's PI and Miami broker.",
                },
                {
                    "trigger_id": "trg_disclosure_firewall_pact",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_claire", "npc_dennis"],
                    "interaction_or_collision": "Hannah explicitly upholds her six-month probation and Tuesday flight home to finish the co-byline cleanly with Claire.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Page 4 of Tarek's civil petition contains blatant perjury contradicted by his Oct 21 Apex Social LLC filing", "Dante sold the mirrored alumni list to Miami and hired a Rio PI", "She just gave Roman her real Noe Valley, San Francisco address"],
                    "falsely_believes": ["Roman might choose to walk away broke tonight rather than spend another week in Clark County court"],
                    "hides": ["Quiet, fierce hope that Roman actually rings her Noe Valley bell once Nevada is finished cleanly"],
                    "must_not_know": ["What specific Rio promoter contact Dante's PI is interviewing at sunrise"],
                    "nested_tom": ["Hannah believes Roman knows she meant every single word about zero bottle service and real daylight."],
                },
                "npc_tarek": {
                    "knows": ["The $18,400 hold posted cleanly on Velvet Bootcamp LLC"],
                    "falsely_believes": ["His sworn statement on page four is completely safe from rapid contradiction"],
                    "hides": ["Exhausted unease over the $1,500 legal retainer on his credit card"],
                    "must_not_know": ["Hannah already handed Roman the timestamped October 21 Nevada Secretary of State filing contradicting page four"],
                    "nested_tom": ["Tarek believes Roman is scrambling to cover his penthouse rent tonight."],
                },
                "npc_dante": {
                    "knows": ["His PI is scheduled to interview an old 2024 Rio promoter runner at 8:00 AM Tuesday", "Miami broker is validating the mirrored Velvet alumni CSV overnight"],
                    "falsely_believes": ["Roman has zero knowledge of the Miami sale or the PI yet"],
                    "hides": ["Irritation that Valeria's Strip ban cost him three regular weekend tables"],
                    "must_not_know": ["Valeria already tipped Roman off via voice memo at 9:45 PM"],
                    "nested_tom": ["Dante believes Valeria is too busy with Tuesday's compliance review to care what he does off-Strip."],
                },
                "npc_dennis": {
                    "knows": ["Asleep in San Jose feeling genuinely proud after his unscripted coffee with Maya"],
                    "falsely_believes": ["His contact information is completely safe after Velvet closed"],
                    "hides": ["Planning to invite Maya to a weekend vintage hi-fi fair"],
                    "must_not_know": ["His email is inside the mirrored alumni CSV currently being validated by a Miami bootcamp broker"],
                    "nested_tom": ["Dennis believes Tarek and Dante are completely finished."],
                },
            },
            "cause_and_effect": "Beat 27 bank freeze and Valeria warning -> Because Hannah audits page four of Tarek's civil petition and pairs it with Saturday's October 21 LLC filing, Roman gains airtight perjury leverage just as Hannah sets her real Noe Valley address beside his penthouse keys -> Sets up Chunk 4's decisive Tuesday morning crossroads: crush Tarek's perjury and stop Dante's Miami breach, or walk out of Nevada broke and free.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Cancel her flight again to stay and fight Roman's legal battle beside him.",
                    "original_chosen_reaction": "Hand him the exact October 21 perjury weapon, state cleanly that she is still flying home at 7:30 AM to serve her probation and finish her piece, and give him her real Noe Valley address on Marcus's card.",
                    "new_light_reframe": "Protects both characters' adult autonomy and creates genuine longing anchored in real-world craft and integrity.",
                    "voice_fingerprint_check": "Dry, grounded San Francisco specificity ('Noe Valley', 'good coffee on the corner, terrible parking, zero bottle service').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Looking at Hannah's handwritten Noe Valley address touching his penthouse keys crystallizes the exact divide between Vegas theater and a real life.",
                    "whole_life_pressure": "Tomorrow morning brings simultaneous deadlines: 7:30 AM airport farewell, 8:30 AM Clark County court opening, $14,000 lease exit, and Dante's sunrise PI.",
                    "sensory_perceptions": {
                        "sight": "Ink handwriting on the back of Marcus's Phoenix card touching the brass penthouse keys; page four glowing on the laptop.",
                        "hearing": "Soft hum of Las Vegas thirty floors below the glass.",
                        "touch_and_kinesthetics": "Cool paper edge of the October 21 LLC printout beside his fingers.",
                        "smell": "Cooling black tea and crisp desert night air.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["The very first night of this weekend on the lounge terrace when he thought winning a wager meant winning a room."],
                    "emotions": {
                        "surface_emotion": "sharp_quiet_resolve",
                        "hidden_underlying_emotion": "deep_unforced_certainty_that_noe_valley_is_worth_finishing_nevada_cleanly",
                    },
                    "needs": ["Decide before sunrise whether to break Tarek's perjury freeze and neutralize Dante's Miami alumni leak or surrender the escrow and leave Nevada behind"],
                    "intentions": "Awaiting player move for Chunk 4 (Tuesday morning).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Refusing to erase her own career or demand a promise keeps what they built completely clean.",
                    "whole_life_pressure": "Alarm set for 5:30 AM to reach McCarran Airport ahead of her 7:30 AM San Francisco boarding.",
                    "sensory_perceptions": {
                        "sight": "Roman's steady hand resting inches from her written Noe Valley address and the penthouse keys.",
                        "hearing": "Distant siren fading down the Strip.",
                        "touch_and_kinesthetics": "Warmth of her knit sweater; calm steadiness in her palms.",
                        "smell": "Earl Grey tea and night air.",
                        "taste": "Clean stillness.",
                    },
                    "triggered_memories": ["Walking up 24th Street in Noe Valley on a foggy Sunday morning wishing she had someone real to share the quiet with."],
                    "emotions": {
                        "surface_emotion": "candid_grounded_warmth",
                        "hidden_underlying_emotion": "hopeful_quiet_anticipation_that_he_actually_rings_that_bell_in_san_francisco",
                    },
                    "needs": ["Get six hours of sleep before her 7:30 AM flight and let Roman make his Tuesday decision on his own feet"],
                    "intentions": "Let the address sit beside his keys without adding a single extra plea.",
                    "internal_monologue": "Page four hands him Tarek on a silver platter if he wants to fight, and that card gives him a real door to knock on when Nevada is over. No scripts, no silver rings. Your move in the morning, Halek.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s28},
        "player_handoff": {
            "active_dilemma": "Hannah uncovered blatant perjury on page four of Tarek's civil petition (contradicted by his October 21 Apex Social LLC filing), warned that Dante's Miami buyers now hold Dennis's old email and Dante's PI moves on Rio at sunrise, and slid her real Noe Valley San Francisco address beside your penthouse keys ahead of her 7:30 AM flight.",
            "prompt": "When Tuesday dawns after Hannah boards for San Francisco, do you walk into Clark County court to shatter Tarek's perjury freeze and stop Dante's Miami alumni leak, or forfeit the frozen $18,400, bury Velvet tonight, and leave Nevada broke and free?",
        },
    }
    beats.append((p28, b28))

    return beats


CHUNK_03_ARC_SUMMARY = {
    "chunk_index": 3,
    "beat_range": "17-28",
    "timespan": "2026-10-26T00:02:00Z -> 2026-10-26T22:15:00Z",
    "summary": (
        "After midnight Monday, Roman opened his unredacted March 2024 Rio vouchers for Hannah, revealing Tarek co-signed "
        "a twenty percent promoter draw, and traced the 8:15 PM elevator still watermark (ANX-ELV-04) to bribed clerk "
        "Devon Reyes, who confessed on tape to a $500 Zelle payment from Dante Morales's Scottsdale shell. At 7:00 AM, "
        "Hannah disclosed their evening upfront to Claire Bennett, accepting six-month co-byline probation for written "
        "first-name escrow protecting Dennis once Roman uploaded raw Rio files. At 8:04 AM, Claire shattered Tarek's "
        "whistleblower story live. Before Monday noon on the Mirage terrace, Dante betrayed Tarek, Valeria delivered a "
        "redacted breach memo, and Roman surrendered his VIP card. After an unscripted evening, Hannah uncovered perjury "
        "inside Tarek's $18,400 bank freeze beside Valeria's Miami-leak warning, leaving Roman her Noe Valley address."
    ),
}


def main() -> None:
    # Load reproducibly from Chunk 2 checkpoint (beat_count == 16).
    # If world_state.json is missing or beat_count != 16, rebuild Chunk 2 cleanly first.
    state_file = OUT_DIR / "world_state.json"
    if state_file.exists():
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)
        if engine.beat_count != 16:
            import build_chunk_02

            build_chunk_02.main()
            engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    else:
        import build_chunk_02

        build_chunk_02.main()
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 16, f"Expected Chunk 2 checkpoint beat_count == 16, got {engine.beat_count}"

    beats = build_chunk_03_beats()
    assert len(beats) == 12, f"Expected 12 beats in Chunk 3, got {len(beats)}"

    chunk3_visible_words = 0
    chunk3_words_with_notes = 0
    per_beat_metrics: list[dict[str, Any]] = []

    for offset, (player_input, beat_json) in enumerate(beats, start=17):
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
        chunk3_visible_words += rec["visible_words"]
        chunk3_words_with_notes += rec["total_words_with_notes"]
        per_beat_metrics.append({
            "beat_id": offset,
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            **v.metrics,
        })

    assert engine.beat_count == 28, f"Expected 28 cumulative beats, got {engine.beat_count}"
    assert len(engine.beat_log) == 28, f"Expected 28 beat_log entries, got {len(engine.beat_log)}"

    # Append factual ~120-word Chunk 3 chronicle summary to engine.arc_summaries
    engine.arc_summaries.append(CHUNK_03_ARC_SUMMARY)

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=4,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_04_handoff.md",
    )

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active", "suppressed")
    ]
    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "chunk_03_beats": len(beats),
        "chunk_03_visible_words": chunk3_visible_words,
        "chunk_03_words_with_notes": chunk3_words_with_notes,
        "total_visible_words_all_28": total_visible_words,
        "total_words_with_notes_all_28": total_words_with_notes,
        "approx_visible_tokens_all_28": sp_info["approx_visible_tokens"],
        "arc_summary_word_count": len(CHUNK_03_ARC_SUMMARY["summary"].split()),
        "active_or_suppressed_triggers_count": len(active_triggers),
        "all_triggers": {tid: tr.status for tid, tr in engine.triggers.items()},
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "qa_items": qa_info["total_qa_items"],
        "per_beat_metrics": per_beat_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_03.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": str(sp_info["out_path"]),
            "benchmark_qa": str(qa_info["out_path"]),
            "chunk_04_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 03 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

