"""Build, validate, fold, and export Chunk 18 - Season 4 Finale: Both Sides of
the Page (Beats 241-256) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 17 checkpoint (beat_count == 240), rebuilding Chunk 17 first
if world_state.json is absent or not at beat 240.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/mnt/nvme/emobench/humaneness-long/longform-storytree")
OUT_DIR = REPO_ROOT / "rpg_rollouts" / "01_appalachian_graduate_fellowship"
for _p in (str(REPO_ROOT), str(OUT_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from rpg_pipeline.rollout_runner import (
    export_benchmark_qa,
    export_human_screenplay,
    generate_subagent_handoff_pack,
)
from rpg_pipeline.state_engine import RPGStateEngine, extract_inline_state_changes
from rpg_pipeline.validators import validate_beat


def sc(
    *,
    layer: str,
    entity_type: str,
    entity_id: str,
    magnitude: int,
    changes: dict[str, Any],
    cause: str,
    trigger_id: str | None = None,
    targets: list[str] | None = None,
) -> str:
    """Format a guaranteed-valid inline state_change JSON object for screenplay_beat.script."""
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


def build_beats_241_to_244() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 241-244 (Mon Mar 29, 1:15 PM -> 3:10 PM)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 241: Mon Mar 29, 2027 - 1:15 PM | NEUP Assembly Anteroom | "The Acting Desk Letter"
    # =========================================================================
    p241 = (
        "Advancing sixty minutes across the Charles River on the Red Line to 1:15 PM Monday, March twenty-ninth "
        "inside New England University Press's quiet oak anteroom in Cambridge forty-five minutes before the "
        "closing forum convenes, I set my bound Chapters Three and Four proofs beside my intact October 2028 Bern "
        "censure slip (eighteen and a half honest months remaining, one hundred percent pre-October-2028 press "
        "royalties escrowed) while Dr. Nora Lindholm opens a low-volume speaker link to Claire Hargrove, Chief "
        "Examiner Martha Delgado, Dr. Rachel Solis, and Assistant AG Catherine Walsh outside Moakley Courtroom "
        "Twelve fifteen minutes before Judge Takahashi reconvenes. Keeping strictly quiet behind my unpaid author "
        "rail as Prof. Gert breaks in from Montpelier with the exact Washington signature on Steven Alcott's CMS "
        "hold letter, I watch conservative board skeptic Prof. Patricia Brennan step cleanly into the anteroom "
        "and clash hard with Nora before two o'clock even strikes."
    )
    s241 = "\n".join([
        "INT. NEW ENGLAND UNIVERSITY PRESS ANTEROOM - AFTERNOON",
        "",
        "Afternoon sun crosses tall leaded panes. Konrad sits quietly beside Miriam and his intact Bern slip as Nora holds her phone low beside Prof. Gert's Montpelier voice and Moakley's hallway line. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_neup_anteroom",
            magnitude=25,
            changes={
                "lighting": "bright_monday_march_glare_across_cambridge_oak",
                "atmosphere": "taut_cross_river_coordination_before_twin_130pm_and_2pm_clocks",
            },
            cause="Konrad, Miriam, and Nora arrive in Cambridge ahead of NEUP's 2:00 PM forum while Boston prepares for Moakley's 1:30 PM reconvene",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Fifteen minutes to Moakley, Boston, and hear what Montpelier's unpaid senior fellow just pulled off the Federal Register! Pension still permanently gone, Tobias Marsh one hundred percent zero-contact inside Burlington chambers under Judge Morales, and read the signature line at the bottom of Steven Alcott's 'emergency Washington CMS Subsidy Pass-Through Hold Letter'!",
        "That letter is NOT signed by the CMS Administrator or any federal waiver director! It is a preliminary, non-binding staff technical inquiry signed by an Acting Regional Waiver Desk Officer triggered SOLELY by Northstar's OWN March twenty-third Amended Supplement, Equation Four!",
        "",
        "CATHERINE WALSH (OVER SPEAKER)",
        "Thank you, Arthur! Alcott is waving a routine regional staff inquiry sparked by his OWN client's truncated Equation Four and trying to dress it up as a federal funding cutoff! Martha and I are marching back into Courtroom Twelve with Rachel's untruncated sixty-one-thousand-row sheet right now; stream the public courtroom audio from your hallway at one-thirty, Nora, while we shut Alcott down! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_catherine_walsh",
            magnitude=25,
            changes={
                "knowledge_gained": "alcott_cms_hold_letter_is_non_binding_regional_staff_inquiry_triggered_by_northstar_own_equation_4",
                "emotional": "focused_urgency -> razor_litigator_clarity",
            },
            cause="Prof. Gert uncovers the non-binding regional staff signatory on Northstar's Washington CMS letter fifteen minutes before 1:30 PM",
        ),
        "",
        "The oak anteroom door swings open. Prof. Patricia Brennan halts two paces inside, eyeing Nora's glowing screen with flinty academic ire. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_patricia_brennan",
            magnitude=25,
            changes={
                "emotional": "skeptical_vigilance -> sharp_institutional_rebuke",
            },
            cause="Brennan catches Nora coordinating live with Boston's federal courtroom inside NEUP's anteroom before the 2:00 PM academic forum",
        ),
        "",
        "PROF. PATRICIA BRENNAN",
        "Shut that courtroom telephone off this instant, Dr. Lindholm! I changed my view on truncation bias Friday because Professor Samuel Osei found sixty-one thousand missing rows in plain math, NOT so New England University Press could turn into an auxiliary war room for the Massachusetts Attorney General!",
        "Bring one whisper of Moakley Courthouse politicking into Chair Kowalczyk's assembly chamber at two o'clock, and I move personally to adjourn print lock until autumn! Listen to public federal audio out in the vestibule if you must, then walk through those oak doors carrying nothing except chalk and untruncated arithmetic!",
        "",
        "NORA",
        "Easy, Professor Brennan, I am muting Boston right now! Nobody is turning your assembly chamber into a courthouse annex, though I hope you hold Mr. Ferrara to the exact same rule when he walks in here straight from Judge Takahashi's lectern carrying twelve red-sealed pages!",
        "",
        "MIRIAM",
        "Fair boundary, Professor Brennan, and accepted cleanly. We step out to the public vestibule for fifteen minutes to hear Judge Takahashi's one-thirty bench, and at one-fifty-five we walk into your assembly chamber carrying zero politics and nothing except verifiable numbers. Keep the seal unbroken until two sharp.",
        "",
        "Brennan gives Miriam one curt, grudging nod and steps back into the assembly chamber.",
    ])
    beats.append((p241, {
        "turn_metadata": {
            "beat_id": 241,
            "scene_title": "The Acting Desk Letter",
            "location_id": "loc_neup_anteroom",
            "in_world_timestamp": "2027-03-29T13:15:00Z",
            "in_world_day_label": "Monday, Mar 29, 2027 - 1:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour",
            "calendar_check": "Advances monotonically +1h 00m from Beat 240 (Mon Mar 29 12:15 PM) to Mon Mar 29 1:15 PM.",
            "why_cut_here": "Exposes the exact non-binding flaw in Alcott's CMS hold letter 15 minutes before Moakley reconvenes while inserting genuine non-polite institutional friction from Prof. Patricia Brennan guarding NEUP's academic boundary.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Walsh and Delgado need verifiable proof to dismantle Alcott's CMS letter at 1:30 PM while Brennan demands Nora keep federal courthouse politics cleanly outside NEUP's 2:00 PM forum",
                    "what_if_they_fail": "Alcott spooks Judge Takahashi into delaying past Holdings' 6:00 PM Merrimack axe OR Brennan moves to adjourn NEUP's print lock over academic-neutrality breach",
                    "why_now": "1:15 PM Monday March 29 - fifteen minutes before Moakley Courtroom Twelve reconvenes and forty-five minutes before Osei breaks Ferrara's red seal",
                },
                "value_charge_flip": "cross_river_coordination: scrambled -> sharpened_with_strict_academic_firewall",
                "active_opposition_and_clock": "1:30 PM Moakley reconvene (15 min) + 2:00 PM NEUP sealed 12-page audit (45 min) + 6:00 PM Novak $28M axe.",
                "someone_behaves_badly": "Prof. Patricia Brennan cuts sharply into Nora inside the anteroom, threatening to move for an autumn adjournment if Boston litigation spills into NEUP's chamber.",
            },
            "core_problem": "Two separate institutions (Moakley Federal Court and NEUP's Open Forum) share one mathematical equation while fiercely guarding their independent standards.",
            "pressure_and_dilemma": "Defeat Alcott's Washington CMS bluff in fifteen minutes without violating Patricia Brennan's strict academic-neutrality boundary in Cambridge.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora balances fierce open-math vigilance against Brennan's sharp boundary warning."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire prepares to re-enter Moakley Courtroom Twelve with Gert's CMS signatory catch."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "firing", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado pairs Gert's non-binding inquiry proof with Rachel's untruncated sheet at 1:30 PM."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano holds row one at Moakley ahead of 1:30 PM and Baystate's March 31 cliff."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "active_latent", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk prepares NEUP's assembly chamber for 2:00 PM sharp."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "firing", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Novak sits beside Castellano with 4 hours 45 minutes left before Holdings' 6:00 PM credit axe."},
                {"trigger_id": "trg_open_forum_empirical_falsification_bar", "status": "active_latent", "targets": ["npc_samuel_osei"], "interaction_or_collision": "Osei keeps Ferrara's 12-page counter-appendix sealed on the mahogany blotter until 2:00 PM."},
            ],
            "who_knows_what": {
                "npc_patricia_brennan": {
                    "knows": ["Nora was listening to Boston's federal counsel team inside NEUP's anteroom", "Osei caught 61,000 truncated shift workers Friday", "Ferrara delivered a sealed 12-page counter-appendix"],
                    "falsely_believes": ["Nora may try to cite federal court rulings instead of pure mathematics inside NEUP's 2:00 PM session"],
                    "hides": ["Genuine respect for Miriam's calm de-escalation and Konrad's zero-royalty restraint"],
                    "must_not_know": ["What Judge Takahashi is about to rule in Moakley Courtroom Twelve at 1:30 PM"],
                    "nested_tom": ["Brennan wants Nora to know that her vote is earned strictly by untruncated equations, never by courtroom headlines"],
                },
                "npc_catherine_walsh": {
                    "knows": ["Alcott's CMS hold letter is a non-binding regional staff inquiry triggered solely by Northstar's own March 23 Equation 4 filing"],
                    "falsely_believes": ["Exposing the Acting Desk Officer signature will immediately secure Judge Takahashi's bench denial at 1:30 PM"],
                    "hides": ["Sharp focus guarding against any last-minute stay tactic from Alcott"],
                    "must_not_know": ["That Ferrara will ask Judge Takahashi to hold his ruling until Osei audits the 12-page appendix across the river"],
                    "nested_tom": ["Walsh believes Judge Takahashi will resent Alcott trying to pass off a self-triggered staff inquiry as a federal funding cutoff"],
                },
            },
            "cause_and_effect": "Beat 240 cross-river split -> Because Prof. Gert traces Alcott's CMS hold letter to a non-binding regional staff desk while Brennan enforces strict academic walls in Cambridge -> Walsh enters Moakley armed for 1:30 PM while Konrad, Miriam, and Nora clear NEUP's anteroom cleanly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_patricia_brennan",
                    "obvious_cliche_reaction": "Enters smiling warmly now that she flipped against Ferrara on Friday.",
                    "original_chosen_reaction": "Snaps sharply at Nora over Boston courthouse calls inside NEUP's anteroom, threatening an autumn adjournment unless the 2:00 PM forum stays strictly mathematical.",
                    "new_light_reframe": "Preserves Brennan's fierce institutional independence so winning her concurring print-lock vote later carries real weight.",
                    "voice_fingerprint_check": "Acid academic precision ('auxiliary war room', 'nothing except chalk and untruncated arithmetic').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined calm honoring both his intact Oct 2028 Bern rail and Brennan's academic boundary without defensiveness.",
                    "whole_life_pressure": "Forty-five minutes until Osei breaks the red seal on Ferrara's twelve-page untruncated counter-appendix.",
                    "sensory_perceptions": {"sight": "Afternoon glare across leaded glass and Brennan's stern silver spectacles", "hearing": "Prof. Gert's dry voice over Nora's muted speaker followed by Brennan's sharp rebuke", "touch_and_kinesthetics": "Bound Chapters 3-4 proofs resting flat under his palm beside his Bern slip", "smell": "Old mahogany polish and dry chalk", "taste": "Faint trace of courthouse coffee"},
                    "triggered_memories": ["Beat 222 sitting quietly before Brennan's skepticism inside NEUP's horseshoe"],
                    "emotions": {"surface_emotion": "austere steady composure", "hidden_underlying_emotion": "quiet appreciation for Brennan keeping the university press genuinely independent"},
                    "needs": ["Monitor Moakley's 1:30 PM public audio from the vestibule before entering NEUP's assembly chamber cleanly at 1:55 PM"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; effortlessly respects Brennan's institutional pride without yielding ground.",
                    "whole_life_pressure": "Stowe dissertation stamped and safe; balancing two live clocks across the Charles River.",
                    "sensory_perceptions": {"sight": "Nora's bristle easing at Miriam's calm hand gesture", "hearing": "Brennan's curt nod before the oak door swings shut", "touch_and_kinesthetics": "Stamped Stowe receipt tucked cleanly in her satchel", "smell": "Cambridge wood and crisp March air", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 215 mediating friction between Nora and Evelyn Park over Bernard Kowalczyk"],
                    "emotions": {"surface_emotion": "composed diplomatic warmth", "hidden_underlying_emotion": "sharp anticipation for both Judge Takahashi and Prof. Osei"},
                    "needs": ["Step into the public vestibule for Moakley's 1:30 PM stream and return cleanly to NEUP by 1:55 PM"],
                    "intentions": "Keep NEUP's academic boundary spotless while listening to Moakley from the vestibule.",
                    "internal_monologue": "Patricia Brennan is right to guard this press from courtroom cheerleading. Fifteen minutes in the vestibule for Judge Takahashi, then pure math at two.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause running razor-hot against Ferrara's sealed 12 pages.",
                    "whole_life_pressure": "Stung for half a second by Brennan's rebuke before locking back onto pure econometrics.",
                    "sensory_perceptions": {"sight": "Phone screen dimmed cleanly as she slips it into her tweed pocket", "hearing": "Walsh confirming she has Gert's Acting Desk Officer catch", "touch_and_kinesthetics": "Dry chalk dust on her fingertips from preparing her notebook", "smell": "Library oak", "taste": "Sharp espresso"},
                    "triggered_memories": ["Beat 234 Brennan saying truncation bias is not an academic opinion"],
                    "emotions": {"surface_emotion": "clipped controlled poise", "hidden_underlying_emotion": "fierce eagerness to open Ferrara's twelve red-sealed pages at 2:00 PM"},
                    "needs": ["Verify Moakley's 1:30 PM bench from the vestibule and enter NEUP at 1:55 PM purely on mathematical grounds"],
                    "intentions": "Step into the vestibule with Konrad and Miriam to stream Moakley's public audio cleanly.",
                    "internal_monologue": "Fine, Patricia, zero courthouse speeches inside your chamber. Let Julian Ferrara walk in here at two and explain his risk weights on pure chalk.",
                },
                {
                    "character_id": "npc_patricia_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years of university-press fiduciary independence guarding against political theater.",
                    "whole_life_pressure": "Worried that a messy afternoon could still expose NEUP's endowment if the forum looks partisan.",
                    "sensory_perceptions": {"sight": "Konrad's intact Bern slip lying face-up beside his bound proofs", "hearing": "Miriam conceding her boundary immediately without sarcasm", "touch_and_kinesthetics": "Silver spectacles folded crisp against her collar", "smell": "Mahogany and book glue", "taste": "Plain black tea"},
                    "triggered_memories": ["Beat 222 voting NO out of fiduciary caution before Osei uncovered column 19"],
                    "emotions": {"surface_emotion": "flinty institutional authority", "hidden_underlying_emotion": "grudging respect for Miriam's poise and Konrad's restraint"},
                    "needs": ["Ensure NEUP's 2:00-5:00 PM session stands 100% on mathematical rigor independent of Boston litigation"],
                    "intentions": "Return to the assembly chamber beside Chair Kowalczyk and Prof. Osei ahead of 2:00 PM.",
                    "internal_monologue": "Ms. Hale knows how to keep a scholar's room clean. Let us see whether Mr. Ferrara's twelve pages survive Professor Osei's audit.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_catherine_walsh",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-focused federal trial readiness heading into 1:30 PM.",
                    "whole_life_pressure": "Holdings' 6:00 PM Merrimack Valley axe leaves zero room for multi-day advisement.",
                    "sensory_perceptions": {"sight": "Moakley Courtroom Twelve oak doors opening", "hearing": "Martha Delgado whispering page citations beside Rachel Solis", "touch_and_kinesthetics": "Gert's Federal Register printout tucked atop her trial binder", "smell": "Courthouse polish", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 239 Takahashi denying Alcott's Motion to Strike"],
                    "emotions": {"surface_emotion": "cool federal command", "hidden_underlying_emotion": "determined urgency for 900 Merrimack nurses"},
                    "needs": ["Expose the non-binding Acting Desk Officer letter at 1:30 PM and secure same-day bench denial"],
                    "intentions": "Step up to Massachusetts's counsel table in Courtroom Twelve at 1:30 PM sharp.",
                    "internal_monologue": "A self-triggered regional staff inquiry dressed up as a federal funding cutoff. Judge Takahashi is going to eat this alive.",
                    "offscreen_activity": "Walks back into Moakley Courtroom Twelve with Martha Delgado, Claire Hargrove, Rachel Solis, Victor Castellano, and Gregory Novak carrying Prof. Gert's Federal Register verification.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "100% absolute zero-contact First Circuit clerkship firewall intact under Judge Morales.",
                    "whole_life_pressure": "Drafting an unrelated Vermont property-easement bench memo in Burlington.",
                    "sensory_perceptions": {"sight": "Burlington chambers desk", "hearing": "Quiet corridor footsteps", "touch_and_kinesthetics": "Fountain pen steady on yellow legal pad", "smell": "Paper and tea", "taste": "Green tea"},
                    "triggered_memories": ["Beat 217 locking absolute zero contact the second Northstar entered federal court"],
                    "emotions": {"surface_emotion": "disciplined judicial calm", "hidden_underlying_emotion": "quiet hope for his friends on March 29"},
                    "needs": ["Keep Judge Morales's First Circuit firewall 100% spotless until every federal docket closes"],
                    "intentions": "Finish afternoon bench memos in Burlington with zero contact to Boston or Cambridge.",
                    "internal_monologue": "Zero contact until every federal appeal clock is dead. That is how you keep a court clean.",
                    "offscreen_activity": "Remains in Burlington appellate chambers maintaining 100% absolute zero-contact First Circuit isolation.",
                },
            ],
        },
        "screenplay_beat": {"script": s241},
        "player_handoff": {
            "active_dilemma": "Prof. Gert exposed Alcott's CMS hold letter as a non-binding regional staff inquiry triggered by Northstar's own Equation 4, while Prof. Brennan enforced a strict academic wall inside NEUP's anteroom.",
            "prompt": "Step into NEUP's public vestibule at 1:40 PM to monitor Judge Robert Takahashi's live Moakley Courtroom Twelve reconvene before NEUP's 2:00 PM forum opens.",
        },
    }))

    # =========================================================================
    # BEAT 242: Mon Mar 29, 2027 - 1:40 PM | Moakley Courtroom 12 (Live Public Audio) | "The Non-Binding Stamp"
    # =========================================================================
    p242 = (
        "Advancing twenty-five minutes to 1:40 PM Monday, March twenty-ninth while honoring Prof. Patricia Brennan's "
        "boundary cleanly by standing out in NEUP's stone public vestibule beside Miriam and Dr. Nora Lindholm "
        "listening silently on earphones to Moakley Federal Courthouse's live public docket audio stream, I keep "
        "my intact October 2028 Bern censure slip flat inside my coat pocket with zero words spoken toward Boston. "
        "Listening dead-still as Steven Alcott presents Northstar's Washington CMS hold letter, Assistant AG "
        "Catherine Walsh and Chief Examiner Martha Delgado unmask its non-binding regional staff signature, and "
        "Judge Robert Takahashi locks Julian Ferrara onto a razor-sharp 4:15 PM standing-recess deadline straight "
        "ahead of Holdings' six o'clock Merrimack credit axe."
    )
    s242 = "\n".join([
        "INT. MOAKLEY U.S. DISTRICT COURTHOUSE COURTROOM 12 - AFTERNOON",
        "",
        "Harbor glare hits pale oak. Steven Alcott lifts a single Washington letter before Judge Robert Takahashi opposite Walsh, Delgado, Claire, Rachel, Castellano, Novak, and Julian Ferrara. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_moakley_courtroom_12",
            magnitude=25,
            changes={
                "lighting": "high_afternoon_harbor_sunlight_across_federal_bench",
                "atmosphere": "decisive_bench_scrutiny_over_northstar_cms_pass_through_letter",
            },
            cause="Judge Robert Takahashi reconvenes Courtroom Twelve on his 1:30 PM untruncated proof ultimatum",
        ),
        "",
        "STEVEN ALCOTT",
        "Your Honor, twenty minutes ago Northstar lodged a formal Washington CMS Subsidy Pass-Through notice warning that Massachusetts's May first freeze triggers federal review of Health Connector matching dollars! Respectfully, prudence demands taking our ERISA motion under advisement for seventy-two hours while federal waiver staff complete review!",
        "",
        "CATHERINE WALSH",
        "Read the bottom line of counsel's own exhibit aloud, Your Honor! That document is NOT signed by the CMS Administrator or any federal waiver director! It is a non-binding regional staff technical inquiry triggered EXCLUSIVELY because Northstar filed a truncated Equation Four supplement last Tuesday omitting sixty-one thousand shift workers! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_cms_pass_through_hold_letter",
            magnitude=75,
            changes={
                "functional_or_digital_state": "exposed_on_federal_record_as_non_binding_acting_regional_staff_inquiry_triggered_solely_by_northstar_own_equation_4",
            },
            cause="Assistant AG Walsh proves Alcott's CMS letter carries zero binding federal authority and was self-triggered by Northstar's own filing",
        ),
        "",
        "MARTHA DELGADO",
        "Under Rutledge versus PCMA, Your Honor, a regulated vendor cannot manufacture its own federal preemption emergency by filing a truncated denominator in Washington and waving a routine staff receipt inside your courtroom! Dr. Rachel Solis's untruncated zero-PII reconciliation sits stamped on your clerk's desk right beside Baystate's fourteen-point-six and Merrimack Valley's thirteen-point-one sworn ER ledgers! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_actuarial_solvency_denominator_oath",
            trigger_id="trg_actuarial_solvency_denominator_oath",
            targets=["npc_martha_delgado"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "dismantling_self_triggered_cms_letter_before_judge_takahashi",
            },
            cause="Delgado anchors Chapter 176J Section 6(b) directly onto untruncated federal evidence",
        ),
        "",
        "Takahashi sets Alcott's letter face-down and fixes cold judicial focus straight onto Julian Ferrara at counsel table.",
        "",
        "JUDGE ROBERT TAKAHASHI",
        "A self-triggered regional staff inquiry does NOT stop a federal bench, Mr. Alcott, and I told both tables at nine-forty-five I will NOT take a six PM hospital payroll axe under advisement blindly! Mr. Ferrara, step up: I ordered Northstar's UNTRUNCATED shift-work ER-versus-copay reconciliation by one-thirty sharp. Where is it?",
        "",
        "JULIAN FERRARA",
        "Your Honor, our twelve-page untruncated five-state counter-appendix re-weighting all sixty-one thousand non-responders was couriered across the river to MIT Lead Verifier Professor Samuel Osei at New England University Press, where open verification convenes at two o'clock sharp! Give me two hours to place Professor Osei's live untruncated audit straight onto your docket before you rule!",
        "",
        "Takahashi checks the tall wall clock, his gavel hovering crisp above walnut. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_robert_takahashi",
            magnitude=50,
            changes={
                "emotional": "razor_bench_skepticism -> iron_415pm_standing_recess_ultimatum",
                "knowledge_gained": "alcott_cms_letter_is_non_binding_and_ferrara_staked_untruncated_reconciliation_on_osei_2pm_neup_audit",
            },
            cause="Takahashi refuses a multi-day advisement and locks both parties onto a 4:15 PM same-day bench ruling",
        ),
        "",
        "JUDGE ROBERT TAKAHASHI",
        "You get two hours and fifteen minutes, NOT seventy-two hours! This Court stands in recess until FOUR-FIFTEEN PM SHARP, one hour and forty-five minutes before Holdings' six o'clock credit review! At four-fifteen, Ms. Walsh and Mr. Alcott return to this room with MIT Professor Osei's untruncated finding in hand. Unless untruncated arithmetic vindicates Equation Four on the spot, I deny Northstar's ERISA injunction from the bench under Rutledge and refer Appendix C to Washington before five o'clock! Recessed until four-fifteen!",
        "",
        "The gavel cracks. Ferrara grabs his briefcase and sprints for the double doors toward Cambridge while Novak exhales beside Castellano.",
    ])
    beats.append((p242, {
        "turn_metadata": {
            "beat_id": 242,
            "scene_title": "The Non-Binding Stamp",
            "location_id": "loc_moakley_courtroom_12",
            "in_world_timestamp": "2027-03-29T13:40:00Z",
            "in_world_day_label": "Monday, Mar 29, 2027 - 1:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "25 minutes",
            "calendar_check": "Advances monotonically +25m from Beat 241 (Mon Mar 29 1:15 PM) to Mon Mar 29 1:40 PM.",
            "why_cut_here": "Dismantles Alcott's Washington CMS hold bluff cleanly in federal court and fuses BOTH Season 4 Finale arenas onto ONE single clock: Judge Takahashi sets a hard 4:15 PM standing recess awaiting Prof. Osei's live untruncated audit at NEUP, sending Ferrara racing across the Charles River straight into Konrad, Nora, and Osei's 2:00 PM chamber!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alcott wants a 72-hour advisement to let Holdings' 6:00 PM axe fall on Novak; Walsh and Delgado want an immediate bench denial; Judge Takahashi demands Osei's live untruncated verdict by 4:15 PM sharp",
                    "what_if_they_fail": "If Ferrara's 12-page untruncated appendix survives Osei's audit before 4:15 PM, Northstar rescues Equation 4 AND stalls federal court past 6:00 PM",
                    "why_now": "1:40 PM Monday March 29 - twenty minutes before NEUP's 2:00 PM red seal breaks and 2h35m before Takahashi's 4:15 PM gavel",
                },
                "value_charge_flip": "federal_delay_trap: dangerous_stall -> fused_onto_neup_2pm_math_audit",
                "active_opposition_and_clock": "2:00 PM NEUP sealed 12-page audit -> 4:15 PM Moakley bench reconvene -> 5:00 PM print lock -> 6:00 PM Novak $28M axe.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Alcott's CMS pass-through hold collapses as self-triggered boilerplate, yet Ferrara brilliantly buys a 4:15 PM window by staking federal court directly on his sealed 12-page NEUP counter-appendix.",
            "pressure_and_dilemma": "Now BOTH federal court (6:00 PM Merrimack axe + March 31 Baystate cliff) AND NEUP's 5:00 PM print lock hang simultaneously on breaking Ferrara's sealed 12-page untruncated counter-appendix before 4:15 PM!",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Listening from NEUP's vestibule, Nora knows her 2:00 PM audit now carries Boston's hospitals as well as Chapters 3-4."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire sits beside Walsh and Rachel watching Takahashi refuse multi-day advisement."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "firing", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado's Section 6(b) argument exposes Alcott's CMS inquiry as self-manufactured."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano holds row one awaiting 4:15 PM."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "active_latent", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk prepares to gavel 2:00 PM in Cambridge unaware yet of Takahashi's 4:15 PM standing recess."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "firing", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Novak gains huge relief as Takahashi explicitly refuses to stall past 6:00 PM, locking 4:15 PM sharp."},
                {"trigger_id": "trg_open_forum_empirical_falsification_bar", "status": "active_latent", "targets": ["npc_samuel_osei"], "interaction_or_collision": "Osei's 2:00 PM untruncated audit suddenly becomes decisive for both Cambridge and federal court."},
            ],
            "who_knows_what": {
                "npc_robert_takahashi": {
                    "knows": ["Alcott's CMS hold letter is a non-binding regional staff inquiry sparked by Northstar's own Equation 4", "Ferrara sent a 12-page untruncated counter-appendix to MIT Prof. Samuel Osei for 2:00 PM verification"],
                    "falsely_believes": ["Two hours and fifteen minutes is ample for Osei to confirm whether untruncated data supports or falsifies Equation 4"],
                    "hides": ["Cold impatience with corporate counsel using a 6:00 PM hospital credit axe to pressure a federal docket"],
                    "must_not_know": ["What specific synthetic scalar rho = 0.64 Ferrara embedded in pages 1-8 of his sealed counter-appendix"],
                    "nested_tom": ["Takahashi knows holding until 4:15 PM makes a same-day bench denial completely airtight on any First Circuit review"],
                },
                "npc_julian_ferrara": {
                    "knows": ["Alcott's CMS delay failed", "Takahashi locked a hard 4:15 PM bench reconvene tied directly to Osei's NEUP verification"],
                    "falsely_believes": ["His re-weighted 12-page appendix plus his genuinely valid multi-comorbidity finding can split Osei and Brennan before 4:15 PM"],
                    "hides": ["Fierce adrenaline racing across the Charles River to make NEUP's 2:00 PM opening bell"],
                    "must_not_know": ["That Nora already anticipates a synthetic re-weighting multiplier inside pages 1-8"],
                    "nested_tom": ["Ferrara knows he has one single two-hour stand left across the river"],
                },
            },
            "cause_and_effect": "Beat 241 Prof. Gert's Acting Desk Officer catch -> Because Walsh and Delgado dismantle Alcott's CMS hold bluff while Ferrara stakes his 12-page NEUP appendix -> Judge Takahashi locks a hard 4:15 PM same-day bench deadline, converging all Season 4 Finale stakes onto NEUP's 2:00 PM mahogany table.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_robert_takahashi",
                    "obvious_cliche_reaction": "Immediately bangs the gavel and throws Northstar out of court at 1:40 PM without hearing their untruncated filing.",
                    "original_chosen_reaction": "Crushes Alcott's 72-hour delay bluff cleanly while granting exactly 2 hours 15 minutes (4:15 PM sharp) for Osei's live MIT untruncated check so his same-day ruling is completely appeal-proof.",
                    "new_light_reframe": "Raises stakes astronomically: now NEUP's 2:00 PM chalkboard duel directly feeds Moakley's 4:15 PM gavel!",
                    "voice_fingerprint_check": "Incisive federal jurist cadence ('self-triggered regional staff inquiry', 'two hours and fifteen minutes, NOT seventy-two hours').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Razor calm standing in NEUP's quiet stone vestibule listening to Moakley's public audio stream with Miriam and Nora.",
                    "whole_life_pressure": "Twenty minutes until NEUP opens; both Boston and Cambridge now hinge on pure untruncated math.",
                    "sensory_perceptions": {"sight": "Cold March sun crossing NEUP's stone vestibule steps", "hearing": "Judge Takahashi's gavel cracking sharply through the public audio stream", "touch_and_kinesthetics": "Bound Chapters 3-4 proofs steady under his left arm beside his intact Bern slip", "smell": "Cool granite and damp wool", "taste": "Clean water"},
                    "triggered_memories": ["Beat 120 Dr. Annika Vogel holding Bern's strict noon cutoff with zero shortcuts"],
                    "emotions": {"surface_emotion": "still electric readiness", "hidden_underlying_emotion": "deep sober respect for Takahashi refusing to let a 6:00 PM credit axe rush justice"},
                    "needs": ["Enter NEUP's assembly chamber cleanly at 1:55 PM carrying zero courthouse speeches and full mathematical honesty"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_robert_takahashi",
                    "entity_type": "human",
                    "unconscious_effects": "Unshakeable federal bench rigor refusing procedural gamesmanship from either side.",
                    "whole_life_pressure": "Wants an appeal-proof record completed cleanly before Holdings' 6:00 PM hospital review.",
                    "sensory_perceptions": {"sight": "Ferrara sprinting for the courtroom doors while Novak exhales in row one", "hearing": "Clerk logging the 4:15 PM standing recess", "touch_and_kinesthetics": "Walnut gavel solid in his right palm", "smell": "Polished oak", "taste": "Plain water"},
                    "triggered_memories": ["Twenty years watching commercial litigators try to win preliminary injunctions via calendar delay"],
                    "emotions": {"surface_emotion": "austere judicial steel", "hidden_underlying_emotion": "quiet satisfaction boxing Alcott's delay strategy out cleanly"},
                    "needs": ["Review Prof. Osei's untruncated audit at 4:15 PM sharp and rule from the bench before 5:00 PM"],
                    "intentions": "Review Walsh's draft Rutledge order in chambers until 4:15 PM.",
                    "internal_monologue": "Two hours and fifteen minutes is fair to Northstar and fair to nine hundred nurses in Lowell. At four-fifteen the math speaks and I rule.",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath blazing steady across Causeway Street and Moakley.",
                    "whole_life_pressure": "Keeping Victor Castellano and Gregory Novak steady across the two-hour standing recess.",
                    "sensory_perceptions": {"sight": "Alcott folding his discredited CMS letter back into his briefcase", "hearing": "Novak letting out a sharp quiet breath behind her", "touch_and_kinesthetics": "Chapter 176J binder warm beneath her knuckles", "smell": "Courtroom oak", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 202 ordering her five-day Section 6(b) verification"],
                    "emotions": {"surface_emotion": "flinty disciplined control", "hidden_underlying_emotion": "fierce relief that Takahashi locked 4:15 PM well before Holdings' 6:00 PM axe"},
                    "needs": ["Coordinate with Rachel and Catherine during recess and prepare to enter Osei's finding at 4:15 PM"],
                    "intentions": "Brief Novak and Castellano calmly in the corridor while Cambridge opens at 2:00 PM.",
                    "internal_monologue": "Four-fifteen sharp, well ahead of six o'clock. Now everything rides on Samuel Osei and Nora Lindholm breaking those twelve red-sealed pages.",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Pure MIT competitive survival fighting across both sides of the Charles River simultaneously.",
                    "whole_life_pressure": "Eighteen minutes to cross the river from Seaport to Harvard Square before Osei breaks the red seal.",
                    "sensory_perceptions": {"sight": "Waiting black sedan idling outside Moakley's glass steps", "hearing": "Alcott shouting to call the second Osei finishes", "touch_and_kinesthetics": "Leather briefcase gripped tight as he hits the bright harbor wind", "smell": "Cold salt air and exhaust", "taste": "Dry espresso"},
                    "triggered_memories": ["Beat 223 waiving anonymity to enter NEUP's open forum as Named Opponent Number One"],
                    "emotions": {"surface_emotion": "controlled adrenaline", "hidden_underlying_emotion": "sharp conviction that pages 9-11 of his appendix will hit Konrad's Chapter 4 right on bone"},
                    "needs": ["Reach NEUP's assembly chamber by 2:00 PM and defend his 12-page untruncated appendix live"],
                    "intentions": "Race across the Charles River to Cambridge before Osei breaks the red wax seal.",
                    "internal_monologue": "Two hours and fifteen minutes. Even if Osei pushes back on my re-weighting scalar, pages nine through eleven are real five-state data Konrad cannot wave away.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_samuel_osei",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_forum_empirical_falsification_bar poised over twelve sealed pages.",
                    "whole_life_pressure": "Testing the chamber's live statistical terminal ahead of 2:00 PM sharp.",
                    "sensory_perceptions": {"sight": "Red wax seal intact on the mahogany blotter", "hearing": "Kowalczyk checking his pocket watch", "touch_and_kinesthetics": "Steel letter opener cold beside his notebook", "smell": "Mahogany and chalk", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 234 exposing 61,000 truncated shift workers in column 19"],
                    "emotions": {"surface_emotion": "austere biostatistical neutrality", "hidden_underlying_emotion": "intense curiosity to see what Ferrara actually put inside twelve pages"},
                    "needs": ["Unseal Ferrara's counter-appendix at 2:00 PM sharp strictly on recorded tape"],
                    "intentions": "Open the final three-hour session at 2:00 PM on the dot.",
                    "internal_monologue": "Five minutes until two. No politics, no press releases, just raw untruncated rows.",
                    "offscreen_activity": "Verifies the recorded terminal and waits beside Chair Kowalczyk, Dr. Evelyn Park, and Prof. Patricia Brennan for 2:00 PM sharp.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "100% absolute zero-contact First Circuit clerkship firewall intact under Judge Morales.",
                    "whole_life_pressure": "Reviewing Vermont municipal citations in Burlington.",
                    "sensory_perceptions": {"sight": "Burlington chambers shelves", "hearing": "Quiet afternoon radiator hum", "touch_and_kinesthetics": "Pen moving smoothly across legal pad", "smell": "Paper", "taste": "Plain water"},
                    "triggered_memories": ["Beat 217 locking absolute zero contact"],
                    "emotions": {"surface_emotion": "spotless judicial focus", "hidden_underlying_emotion": "calm trust in his friends"},
                    "needs": ["Stay 100% unreachable until all federal proceedings conclude cleanly"],
                    "intentions": "Continue Vermont appellate work completely isolated from Boston.",
                    "internal_monologue": "Keep the wall pure granite.",
                    "offscreen_activity": "Maintains 100% absolute zero-contact First Circuit isolation inside Burlington chambers.",
                },
            ],
        },
        "screenplay_beat": {"script": s242},
        "player_handoff": {
            "active_dilemma": "Judge Takahashi crushed Alcott's 72-hour CMS delay bluff and set a hard 4:15 PM standing recess awaiting MIT Verifier Samuel Osei's live untruncated verdict, sending Julian Ferrara racing across the Charles River straight into NEUP's 2:00 PM chamber.",
            "prompt": "Step inside NEUP's dark-mahogany assembly chamber at 2:05 PM carrying zero courthouse speeches as Prof. Osei breaks the red wax seal on Ferrara's 12-page Final Untruncated Counter-Appendix.",
        },
    }))

    # =========================================================================
    # BEAT 243: Mon Mar 29, 2027 - 2:05 PM | NEUP Assembly Chamber | "Breaking the Red Seal"
    # =========================================================================
    p243 = (
        "Advancing twenty-five minutes into NEUP's sunlit dark-mahogany assembly chamber at 2:05 PM Monday, March "
        "twenty-ninth with our phones powered completely off per Prof. Patricia Brennan's strict academic boundary, "
        "I take my unpaid author seat beside wholly trigger-free Miriam and Dr. Nora Lindholm, placing my bound "
        "Chapters Three and Four proofs squarely next to my intact October 2028 Bern censure slip (one hundred "
        "percent of pre-October-2028 royalties escrowed) and my MIT-verified Section Four-Point-Three erratum. "
        "Saying not a single word about Moakley Courthouse as a wind-flushed Julian Ferrara slides into Named "
        "Opponent Chair One with two minutes to spare, I watch MIT Lead Verifier Prof. Samuel Osei slice the red "
        "wax seal on Ferrara's twelve-page Final Untruncated Counter-Appendix live on recorded tape."
    )
    s243 = "\n".join([
        "INT. NEW ENGLAND UNIVERSITY PRESS ASSEMBLY CHAMBER - AFTERNOON",
        "",
        "Afternoon sun strikes dark mahogany and a humming board recorder. Prof. Samuel Osei slices the red wax seal on Ferrara's twelve-page appendix before Kowalczyk, Evelyn Park, Patricia Brennan, Konrad, Miriam, Nora, and Julian Ferrara. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_ferrara_final_12pp_counter_appendix",
            magnitude=75,
            changes={
                "functional_or_digital_state": "unsealed_live_at_205pm_containing_pages_1_to_8_rho_064_reweighting_plus_pages_9_to_11_untruncated_multi_comorbidity_74_6_percent_finding",
            },
            cause="Prof. Samuel Osei breaks the red wax seal on Ferrara's 12-page Final Untruncated Counter-Appendix live on NEUP's recorded tape",
        ),
        "",
        "PROF. BERNARD KOWALCZYK",
        "Recorded at two-zero-five PM, two hours and fifty-five minutes before our ten-day Open Named Peer-Review Forum closes permanently! Both parties' phones sit powered off per Professor Brennan's strict academic-neutrality rule, and Mr. Lindner's unpaid author rail and full pre-October-2028 royalty escrow remain spotless. Professor Osei, the red seal is broken; read the table of contents onto the tape.",
        "",
        "PROF. SAMUEL OSEI",
        "Confirmed on record: Mr. Ferrara restored all sixty-one thousand previously excluded two-quarter non-responders into his four-hundred-ten-thousand-adult five-state dataset, zero HIPAA identifiers anywhere. Proceed cleanly, Mr. Ferrara: ten minutes strictly on mathematical substance, zero courtroom rhetoric. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_forum_empirical_falsification_bar",
            trigger_id="trg_open_forum_empirical_falsification_bar",
            targets=["npc_samuel_osei"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "unsealing_and_auditing_ferrara_12_page_final_untruncated_counter_appendix",
            },
            cause="Osei places Ferrara's restored 410,000-adult dataset directly under live untruncated cross-examination",
        ),
        "",
        "Ferrara sets his fountain pen parallel to the blotter, composed and razor-sharp under Brennan's watchful spectacles.",
        "",
        "JULIAN FERRARA",
        "Thank you, Professor Osei, and zero rhetoric from my chair. Two distinct empirical proofs sit inside those twelve pages. First, pages one through eight restore every one of those sixty-one thousand lapsed shift workers and re-weight chronic non-responders using a standard commercial lapse-survival scalar, rho equals zero-point-six-four, demonstrating that pooled solvency variance still supports asymmetric copay nudges.",
        "Second, turn directly to pages nine through eleven, Mr. Lindner and Dr. Lindholm, because this finding uses ZERO synthetic weighting! Across raw untruncated five-state data for consenting working adults aged twenty-five to sixty-four managing MULTIPLE simultaneous chronic conditions, both Stage Two hypertension AND adult-onset diabetes on multi-drug schedules, plain voluntary reminder adherence does NOT hold eighty-one-point-two percent! It drops straight to SEVENTY-FOUR-POINT-SIX PERCENT, breaking Chapter Four, Section Four-Point-Four's uniform-uptake theorem!",
        "",
        "Nora flips swiftly to page four first, her pen already circling rho equals 0.64, while Patricia Brennan leans forward over page nine. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "knowledge_gained": "ferrara_pages_1_to_8_use_rho_064_scalar_while_pages_9_to_11_raise_multi_comorbidity_74_6_percent_adherence_band",
            },
            cause="Nora spots both Ferrara's commercial re-weighting scalar and his serious multi-comorbidity empirical challenge",
        ),
        "",
        "PROF. PATRICIA BRENNAN",
        "Seventy-four-point-six percent on raw untruncated multi-comorbidity cohorts without a single synthetic scalar? Hold your breath, Dr. Lindholm; that is NOT a cheap lawyer trick! Professor Osei, put BOTH pages one through eight AND pages nine through eleven straight onto your live MIT terminal right now!",
        "",
        "PROF. SAMUEL OSEI",
        "Exact plan, Patricia. Sixty minutes of live open-code computation on the chamber terminal right now, closing at three-ten sharp: Dr. Lindholm audits rho equals zero-point-six-four on the left screen while I independently replicate pages nine through eleven on the right. Nobody leaves this table until the raw rows answer!",
    ])
    beats.append((p243, {
        "turn_metadata": {
            "beat_id": 243,
            "scene_title": "Breaking the Red Seal",
            "location_id": "loc_neup_assembly_chamber",
            "in_world_timestamp": "2027-03-29T14:05:00Z",
            "in_world_day_label": "Monday, Mar 29, 2027 - 2:05 PM",
        },
        "author_simulation": {
            "time_step_duration": "25 minutes",
            "calendar_check": "Advances monotonically +25m from Beat 242 (Mon Mar 29 1:40 PM) to Mon Mar 29 2:05 PM.",
            "why_cut_here": "Unseals Ferrara's 12-page Final Untruncated Counter-Appendix with genuine intellectual steel: instead of cartoonish fraud, Ferrara splits his last stand into a flawed synthetic re-weighting scalar (pages 1-8, rho = 0.64) AND a genuinely smart, raw untruncated multi-comorbidity challenge (pages 9-11, 74.6% vs 81.2%) that immediately grips Prof. Patricia Brennan.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ferrara wants to defend page 22 via rho = 0.64 and crack Konrad's Chapter 4.4 via multi-comorbidity variance; Osei wants live raw-row verification of both claims in 60 minutes",
                    "what_if_they_fail": "If Ferrara's multi-comorbidity finding is real and Konrad gets defensive, Brennan blocks print lock; if rho = 0.64 survives, Northstar rescues Equation 4 for Moakley at 4:15 PM",
                    "why_now": "2:05 PM Monday March 29 - 2h10m before Moakley's 4:15 PM reconvene and 2h55m before NEUP's 5:00 PM print lock",
                },
                "value_charge_flip": "expected_easy_falsification: high_confidence -> genuine_two_front_empirical_test",
                "active_opposition_and_clock": "3:10 PM live terminal audit -> 4:15 PM Moakley bench -> 5:00 PM NEUP print lock.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Ferrara is genuinely brilliant: he hid a weak commercial scalar in pages 1-8 while placing a real, raw untruncated clinical-complexity finding in pages 9-11.",
            "pressure_and_dilemma": "Can Konrad and Nora tear apart rho = 0.64 cleanly without falling into defensive denial over pages 9-11 in front of Patricia Brennan and Samuel Osei?",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora zeroes in immediately on rho = 0.64 on page 4 while Osei tests pages 9-11."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire waits across the river at Moakley for Osei's audit ahead of 4:15 PM."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado awaits Osei's untruncated verification ahead of 4:15 PM."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano holds at Moakley awaiting 4:15 PM."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "firing", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk presides over the live 60-minute mathematical verification session."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "active_latent", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Novak waits at Moakley with 3h55m left before Holdings' 6:00 PM axe."},
                {"trigger_id": "trg_open_forum_empirical_falsification_bar", "status": "firing", "targets": ["npc_samuel_osei"], "interaction_or_collision": "Osei splits the terminal cleanly between auditing pages 1-8 and replicating pages 9-11."},
            ],
            "who_knows_what": {
                "npc_samuel_osei": {
                    "knows": ["Ferrara restored all 61,000 shift workers", "Pages 1-8 rely on rho = 0.64 lapse re-weighting", "Pages 9-11 claim 74.6% voluntary adherence in multi-comorbidity working adults"],
                    "falsely_believes": ["Neither side knows yet whether pages 9-11 will survive raw MIT replication"],
                    "hides": ["Genuine intellectual thrill at watching two sharp analysts collide on live raw data"],
                    "must_not_know": ["What Judge Takahashi's exact 4:15 PM standing-recess ultimatum across the river says (phones are powered off)"],
                    "nested_tom": ["Osei knows Patricia Brennan will judge Konrad harshly if he tries to sweep pages 9-11 under the rug"],
                },
                "npc_patricia_brennan": {
                    "knows": ["Phones are off honoring her neutrality rule", "Ferrara just put a raw untruncated 74.6% multi-comorbidity finding on the mahogany table"],
                    "falsely_believes": ["Konrad and Nora may become defensive now that a real flaw touches Section 4.4"],
                    "hides": ["Sharp vigilance testing whether Konrad's scholarly humility last week was real or tactical"],
                    "must_not_know": ["That Judge Takahashi set a 4:15 PM federal recess tied to Osei's audit"],
                    "nested_tom": ["Brennan thinks this single hour will reveal who truly respects empirical truth"],
                },
            },
            "cause_and_effect": "Beat 242 Takahashi's 4:15 PM recess -> Because Ferrara unseals both a synthetic rho = 0.64 defense (pages 1-8) and a genuine raw multi-comorbidity caveat (pages 9-11) -> Osei launches a 60-minute live algorithmic audit deciding both print lock and Moakley.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Submits another sloppy forged table that collapses in two minutes for a cheap hero victory.",
                    "original_chosen_reaction": "Pairs his flawed commercial re-weighting defense (pages 1-8) with a genuinely valid, raw untruncated clinical finding on multi-comorbidity adults (pages 9-11) that forces real scholarly rigor.",
                    "new_light_reframe": "Elevates the Season 4 Finale from good-vs-evil melodrama into genuine HBO-grade intellectual drama.",
                    "voice_fingerprint_check": "Crisp MIT actuary precision ('standard commercial lapse-survival scalar, rho equals zero-point-six-four', 'Stage Two hypertension AND adult-onset diabetes').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp scholarly admiration spotting immediately that pages 9-11 are not a bluff.",
                    "whole_life_pressure": "Watching both screens run while honoring Bern's unpaid rail and Brennan's strict academic wall.",
                    "sensory_perceptions": {"sight": "Red wax shards beside Ferrara's neatly typed tables and Brennan's intent silver gaze", "hearing": "Rapid keystrokes from Osei's and Nora's terminals echoing in the quiet chamber", "touch_and_kinesthetics": "Fountain pen resting dry beside his bound Chapter 4 proofs", "smell": "Mahogany and warm electronics", "taste": "Dry air"},
                    "triggered_memories": ["Beat 225 asking Nora straight where Ferrara's 40 pages actually hit bone"],
                    "emotions": {"surface_emotion": "composed forensic alertness", "hidden_underlying_emotion": "unexpected respect for Ferrara bringing real multi-comorbidity data to the final table"},
                    "needs": ["Watch the 60-minute audit cleanly and answer pages 9-11 with total empirical honesty"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; immediately recognizes that multi-drug chronic schedules actually fit her own Stowe field intuition.",
                    "whole_life_pressure": "Watching the tall clock tick toward 3:10 PM knowing Boston waits at 4:15 PM.",
                    "sensory_perceptions": {"sight": "Konrad turning straight to Section 4.4 without defensive tension", "hearing": "Soft steady hum of the archival tape reel", "touch_and_kinesthetics": "Wool sleeve resting calm along the mahogany rail", "smell": "Old bindings and chalk", "taste": "Plain water"},
                    "triggered_memories": ["Beat 1 arguing that real autonomy notices real human fatigue and friction"],
                    "emotions": {"surface_emotion": "steady unshakeable poise", "hidden_underlying_emotion": "quiet curiosity seeing how Konrad handles a real second boundary test"},
                    "needs": ["Keep Nora grounded if pages 9-11 replicate honestly"],
                    "intentions": "Watch both verification terminals beside Konrad without interrupting Osei.",
                    "internal_monologue": "A shift worker juggling two chronic conditions and four bottles actually WOULD need more than a single postcard. Let us see what Professor Osei's screen returns.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause laser-locked on page 4's rho = 0.64 scalar.",
                    "whole_life_pressure": "Determined to crush page 22's resurrection cleanly before 3:10 PM.",
                    "sensory_perceptions": {"sight": "Green code lines scrolling fast across her Six-University terminal", "hearing": "Osei tapping keys steadily beside her", "touch_and_kinesthetics": "Fingers flying across the keyboard", "smell": "Chalk and coffee", "taste": "Mint"},
                    "triggered_memories": ["Beat 240 betting her Six-University lectern Ferrara hid a synthetic multiplier"],
                    "emotions": {"surface_emotion": "electric hunter's focus", "hidden_underlying_emotion": "irritation at Ferrara pulling a genuine multi-comorbidity caveat out of his sleeve"},
                    "needs": ["Disprove rho = 0.64 cleanly on raw untruncated data within sixty minutes"],
                    "intentions": "Run the raw untruncated heteroskedastic Wald test stripping out rho = 0.64.",
                    "internal_monologue": "Called it! Rho equals zero-point-six-four right on page four! Wait until I trace what commercial table he stole that scalar from.",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "High-wire composure knowing Moakley reconvenes at 4:15 PM.",
                    "whole_life_pressure": "Watching Nora tear straight into page 4 while Osei loads pages 9-11.",
                    "sensory_perceptions": {"sight": "Brennan's spectacles angled squarely down at his multi-comorbidity table", "hearing": "Twin keyboards clattering across the mahogany table", "touch_and_kinesthetics": "Pulse steady beneath his crisp charcoal cuff", "smell": "Mahogany polish", "taste": "Dry espresso"},
                    "triggered_memories": ["Beat 203 telling Konrad in Back Bay that he is not Thomas Vermeer"],
                    "emotions": {"surface_emotion": "cool MIT poise", "hidden_underlying_emotion": "grim recognition that rho = 0.64 is vulnerable even if pages 9-11 hold"},
                    "needs": ["Hold his ground through the 60-minute audit and force an honest reckoning on Section 4.4"],
                    "intentions": "Wait calmly beside Osei's terminal for the 3:10 PM results.",
                    "internal_monologue": "Nora is already onto rho. Fine. Let her chew on pages one through eight while Osei discovers pages nine through eleven are pure gold.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule taut during Moakley's standing recess.",
                    "whole_life_pressure": "Waiting on Cambridge while keeping Gregory Novak calm ahead of 4:15 PM.",
                    "sensory_perceptions": {"sight": "Boston Harbor sparkling past Moakley's glass", "hearing": "Rachel checking her own five-state regression sheets beside Martha Delgado", "touch_and_kinesthetics": "Zero-PII amicus folder gripped crisp", "smell": "Courthouse coffee", "taste": "Black tea"},
                    "triggered_memories": ["Beat 242 Takahashi setting 4:15 PM sharp"],
                    "emotions": {"surface_emotion": "steady tactical patience", "hidden_underlying_emotion": "intense hope that Osei finishes before 4:00 PM"},
                    "needs": ["Receive Osei's signed MIT verification certificate in time for Moakley's 4:15 PM reconvene"],
                    "intentions": "Prepare Massachusetts's final bench-order exhibits with Walsh, Delgado, and Rachel.",
                    "internal_monologue": "Two hours until four-fifteen. Break that appendix clean, Nora.",
                    "offscreen_activity": "Waits in Moakley's harbor corridor with Delgado, Walsh, Rachel, Castellano, and Novak preparing for 4:15 PM.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "100% absolute zero-contact First Circuit firewall intact under Judge Morales.",
                    "whole_life_pressure": "Editing a Burlington appellate draft memo.",
                    "sensory_perceptions": {"sight": "Vermont snowmelt outside chambers glass", "hearing": "Quiet typing", "touch_and_kinesthetics": "Warm ceramic mug", "smell": "Cedar", "taste": "Black tea"},
                    "triggered_memories": ["Beat 217 absolute zero-contact rule"],
                    "emotions": {"surface_emotion": "disciplined calm", "hidden_underlying_emotion": "quiet pride in his circle"},
                    "needs": ["Maintain 100% zero-contact isolation"],
                    "intentions": "Complete afternoon work in Burlington cleanly.",
                    "internal_monologue": "Not one message until every federal docket is closed for good.",
                    "offscreen_activity": "Continues Vermont appellate work in Burlington maintaining 100% absolute zero-contact isolation.",
                },
            ],
        },
        "screenplay_beat": {"script": s243},
        "player_handoff": {
            "active_dilemma": "Ferrara's unsealed 12-page appendix splits into a commercial re-weighting defense (pages 1-8, rho = 0.64) and a raw untruncated multi-comorbidity finding (pages 9-11, 74.6% adherence) that grips Patricia Brennan.",
            "prompt": "Advance sixty-five minutes to 3:10 PM as Prof. Osei and Nora finish running both halves of Ferrara's 12-page appendix live on NEUP's terminal and chalkboard.",
        },
    }))

    # =========================================================================
    # BEAT 244: Mon Mar 29, 2027 - 3:10 PM | NEUP Assembly Chamber | "Rho Equals Zero-Point-Six-Four"
    # =========================================================================
    p244 = (
        "Advancing sixty-five minutes through tense silent computation to 3:10 PM Monday, March twenty-ninth inside "
        "NEUP's sunlit mahogany assembly chamber sixty-five minutes before Moakley reconvenes and one hour and fifty "
        "minutes before print lock, I remain completely still beside my intact October 2028 Bern censure slip as "
        "Dr. Nora Lindholm steps to the slate chalkboard to tear apart Ferrara's rho equals zero-point-six-four "
        "re-weighting scalar on pages one through eight, and MIT Verifier Prof. Samuel Osei turns straight onto "
        "pages nine through eleven - triggering a fierce live collision between Nora and Prof. Patricia Brennan that "
        "puts the entire burden of scholarly honesty squarely onto my unpaid chair."
    )
    s244 = "\n".join([
        "INT. NEW ENGLAND UNIVERSITY PRESS ASSEMBLY CHAMBER - AFTERNOON",
        "",
        "Chalk dust hangs in late-March sunbeams. Nora prints two raw output columns on the slate board as Prof. Samuel Osei closes his MIT verification script before Kowalczyk, Park, Brennan, Ferrara, Miriam, and Konrad.",
        "",
        "NORA",
        "Pages one through eight are finished, Professor Osei, check my trace line by line! Mr. Ferrara restored all sixty-one thousand shift workers and immediately multiplied their chronic lapse variance by rho equals zero-point-six-four! Read his own footnote six: that commercial survival scalar was estimated off VOLUNTARY DENTAL AND VISION PLAN LAPSES, NOT insulin and blood-pressure shift workers!",
        "Strip that borrowed dental scalar cleanly back to unity across the raw untruncated four-hundred-ten-thousand-adult five-state matrix, and page twenty-two's symmetric shift-worker elasticity collapses at Wald p BELOW ZERO-POINT-ZERO-ZERO-ZERO-ONE, documenting a raw THIRTEEN-POINT-EIGHT-PERCENT five-state shift-worker ER admission surge under punitive sixty-five-dollar copays! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_ferrara_final_12pp_counter_appendix",
            magnitude=75,
            changes={
                "functional_or_digital_state": "pages_1_to_8_falsified_on_raw_untruncated_five_state_data_13_8_percent_er_surge_while_pages_9_to_11_multi_comorbidity_74_6_percent_replicated_valid",
            },
            cause="Nora and Osei falsify rho = 0.64 on raw untruncated data while Osei independently replicates Ferrara's 74.6% multi-comorbidity finding",
        ),
        "",
        "PROF. SAMUEL OSEI",
        "Verified independently on my MIT terminal to four decimal places, Dr. Lindholm: rho equals zero-point-six-four fails out-of-sample validity, and page twenty-two's symmetric elasticity is FALSIFIED on raw untruncated five-state data. Now put your chalk down, Dr. Lindholm, and do NOT smile yet, because I just finished replicating Mr. Ferrara's pages nine through eleven!",
        "Across raw untruncated five-state data with zero commercial scalars, consenting working adults managing BOTH Stage Two hypertension AND adult-onset diabetes on multi-drug schedules drop from eighty-one-point-two percent voluntary adherence to SEVENTY-FOUR-POINT-SIX PERCENT! Mr. Ferrara's secondary empirical critique of Chapter Four, Section Four-Point-Four is ONE HUNDRED PERCENT REAL!",
        "",
        "NORA",
        "Oh, come on, Professor Osei! Seventy-four-point-six percent on complex multi-drug schedules STILL beats Northstar's punitive sixty-five-dollar trap by sixteen points! Calling a six-point clinical-complexity variance a theorem flaw is nitpicking to hand Mr. Ferrara a consolation prize!",
        "",
        "Prof. Patricia Brennan slaps her silver pen flat onto mahogany, cutting across Nora's voice with icy academic bite. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_patricia_brennan",
            magnitude=50,
            changes={
                "emotional": "sharp_institutional_rebuke -> unsparing_scholarly_test_of_konrad",
            },
            cause="Brennan shuts down Nora's dismissal of Ferrara's validated 74.6% multi-comorbidity finding and tests Konrad directly",
        ),
        "",
        "PROF. PATRICIA BRENNAN",
        "Sit down immediately, Dr. Lindholm! You spent ten days lecturing this board that honest mathematics never hides an inconvenient denominator, and the first second Mr. Ferrara hands you a real six-point clinical variance inside YOUR colleague's chapter, you wave it away as nitpicking!",
        "I am NOT asking Dr. Lindholm, Bernard! Look straight across this mahogany table at me, Mr. Lindner! Last week you owned Equation Twelve cleanly and impressed me. Today Section Four-Point-Four claims uniform voluntary uptake without a multi-comorbidity bandwidth caveat! Do you hide behind your cheerleader's applause line, or do you answer pages nine through eleven like a real scholar?!",
        "",
        "Dead quiet locks the chamber. Ferrara folds his arms calmly across his charcoal suit, watching Konrad's face without a flicker of gloating while Chair Kowalczyk waits with his uncapped pen.",
    ])
    beats.append((p244, {
        "turn_metadata": {
            "beat_id": 244,
            "scene_title": "Rho Equals Zero-Point-Six-Four",
            "location_id": "loc_neup_assembly_chamber",
            "in_world_timestamp": "2027-03-29T15:10:00Z",
            "in_world_day_label": "Monday, Mar 29, 2027 - 3:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 5 minutes",
            "calendar_check": "Advances monotonically +1h 05m from Beat 243 (Mon Mar 29 2:05 PM) to Mon Mar 29 3:10 PM.",
            "why_cut_here": "Peak intellectual climax of the NEUP forum! Nora and Osei falsify page 22 completely (13.8% five-state untruncated ER surge), THEN Osei validates Ferrara's 74.6% multi-comorbidity finding, Nora behaves badly by trying to wave it off as nitpicking, and Patricia Brennan puts Konrad's own scholarly integrity squarely on the block!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Patricia Brennan demands honest scholarly accountability from Konrad on pages 9-11 after Nora dismisses Ferrara's validated multi-comorbidity variance",
                    "what_if_they_fail": "If Konrad hedges or minimizes Section 4.4, Brennan breaks against print lock and NEUP's Open Forum fractures at the finish line",
                    "why_now": "3:10 PM Monday March 29 - sixty-five minutes before Moakley's 4:15 PM reconvene and 1h50m before 5:00 PM print lock",
                },
                "value_charge_flip": "neup_triumph: page_22_crushed -> konrad_integrity_crucible_on_section_4_4",
                "active_opposition_and_clock": "Brennan's fierce scholarly test + 4:15 PM Moakley reconvene + 5:00 PM NEUP print lock.",
                "someone_behaves_badly": "Nora tries to dismiss Ferrara's MIT-validated 74.6% multi-comorbidity caveat as 'nitpicking to hand Mr. Ferrara a consolation prize,' drawing a stinging public rebuke from Prof. Patricia Brennan.",
            },
            "core_problem": "Winning against a rival's flawed math is easy; honoring that same rival's valid empirical caveat inside your own manuscript is the true test of an unrigged room.",
            "pressure_and_dilemma": "Konrad can defend his pride and risk losing Patricia Brennan's print-lock standard, OR concede pages 9-11 openly and go even further by printing Ferrara's signed dissent inside his own book.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora demolishes rho = 0.64 cleanly, then overreaches emotionally on pages 9-11 until Brennan checks her."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire waits across the river needing Osei's signed falsification of page 22 by 4:15 PM."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado's 4:15 PM Moakley proof (13.8% five-state ER surge) just materialized on Cambridge's chalkboard."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano awaits 4:15 PM at Moakley."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "firing", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk watches silently to see whether Konrad honors the true open-forum ideal on Section 4.4."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "active_latent", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Novak sits 2h50m ahead of Holdings' 6:00 PM credit freeze."},
                {"trigger_id": "trg_open_forum_empirical_falsification_bar", "status": "firing", "targets": ["npc_samuel_osei"], "interaction_or_collision": "Osei applies identical neutral biostatistical rigor to BOTH Ferrara's rho = 0.64 AND Konrad's Section 4.4."},
            ],
            "who_knows_what": {
                "npc_samuel_osei": {
                    "knows": ["Page 22 is formally falsified (13.8% untruncated five-state ER surge, p < 0.0001)", "Ferrara's pages 9-11 multi-comorbidity drop to 74.6% replicated cleanly"],
                    "falsely_believes": ["Konrad might bargain for a brief footnote rather than a full qualification plus published dissent"],
                    "hides": ["Quiet satisfaction watching Brennan enforce symmetrical rigor on both chairs"],
                    "must_not_know": ["What exact offer Konrad is about to place onto the permanent minutes"],
                    "nested_tom": ["Osei knows how Konrad answers Brennan right now decides whether this monograph becomes a partisan pamphlet or a lasting landmark"],
                },
                "npc_nora": {
                    "knows": ["She crushed rho = 0.64 completely", "She just overstepped in front of Patricia Brennan by minimizing a real 6.6-point variance"],
                    "falsely_believes": ["Konrad might be frustrated with her for handing Brennan an opening"],
                    "hides": ["Stinging embarrassment realizing Brennan caught her doing exactly what she hates in partisan referees"],
                    "must_not_know": ["That Konrad is about to turn this exact moment into NEUP's historic Open-Review Print Lock"],
                    "nested_tom": ["Nora realizes Brennan was actually right to slap her hand back down"],
                },
            },
            "cause_and_effect": "Beat 243 live 60-minute audit -> Because Nora demolishes rho = 0.64 (13.8% five-state ER surge) while Osei validates Ferrara's 74.6% multi-comorbidity caveat and Nora reflexively dismisses it -> Patricia Brennan puts Konrad's own scholarly integrity squarely on trial ahead of 4:15 PM and 5:00 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Instantly apologizes with textbook humility the moment Osei reads 74.6%.",
                    "original_chosen_reaction": "High off demolishing rho = 0.64, snaps dismissively that 74.6% is nitpicking for a consolation prize, getting genuinely checked by Brennan.",
                    "new_light_reframe": "Shows even our smartest allies are real flawed humans under pressure, setting up Konrad's earned, zero-ego Beat 245 response.",
                    "voice_fingerprint_check": "Sharp competitive economist fire ('borrowed dental scalar', 'nitpicking to hand Mr. Ferrara a consolation prize').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total calm; not a shred of bruised pride - recognizing instantly that Brennan is defending the exact standard he spent five months earning.",
                    "whole_life_pressure": "Sixty-five minutes until Moakley reconvenes at 4:15 PM; Osei needs to close and sign his MIT certificate cleanly.",
                    "sensory_perceptions": {"sight": "Brennan's silver spectacles locked onto his eyes while Nora looks down stung at her chalky hands", "hearing": "Complete chamber silence save the soft hum of the board recorder", "touch_and_kinesthetics": "Warm fountain pen balanced light beside Section 4.4", "smell": "Chalk dust and mahogany", "taste": "Clean air"},
                    "triggered_memories": ["Beat 29 owning pages one through six in daylight without one excuse"],
                    "emotions": {"surface_emotion": "austere unhurried clarity", "hidden_underlying_emotion": "deep quiet pride realizing he does not feel a single urge to defend his ego"},
                    "needs": ["Concede pages 9-11 cleanly, draft the Section 4.4 bandwidth qualification, and invite Ferrara's signed published dissent straight into NEUP's appendix"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free poise; quietly proud of Brennan for keeping the room honest.",
                    "whole_life_pressure": "Watching Nora absorb a tough, earned lesson without losing her nerve.",
                    "sensory_perceptions": {"sight": "Konrad's shoulders completely relaxed beside his intact Bern slip", "hearing": "The crisp silence after Brennan's challenge", "touch_and_kinesthetics": "Warm fingers resting flat on the mahogany edge", "smell": "Chalk and polished wood", "taste": "Plain water"},
                    "triggered_memories": ["Beat 1 telling Konrad that the remaining ten percent matters when you notice the gravity"],
                    "emotions": {"surface_emotion": "luminous quiet stillness", "hidden_underlying_emotion": "certainty that Konrad is about to meet Brennan's test head-on"},
                    "needs": ["Let Konrad answer wholly in his own unassisted voice"],
                    "intentions": "Hold silent space beside Konrad.",
                    "internal_monologue": "Nora slipped for three seconds, Patricia caught her cleanly, and now watch Konrad turn pages nine through eleven into the strongest proof in the room.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Stung pride giving way fast to honest econometric self-correction.",
                    "whole_life_pressure": "Aware she nearly jeopardized print lock by sounding partisan for ten seconds.",
                    "sensory_perceptions": {"sight": "Her own chalk markings proving 13.8% right beside Osei's 74.6% printout", "hearing": "Brennan's stern breath across oak", "touch_and_kinesthetics": "Chalk dust drying on her thumb", "smell": "Chalk", "taste": "Dry mouth"},
                    "triggered_memories": ["Beat 6 Konrad asking how quiet a room gets after winning a small bet"],
                    "emotions": {"surface_emotion": "tight disciplined chagrin", "hidden_underlying_emotion": "reluctant admission that Brennan caught her fair and square"},
                    "needs": ["Keep quiet and let Konrad answer Brennan cleanly"],
                    "intentions": "Hold her seat without interrupting Konrad.",
                    "internal_monologue": "Damn it, Patricia was right. I just brushed off six-point-six points of real clinical variance because I wanted a clean sweep. Shut up and listen to Konrad.",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Sober realism: he just lost page 22 and Moakley, yet won genuine mathematical ground on pages 9-11.",
                    "whole_life_pressure": "Knows Osei's falsification of page 22 will hit Judge Takahashi at 4:15 PM.",
                    "sensory_perceptions": {"sight": "Konrad resting his hand calmly beside Section 4.4", "hearing": "Tick of the tall wall clock", "touch_and_kinesthetics": "Arms folded steady over charcoal wool", "smell": "Mahogany", "taste": "Bitter espresso"},
                    "triggered_memories": ["Beat 226 admiring Konrad for owning Equation 12 in thirty seconds flat"],
                    "emotions": {"surface_emotion": "cool unsentimental scrutiny", "hidden_underlying_emotion": "quiet curiosity whether Konrad's integrity survives winning"},
                    "needs": ["See whether Konrad actually honors pages 9-11 in print"],
                    "intentions": "Listen to Konrad's reply without interrupting.",
                    "internal_monologue": "Page twenty-two is dead and Moakley goes with it at four-fifteen. Still, let us see whether this Swiss scholar actually prints the one table that proved him incomplete.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath counting down to 4:15 PM.",
                    "whole_life_pressure": "Sixty-five minutes to Moakley reconvene.",
                    "sensory_perceptions": {"sight": "Harbor sunlight slanting lower across Moakley glass", "hearing": "Catherine Walsh reviewing Rutledge citations", "touch_and_kinesthetics": "Phone resting ready for NEUP's transcript ping", "smell": "Courthouse coffee", "taste": "Strong roast"},
                    "triggered_memories": ["Beat 242 Takahashi setting 4:15 PM"],
                    "emotions": {"surface_emotion": "braced anticipation", "hidden_underlying_emotion": "trust in Osei's neutrality"},
                    "needs": ["Receive Osei's signed MIT verification certificate before 4:15 PM"],
                    "intentions": "Wait beside Walsh, Claire, Rachel, Castellano, and Novak at Moakley.",
                    "internal_monologue": "Sixty-five minutes left. Send us raw numbers, Cambridge.",
                    "offscreen_activity": "Waits in Moakley's harbor corridor with Walsh, Claire, Rachel, Castellano, and Novak ahead of 4:15 PM.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "100% absolute zero-contact First Circuit firewall intact under Judge Morales.",
                    "whole_life_pressure": "Finalizing Burlington chambers notes.",
                    "sensory_perceptions": {"sight": "Vermont late afternoon light", "hearing": "Quiet chambers", "touch_and_kinesthetics": "Legal pad closed", "smell": "Old wood", "taste": "Water"},
                    "triggered_memories": ["Beat 217 absolute zero contact"],
                    "emotions": {"surface_emotion": "calm professionalism", "hidden_underlying_emotion": "steady focus"},
                    "needs": ["Keep firewall 100% spotless"],
                    "intentions": "Finish afternoon chambers docket cleanly.",
                    "internal_monologue": "Zero contact, spotless court.",
                    "offscreen_activity": "Remains wholly isolated in Burlington appellate chambers under Judge Morales.",
                },
            ],
        },
        "screenplay_beat": {"script": s244},
        "player_handoff": {
            "active_dilemma": "Nora and Osei falsified page 22 (13.8% five-state untruncated shift-worker ER surge), yet Osei validated Ferrara's 74.6% multi-comorbidity caveat, and Patricia Brennan demands Konrad answer Section 4.4 honestly right now.",
            "prompt": "Answer Prof. Patricia Brennan cleanly from your unpaid author chair at 3:45 PM with zero ego, accepting Ferrara's valid multi-comorbidity caveat and proposing NEUP print BOTH your signed errata AND Ferrara's published dissent side by side.",
        },
    }))

    return beats


def build_beats_245_to_248() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 245-248 (Mon Mar 29, 3:45 PM -> 6:10 PM)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 245: Mon Mar 29, 2027 - 3:45 PM | NEUP Assembly Chamber | "The Signed Dissent"
    # =========================================================================
    p245 = (
        "Advancing thirty-five minutes to 3:45 PM Monday, March twenty-ninth inside NEUP's sunlit mahogany assembly "
        "chamber thirty minutes before Moakley reconvenes and seventy-five minutes before five o'clock print lock, "
        "I speak cleanly from my unpaid author chair beside my intact October 2028 Bern censure slip (one hundred "
        "percent of pre-October-2028 press royalties escrowed) without defending my pride by a single syllable: I "
        "tell Prof. Patricia Brennan and Prof. Samuel Osei straight that Dr. Lindholm was wrong to brush off six "
        "points of real clinical variance, I sign a formal Section Four-Point-Four Multi-Comorbidity Bandwidth "
        "Qualification acknowledging seventy-four-point-six percent uptake on dual-condition regimens, AND I "
        "formally invite Chair Kowalczyk to print Julian Ferrara's signed mathematical dissent in full inside the "
        "published Open-Review Appendix right beside my errata so every reader sees both sides of the page."
    )
    s245 = "\n".join([
        "INT. NEW ENGLAND UNIVERSITY PRESS ASSEMBLY CHAMBER - AFTERNOON",
        "",
        "Low March sun warms dark mahogany as Konrad slides his freshly inked Section 4.4 qualification sheet across to Prof. Samuel Osei and Prof. Patricia Brennan beside Julian Ferrara. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_konrad_section_4_4_qualification",
            magnitude=75,
            changes={
                "ownership_possession": "pc_konrad_signed_and_entered_onto_neup_permanent_ledger",
                "spatial_location": "neup_assembly_chamber_mahogany_blotter",
                "functional_or_digital_state": "signed_section_4_4_multi_comorbidity_74_6_percent_bandwidth_qualification_paired_with_0_838_section_4_3_erratum_and_open_consent_to_print_ferrara_signed_dissent",
            },
            cause="Konrad concedes Ferrara's validated 74.6% multi-comorbidity variance without defensiveness and consents to printing Ferrara's signed dissent in full",
        ),
        "",
        "PROF. PATRICIA BRENNAN",
        "Well... put my silver spectacles back on the blotter, Bernard, because in thirty years on this board I have NEVER seen an author under federal fire hand his chief opponent printed appendix space inside his own book!",
        "You corrected your own colleague without humiliation, signed the seventy-four-point-six-percent multi-comorbidity bandwidth qualification in black ink, AND invited Mr. Ferrara's signed mathematical dissent straight onto the published page! Dr. Lindholm, take notes on how an honest room actually works!",
        "",
        "NORA",
        "Fair rebuke, Professor Brennan, and earned cleanly. I pushed too hard over pages nine through eleven, Mr. Ferrara; your multi-comorbidity table belongs in print right beside the thirteen-point-eight-percent untruncated ER finding. My apology stands on the tape.",
        "",
        "Julian Ferrara lifts Konrad's signed Section 4.4 sheet, reading both neat paragraphs in total silence before setting his pen squarely onto oak. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_julian_ferrara",
            magnitude=75,
            changes={
                "emotional": "cool_unsentimental_scrutiny -> austere_unarmed_scholarly_respect",
                "knowledge_gained": "konrad_signed_section_4_4_qualification_and_offered_full_published_appendix_space_for_ferrara_signed_dissent",
            },
            cause="Konrad honors Ferrara's legitimate multi-comorbidity finding on permanent print terms even while defeating page 22",
        ),
        "",
        "JULIAN FERRARA",
        "You beat my rho scalar fair and square on untruncated data, Mr. Lindner and Dr. Lindholm, and I am not going to stand in front of an MIT biostatistician pretending page twenty-two survived that Wald test. Yet printing my signed multi-comorbidity dissent right beside your chapters instead of burying me after winning? That is actual peer review.",
        "I accept Chair Kowalczyk's published dissent appendix, Professor Osei, and I will sign my clean six-page mathematical statement before five o'clock.",
        "",
        "Prof. Samuel Osei stamps two crimson MIT verification seals straight onto his completed open-data certificate. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_osei_mit_untruncated_certificate",
            magnitude=100,
            changes={
                "ownership_possession": "npc_samuel_osei_signed_and_transmitted_to_neup_and_public_docket",
                "spatial_location": "neup_assembly_chamber_and_public_archive",
                "functional_or_digital_state": "binding_mit_verification_certifying_page_22_falsified_13_8_percent_untruncated_er_surge_while_clearing_chapters_3_and_4_with_signed_0_838_and_74_6_errata_plus_ferrara_dissent",
            },
            cause="Prof. Samuel Osei signs the complete untruncated MIT Verification Certificate at 3:52 PM ahead of both 4:15 PM Moakley and 5:00 PM Print Lock",
        ),
        "",
        "PROF. SAMUEL OSEI",
        "Signed and certified at three-fifty-two PM! Both halves stand verified in broad daylight: page twenty-two's symmetric shift-worker elasticity is formally FALSIFIED on raw untruncated five-state data showing a thirteen-point-eight-percent ER surge, AND Chapters Three and Four clear empirical audit cleanly paired with Mr. Lindner's zero-point-eight-three-eight and seventy-four-point-six qualifications plus Mr. Ferrara's signed dissent!",
        "My public MIT verification certificate hits the open Six-University ledger right now, Mr. Ferrara, which means any federal clerk across the river can read it by four o'clock. Chair Kowalczyk, grant us thirty-five minutes for galley typesetting and Mr. Ferrara's signature, and we reconvene at four-fifty-five sharp for final print lock!",
        "",
        "PROF. BERNARD KOWALCZYK",
        "Thirty-five-minute typesetting recess! Reconvene at four-fifty-five sharp to gavel print lock forever! Evelyn, warm up the galley printer!",
    ])
    beats.append((p245, {
        "turn_metadata": {
            "beat_id": 245,
            "scene_title": "The Signed Dissent",
            "location_id": "loc_neup_assembly_chamber",
            "in_world_timestamp": "2027-03-29T15:45:00Z",
            "in_world_day_label": "Monday, Mar 29, 2027 - 3:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "35 minutes",
            "calendar_check": "Advances monotonically +35m from Beat 244 (Mon Mar 29 3:10 PM) to Mon Mar 29 3:45 PM.",
            "why_cut_here": "Moral and intellectual heart of Season 4! Konrad's zero-ego acceptance of Ferrara's 74.6% multi-comorbidity caveat AND invitation to print Ferrara's signed dissent wins Patricia Brennan completely, earns Julian Ferrara's genuine scholarly respect, and gets Osei's signed MIT Untruncated Verification Certificate onto the public ledger right in time for Moakley's 4:15 PM reconvene!",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants true open peer review printing both sides of the page; Brennan wants proof Konrad's humility holds under triumph; Osei wants to certify raw untruncated truth before 4:15 PM and 5:00 PM",
                    "what_if_they_fail": "Partisan gloating spoils NEUP's historic standard and stalls Osei's certificate past Judge Takahashi's 4:15 PM bench deadline",
                    "why_now": "3:45 PM Monday March 29 - thirty minutes before Moakley Courtroom Twelve reconvenes at 4:15 PM",
                },
                "value_charge_flip": "scholarly_standoff: adversarial_duel -> historic_mutual_open_review_breakthrough",
                "active_opposition_and_clock": "4:15 PM Moakley bench order (30 min) + 4:55 PM NEUP final print lock (70 min) + 6:00 PM Novak $28M axe.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Proving that an unrigged room welcomes an adversary's valid truth instead of crushing him once you hold the stronger hand.",
            "pressure_and_dilemma": "Konrad gives up clean rhetorical triumph over Section 4.4 and shares printed appendix space with Julian Ferrara, earning something infinitely rarer: unimpeachable mathematical permanence.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora owns her overreach gracefully and watches Osei upload the open verification certificate onto Six-University servers."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Osei's public MIT certificate uploads just in time for Claire, Walsh, and Delgado at 4:15 PM."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado receives the 13.8% five-state untruncated ER proof twenty minutes ahead of 4:15 PM."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano awaits 4:15 PM at Moakley."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "firing", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk prepares to gavel historic unredacted print lock at 4:55 PM with both sides printed side by side."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "active_latent", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Novak sits two hours ahead of Holdings' 6:00 PM axe as Osei's certificate hits public print."},
                {"trigger_id": "trg_open_forum_empirical_falsification_bar", "status": "firing", "targets": ["npc_samuel_osei"], "interaction_or_collision": "Osei stamps his formal MIT Verification Certificate ahead of 4:55 PM final formal entry."},
            ],
            "who_knows_what": {
                "npc_patricia_brennan": {
                    "knows": ["Konrad signed the 74.6% multi-comorbidity qualification without hesitation", "Konrad invited Ferrara's signed dissent straight into the published appendix", "Nora apologized cleanly on tape"],
                    "falsely_believes": ["Konrad's gesture is purely scholarly without realizing how cleanly it also unlocks federal court across the river"],
                    "hides": ["Profound, rare academic admiration deciding right now to change her board vote to concurring"],
                    "must_not_know": ["What Steven Alcott is about to attempt inside Moakley Courtroom Twelve at 4:15 PM"],
                    "nested_tom": ["Brennan realizes Bernard Kowalczyk was right all along about what this press could become"],
                },
                "npc_julian_ferrara": {
                    "knows": ["Page 22 is formally falsified on raw untruncated data", "Konrad just secured permanent printed space for Ferrara's valid multi-comorbidity critique", "Osei's certificate just went public ahead of Takahashi's 4:15 PM bench"],
                    "falsely_believes": ["Steven Alcott may still squeeze an emergency stay pending First Circuit appeal out of Judge Takahashi"],
                    "hides": ["Sober recognition that his punitive $65 surcharge model in Massachusetts is mathematically finished"],
                    "must_not_know": ["That Takahashi is about to deny Alcott's stay pending appeal from the bench too"],
                    "nested_tom": ["Ferrara knows Konrad treated his math with more honesty than Northstar's own commercial litigators ever did"],
                },
            },
            "cause_and_effect": "Beat 244 Brennan's test on Section 4.4 -> Because Konrad accepts Ferrara's 74.6% multi-comorbidity caveat and invites his signed published dissent -> Osei signs and publishes the MIT Untruncated Verification Certificate at 3:52 PM, arming Judge Takahashi for 4:15 PM and locking NEUP's 4:55 PM gavel.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Storms out of the chamber swearing revenge after losing page 22.",
                    "original_chosen_reaction": "Concedes page 22 cleanly without melodrama and accepts NEUP's published dissent appendix with genuine MIT respect.",
                    "new_light_reframe": "Turns an antagonist into a complex, credible professional peer who still holds real institutional weight on Tuesday.",
                    "voice_fingerprint_check": "Dry, unsentimental actuary honor ('beat my rho scalar fair and square', 'That is actual peer review').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, lucid stillness: printing both sides of the page feels cleaner than any victory he imagined in Zurich.",
                    "whole_life_pressure": "Thirty minutes to Moakley's 4:15 PM reconvene during NEUP's typesetting recess.",
                    "sensory_perceptions": {"sight": "Crimson MIT seals drying on Osei's certificate beside Ferrara's calm nod", "hearing": "Evelyn Park briskly calling the galley printer room", "touch_and_kinesthetics": "Ink drying neat on his signed Section 4.4 qualification beside his Bern slip", "smell": "Mahogany and warm ink", "taste": "Clean air"},
                    "triggered_memories": ["Beat 192 Miriam saying the remaining ten percent carries two continents when you never hide the denominator"],
                    "emotions": {"surface_emotion": "austere serene completeness", "hidden_underlying_emotion": "quiet joy watching Patricia Brennan smile for the first time all month"},
                    "needs": ["Step into the public vestibule during recess to hear Judge Takahashi's 4:15 PM bench order before returning at 4:55 PM"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free pride; deeply moved watching Konrad print his rival's best truth beside his own.",
                    "whole_life_pressure": "Checking her watch knowing Moakley reconvenes in twenty minutes.",
                    "sensory_perceptions": {"sight": "Brennan resting her hand warmly on Bernard Kowalczyk's sleeve", "hearing": "Nora quietly apologizing to Ferrara without a trace of false drama", "touch_and_kinesthetics": "Gentle brush of her knuckles beside Konrad's bound proofs", "smell": "Old books and sunlight", "taste": "Plain water"},
                    "triggered_memories": ["Beat 11 telling Konrad that chasing control only leaves you alone in a crowded room"],
                    "emotions": {"surface_emotion": "radiant calm pride", "hidden_underlying_emotion": "profound love for the scholar Konrad became without a single shortcut"},
                    "needs": ["Listen to Moakley's 4:15 PM bench order in the vestibule before returning for 4:55 PM print lock"],
                    "intentions": "Step out to the vestibule with Konrad and Nora during the typesetting recess.",
                    "internal_monologue": "He actually gave Julian Ferrara permanent printed pages inside his own book. Not one parlor trick left anywhere in him.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause settling cleanly toward fulfillment after her honest apology.",
                    "whole_life_pressure": "Eager to see Osei's public Six-University upload reach Catherine Walsh before 4:15 PM.",
                    "sensory_perceptions": {"sight": "Osei's public upload confirmation flashing green on the chamber terminal", "hearing": "Ferrara accepting her apology with a brisk nod", "touch_and_kinesthetics": "Wiping chalk dust off her blazer cuff", "smell": "Chalk and ink", "taste": "Clean water"},
                    "triggered_memories": ["Beat 238 realizing her craft no longer leaves the room empty"],
                    "emotions": {"surface_emotion": "humbled crisp steadiness", "hidden_underlying_emotion": "relief and admiration for both Konrad and Patricia Brennan"},
                    "needs": ["Step out to the vestibule to hear Moakley's 4:15 PM bench ruling before 4:55 PM print lock"],
                    "intentions": "Stream Moakley's 4:15 PM public federal audio cleanly from the stone vestibule.",
                    "internal_monologue": "That apology stung for two seconds and felt clean the third. Now let Judge Takahashi read Professor Osei's thirteen-point-eight percent straight onto the federal record.",
                },
                {
                    "character_id": "npc_samuel_osei",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_forum_empirical_falsification_bar preparing for formal closure at 4:55 PM.",
                    "whole_life_pressure": "Formatting the final signed galley certification sheet during the 35-minute recess.",
                    "sensory_perceptions": {"sight": "Clean verified decimals aligned on both printed certificates", "hearing": "Kowalczyk chatting warmly with Evelyn Park", "touch_and_kinesthetics": "Heavy crimson MIT seal pressed solid into his desk case", "smell": "Ink and oak", "taste": "Lukewarm coffee"},
                    "triggered_memories": ["Thirty years teaching MIT graduate seminars what real falsifiability looks like"],
                    "emotions": {"surface_emotion": "austere biostatistical satisfaction", "hidden_underlying_emotion": "deep pride in the standard this room just set"},
                    "needs": ["Enter formal final certification at 4:55 PM closing the 10-day forum cleanly"],
                    "intentions": "Review Ferrara's six-page signed dissent during recess so every equation matches.",
                    "internal_monologue": "Both halves verified, zero shortcuts, zero deleted rows. Thirty-five minutes until we lock print.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_catherine_walsh",
                    "entity_type": "human",
                    "unconscious_effects": "Electric trial readiness as Osei's signed MIT certificate lands on her tablet at 3:55 PM.",
                    "whole_life_pressure": "Twenty minutes until Judge Takahashi retakes the bench at 4:15 PM.",
                    "sensory_perceptions": {"sight": "Osei's crimson-stamped MIT verification PDF glowing crisp on her federal tablet", "hearing": "Rachel and Claire cheering softly in the Moakley corridor", "touch_and_kinesthetics": "Printing three certified bench copies at the clerk's kiosk", "smell": "Hot toner", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 242 Takahashi promising to rule from the bench if untruncated data fails Equation 4"],
                    "emotions": {"surface_emotion": "razor calm command", "hidden_underlying_emotion": "fierce certainty that Merrimack Valley's 900 nurses survive six o'clock tonight"},
                    "needs": ["Place Osei's signed MIT certificate squarely onto Judge Takahashi's bench at 4:15 PM and defeat any stay pending appeal"],
                    "intentions": "Re-enter Moakley Courtroom Twelve beside Delgado, Claire, Rachel, Castellano, and Novak at 4:15 PM sharp.",
                    "internal_monologue": "Thirteen-point-eight percent five-state untruncated ER surge certified by MIT! Steven Alcott has nothing left except a desperate stay motion.",
                    "offscreen_activity": "Downloads Osei's signed MIT Untruncated Verification Certificate at 3:55 PM and files certified bench copies with Judge Takahashi's clerk ahead of 4:15 PM.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "100% absolute zero-contact First Circuit firewall intact under Judge Morales.",
                    "whole_life_pressure": "Packing his briefcase in Burlington chambers for the late afternoon.",
                    "sensory_perceptions": {"sight": "Late March sun dropping over Lake Champlain", "hearing": "Judge Morales thanking her clerks down the hall", "touch_and_kinesthetics": "Leather satchel latch clicking shut", "smell": "Polished wood", "taste": "Water"},
                    "triggered_memories": ["Beat 217 absolute zero contact"],
                    "emotions": {"surface_emotion": "quiet judicial discipline", "hidden_underlying_emotion": "wondering calmly what the evening news will show once court closes"},
                    "needs": ["Keep 100% zero-contact firewall spotless until all federal appeal windows close"],
                    "intentions": "Head home in Burlington without touching a Boston phone line.",
                    "internal_monologue": "Not a single check-in until the First Circuit clock is permanently dead.",
                    "offscreen_activity": "Completes Monday's Burlington appellate docket maintaining 100% absolute zero-contact First Circuit isolation.",
                },
            ],
        },
        "screenplay_beat": {"script": s245},
        "player_handoff": {
            "active_dilemma": "Konrad's Section 4.4 qualification and published-dissent offer won Brennan and Ferrara's respect, and Prof. Osei's signed MIT Untruncated Certificate just hit public servers twenty minutes ahead of Judge Takahashi's 4:15 PM Moakley reconvene.",
            "prompt": "Step out to NEUP's quiet stone vestibule during the typesetting recess at 4:20 PM to hear Judge Robert Takahashi deliver his live federal bench order in Moakley Courtroom Twelve.",
        },
    }))

    # =========================================================================
    # BEAT 246: Mon Mar 29, 2027 - 4:20 PM | Moakley Courtroom 12 (Live Public Audio) | "The Bench Order"
    # =========================================================================
    p246 = (
        "Advancing thirty-five minutes into NEUP's brief typesetting recess at 4:20 PM Monday, March twenty-ninth, "
        "I step back out into the cool stone vestibule beside wholly trigger-free Miriam and Dr. Nora Lindholm "
        "to monitor Moakley Courtroom Twelve's live public federal audio feed with zero words spoken toward Boston "
        "and my intact October 2028 Bern censure slip flat inside my coat. Listening breathlessly as Assistant AG "
        "Catherine Walsh places Prof. Samuel Osei's MIT Untruncated Verification Certificate onto Judge Robert "
        "Takahashi's bench, Steven Alcott makes one last desperate bid for an emergency stay pending First Circuit "
        "appeal to let Holdings' six o'clock credit axe fall, and Judge Takahashi brings down the federal gavel "
        "one hour and forty minutes ahead of Merrimack Valley's cliff."
    )
    s246 = "\n".join([
        "INT. MOAKLEY U.S. DISTRICT COURTHOUSE COURTROOM 12 - LATE AFTERNOON",
        "",
        "Low harbor gold cuts across walnut paneling. Judge Robert Takahashi reads Prof. Osei's crimson-stamped MIT certificate before Walsh, Delgado, Claire, Rachel, Castellano, Novak, and Steven Alcott. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_moakley_courtroom_12",
            magnitude=50,
            changes={
                "lighting": "late_afternoon_harbor_gold_across_federal_bench",
                "atmosphere": "decisive_same_day_federal_bench_denial_ahead_of_6pm_clock",
            },
            cause="Judge Takahashi reconvenes at 4:15 PM sharp with Osei's signed MIT Untruncated Verification Certificate on his bench",
        ),
        "",
        "CATHERINE WALSH",
        "Entered at four-zero-two PM, Your Honor: MIT Lead Verifier Professor Samuel Osei's signed untruncated five-state verification certificate! Stripped of Northstar's borrowed dental lapse scalar, Northstar's OWN four-hundred-ten-thousand-adult dataset refutes Equation Four at p below zero-point-zero-zero-zero-one and confirms a THIRTEEN-POINT-EIGHT-PERCENT shift-worker ER surge! Combined with Massachusetts's strictly vendor-neutral Chapter One-Seventy-Six-J Stabilization Rule, Rutledge versus PCMA controls completely!",
        "",
        "STEVEN ALCOTT",
        "Your Honor, even if this Court questions Equation Four today, Northstar holds an immediate statutory right to seek First Circuit review! Because Commonwealth Metro Health remains squarely on our commercial stop-loss track, I move right now for a forty-eight-hour administrative STAY PENDING APPEAL preserving status quo until Boston's appellate panel hears emergency briefing!",
        "",
        "MARTHA DELGADO",
        "Objection on bad-faith irreparable harm, Your Honor! Forty-eight hours of 'status quo' triggers Northstar Holdings' accelerated SIX PM credit freeze on Merrimack Valley Health Network in ninety-eight minutes! Mr. Alcott is NOT asking for appellate review; he is asking this Court to hand Holdings a stopwatch to break nine hundred nurses' payrolls tonight! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_actuarial_solvency_denominator_oath",
            trigger_id="trg_actuarial_solvency_denominator_oath",
            targets=["npc_martha_delgado"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "blocking_alcott_48h_stay_pending_appeal_before_6pm_credit_axe",
            },
            cause="Delgado exposes Alcott's 48-hour stay motion as a tactical device to let Holdings execute Novak's 6:00 PM freeze",
        ),
        "",
        "Takahashi removes his spectacles cleanly, looking straight down over walnut at Steven Alcott with cold federal finality. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_robert_takahashi",
            magnitude=75,
            changes={
                "emotional": "iron_415pm_standing_recess_ultimatum -> decisive_appeal_proof_bench_finality",
            },
            cause="Takahashi enters his three-part bench order denying ERISA preemption, denying Alcott's stay, and referring Appendix C to HHS",
        ),
        "",
        "JUDGE ROBERT TAKAHASHI",
        "Enough calendar games, Mr. Alcott! The Court rules from the bench right now, written opinion entering before five-thirty. First: under unanimous Supreme Court precedent in Rutledge versus PCMA, Massachusetts's Chapter One-Seventy-Six-J Section Six-B aggregate denominator rule AND its strictly vendor-neutral Safety-Net Stabilization Pool do NOT dictate ERISA benefit design! Commonwealth Metro Health stays wholly free to keep its nine-million-dollar Northstar commercial contract AND remains identically eligible for state ER stabilization on audited losses over twelve million. Northstar's motion for a preliminary injunction is DENIED!",
        "Second: citing imminent, self-manufactured irreparable harm to nine hundred Merrimack Valley nurses at six o'clock tonight and twelve hundred Baystate nurses Wednesday, Northstar's motion for a stay pending appeal is DENIED! Massachusetts's Neutral-Access Chapter One-Seventy-Six-J Stabilization Pool stands legally EFFECTIVE THIS MINUTE!",
        "Third: because MIT's untruncated audit confirmed sixty-one thousand omitted shift workers beneath Equation Four, the Clerk is directed to REFER Northstar's March twenty-third Amended CMS Appendix C filing formally to the U.S. Department of Health and Human Services Waiver Integrity Desk! Court adjourned! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_takahashi_bench_order",
            magnitude=100,
            changes={
                "ownership_possession": "us_district_court_boston_docket_entered_424pm",
                "spatial_location": "moakley_courtroom_12_clerk_register",
                "functional_or_digital_state": "denies_erisa_injunction_under_rutledge_denies_stay_pending_appeal_upholds_neutral_access_176j_pool_and_refers_cms_appendix_c_to_hhs",
            },
            cause="Judge Robert Takahashi delivers a sweeping, appeal-proof bench order 96 minutes ahead of Holdings' 6:00 PM credit freeze",
        ),
        "",
        "The federal gavel cracks once. Gregory Novak clasps Victor Castellano's shoulder hard in row one as Alcott snaps his briefcase shut without a word.",
    ])
    beats.append((p246, {
        "turn_metadata": {
            "beat_id": 246,
            "scene_title": "The Bench Order",
            "location_id": "loc_moakley_courtroom_12",
            "in_world_timestamp": "2027-03-29T16:20:00Z",
            "in_world_day_label": "Monday, Mar 29, 2027 - 4:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "35 minutes",
            "calendar_check": "Advances monotonically +35m from Beat 245 (Mon Mar 29 3:45 PM) to Mon Mar 29 4:20 PM.",
            "why_cut_here": "Climax of the Moakley Federal Courthouse front! Judge Takahashi denies Northstar's ERISA injunction under Rutledge, crushes Alcott's cynical 48-hour stay pending appeal (leaving Neutral-Access Chapter 176J live 96 minutes before Holdings' 6:00 PM axe!), honors Commonwealth Metro Health's lawful $9M commercial track, and refers truncated CMS Appendix C to HHS  -  while keeping Tobias Marsh 100% zero-contact until any First Circuit appeal window formally closes!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Alcott wants a 48-hour stay pending appeal so Holdings' 6:00 PM axe still strikes Merrimack Valley; Walsh and Delgado want an immediate un-stayed bench denial under Rutledge",
                    "what_if_they_fail": "If Takahashi grants a 48-hour stay, Merrimack Valley's $28M credit corridor freezes at 6:00 PM tonight despite winning the math",
                    "why_now": "4:20 PM Monday March 29 - ninety-six minutes before Holdings' 6:00 PM credit freeze and thirty-five minutes before NEUP's 4:55 PM final print lock",
                },
                "value_charge_flip": "federal_injunction_threat: lethal_6pm_cliff -> denied_un_stayed_from_bench_under_rutledge",
                "active_opposition_and_clock": "4:55 PM NEUP Print Lock (35 min) + 6:00 PM Merrimack transfer completion (100 min) + Wed Mar 31 Baystate cliff + potential First Circuit appeal window keeping Tobias strictly isolated.",
                "someone_behaves_badly": "Steven Alcott attempts a cynical 48-hour 'status quo' stay pending appeal explicitly designed to let Holdings execute Merrimack Valley's 6:00 PM credit freeze after losing the merits.",
            },
            "core_problem": "Winning the mathematical argument in Cambridge is useless if federal appellate delay still allows a private reinsurer to trigger a 6:00 PM hospital payroll freeze.",
            "pressure_and_dilemma": "Judge Takahashi must balance federal appellate courtesy against concrete, self-manufactured irreparable harm to 2,100 Massachusetts safety-net hospital nurses.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora listens from NEUP's vestibule thirty-five minutes before her open-referee rule closes at 4:55 PM."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire sees Section 6(b) survive federal ERISA challenge intact; awaits Northstar's final aggregate disclosure/withdrawal."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "firing", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado defeats Alcott's 48-hour stay push; Chapter 176J May 1 verification stands fully shielded."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "firing", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano secures federal validation of Baystate's $34M stabilization bridge ahead of Wednesday March 31."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "active_latent", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk prepares NEUP's 4:55 PM closing gavel across the river."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "firing", "targets": ["npc_gregory_novak"], "interaction_or_collision": "With no stay pending appeal, Novak immediately moves to execute Merrimack Valley's $28M transfer onto Massachusetts's pool before 6:00 PM!"},
                {"trigger_id": "trg_open_forum_empirical_falsification_bar", "status": "active_latent", "targets": ["npc_samuel_osei"], "interaction_or_collision": "Osei's MIT verification certificate just decided federal court ahead of his 4:55 PM formal NEUP closure."},
            ],
            "who_knows_what": {
                "npc_gregory_novak": {
                    "knows": ["Judge Takahashi denied BOTH ERISA preemption AND Alcott's stay pending appeal", "Neutral-Access Chapter 176J is live effective immediately", "He has ninety-six minutes to wire Merrimack Valley's $28M bridge signature before 6:00 PM"],
                    "falsely_believes": ["Holdings might still try one last fax challenge at 5:55 PM before conceding"],
                    "hides": ["Overwhelming, fierce relief knowing 900 Lowell and Lawrence nurses keep June payroll"],
                    "must_not_know": ["Whether Northstar's board will drop First Circuit appeal tomorrow"],
                    "nested_tom": ["Novak knows Martha Delgado and Catherine Walsh just earned his lifelong institutional trust"],
                },
                "npc_catherine_walsh": {
                    "knows": ["Takahashi denied injunction and stay and referred CMS Appendix C to HHS", "Commonwealth Metro Health remains lawfully on its $9M Northstar track under neutral rules"],
                    "falsely_believes": ["Alcott might still file an emergency First Circuit docket notice tonight"],
                    "hides": ["Crisp satisfaction knowing Takahashi's written opinion will be practically bulletproof on appeal"],
                    "must_not_know": ["That Julian Ferrara is already preparing to tell Northstar's board tonight to drop First Circuit appeal completely"],
                    "nested_tom": ["Walsh knows Tobias Marsh must remain at 100% zero contact until Northstar formally abandons appeal"],
                },
            },
            "cause_and_effect": "Beat 245 Osei's signed MIT Untruncated Verification Certificate -> Because Judge Takahashi denies both ERISA preemption and Alcott's stay pending appeal from the bench and refers CMS Appendix C to HHS -> Massachusetts's Neutral-Access Stabilization Pool stands live 96 minutes ahead of Holdings' 6:00 PM Merrimack axe.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_robert_takahashi",
                    "obvious_cliche_reaction": "Delivers a sweeping moral speech outlawing Northstar Actuarial Group across Massachusetts.",
                    "original_chosen_reaction": "Issues a razor-narrow, appeal-proof Rutledge bench ruling that explicitly preserves Commonwealth Metro Health's lawful $9M commercial choice while protecting safety-net nurses and referring truncated CMS math to HHS.",
                    "new_light_reframe": "Grounds the courtroom climax in real federal constitutional discipline with zero magic universal surrender.",
                    "voice_fingerprint_check": "Crisp federal bench precision ('self-manufactured irreparable harm', 'written opinion entering before five-thirty').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, profound steadiness hearing Takahashi's gavel fall through the vestibule earphones while honoring his intact Bern rail completely.",
                    "whole_life_pressure": "Thirty-five minutes until NEUP reconvenes at 4:55 PM for permanent print lock.",
                    "sensory_perceptions": {"sight": "Miriam's quiet radiant smile beside him on the sunlit Cambridge stone steps", "hearing": "Judge Takahashi's sharp gavel cracking cleanly across the public federal audio feed", "touch_and_kinesthetics": "Intact Oct 2028 Bern slip flat inside his wool coat", "smell": "Cool March air off Harvard Square", "taste": "Clean air"},
                    "triggered_memories": ["Beat 180 hearing the Senate gavel fall 60-40 from behind the public gallery rail"],
                    "emotions": {"surface_emotion": "austere grounded stillness", "hidden_underlying_emotion": "deep quiet gratitude that Merrimack Valley's 900 nurses stay safe"},
                    "needs": ["Power phones cleanly back off and re-enter NEUP's assembly chamber at 4:55 PM to close the 10-day forum"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_robert_takahashi",
                    "entity_type": "human",
                    "unconscious_effects": "Complete judicial certainty after building an airtight Rutledge and untruncated-evidence record.",
                    "whole_life_pressure": "Finishing his written bench opinion before 5:30 PM clerk cutoff.",
                    "sensory_perceptions": {"sight": "Novak clasping Castellano's shoulder in row one while Alcott packs stiffly", "hearing": "Courtroom doors swinging wide behind the departing press bench", "touch_and_kinesthetics": "Heavy walnut gavel set cleanly beside Osei's stamped certificate", "smell": "Oak and paper", "taste": "Water"},
                    "triggered_memories": ["Beat 239 promising he would not let a 6:00 PM payroll axe rush his courtroom blindly"],
                    "emotions": {"surface_emotion": "composed federal finality", "hidden_underlying_emotion": "quiet pride in keeping federal law spotless against corporate timing pressure"},
                    "needs": ["Sign and file the written memorandum opinion by 5:30 PM"],
                    "intentions": "Retire to chambers to finalize the written Rutledge opinion.",
                    "internal_monologue": "Clean Rutledge order, zero ERISA overreach, Commonwealth Metro's commercial contract respected, and HHS gets the truncated Equation Four file. Let the First Circuit read that if they dare.",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath blazing triumphant as Neutral-Access Chapter 176J goes live un-stayed.",
                    "whole_life_pressure": "Ninety-six minutes to lock Merrimack Valley's $28M stabilization transfer into DOI ink before 6:00 PM.",
                    "sensory_perceptions": {"sight": "Novak already dialing his Lowell CFO from the corridor threshold", "hearing": "Walsh congratulating Claire and Rachel briskly", "touch_and_kinesthetics": "Chapter 176J transfer packets ready in her leather portfolio", "smell": "Courtroom polish", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 231 pledging to Greg Novak that Massachusetts would not leave his nurses naked"],
                    "emotions": {"surface_emotion": "flinty electric resolve", "hidden_underlying_emotion": "immense satisfaction after twenty-four years defending Massachusetts insurance solvency"},
                    "needs": ["Execute Merrimack Valley's $28M stabilization pool transfer cleanly before 6:00 PM tonight"],
                    "intentions": "Walk straight back to State Street with Walsh, Claire, Rachel, Novak, and Castellano to beat 6:00 PM.",
                    "internal_monologue": "Un-stayed! Ninety-six minutes until six o'clock, and Merrimack Valley's transfer ink dries before five-fifty-five!",
                },
                {
                    "character_id": "npc_gregory_novak",
                    "entity_type": "human",
                    "unconscious_effects": "trg_second_hospital_stabilization_oath roaring straight toward final completion at 6:00 PM.",
                    "whole_life_pressure": "Getting his Lowell CFO's counter-signature onto Massachusetts's Neutral-Access bridge by 5:50 PM.",
                    "sensory_perceptions": {"sight": "Castellano's weathered grin beside him in row one", "hearing": "Judge Takahashi explicitly citing his nine hundred nurses from the federal bench", "touch_and_kinesthetics": "Steady hand dialing his Lowell hospital counsel", "smell": "Oak and wool", "taste": "Mint"},
                    "triggered_memories": ["Beat 231 pushing Northstar's federal hardship affidavit aside in Lowell Library"],
                    "emotions": {"surface_emotion": "fierce quiet relief", "hidden_underlying_emotion": "profound gratitude he refused to sign a lie on Tuesday"},
                    "needs": ["Lock Merrimack Valley's $28M bridge onto Massachusetts's stabilization pool before Holdings' 6:00 PM deadline"],
                    "intentions": "Counter-sign the Neutral-Access Stabilization transfer at State Street ahead of 6:00 PM.",
                    "internal_monologue": "Holdings' six o'clock axe just hit solid Massachusetts steel. Time to get our nurses' ink dry.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, unsentimental acceptance receiving Alcott's brief hallway call at NEUP during recess.",
                    "whole_life_pressure": "Finishing his clean six-page signed NEUP mathematical dissent before 4:55 PM.",
                    "sensory_perceptions": {"sight": "Freshly printed NEUP galley pages beside his black fountain pen", "hearing": "Alcott's terse voice confirming Takahashi denied both injunction and stay", "touch_and_kinesthetics": "Steady hand reviewing his multi-comorbidity appendix equations", "smell": "Hot laser toner and mahogany", "taste": "Dry espresso"},
                    "triggered_memories": ["Beat 245 Konrad offering printed appendix space inside his own book"],
                    "emotions": {"surface_emotion": "cool unshaken composure", "hidden_underlying_emotion": "clear recognition that Northstar must pivot to lawful open denominators tomorrow instead of dying on appeal"},
                    "needs": ["Sign his NEUP published dissent with dignity at 4:55 PM and brief Northstar's board honestly tonight"],
                    "intentions": "Take his chair inside NEUP's assembly chamber at 4:55 PM sharp.",
                    "internal_monologue": "Takahashi denied the stay and referred Appendix C to HHS. Fighting a First Circuit appeal over falsified Equation Four would sink the whole firm. Sign this honest dissent at four-fifty-five, then tell the board the truth tonight.",
                    "offscreen_activity": "Takes Alcott's call during NEUP recess, decides privately against pointless First Circuit warfare, and finishes signing his six-page published multi-comorbidity dissent ahead of 4:55 PM.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "100% absolute zero-contact First Circuit firewall intact under Judge Morales.",
                    "whole_life_pressure": "Walking home through melting Burlington snow wholly disconnected from Boston's docket.",
                    "sensory_perceptions": {"sight": "Pink late-March clouds over Lake Champlain", "hearing": "Crisp slush underfoot", "touch_and_kinesthetics": "Cold wind on his collar", "smell": "Pine and thawing earth", "taste": "Crisp air"},
                    "triggered_memories": ["Beat 217 absolute zero contact"],
                    "emotions": {"surface_emotion": "grounded calm", "hidden_underlying_emotion": "steady patience waiting for every appeal clock to expire cleanly"},
                    "needs": ["Keep First Circuit firewall spotless until any appeal possibility is permanently extinguished"],
                    "intentions": "Stay wholly unreachable from Boston and Cambridge.",
                    "internal_monologue": "Even if Boston ruled today, an appeal window stays open until dismissal. Stay off every line.",
                    "offscreen_activity": "Walks home in Burlington maintaining 100% absolute zero-contact First Circuit isolation.",
                },
            ],
        },
        "screenplay_beat": {"script": s246},
        "player_handoff": {
            "active_dilemma": "Judge Takahashi denied both ERISA preemption and Alcott's 48-hour stay from the bench under Rutledge and referred CMS Appendix C to HHS, leaving 35 minutes until NEUP's 4:55 PM closing gavel.",
            "prompt": "Power phones off cleanly and re-enter NEUP's sunlit mahogany assembly chamber at 4:55 PM as Prof. Osei, Prof. Patricia Brennan, Chair Bernard Kowalczyk, Dr. Evelyn Park, Dr. Nora Lindholm, and Julian Ferrara lock historic Open-Review Print Lock.",
        },
    }))

    # =========================================================================
    # BEAT 247: Mon Mar 29, 2027 - 4:55 PM | NEUP Assembly Chamber | "Five O'Clock Print Lock"
    # =========================================================================
    p247 = (
        "Advancing thirty-five minutes back inside New England University Press's golden-lit mahogany assembly "
        "chamber at 4:55 PM Monday, March twenty-ninth with our phones completely dark per Prof. Brennan's academic "
        "rule, I sit calmly in my unpaid author chair beside wholly trigger-free Miriam and Dr. Nora Lindholm, "
        "my intact October 2028 Bern censure slip (eighteen and a half honest months remaining, one hundred "
        "percent of pre-October-2028 press royalties irrevocably escrowed into public open-data libraries) resting "
        "squarely beside the freshly printed galley proof of On Social Gravity and Unrigged Choice. Watching "
        "Julian Ferrara sign his published mathematical dissent without theatrics across oak, I sit motionless "
        "as Prof. Samuel Osei enters his binding certification, Prof. Patricia Brennan flips her board vote to "
        "concurring, and Chair Prof. Bernard Kowalczyk gavels the ten-day Open Named Peer-Review Forum closed."
    )
    s247 = "\n".join([
        "INT. NEW ENGLAND UNIVERSITY PRESS ASSEMBLY CHAMBER - LATE AFTERNOON",
        "",
        "Five-o'clock sun warms mahogany. Ferrara caps his pen atop his dissent before Osei, Kowalczyk, Park, Brennan, Konrad, Miriam, and Nora.",
        "",
        "JULIAN FERRARA",
        "Signed cleanly at four-fifty-five, Chair Kowalczyk, zero footnotes omitted. Page twenty-two stays cleanly falsified on raw five-state arithmetic, and my six-page multi-comorbidity dissent enters print intact beside Chapter Four, Section Four-Point-Four. Thank you for running an honest room, Professor Osei, Professor Brennan, and Mr. Lindner. Good evening, Cambridge.",
        "",
        "PROF. SAMUEL OSEI",
        "Recorded at four-fifty-seven PM, completing my independent MIT verifier mandate permanently! Equation Twelve holds empirically verified at zero-point-eight-three-eight percent, Section Four-Point-Four carries Mr. Lindner's signed seventy-four-point-six-percent multi-comorbidity qualification, page twenty-two's symmetric shift-worker elasticity stands formally falsified at p below zero-point-zero-zero-zero-one, AND Mr. Ferrara's signed mathematical dissent prints intact side by side! My empirical falsification bar stands completely fulfilled and retired! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_forum_empirical_falsification_bar",
            trigger_id="trg_open_forum_empirical_falsification_bar",
            targets=["npc_samuel_osei"],
            magnitude=75,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "completed_mit_certification_clearing_unredacted_print_lock_with_signed_errata_and_published_dissent",
            },
            cause="Prof. Samuel Osei enters binding mathematical certification ahead of 5:00 PM, retiring his empirical falsification bar cleanly",
        ),
        "",
        "Brennan rests both hands on the open galley stack.",
        "",
        "PROF. PATRICIA BRENNAN",
        "Enter one formal amendment onto our board minutes before you bang that gavel, Bernard! Ten days ago I cast NO fearing partisan theater and endowment ruin. Watching Mr. Lindner accept two honest empirical qualifications, escrow every penny of pre-October-2028 royalties into open libraries, AND invite his chief opponent's signed dissent onto the printed page taught even a sixty-one-year-old skeptic something new. Record my vote formally amended to CONCURRING IN UNREDACTED PRINT LOCK!",
        "",
        "Kowalczyk lifts his wooden gavel above walnut. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_editorial_board_open_forum_standard",
            trigger_id="trg_editorial_board_open_forum_standard",
            targets=["npc_bernard_kowalczyk"],
            magnitude=75,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "completed_historic_open_review_print_lock_with_brennan_concurring",
            },
            cause="Chair Kowalczyk closes the 10-day Open Named Peer-Review Forum cleanly at 4:59 PM locking unredacted print",
        ),
        "",
        "PROF. BERNARD KOWALCZYK",
        "Four-fifty-nine PM! By affirmed Editorial Board mandate with Professor Patricia Brennan concurring, the Ten-Day Open Named Peer-Review Forum stands CLOSED and On Social Gravity and Unrigged Choice enters UNREDACTED PRINT LOCK, publishing Chapters One through Four, Mr. Lindner's signed errata, Professor Osei's MIT verification certificate, AND Mr. Julian Ferrara's signed mathematical dissent side by side! Mr. Lindner's intact October 2028 Bern censure and one-hundred-percent pre-October-2028 open-data royalty escrow remain untouched! Gavel down! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_neup_print_lock_galley",
            magnitude=100,
            changes={
                "ownership_possession": "neup_cambridge_and_pc_konrad_author_proof_copy",
                "spatial_location": "neup_assembly_chamber_mahogany_table",
                "functional_or_digital_state": "locked_unredacted_open_review_print_containing_chapters_1_to_4_signed_0_838_and_74_6_errata_osei_certificate_and_ferrara_published_dissent_with_100_percent_pre_oct_2028_royalties_escrowed",
            },
            cause="NEUP locks historic unredacted Open-Review Print Lock at 4:59 PM on pure mathematical merits",
        ),
        "",
        "The gavel raps once. Park hands Konrad his proof as Nora shuts her ledger. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_monograph_open_referee_clause",
            trigger_id="trg_monograph_open_referee_clause",
            targets=["npc_nora"],
            magnitude=75,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "completed_unredacted_open_review_without_commercial_censorship",
            },
            cause="On Social Gravity and Unrigged Choice clears open mathematical peer review cleanly, retiring Nora's Open Referee Replication Rule",
        ),
        "",
        "NORA",
        "My Six-University open-referee docket just closed in full daylight, Evelyn and Bernard, zero censorship, both sides of the page printed honestly! Now check the clock, Konrad and Miriam: five-oh-five PM, fifty-five minutes until Northstar Holdings' six o'clock axe tests State Street! Let us catch the Red Line back across the river!",
    ])
    beats.append((p247, {
        "turn_metadata": {
            "beat_id": 247,
            "scene_title": "Five O'Clock Print Lock",
            "location_id": "loc_neup_assembly_chamber",
            "in_world_timestamp": "2027-03-29T16:55:00Z",
            "in_world_day_label": "Monday, Mar 29, 2027 - 4:55 PM",
        },
        "author_simulation": {
            "time_step_duration": "35 minutes",
            "calendar_check": "Advances monotonically +35m from Beat 246 (Mon Mar 29 4:20 PM) to Mon Mar 29 4:55 PM.",
            "why_cut_here": "Historic Cambridge climax! Retires ALL THREE NEUP/Monograph Season 4 triggers cleanly to `expired` (`trg_open_forum_empirical_falsification_bar`, `trg_editorial_board_open_forum_standard`, `trg_monograph_open_referee_clause`), flips conservative skeptic Patricia Brennan to Concurring, preserves Ferrara's dignity via his signed published dissent, and honors Konrad's intact Oct 2028 Bern censure + 100% pre-Oct-2028 royalty escrow!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Kowalczyk, Osei, Park, and Brennan want to close NEUP's historic 10-day Open Named Peer-Review Forum strictly on mathematical merits before 5:00 PM",
                    "what_if_they_fail": "Any procedural defect or partisan overreach could undo a landmark university-press precedent",
                    "why_now": "4:55 PM Monday March 29 - five minutes before NEUP's binding 5:00 PM forum close and sixty-five minutes before Holdings' 6:00 PM Merrimack axe",
                },
                "value_charge_flip": "monograph_censorship_fight: fourteen_day_excision_ultimatum -> historic_open_review_print_lock_with_published_dissent",
                "active_opposition_and_clock": "6:00 PM Holdings Merrimack Valley $28M credit axe across the river (65 min) + Wed Mar 31 Baystate $34M cliff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Closing an intense ten-day open mathematical peer review cleanly so both author and named opponent walk out beneath an unimpeachable scholarly record.",
            "pressure_and_dilemma": "Celebrate a genuine landmark in academic publishing without losing focus on the 6:00 PM Merrimack Valley hospital clock ticking fifty-five minutes away across the Charles River.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_open_forum_empirical_falsification_bar", "status": "expired_explicitly", "targets": ["npc_samuel_osei"], "interaction_or_collision": "Expired cleanly at 4:57 PM upon Osei's binding mathematical certification of both chapters and dissent."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "expired_explicitly", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Expired cleanly at 4:59 PM upon NEUP's Unredacted Open-Review Print Lock with Brennan concurring."},
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "expired_explicitly", "targets": ["npc_nora"], "interaction_or_collision": "Expired cleanly at 4:59 PM as On Social Gravity and Unrigged Choice clears open mathematical review without commercial censorship."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Active across the river as Claire and Martha execute Merrimack Valley's pre-6:00 PM transfer."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Active across the river ahead of Northstar's final DOI reconciliation."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Active awaiting Baystate's Wednesday March 31 stop-loss completion."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "firing", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Novak is currently executing Merrimack Valley's $28M Neutral-Access Stabilization transfer before 6:00 PM!"},
            ],
            "who_knows_what": {
                "npc_bernard_kowalczyk": {
                    "knows": ["Print lock passed cleanly with Patricia Brennan concurring", "Both Konrad's errata and Ferrara's signed dissent print side by side", "Konrad's intact Oct 2028 Bern censure and 100% pre-Oct-2028 royalty escrow stand untouched"],
                    "falsely_believes": ["Ferrara is heading straight back to Boston to fight federal appeal rather than pivoting toward Massachusetts compliance"],
                    "hides": ["Deep thirty-year career fulfillment knowing NEUP just set a national publishing benchmark"],
                    "must_not_know": ["What Bern's 2028 Censure-Review Commission is about to mail Konrad later this week"],
                    "nested_tom": ["Kowalczyk knows Evelyn Park and Patricia Brennan will remember this five-o'clock gavel for the rest of their careers"],
                },
                "npc_nora": {
                    "knows": ["Her Open Referee Replication Rule is cleanly fulfilled and retired", "Her Six-University ledger carries over 22,000 open downloads", "Fifty-five minutes remain until Merrimack Valley's 6:00 PM deadline"],
                    "falsely_believes": ["Northstar Holdings may still try a last-second legal stunt at 6:00 PM"],
                    "hides": ["Fierce quiet pride that she owned her Beat 244 slip and watched print lock land clean"],
                    "must_not_know": ["That Julian Ferrara will knock on Konrad's Cambridge door alone tomorrow morning"],
                    "nested_tom": ["Nora knows Patricia Brennan's concurring vote would never have happened without Konrad's zero-ego Section 4.4 concession"],
                },
            },
            "cause_and_effect": "Beat 245 Konrad's published-dissent concession -> Because Osei certifies untruncated truth, Ferrara signs his dissent cleanly, and Brennan flips to concurring -> Chair Kowalczyk locks unredacted Open-Review Print Lock at 4:59 PM, cleanly retiring all three NEUP/Monograph Season 4 triggers.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_patricia_brennan",
                    "obvious_cliche_reaction": "Stays stubbornly silent in the corner after losing the earlier 7-to-6 vote.",
                    "original_chosen_reaction": "Publicly amends her earlier NO vote to CONCURRING IN UNREDACTED PRINT LOCK specifically because Konrad invited his rival's signed dissent onto the page.",
                    "new_light_reframe": "Rewards principled skepticism with genuine earned conversion rooted in institutional integrity.",
                    "voice_fingerprint_check": "Dry, earned academic gravitas ('even a sixty-one-year-old skeptic something new', 'CONCURRING IN UNREDACTED PRINT LOCK').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet fulfillment holding the stamped Open-Review galley proof without a single cent of personal royalty taken before Oct 2028.",
                    "whole_life_pressure": "Crossing back to State Street to stand outside the frosted glass as 6:00 PM strikes for Merrimack Valley.",
                    "sensory_perceptions": {"sight": "Golden five-o'clock light across the stamped galley stack and Brennan's genuine warm nod", "hearing": "Chair Kowalczyk's final wooden gavel echoing cleanly off tall oak", "touch_and_kinesthetics": "Warm fresh paper stock beneath his fingers beside his intact Bern slip", "smell": "Fresh print ink and mahogany", "taste": "Clean air"},
                    "triggered_memories": ["Beat 64 laying a blank opening manuscript page beside Beat 1's Briggs receipt in November frost"],
                    "emotions": {"surface_emotion": "austere serene completeness", "hidden_underlying_emotion": "quiet awe that an honest book actually cleared daylight carrying both sides of the page"},
                    "needs": ["Ride back to Boston with Miriam and Nora to stand witness past 6:00 PM for Merrimack Valley"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free radiance; watching Konrad's blank November page become a stamped Open-Review landmark.",
                    "whole_life_pressure": "Her Stowe receipt and Konrad's print-lock galley resting side by side inside her satchel.",
                    "sensory_perceptions": {"sight": "Evelyn Park beaming quietly beside Bernard Kowalczyk and Samuel Osei", "hearing": "Nora already checking the Red Line clock for State Street", "touch_and_kinesthetics": "Warm linen of her wool scarf as she shoulders her satchel", "smell": "Fresh galley ink", "taste": "Plain water"},
                    "triggered_memories": ["Beat 192 calling out the exact two fights waiting on the February corner shelf"],
                    "emotions": {"surface_emotion": "luminous quiet joy", "hidden_underlying_emotion": "deep pride in watching both Stowe and On Social Gravity clear daylight in the same four days"},
                    "needs": ["Cross to State Street with Konrad and Nora to see Merrimack Valley pass 6:00 PM safely"],
                    "intentions": "Walk out into Harvard Square dusk beside Konrad and Nora.",
                    "internal_monologue": "Stowe stamped Friday morning, On Social Gravity locked Monday at five with both sides of the page intact. Now let us watch six o'clock pass cleanly on State Street.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause retired cleanly into settled scholarly completeness.",
                    "whole_life_pressure": "Racing across the river before 6:00 PM strikes on Gregory Novak's hospital line.",
                    "sensory_perceptions": {"sight": "Closed Six-University open-referee tab on her laptop", "hearing": "Kowalczyk thanking her warmly for holding the mathematical bar", "touch_and_kinesthetics": "Brisk grip on her laptop satchel", "smell": "Mahogany and dusk air", "taste": "Mint"},
                    "triggered_memories": ["Beat 189 pledging her open-referee rule across from Briggs Coffee Roasters"],
                    "emotions": {"surface_emotion": "bright clear satisfaction", "hidden_underlying_emotion": "deep gratitude for how far she has come since stealing a sip of coffee in Beat 2"},
                    "needs": ["Get to State Street before 6:00 PM to hear Merrimack Valley's transfer confirm"],
                    "intentions": "Catch the Red Line straight downtown with Konrad and Miriam.",
                    "internal_monologue": "Print lock sealed, Patricia concurring, and not one shortcut taken. Now let us make sure Greg Novak's nurses beat six o'clock.",
                },
                {
                    "character_id": "npc_bernard_kowalczyk",
                    "entity_type": "human",
                    "unconscious_effects": "trg_editorial_board_open_forum_standard retired permanently in triumph.",
                    "whole_life_pressure": "Sending the final galley manifest to NEUP's spring production press.",
                    "sensory_perceptions": {"sight": "Brennan shaking Evelyn Park's hand warmly beside the galley stack", "hearing": "Soft rustle of Ferrara's signed dissent pages settling neatly behind Chapter Four", "touch_and_kinesthetics": "Smooth walnut gavel resting warm in his palm", "smell": "Old wood and fresh print", "taste": "Black tea"},
                    "triggered_memories": ["Beat 220 refusing to let a commercial actuary rent a one-year veto over double-blind review"],
                    "emotions": {"surface_emotion": "warm silver-bearded pride", "hidden_underlying_emotion": "rare certainty that tonight's decision will outlive everyone in the room"},
                    "needs": ["Transmit the locked open-review galley package to NEUP's production press tonight"],
                    "intentions": "Walk Evelyn Park and Patricia Brennan out to Harvard Square for a quiet celebratory tea.",
                    "internal_monologue": "Both sides of the page in open daylight, Patricia concurring, and zero personal profit taken before October 2028. That is why a university press exists.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gregory_novak",
                    "entity_type": "human",
                    "unconscious_effects": "trg_second_hospital_stabilization_oath minutes away from completing his $28M stabilization transfer.",
                    "whole_life_pressure": "Waiting on his Lowell CFO's final electronic counter-signature before 6:00 PM.",
                    "sensory_perceptions": {"sight": "Blue DOI transfer confirmation queue ticking on Martha Delgado's terminal", "hearing": "Claire and Catherine double-checking routing lines", "touch_and_kinesthetics": "Coat draped over a State Street chair back", "smell": "Office coffee", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 237 slamming Holdings' Monday 6:00 PM fax onto Copley oak"],
                    "emotions": {"surface_emotion": "taut steady anticipation", "hidden_underlying_emotion": "fierce protective relief for 900 nurses"},
                    "needs": ["Complete Merrimack Valley's $28M Neutral-Access Stabilization transfer ahead of 6:00 PM"],
                    "intentions": "Sign and log Merrimack Valley's final transfer confirmation at 5:52 PM.",
                    "internal_monologue": "Eight minutes early, every dollar verified, and Holdings' six o'clock axe hits empty air.",
                    "offscreen_activity": "Completes Merrimack Valley's electronic counter-signature onto Massachusetts's Neutral-Access Chapter 176J Stabilization Pool alongside Delgado and Walsh.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "100% absolute zero-contact First Circuit firewall intact under Judge Morales.",
                    "whole_life_pressure": "Cooking plain pasta in his Burlington apartment wholly disconnected from Boston.",
                    "sensory_perceptions": {"sight": "Steam rising off a saucepan", "hearing": "Kettle simmering softly", "touch_and_kinesthetics": "Wooden spoon steady in hand", "smell": "Garlic and basil", "taste": "Warm broth"},
                    "triggered_memories": ["Beat 217 absolute zero contact"],
                    "emotions": {"surface_emotion": "peaceful evening calm", "hidden_underlying_emotion": "quiet confidence in his circle"},
                    "needs": ["Stay 100% zero-contact until federal dismissal permanently extinguishes any First Circuit appeal"],
                    "intentions": "Keep his phone untouched on the counter.",
                    "internal_monologue": "Keep the wall spotless until the appellate clock actually dies.",
                    "offscreen_activity": "Cooks dinner in Burlington maintaining 100% absolute zero-contact First Circuit isolation.",
                },
            ],
        },
        "screenplay_beat": {"script": s247},
        "player_handoff": {
            "active_dilemma": "NEUP locked historic unredacted Open-Review Print Lock at 4:59 PM (retiring all three Cambridge/Monograph triggers with Patricia Brennan concurring and Ferrara's signed dissent printed side by side), leaving sixty minutes before Holdings' 6:00 PM Merrimack Valley axe!",
            "prompt": "Cross back to State Street at 6:10 PM, sitting cleanly outside the frosted glass honoring your Oct 2028 Bern rail, to learn whether Merrimack Valley's $28M transfer beat six o'clock.",
        },
    }))

    # =========================================================================
    # BEAT 248: Mon Mar 29, 2027 - 6:10 PM | MA Open Audit Board Office | "Ten Minutes Past Six"
    # =========================================================================
    p248 = (
        "Advancing one hour and fifteen minutes back across the Charles River into crisp Boston dusk to 6:10 PM "
        "Monday, March twenty-ninth, ten full minutes past Northstar Holdings' accelerated six o'clock credit axe, "
        "I keep my winter coat buttoned and take my familiar plain wooden hallway chair two feet outside the open "
        "frosted-glass doorway of Massachusetts's Open Civic Utility Audit Board beside my self-paid T receipt, "
        "NEUP's stamped Print Lock galley proof, and my intact October 2028 Bern censure slip so zero Massachusetts "
        "insurance or hospital consulting crosses my threshold. Listening silently as Claire Hargrove, Dr. Rachel "
        "Solis, Chief Examiner Martha Delgado, Assistant AG Catherine Walsh, Miriam, and Nora take Gregory Novak "
        "and Victor Castellano live on speakerphone straight past the six o'clock mark."
    )
    s248 = "\n".join([
        "INT. MASSACHUSETTS OPEN AUDIT BOARD OFFICE - EARLY EVENING",
        "",
        "Dusk blue settles over State Street windows and four humming city utility charts. Konrad sits cleanly outside the open frosted doorway beside his Bern slip and stamped galley proof as Claire, Rachel, Delgado, Walsh, Miriam, and Nora lean around Gregory Novak and Victor Castellano on speaker.",
        "",
        "GREGORY NOVAK (OVER SPEAKER)",
        "Six-ten PM in Lowell, everyone, and my CFO just poured two fingers of rye in the hallway! At five-fifty-two PM, eight full minutes before Northstar Holdings' accelerated credit axe struck, Merrimack Valley's TWENTY-EIGHT-MILLION-DOLLAR stop-loss corridor locked clean onto Massachusetts's Neutral-Access Chapter One-Seventy-Six-J Stabilization Pool! Holdings' six o'clock freeze bounced straight off Judge Takahashi's un-stayed federal bench order, and all NINE HUNDRED Merrimack Valley nurses keep every cent of June payroll! My stabilization oath stands completely fulfilled! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_second_hospital_stabilization_oath",
            trigger_id="trg_second_hospital_stabilization_oath",
            targets=["npc_gregory_novak"],
            magnitude=75,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "completed_28m_merrimack_corridor_shielded_past_6pm_holdings_axe",
            },
            cause="Merrimack Valley's $28M stop-loss corridor transfers cleanly onto Massachusetts's Neutral-Access Stabilization Pool at 5:52 PM, expiring Novak's oath",
        ),
        "",
        "VICTOR CASTELLANO (OVER SPEAKER)",
        "Amen from Springfield, Greg! Two Massachusetts safety-net hospital networks standing cleanly on open state ground! Forty-one hours left until my Wednesday March thirty-first thirty-four-million-dollar stop-loss close, Martha, and with Judge Takahashi's Rutledge ruling already entered in writing at five-twenty-five, Baystate's trustees just voted to wire our final stabilization transfer Wednesday morning at eleven sharp!",
        "",
        "CATHERINE WALSH",
        "Keep every celebration grounded in honest ink, everyone, because two real boundaries still stand tonight! First, Commonwealth Metro Health notified my office at five-thirty that they are staying squarely on their NINE-MILLION-DOLLAR Northstar commercial contract! Zero magic three-for-three sweep; they like their commercial guarantee, and under our vendor-neutral rule they have every lawful right to keep it while filing open aggregate numbers!",
        "Second, Steven Alcott STILL holds a statutory First Circuit notice-of-appeal window until Northstar either appeals or stipulates dismissal! That means Tobias Marsh stays at ONE HUNDRED PERCENT ABSOLUTE ZERO CONTACT up in Burlington until that federal docket closes with prejudice!",
        "",
        "MARTHA DELGADO",
        "Agreed down to the comma, Catherine! Tomorrow morning Northstar's board wakes up staring at a denied federal injunction, an HHS referral on truncated Appendix C, two broken hospital networks, AND Professor Samuel Osei's MIT verification sitting on the open public ledger! Let us see whether Julian Ferrara talks his board into fighting a doomed appeal OR walking into my Causeway Street hearing room Wednesday at eleven-thirty to withdraw their sixty-five-dollar shift-worker surcharge cleanly! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martha_delgado",
            magnitude=25,
            changes={
                "emotional": "flinty_electric_resolve -> seasoned_calm_victory_vigilance",
            },
            cause="Merrimack Valley beats 6:00 PM cleanly while Delgado holds steady for Wednesday March 31",
        ),
        "",
        "CLAIRE HARGROVE",
        "And congratulations on NEUP's five o'clock print lock, Konrad, Nora, and Miriam, with Patricia Brennan concurring AND Julian Ferrara's own signed dissent printed beside Chapter Four! Our four-city utility board closed Monday steady at seventy-nine-point-six percent. Go back across the river, Konrad and Miriam, eat warm supper, and turn your phones off until Tuesday morning!",
        "",
        "MIRIAM",
        "Print lock stamped, Judge Takahashi's written Rutledge order on the docket, Merrimack Valley's nine hundred nurses safe past six o'clock, and zero shortcuts anywhere on the ledger. Good night, State Street; see you Wednesday morning!",
    ])
    beats.append((p248, {
        "turn_metadata": {
            "beat_id": 248,
            "scene_title": "Ten Minutes Past Six",
            "location_id": "loc_ma_audit_board_office",
            "in_world_timestamp": "2027-03-29T18:10:00Z",
            "in_world_day_label": "Monday, Mar 29, 2027 - 6:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 15 minutes",
            "calendar_check": "Advances monotonically +1h 15m from Beat 247 (Mon Mar 29 4:55 PM) to Mon Mar 29 6:10 PM.",
            "why_cut_here": "Clears Holdings' 6:00 PM Merrimack Valley credit axe cleanly (retiring `trg_second_hospital_stabilization_oath` to `expired` as all 900 nurses stand safe!), while honoring REAL scars and institutional boundaries: Commonwealth Metro Health stays lawfully on its $9M Northstar commercial contract, Tobias Marsh stays at 100% zero-contact until federal appeal closes, and Baystate's Wednesday March 31 cliff remains 41 hours ahead.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Novak and Delgado need Merrimack Valley's $28M bridge locked before Holdings' 6:00 PM axe; Walsh needs everyone to honor real remaining boundaries (Commonwealth Metro's lawful $9M track and Tobias's First Circuit isolation)",
                    "what_if_they_fail": "Premature celebration or contacting Tobias before dismissal could taint Judge Morales's court",
                    "why_now": "6:10 PM Monday March 29 - ten minutes past Holdings' defeated 6:00 PM credit deadline",
                },
                "value_charge_flip": "merrimack_6pm_cliff: imminent_payroll_freeze -> shielded_safely_with_honest_remaining_boundaries",
                "active_opposition_and_clock": "41 hours to Baystate's Wed Mar 31 $34M close + Northstar's First Circuit appeal decision + Northstar's May 1 Chapter 176J compliance.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Closing out Monday's breathless five-hour gauntlet honestly without pretending every commercial actor surrendered or that federal appeal clocks vanished.",
            "pressure_and_dilemma": "Celebrate four retired triggers cleanly while keeping strict discipline through Wednesday March 31 and honoring Tobias Marsh's First Circuit wall.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "expired_explicitly", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Expired cleanly at 6:10 PM after Merrimack Valley's $28M transfer locked at 5:52 PM past Holdings' 6:00 PM axe."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano schedules Baystate's final $34M stabilization close for Wednesday March 31 at 11:00 AM."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado holds May 1 Chapter 176J rate certification pending Northstar's formal surcharge withdrawal or open reconciliation Wednesday."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire awaits Northstar's unredacted aggregate zero-PII denominator publication Wednesday."},
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["Merrimack Valley's $28M line cleared at 5:52 PM safely past 6:00 PM", "Commonwealth Metro Health stayed on its $9M Northstar contract lawfully", "NEUP locked unredacted print with Ferrara's signed dissent", "Tobias remains 100% zero-contact until federal dismissal"],
                    "falsely_believes": ["Northstar's board might take until Wednesday morning to decide on appeal"],
                    "hides": ["Profound quiet pride watching four Massachusetts cities hold 79.6% while hospitals break free"],
                    "must_not_know": ["That Julian Ferrara will visit Konrad's Cambridge doorstep alone at 8:10 AM tomorrow"],
                    "nested_tom": ["Claire knows Konrad and Miriam earned a completely uninterrupted night in Cambridge"],
                },
                "npc_catherine_walsh": {
                    "knows": ["Judge Takahashi filed his written Rutledge opinion at 5:25 PM", "Merrimack Valley is safe", "Alcott still holds a statutory First Circuit appeal window"],
                    "falsely_believes": ["Alcott will spend tonight pressuring Northstar's board to file a notice of appeal"],
                    "hides": ["Quiet relief knowing Takahashi's 5:25 PM opinion is practically appeal-proof"],
                    "must_not_know": ["That Ferrara is already advising Northstar's board to stipulate dismissal with prejudice"],
                    "nested_tom": ["Walsh respects how fiercely this group guards Tobias Marsh's federal clerkship ethics"],
                },
            },
            "cause_and_effect": "Beat 246 Takahashi's un-stayed Rutledge bench order -> Because Merrimack Valley locks its $28M stabilization transfer at 5:52 PM -> Holdings' 6:00 PM axe collapses harmlessly, retiring Novak's oath cleanly while leaving Baystate's Wednesday close and Northstar's compliance decision ahead.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_catherine_walsh",
                    "obvious_cliche_reaction": "Declares total victory over every hospital in Massachusetts and invites Tobias to celebrate immediately.",
                    "original_chosen_reaction": "Crisply underscores both remaining hard realities: Commonwealth Metro Health stayed lawfully with Northstar for $9M, and Tobias stays at 100% zero-contact until any First Circuit appeal window formally dies.",
                    "new_light_reframe": "Keeps institutional realism razor-sharp right through the finale denouement.",
                    "voice_fingerprint_check": "Sharp Massachusetts AAG discipline ('Zero magic three-for-three sweep', 'until that federal docket closes with prejudice').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet exhaustion turning into clean relief outside the frosted State Street glass.",
                    "whole_life_pressure": "Walking back to Cambridge with Miriam carrying both her Stowe receipt and NEUP's stamped galley proof.",
                    "sensory_perceptions": {"sight": "Four thriving city utility charts glowing steady beyond frosted glass", "hearing": "Greg Novak's rough laugh over speakerphone confirming nine hundred nurses safe", "touch_and_kinesthetics": "Stamped NEUP galley proof resting solid under his arm beside his intact Bern slip", "smell": "Cold evening air off State Street", "taste": "Clean air"},
                    "triggered_memories": ["Beat 231 speaking one single unpaid sentence from two tables back in Lowell Library"],
                    "emotions": {"surface_emotion": "settled quiet relief", "hidden_underlying_emotion": "deep warmth looking forward to an unhurried evening alone with Miriam"},
                    "needs": ["Return to Cambridge with Miriam for warm supper and an uninterrupted night"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free completeness; watching four of seven Season 4 triggers close in one clean afternoon.",
                    "whole_life_pressure": "Ready to close every legal binder and celebrate Friday's Stowe submission and Monday's print lock in quiet warmth.",
                    "sensory_perceptions": {"sight": "Konrad sitting calmly in his hallway chair without needing one ounce of credit", "hearing": "Victor Castellano confirming Wednesday at eleven sharp", "touch_and_kinesthetics": "Warm wool coat buttoned against March dusk", "smell": "State Street coffee and crisp twilight", "taste": "Plain water"},
                    "triggered_memories": ["Beat 235 telling Konrad how light her shoulders felt once Stowe stamped clean"],
                    "emotions": {"surface_emotion": "bright restful joy", "hidden_underlying_emotion": "deep longing for a slow, quiet Cambridge night beside Konrad"},
                    "needs": ["Take Konrad back across the river for supper and quiet closeness"],
                    "intentions": "Walk out into Boston dusk hand in hand with Konrad.",
                    "internal_monologue": "Nine hundred nurses safe in Lowell, print lock stamped in Cambridge, and Stowe bound in Vermont. Tonight belongs strictly to the two of us.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule poised smoothly for Wednesday's final Massachusetts disclosure.",
                    "whole_life_pressure": "Wrapping Monday's four-city utility tally (79.6%) before finally heading home.",
                    "sensory_perceptions": {"sight": "Rachel stretching tired shoulders beside the green binders", "hearing": "Delgado confirming Wednesday morning's 11:30 AM Causeway Street calendar", "touch_and_kinesthetics": "Warm steel desk corner beneath her palm", "smell": "Paper and tea", "taste": "Black tea"},
                    "triggered_memories": ["Beat 200 snapping at Nora before Rachel's numbers unlocked Section 6(b)"],
                    "emotions": {"surface_emotion": "crisp grounded pride", "hidden_underlying_emotion": "deep respect for how cleanly every ally held their own lane today"},
                    "needs": ["Prepare for Wednesday's Baystate close and Northstar's final Section 6(b) filing"],
                    "intentions": "Close State Street at 6:30 PM and get eight real hours of sleep.",
                    "internal_monologue": "Four cities at seventy-nine-point-six percent, Merrimack safe past six, and Commonwealth Metro stays free to compete honestly. Real work.",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath nearing its clean Wednesday completion.",
                    "whole_life_pressure": "Preparing Baystate's final $34M Wednesday morning stabilization documents.",
                    "sensory_perceptions": {"sight": "Printed copy of Judge Takahashi's 5:25 PM written opinion on oak", "hearing": "Novak thanking her from Lowell", "touch_and_kinesthetics": "Reading glasses hanging easy on their black cord", "smell": "Coffee and paper", "taste": "Strong coffee"},
                    "triggered_memories": ["Beat 196 tossing Claire's utility binder out of Causeway Street three weeks ago"],
                    "emotions": {"surface_emotion": "seasoned calm satisfaction", "hidden_underlying_emotion": "fierce pride that Chapter 176J held under federal fire"},
                    "needs": ["Close Baystate's $34M bridge and receive Northstar's final compliance filing Wednesday at 11:30 AM"],
                    "intentions": "Head home to rest before Wednesday's Causeway Street hearing.",
                    "internal_monologue": "Three weeks ago I thought Claire Hargrove was poaching my statute. Today we saved two hospital networks together.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed strategic realism briefing Northstar Holdings' executive board by secure video.",
                    "whole_life_pressure": "Convincing four corporate directors tonight not to waste millions on a losing First Circuit appeal.",
                    "sensory_perceptions": {"sight": "Judge Takahashi's 5:25 PM written Rutledge opinion beside his own signed NEUP dissent", "hearing": "Holdings' board chair listening intently over the line", "touch_and_kinesthetics": "Fountain pen tapping slowly beside Massachusetts's Section 6(b) compliance checklist", "smell": "Back Bay leather and coffee", "taste": "Black espresso"},
                    "triggered_memories": ["Beat 245 Konrad offering printed appendix space rather than humiliating him"],
                    "emotions": {"surface_emotion": "unsentimental executive clarity", "hidden_underlying_emotion": "determination to keep Northstar alive and lawful in Massachusetts rather than burning it down for ego"},
                    "needs": ["Secure board approval tonight to withdraw the $65 subsidized surcharge rider, file open Section 6(b) denominators, and stipulate dismissal with prejudice"],
                    "intentions": "Deliver his honest board recommendation tonight and walk over to Konrad's Cambridge doorstep alone at 8:10 AM tomorrow.",
                    "internal_monologue": "We lost Equation Four honestly and kept Commonwealth Metro lawfully. Drop the subsidized surcharge, publish the aggregate tables, kill the First Circuit appeal, and live to compete clean.",
                    "offscreen_activity": "Briefs Northstar Holdings' board Monday evening recommending withdrawal of the subsidized surcharge rider and dismissal with prejudice of the federal ERISA action.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "100% absolute zero-contact First Circuit firewall intact under Judge Morales.",
                    "whole_life_pressure": "Reading a novel in Burlington wholly offline from Boston.",
                    "sensory_perceptions": {"sight": "Lamplight over paperback pages", "hearing": "Quiet evening street outside", "touch_and_kinesthetics": "Warm knit sweater", "smell": "Tea", "taste": "Herbal tea"},
                    "triggered_memories": ["Beat 217 absolute zero contact"],
                    "emotions": {"surface_emotion": "quiet rested calm", "hidden_underlying_emotion": "steadfast ethics pride"},
                    "needs": ["Keep First Circuit firewall spotless until federal dismissal enters"],
                    "intentions": "Stay completely disconnected from Boston.",
                    "internal_monologue": "Wait for dismissal with prejudice and Judge Morales's green light. Not one minute earlier.",
                    "offscreen_activity": "Spends Monday evening quietly in Burlington maintaining 100% absolute zero-contact First Circuit isolation.",
                },
            ],
        },
        "screenplay_beat": {"script": s248},
        "player_handoff": {
            "active_dilemma": "Merrimack Valley's $28M corridor cleared onto Massachusetts's Neutral-Access Stabilization Pool at 5:52 PM safely past Holdings' 6:00 PM axe (expiring Novak's oath), leaving forty-one hours until Baystate's Wednesday close and Northstar's final board decision.",
            "prompt": "Return across the river to your quiet Cambridge guesthouse room at 10:25 PM to celebrate Miriam's bound Stowe dissertation submission and NEUP's historic Open-Review Print Lock completely off the clock.",
        },
    }))

    return beats


def build_beats_249_to_252() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 249-252 (Mon Mar 29 10:25 PM -> Wed Mar 31 4:15 PM)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 249: Mon Mar 29, 2027 - 10:25 PM | Cambridge Guesthouse Room | "After Five O'Clock"
    # =========================================================================
    p249 = (
        "Advancing four hours and fifteen minutes into quiet, rain-hushed Monday night at 10:25 PM inside our "
        "top-floor Cambridge guesthouse room after sharing warm bread and dry cider down on Mass Ave, I latch the "
        "painted oak door and lay NEUP's freshly stamped five-o'clock Print Lock galley proof (carrying both my "
        "signed errata and Julian Ferrara's published dissent, with one hundred percent of pre-October-2028 "
        "royalties irrevocably escrowed) squarely beside Miriam's stamped Stowe dissertation receipt, Beat Sixteen's "
        "creased white index card, and my intact October 2028 Bern censure slip under the warm bedside lamp. "
        "Telling wholly trigger-free Miriam softly that watching her stamp Stowe cleanly Friday morning and "
        "watching Patricia Brennan concur over both sides of the page tonight felt like the truest daylight we "
        "have ever earned, I click off the desk lamp and draw her smoothly into my arms as she crosses the rug."
    )
    s249 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT",
        "",
        "Mist rests on dormer glass. Lamplight warms NEUP's galley proof, Miriam's Stowe receipt, Beat Sixteen's card, and Konrad's Bern slip as Miriam steps into his arms. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse_room",
                "emotional": "settled_quiet_relief -> deeply_present_unarmored_warmth",
            },
            cause="Konrad sets Boston and Cambridge aside completely to meet wholly trigger-free Miriam in quiet evening closeness",
        ),
        "",
        "MIRIAM",
        "Look at those four things resting flat under one amber lamp tonight, Konrad: my blue-stamped Stowe dissertation receipt, your five-o'clock NEUP galley proof with Julian Ferrara's own signed dissent printed right beside Chapter Four, eighteen and a half honest months still untouched on Bern, and Beat Sixteen's white index card. Not one string ever tied to my wrist, not one dime of royalty taken early, and nine hundred nurses in Lowell sleeping safe tonight.",
        "Now stop auditing the Commonwealth for ten hours and look straight at me instead. Come close beside the quilt and let me undo this dark wool collar myself so my palms can rest warm right against your chest.",
        "",
        "She slips warm fingers inside his collar and lifts her mouth to his. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "bright_restful_joy -> deeply_present_chosen_tenderness",
                "physiological": "warm_even_breath_and_unhurried_pulse_flush_against_konrad",
            },
            cause="Wholly trigger-free Miriam celebrates Stowe and Print Lock in equal consensual adult warmth beside Konrad",
        ),
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, Konrad, letting your mouth stay warm across mine before you trace smoothly along the curve of my jaw and down the quiet hollow of my throat. Feel how steady and alive my breath turns beneath your fingertips when not one court docket or editorial clock sits inside these walls? Slide both warm hands smoothly beneath the soft cotton along my waist and ribs and draw me flush against you.",
        "Yes... right there along the warm line below my collarbone, slow and unhurried while my fingers weave softly into the hair at your nape. Ease the soft knit cleanly off my shoulder and pull me down beside you onto the heavy wool quilt.",
        "",
        "Folded wool rests over the chair as amber light warms skin beside misted glass.",
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady down my spine and hip while your mouth returns soft and deep to mine without hurrying a single breath of the night. Five and a half months since two secret coffees on a rainy Vermont ridge, and every single hour we choose this room belongs wholly to two free adults who earned the daylight. Tomorrow morning we pour fresh dark Sumatran and see how Northstar answers Judge Takahashi. Tonight hold me close against you, kiss me slowly, and let Cambridge sleep until dawn.",
    ])
    beats.append((p249, {
        "turn_metadata": {
            "beat_id": 249,
            "scene_title": "After Five O'Clock",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2027-03-29T22:25:00Z",
            "in_world_day_label": "Monday, Mar 29, 2027 - 10:25 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h 15m from Beat 248 (Mon Mar 29 6:10 PM) to Mon Mar 29 10:25 PM.",
            "why_cut_here": "Earned human breath and consensual adult intimacy beat (50% non-graphic soft-erotic adult prose paired with Beat 250's crisp HBO fade-to-black) celebrating Miriam's freshly submitted Stowe dissertation and NEUP's historic 5:00 PM Print Lock while keeping Miriam 100% trigger-free and all permanent costs honored.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want one unguarded, score-free night celebrating real craft and survival before Tuesday and Wednesday's final closings",
                    "what_if_they_fail": "Living purely inside courtrooms and peer-review fights would turn their own partnership back into cold institutional armor",
                    "why_now": "10:25 PM Monday March 29 - after the most grueling single afternoon of Season 4",
                },
                "value_charge_flip": "post_finale_exhaustion: taut_institutional_vigilance -> unarmored_chosen_human_belonging",
                "active_opposition_and_clock": "Northstar board's overnight First Circuit appeal decision + Baystate's Wed Mar 31 $34M cliff (37h).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Remembering that unrigged human connection is not a pause between battles; it is the whole reason unrigged craft matters.",
            "pressure_and_dilemma": "Setting aside Tuesday's uncertainties completely to stay wholly present with an equal adult partner.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Resting cleanly ahead of Baystate's Wednesday March 31 $34M stabilization close."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Resting overnight ahead of Northstar's formal DOI compliance filing."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Resting overnight awaiting unredacted aggregate zero-PII denominator publication."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Stowe is stamped and submitted", "NEUP locked unredacted print with Ferrara's signed dissent", "Merrimack Valley survived 6:00 PM safely", "She remains 100% trigger-free"],
                    "falsely_believes": ["Tuesday morning will be a quiet recovery morning before Wednesday's Causeway Street hearing"],
                    "hides": ["Nothing; completely transparent and equal beside Konrad"],
                    "must_not_know": ["That Julian Ferrara is about to knock on their Cambridge door alone at 8:10 AM tomorrow"],
                    "nested_tom": ["Miriam knows Konrad truly left behind every shred of Zurich's manipulative armor"],
                },
            },
            "cause_and_effect": "Beat 248 Merrimack Valley beating 6:00 PM -> Because Monday's twin gauntlets closed cleanly on honest ground -> Konrad and trigger-free Miriam share an unhurried, deeply earned night before Tuesday's surprise doorstep visit.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Uses inflated romantic hyperbole forgetting the real institutional scars still on the table.",
                    "original_chosen_reaction": "Anchors their intimacy directly beside all four tangible, honest artifacts on the bedside table (Stowe receipt, Print Lock galley with Ferrara's dissent, intact Bern slip, Beat 16 card) before choosing pure warmth.",
                    "new_light_reframe": "Keeps intimacy grounded in character specificity and thematic payoff rather than generic romance.",
                    "voice_fingerprint_check": "Grounded, vivid anthropologist warmth ('blue-stamped Stowe dissertation receipt', 'two free adults who earned the daylight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete inner quiet: zero parlor tricks, zero defensive distance, total presence with Miriam.",
                    "whole_life_pressure": "Phones dark until Tuesday morning.",
                    "sensory_perceptions": {"sight": "Warm amber lamplight over Miriam's shoulders and the four clean objects on oak", "hearing": "Soft March mist brushing brick eaves and Miriam's warm quiet voice", "touch_and_kinesthetics": "Warmth of Miriam's palms against his chest and waist beneath soft cotton", "smell": "Clean wool, cedar, and warm skin", "taste": "Trace of dry cider and warm lips"},
                    "triggered_memories": ["Beat 11 Miriam asking if he could stay in a room without holding the wheel"],
                    "emotions": {"surface_emotion": "deep unhurried tenderness", "hidden_underlying_emotion": "quiet awe at how completely real his life feels now"},
                    "needs": ["Stay fully present beside Miriam until dawn"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free adult belonging; light-shouldered relief after stamping Stowe cleanly.",
                    "whole_life_pressure": "Nothing urgent until Wednesday morning in Boston.",
                    "sensory_perceptions": {"sight": "Konrad's unguarded eyes in warm bedside glow", "hearing": "Soft even breathing matching hers", "touch_and_kinesthetics": "Warm hands curving steadily along her ribs, waist, and hip beneath the quilt", "smell": "Warm flannel and late-March night air", "taste": "Warm lingering kiss"},
                    "triggered_memories": ["Beat 61 retiring October fifteenth's wager beside the Route 12 hearth"],
                    "emotions": {"surface_emotion": "warm unhurried passion", "hidden_underlying_emotion": "serene gratitude for an equal partner who never tries to steer her"},
                    "needs": ["Hold Konrad close through the quiet Cambridge night"],
                    "intentions": "Let Boston and Cambridge wait outside until morning.",
                    "internal_monologue": "Stowe stamped, print lock sealed with both sides of the page, nine hundred nurses safe, and zero strings anywhere in this room. Just stay right here.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet pragmatic clarity after Northstar Holdings' board votes 5-2 to accept his Massachusetts compliance pivot.",
                    "whole_life_pressure": "Drafting tomorrow's voluntary withdrawal and dismissal-with-prejudice instructions for outside counsel.",
                    "sensory_perceptions": {"sight": "Clean board resolution signed electronically on his Back Bay laptop", "hearing": "Late harbor wind outside his study", "touch_and_kinesthetics": "Closing his laptop lid firmly", "smell": "Old leather and coffee", "taste": "Single malt"},
                    "triggered_memories": ["Beat 245 watching Konrad give him permanent printed appendix pages instead of a lecture"],
                    "emotions": {"surface_emotion": "sober resolved calm", "hidden_underlying_emotion": "dry curiosity to hand Konrad his NEUP dissent proofs face-to-face before Wednesday's formal filing"},
                    "needs": ["Deliver the compliance pivot cleanly tomorrow without theatrics"],
                    "intentions": "Walk to Konrad's Cambridge guesthouse alone at 8:10 AM with two plain paper coffees.",
                    "internal_monologue": "Five to two on the board. Drop the subsidized surcharge, publish the aggregate denominators, dismiss the federal appeal with prejudice, and keep Commonwealth Metro lawfully. Better to tell Lindner straight before the press wires run.",
                    "offscreen_activity": "Secures a 5-2 Northstar board vote Monday night authorizing withdrawal of the subsidized Massachusetts surcharge rider, open Section 6(b) disclosure, and dismissal with prejudice of the federal ERISA case.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "100% absolute zero-contact First Circuit firewall intact under Judge Morales.",
                    "whole_life_pressure": "Turning off his bedside lamp in Burlington.",
                    "sensory_perceptions": {"sight": "Dark quiet apartment ceiling", "hearing": "Distant wind off Lake Champlain", "touch_and_kinesthetics": "Heavy wool blanket", "smell": "Clean linen", "taste": "Plain water"},
                    "triggered_memories": ["Beat 217 absolute zero contact"],
                    "emotions": {"surface_emotion": "peaceful rest", "hidden_underlying_emotion": "quiet pride in keeping federal ethics spotless"},
                    "needs": ["Sleep cleanly before Tuesday chambers"],
                    "intentions": "Wait until federal dismissal is formally stamped before ever checking in.",
                    "internal_monologue": "Sleep clean. The docket will speak when it is done.",
                    "offscreen_activity": "Sleeps in Burlington maintaining 100% absolute zero-contact First Circuit isolation.",
                },
            ],
        },
        "screenplay_beat": {"script": s249},
        "player_handoff": {
            "active_dilemma": "After an unhurried, deeply earned night celebrating Stowe and Print Lock, Tuesday morning brings an unexpected solo knock at the Cambridge guesthouse door.",
            "prompt": "Execute a crisp overnight fade-to-black to 8:10 AM Tuesday, March 30, pour fresh Briggs dark Sumatran coffee beside Nora and Miriam, and answer the morning buzzer when Julian Ferrara arrives alone without lawyers.",
        },
    }))

    # =========================================================================
    # BEAT 250: Tue Mar 30, 2027 - 8:10 AM | Cambridge Guesthouse Parlor | "The Unredacted Counterpart"
    # =========================================================================
    p250 = (
        "Cutting cleanly across a nine-hour-and-forty-five-minute overnight fade-to-black into crisp, rain-washed "
        "Tuesday morning at 8:10 AM, March thirtieth inside our sunlit Cambridge guesthouse parlor, I pour fresh "
        "Briggs dark Sumatran coffee beside the face-up paper store receipt, Beat Sixteen's creased white index "
        "card, Miriam's stamped Stowe receipt, NEUP's Print Lock galley proof, and my intact October 2028 Bern "
        "censure slip as Miriam joins me in her warm cream cardigan and Dr. Nora Lindholm stops by with morning "
        "pastry. Stepping two paces back cleanly behind my unpaid author rail the instant our parlor buzzer rings "
        "and Julian Ferrara, FSA steps across the threshold completely alone without Steven Alcott carrying two "
        "plain paper coffees and his freshly printed six-page NEUP dissent, I watch sharp morning friction spark "
        "between Nora and Ferrara before he puts Northstar's board decision straight onto our oak table."
    )
    s250 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING",
        "",
        "Tuesday sun glints over wet brick. Miriam opens the door to Julian Ferrara carrying two coffees while Nora stiffens beside oak and Konrad steps two paces back.",
        "",
        "NORA",
        "Hold right on the welcome mat, Mr. Ferrara! Where is Steven Alcott, and what First Circuit ambush did you stuff in your pocket before eight-thirty? If you walked here expecting warm coffee after Monday, you picked the wrong doorstep!",
        "",
        "JULIAN FERRARA",
        "Relax, Dr. Lindholm; I did not walk twelve blocks looking for forgiveness or pastry! You beat my rho scalar cleanly yesterday, apologized cleanly on tape over pages nine through eleven, and still argue like a terrier with a spreadsheet! Put your guard down ninety seconds while I hand Mr. Lindner my clean dissent copy and tell you what Northstar's board voted five to two last night. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_julian_ferrara",
            magnitude=50,
            changes={
                "emotional": "austere_unarmed_scholarly_respect -> dry_unsentimental_pragmatic_candor",
                "social_relational": "announces_northstar_5_to_2_board_pivot_to_lawful_open_denominator_compliance_and_federal_dismissal_with_prejudice",
            },
            cause="Ferrara arrives alone without counsel to deliver Northstar's unsentimental board pivot straight to Konrad, Miriam, and Nora",
        ),
        "",
        "Ferrara sets his six-page dissent beside NEUP's galley proof.",
        "",
        "JULIAN FERRARA",
        "No cartoon surrender speech, Mr. Lindner. I told my board appealing Judge Takahashi's Rutledge order with a falsified Equation Four and an HHS referral would burn millions for nothing. Tomorrow at eleven-thirty inside Martha Delgado's room, Northstar formally WITHDRAWS its sixty-five-dollar non-response surcharge rider from all state-subsidized Health Connector plans and files unredacted zero-PII Section Six-B denominators!",
        "Cleaner still for your Vermont clerk friend, Ms. Hale: tomorrow afternoon outside counsel files a formal STIPULATION OF DISMISSAL WITH PREJUDICE closing our federal ERISA lawsuit permanently so ZERO appeal ever reaches the First Circuit! "
        + sc(
            layer="W",
            entity_type="group_or_faction",
            entity_id="grp_northstar_actuarial",
            magnitude=75,
            changes={
                "external_stance": "withdrawing_ma_subsidized_non_response_surcharge_filing_open_section_6b_denominators_and_dismissing_federal_erisa_suit_with_prejudice_while_retaining_lawful_commercial_contracts",
            },
            cause="Northstar's 5-2 board vote pivots cleanly from federal litigation to lawful Massachusetts compliance under stricter transparency",
        ),
        "",
        "NORA",
        "Dismissal with prejudice AND unredacted Section Six-B tables tomorrow?! What is the catch, Mr. Ferrara? An MIT actuary does not fold a state market for free!",
        "",
        "JULIAN FERRARA",
        "Strictly real business! Northstar is NOT closing or going to prison like Lindqvist. We keep our lawful nine-million-dollar commercial contract with Commonwealth Metro Health under open reporting, pivot our voluntary outreach onto my seventy-four-point-six-percent multi-comorbidity finding, AND fair warning: outside Massachusetts, four national healthcare coalitions are ALREADY drafting federal multi-state preemption bills to bury Section Six-B nationwide! Good morning; see you in print!",
        "",
        "Ferrara nods once and descends the sunlit stairs.",
        "",
        "MIRIAM",
        "Not a cartoon villain, not a fairy-tale surrender, and tomorrow's dismissal with prejudice finally clears Tobias Marsh's First Circuit wall! Call Claire, Martha, and Catherine right now, Nora; Wednesday at eleven-thirty finishes Season Four cleanly!",
    ])
    beats.append((p250, {
        "turn_metadata": {
            "beat_id": 250,
            "scene_title": "The Unredacted Counterpart",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2027-03-30T08:10:00Z",
            "in_world_day_label": "Tuesday, Mar 30, 2027 - 8:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 45 minutes",
            "calendar_check": "Advances monotonically +9h 45m via crisp HBO fade-to-black from Beat 249 (Mon Mar 29 10:25 PM) to Tue Mar 30 8:10 AM.",
            "why_cut_here": "Prestige-HBO rival scene! Pairs Beat 249's soft-erotic intimacy with a crisp FADE TO BLACK, delivers genuine sharp friction between Nora and Julian Ferrara on the doorstep, avoids cartoonish corporate collapse (Northstar survives lawfully on Commonwealth Metro's $9M commercial track and transparent voluntary outreach while dropping the subsidized $65 surcharge and stipulating federal dismissal with prejudice so Tobias's First Circuit firewall clears cleanly!), AND organically foreshadows Season 5's national multi-state preemption fight.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ferrara wants to close out his scholarly duel with dignity and put Northstar's real lawful pivot on the table; Nora tests whether he is hiding a fresh legal trap",
                    "what_if_they_fail": "If Northstar fought a scorched-earth First Circuit appeal, hospitals, DOI, and Tobias's clerkship firewall would stay locked in court for a year",
                    "why_now": "8:10 AM Tuesday March 30 - ten hours after Northstar's 5-2 board vote and twenty-seven hours before Wednesday's Causeway Street hearing",
                },
                "value_charge_flip": "adversarial_aftermath: braced_for_first_circuit_war -> lawful_compliance_pivot_and_clean_rival_respect",
                "active_opposition_and_clock": "Wed Mar 31 11:30 AM Baystate $34M close + Northstar DOI filing + 4:15 PM federal dismissal with prejudice + looming national multi-state preemption horizon.",
                "someone_behaves_badly": "Nora bristles fiercely at Ferrara on the welcome mat accusing him of a morning ambush; Ferrara snaps right back calling her a terrier with a spreadsheet before laying down honest terms.",
            },
            "core_problem": "Learning how to share a real marketplace with a formidable rival who accepts defeat on one statute without vanishing off the map.",
            "pressure_and_dilemma": "Accepting an honest partial victory where Northstar keeps competing lawfully under stricter daylight rules rather than expecting universal surrender.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Locked to close cleanly Wednesday March 31 at 11:30 AM as Baystate's $34M corridor clears safely."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Northstar's upcoming Wednesday 11:30 AM surcharge withdrawal and Section 6(b) reconciliation satisfies Delgado's oath cleanly."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Northstar's Wednesday unredacted aggregate denominator publication prepares to close Claire's rule cleanly."},
            ],
            "who_knows_what": {
                "npc_julian_ferrara": {
                    "knows": ["Northstar's board voted 5-2 to drop the subsidized $65 surcharge, file open Section 6(b) denominators, and dismiss the federal ERISA case with prejudice", "Northstar lawfully retains Commonwealth Metro's $9M commercial contract", "National commercial coalitions outside Massachusetts are drafting federal multi-state preemption bills"],
                    "falsely_believes": ["Konrad and Nora will take months to notice what national actuarial coalitions are preparing outside New England"],
                    "hides": ["Genuine dry respect for Konrad refusing to gloat and giving his multi-comorbidity math real print space"],
                    "must_not_know": ["What Bern's 2028 Censure-Review Commission is mailing Konrad from Switzerland this week"],
                    "nested_tom": ["Ferrara knows telling Miriam directly that zero First Circuit appeal will ever file is the cleanest parting nod he can give an honorable opponent"],
                },
                "npc_miriam": {
                    "knows": ["Northstar is withdrawing its subsidized surcharge and dismissing the federal ERISA action with prejudice tomorrow", "Once dismissal enters, Tobias Marsh can verify ethics clearance with Judge Morales"],
                    "falsely_believes": ["Next week will finally bring quiet Vermont recovery ahead of her Stowe defense"],
                    "hides": ["Warm quiet admiration watching two razor-sharp minds part without cheap melodrama"],
                    "must_not_know": ["That Alder Ridge's Anthropology Committee is locking her May 14 defense date right alongside two competing independent fellowships"],
                    "nested_tom": ["Miriam recognizes Ferrara's warning about national preemption coalitions as an honest heads-up from a rival who plays in daylight now"],
                },
            },
            "cause_and_effect": "Beat 249 overnight recovery -> Because Northstar's board voted 5-2 to pivot cleanly rather than burn capital on a doomed First Circuit appeal -> Julian Ferrara delivers his printed dissent and announces Wednesday's formal withdrawal and dismissal with prejudice straight on Konrad's doorstep.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Arrives apologetic and repentant, promising to quit corporate actuarial work forever.",
                    "original_chosen_reaction": "Snaps dryly back at Nora ('terrier with a spreadsheet'), owns his loss with zero self-pity, preserves Northstar's lawful $9M Commonwealth Metro business under sunlight, and casually warns them that four national coalitions outside Massachusetts are already drafting preemption bills.",
                    "new_light_reframe": "Crafts an unforgettable, morally realistic antagonist exit matching Thomas Vermeer's Beat 187 standard while planting organic Season 5 soil.",
                    "voice_fingerprint_check": "Dry MIT poise ('No cartoon surrender speech', 'see you in print').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, amused respect watching Julian Ferrara stand on his Cambridge threshold completely unbowed and honest.",
                    "whole_life_pressure": "Staying cleanly behind his unpaid Oct 2028 Bern rail while preparing for Wednesday's final Boston closing.",
                    "sensory_perceptions": {"sight": "Morning sun gleaming across Ferrara's crisp six-page dissent resting beside NEUP's galley proof", "hearing": "Nora's sharp bristle followed by Ferrara's dry baritone laugh", "touch_and_kinesthetics": "Warm Briggs dark Sumatran mug steady between his palms", "smell": "Fresh coarse-grind dark Sumatran and warm pastry", "taste": "Rich clean dark roast"},
                    "triggered_memories": ["Beat 187 watching Thomas Vermeer restructure cleanly onto open interfaces in Brussels dawn"],
                    "emotions": {"surface_emotion": "composed wry respect", "hidden_underlying_emotion": "deep satisfaction that their win forced lawful daylight instead of ruin"},
                    "needs": ["Relay Ferrara's Wednesday filing notice to Boston cleanly via Nora and attend Causeway Street behind the rail tomorrow"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free morning lucidity; delighted that dismissal with prejudice finally frees Tobias Marsh cleanly.",
                    "whole_life_pressure": "Looking forward to driving back north to Vermont once Wednesday closes.",
                    "sensory_perceptions": {"sight": "Ferrara's crisp nod before descending the wooden stairs", "hearing": "Nora already reaching for her phone to call Claire and Catherine", "touch_and_kinesthetics": "Soft cream wool cardigan warm around her shoulders", "smell": "Dark Sumatran coffee and morning air", "taste": "Hot black coffee"},
                    "triggered_memories": ["Beat 217 locking Tobias's absolute zero-contact First Circuit wall two weeks ago"],
                    "emotions": {"surface_emotion": "bright clear relief", "hidden_underlying_emotion": "sharp curiosity about Ferrara's parting warning regarding national coalitions outside Massachusetts"},
                    "needs": ["Stand beside Konrad behind the rail at Causeway Street tomorrow to watch Baystate and Delgado close the docket"],
                    "intentions": "Drink hot coffee with Konrad and Nora while calling Boston.",
                    "internal_monologue": "Dismissal with prejudice tomorrow afternoon means Tobias can finally walk into Montpelier again without a single shadow near Judge Morales's court.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Post-trigger scholarly clarity; secretly amused by being called a terrier with a spreadsheet.",
                    "whole_life_pressure": "Dialing Claire Hargrove and Assistant AG Catherine Walsh immediately so Boston verifies tomorrow's stipulation.",
                    "sensory_perceptions": {"sight": "Ferrara's signed dissent resting clean beside Beat 16's card", "hearing": "Front latch clicking softly downstairs behind Ferrara", "touch_and_kinesthetics": "Phone warming against her ear", "smell": "Pastry and dark roast", "taste": "Strong coffee"},
                    "triggered_memories": ["Beat 244 apologizing cleanly over pages nine through eleven"],
                    "emotions": {"surface_emotion": "brisk dry amusement", "hidden_underlying_emotion": "genuine respect for an opponent who knows how to read an untruncated scoreboard"},
                    "needs": ["Alert Claire, Martha, and Catherine so tomorrow's 11:30 AM Causeway Street docket runs spotless"],
                    "intentions": "Brief State Street right now on Ferrara's Wednesday morning withdrawal and afternoon dismissal.",
                    "internal_monologue": "A terrier with a spreadsheet! Honestly, coming from Julian Ferrara, I might frame that on my Six-University office door.",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Clean strategic closure: losing Massachusetts's punitive tier saved Northstar from burning down in federal appellate court.",
                    "whole_life_pressure": "Meeting Northstar's regulatory counsel downtown at 9:30 AM to finalize Wednesday's Section 6(b) tables.",
                    "sensory_perceptions": {"sight": "Crisp March sunlight across Mass Ave brick sidewalks", "hearing": "Cambridge morning bells", "touch_and_kinesthetics": "Hands tucked warm in charcoal wool", "smell": "Fresh morning air and coffee", "taste": "Black espresso"},
                    "triggered_memories": ["Beat 247 signing his six-page dissent under Kowalczyk's gavel"],
                    "emotions": {"surface_emotion": "cool unhurried poise", "hidden_underlying_emotion": "quiet relief stepping back onto clean mathematical ground"},
                    "needs": ["Finalize Wednesday's Section 6(b) aggregate disclosure and federal dismissal cleanly"],
                    "intentions": "Take the Red Line back to Back Bay to sign tomorrow's filings.",
                    "internal_monologue": "Honest room, honest loss on page twenty-two, honest print on seventy-four-point-six. Tomorrow we clean the slate in Boston and see what the rest of the country tries next.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_victor_castellano",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hospital_stop_loss_daylight_oath entering its final 27 hours toward March 31 completion.",
                    "whole_life_pressure": "Reviewing Baystate's final Springfield/Worcester stabilization signatures with his CFO.",
                    "sensory_perceptions": {"sight": "Morning sun over Springfield hospital towers", "hearing": "Nurses changing shift down the bright corridor", "touch_and_kinesthetics": "Pen ready beside Baystate's Wednesday filing", "smell": "Hospital coffee", "taste": "Dark roast"},
                    "triggered_memories": ["Beat 213 fearing twelve hundred nurses would miss June payroll"],
                    "emotions": {"surface_emotion": "steady resolute calm", "hidden_underlying_emotion": "deep quiet gratitude for his hospital staff"},
                    "needs": ["Complete Baystate's $34M Neutral-Access Stabilization close tomorrow at 11:30 AM"],
                    "intentions": "Drive east to Boston Wednesday morning with his CFO.",
                    "internal_monologue": "Twenty-seven hours until March thirty-first closes and twelve hundred nurses stand completely safe.",
                    "offscreen_activity": "Finalizes Baystate Regional's Wednesday morning $34M stabilization signatures in Springfield.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "100% absolute zero-contact First Circuit firewall intact under Judge Morales.",
                    "whole_life_pressure": "Entering Burlington appellate chambers for Tuesday morning oral arguments.",
                    "sensory_perceptions": {"sight": "Crisp morning glare on Burlington courthouse stone", "hearing": "Clerk greeting him at security", "touch_and_kinesthetics": "Briefcase handle solid in hand", "smell": "Fresh spring chill", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 217 absolute zero contact"],
                    "emotions": {"surface_emotion": "focused judicial poise", "hidden_underlying_emotion": "quiet steadiness"},
                    "needs": ["Maintain 100% zero-contact until federal dismissal enters tomorrow afternoon"],
                    "intentions": "Serve Tuesday's Burlington docket spotless.",
                    "internal_monologue": "Hold the line until every federal paper is stamped closed.",
                    "offscreen_activity": "Clerks Tuesday morning's Vermont appellate docket wholly isolated from Boston.",
                },
            ],
        },
        "screenplay_beat": {"script": s250},
        "player_handoff": {
            "active_dilemma": "Julian Ferrara arrived solo to confirm Northstar's 5-2 board vote: tomorrow at 11:30 AM they withdraw the subsidized $65 surcharge and file open Section 6(b) denominators while keeping Commonwealth Metro's lawful $9M commercial track, and tomorrow afternoon they dismiss the federal ERISA case with prejudice!",
            "prompt": "Advance twenty-seven hours and twenty minutes to Wednesday, March 31 at 11:30 AM inside Chief Examiner Martha Delgado's Causeway Street hearing room as Baystate's $34M cliff and Northstar's Chapter 176J compliance settle in daylight.",
        },
    }))

    # =========================================================================
    # BEAT 251: Wed Mar 31, 2027 - 11:30 AM | Boston DOI Hearing Room | "March Thirty-First"
    # =========================================================================
    p251 = (
        "Advancing twenty-seven hours and twenty minutes to bright, windy Wednesday morning at 11:30 AM, March "
        "thirty-first inside Chief Examiner Martha Delgado's sunlit Massachusetts Division of Insurance hearing "
        "room on Causeway Street, I keep my wool coat folded across my knees and sit completely silent behind the "
        "wooden public observer rail beside wholly trigger-free Miriam, Dr. Nora Lindholm, and my intact October "
        "2028 Bern censure slip (eighteen and a half honest months untouched, zero consulting or fee spoken). "
        "Watching Baystate CEO Victor Castellano close his thirty-four-million-dollar safety-net stabilization "
        "transfer beside Merrimack Valley CEO Gregory Novak as Northstar's regulatory counsel places both the "
        "subsidized surcharge withdrawal and unredacted zero-PII Section Six-B tables onto Delgado's permanent "
        "statutory docket, I sit dead still as two more Season Four triggers close cleanly in plain daylight."
    )
    s251 = "\n".join([
        "INT. MASSACHUSETTS DIVISION OF INSURANCE HEARING ROOM - LATE MORNING",
        "",
        "March thirty-first sun crosses oak. Konrad sits silent behind the rail with Miriam and Nora as Castellano signs beside Novak, Claire, Rachel, Walsh, and Northstar counsel before Delgado.",
        "",
        "VICTOR CASTELLANO",
        "Eleven-thirty-two AM on March thirty-first, Chief Examiner Delgado, and every dollar of Baystate Regional's THIRTY-FOUR-MILLION-DOLLAR safety-net stop-loss corridor now stands legally shielded inside Massachusetts's Neutral-Access Chapter One-Seventy-Six-J Stabilization Pool! Twelve hundred Springfield and Worcester nurses keep June payroll intact, Northstar's three-hospital eleven-point-eight-percent rate-hike cartel is broken for good, and my hospital solvency oath closes completely fulfilled! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_hospital_stop_loss_daylight_oath",
            trigger_id="trg_hospital_stop_loss_daylight_oath",
            targets=["npc_victor_castellano"],
            magnitude=75,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "completed_baystate_34m_corridor_shielded_on_march_31_and_cartel_broken",
            },
            cause="Baystate's $34M safety-net corridor clears March 31 safely under Massachusetts's Neutral-Access Stabilization Pool, retiring Castellano's oath",
        ),
        "",
        "Northstar's counsel sets two blue statutory folders onto Delgado's blotter.",
        "",
        "MARTHA DELGADO",
        "Verified on my permanent Chapter One-Seventy-Six-J Section Six-B docket at eleven-thirty-five AM, zero individual patient HIPAA records touched anywhere! Filing One: Northstar Actuarial Group formally WITHDRAWS its punitive sixty-five-dollar non-response copay surcharge rider across every state-subsidized Massachusetts Health Connector plan effective immediately ahead of May first rate certification!",
        "Filing Two: Northstar enters complete, UNREDACTED zero-PII aggregate tier-migration versus ER-savings reconciliation denominators reconciling every dollar cleanly on open public record! And let the Commonwealth's fairness stay just as clear as our enforcement: Northstar Actuarial Group is NOT barred from Massachusetts! They retain full lawful authority to operate transparent voluntary clinical-adherence programs AND service their existing nine-million-dollar commercial stop-loss contract with Commonwealth Metro Health under identical Chapter One-Seventy-Six-J sunlight reporting!",
        "",
        "Delgado stamps May first certification in black ink. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_actuarial_solvency_denominator_oath",
            trigger_id="trg_actuarial_solvency_denominator_oath",
            targets=["npc_martha_delgado"],
            magnitude=75,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "completed_section_6b_reconciliation_and_subsidized_surcharge_withdrawal_before_may_1",
            },
            cause="Northstar withdraws its subsidized adherence-tier surcharge rider and files unredacted aggregate denominators, retiring Delgado's Section 6(b) oath",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_ma_176j_final_reconciliation",
            magnitude=100,
            changes={
                "ownership_possession": "ma_division_of_insurance_public_docket_certified_mar_31",
                "spatial_location": "causeway_street_doi_hearing_room_register",
                "functional_or_digital_state": "certified_may_1_rate_review_with_northstar_subsidized_surcharge_withdrawn_open_zero_pii_denominators_filed_and_baystate_plus_merrimack_shielded",
            },
            cause="Delgado certifies Massachusetts May 1 Health Connector rates under open aggregate transparency",
        ),
        "",
        "MARTHA DELGADO",
        "My Section Six-B aggregate solvency verification stands completely fulfilled and retired! May first Health Connector rates certify cleanly on daylight arithmetic, protecting three hundred eighty thousand consenting working adults aged twenty-five to sixty-four! Hearing adjourned!",
        "",
        "RACHEL SOLIS",
        "Zero patient names exposed, every aggregate row reconciled to four decimals, and Worcester and Lowell's eighty-one-point-two-percent voluntary standard now anchors Massachusetts's subsidized chronic-care benchmark! Come on over to State Street at four-fifteen, Catherine; let us get Moakley's stamped dismissal with prejudice onto the table and close the last Season Four file cleanly!",
        "",
        "GREGORY NOVAK",
        "Walk out onto Causeway Street with your head high, Victor. Twenty-one hundred nurses across Springfield, Worcester, Lawrence, and Lowell owe today's quiet paycheck to honest math.",
    ])
    beats.append((p251, {
        "turn_metadata": {
            "beat_id": 251,
            "scene_title": "March Thirty-First",
            "location_id": "loc_boston_doi_hearing_room",
            "in_world_timestamp": "2027-03-31T11:30:00Z",
            "in_world_day_label": "Wednesday, Mar 31, 2027 - 11:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 3 hours 20 minutes",
            "calendar_check": "Advances monotonically +1d 3h 20m from Beat 250 (Tue Mar 30 8:10 AM) to Wed Mar 31 11:30 AM.",
            "why_cut_here": "Settles Baystate's March 31 $34M stop-loss cliff AND Northstar's Chapter 176J statutory compliance cleanly on Causeway Street, retiring BOTH `trg_hospital_stop_loss_daylight_oath` (Victor Castellano) and `trg_actuarial_solvency_denominator_oath` (Martha Delgado) to `expired` while preserving real institutional nuance (Northstar continues operating lawfully on voluntary outreach and Commonwealth Metro's $9M commercial track under strict open-denominator rules).",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Castellano wants Baystate's $34M corridor safely shielded past March 31; Delgado wants unredacted zero-PII Section 6(b) denominators and withdrawal of the subsidized $65 surcharge before May 1 certification",
                    "what_if_they_fail": "Unreconciled denominators would freeze May 1 Health Connector rates for 380,000 working adults",
                    "why_now": "11:30 AM Wednesday March 31 - Baystate's exact 14-day stop-loss review deadline",
                },
                "value_charge_flip": "march_31_hospital_cliff: 34m_exposure_and_frozen_rates -> lawful_stabilization_and_open_may_1_certification",
                "active_opposition_and_clock": "4:15 PM Moakley federal Stipulation of Dismissal with Prejudice + Claire's final public zero-PII Health Connector ledger.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Translating courtroom and chalkboard victories into durable, vendor-neutral Massachusetts administrative law that punishes hidden surcharges without outlawing lawful competition.",
            "pressure_and_dilemma": "Closing the DOI docket with total statutory discipline - honoring HIPAA zero-PII privacy, Commonwealth Metro's commercial autonomy, and Konrad's intact Oct 2028 Bern rail.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "expired_explicitly", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Expired cleanly on March 31 as Baystate's $34M safety-net corridor locks safely under Massachusetts's Neutral-Access Stabilization Pool."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "expired_explicitly", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Expired cleanly as Northstar withdraws its subsidized $65 adherence surcharge rider and files unredacted zero-PII aggregate denominators under Section 6(b)."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Only one Season 4 trigger remains active, poised to expire cleanly at 4:15 PM once Claire publishes the final zero-PII Health Connector baseline ledger beside federal dismissal."},
            ],
            "who_knows_what": {
                "npc_martha_delgado": {
                    "knows": ["Baystate's $34M and Merrimack Valley's $28M corridors are both lawfully shielded", "Northstar withdrew the subsidized $65 surcharge and filed unredacted zero-PII Section 6(b) tables", "Northstar lawfully continues voluntary adherence tools and Commonwealth Metro's $9M commercial track under open reporting"],
                    "falsely_believes": ["Her hardest Massachusetts rate battle of 2027 is now finished"],
                    "hides": ["Deep, quiet career pride knowing twenty-four years of statutory rigor just held firm"],
                    "must_not_know": ["That four national commercial coalitions outside Massachusetts are about to push federal preemption to overturn Section 6(b) nationwide"],
                    "nested_tom": ["Delgado knows Claire Hargrove earned every ounce of respect after surrendering utility turf cleanly three weeks ago"],
                },
                "npc_victor_castellano": {
                    "knows": ["Baystate's 1,200 Springfield and Worcester nurses are 100% safe past March 31", "Gregory Novak's 900 Merrimack nurses are safe", "Northstar's 11.8% hospital rate-hike cartel is broken permanently"],
                    "falsely_believes": ["Baystate can now return quietly to routine clinical operations without national interference"],
                    "hides": ["Profound relief calling his Springfield CFO with the stamped March 31 seal"],
                    "must_not_know": ["What national hospital-chain preemption fight awaits in Season 5"],
                    "nested_tom": ["Castellano feels lasting gratitude toward Konrad's single unpaid Worcester sentence behind the rail"],
                },
            },
            "cause_and_effect": "Beat 250 Northstar's 5-2 board pivot -> Because Baystate closes its $34M stabilization transfer on March 31 and Northstar enters its surcharge withdrawal plus unredacted Section 6(b) tables -> Both Castellano's and Delgado's Season 4 triggers expire cleanly, leaving only Claire's 4:15 PM closing ledger and federal dismissal.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha_delgado",
                    "obvious_cliche_reaction": "Bans Northstar Actuarial Group from ever doing business in Massachusetts again.",
                    "original_chosen_reaction": "Explicitly affirms on permanent record that Northstar stays fully lawful in Massachusetts on voluntary programs and Commonwealth Metro's $9M contract under identical sunlight rules.",
                    "new_light_reframe": "Proves that neutral daylight regulation outperforms punitive vendettas and makes the Massachusetts standard nationally exportable.",
                    "voice_fingerprint_check": "Flinty, fair Massachusetts Chief Rate Examiner cadence ('let the Commonwealth's fairness stay just as clear as our enforcement').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, austere satisfaction sitting completely silent behind the wooden rail watching institutional fairness outlast coercion.",
                    "whole_life_pressure": "One final afternoon stop at State Street at 4:15 PM before driving home to Vermont snowmelt.",
                    "sensory_perceptions": {"sight": "Black DOI certification ink drying on Martha Delgado's blotter while Victor and Greg shake hands", "hearing": "Delgado's crisp gavel closing Causeway Street cleanly", "touch_and_kinesthetics": "Intact Oct 2028 Bern slip resting flat in his coat", "smell": "Polished oak and bright spring wind", "taste": "Clean air"},
                    "triggered_memories": ["Beat 214 speaking one unpaid sentence about pricing patients' emergencies as inventory"],
                    "emotions": {"surface_emotion": "still grounded completeness", "hidden_underlying_emotion": "deep respect for Delgado preserving lawful commercial competition alongside strict sunlight"},
                    "needs": ["Witness State Street's 4:15 PM dismissal confirmation cleanly outside the frosted glass"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free poise; watching six of seven Season 4 triggers retired cleanly.",
                    "whole_life_pressure": "Ready to finish Boston at 4:15 PM and head north toward Vermont and her Stowe defense.",
                    "sensory_perceptions": {"sight": "Castellano and Novak smiling in genuine relief across row one", "hearing": "Rachel noting zero HIPAA names touched across all four decimals", "touch_and_kinesthetics": "Stamped Stowe receipt snug inside her satchel", "smell": "Oak and coffee", "taste": "Plain water"},
                    "triggered_memories": ["Beat 213 urging Castellano to look Ferrara in the eye inside an open Worcester room"],
                    "emotions": {"surface_emotion": "warm bright pride", "hidden_underlying_emotion": "eager anticipation of welcoming Tobias back to a Vermont table once federal dismissal enters"},
                    "needs": ["Walk over to State Street at 4:15 PM to watch Claire close the final Season 4 trigger"],
                    "intentions": "Share a quiet lunch with Konrad and Nora before 4:15 PM on State Street.",
                    "internal_monologue": "Six down, one left at four-fifteen, and not one patient name or shortcut anywhere on the board.",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath retired completely fulfilled.",
                    "whole_life_pressure": "Returning upstairs to sign routine May 1 carrier packets after lunch.",
                    "sensory_perceptions": {"sight": "Blue statutory binders stacked neat on her blotter", "hearing": "Claire thanking her quietly from row one", "touch_and_kinesthetics": "Spectacles resting light on her collar", "smell": "Ink and wood", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 202 swearing twenty-four years of statutory solvency pride"],
                    "emotions": {"surface_emotion": "flinty warm satisfaction", "hidden_underlying_emotion": "genuine fondness for the unlikely coalition that respected her statute"},
                    "needs": ["File certified copies cleanly with Governor's budget counsel"],
                    "intentions": "Drop by State Street briefly at 4:15 PM once Catherine gets the federal dismissal stamp.",
                    "internal_monologue": "Fair rules, clean math, twenty-one hundred nurses safe, and May first certified on time. Good day's work.",
                },
                {
                    "character_id": "npc_victor_castellano",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hospital_stop_loss_daylight_oath retired permanently fulfilled.",
                    "whole_life_pressure": "Driving back west down the Pike to Springfield before evening shift change.",
                    "sensory_perceptions": {"sight": "Greg Novak's steady handshake beside him", "hearing": "Delgado declaring Baystate's corridor shielded in ink", "touch_and_kinesthetics": "Heavy wool blazer finally feeling ten pounds lighter", "smell": "Oak and spring air", "taste": "Strong coffee"},
                    "triggered_memories": ["Beat 214 rejecting Ferrara's six-million-dollar hush rebate in Worcester"],
                    "emotions": {"surface_emotion": "deep weathered relief", "hidden_underlying_emotion": "profound pride that he held the line for Springfield and Worcester"},
                    "needs": ["Deliver the stamped March 31 stabilization certificate straight to Baystate's trustees tonight"],
                    "intentions": "Head west to Springfield with his CFO after shaking hands outside Causeway Street.",
                    "internal_monologue": "Twelve hundred nurses safe, fourteen-point-six percent ER spike exposed in daylight, and zero hush rebates anywhere near my name.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_catherine_walsh",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp federal completion walking down to Moakley's clerk counter for the joint Stipulation of Dismissal.",
                    "whole_life_pressure": "Meeting Northstar's outside federal counsel at 2:30 PM to stamp dismissal with prejudice.",
                    "sensory_perceptions": {"sight": "Moakley harbor glass glittering in March thirty-first sun", "hearing": "Clerk stamp thumping briskly on federal dockets", "touch_and_kinesthetics": "Blue-backed Stipulation of Dismissal with Prejudice ready in her folio", "smell": "Courthouse marble", "taste": "Black tea"},
                    "triggered_memories": ["Beat 246 Judge Takahashi denying injunction and stay from the bench"],
                    "emotions": {"surface_emotion": "cool satisfied precision", "hidden_underlying_emotion": "genuine delight at handing Claire the permanent dismissal stamp at 4:15 PM"},
                    "needs": ["Execute and certify Northstar's Stipulation of Dismissal with Prejudice by 3:30 PM"],
                    "intentions": "Bring the stamped dismissal straight to State Street at 4:15 PM sharp.",
                    "internal_monologue": "Once that federal clerk stamps 'Dismissed with Prejudice,' Judge Takahashi's Rutledge opinion stands permanent and Tobias Marsh's First Circuit wall clears cleanly.",
                    "offscreen_activity": "Walks to Moakley Federal Courthouse to execute and retrieve the certified Stipulation of Dismissal with Prejudice alongside Northstar's outside counsel.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "100% absolute zero-contact First Circuit firewall STILL intact until Judge Morales clears him post-dismissal.",
                    "whole_life_pressure": "Working quietly through Wednesday morning motions in Burlington.",
                    "sensory_perceptions": {"sight": "Bright Vermont sunlight across chambers oak", "hearing": "Quiet chime of Burlington church bells at noon", "touch_and_kinesthetics": "Fountain pen moving steady", "smell": "Paper", "taste": "Water"},
                    "triggered_memories": ["Beat 217 absolute zero contact"],
                    "emotions": {"surface_emotion": "steady judicial patience", "hidden_underlying_emotion": "hoping quietly the federal docket settles cleanly before April"},
                    "needs": ["Maintain 100% zero-contact until federal dismissal enters and Judge Morales clears ordinary social contact"],
                    "intentions": "Stay completely isolated until official PACER dismissal posts.",
                    "internal_monologue": "Not one text until the docket reads dismissed with prejudice and Judge Morales signs off.",
                    "offscreen_activity": "Remains wholly isolated in Burlington appellate chambers under Judge Morales's First Circuit firewall.",
                },
            ],
        },
        "screenplay_beat": {"script": s251},
        "player_handoff": {
            "active_dilemma": "Baystate's $34M March 31 cliff cleared cleanly (expiring Castellano's oath) and Northstar withdrew its subsidized surcharge and filed unredacted Section 6(b) denominators (expiring Delgado's oath), leaving ONLY Claire's sunlight rule and Moakley's stamped federal dismissal with prejudice at 4:15 PM.",
            "prompt": "Sit cleanly outside State Street's frosted glass at 4:15 PM as Catherine Walsh delivers the stamped Stipulation of Dismissal with Prejudice and Claire Hargrove retires the seventh and final Season 4 trigger.",
        },
    }))

    # =========================================================================
    # BEAT 252: Wed Mar 31, 2027 - 4:15 PM | MA Open Audit Board Office | "The Closed Docket"
    # =========================================================================
    p252 = (
        "Advancing four hours and forty-five minutes to sunlit Wednesday afternoon at 4:15 PM, March thirty-first "
        "inside the fluorescent-lit corridor outside Massachusetts's Open Civic Utility Audit Board suite on State "
        "Street, I keep my coat buttoned and take my familiar plain wooden hallway chair cleanly two feet outside "
        "the open frosted-glass doorway beside my self-paid T receipt, NEUP's Print Lock galley proof, and my "
        "intact October 2028 Bern censure slip so zero Massachusetts insurance or utility consulting ever crosses "
        "my rail. Watching Assistant AG Catherine Walsh lay Moakley's crimson-stamped Stipulation of Dismissal with "
        "Prejudice onto the steel desk while Claire Hargrove and Dr. Rachel Solis publish Massachusetts's final "
        "zero-PII Health Connector Baseline Ledger, I witness the seventh and final Season Four trigger expire "
        "cleanly in daylight - and hear the exact federal clearance that finally lets Tobias Marsh rejoin our table."
    )
    s252 = "\n".join([
        "INT. MASSACHUSETTS OPEN AUDIT BOARD OFFICE - LATE AFTERNOON",
        "",
        "Late March sun cuts across steel desks and four bright utility boards holding 79.6%. Konrad sits cleanly outside the open frosted doorway beside his intact Bern slip as Catherine Walsh slides a crimson-stamped federal order before Claire, Rachel, Martha Delgado, Miriam, and Nora.",
        "",
        "CATHERINE WALSH",
        "Stamped at three-zero-eight PM by the Clerk of the United States District Court for the District of Massachusetts, everyone: STIPULATION OF DISMISSAL WITH PREJUDICE! Northstar Actuarial Group has permanently abandoned First Circuit appellate review, locking Judge Robert Takahashi's Rutledge benchmark into permanent federal record! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_federal_dismissal_with_prejudice",
            magnitude=100,
            changes={
                "ownership_possession": "ma_attorney_general_and_us_district_court_boston_permanent_record",
                "spatial_location": "ma_audit_board_steel_desk",
                "functional_or_digital_state": "stamped_stipulation_of_dismissal_with_prejudice_permanently_barring_first_circuit_appeal_and_clearing_judicial_conflict_horizon",
            },
            cause="Northstar formally dismisses its federal ERISA action with prejudice, locking Rutledge precedent and extinguishing any First Circuit appeal",
        ),
        "",
        "RACHEL SOLIS",
        "And pressing publish right now on Massachusetts's Open Public Health Connector Baseline Ledger, zero HIPAA identifiers anywhere across four hundred thousand rows, right beside Dorchester, Worcester, Springfield, and Lowell holding steady at SEVENTY-NINE-POINT-SIX PERCENT! Every aggregate denominator reconciled, Northstar competing lawfully under open rules, and zero hidden sixty-five-dollar shift-worker traps left in Massachusetts!",
        "",
        "Claire Hargrove clicks her public-audit binder shut with clean, unhurried finality, smiling straight across the frosted glass toward Miriam and Konrad. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_health_tier_sunlight_rule",
            trigger_id="trg_health_tier_sunlight_rule",
            targets=["npc_claire_hargrove"],
            magnitude=75,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "completed_unredacted_zero_pii_ma_health_connector_baseline_published_and_federal_docket_dismissed",
            },
            cause="Northstar's unredacted aggregate zero-PII denominators publish cleanly onto Massachusetts's public ledger, retiring the final Season 4 trigger",
        ),
        "",
        "CLAIRE HARGROVE",
        "There goes the last Season Four file cleanly off the ledger, Rachel and Martha! My Patient Tier Sunlight Rule stands completely fulfilled and retired! Seven out of seven open-daylight standards honored without touching one private medical chart or breaking one inch of Konrad's October 2028 rail!",
        "",
        "CATHERINE WALSH",
        "And one clean ethics footnote for Miriam and Nora before you drive north to Vermont tomorrow: because that federal Stipulation of Dismissal with Prejudice permanently eliminates any possibility of a First Circuit appeal landing before Judge Morales's panel, Tobias Marsh can submit that public PACER docket sheet to Judge Morales's ethics desk tomorrow morning! Once her chambers signs off, ordinary human friendship resumes cleanly with zero legal shop talk!",
        "",
        "NORA",
        "Finally! I was starting to think we would not see Tobias across a Montpelier coffee table until autumn! Drive north tonight, Konrad and Miriam; I have Thursday morning seminar lectures at Six-University, then I catch the Friday train up to Montpelier to meet you, Arthur, and Tobias at eleven-forty-five!",
        "",
        "CLAIRE HARGROVE",
        "Enjoy forty-eight quiet hours in Vermont snowmelt, all three of you, because my State Street inbox just pinged with an urgent invitation from the National Association of State Insurance Commissioners AND a copy of a brand-new four-state preemption bill! Leave it until Friday afternoon speakerphone across from Briggs; tonight belongs strictly to an honest finish!",
    ])
    beats.append((p252, {
        "turn_metadata": {
            "beat_id": 252,
            "scene_title": "The Closed Docket",
            "location_id": "loc_ma_audit_board_office",
            "in_world_timestamp": "2027-03-31T16:15:00Z",
            "in_world_day_label": "Wednesday, Mar 31, 2027 - 4:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "Advances monotonically +4h 45m from Beat 251 (Wed Mar 31 11:30 AM) to Wed Mar 31 4:15 PM.",
            "why_cut_here": "Cleanly expires the 7th and FINAL Season 4 trigger (`trg_health_tier_sunlight_rule` -> `expired`, leaving ZERO active Season 4 triggers!), locks Moakley's Stipulation of Dismissal with Prejudice into permanent federal precedent, establishes the exact lawful ethics clearance pathway allowing Tobias Marsh to rejoin ordinary friendship in Vermont on Friday after maintaining a 100% spotless firewall throughout federal proceedings, and gently foreshadows Claire's Friday Season 5 call!",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Walsh and Claire want permanent closure on both the federal docket and Massachusetts's zero-PII health baseline so all seven Season 4 rules retire cleanly",
                    "what_if_they_fail": "An open appeal window would keep Rutledge precedent tentative and keep Tobias isolated indefinitely",
                    "why_now": "4:15 PM Wednesday March 31 - one hour after Moakley's clerk stamps Stipulation of Dismissal with Prejudice",
                },
                "value_charge_flip": "season_4_closing_ledger: final_active_trigger -> all_seven_season_4_triggers_cleanly_retired",
                "active_opposition_and_clock": "All 7 Season 4 clocks cleanly closed! Faint Season 5 horizon (NAIC invitation + 4-state preemption bill) deliberately shelved until Friday afternoon.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Closing a demanding season cleanly while honoring every legal boundary down to the final clerk's stamp.",
            "pressure_and_dilemma": "Stepping smoothly back from Boston's battlefront into Vermont's April thaw without losing sight of the real world still moving outside Massachusetts.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "expired_explicitly", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Expired cleanly at 4:15 PM as Massachusetts publishes its final unredacted zero-PII Health Connector Baseline Ledger alongside Moakley's federal dismissal with prejudice. All 7 Season 4 triggers are now 100% expired!"},
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["Federal ERISA case is dismissed with prejudice", "All 7 Season 4 rules are cleanly fulfilled and retired", "Four-city Open Utility Board holds 79.6%", "NAIC just invited Massachusetts to chair an Open Actuarial Working Group as a four-state preemption bill drops"],
                    "falsely_believes": ["She can keep national preemption details calmly off the table until Friday's 2:30 PM Montpelier speakerphone"],
                    "hides": ["Electric renewed civic purpose knowing Massachusetts's Section 6(b) standard is about to be tested nationally"],
                    "must_not_know": ["What sealed Swiss dispatch from Bern's 2028 Censure-Review Commission is waiting in Konrad's Route 12 mailbox right now"],
                    "nested_tom": ["Claire knows Konrad and Miriam desperately deserve forty-eight quiet Vermont hours before Friday afternoon"],
                },
                "npc_catherine_walsh": {
                    "knows": ["Dismissal with prejudice permanently ends any First Circuit appeal path", "Tobias Marsh can lawfully verify ethics clearance with Judge Morales tomorrow morning"],
                    "falsely_believes": ["Her own collaboration with Claire and Rachel ends cleanly today"],
                    "hides": ["Warm genuine admiration for a group that never once asked her to bend a single rule"],
                    "must_not_know": ["How fast multi-state commercial preemption will pull Massachusetts's AG office back into the fray in Season 5"],
                    "nested_tom": ["Walsh knows Tobias will appreciate receiving the clean PACER dismissal docket strictly through official public channels"],
                },
            },
            "cause_and_effect": "Beat 251 March 31 DOI certification -> Because Moakley stamps Dismissal with Prejudice and Claire publishes the final zero-PII baseline -> All seven Season 4 triggers retire cleanly to `expired`, clearing Tobias Marsh's path to rejoin his friends in Vermont Friday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Immediately reads the entire new Season 5 national preemption crisis aloud on Wednesday afternoon, ruining the earned closure.",
                    "original_chosen_reaction": "Notes the NAIC ping and four-state preemption bill in one crisp sentence, then explicitly shelves it until Friday afternoon across from Briggs so Season 4 earns its clean Vermont breath first.",
                    "new_light_reframe": "Maintains prestige-HBO rhythm: finish one season completely before opening the next.",
                    "voice_fingerprint_check": "Crisp former-AAG executive poise ('Seven out of seven open-daylight standards honored', 'tonight belongs strictly to an honest finish').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, settled quiet outside State Street's frosted glass knowing every single Season 4 obligation closed spotless.",
                    "whole_life_pressure": "Driving north up Interstate 89 back to Route 12 Vermont beside Miriam.",
                    "sensory_perceptions": {"sight": "Crimson federal dismissal stamp glowing on Claire's steel desk beyond the frosted doorway", "hearing": "Catherine Walsh confirming Judge Morales's ethics desk can clear Tobias cleanly tomorrow", "touch_and_kinesthetics": "NEUP galley proof and intact Oct 2028 Bern slip resting warm in his wool coat", "smell": "Spring city air through the cracked corridor window", "taste": "Clean air"},
                    "triggered_memories": ["Beat 188 gathering back at Montpelier Public Reading Room after Brussels 8-7"],
                    "emotions": {"surface_emotion": "austere serene completeness", "hidden_underlying_emotion": "quiet longing for birch smoke, Vermont thaw, and Tobias's ordinary laugh again"},
                    "needs": ["Drive home to Route 12 with Miriam and reunite with Prof. Gert, Tobias, and Nora Friday in Montpelier"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free happiness; thrilled that Tobias can finally sit across a Vermont table again cleanly.",
                    "whole_life_pressure": "Checking her email on the drive north for Alder Ridge's formal Stowe defense date.",
                    "sensory_perceptions": {"sight": "Claire closing her binder with an unhurried smile across the glass", "hearing": "Nora promising to catch Friday's morning train north to Montpelier", "touch_and_kinesthetics": "Keys to her Subaru jingling light in her coat pocket", "smell": "State Street coffee and spring breeze", "taste": "Plain water"},
                    "triggered_memories": ["Beat 194 Tobias stopping by across from Briggs for ninety crisp seconds before Judge Morales's wall locked"],
                    "emotions": {"surface_emotion": "bright restful joy", "hidden_underlying_emotion": "eager anticipation for Vermont spring and her upcoming Stowe defense"},
                    "needs": ["Drive home north with Konrad tonight and welcome Tobias back Friday morning in Montpelier"],
                    "intentions": "Say warm goodbyes to Claire, Rachel, Martha, and Catherine and head north up Route 89.",
                    "internal_monologue": "All seven triggers retired cleanly, Tobias finally free to sit at an ordinary table again, and home is three hours north. Let us drive.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule cleanly expired into settled institutional command.",
                    "whole_life_pressure": "Skimming the NAIC invitation and four-state preemption draft Thursday before Friday's Montpelier call.",
                    "sensory_perceptions": {"sight": "Four thriving utility city totals glowing steady on the wall board", "hearing": "Walsh chatting warmly with Delgado by the door", "touch_and_kinesthetics": "Closed binder smooth under her palm", "smell": "Paper and black tea", "taste": "Black tea"},
                    "triggered_memories": ["Beat 189 taking her public Patient Tier Sunlight undertaking over speakerphone"],
                    "emotions": {"surface_emotion": "composed civic pride", "hidden_underlying_emotion": "razor anticipation for how big the national standard fight is about to get"},
                    "needs": ["Prepare the NAIC and four-state preemption briefing cleanly for Friday 2:30 PM"],
                    "intentions": "Walk Miriam, Konrad, and Nora out to the elevator with genuine warmth.",
                    "internal_monologue": "Seven out of seven clean. Give them forty-eight hours of quiet Vermont air, then Friday afternoon we open the national file.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded craft fulfillment after reconciling 400,000 rows without exposing one patient name.",
                    "whole_life_pressure": "Calling her mother tonight to tell her Massachusetts's winter and spring battles both landed clean.",
                    "sensory_perceptions": {"sight": "Green publication banner confirming Massachusetts's Health Connector Baseline Ledger live", "hearing": "Claire laughing softly with Martha Delgado", "touch_and_kinesthetics": "Warm keyboard cooling under her fingertips", "smell": "Office coffee", "taste": "Peppermint tea"},
                    "triggered_memories": ["Beat 200 slapping the $29.4M table squarely over Northstar's legal letter"],
                    "emotions": {"surface_emotion": "quiet radiant pride", "hidden_underlying_emotion": "deep gratitude for building honest public data work that actually lasts"},
                    "needs": ["Archive Massachusetts's clean zero-PII tables and prepare Friday's NAIC briefing with Claire"],
                    "intentions": "Head home early tonight to share dinner with her mother.",
                    "internal_monologue": "Zero PII exposed, four utility cities humming at seventy-nine-point-six percent, and health denominators finally in daylight. Tonight I eat dinner with my mother.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Warm granite pride watching PACER post Northstar's Dismissal with Prejudice from Montpelier's public terminal.",
                    "whole_life_pressure": "Helping Ruth knead Friday morning's maple sourdough starter and spotting a thick Swiss diplomatic-academic envelope in Konrad's Route 12 mail pile.",
                    "sensory_perceptions": {"sight": "PACER 'DISMISSED WITH PREJUDICE' line glowing bright on Montpelier's public screen", "hearing": "Quiet afternoon spring rain dripping off municipal eaves", "touch_and_kinesthetics": "Worn wool cardigan warm around his shoulders", "smell": "Library oak and rain", "taste": "Ginger tea"},
                    "triggered_memories": ["Beat 193 warning Nora not to underestimate Evelyn Park or Martha Delgado"],
                    "emotions": {"surface_emotion": "dry delighted pride", "hidden_underlying_emotion": "deep quiet joy welcoming Tobias back to Montpelier Friday"},
                    "needs": ["Prepare Friday's 11:45 AM reading-room reunion cleanly off Alder Ridge campus"],
                    "intentions": "Print the public PACER dismissal docket for Montpelier's archive and head home to Ruth.",
                    "internal_monologue": "Dismissed with prejudice! Pension still happily gone, and Friday morning Tobias can finally eat Ruth's sourdough beside Konrad and Miriam again.",
                    "offscreen_activity": "Verifies Northstar's public PACER Dismissal with Prejudice at Montpelier's public terminal and prepares for Friday morning's off-campus reading room reunion.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Still honoring 100% zero-contact until Judge Morales's ethics desk formally reviews the public PACER dismissal tomorrow.",
                    "whole_life_pressure": "Spotting the public PACER dismissal notice on the First Circuit's afternoon bulletin feed.",
                    "sensory_perceptions": {"sight": "Public First Circuit docket bulletin confirming Boston's ERISA suit dismissed with prejudice", "hearing": "Soft April drizzle outside Burlington chambers", "touch_and_kinesthetics": "Printing a crisp one-page conflict-clearance request for Judge Morales's morning desk", "smell": "Paper and rain", "taste": "Plain water"},
                    "triggered_memories": ["Beat 217 going to absolute zero contact without a second's hesitation"],
                    "emotions": {"surface_emotion": "disciplined quiet relief", "hidden_underlying_emotion": "genuine warmth eager to congratulate Miriam on Stowe and Konrad on print lock Friday"},
                    "needs": ["Obtain Judge Morales's written ethics confirmation tomorrow morning before seeing his friends Friday"],
                    "intentions": "Place the public PACER dismissal on Judge Morales's morning desk for formal clearance.",
                    "internal_monologue": "Dismissed with prejudice, zero appellate jurisdiction possible. Put the docket sheet on Judge Morales's desk at eight-thirty tomorrow, get her clean green light, and drive down to Montpelier Friday for ordinary friendship.",
                    "offscreen_activity": "Prepares a formal written conflict-clearance verification memo for Judge Morales's desk based on the public PACER Dismissal with Prejudice while remaining 100% zero-contact until cleared.",
                },
            ],
        },
        "screenplay_beat": {"script": s252},
        "player_handoff": {
            "active_dilemma": "All seven Season 4 triggers have now expired cleanly, Moakley's federal docket stands dismissed with prejudice, and Tobias Marsh is cleared to seek Judge Morales's confirmation ahead of Friday's Montpelier reunion!",
            "prompt": "Drive home north to Vermont and gather Friday morning, April 2 at 11:45 AM inside Montpelier's sunlit municipal public reading room strictly off Alder Ridge campus as Tobias returns cleanly to the table and Miriam shares her autonomous Stowe defense and fellowship news.",
        },
    }))

    return beats


def build_beats_253_to_256() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 253-256 (Fri Apr 2 11:45 AM -> Sun Apr 4 8:45 AM)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 253: Fri Apr 2, 2027 - 11:45 AM | Montpelier Public Reading Room | "The Full Table Again"
    # =========================================================================
    p253 = (
        "Advancing forty-three hours and thirty minutes north across spring snowmelt to bright Friday morning at "
        "11:45 AM, April second inside Montpelier's sunlit municipal public reading room wholly off Alder Ridge "
        "campus grounds, I set NEUP's stamped Open-Review Print Lock galley proof beside my intact October 2028 "
        "Bern censure slip (eighteen honest months still untouched, one hundred percent of pre-October-2028 press "
        "royalties escrowed) and a thermos of openly bought Briggs dark Sumatran coffee while Prof. Gert lays out "
        "Ruth's warm maple-rye bread and Dr. Nora Lindholm steps in off the morning train. Rising warmly the "
        "instant Tobias Marsh pushes through the municipal doors for the first time since March sixteenth waving "
        "Judge Morales's written post-dismissal ethics clearance, I welcome our whole table back together without "
        "one word of legal shop talk and listen with quiet pride as wholly trigger-free Miriam shares her formal "
        "May Stowe dissertation defense date and her independent fellowship crossroads."
    )
    s253 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - LATE MORNING",
        "",
        "Bright April sun flashes off melting snow onto tall municipal oak tables. Prof. Gert slices Ruth's warm bread beside NEUP's galley proof and Konrad's intact Bern slip as Tobias Marsh enters holding Judge Morales's one-page clearance slip beside Nora and Miriam. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "bright_april_thaw_sunlight_across_municipal_oak",
                "atmosphere": "warm_full_table_season_4_reunion_wholly_off_campus",
            },
            cause="All five Vermont allies reunite lawfully off Alder Ridge campus following Moakley's dismissal with prejudice",
        ),
        "",
        "TOBIAS",
        "Written ethics clearance signed by Judge Morales's desk at nine-fifteen yesterday morning, everyone, now that Northstar's federal Stipulation of Dismissal with Prejudice permanently killed any First Circuit appeal! Zero legal commentary from me today, strictly ordinary friendship, warm bread, and two long-overdue congratulations: first to Miriam on stamping Stowe spotless Friday morning, and second to Konrad and Nora on printing BOTH sides of the page at New England University Press! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "montpelier_reading_room",
                "social_relational": "lawful_ordinary_friendship_resumed_under_judge_morales_post_dismissal_clearance_strictly_zero_legal_advice",
                "emotional": "disciplined_quiet_relief -> warm_unhurried_homecoming_pride",
            },
            cause="Judge Morales's chambers grants written clearance for ordinary non-legal friendship after Northstar's federal dismissal with prejudice eliminates any First Circuit appeal",
        ),
        "",
        "PROF. GERT",
        "Welcome back to the living table, Tobias; Ruth packed extra walnut butter just for you! Now let an old unpaid senior fellow read our honest Season Four balance sheet before lunch so nobody invents fairy tales: my Emeritus pension supplement stays permanently gone, Konrad's October 2028 Bern censure stays untouched with eighteen months left, his Alder Ridge campus ban stayed honored down to the foot, Amherst's two deferred fellows remain deferred to autumn, Commonwealth Metro Health lawfully kept its nine-million-dollar Northstar contract, and Northstar keeps competing lawfully under open rules!",
        "Right beside every real scar: three hundred eighty thousand Massachusetts working adults freed from hidden sixty-five-dollar copay traps, twenty-one hundred nurses across Baystate and Merrimack Valley shielded cleanly under neutral law, Rutledge upheld at Moakley, AND On Social Gravity and Unrigged Choice locked unredacted with Julian Ferrara's own signed dissent beside Chapter Four!",
        "",
        "NORA",
        "And my Six-University open-econometrics archive crossed twenty-four thousand downloads this morning, Tobias, without one NDA anywhere near my desk! Now quit hiding that cream envelope under your coffee cup, Miriam; tell our whole table what Alder Ridge's Anthropology Committee emailed you at eight o'clock!",
        "",
        "Miriam lifts two crisp letters beside her blue-stamped Stowe receipt, her expression luminous, amused, and completely free. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "montpelier_reading_room",
                "knowledge_gained": "stowe_defense_locked_may_14_2027_plus_two_autonomous_nda_free_fellowship_invitations_burlington_and_basel_geneva",
            },
            cause="Wholly trigger-free Miriam receives her May 14 Stowe defense date and two completely independent post-doctoral career invitations",
        ),
        "",
        "MIRIAM",
        "First: Alder Ridge's Anthropology Committee formally locked my Stowe Dissertation Defense for FRIDAY, MAY FOURTEENTH! Second, completely out of the blue and one hundred percent NDA-free: two competing post-doctoral offers landed in my inbox this morning! One is an endowed New England Rural Civic Ethnography Fellowship based right up in Burlington; the other is a visiting European Civic-Anthropology Seminar chair split between Basel and Geneva wholly independent of Konrad's Bern calendar!",
        "Zero strings, zero nudges, and zero rush before May fourteenth! Now grab your coats, everyone; Claire and Rachel are dialing our booth across from Briggs Coffee Roasters at two-thirty, and Konrad's Route Twelve mailbox just turned up a thick red-waxed Swiss dispatch nobody opened yet!",
    ])
    beats.append((p253, {
        "turn_metadata": {
            "beat_id": 253,
            "scene_title": "The Full Table Again",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-04-02T11:45:00Z",
            "in_world_day_label": "Friday, Apr 2, 2027 - 11:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 19 hours 30 minutes",
            "calendar_check": "Advances monotonically +1d 19h 30m from Beat 252 (Wed Mar 31 4:15 PM) to Fri Apr 2 11:45 AM.",
            "why_cut_here": "Warm, deeply earned Vermont reunion strictly off Alder Ridge campus! Brings Tobias Marsh back cleanly into ordinary human friendship under Judge Morales's written post-dismissal ethics clearance (after maintaining 100% absolute zero-contact throughout all federal proceedings), tallies every permanent Season 1-4 scar honestly via Prof. Gert, and reveals Miriam's wholly trigger-free Season 5 personal/career horizon (May 14 Stowe defense + Burlington vs. Basel/Geneva fellowship crossroads) with ZERO triggers on Miriam!",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Vermont circle wants an honest full-table reunion honoring every scar and welcoming Tobias back lawfully while celebrating Miriam's May 14 Stowe defense and fellowship offers",
                    "what_if_they_fail": "Skipping the human reckoning before Season 5's new hooks arrive would cheapen four seasons of earned relationships",
                    "why_now": "11:45 AM Friday April 2 - forty-three hours after federal dismissal with prejudice cleared Judge Morales's ethics check",
                },
                "value_charge_flip": "post_season_4_reunion: scattered_under_fire -> whole_table_restored_with_open_adult_horizons",
                "active_opposition_and_clock": "Zero active triggers right now! Two unopened Season 5 envelopes waiting for 2:30 PM across from Briggs Coffee Roasters.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Holding onto honest proportion: celebrating real victories beside permanent scars while welcoming an equal partner's autonomous career crossroads without trying to steer it.",
            "pressure_and_dilemma": "Miriam's Burlington vs. Basel/Geneva fellowship crossroads puts real adult distance and autonomy on the horizon for Season 5 without a single manipulative string.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_tobias": {
                    "knows": ["Judge Morales cleared ordinary social friendship in writing after Northstar's federal dismissal with prejudice permanently barred any First Circuit appeal", "Miriam defends Stowe May 14 and holds two NDA-free fellowships", "Konrad and Nora locked unredacted NEUP print with Ferrara's signed dissent"],
                    "falsely_believes": ["Today's 2:30 PM coffee across from Briggs will just be an easy celebratory catch-up"],
                    "hides": ["Genuine deep warmth finally sitting beside his four closest friends again without a single ethical cloud"],
                    "must_not_know": ["What Bern's 2028 Censure-Review Commission wrote inside Konrad's unopened Swiss dispatch"],
                    "nested_tom": ["Tobias knows Konrad would never once ask Miriam to shrink her Basel/Geneva invitation for his calendar"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Her Stowe defense is locked for May 14, 2027", "She holds independent NDA-free fellowship invitations in Burlington and Basel/Geneva", "Konrad's Route 12 mailbox holds an unopened Swiss dispatch"],
                    "falsely_believes": ["Konrad's Swiss mail is routine administrative confirmation of his remaining eighteen months"],
                    "hides": ["Quiet exhilarating awe looking at two real post-doctoral doors she earned wholly on her own feet"],
                    "must_not_know": ["That Zurich's restructured chair is about to tempt Konrad with an early commutation tied to sealing 2024 client records"],
                    "nested_tom": ["Miriam knows Konrad will look at her European fellowship offer with pure pride and zero covert pull"],
                },
            },
            "cause_and_effect": "Beat 252 federal dismissal with prejudice -> Because Judge Morales's desk clears Tobias for ordinary non-legal friendship and Alder Ridge locks Miriam's May 14 defense -> The full Vermont table reunites honestly off-campus ahead of 2:30 PM's twin Season 5 dispatches.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Gives a sentimental victory toast claiming every battle is permanently over.",
                    "original_chosen_reaction": "Crisply recites EVERY untouched permanent scar first (forfeited pension, 18 months left on Bern, Alder Ridge ban, 2 deferred Amherst fellows, Commonwealth Metro's $9M Northstar contract) right beside the real victories.",
                    "new_light_reframe": "Preserves the show's signature prestige realism going into its final season.",
                    "voice_fingerprint_check": "Dry, affectionate Vermont historian cadence ('Ruth packed extra walnut butter', 'so nobody invents fairy tales').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep warm steadiness hearing Tobias's voice at the table again and feeling pure pride over Miriam's Burlington and Basel/Geneva offers with zero possessiveness.",
                    "whole_life_pressure": "Carrying the unopened Swiss dispatch from his Route 12 mailbox into 2:30 PM coffee across from Briggs.",
                    "sensory_perceptions": {"sight": "Tobias grinning beside Prof. Gert's maple-rye bread and Miriam's two bright fellowship envelopes", "hearing": "Five familiar voices filling Montpelier's sunlit oak reading room again", "touch_and_kinesthetics": "Warm dark Sumatran cup beside his intact Oct 2028 Bern slip and NEUP galley proof", "smell": "Warm sourdough, walnut butter, and dark roast", "taste": "Clean dark Sumatran"},
                    "triggered_memories": ["Beat 60 pouring five cider mugs in October snow right after AARC cleared Miriam"],
                    "emotions": {"surface_emotion": "grounded luminous warmth", "hidden_underlying_emotion": "fierce pride that Miriam stands wholly free at a real international crossroads"},
                    "needs": ["Walk across from Briggs Coffee Roasters at 2:30 PM to open the Swiss dispatch and take Claire's Boston call"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; joyous watching Tobias back at the table and feeling zero pressure around her May 14 defense or fellowships.",
                    "whole_life_pressure": "Deciding over the next six weeks between Burlington and Basel/Geneva strictly on scholarly craft and honest life.",
                    "sensory_perceptions": {"sight": "Konrad's wholly unpossessive smile at her Basel/Geneva letter", "hearing": "Tobias congratulating her warmly without a trace of stiff courtroom wall", "touch_and_kinesthetics": "Crisp cream stationery tucked safely inside her leather satchel", "smell": "Sourdough and spring thaw", "taste": "Warm bread and dark coffee"},
                    "triggered_memories": ["Beat 62 promising never to shrink Stowe or ask Konrad to shrink his book"],
                    "emotions": {"surface_emotion": "radiant unhurried joy", "hidden_underlying_emotion": "curious anticipation over what sits inside Konrad's unopened Swiss envelope"},
                    "needs": ["Walk down to Montpelier's corner cafe at 2:30 PM to hear Claire's Boston briefing and open the Swiss mail together"],
                    "intentions": "Pack up the reading table with her four friends and head down to the corner cafe.",
                    "internal_monologue": "May fourteenth defense locked, two clean independent offers in my bag, Tobias back at the table, and not one string anywhere near my wrist.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Spotless judicial ethics pride paired with deep human relief rejoining his friends cleanly.",
                    "whole_life_pressure": "Driving back to Burlington before 5:00 PM traffic while keeping strictly clear of any active legal advice.",
                    "sensory_perceptions": {"sight": "Judge Morales's signed clearance slip folded crisp in his coat pocket", "hearing": "Gert teasing him about Ruth's walnut butter", "touch_and_kinesthetics": "Warm bread crust breaking neatly in his hand", "smell": "Maple sourdough and coffee", "taste": "Sweet maple crust"},
                    "triggered_memories": ["Beat 194 ninety-second drop-off before locking down for two full weeks"],
                    "emotions": {"surface_emotion": "warm relaxed grin", "hidden_underlying_emotion": "deep gratitude that his friends respected his federal firewall without one single slip"},
                    "needs": ["Enjoy one plain cup of coffee across from Briggs strictly off-clock before driving back to Burlington"],
                    "intentions": "Walk down to the corner cafe strictly as a friend while staying silent on any new legal filings.",
                    "internal_monologue": "Feels good to breathe the same room as these four again with Judge Morales's stamp in my pocket. Keep my mouth off legal strategy, drink good coffee, and cheer for Miriam.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Sovereign Six-University scholar completely settled in her own voice.",
                    "whole_life_pressure": "Curious about both Claire's national preemption ping and Konrad's unopened red-waxed Swiss dispatch.",
                    "sensory_perceptions": {"sight": "Miriam's two cream fellowship envelopes resting beside Konrad's thick Swiss packet", "hearing": "Tobias laughing aloud at Gert's balance sheet", "touch_and_kinesthetics": "Warm ceramic mug in both palms", "smell": "Coffee and oak", "taste": "Dark Sumatran"},
                    "triggered_memories": ["Beat 189 sitting across from Briggs when Season 4's two envelopes first opened"],
                    "emotions": {"surface_emotion": "bright razor amusement", "hidden_underlying_emotion": "alert scholarly curiosity sensing two major horizons about to open at 2:30 PM"},
                    "needs": ["Join Claire and Rachel on speaker at 2:30 PM and see what Switzerland mailed Konrad"],
                    "intentions": "Walk down the sunlit street to Montpelier's corner cafe with everyone.",
                    "internal_monologue": "Funny how every big shift in our lives starts over coffee across from Briggs. Let us see what Bern and Boston put on the table at two-thirty.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Razor civic vigilance preparing her 2:30 PM speakerphone briefing from State Street.",
                    "whole_life_pressure": "Finalizing NAIC's Six-State Open Actuarial Working Group memo alongside the four-state preemption text.",
                    "sensory_perceptions": {"sight": "Four-state preemption bills (NY, IL, PA, TX) highlighted in red beside NAIC's invitation", "hearing": "Rachel printing Massachusetts's comparative zero-PII briefs", "touch_and_kinesthetics": "Pen tapping crisp beside the State Street speakerphone", "smell": "Office tea", "taste": "Black tea"},
                    "triggered_memories": ["Beat 250 Ferrara's honest parting warning about national coalitions outside Massachusetts"],
                    "emotions": {"surface_emotion": "focused executive steel", "hidden_underlying_emotion": "eager resolve to defend Massachusetts's daylight standard nationwide"},
                    "needs": ["Brief Montpelier cleanly at 2:30 PM and lock her national multi-state verification undertaking"],
                    "intentions": "Dial Montpelier's corner cafe at 2:30 PM sharp beside Rachel Solis.",
                    "internal_monologue": "Julian Ferrara wasn't bluffing Tuesday morning. Four statehouses plus a Congressional preemption draft dropped inside forty-eight hours. Time to call Montpelier.",
                    "offscreen_activity": "Compiles the NAIC invitation and four-state Algorithmic Trade-Secret Preemption Act brief with Rachel Solis ahead of 2:30 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": s253},
        "player_handoff": {
            "active_dilemma": "With Tobias lawfully back at the table under Judge Morales's post-dismissal clearance and wholly trigger-free Miriam holding her May 14 Stowe defense plus two autonomous fellowships, two unopened Season 5 horizons await across from Briggs Coffee Roasters.",
            "prompt": "Walk down to Montpelier's corner cafe at 2:30 PM to open the red-waxed Swiss dispatch from Bern's 2028 Commission and take Claire Hargrove and Rachel Solis's Boston call - planting Season 5's two grounded final-season hooks with ZERO triggers on Miriam.",
        },
    }))

    # =========================================================================
    # BEAT 254: Fri Apr 2, 2027 - 2:30 PM | Montpelier Corner Cafe | "Two Envelopes for the Final Act"
    # =========================================================================
    p254 = (
        "Advancing two hours and forty-five minutes into bright April afternoon light at 2:30 PM, Friday April second "
        "inside the warm wooden back booth of Montpelier's corner cafe directly across the street from Briggs Coffee "
        "Roasters, I set two steaming mugs of openly bought dark Sumatran coffee beside my intact October 2028 Bern "
        "censure slip and NEUP's Print Lock galley proof while Tobias sips coffee quietly off-clock beside Prof. "
        "Gert, Dr. Nora Lindholm, and wholly trigger-free Miriam. Breaking the red wax on Bern's 2028 Censure-Review "
        "Commission dispatch right as Claire Hargrove and Dr. Rachel Solis dial onto speakerphone from Boston, I "
        "read Zurich's quiet early-commutation offer aloud without blinking and reject any early release tied to "
        "sealing 2024 client records on the spot - watching Nora and Claire each bind a crisp, grounded Season Five "
        "standard while leaving Miriam wholly trigger-free and shelving both folders cleanly until next week."
    )
    s254 = "\n".join([
        "INT. MONTPELIER CORNER CAFE - AFTERNOON",
        "",
        "April sun flashes across storefront glass opposite Briggs Coffee Roasters. Konrad sets Bern's freshly opened Swiss dispatch flat beside his intact October 2028 censure slip as Nora reads page two beside Miriam, Prof. Gert, and quiet off-clock Tobias while Claire Hargrove and Rachel Solis ring live on speaker.",
        "",
        "NORA",
        "Hold everything, Montpelier and Boston! Read paragraph three of this Bern 2028 Censure-Review Commission dispatch forwarded via Dr. Sabine Hofstetter in Geneva! Zurich's restructured Behavioral Economics Chair just petitioned Bern for an early 'Joint Reputational Reconciliation and Sealed 2024 Archive Closure'!",
        "They are offering to COMMUTE Konrad's remaining eighteen months of Swiss censure early and lift his European fellowship bar THIS SUMMER if Konrad co-signs permanently sealing Zurich's remaining 2024 commercial-export client rosters before Europe's 2028 academic audit! Look at Konrad waving early commutation away without blinking once! Hear my sovereign Six-University rule right here across from Briggs: whenever Zurich's restructured chair or European sponsors dangle quiet censure commutation or academic honors to seal the remaining 2024 behavioral-export client archives ahead of October 2028, I compel a full cross-border public provenance audit on the Six-University ledger so zero client ledgers close in the dark! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_2028_archive_daylight_rule",
            trigger_id="trg_zurich_2028_archive_daylight_rule",
            targets=["npc_nora"],
            magnitude=75,
            changes={
                "name": "The 2028 Archive Daylight Rule",
                "activation_status": "active",
                "targets": ["npc_nora"],
                "condition": "Whenever Zurich's restructured Behavioral Economics Chair or European institutional sponsors dangle early commutation of Konrad Lindner's remaining October 2028 Swiss censure or quiet academic honors in exchange for permanently sealing Zurich's remaining 2024 behavioral-export client archives, Dr. Nora Lindholm's sovereign Six-University open-econometrics pride compels her to publish a cross-border public provenance and client-lineage replication audit onto the Six-University ledger rather than letting any 2024 archive close in the dark.",
                "exceptions": [
                    "Suspended if Bern's 2028 Censure-Review Commission opens the complete unredacted 2024 behavioral-export client archive into public European scholarly review without trading commutation favors",
                    "Strictly barred from shortening Konrad Lindner's intact October 2028 Bern censure or paying him any university consulting or fellowship fee prior to October 2028",
                ],
                "hard_invariants": [
                    "Dr. Nora Lindholm acts strictly as an independent Six-University open-econometrics scholar, never as Konrad's personal agent",
                    "Cannot be dissolved until Bern's 2028 Censure-Review Commission resolves Zurich's 2024 archive closure petition in full public daylight",
                ],
                "intensity_driver": "zurich_early_commutation_offer_conditioned_on_sealing_2024_export_client_rosters",
                "cooldown_or_timer_hours": 336.0,
            },
            cause="Nora binds her sovereign open-econometrics standard against Zurich's attempt to trade early censure commutation for sealing 2024 client rosters",
        ),
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Classic European cover-up dressed in reconciliation stationery, Konrad, and bravo for refusing early commutation on the spot! Now hear Door Number Two straight off State Street, zero legal comment expected from Tobias sitting quietly off-clock! Forty-eight hours after Judge Takahashi upheld Rutledge and Martha Delgado certified Section Six-B, the National Association of State Insurance Commissioners formally invited Massachusetts to chair a SIX-STATE OPEN ACTUARIAL STANDARD WORKING GROUP!",
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "AND Julian Ferrara's Tuesday morning warning landed in Washington before noon! A national coalition of commercial health-scoring vendors and private-equity hospital chains outside Massachusetts just dropped a coordinated 'Federal and Four-State Algorithmic Trade-Secret Preemption Act' in Congress PLUS New York, Illinois, Pennsylvania, and Texas explicitly drafted to override Massachusetts's Chapter One-Seventy-Six-J Section Six-B and strip states of Rutledge open-denominator audits nationwide!",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Hear my public-audit undertaking straight onto this April table, honoring HIPAA zero-PII law and Konrad's intact October 2028 rail with zero consulting: whenever multi-state commercial actuarial coalitions push federal or interstate preemption statutes to overturn Massachusetts's zero-PII open-denominator standard, I lead a public-daylight Multi-State Empirical Verification Compact anchored in Massachusetts's verified health and utility data! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=75,
            changes={
                "name": "The National Open Actuarial Compact",
                "activation_status": "active",
                "targets": ["npc_claire_hargrove"],
                "condition": "Whenever multi-state commercial actuarial or private-equity healthcare-scoring coalitions push federal or four-state trade-secret preemption statutes to overturn Massachusetts's Chapter 176J Section 6(b) and Rutledge zero-PII open-denominator standard, Claire Hargrove's post-Meridian public-audit vigilance compels her to anchor a public-daylight Multi-State Empirical Verification Compact backed by Massachusetts's audited health and utility benchmarks.",
                "exceptions": [
                    "Strictly barred from exposing individual patient HIPAA medical records; audits zero-PII aggregate denominators only",
                    "Strictly barred from hiring, paying, or consulting Konrad Lindner prior to October 2028",
                ],
                "hard_invariants": [
                    "Claire Hargrove operates strictly within lawful public-audit and interstate regulatory testimony channels under zero-PII privacy law",
                    "Cannot be dissolved until the Federal and Four-State Algorithmic Trade-Secret Preemption push is defeated or bound to mandatory zero-PII aggregate denominator daylight",
                ],
                "intensity_driver": "federal_and_four_state_algorithmic_trade_secret_preemption_act_vs_naic_working_group",
                "cooldown_or_timer_hours": 336.0,
            },
            cause="Claire binds her public-audit standard to defend Massachusetts's verified zero-PII open-denominator benchmark against national multi-state preemption",
        ),
        "",
        "PROF. GERT",
        "Bern's 2028 archive seal tempting Konrad with eighteen months off his sentence on the left, a national multi-state open actuarial preemption fight on the right, AND Miriam's May fourteenth Stowe defense and two independent fellowships waiting squarely in the middle! Put BOTH fresh envelopes straight onto next week's corner shelf right now, everyone; Tobias has a drive back to Burlington, and this weekend belongs strictly to Vermont spring!",
        "",
        "MIRIAM",
        "Agreed cleanly, Arthur! Shelve both folders until Monday morning, Claire and Nora; tonight Konrad and I light the birch stove down Route Twelve and celebrate our honest April without opening one more envelope!",
    ])
    beats.append((p254, {
        "turn_metadata": {
            "beat_id": 254,
            "scene_title": "Two Envelopes for the Final Act",
            "location_id": "loc_montpelier_cafe",
            "in_world_timestamp": "2027-04-02T14:30:00Z",
            "in_world_day_label": "Friday, Apr 2, 2027 - 2:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h 45m from Beat 253 (Fri Apr 2 11:45 AM) to Fri Apr 2 2:30 PM.",
            "why_cut_here": "Exact prestige parallel to Beat 189! Plants BOTH crisp, organic Season 5 (FINAL SEASON!) hooks & conditional triggers (`trg_zurich_2028_archive_daylight_rule` on Dr. Nora Lindholm + `trg_national_open_actuarial_compact` on Claire Hargrove) with ZERO triggers on Miriam (`active_miriam_triggers: []`), honors Tobias's strictly non-legal social presence, preserves Konrad's refusal of any shortcut on October 2028, and shelves both folders cleanly so Season 4 earns its quiet Vermont closing curtain!",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Zurich's restructured chair wants to bribe Konrad with early censure commutation to seal 2024 export client rosters permanently, while national commercial healthcare coalitions want federal and four-state preemption to kill Section 6(b) nationwide; Nora and Claire bind their sovereign roles to open daylight",
                    "what_if_they_fail": "Zurich buries its 2024 commercial client trails forever ahead of October 2028 AND national trade-secret preemption erases Massachusetts's verified zero-PII benchmark across America",
                    "why_now": "Forty-eight hours after Massachusetts's Chapter 176J victory and NEUP's Open-Review Print Lock trigger both European and national responses",
                },
                "value_charge_flip": "post_season_4_horizon: settled_april_closure -> two_organic_series_finale_season_5_fronts_planted",
                "active_opposition_and_clock": "Bern 2028 Censure-Review / Zurich 2024 Archive Seal Petition (336h) + Federal & Four-State Algorithmic Trade-Secret Preemption Act vs. NAIC Working Group (336h).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Victory in one state and one university press inevitably awakens both the oldest unfinished European secret (Zurich's 2024 client rosters) and the widest national pushback (multi-state federal preemption).",
            "pressure_and_dilemma": "Konrad proves immediately he will NEVER buy eighteen months of early freedom at the price of a sealed archive, launching Season 5's final series reckoning cleanly.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Planted cleanly on Dr. Nora Lindholm against Zurich's early-commutation archive-sealing petition; shelved until Season 5."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Planted cleanly on Claire Hargrove defending Massachusetts's zero-PII standard against four-state and federal preemption; shelved until Season 5."},
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": ["Zurich's restructured chair offered Konrad early commutation of his remaining 18 months if he co-signs sealing 2024 client rosters", "Konrad rejected early commutation immediately", "Her 2028 Archive Daylight Rule is now active for Season 5"],
                    "falsely_believes": ["Zurich's petition can be held off easily once Six-University publishes a provenance note"],
                    "hides": ["Fierce admiration watching Konrad wave away eighteen months of early freedom without blinking once"],
                    "must_not_know": ["Which powerful European corporate names sit inside Zurich's sealed 2024 export rosters"],
                    "nested_tom": ["Nora knows Dr. Sabine Hofstetter forwarded Bern's dispatch specifically so it could not be signed quietly in the dark"],
                },
                "npc_claire_hargrove": {
                    "knows": ["NAIC invited Massachusetts to chair a Six-State Open Actuarial Standard Working Group", "Commercial coalitions filed preemption bills in Congress plus NY, IL, PA, and TX", "Her National Open Actuarial Compact is now active for Season 5"],
                    "falsely_believes": ["Massachusetts's verified 79.6% utility and 81.2% health baselines give her a fast national head start"],
                    "hides": ["Electric anticipation heading into the biggest regulatory stage of her career"],
                    "must_not_know": ["How fiercely out-of-state private-equity hospital lobbies will push back in Season 5"],
                    "nested_tom": ["Claire respects Prof. Gert for shelving both envelopes cleanly so Konrad and Miriam get their April weekend"],
                },
            },
            "cause_and_effect": "Beat 253 Montpelier reunion -> Because Zurich petitions Bern to trade early commutation for sealing 2024 archives AND national commercial coalitions file multi-state preemption against Section 6(b) -> Both crisp Season 5 (Final Season) hooks lock cleanly onto Nora and Claire while Miriam stays 100% trigger-free.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Tells Konrad he suffered enough and should seriously consider taking Zurich's 18-month early commutation.",
                    "original_chosen_reaction": "Immediately recognizes the early commutation as a classic European archive-burial bribe, applauds Konrad's instant refusal, and locks her sovereign Six-University Archive Daylight Rule onto the table.",
                    "new_light_reframe": "Proves how completely Konrad and Nora's shared moral architecture has matured since Beat 1.",
                    "voice_fingerprint_check": "Sharp, fearless Six-University economist snap ('Classic European cover-up', 'so zero client ledgers close in the dark').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Instant, effortless moral clarity refusing Zurich's 18-month early commutation without a split second of temptation.",
                    "whole_life_pressure": "Shelving both Season 5 envelopes cleanly so this April weekend belongs wholly to Vermont and Miriam.",
                    "sensory_perceptions": {"sight": "Red wax broken clean off Bern's stationery beside his intact Oct 2028 censure slip and Briggs Coffee Roasters across the sunny street", "hearing": "Nora and Claire each locking their Season 5 standards while Tobias listens quietly sipping coffee", "touch_and_kinesthetics": "Warm ceramic mug steady between his hands", "smell": "Fresh dark Sumatran coffee and warm cedar booths", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 120 refusing any shortcut on October 2028 before Dr. Annika Vogel"],
                    "emotions": {"surface_emotion": "austere amused certainty", "hidden_underlying_emotion": "quiet pride realizing eighteen months of honest time is infinitely cleaner than a bought pardon"},
                    "needs": ["Fold both new folders neatly away for next week and drive down Route 12 with Miriam"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free poise; quietly proud watching Konrad wave away eighteen months of early freedom in half a second.",
                    "whole_life_pressure": "Putting both Season 5 envelopes firmly on pause so tonight belongs strictly to the Route 12 cabin.",
                    "sensory_perceptions": {"sight": "Briggs Coffee Roasters glowing bright across Montpelier's thawing street", "hearing": "Prof. Gert calling time on work for the weekend", "touch_and_kinesthetics": "Warm palm resting calmly beside Konrad's closed galley proof", "smell": "Coffee and rain-washed spring air", "taste": "Dark Sumatran"},
                    "triggered_memories": ["Beat 189 shelving Season 4's two envelopes cleanly for Vermont winter"],
                    "emotions": {"surface_emotion": "warm radiant steadiness", "hidden_underlying_emotion": "deep serene certainty in the man sitting beside her"},
                    "needs": ["Buy fresh dark Sumatran beans openly across the street at Briggs and drive home down Route 12"],
                    "intentions": "Collect the beans with Konrad and head home to light the birch stove.",
                    "internal_monologue": "He did not hesitate for half a heartbeat before turning down eighteen months off Bern. Let us buy our coffee across the street in broad daylight and go home.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule newly planted and humming cleanly for Season 5.",
                    "whole_life_pressure": "Preparing to spend Saturday quietly reading before opening Zurich's provenance trail next week.",
                    "sensory_perceptions": {"sight": "Bern's red-waxed envelope folded neatly into Konrad's folder", "hearing": "Claire locking Massachusetts's national compact over speaker", "touch_and_kinesthetics": "Capping her fountain pen briskly", "smell": "Dark coffee", "taste": "Espresso"},
                    "triggered_memories": ["Beat 189 binding her open-referee rule in this exact wooden booth"],
                    "emotions": {"surface_emotion": "sharp lively readiness", "hidden_underlying_emotion": "quiet thrill knowing the final European ledger is finally coming into daylight"},
                    "needs": ["Respect the weekend truce and begin provenance checks Monday morning"],
                    "intentions": "Finish coffee with Tobias and Prof. Gert while Konrad and Miriam head home.",
                    "internal_monologue": "Wait until Zurich's new chair learns what happens when you try to trade a quiet pardon for sealed 2024 ledgers.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Strict judicial-clerk discipline: says zero words about Claire's national preemption statutes while enjoying coffee off-clock.",
                    "whole_life_pressure": "Heading north back to Burlington before rush hour.",
                    "sensory_perceptions": {"sight": "Bright sun warming the scarred pine cafe booth", "hearing": "Gert teasing everyone about weekend curfews", "touch_and_kinesthetics": "Warm mug held easy in both hands", "smell": "Fresh roasted coffee", "taste": "Plain black coffee"},
                    "triggered_memories": ["Beat 63 sitting in this exact corner cafe after clearing Vermont Bar ethics"],
                    "emotions": {"surface_emotion": "warm grounded ease", "hidden_underlying_emotion": "deep loyalty to his circle paired with total ethics discipline"},
                    "needs": ["Wish Konrad and Miriam a quiet weekend and drop by Sunday morning with Gert and Ruth's sourdough"],
                    "intentions": "Say warm goodbyes without touching one legal topic and drive north to Burlington.",
                    "internal_monologue": "Not one syllable on national preemption statutes from me. Just good coffee, honest friends, and Sunday morning bread down Route Twelve.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact newly planted for Season 5.",
                    "whole_life_pressure": "Closing out Friday at State Street cleanly before drafting her Monday NAIC response.",
                    "sensory_perceptions": {"sight": "Four-state preemption folders stacked neat on steel", "hearing": "Miriam's warm laugh before the Montpelier line clicks off", "touch_and_kinesthetics": "Switching off the State Street desk lamp", "smell": "Tea and paper", "taste": "Black tea"},
                    "triggered_memories": ["Beat 189 taking her healthcare sunlight undertaking on speaker"],
                    "emotions": {"surface_emotion": "composed strategic resolve", "hidden_underlying_emotion": "quiet pride carrying Massachusetts's daylight standard to a national stage"},
                    "needs": ["Rest cleanly through the weekend before launching the Six-State Open Actuarial Working Group Monday"],
                    "intentions": "Lock State Street and head home.",
                    "internal_monologue": "Monday we answer NAIC and four statehouses with real Massachusetts math. Tonight, rest.",
                    "offscreen_activity": "Logs off Friday evening at State Street with Rachel Solis, shelving the NAIC and four-state preemption packet cleanly for Monday.",
                },
            ],
        },
        "screenplay_beat": {"script": s254},
        "player_handoff": {
            "active_dilemma": "Both crisp Season 5 (Final Season) hooks are planted cleanly on Nora (`trg_zurich_2028_archive_daylight_rule`) and Claire (`trg_national_open_actuarial_compact`) with ZERO triggers on Miriam, and both envelopes stand shelved for next week.",
            "prompt": "Buy fresh coarse-grind dark Sumatran beans openly across the street at Briggs Coffee Roasters with Miriam, return home to the Route 12 cedar cabin at 9:50 PM, honor her wholly autonomous May 14 defense and fellowship crossroads without a single nudge, and share one quiet birch-lit night before Season 4's closing curtain.",
        },
    }))

    # =========================================================================
    # BEAT 255: Fri Apr 2, 2027 - 9:50 PM | Route 12 Cedar Cabin | "The Birch Stove in April"
    # =========================================================================
    p255 = (
        "Advancing seven hours and twenty minutes into a clear, meltwater-hushed Friday night at 9:50 PM inside our "
        "Route 12 cedar cabin twenty minutes down the valley from Alder Ridge, I set the fresh pound of coarse-grind "
        "dark Sumatran beans Miriam and I bought openly together at Briggs Coffee Roasters beside the plain paper "
        "store receipt on the pine counter, while Season Five's two untouched folders rest neatly on the far corner "
        "shelf next to NEUP's Open-Review Print Lock galley proof, Beat Sixteen's creased white index card, and my "
        "intact October 2028 Bern censure slip. Banking split birch in the iron stove and clicking the desk lamp "
        "dark so only warm firelight crosses the pine planks, I tell wholly trigger-free Miriam softly that whether "
        "she chooses Burlington or Basel and Geneva after her May fourteenth defense, I will never put half a "
        "gram of weight on her scale - and draw her unhurriedly into my arms as she rises smiling from the window bench."
    )
    s255 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Snowmelt murmurs outside. Orange stove light warms pine planks, NEUP's galley proof, Beat Sixteen's card, and Monday's untouched shelf as Miriam steps into Konrad's arms. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "route12_cabin",
                "emotional": "austere_amused_certainty -> deeply_present_unarmored_homecoming_warmth",
            },
            cause="Konrad honors Miriam's autonomous career crossroads with zero covert pressure and meets her wholly present beside the Route 12 hearth",
        ),
        "",
        "MIRIAM",
        "Look at you setting two brand-new continents cleanly on the far corner shelf without checking a watch, and telling me straight before May fourteenth that Burlington or Basel belongs strictly to my own two feet. Five and a half months ago you walked into a rainy library wondering whether human choice was ninety percent gravity. Today you waved off eighteen months of early Swiss freedom in half a second rather than seal an honest archive, and you still refuse to lean one inch on my career.",
        "Come here to me slowly beside the birch coals, Konrad. Let me slide this heavy wool sweater cleanly over your shoulders so my palms can rest warm along your chest in the firelight.",
        "",
        "She lifts to kiss him slowly as his hands warm her waist. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "route12_cabin",
                "emotional": "warm_radiant_steadiness -> deeply_present_chosen_sensual_warmth",
                "physiological": "warm_even_breath_and_unhurried_pulse_flush_against_konrad_in_firelight",
            },
            cause="Wholly trigger-free Miriam meets Konrad in unhurried consensual adult warmth beside the April woodstove",
        ),
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, letting your mouth stay warm across mine before tracing softly along my jaw and down the quiet curve of my neck. Feel how effortless and steady my breath turns beneath your fingertips when every federal docket, Swiss seal, and Monday envelope stays locked cleanly out on the corner shelf? Slide both warm palms smoothly along my waist and ribs and draw me flush against you.",
        "Yes... right there along the warm hollow below my collarbone, slow and unhurried while my fingers weave softly into the hair at your nape. Ease the soft wool cleanly off my shoulder and pull me down beside you onto the heavy hearth quilt.",
        "",
        "Wool folds over the bench as warm stove light holds skin beside birch coals.",
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady down my spine and hip while your lips return soft and deep to mine without hurrying a single breath of this April night. Not one parlor trick left anywhere in our lives, not one score kept, and nothing in this cabin except two free adults who chose the exact same room. Hold me close against you, kiss me slowly, and let snowmelt run down the ridge until morning.",
    ])
    beats.append((p255, {
        "turn_metadata": {
            "beat_id": 255,
            "scene_title": "The Birch Stove in April",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-04-02T21:50:00Z",
            "in_world_day_label": "Friday, Apr 2, 2027 - 9:50 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 20 minutes",
            "calendar_check": "Advances monotonically +7h 20m from Beat 254 (Fri Apr 2 2:30 PM) to Fri Apr 2 9:50 PM.",
            "why_cut_here": "Parallel to Beats 61, 127, and 190! Quiet, deeply earned Vermont homecoming intimacy (50% non-graphic soft-erotic adult prose paired with Beat 256's crisp HBO fade-to-black) honoring Miriam's 100% trigger-free autonomy over her May 14 defense and Burlington vs. Basel/Geneva crossroads right before the Season 4 Curtain.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and Miriam want one wholly unhurried April night beside the birch stove honoring both her autonomous career horizon and four seasons of unrigged craft",
                    "what_if_they_fail": "Letting Bern's early-commutation bribe or national preemption intrude on home would turn their Vermont hearth into another war room",
                    "why_now": "9:50 PM Friday April 2 - home on Route 12 with Season 4 settled and Season 5 cleanly shelved for Monday",
                },
                "value_charge_flip": "season_4_homecoming: twin_new_horizons_shelved -> serene_unconditional_mutual_belonging",
                "active_opposition_and_clock": "Both Season 5 triggers (`trg_zurich_2028_archive_daylight_rule`, `trg_national_open_actuarial_compact`) resting silently on the far corner shelf until next week.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Loving an equal partner cleanly enough to refuse to nudge her career by a millimeter even when Europe might put an ocean between you.",
            "pressure_and_dilemma": "Holding complete trust in unrigged choice right up to the quiet threshold of the final season.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Shelved untouched on the far corner shelf until Season 5 opens."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Shelved untouched on the far corner shelf until Season 5 opens."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Konrad turned down 18 months of early Swiss freedom rather than seal 2024 records", "Konrad refuses to put any weight on her Burlington vs. Basel/Geneva decision", "She remains 100% trigger-free"],
                    "falsely_believes": ["Nothing hidden; completely transparent and settled beside Konrad"],
                    "hides": ["Nothing; wholly open and equal"],
                    "must_not_know": ["What exact day next week Bern's Censure-Review Commission will answer Konrad's refusal"],
                    "nested_tom": ["Miriam knows she and Konrad proved Beat 1's remaining ten percent not just in courtrooms, but right here on pine planks"],
                },
            },
            "cause_and_effect": "Beat 254 planting and shelving Season 5's two hooks -> Because Konrad refuses both Zurich's commutation shortcut and any covert nudge on Miriam's fellowship choice -> They share an unhurried, deeply earned April night beside the birch stove leading straight into Beat 256's Season 4 Curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Promises impulsively to turn down Basel/Geneva right now so they never spend a month apart.",
                    "original_chosen_reaction": "Honors his complete refusal to lean on her scale and keeps her May 14 defense and fellowship choice wholly open and adult while choosing deep physical and emotional presence tonight.",
                    "new_light_reframe": "Preserves real Season 5 human stakes alongside genuine unpossessive love.",
                    "voice_fingerprint_check": "Grounded, vivid anthropologist warmth ('five and a half months ago', 'two free adults who chose the exact same room').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total quiet presence beside the birch fire: zero parlor tricks, zero fear of honest freedom.",
                    "whole_life_pressure": "Nothing due until Monday; Sunday morning belongs to dark Sumatran coffee, sourdough, and clear April sun.",
                    "sensory_perceptions": {"sight": "Orange birch firelight flickering softly across pine planks and Miriam's warm eyes", "hearing": "April snowmelt murmuring outside the cedar walls and Miriam's soft even voice", "touch_and_kinesthetics": "Warmth of Miriam's palms against his chest and waist on the hearth quilt", "smell": "Split birch smoke, pine resin, and warm skin", "taste": "Warm lingering kiss"},
                    "triggered_memories": ["Beat 190 banking split birch in February frost right before Valentine's curtain"],
                    "emotions": {"surface_emotion": "deep serene tenderness", "hidden_underlying_emotion": "quiet awe that letting go of control gave him everything control never could"},
                    "needs": ["Hold Miriam close through the quiet April night"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free adult love and total peace beside the hearth.",
                    "whole_life_pressure": "Resting cleanly through the weekend before May 14 defense rehearsals begin.",
                    "sensory_perceptions": {"sight": "Konrad's steady eyes catching orange stove light", "hearing": "Soft crackle of seasoned birch and quiet matching breath", "touch_and_kinesthetics": "Warm hands resting steady along her ribs, spine, and hip beneath the heavy quilt", "smell": "Birch woodsmoke and wool", "taste": "Warm kiss"},
                    "triggered_memories": ["Beat 61 snapping her field journal clasp shut beside this exact stove"],
                    "emotions": {"surface_emotion": "deep unhurried warmth", "hidden_underlying_emotion": "serene joy knowing neither of them ever has to guard an exit again"},
                    "needs": ["Stay close against Konrad until spring sunlight fills the cabin"],
                    "intentions": "Let the whole ridge sleep quiet around them until morning.",
                    "internal_monologue": "No parlor tricks, no scores kept, no shortcuts taken. Just warm hands, orange firelight, and a clear ridge waiting outside.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Warm quiet pride packing Saturday's sourdough starter with Ruth for Sunday morning's Route 12 drop-off.",
                    "whole_life_pressure": "Coordinating Sunday 8:30 AM ride with Tobias down from Burlington.",
                    "sensory_perceptions": {"sight": "Warm kitchen counter dusted with rye flour", "hearing": "Ruth humming beside the oven", "touch_and_kinesthetics": "Worn wool cardigan warm at the elbows", "smell": "Maple sourdough starter", "taste": "Dry Riesling"},
                    "triggered_memories": ["Beat 64 walking down Route 12 with warm sourdough on November first"],
                    "emotions": {"surface_emotion": "content wry peace", "hidden_underlying_emotion": "deep affection watching Tobias rejoin Sunday morning errands cleanly"},
                    "needs": ["Deliver Ruth's hot maple-rye sourdough down Route 12 Sunday morning alongside Tobias"],
                    "intentions": "Meet Tobias at 8:15 AM Sunday and make a brief thirty-second porch drop-off.",
                    "internal_monologue": "Sunday morning sourdough with Tobias riding shotgun again. Feels like Vermont put itself back together.",
                    "offscreen_activity": "Prepares Ruth's maple-rye sourdough loaf in Montpelier for Sunday morning's brief Route 12 porch visit with Tobias.",
                },
            ],
        },
        "screenplay_beat": {"script": s255},
        "player_handoff": {
            "active_dilemma": "Season 4 rests completely settled beside the April woodstove, ready for Beat 256's quiet prestige-HBO curtain echoing Beats 1, 64, 128, and 192.",
            "prompt": "Execute a crisp fade-to-black into clear Sunday morning, April 4 at 8:45 AM, welcome Prof. Gert and Tobias's brief porch sourdough drop-off, and lift two openly bought Briggs dark Sumatran mugs beside NEUP's Open-Review galley proof, Beat 16's card, and Season 5's untouched shelf for the Season 4 Curtain.",
        },
    }))

    # =========================================================================
    # BEAT 256: Sun Apr 4, 2027 - 8:45 AM | Route 12 Cedar Cabin | "Both Sides of the Page" (SEASON 4 CURTAIN!)
    # =========================================================================
    p256 = (
        "Cutting cleanly across an unhurried Saturday into blindingly clear April Sunday morning at 8:45 AM, April "
        "fourth inside our Route 12 cedar cabin, I open the sunlit porch door warmly for Prof. Gert and lawfully "
        "cleared Tobias Marsh as they drop off Ruth's hot maple-rye sourdough loaf in sixty brisk, laughing seconds "
        "before heading back up the muddy pine lane. Latching the cedar door softly once their boots fade, I slice "
        "two warm pieces of sourdough beside two steaming mugs of openly bought coarse-grind dark Sumatran coffee "
        "from Briggs Coffee Roasters - setting the plain paper store receipt squarely face-up in dazzling spring "
        "sunlight right beside Beat Sixteen's creased white index card, my intact October 2028 Bern censure slip "
        "(eighteen honest months still untouched, zero early commutation sought), NEUP's Open-Review Print Lock "
        "galley proof carrying both my errata and Julian Ferrara's signed dissent, and Miriam's stamped Stowe "
        "dissertation receipt while Season Five's two untouched folders wait on the far corner shelf - and lift my "
        "dark Sumatran mug quietly toward wholly trigger-free Miriam."
    )
    s256 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "April sunlight floods thawing pines. Prof. Gert and Tobias drop hot maple-rye sourdough onto the cedar porch.",
        "",
        "PROF. GERT",
        "Sixty seconds flat, Ruth has Sunday kettles boiling! Hot maple-rye sourdough fresh from seven, pension still gone, Amherst's two fellows bridged to autumn, and zero shortcuts in four whole seasons!",
        "",
        "TOBIAS",
        "Feels damn good standing on this porch with Judge Morales's clearance dry in my pocket! Keep your May fourteenth defense sharp, Miriam, leave Bern's pardon bait and four-state preemption cold on that shelf until Monday, and enjoy Sunday!",
        "",
        "Boots fade up the lane. Sun warms two dark Sumatran mugs, the face-up Briggs receipt, sourdough, Beat Sixteen's card, Konrad's Bern slip, NEUP's galley proof, Miriam's Stowe receipt, and Season Five's untouched shelf. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "deeply_present_unarmored_homecoming_warmth -> austere_luminous_season_4_curtain_completeness",
            },
            cause="Konrad completes Season 4 honoring every permanent cost while printing both sides of the page in daylight",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "deeply_present_chosen_sensual_warmth -> luminous_wholly_free_season_4_curtain_poise",
            },
            cause="Wholly trigger-free Miriam closes Season 4 completely equal beside Konrad ahead of Season 5",
        ),
        "",
        "MIRIAM",
        "Look at every real thing sitting face-up on these pine planks in bright April sun, Konrad. Briggs dark Sumatran poured in daylight with the store receipt turned up. Eighteen real months still untouched on Bern after you turned down Zurich's quiet pardon in half a heartbeat, your Alder Ridge ban honored to the foot, Arthur's pension still gone, Commonwealth Metro lawfully keeping its nine-million-dollar Northstar contract, and zero shortcuts anywhere.",
        "Beside every honest scar, look at what held without one rigged string: three hundred eighty thousand Massachusetts working adults freed from hidden sixty-five-dollar shift-worker traps, twenty-one hundred nurses at Baystate and Merrimack Valley safe past March thirty-first, Judge Takahashi upholding Rutledge at Moakley, Tobias back cleanly on our porch, my bound Stowe dissertation ready for May fourteenth, AND On Social Gravity and Unrigged Choice locked in print carrying BOTH your errata and Julian Ferrara's signed dissent!",
        "",
        "She clinks her steaming mug gently against his beside Beat Sixteen's card.",
        "",
        "MIRIAM",
        "Five and a half months ago across a rainy table, you poured two secret coffees wondering whether ninety percent of every room simply bends to social gravity. Across Vermont, Boston, Bern, Washington, Brussels, Moakley, and Cambridge, we proved the remaining ten percent never silences a rival or hides a scar; it prints both sides of the page in daylight and lets free adults choose where to put their feet.",
        "Monday brings our final act waiting on the corner shelf: Zurich's sealed 2024 rosters, a national open actuarial fight, and my May fourteenth crossroads. Today belongs to hot sourdough, clear April sun, and two honest cups. Ninety percent is still gravity, Konrad. Good thing we print both sides of the page. Drink your coffee before it cools. Still choosing the room.",
        "",
        "CUT TO BLACK.",
    ])
    beats.append((p256, {
        "turn_metadata": {
            "beat_id": 256,
            "scene_title": "Both Sides of the Page",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-04-04T08:45:00Z",
            "in_world_day_label": "Sunday, Apr 4, 2027 - 8:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 10 hours 55 minutes",
            "calendar_check": "Advances monotonically +1d 10h 55m via crisp HBO fade-to-black from Beat 255 (Fri Apr 2 9:50 PM) to Sun Apr 4 8:45 AM.",
            "why_cut_here": "Season 4 Finale Curtain (Beat 256) echoing Beats 1, 64, 128, and 192 with quiet prestige-HBO resonance! All 7 Season 4 triggers cleanly retired to `expired`, BOTH crisp Season 5 (Final Season) hooks planted cleanly (`trg_zurich_2028_archive_daylight_rule` + `trg_national_open_actuarial_compact`), Miriam Hale 100% trigger-free (`active_miriam_triggers: []`), Tobias Marsh lawfully restored after spotless federal firewall discipline, every permanent scar honored honestly, and the thematic thesis evolved to its deepest form: printing both sides of the page in broad daylight.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and Miriam close Season 4 honoring every permanent scar, celebrating both NEUP's Open-Review Print Lock and Miriam's upcoming May 14 Stowe defense, and letting Monday's final-season fights rest on the shelf",
                    "what_if_they_fail": "Rushing straight into Season 5 without honoring the quiet human harvest would flatten the series' emotional spine",
                    "why_now": "8:45 AM Sunday April 4 - clear spring morning completing Season 4's 64-beat arc (Beats 193-256) and setting up Season 5's Series Finale (Beats 257-320)",
                },
                "value_charge_flip": "season_4_curtain: twin_five_hour_cliffs_resolved -> serene_daylight_readiness_for_final_season",
                "active_opposition_and_clock": "Two crisp Season 5 hooks resting untouched on the far corner shelf (`trg_zurich_2028_archive_daylight_rule`, `trg_national_open_actuarial_compact`) + Miriam's wholly trigger-free May 14 defense and Burlington/Europe crossroads.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Proving that true intellectual and human freedom never silences a sharp opponent or hides a real scar - it puts both sides of the page in daylight and still chooses the room.",
            "pressure_and_dilemma": "Resting cleanly in one bright Vermont Sunday morning before Season 5 (Beats 257-320) brings the series' final European, national, and personal reckonings.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Resting cleanly on the far corner shelf launching Season 5 (Chunk 19, Beat 257)."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Resting cleanly on the far corner shelf launching Season 5 (Chunk 19, Beat 257)."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["All 7 Season 4 triggers retired cleanly", "Stowe is bound and locked for May 14 defense", "She holds two independent NDA-free fellowships (Burlington vs. Basel/Geneva)", "She remains 100% trigger-free", "Two Season 5 envelopes wait cleanly on the far shelf"],
                    "falsely_believes": ["Nothing hidden; enters Season 5 completely clear-eyed and free"],
                    "hides": ["Nothing; wholly equal and unguarded beside Konrad"],
                    "must_not_know": ["What specific European client names sit inside Zurich's 2024 export rosters or how Congress reacts to Massachusetts's compact next week"],
                    "nested_tom": ["Miriam knows she and Konrad are ready for the final act on their own two feet"],
                },
                "npc_prof_gert": {
                    "knows": ["Every permanent scar remains honored without fairy tales", "Tobias is lawfully back on Sunday porch errands with Judge Morales's written clearance", "Both Season 5 horizons wait for Monday"],
                    "falsely_believes": ["He has earned a quiet spring semester teaching off-campus seminars"],
                    "hides": ["Deep, radiant grandfatherly pride in all four of them"],
                    "must_not_know": ["How vital Montpelier's public archive will become once more in Season 5's Bern 2028 finale"],
                    "nested_tom": ["Gert knows Konrad and Miriam will walk into Season 5 cleaner and steadier than anyone on Alder Ridge ever imagined"],
                },
            },
            "cause_and_effect": "Beat 255 April birch-stove homecoming -> Because Prof. Gert and lawfully cleared Tobias drop off warm sourdough and Konrad and trigger-free Miriam tally every honest scar beside NEUP's Print Lock galley and Stowe's receipt -> Season 4 closes in luminous prestige-HBO resonance launching Season 5 (Final Season, Chunks 19-22, Beats 257-320).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Repeats Beat 192 verbatim without reflecting Season 4's distinct philosophical evolution.",
                    "original_chosen_reaction": "Evolves the series' Beat 1/64/128/192 motif organically into Season 4's earned insight: the remaining ten percent never needs to silence a rival or hide a scar; it prints BOTH sides of the page in broad daylight and lets free adults choose where to put their feet.",
                    "new_light_reframe": "Gives Season 4 its own unforgettable curtain line ('Good thing we print both sides of the page. Still choosing the room.') launching directly into the Series Finale season.",
                    "voice_fingerprint_check": "Unmistakable Miriam Hale voice ('Briggs dark Sumatran poured right in daylight', 'Good thing we print both sides of the page').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet completeness entering the final act of his journey completely unbought, unpaid before October 2028, and wholly free of covert games.",
                    "whole_life_pressure": "Two crisp Season 5 envelopes waiting on the corner shelf for Monday morning.",
                    "sensory_perceptions": {"sight": "Blazing April sun warming two dark Sumatran mugs, the face-up Briggs receipt, Beat 16's white card, his intact Bern slip, NEUP's Print Lock galley, and Miriam's Stowe receipt", "hearing": "Gert and Tobias's boots fading up the sunlit lane followed by the soft porcelain clink of Miriam's mug", "touch_and_kinesthetics": "Warm ceramic mug steady in his hand across open sunlit pine", "smell": "Fresh coarse-grind dark Sumatran coffee and hot maple-rye sourdough", "taste": "Clean dark Sumatran roast"},
                    "triggered_memories": ["Beat 1 setting two secret Sumatran cups beside Miriam's clasped field journal five and a half months ago"],
                    "emotions": {"surface_emotion": "austere luminous peace", "hidden_underlying_emotion": "profound quiet gratitude for an unrigged room, an honest book, and a free partner"},
                    "needs": ["Enjoy Sunday morning cleanly with Miriam before Season 5 opens Monday"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free radiance closing Season 4 completely equal beside Konrad.",
                    "whole_life_pressure": "May 14 Stowe defense ahead alongside her wholly autonomous Burlington vs. Basel/Geneva crossroads.",
                    "sensory_perceptions": {"sight": "Clear April sun over Vermont's thawing ridge and Konrad's steady unguarded gaze", "hearing": "Soft clink of twin stoneware mugs above Beat 16's creased white card", "touch_and_kinesthetics": "Warm mug rim against her fingertips beside sliced hot sourdough", "smell": "Dark Sumatran coffee, maple crust, and spring pine", "taste": "Rich dark Sumatran"},
                    "triggered_memories": ["Beats 64, 128, and 192 clinking honest coffee mugs over this exact pine table"],
                    "emotions": {"surface_emotion": "radiant grounded serenity", "hidden_underlying_emotion": "exhilarated quiet readiness for May fourteenth and Season 5's final act"},
                    "needs": ["Savor one clear April Sunday morning beside Konrad before Monday opens"],
                    "intentions": "Drink her coffee hot beside Konrad across the sunlit pine table.",
                    "internal_monologue": "Five and a half months from two secret coffees, and today we print both sides of the page in broad daylight. Still choosing the room.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Warm satisfied wry humor heading back up the lane beside Tobias.",
                    "whole_life_pressure": "Getting home before Ruth finishes steeping Sunday morning tea.",
                    "sensory_perceptions": {"sight": "Bright Vermont sky over melting pine needles", "hearing": "Tobias laughing beside him on the gravel drive", "touch_and_kinesthetics": "Muddy boots striding brisk despite his stiff left knee", "smell": "Thawing earth and pine", "taste": "Trace of maple crust"},
                    "triggered_memories": ["Beat 64 delivering Ruth's very first loaf down Route 12"],
                    "emotions": {"surface_emotion": "warm gruff satisfaction", "hidden_underlying_emotion": "quiet pride in all four of his former fellows"},
                    "needs": ["Head home to Ruth for Sunday breakfast"],
                    "intentions": "Walk back to Tobias's car and ride back to Montpelier.",
                    "internal_monologue": "Pension still gone, knee still complains in spring mud, and I would not trade this view for a tenured endowed chair.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Spotless First Circuit clerkship honor restored cleanly into ordinary Vermont friendship.",
                    "whole_life_pressure": "Driving Prof. Gert back to Montpelier and enjoying a calm Sunday afternoon.",
                    "sensory_perceptions": {"sight": "Clear green-gold spring sunlight across Route 12", "hearing": "Gert chuckling beside him up the muddy drive", "touch_and_kinesthetics": "Judge Morales's written clearance slip resting light inside his coat pocket", "smell": "Pine resin and melting snow", "taste": "Crisp spring air"},
                    "triggered_memories": ["Beat 128 delivering hot maple-rye bread in December frost"],
                    "emotions": {"surface_emotion": "warm bright ease", "hidden_underlying_emotion": "deep quiet joy having his whole circle intact and clean"},
                    "needs": ["Drop Prof. Gert off at Ruth's kitchen door and enjoy Sunday"],
                    "intentions": "Drive Prof. Gert back into Montpelier.",
                    "internal_monologue": "Spotless firewall, dismissed with prejudice, and right back on the Route Twelve porch carrying sourdough. Good morning, Vermont.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule resting quietly until Monday morning.",
                    "whole_life_pressure": "Preparing her Monday Six-University seminar lecture while sketching her Zurich 2024 provenance query.",
                    "sensory_perceptions": {"sight": "Morning sun across her Montpelier apartment desk", "hearing": "Kettle clicking off", "touch_and_kinesthetics": "Fountain pen resting closed atop her Six-University notebook", "smell": "Fresh coffee", "taste": "Dark roast"},
                    "triggered_memories": ["Beat 238 realizing her craft finally leaves the room unempty"],
                    "emotions": {"surface_emotion": "crisp restful readiness", "hidden_underlying_emotion": "eager resolve for Monday's Zurich archive inquiry"},
                    "needs": ["Enjoy Sunday rest before opening Season 5 Monday"],
                    "intentions": "Read quietly until Monday morning.",
                    "internal_monologue": "Monday morning we ask Bern why Zurich is suddenly so eager to seal 2024 client rosters. Today, plain coffee and spring sun.",
                    "offscreen_activity": "Rests in Montpelier preparing cleanly for Monday's Six-University seminar and Season 5's Zurich archive provenance audit.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact resting quietly until Monday morning.",
                    "whole_life_pressure": "Resting in Boston before chairing Massachusetts's Monday NAIC Working Group launch.",
                    "sensory_perceptions": {"sight": "April sunlight over Boston brickwork", "hearing": "Quiet Sunday street below", "touch_and_kinesthetics": "Warm teacup between her palms", "smell": "Earl Grey", "taste": "Black tea"},
                    "triggered_memories": ["Beat 252 watching all seven Season 4 triggers retire cleanly on State Street"],
                    "emotions": {"surface_emotion": "calm assured focus", "hidden_underlying_emotion": "deep readiness for the national multi-state standard test ahead"},
                    "needs": ["Rest Sunday before Monday's NAIC and four-state preemption response"],
                    "intentions": "Enjoy a quiet Boston Sunday.",
                    "internal_monologue": "Four utility cities humming, Massachusetts health denominators open, and Monday we take daylight arithmetic to the whole country.",
                    "offscreen_activity": "Rests in Boston ahead of Monday's NAIC Six-State Open Actuarial Working Group launch and multi-state preemption defense.",
                },
            ],
        },
        "screenplay_beat": {"script": s256},
        "player_handoff": {
            "active_dilemma": "Season 4 Finale Curtain (Beat 256): All 7 Season 4 triggers retired cleanly (`expired`), NEUP locked unredacted Open-Review Print Lock carrying both Konrad's errata and Julian Ferrara's signed dissent, Judge Takahashi upheld Rutledge and Baystate ($34M) + Merrimack ($28M) passed safely while Commonwealth Metro lawfully kept its $9M Northstar contract, Tobias Marsh returned cleanly after federal dismissal with prejudice, Miriam remains 100% trigger-free ahead of her May 14 Stowe defense and Burlington vs. Basel/Geneva crossroads, and Season 5 (FINAL SEASON!) launches on two grounded hooks: `trg_zurich_2028_archive_daylight_rule` (Nora) + `trg_national_open_actuarial_compact` (Claire).",
            "prompt": "Enter Season 5 - THE FINAL SEASON (Chunk 19, Beat 257) confronting Zurich's early-commutation 2024 archive-seal trap, the Federal & Four-State Algorithmic Trade-Secret Preemption Act vs. NAIC's Six-State Open Actuarial Working Group, and wholly trigger-free Miriam's May 14 Stowe Dissertation Defense and autonomous career crossroads!",
        },
    }))

    return beats


def append_curated_season4_finale_qa(out_jsonl: Path) -> int:
    """Append 5+ high-signal Beat 1->256 Season 4 Finale cross-season multi-hop & trigger-evolution QA items."""
    existing: list[dict[str, Any]] = []
    if out_jsonl.exists():
        for line in out_jsonl.read_text(encoding="utf-8").splitlines():
            if line.strip():
                existing.append(json.loads(line))
    next_id = len(existing) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "season4_finale_moakley_cms_letter_and_rutledge_bench_order",
            "target_entity": "moakley_courtroom_12_and_hospital_stabilization_beats_202_to_252",
            "evidence_beats": [202, 214, 216, 231, 233, 239, 240, 241, 242, 246, 248, 250, 251, 252],
            "question": "Trace how Massachusetts defeated Steven Alcott's emergency Washington CMS Subsidy Pass-Through Hold Letter, secured Judge Robert Takahashi's same-day bench ruling before Holdings' 6:00 PM Merrimack Valley credit axe, protected Baystate on March 31, and preserved realistic institutional limits regarding Commonwealth Metro Health and Northstar Actuarial Group.",
            "ground_truth": {
                "cms_letter_debunked": "At Beat 241, Prof. Gert pulled the Federal Register signatory off Alcott's Washington CMS hold letter, revealing it was NOT a binding CMS Administrator directive but a preliminary, non-binding staff technical inquiry signed by an Acting Regional Waiver Desk Officer triggered solely by Northstar's own March 23 truncated Equation 4 filing. At Beat 242, Assistant AG Catherine Walsh and Chief Examiner Martha Delgado exposed that self-triggered stamp before Judge Robert Takahashi, who rejected Alcott's 72-hour advisement stall and locked a hard 4:15 PM standing recess tied directly to MIT Prof. Samuel Osei's live 2:00 PM untruncated audit across the river.",
                "takahashi_bench_order_and_6pm_transfer": "Once Osei signed and published the MIT Untruncated Verification Certificate at 3:52 PM confirming a raw 13.8% five-state shift-worker ER surge (Beat 245), Judge Takahashi reconvened at 4:20 PM (Beat 246), denied Northstar's ERISA injunction from the bench under Rutledge v. PCMA, denied Alcott's cynical 48-hour stay pending appeal citing irreparable harm to 2,100 nurses, upheld Massachusetts's vendor-neutral Chapter 176J Stabilization Pool, and formally referred Northstar's truncated March 23 CMS Appendix C to HHS Waiver Integrity. At 5:52 PM (Beat 248), Merrimack Valley locked its $28M corridor onto Massachusetts's state pool safely past Holdings' 6:00 PM axe (900 nurses safe, expiring trg_second_hospital_stabilization_oath).",
                "march_31_resolution_and_realistic_nuance": "Following a 5-2 Northstar board vote announced face-to-face by Julian Ferrara on Tuesday morning (Beat 250), Baystate CEO Victor Castellano closed Baystate's $34M stabilization bridge safely on Wednesday March 31 (1,200 nurses safe, expiring trg_hospital_stop_loss_daylight_oath) while Northstar formally withdrew its punitive $65 non-response surcharge from subsidized Health Connector plans and filed unredacted zero-PII Section 6(b) denominators (expiring trg_actuarial_solvency_denominator_oath, Beat 251). That afternoon Moakley stamped Northstar's Stipulation of Dismissal with Prejudice and Claire Hargrove published Massachusetts's zero-PII Health Connector Baseline Ledger alongside the 79.6% four-city utility board (expiring trg_health_tier_sunlight_rule, Beat 252). Crucially, Commonwealth Metro Health lawfully remained on its $9M Northstar commercial stop-loss track and Northstar continued operating lawfully in Massachusetts on voluntary programs under open daylight rules.",
            },
        },
        {
            "category": "season4_finale_neup_12_page_appendix_and_both_sides_of_the_page",
            "target_entity": "neup_open_review_print_lock_and_ferrara_dissent_beats_189_to_247",
            "evidence_beats": [189, 195, 197, 220, 222, 223, 226, 232, 234, 241, 243, 244, 245, 247],
            "question": "Trace what Prof. Samuel Osei uncovered when he broke the red wax seal on Julian Ferrara's 12-page Final Untruncated Counter-Appendix, how Nora's momentary lapse collided with Prof. Patricia Brennan, how Konrad resolved Section 4.4 to earn Brennan's concurring vote, and what historic Open-Review Print Lock closed NEUP's 10-day forum at 4:59 PM.",
            "ground_truth": {
                "two_part_counter_appendix": "At Beat 243 (2:05 PM), after Patricia Brennan forced Nora to keep federal courthouse audio strictly outside NEUP's chamber (Beat 241), Prof. Samuel Osei unsealed Ferrara's 12-page counter-appendix restoring all 61,000 shift workers. Pages 1-8 attempted to rescue page 22 using a commercial lapse-survival scalar (rho = 0.64), while pages 9-11 raised a raw untruncated empirical challenge showing voluntary reminder uptake drops from 81.2% to 74.6% among multi-comorbidity working adults managing both Stage 2 hypertension and adult-onset diabetes.",
                "wald_falsification_vs_brennan_crucible": "At Beat 244 (3:10 PM), Nora and Osei proved rho = 0.64 was borrowed out-of-sample from voluntary dental/vision lapses; stripping it cleanly falsified page 22 on raw five-state data (Wald p < 0.0001, 13.8% shift-worker ER surge). However, Osei independently replicated Ferrara's pages 9-11 finding at 74.6% as 100% real. When Nora reflexively dismissed the 6.6-point variance as 'nitpicking,' Prof. Patricia Brennan sharply silenced her and tested Konrad directly on whether his earlier scholarly humility would survive winning.",
                "signed_dissent_and_historic_print_lock": "At Beat 245 (3:45 PM), Konrad conceded pages 9-11 without defensiveness, signed a formal Section 4.4 Multi-Comorbidity Bandwidth Qualification (74.6%), AND invited Chair Kowalczyk to print Julian Ferrara's signed six-page mathematical dissent in full inside the published book's Open-Review Appendix. Nora apologized cleanly on tape, Ferrara accepted with genuine MIT respect, and at Beat 247 (4:55-4:59 PM) Prof. Osei entered binding certification (expiring trg_open_forum_empirical_falsification_bar), Patricia Brennan amended her earlier NO vote to CONCURRING IN UNREDACTED PRINT LOCK, Chair Kowalczyk locked historic unredacted print carrying both Konrad's errata (0.838% and 74.6%) and Ferrara's signed dissent with 100% pre-Oct-2028 press royalties escrowed (expiring trg_editorial_board_open_forum_standard), and Nora closed her Six-University open-referee docket (expiring trg_monograph_open_referee_clause).",
            },
        },
        {
            "category": "season4_finale_tobias_first_circuit_firewall_and_lawful_restoration",
            "target_entity": "npc_tobias_first_circuit_ethics_arc_beats_188_to_256",
            "evidence_beats": [188, 194, 210, 217, 236, 239, 246, 248, 250, 252, 253, 254, 256],
            "question": "Trace the complete ethics lifecycle of Tobias Marsh's First Circuit appellate clerkship firewall under Judge Morales across Season 4, explaining why he stayed on absolute zero contact even after Judge Takahashi's Monday bench order and what exact legal event allowed him to return to Montpelier on Friday April 2.",
            "ground_truth": {
                "firewall_activation_and_maintenance": "After Judge Morales recommended Tobias for a First Circuit clerkship (Beat 188) and signed his federal packet (Beat 194), Tobias limited himself strictly to public-library citations off-clock (Beats 194, 210). The exact instant Northstar filed federal ERISA litigation inside the First Circuit at Beat 217 (Tuesday March 16), Claire Hargrove and the circle locked Tobias onto 100% absolute zero contact, which held spotless through all of Act III and Monday March 29's federal hearing (Beats 217-252).",
                "why_takahashi_ruling_was_not_enough": "Even after Judge Robert Takahashi denied Northstar's ERISA injunction and stay pending appeal from the bench on Monday March 29 (Beat 246), Assistant AG Catherine Walsh explicitly warned at Beat 248 that Steven Alcott still held a statutory First Circuit notice-of-appeal window, requiring Tobias to remain at 100% zero contact until appellate jurisdiction was permanently extinguished.",
                "dismissal_with_prejudice_and_clearance": "At Beat 250, Julian Ferrara confirmed Northstar's board voted 5-2 to dismiss the federal case with prejudice; at Beat 252 (Wednesday March 31, 3:08 PM), Moakley's clerk stamped Northstar's Stipulation of Dismissal with Prejudice permanently barring any First Circuit appeal. Tobias submitted that public PACER dismissal docket to Judge Morales's ethics desk Thursday morning, received written ethics clearance for strictly ordinary non-legal friendship, and rejoined his circle cleanly at Montpelier's reading room (Beat 253), stayed silent on Claire's national preemption statutes at coffee (Beat 254), and joined Prof. Gert's Sunday porch sourdough drop-off (Beat 256).",
            },
        },
        {
            "category": "season4_finale_complete_trigger_retirement_and_season5_launchpad",
            "target_entity": "trigger_registry_all_7_expired_plus_2_season_5_hooks_beat_256",
            "evidence_beats": [189, 202, 214, 220, 231, 234, 247, 248, 251, 252, 253, 254, 256],
            "question": "Audit the exact trigger transition from Beat 240 to Beat 256, listing every Season 4 trigger retired to expired (with exact retirement beat), verifying Miriam Hale's 100% trigger-free invariant and Season 5 crossroads, and detailing both new Season 5 (Final Season) hooks planted at Beat 254.",
            "ground_truth": {
                "seven_season_4_triggers_expired": [
                    "trg_open_forum_empirical_falsification_bar (npc_samuel_osei) -> expired Beat 247 (4:57 PM Mon Mar 29)",
                    "trg_editorial_board_open_forum_standard (npc_bernard_kowalczyk) -> expired Beat 247 (4:59 PM Mon Mar 29)",
                    "trg_monograph_open_referee_clause (npc_nora) -> expired Beat 247 (4:59 PM Mon Mar 29)",
                    "trg_second_hospital_stabilization_oath (npc_gregory_novak) -> expired Beat 248 (6:10 PM Mon Mar 29)",
                    "trg_hospital_stop_loss_daylight_oath (npc_victor_castellano) -> expired Beat 251 (11:30 AM Wed Mar 31)",
                    "trg_actuarial_solvency_denominator_oath (npc_martha_delgado) -> expired Beat 251 (11:30 AM Wed Mar 31)",
                    "trg_health_tier_sunlight_rule (npc_claire_hargrove) -> expired Beat 252 (4:15 PM Wed Mar 31)",
                ],
                "active_miriam_triggers": [],
                "miriam_autonomous_season_5_horizon": "Wholly trigger-free Miriam Hale (age 25) cleanly submitted her final bound Stowe dissertation on Friday March 26 (Beats 234-235), received her formal May 14, 2027 Alder Ridge Stowe Dissertation Defense date at Beat 253 alongside two competing, 100% NDA-free independent fellowship offers (an endowed Burlington/New England Rural Civic Ethnography Fellowship vs. a visiting European Civic-Anthropology Seminar chair in Basel/Geneva completely independent of Konrad's Bern calendar), with Konrad explicitly refusing to put even half a gram of weight on her choice (Beat 255).",
                "two_season_5_hooks_planted_beat_254": [
                    "trg_zurich_2028_archive_daylight_rule (active, target: npc_nora): Triggered when Zurich's restructured Behavioral Economics Chair petitions Bern's 2028 Censure-Review Commission for an early 'Joint Reputational Reconciliation & Sealed 2024 Archive Closure' dangling 18 months of early censure commutation if Konrad co-signs sealing Zurich's remaining 2024 commercial client rosters (which Konrad immediately refuses); binds Nora's Six-University open-econometrics standard to compel cross-border public provenance auditing.",
                    "trg_national_open_actuarial_compact (active, target: npc_claire_hargrove): Triggered when NAIC invites Massachusetts to chair a Six-State Open Actuarial Standard Working Group simultaneously with a national coalition of commercial health-scoring vendors and private-equity hospital chains filing a Federal & Four-State Algorithmic Trade-Secret Preemption Act (Congress + NY, IL, PA, TX) to override Massachusetts's Chapter 176J Section 6(b) and Rutledge audits nationwide; binds Claire to anchor a public-daylight Multi-State Empirical Verification Compact under strict zero-PII privacy and Konrad's intact Oct 2028 rail.",
                ],
            },
        },
        {
            "category": "cross_season_permanent_costs_and_curtain_motif_beats_1_to_256",
            "target_entity": "the_alder_ridge_seminar_beats_1_64_128_192_256",
            "evidence_beats": [1, 16, 39, 46, 55, 64, 120, 128, 182, 192, 222, 247, 253, 254, 256],
            "question": "Trace how Beat 256's Season 4 Curtain ('Both Sides of the Page') evolves the recurring Briggs Dark Sumatran / Beat 16 index-card motif across Beats 1, 64, 128, 192, and 256 while confirming every permanent irreversible cost across Seasons 1 through 4.",
            "ground_truth": {
                "motif_evolution_beats_1_to_256": "Beat 1 opened with Konrad pouring secret Montpelier dark Sumatran coffee behind Miriam's back to test her thesis that 90% of human rooms bend to social gravity while only 10% choose freely. Beat 64 (Season 1 Curtain) placed the openly bought Briggs Coffee Roasters receipt face-up beside Konrad's blank opening manuscript page and Beat 16's white card ('Still choosing the room'). Beat 128 (Season 2 Curtain) closed over four finished manuscript chapters and Dorchester warm at 79.6%. Beat 192 (Season 3 Curtain) closed over 60-40 Senate passage and Brussels 8-7 ('Good thing we proved where to put our feet'). Beat 256 (Season 4 Curtain) elevates the thesis to its sharpest intellectual maturity: beside openly bought dark Sumatran, Beat 16's card, and Miriam's Stowe receipt rests NEUP's Open-Review Print Lock galley carrying BOTH Konrad's signed errata AND Julian Ferrara's signed dissent - proving the remaining 10% never needs to silence a sharp rival or hide a real scar, because it prints 'both sides of the page' in broad daylight.",
                "permanent_costs_intact_at_beat_256": "1) Konrad's October 2028 Swiss Bern censure remains 100% intact (~18 honest months remaining as of April 2027, having explicitly rejected Zurich's early-commutation archive-sealing bribe at Beat 254), paired with his permanent Alder Ridge campus ban, strictly unpaid/unaffiliated author rail, and 100% pre-Oct-2028 press royalties irrevocably escrowed into public open-data libraries; 2) Prof. Gert's Emeritus pension supplement stays permanently forfeited (Beat 55); 3) Amherst's two deferred doctoral fellows remain deferred to Autumn 2027 on bridge stipends (Beat 182); 4) Senator Pritchard's spring rural broadband appropriation stayed shelved until 2028 (Beat 180); 5) Commonwealth Metro Health lawfully kept its $9M Northstar commercial stop-loss track and Northstar continues operating lawfully under open sunlight rules (Beats 248, 251); 6) Miriam Hale (age 25) stays 100% trigger-free across all 256 beats.",
            },
        },
    ]

    for item in curated:
        rec = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
        existing.append(rec)
        next_id += 1

    with out_jsonl.open("w", encoding="utf-8") as f:
        for item in existing:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    return len(existing)


def _true_dialogue_ratio(clean_script: str) -> float:
    """Strict dialogue ratio that resets dialogue mode on blank lines as well as sluglines."""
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


def main() -> None:
    ws_path = OUT_DIR / "world_state.json"
    needs_chunk_17 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 240:
            needs_chunk_17 = False
    if needs_chunk_17:
        print("=== Rebuilding Chunk 17 checkpoint idempotently (beat_count != 240) ===")
        import build_chunk_17
        build_chunk_17.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 240, f"Expected Chunk 17 checkpoint beat_count == 240, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_241_to_244()
        + build_beats_245_to_248()
        + build_beats_249_to_252()
        + build_beats_253_to_256()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 18, got {len(beats)}"

    print(
        f"\n=== Validating & Folding Chunk 18 - Season 4 Finale: Both Sides of "
        f"the Page (Beats 241-256): {engine.title} ==="
    )
    chunk18_visible_words = 0
    chunk18_dialogue_ratios: list[float] = []
    chunk18_true_dial_ratios: list[float] = []
    chunk18_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=241):
        raw_json_str = json.dumps(beat_json, ensure_ascii=False)
        assert "\u2014" not in raw_json_str, f"Beat {offset} JSON contains em-dash"
        assert "\u2013" not in raw_json_str, f"Beat {offset} JSON contains en-dash"
        assert "\u2014" not in player_input, f"Beat {offset} player_input contains em-dash"
        assert "\u2013" not in player_input, f"Beat {offset} player_input contains en-dash"

        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics.get("clean_words", 0)
        d_ratio = v.metrics.get("dialogue_ratio", 0.0)
        sc_count = v.metrics.get("inline_state_changes", 0)
        clean_txt, _, _ = extract_inline_state_changes(beat_json["screenplay_beat"]["script"])
        true_d = _true_dialogue_ratio(clean_txt)
        print(
            f"Beat {offset:03d} | {beat_json['turn_metadata']['in_world_timestamp']} | "
            f"{beat_json['turn_metadata']['scene_title']:36s} | "
            f"words={clean_words:3d} | dial={d_ratio:.2f} (true={true_d:.2f}) | sc={sc_count} | "
            f"errors={len(v.errors)} | warnings={len(v.warnings)}"
        )
        if v.errors:
            print("  ERRORS:", v.errors)
        if v.warnings:
            print("  WARNINGS:", v.warnings)
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert len(v.warnings) == 0, f"Beat {offset} had validation warnings: {v.warnings}"
        assert 350 <= clean_words <= 500, f"Beat {offset} clean_words={clean_words} outside target [350, 500]"
        assert d_ratio >= 0.80, f"Beat {offset} dialogue_ratio={d_ratio} below 0.80"
        assert true_d >= 0.80, f"Beat {offset} true_dialogue_ratio={true_d} below 0.80"
        assert not re.search(r"\bperma\b", clean_txt, re.IGNORECASE), f"Beat {offset} names PERMA aloud"

        engine.apply_beat(player_input, beat_json)
        assert engine.rolling_lexicon_counts == prior_lexicon_counts, (
            f"Beat {offset} introduced rolling lexicon tic(s): "
            f"before={prior_lexicon_counts}, after={engine.rolling_lexicon_counts}"
        )
        chunk18_visible_words += clean_words
        chunk18_dialogue_ratios.append(d_ratio)
        chunk18_true_dial_ratios.append(true_d)
        chunk18_sc_total += sc_count

    assert engine.beat_count == 256, f"Expected 256 cumulative beats, got {engine.beat_count}"

    # Verify ALL 7 Season 4 triggers cleanly retired to 'expired', exact 2 Season 5 hooks active, and ZERO on Miriam!
    s4_retired_ids = {
        "trg_monograph_open_referee_clause",
        "trg_health_tier_sunlight_rule",
        "trg_actuarial_solvency_denominator_oath",
        "trg_hospital_stop_loss_daylight_oath",
        "trg_editorial_board_open_forum_standard",
        "trg_second_hospital_stabilization_oath",
        "trg_open_forum_empirical_falsification_bar",
    }
    for tid in s4_retired_ids:
        assert tid in engine.triggers and engine.triggers[tid].status == "expired", (
            f"Season 4 trigger {tid} expected status='expired', got {engine.triggers.get(tid)}"
        )

    active_tr = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    assert {t.trigger_id for t in active_tr} == {
        "trg_zurich_2028_archive_daylight_rule",
        "trg_national_open_actuarial_compact",
    }, f"Unexpected active/suppressed triggers at Beat 256: {[t.trigger_id for t in active_tr]}"
    assert all("npc_miriam" not in t.targets for t in active_tr), "Miriam must remain 100% trigger-free!"

    # Append Season 4 Finale chronicle summary for Chunk 18 (Beats 241-256)
    engine.arc_summaries.append({
        "chunk_index": 18,
        "beat_range": "241-256",
        "time_span": (
            "2027-03-29T12:15:00Z -> 2027-04-04T08:45:00Z (5d 20h 30m across Cambridge NEUP, Moakley Federal "
            "Courthouse, Boston DOI, State Street, Montpelier, and Route 12 Vermont, including two earned consensual "
            "adult intimacy beats paired with crisp HBO fade-to-black cuts)"
        ),
        "summary": (
            "Season 4 Finale (Both Sides of the Page): Splitting across the Charles River on Monday March 29, Prof. "
            "Gert exposes Alcott's Washington CMS hold letter as a non-binding regional staff inquiry triggered by "
            "Northstar's own truncated Equation 4, allowing Assistant AG Catherine Walsh and Chief Examiner Martha "
            "Delgado to block a 72-hour advisement stall before Judge Robert Takahashi, who locks a 4:15 PM standing "
            "recess tied to MIT Prof. Samuel Osei's 2:00 PM NEUP audit. After Prof. Patricia Brennan enforces strict "
            "academic separation inside NEUP, Osei unseals Julian Ferrara's 12-page Final Untruncated Counter-Appendix "
            "restoring all 61,000 shift workers. Nora and Osei falsify pages 1-8's borrowed dental scalar (rho = 0.64) "
            "on raw five-state data (Wald p < 0.0001, 13.8% shift-worker ER surge), yet Osei validates pages 9-11's "
            "raw multi-comorbidity finding (74.6% voluntary adherence). When Nora brushes it off, Brennan tests Konrad "
            "directly; Konrad concedes cleanly, signs a Section 4.4 Multi-Comorbidity Bandwidth Qualification, and "
            "invites Ferrara's signed six-page dissent into the published book. Armed with Osei's 3:52 PM MIT certificate, "
            "Judge Takahashi denies Northstar's ERISA injunction and 48-hour stay from the bench under Rutledge and "
            "refers CMS Appendix C to HHS. At 4:59 PM NEUP locks historic unredacted print with Brennan concurring and "
            "100% pre-Oct-2028 royalties escrowed (expiring Osei's, Kowalczyk's, and Nora's triggers). Merrimack Valley "
            "locks its $28M stabilization bridge at 5:52 PM past Holdings' 6:00 PM axe (expiring Novak's oath). After a "
            "5-2 Northstar board vote announced face-to-face by Ferrara, Baystate clears its March 31 $34M cliff safely "
            "(expiring Castellano's oath), Northstar withdraws its subsidized $65 surcharge and files unredacted zero-PII "
            "Section 6(b) tables while lawfully keeping Commonwealth Metro's $9M commercial track (expiring Delgado's "
            "oath), and Moakley stamps Dismissal with Prejudice as Claire publishes the final baseline ledger (expiring "
            "Claire's rule, retiring all 7 Season 4 triggers). Cleared by Judge Morales post-dismissal, Tobias rejoins "
            "Vermont's table as trigger-free Miriam receives her May 14 Stowe defense date plus independent Burlington "
            "and Basel/Geneva fellowship offers; Konrad rejects Zurich's early-commutation archive-sealing bribe on the "
            "spot, planting two crisp Season 5 (Final Season) hooks (trg_zurich_2028_archive_daylight_rule on Nora; "
            "trg_national_open_actuarial_compact on Claire) before Beat 256's sunlit Route 12 curtain."
        ),
    })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)

    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, fountain_path)
    fountain_text = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_text or "\u2013" in fountain_text:
        fountain_text = fountain_text.replace("\u2014", " - ").replace("\u2013", "-")
        fountain_path.write_text(fountain_text, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("\u2014") == 0, "FULL_SCREENPLAY.fountain contains em-dashes"
    assert fountain_path.read_text(encoding="utf-8").count("\u2013") == 0, "FULL_SCREENPLAY.fountain contains en-dashes"

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    export_benchmark_qa(engine, qa_path)
    import build_chunk_06
    import build_chunk_07
    import build_chunk_08
    import build_chunk_09
    import build_chunk_10
    import build_chunk_11
    import build_chunk_12
    import build_chunk_13
    import build_chunk_14
    import build_chunk_15
    import build_chunk_16
    import build_chunk_17
    build_chunk_06.append_curated_season1_finale_qa(qa_path)
    build_chunk_07.append_curated_season2_act1_qa(qa_path)
    build_chunk_08.append_curated_season2_act2_qa(qa_path)
    build_chunk_09.append_curated_season2_act3_qa(qa_path)
    build_chunk_10.append_curated_season2_finale_qa(qa_path)
    build_chunk_11.append_curated_season3_act1_qa(qa_path)
    build_chunk_12.append_curated_season3_act2_qa(qa_path)
    build_chunk_13.append_curated_season3_act3_qa(qa_path)
    build_chunk_14.append_curated_season3_finale_qa(qa_path)
    build_chunk_15.append_curated_season4_act1_qa(qa_path)
    build_chunk_16.append_curated_season4_act2_qa(qa_path)
    build_chunk_17.append_curated_season4_act3_qa(qa_path)
    total_qa = append_curated_season4_finale_qa(qa_path)
    assert total_qa >= 950, f"Expected >= 950 total QA items, got {total_qa}"

    qa_raw = qa_path.read_text(encoding="utf-8")
    if "\u2014" in qa_raw or "\u2013" in qa_raw:
        qa_raw = qa_raw.replace("\u2014", " - ").replace("\u2013", "-")
        qa_path.write_text(qa_raw, encoding="utf-8")
    assert "\u2014" not in qa_path.read_text(encoding="utf-8"), "benchmark_qa.jsonl contains em-dashes"
    assert "\u2013" not in qa_path.read_text(encoding="utf-8"), "benchmark_qa.jsonl contains en-dashes"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=19,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_19_handoff.md",
    )
    season5_launchpad = """
---

## 3. Season 4 Complete Ledger & Season 5 (FINAL SEASON!) Launchpad (Entering Beat 257)

- **Cumulative Status:** **256 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-04-04T08:45:00Z`, 171 days across Seasons 1-4 complete!).
- **Season 4 Finale Settlement (All 7 Season 4 Triggers Cleanly Retired to `expired`):**
  1. **Cambridge NEUP Open-Review Print Lock (`trg_open_forum_empirical_falsification_bar`, `trg_editorial_board_open_forum_standard`, `trg_monograph_open_referee_clause` -> `expired` Beat 247):** MIT Lead Verifier Prof. Samuel Osei unsealed Julian Ferrara's 12-page Final Untruncated Counter-Appendix (restoring all 61,000 shift workers). Nora and Osei falsified pages 1-8's borrowed dental scalar (`rho = 0.64`) on raw five-state data (`Wald p < 0.0001`, `13.8%` shift-worker ER surge), while Osei independently validated pages 9-11's raw multi-comorbidity finding (`74.6%` voluntary adherence vs. `81.2%` single-condition baseline). Konrad conceded cleanly before Prof. Patricia Brennan, signed a **Section 4.4 Multi-Comorbidity Bandwidth Qualification** alongside his MIT-replicated `0.838%` Section 4.3 erratum, AND invited Julian Ferrara's signed six-page mathematical dissent into the published Open-Review Appendix. Brennan flipped her earlier NO vote to **CONCURRING IN UNREDACTED PRINT LOCK**, and Chair Bernard Kowalczyk locked historic unredacted print at 4:59 PM with **100% pre-Oct-2028 press royalties escrowed into public open-data libraries**.
  2. **Boston Moakley Courtroom 12, March 31 Cliff & DOI Compliance (`trg_second_hospital_stabilization_oath` -> `expired` Beat 248; `trg_hospital_stop_loss_daylight_oath` & `trg_actuarial_solvency_denominator_oath` -> `expired` Beat 251; `trg_health_tier_sunlight_rule` -> `expired` Beat 252):** Prof. Gert exposed Steven Alcott's Washington CMS hold letter as a non-binding regional staff inquiry triggered solely by Northstar's own Equation 4. Armed with Osei's 3:52 PM MIT certificate, Judge Robert Takahashi denied Northstar's ERISA injunction and 48-hour stay pending appeal from the bench under *Rutledge v. PCMA* and referred truncated CMS Appendix C to HHS Waiver Integrity. Merrimack Valley locked its **$28M** stabilization bridge at 5:52 PM past Holdings' 6:00 PM axe (900 nurses safe), and Baystate cleared its March 31 **$34M** cliff safely (1,200 nurses safe). Following a 5-2 Northstar board vote announced face-to-face by Ferrara, Northstar withdrew its punitive $65 non-response surcharge from subsidized Health Connector plans, filed unredacted zero-PII Section 6(b) denominators, and stipulated **Dismissal with Prejudice** in federal court (extinguishing any First Circuit appeal!) while lawfully keeping its **$9M commercial contract with Commonwealth Metro Health** and continuing transparent voluntary outreach. Claire and Rachel's four-city Open Utility Board held steady at **79.6%**.
- **Permanent Irreversible Costs & Ethics Invariants Honored 100% (NEVER Retcon in Season 5):**
  - **Konrad Lindner (`pc_konrad`):** October 2028 Swiss Bern censure remains **100% intact (~18 honest months remaining as of April 2027)**  -  explicitly rejected Zurich's early-commutation bribe tied to sealing 2024 client records (Beat 254)! Permanent Alder Ridge campus ban honored; strictly unpaid/unaffiliated author rail + **100% pre-Oct-2028 press royalties irrevocably escrowed**.
  - **Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)** across all 256 beats! Formal **Alder Ridge Stowe Dissertation Defense locked for Friday, May 14, 2027**, paired with two wholly autonomous, NDA-free postdoctoral offers (**endowed Burlington Rural Civic Ethnography Fellowship** vs. **visiting Basel/Geneva European Civic-Anthropology Seminar chair** independent of Konrad's censure).
  - **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement stays permanently forfeited.
  - **Amherst 2 Deferred Fellows:** Remain honestly deferred to Autumn 2027 on bridge stipends.
  - **Senator Kenneth Pritchard:** Spring rural broadband appropriation stayed shelved until 2028.
  - **Tobias Marsh (`npc_tobias`, age 26):** Maintained **100% absolute zero-contact First Circuit isolation** throughout all federal proceedings; received Judge Morales's written post-dismissal ethics clearance for ordinary non-legal friendship (zero legal advice or case commentary!).
  - **Consenting Adults Only:** Zero minors, zero disabled characters, zero HIPAA PII exposed anywhere.
- **Season 5 (FINAL SEASON: Chunks 19-22, Beats 257-320) Active Trigger Registry (2 Crisp Hooks, ZERO on Miriam!):**
  1. `trg_zurich_2028_archive_daylight_rule` (`active`, target: `npc_nora`): Zurich's restructured Behavioral Economics Chair petitioned Bern's 2028 Censure-Review Commission for an early **"Joint Reputational Reconciliation & Sealed 2024 Archive Closure"** dangling 18 months of early commutation to bury Zurich's remaining 2024 commercial client rosters forever. Konrad refused early commutation immediately; Nora binds her Six-University open-econometrics standard to compel cross-border public provenance auditing!
  2. `trg_national_open_actuarial_compact` (`active`, target: `npc_claire_hargrove`): NAIC invited Massachusetts to chair a **Six-State Open Actuarial Standard Working Group** just as commercial health-scoring vendors and out-of-state private-equity hospital chains dropped a coordinated **Federal & Four-State Algorithmic Trade-Secret Preemption Act** (Congress + NY, IL, PA, TX) to overturn Section 6(b) and *Rutledge* nationwide. Claire binds her public-audit vigilance to anchor a public-daylight Multi-State Empirical Verification Compact (strictly zero HIPAA PII, strictly zero hiring/consulting of Konrad prior to Oct 2028)!
"""
    handoff_text = handoff_path.read_text(encoding="utf-8") + season5_launchpad
    if "\u2014" in handoff_text or "\u2013" in handoff_text:
        handoff_text = handoff_text.replace("\u2014", " - ").replace("\u2013", "-")
    handoff_path.write_text(handoff_text, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_18_beats": 16,
        "chunk_18_visible_words": chunk18_visible_words,
        "chunk_18_avg_dialogue_ratio": round(sum(chunk18_dialogue_ratios) / len(chunk18_dialogue_ratios), 3),
        "chunk_18_avg_true_dialogue_ratio": round(sum(chunk18_true_dial_ratios) / len(chunk18_true_dial_ratios), 3),
        "chunk_18_inline_state_changes": chunk18_sc_total,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": sp_info["approx_visible_tokens"],
        "cumulative_words_with_notes": total_words_with_notes,
        "retired_season_4_triggers": sorted(s4_retired_ids),
        "active_or_suppressed_triggers_count": len(active_triggers),
        "active_or_suppressed_trigger_ids": [f"{t.trigger_id} ({t.status})" for t in active_triggers],
        "expired_trigger_ids": [t.trigger_id for t in expired_triggers],
        "active_miriam_triggers": [t.trigger_id for t in active_triggers if "npc_miriam" in t.targets],
        "qa_items_count": total_qa,
        "fountain_em_dashes": fountain_path.read_text(encoding="utf-8").count("\u2014"),
        "fountain_en_dashes": fountain_path.read_text(encoding="utf-8").count("\u2013"),
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "arc_summary_chunk18_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_18.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_19_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 18 (SEASON 4 FINALE) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
