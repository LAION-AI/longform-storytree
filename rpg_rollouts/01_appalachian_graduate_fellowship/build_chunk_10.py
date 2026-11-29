"""Build, validate, fold, and export Chunk 10 - Season 2 Finale: Friday Triple-Clock Reckoning
(Beats 113-128) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 9 checkpoint (beat_count == 112), rebuilding Chunk 9 first
if world_state.json is absent or not at beat 112.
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


def build_beats_113_to_116() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 113-116 (Episode 1: Suffolk Anti-SLAPP & The Snow-Bound Runway)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 113: Fri Dec 4, 2026 - 10:00 AM | Suffolk Superior Court | "The Anti-SLAPP Trap"
    # Judge Callahan hears Sarah Alvarez's emergency motion to vacate Claire's bank freeze and crush
    # Halvorsen's retaliatory defamation countersuit; Halvorsen appears in person with a Delaware clawback blade.
    # =========================================================================
    p113 = (
        "Advancing two hours and thirty minutes to 10:00 AM Friday inside Suffolk Superior Court Session Four, "
        "I sit completely quiet in gallery row three beside Miriam with my wool coat folded across my knees so "
        "nobody on Grant Halvorsen's side can claim I crossed Bern's October 2028 boundary by a millimeter. "
        "Watching Claire Hargrove and Rachel Solis stand shoulder-to-shoulder beside Sarah Alvarez as Grant "
        "Halvorsen himself surprisingly takes plaintiff's counsel table in dark cashmere, I keep my eyes steady on "
        "Judge Margaret Callahan's bench while Sarah opens both Prof. Gert's Rule Eleven omission catch and "
        "Massachusetts anti-SLAPP law against Halvorsen's overnight defamation countersuit."
    )
    s113 = "\n".join([
        "INT. SUFFOLK SUPERIOR COURT SESSION FOUR - MORNING",
        "",
        "Cold coastal snow strikes tall arched windows. Judge Margaret Callahan sets her wire spectacles beside two blue court folders as Konrad watches silently from row three beside Miriam. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_suffolk_superior_court",
            magnitude=50,
            changes={
                "lighting": "pale_december_blizzard_glare_across_oak_courtroom_rail",
                "atmosphere": "charged_friday_morning_anti_slapp_and_rule_11_showdown",
                "access_security": "open_massachusetts_superior_court_session_four",
            },
            cause="Emergency 10:00 AM Suffolk Superior Court hearing opens on Halvorsen's bank freeze and defamation countersuit",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=10,
            changes={
                "location": "suffolk_superior_court_gallery",
                "emotional": "austere_luminous_finale_readiness -> disciplined_silent_observation",
            },
            cause="Konrad sits silently behind the public bar honoring Bern's October 2028 compliance rail",
        ),
        "",
        "SARAH ALVAREZ",
        "Your Honor, thank you for taking this emergency motion at ten sharp. At six-thirty Wednesday morning, Meridian CFO Grant Halvorsen obtained an ex-parte attachment freezing Ms. Hargrove's personal checking account on a sworn Massachusetts affidavit swearing no regulatory or criminal fraud findings existed against him personally. Exhibit A in front of you is Bern Federal Docket 2026-4418, unsealed December first, naming Mr. Halvorsen's bank signature on a four-hundred-twenty-thousand-dollar Zurich wire under active criminal fraud indictment. Omitting a live federal criminal indictment to seize an ex-employee's checking account is textbook Rule Eleven misconduct.",
        "Second, overnight Mr. Halvorsen filed a retaliatory defamation countersuit naming both Ms. Hargrove and whistleblower Dr. Rachel Solis over sworn DPU filings that just kept sixty thousand Dorchester homes warm at seventy-nine-point-four percent. Under Massachusetts General Laws Chapter two-thirty-one, Section fifty-nine-H, sworn regulatory petitioning is immune as a matter of law. We move to vacate the freeze immediately and dismiss the defamation claim with mandatory anti-SLAPP attorneys' fees. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_sarah_alvarez",
            magnitude=25,
            changes={
                "location": "suffolk_superior_court",
                "emotional": "razor_pleased_litigation_focus -> surgical_courtroom_command",
            },
            cause="Sarah Alvarez pairs Gert's Rule 11 omission catch with Massachusetts anti-SLAPP Section 59H",
        ),
        "",
        "Grant Halvorsen leans past his State Street litigator, Arthur Pendelton, fixing Claire with a flat patrician stare.",
        "",
        "GRANT HALVORSEN",
        "Save the civic halo for the Globe reporters, Claire. Arthur, tell Her Honor the defamation count can go if she dislikes the timing, because our two-million-dollar Delaware Chancery equity clawback stands completely outside Massachusetts Chapter fifty-nine-H. You breached partner loyalty, Claire, and whether this clerk unlocks six hundred dollars in your checking account today or tomorrow, Meridian's liquidating receivership will strip every vested share you earned over six years down to bare drywall. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_grant_halvorsen",
            magnitude=50,
            changes={
                "location": "suffolk_superior_court",
                "emotional": "smooth_ruthless_private_equity_containment -> cornered_vindictive_spite",
                "knowledge_gained": "alvarez_filed_bern_criminal_indictment_under_rule_11_and_anti_slapp_59h",
            },
            cause="Halvorsen concedes the Massachusetts defamation stunt is dying yet twists the real Delaware equity clawback blade",
        ),
        "",
        "JUDGE MARGARET CALLAHAN",
        "Sit down immediately, Mr. Halvorsen; in my courtroom represented litigants speak through counsel, not across the rail. Mr. Pendelton, did you or did you not sign a sworn Massachusetts attachment omitting an unsealed Swiss criminal indictment naming your own client? Do not shuffle binders at me. The ex-parte attachment on Ms. Hargrove's bank account is VACATED effective ten-ten AM. The retaliatory defamation countersuit against Ms. Hargrove and Dr. Solis is DISMISSED WITH PREJUDICE under Massachusetts anti-SLAPP Section fifty-nine-H, with full mandatory legal fees assessed against Mr. Halvorsen personally, and I am referring this affidavit to the Board of Bar Overseers under Rule Eleven. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_claire_bank_freeze_order",
            magnitude=75,
            changes={
                "functional_or_digital_state": "vacated_by_judge_callahan_at_1010am_with_rule_11_sanctions_referral",
            },
            cause="Judge Callahan vacates Halvorsen's defective bank freeze after Sarah Alvarez proves material omission",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_halvorsen_defamation_countersuit",
            magnitude=100,
            changes={
                "functional_or_digital_state": "dismissed_with_prejudice_under_massachusetts_anti_slapp_section_59h_with_mandatory_fees",
            },
            cause="Judge Callahan crushes Halvorsen's retaliatory countersuit naming Claire and Rachel under G.L. c. 231 s. 59H",
        ),
        "",
        "Claire exhales once, chin level, placing one steady hand on Rachel Solis's shoulder.",
        "",
        "CLAIRE HARGROVE",
        "Keep the Delaware shares, Grant; you are about to spend far more than two million dollars hiring federal criminal defense counsel. Rachel, pack your ledger cleanly; we are walking out of this building free women. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "location": "suffolk_superior_court",
                "emotional": "cool_combative_finale_command -> scarred_exhilarated_vindication",
                "social_relational": "personal_bank_unfrozen_and_anti_slapp_won_while_meridian_delaware_equity_permanently_forfeited",
            },
            cause="Claire wins Massachusetts anti-SLAPP and bank freedom while accepting permanent loss of Meridian fortune",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=50,
            changes={
                "location": "suffolk_superior_court",
                "emotional": "raw_exhausted_midnight_frustration -> steady_unburdened_relief",
                "social_relational": "fully_cleared_under_massachusetts_anti_slapp_alongside_claire",
            },
            cause="Rachel Solis is formally cleared with prejudice from Halvorsen's retaliatory defamation suit",
        ),
    ])
    b113 = {
        "turn_metadata": {
            "beat_id": 113,
            "scene_title": "The Anti-SLAPP Trap",
            "location_id": "loc_suffolk_superior_court",
            "in_world_timestamp": "2026-12-04T10:00:00Z",
            "in_world_day_label": "Friday, Dec 04, 2026 - 10:00 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 30 minutes",
            "calendar_check": "Advances monotonically +2h 30m from 2026-12-04T07:30:00Z to 2026-12-04T10:00:00Z (Clock 1: Suffolk Superior Court).",
            "why_cut_here": "Enters right at oral ruling on Clock 1 and cuts at the exact beat Judge Callahan crushes Halvorsen's freeze and defamation suit while leaving Claire's Delaware corporate fortune permanently scarred.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Sarah Alvarez and Claire demand immediate vacation and anti-SLAPP dismissal from Judge Callahan while Halvorsen attempts to financially intimidate Claire and Rachel in person.",
                    "what_if_they_fail": "Claire remains frozen out of basic solvency and Rachel faces crippling private defamation litigation.",
                    "why_now": "10:00 AM Friday emergency Suffolk docket, one hour before Dr. Annika Vogel opens the Swiss Consulate.",
                },
                "value_charge_flip": "legal_vulnerability: - -> + (with permanent Delaware financial scar honored)",
                "active_opposition_and_clock": "Grant Halvorsen's State Street counsel + Delaware equity clawback; 10:10 AM Flight LX-052 landing at Logan and 11:00 AM Swiss Consulate.",
                "someone_behaves_badly": "Grant Halvorsen breaks courtroom decorum speaking directly across the rail to taunt Claire about stripping her six-year Meridian equity down to bare drywall.",
            },
            "core_problem": "IS: Halvorsen weaponized ex-parte attachment and retaliatory defamation to punish whistleblowers. SHOULD: Massachusetts law shields sworn public-interest regulatory disclosures while leaving real corporate-exit financial costs uncheated.",
            "pressure_and_dilemma": "Claire can only clear her name and Rachel's standing in full public daylight by letting six years of Meridian equity burn in Delaware.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Basel's December 1 unsealed $420k wire disclosure supplies Sarah Alvarez's decisive Rule 11 exhibit without Basel spending one cent on Konrad; awaits noon public restitution close.",
                },
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "blocked_by_exception",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "Still legally suppressed under Exception #1 Zurich Article 80 arrest seal awaiting Tobias's Logan pouch before 12:00 PM.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Still legally suppressed under Exception #1 Fifth Amendment silence ahead of the 11:00 AM Swiss Consulate session.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Judge Callahan vacated her bank freeze, dismissed Halvorsen's countersuit with prejudice under anti-SLAPP Section 59H, and referred Pendelton under Rule 11",
                        "Her six years of vested Meridian shares are permanently wiped out in Delaware receivership",
                    ],
                    "falsely_believes": ["Halvorsen will still walk freely out of the courthouse to his State Street office"],
                    "hides": ["Fierce unburdened pride standing beside Rachel Solis free of corporate golden handcuffs"],
                    "must_not_know": ["That U.S. Marshals are waiting on the granite courthouse steps outside under Bern's federal MLA warrant"],
                    "nested_tom": ["Claire believes Halvorsen showed up in person out of panic rather than strength"],
                },
                "npc_grant_halvorsen": {
                    "knows": ["Judge Callahan just crushed his attachment and defamation suit with mandatory fees and a Rule 11 Bar Overseers referral"],
                    "falsely_believes": ["He can still catch a midday shuttle back to New York before federal prosecutors act on Bern's December 1 wire filing"],
                    "hides": ["Cold dread realizing his Boston litigation shield just disintegrated in ten minutes"],
                    "must_not_know": ["That federal agents are already standing at the Suffolk exterior portico"],
                    "nested_tom": ["Halvorsen believes Claire will fold once Delaware strips her vested shares"],
                },
                "npc_rachel_solis": {
                    "knows": ["She is dismissed with prejudice under Massachusetts anti-SLAPP Section 59H with Halvorsen paying fees"],
                    "falsely_believes": ["The morning's worst obstacle is already behind them"],
                    "hides": ["Deep grateful steadiness watching Claire sacrifice her corporate fortune without blinking"],
                    "must_not_know": ["That Flight LX-052's Basel pouch is about to hit Secondary Customs Inspection at Logan"],
                    "nested_tom": ["Rachel believes Sarah Alvarez and Claire just made Boston safe for public-interest engineers"],
                },
                "npc_sarah_alvarez": {
                    "knows": ["Rule 11 sanctions and Section 59H fees landed squarely on Halvorsen and Pendelton"],
                    "falsely_believes": ["Claire will want ten quiet minutes to catch her breath after court"],
                    "hides": ["Pure trial-lawyer relish watching Judge Callahan dress down a private-equity bully in open court"],
                    "must_not_know": ["That Tobias is about to hit an Article 80 customs snag at Logan Terminal E"],
                    "nested_tom": ["Alvarez believes Prof. Gert deserves a bottle of scotch for spotting that omitted Bern docket line"],
                },
            },
            "cause_and_effect": "Because Prof. Gert spotted Halvorsen's omitted Bern indictment (Beat 102) and Halvorsen filed a retaliatory overnight countersuit (Beat 112) -> Judge Callahan vacates Claire's freeze and crushes the countersuit under anti-SLAPP Section 59H -> Rachel is cleared and Claire accepts permanent loss of her Meridian equity cleanly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_grant_halvorsen",
                    "obvious_cliche_reaction": "Breaks down crying or confesses to fraud in the courtroom.",
                    "original_chosen_reaction": "Breaks decorum coldly to remind Claire her $2M Meridian equity in Delaware is still wiped out down to bare drywall.",
                    "new_light_reframe": "Refuses any cheap victory reset — Claire wins her freedom and keeps her permanent financial scar.",
                    "voice_fingerprint_check": "Private-equity sneer ('Save the civic halo for the Globe reporters', 'strip every vested share down to bare drywall').",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Gasp in shock at losing her Meridian money or give a tearful speech.",
                    "original_chosen_reaction": "Tells him flatly to keep the Delaware shares because he will need more than two million for federal criminal counsel, then guides Rachel out calmly.",
                    "new_light_reframe": "Proves Claire's transformation is permanent and unsentimental.",
                    "voice_fingerprint_check": "Crisp former-AG bite ('Keep the Delaware shares, Grant', 'pack your ledger cleanly').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet austere respect watching Claire and Sarah execute Clock 1 cleanly while keeping his own Bern wall absolute.",
                    "whole_life_pressure": "Fifty minutes until Dr. Annika Vogel opens the Swiss Consulate in Kendall Square.",
                    "sensory_perceptions": {
                        "sight": "Snow swirling past tall Suffolk court windows; Claire's hand steady on Rachel's shoulder.",
                        "hearing": "Judge Callahan's crisp gavel-free authority assessing anti-SLAPP fees.",
                        "touch_and_kinesthetics": "Wool coat folded neatly over his knees in row three.",
                        "smell": "Cold wool, damp marble, and lemon courtroom polish.",
                        "taste": "Lingering dark Sumatran coffee.",
                    },
                    "triggered_memories": ["Beat 68's Montpelier booth when Claire first arrived wearing Meridian armor — marveling at how completely she shed it."],
                    "emotions": {"surface_emotion": "composed silent stillness", "hidden_underlying_emotion": "deep quiet respect for Claire and Rachel's courage"},
                    "needs": ["Step outside cleanly with Miriam and check Tobias's 10:10 AM Logan touchdown"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce unburdened pride outweighing the real sting of losing six years of Meridian equity.",
                    "whole_life_pressure": "Literally six hundred dollars left in her newly unfrozen checking account until she finds public work.",
                    "sensory_perceptions": {
                        "sight": "Grant Halvorsen's rigid cashmere shoulders stiffening as Callahan cites Rule Eleven.",
                        "hearing": "The clean finality of 'DISMISSED WITH PREJUDICE'.",
                        "touch_and_kinesthetics": "Steady warmth of Rachel's wool sleeve beneath her palm.",
                        "smell": "Old courtroom oak and wet snow.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Leaving the Massachusetts Attorney General's office six years ago for Meridian's equity pitch — realizing she finally walked back into herself."],
                    "emotions": {"surface_emotion": "cool unsparing command", "hidden_underlying_emotion": "bright fierce relief knowing Rachel is untouchable"},
                    "needs": ["Get Rachel safely outside and check on Tobias's Logan pouch run"],
                    "intentions": "Walk straight out the oak doors with Rachel and Sarah without giving Halvorsen another glance.",
                    "internal_monologue": "Six years of paper equity gone in Delaware, and I have never breathed cleaner air in my life. Now let us make sure Konrad wins noon.",
                },
                {
                    "character_id": "npc_sarah_alvarez",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp veteran pleasure executing a flawless Massachusetts anti-SLAPP kill.",
                    "whole_life_pressure": "Three other whistleblower clients waiting back in Cambridge by two PM.",
                    "sensory_perceptions": {
                        "sight": "Pendelton's pale face staring down at his Rule Eleven bar referral.",
                        "hearing": "Judge Callahan cutting Halvorsen off mid-sentence.",
                        "touch_and_kinesthetics": "Smooth brass clasp clicking shut on her litigation binder.",
                        "smell": "Paper folders and wool coats.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Her first Section 59H victory in this exact courthouse twelve years ago."],
                    "emotions": {"surface_emotion": "surgical poise", "hidden_underlying_emotion": "dry satisfaction watching a corporate bully hit concrete"},
                    "needs": ["File the fee-shifting order electronically and walk Claire and Rachel down the steps"],
                    "intentions": "Escort her clients out onto Pemberton Square cleanly.",
                    "internal_monologue": "Mandatory fees, vacated freeze, Bar Overseers referral. Best ten minutes of my December.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Overwhelming grounded relief shedding three weeks of whistleblower terror.",
                    "whole_life_pressure": "Boston's cold-snap meter telemetry needs its midday check at twelve-thirty.",
                    "sensory_perceptions": {
                        "sight": "Claire standing straight beside her without flinching at two million dollars evaporating.",
                        "hearing": "Judge Callahan naming seventy-nine-point-four percent right from the bench.",
                        "touch_and_kinesthetics": "Firm steady weight of Claire's hand on her shoulder.",
                        "smell": "Cedar polish and winter coats.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 73's Back Bay atrium when she first stared at k = 0.142 wondering if speaking up would destroy her career."],
                    "emotions": {"surface_emotion": "quiet steady composure", "hidden_underlying_emotion": "fierce loyalty vowing never to let Claire face Boston alone"},
                    "needs": ["Leave this courtroom beside Claire and make sure Konrad's Swiss pouch reaches Kendall Square"],
                    "intentions": "Pack her verification binder and follow Claire out to the portico.",
                    "internal_monologue": "Dismissed with prejudice. And Claire took a two-million-dollar hit standing right in front of me. Nobody walks alone today.",
                },
                {
                    "character_id": "npc_grant_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Wounded patrician pride grasping at Delaware equity as his last weapon.",
                    "whole_life_pressure": "His Zurich wire counsel failed to return two dawn phone calls from Geneva.",
                    "sensory_perceptions": {
                        "sight": "Judge Callahan peering down over wire spectacles with zero deference.",
                        "hearing": "The words 'Board of Bar Overseers' landing like stone.",
                        "touch_and_kinesthetics": "Tight cold cashmere collar pressing against his neck.",
                        "smell": "Wet wool and stale courtroom heat.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Signing that November 2025 Zurich transfer in three careless seconds expecting Swiss confidentiality to hold forever."],
                    "emotions": {"surface_emotion": "icy vindictive composure", "hidden_underlying_emotion": "sharp hollow dread as the walls close in"},
                    "needs": ["Exit Session Four immediately and reach his car before press or federal agents spot him"],
                    "intentions": "Gather his overcoat and head straight for the granite portico.",
                    "internal_monologue": "Pendelton botched the affidavit. Get to the car, get on the Acela to New York, and call Zurich counsel before noon.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free sharp solidarity watching Clock 1 fall cleanly.",
                    "whole_life_pressure": "Fifty minutes until Elliot Marcus puts her under oath inside the Swiss Consulate.",
                    "sensory_perceptions": {
                        "sight": "Konrad's calm unhurried profile beside her in row three.",
                        "hearing": "Sarah Alvarez's brisk flawless legal argument.",
                        "touch_and_kinesthetics": "Warm wool scarf tucked neatly under her coat.",
                        "smell": "Snowmelt and cedar benches.",
                        "taste": "Dark Sumatran coffee.",
                    },
                    "triggered_memories": ["Beat 108's DPU room yesterday when seventy-nine-point-four percent lit the wall."],
                    "emotions": {"surface_emotion": "clear calm steadiness", "hidden_underlying_emotion": "warm fierce pride watching Claire and Rachel walk out free"},
                    "needs": ["Get across the Charles to Kendall Square and check Tobias's Flight LX-052 status"],
                    "intentions": "Rise smoothly beside Konrad once Judge Callahan recesses.",
                    "internal_monologue": "Clock one won clean. Now let us check Tobias at Logan and go meet Elliot Marcus at eleven.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "High-gear legal sprint focus waiting at Logan Terminal E.",
                    "whole_life_pressure": "Coastal snow squalls just slowed runway de-icing by two extra minutes.",
                    "sensory_perceptions": {
                        "sight": "Swiss Air Flight LX-052 taxiing slowly through whiteout toward Gate E4.",
                        "hearing": "Customs desk intercom crackling with diplomatic manifest codes.",
                        "touch_and_kinesthetics": "Gloved fingers gripping Daniel Kowalski's consular pickup authorization.",
                        "smell": "Jet fuel and wet concrete.",
                        "taste": "Cold airport coffee.",
                    },
                    "triggered_memories": ["Sprinting down Alder Ridge stairs in Beat 55."],
                    "emotions": {"surface_emotion": "taut impatient focus", "hidden_underlying_emotion": "fierce determination not to lose one second to Boston snow"},
                    "needs": ["Clear Dr. Brunner's Basel diplomatic pouch through CBP immediately"],
                    "intentions": "Step straight up to the diplomatic courier counter as Flight LX-052 doors open.",
                    "internal_monologue": "Touchdown confirmed. Come on, diplomatic courier, get that bag down the jet bridge.",
                    "offscreen_activity": "Waits at Logan Terminal E Diplomatic Customs counter as Flight LX-052 parks in blowing snow at 10:12 AM.",
                },
            ],
        },
        "screenplay_beat": {"script": s113},
        "player_handoff": {
            "active_dilemma": "Clock 1 falls decisively in Suffolk Superior Court as Judge Callahan vacates Claire's freeze and crushes Halvorsen's defamation countersuit under anti-SLAPP Section 59H while Claire accepts the permanent loss of her Meridian equity; outside on the snowy steps, Clock 2 at Logan Airport is about to hit its sharpest snag.",
            "prompt": "Walking out onto the snowy Suffolk courthouse portico beside Miriam, Claire, Rachel, and Sarah with forty minutes before Dr. Annika Vogel opens at eleven, what do you do as Tobias's urgent call hits?",
        },
    }
    beats.append((p113, b113))

    # =========================================================================
    # BEAT 114: Fri Dec 4, 2026 - 10:22 AM | Suffolk Courthouse Steps | "The Callahan Bottleneck"
    # U.S. Marshals quietly intercept Halvorsen on the granite portico under Bern's federal MLA warrant;
    # Tobias calls from Logan Terminal E: CBP Secondary Inspection flagged Brunner's Basel pouch under Zurich's Art. 80 alert!
    # =========================================================================
    p114 = (
        "Advancing twenty-two minutes to 10:22 AM on the snow-swept granite steps outside Suffolk Superior Court "
        "as Miriam and I step out into blowing coastal flurries beside Claire Hargrove, Rachel Solis, and Sarah "
        "Alvarez, I pause calmly by the iron balustrade while two plainclothes federal agents quietly intercept "
        "Grant Halvorsen at the curb under Bern's mutual-legal-assistance fraud warrant. Answering Tobias's "
        "urgent speakerphone call from Logan Terminal E without raising my voice, I hear CBP Secondary Inspection "
        "just flagged Dr. Brunner's Swiss notary seal under Zurich's Article Eighty alert and tell Claire and "
        "Miriam steadily that we do not panic or ask favors: we put the exact jurisdictional scope of Article "
        "Eighty onto Dr. Annika Vogel's own consular desk at ten-fifty."
    )
    s114 = "\n".join([
        "EXT. SUFFOLK SUPERIOR COURT STEPS - MORNING",
        "",
        "Heavy snow blows across wet granite. Down by Pemberton Square curb, two federal agents display leather badges cleanly to Grant Halvorsen, guiding him away from his waiting sedan without drama. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_suffolk_courthouse_steps",
            magnitude=50,
            changes={
                "lighting": "silver_blizzard_glare_across_pemberton_square_granite",
                "atmosphere": "stark_quiet_federal_reckoning_colliding_with_logan_customs_crisis",
                "access_security": "public_boston_courthouse_portico",
            },
            cause="Coalition exits Session Four into coastal snow as federal agents serve Bern's MLA warrant on Halvorsen",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_grant_halvorsen",
            magnitude=100,
            changes={
                "location": "federal_mla_custody_boston",
                "emotional": "cornered_vindictive_spite -> glacial_stunned_collapse",
                "social_relational": "taken_into_federal_custody_under_bern_mutual_legal_assistance_fraud_warrant",
            },
            cause="Federal Fraud Task Force intercepts Halvorsen on the courthouse steps over his Nov 2025 $420k Zurich wire",
        ),
        "",
        "CLAIRE HARGROVE",
        "Look down by the sedan, Sarah: Bern's mutual-legal-assistance warrant beat his Acela shuttle by twenty minutes. Well, I am forty-one years old, newly unfrozen to six hundred dollars in checking, unemployed in December, and watching Grant Halvorsen trade cashmere for federal arraignment paperwork. Still the cleanest morning I have had in six years.",
        "",
        "RACHEL SOLIS",
        "You are not unemployed for long, Claire; Commissioner Calloway's clerk already left two voicemails asking both of us to sit down at two PM about an independent municipal audit board. Wait, answer Tobias right now, Konrad, that is his third ring from Logan.",
        "",
        "Miriam switches Tobias onto speaker beneath the stone portico arch; jet noise roars behind his clipped voice.",
        "",
        "TOBIAS (OVER SPEAKER)",
        "Bad news at Terminal E, everyone, listen fast! Flight LX-052 touched down in whiteout at ten-twelve, and the diplomatic courier handed Dr. Brunner's wax-sealed Basel pouch to Customs two minutes ago. The second CBP scanned the Swiss federal notary header, an automated Bern Article Eighty watch flag from yesterday's Zurich arrest popped red on their terminal! Customs kicked the pouch into Secondary Diplomatic Inspection, telling me they hold it until twelve-thirty PM unless the Swiss Consulate General verifies in writing that Article Eighty covers Zurich's outgoing server only, NOT Basel's independent incoming archive! Plus snow just closed one lane of the Callahan Tunnel!",
        "",
        "SARAH ALVAREZ",
        "Hold on, Tobias, do not argue with federal customs officers at a counter; you will only add twenty minutes. Konrad is right: only Dr. Annika Vogel's consular attaché carries diplomatic code clearance to transmit that Article Eighty scope notice directly to Terminal E. Wait right by the Secondary desk with Nora's car running in the commercial lane. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "logan_terminal_e_secondary_customs",
                "emotional": "brisk_focused_grit -> wired_disciplined_urgency",
                "knowledge_gained": "cbp_flagged_basel_pouch_under_zurich_article_80_alert_holding_until_1230pm_without_consular_clarification",
            },
            cause="Automated Swiss Article 80 arrest alert traps Dr. Brunner's notarized Basel pouch in Logan Secondary Inspection",
        ),
        "",
        "CLAIRE HARGROVE",
        "Wait a second, Tobias: once Dr. Vogel's attaché clears that pouch, the Callahan Tunnel will still be crawling at ten miles an hour. I am riding the Blue Line to Maverick right now and meeting you on the Kendall Square side of the river on foot if traffic locks up on Storrow Drive. Give me your live location pin, Tobias; nobody is letting a Boston snowplow cost Konrad his European life at eleven-fifty-five.",
        "",
        "MIRIAM",
        "Go with Rachel to the Red Line, Claire, and stay ready at Kendall plaza. Konrad and I have twenty minutes to cross the Longfellow Bridge, meet Nora and Daniel Kowalski, and walk straight into Dr. Annika Vogel's birch room before Elliot Marcus turns that customs delay into a permanent bar. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "suffolk_courthouse_steps",
                "emotional": "clear_calm_steadiness -> razor_lucid_resolve",
                "knowledge_gained": "brunner_pouch_held_in_logan_secondary_requiring_consular_article_80_scope_clearance",
            },
            cause="Miriam absorbs the Logan customs crisis cleanly and moves directly toward her 11:00 AM Consulate testimony",
        ),
    ])
    b114 = {
        "turn_metadata": {
            "beat_id": 114,
            "scene_title": "The Callahan Bottleneck",
            "location_id": "loc_suffolk_courthouse_steps",
            "in_world_timestamp": "2026-12-04T10:22:00Z",
            "in_world_day_label": "Friday, Dec 04, 2026 - 10:22 AM",
        },
        "author_simulation": {
            "time_step_duration": "22 minutes",
            "calendar_check": "Advances monotonically +22m from 2026-12-04T10:00:00Z to 2026-12-04T10:22:00Z.",
            "why_cut_here": "Pays off Halvorsen's federal MLA arrest in quiet daylight, honors Claire's scarred solvency honestly, and escalates Clock 2 with the exact customs/tunnel obstacle before cutting straight to Kendall Square.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tobias needs immediate Swiss Consular clarification from Dr. Vogel's desk so CBP releases Brunner's Basel pouch before 12:30 PM.",
                    "what_if_they_fail": "Brunner's notarized hash sits locked in Logan Secondary Inspection past noon and Article 12 bars Konrad permanently from European scholarship.",
                    "why_now": "10:22 AM with one Callahan Tunnel lane shut by snow and 38 minutes until Vogel convenes at 11:00 AM.",
                },
                "value_charge_flip": "momentum: + (Suffolk win) -> - (pouch trapped in Logan Secondary)",
                "active_opposition_and_clock": "Automated Article 80 CBP Secondary Inspection hold + snow-choked Callahan Tunnel vs. 12:00 PM Bern cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: An automated Swiss Article 80 customs flag just trapped Basel's innocent courier pouch inside Terminal E until 12:30 PM. SHOULD: Strict statutory jurisdiction separates Zurich's outgoing server warrant from Basel's incoming archive.",
            "pressure_and_dilemma": "Only Dr. Annika Vogel's own consular office can issue the diplomatic scope notice to CBP — meaning Konrad must walk into her room without the pouch in hand and trust pure statutory truth.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Basel's incoming pouch is physically at Logan Terminal E awaiting diplomatic customs release ahead of noon.",
                },
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "blocked_by_exception",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "Still blocked under Exception #1; now Vogel's own rigorous distinction between Zurich's warrant and Basel's incoming archive is required just to free the pouch from CBP.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Still suppressed under Fifth Amendment proffer until the 11:00 AM Consulate collision.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Federal agents just arrested Grant Halvorsen on the courthouse curb under Bern's MLA warrant",
                        "CBP Secondary flagged Dr. Brunner's Basel pouch under Zurich's Article 80 alert",
                    ],
                    "falsely_believes": ["Traffic through Kendall will still let Tobias pull within one block of the Consulate"],
                    "hides": ["Quiet fierce happiness realizing she is finally running toward something worth saving"],
                    "must_not_know": ["What surprise rebuttal question David Chen handed Elliot Marcus for Miriam at 11:00 AM"],
                    "nested_tom": ["Claire believes Dr. Vogel's Swiss rigor will force her to clarify Zurich vs. Basel to CBP once asked straight"],
                },
                "npc_tobias": {
                    "knows": ["CBP Secondary holds Dr. Brunner's pouch until 12:30 PM unless the Swiss Consulate General transmits written Article 80 scope clearance"],
                    "falsely_believes": ["CBP will release the pouch in five minutes once the Consulate faxes the code"],
                    "hides": ["Adrenaline-laced dread staring at red brake lights backing up toward the Callahan Tunnel"],
                    "must_not_know": ["That Elliot Marcus is already waiting at the Consulate turnstile with David Chen"],
                    "nested_tom": ["Tobias believes Konrad and Kowalski will get the diplomatic clarification code out of Vogel's office before 11:15 AM"],
                },
                "npc_rachel_solis": {
                    "knows": ["Commissioner Calloway's office called about an independent municipal audit board", "Tobias's pouch is stuck in Secondary at Logan"],
                    "falsely_believes": ["Her legal role today ends once Claire relays Tobias through Kendall"],
                    "hides": ["Deep quiet awe seeing how cleanly the coalition interlocks under snow and pressure"],
                    "must_not_know": ["That Dr. David Chen is about to break inside the Swiss Consulate in an hour"],
                    "nested_tom": ["Rachel believes Claire belongs running Massachusetts civic oversight far more than private equity"],
                },
            },
            "cause_and_effect": "Because Bern unsealed Halvorsen's wire (Beat 95) and Dr. Meier's Zurich warrant triggered an Article 80 border flag (Beat 109) -> Federal agents intercept Halvorsen outside Suffolk while CBP Secondary traps Brunner's Basel pouch at Logan -> Claire sets up a Kendall Square foot relay as Konrad and Miriam race for the 11:00 AM Consulate.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Celebrates Halvorsen's arrest loudly and forgets her own financial reality.",
                    "original_chosen_reaction": "Notes dryly she is forty-one with six hundred dollars and unemployed in December, then immediately organizes a Kendall Square foot relay for Tobias's pouch.",
                    "new_light_reframe": "Honors real material scars while cementing Claire's shift from corporate insider to civic ally.",
                    "voice_fingerprint_check": "Dry unsentimental Boston grit ('newly unfrozen to six hundred dollars in checking', 'nobody is letting a Boston snowplow cost Konrad his European life').",
                },
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Yells at federal customs officers and gets detained.",
                    "original_chosen_reaction": "Reads the exact legal trigger causing the CBP Secondary hold (Zurich Article 80 automated flag) and asks cleanly for consular scope code verification.",
                    "new_light_reframe": "Shows Tobias's appellate-clerk composure under extreme time compression.",
                    "voice_fingerprint_check": "Sharp legal-logistical cadence ('automated Bern Article Eighty watch flag popped red', 'verifies in writing that Article Eighty covers Zurich's outgoing server only').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Austere calm under compounding friction — trusting exact statutory distinctions over panic.",
                    "whole_life_pressure": "Thirty-eight minutes until Dr. Vogel convenes at 11:00 AM; ninety-eight minutes to noon.",
                    "sensory_perceptions": {
                        "sight": "Snow dusting Grant Halvorsen's cashmere coat as federal agents step beside him at the curb.",
                        "hearing": "Jet roar behind Tobias's crisp voice on Miriam's speakerphone.",
                        "touch_and_kinesthetics": "Cold wet snowflakes stinging across his knuckles on the iron rail.",
                        "smell": "Diesel plow exhaust and crisp harbor snow.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": ["Beat 54's sleet-soaked run to Chairwoman Hollis — knowing procedural exactness always beats desperation."],
                    "emotions": {"surface_emotion": "steady unhurried calm", "hidden_underlying_emotion": "quiet fierce gratitude watching Claire step straight into the snow for him"},
                    "needs": ["Cross the Charles to Kendall Square immediately and lay the Article 80 scope notice before Dr. Vogel"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free sharp composure focusing squarely on the 11:00 AM Consulate clock.",
                    "whole_life_pressure": "Twenty minutes to reach Kendall Square across slushy Longfellow Bridge traffic.",
                    "sensory_perceptions": {
                        "sight": "Claire already checking Red Line arrival times without hesitating.",
                        "hearing": "Tobias's voice cutting through Terminal E announcements.",
                        "touch_and_kinesthetics": "Cold phone casing gripped tight in her woolen glove.",
                        "smell": "Wet granite and cold snow.",
                        "taste": "Crisp air.",
                    },
                    "triggered_memories": ["Walking down Alder Ridge trail beside Konrad before Keller arrived in Beat 16."],
                    "emotions": {"surface_emotion": "focused bright resolve", "hidden_underlying_emotion": "steady fierce love bracing to meet Elliot Marcus under oath"},
                    "needs": ["Get Konrad to Kendall Square before 10:45 AM and keep Dr. Vogel's hearing steady until Tobias arrives"],
                    "intentions": "Hail a cab straight over the bridge toward Kendall Square.",
                    "internal_monologue": "Claire has Kendall plaza covered. Now I walk into that birch room and hold the floor clean.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded practical grit turning her freed morning into immediate loyalty.",
                    "whole_life_pressure": "Six hundred dollars in checking and a two PM call with Commissioner Calloway's clerk.",
                    "sensory_perceptions": {
                        "sight": "Grant Halvorsen disappearing calmly into the back seat of a grey federal sedan.",
                        "hearing": "Rachel mentioning Calloway's municipal audit board voicemails.",
                        "touch_and_kinesthetics": "Heavy briefcase strap settled solidly across her wool shoulder.",
                        "smell": "Salt slush and winter wind.",
                        "taste": "Cold snow air.",
                    },
                    "triggered_memories": ["Running Beacon Hill errands in her twenties before Meridian ever hired her."],
                    "emotions": {"surface_emotion": "dry practical steel", "hidden_underlying_emotion": "deep surprising peace standing on honest ground"},
                    "needs": ["Stage at Kendall Square so Tobias does not lose five precious minutes to snowbound parking"],
                    "intentions": "Take the Red Line straight across the river with Rachel.",
                    "internal_monologue": "Six hundred bucks and an honest day's sprint. Watch me beat the Callahan Tunnel on the Red Line.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Clear proud relief after surviving three weeks of whistleblower pressure.",
                    "whole_life_pressure": "Checking Dorchester's noon telemetry feed from her phone while backing Claire.",
                    "sensory_perceptions": {
                        "sight": "Snowflakes catching on Claire's dark lapel.",
                        "hearing": "Sarah Alvarez telling Tobias to stay calm at Secondary.",
                        "touch_and_kinesthetics": "Warmth of her gloves gripping her laptop satchel.",
                        "smell": "Cold wet stone.",
                        "taste": "Plain winter air.",
                    },
                    "triggered_memories": ["Sitting in Boston Public Library at midnight Wednesday watching column nine save sixty thousand homes."],
                    "emotions": {"surface_emotion": "bright clear focus", "hidden_underlying_emotion": "fierce gratitude toward this unlikely crew"},
                    "needs": ["Keep Claire's relay smooth and monitor Dorchester's winter meter dashboard"],
                    "intentions": "Follow Claire briskly toward Park Street station.",
                    "internal_monologue": "Halvorsen is in federal custody, Dorchester is warm, and Claire is running the foot relay. Let us bring Konrad home.",
                },
                {
                    "character_id": "npc_sarah_alvarez",
                    "entity_type": "human",
                    "unconscious_effects": "Cool trial-counsel precision keeping Tobias from triggering a customs stall.",
                    "whole_life_pressure": "Needs to upload Judge Callahan's signed vacation order to Claire's bank branch immediately.",
                    "sensory_perceptions": {
                        "sight": "Federal sedan pulling quietly into Pemberton Square snow.",
                        "hearing": "Tobias acknowledging her instruction over the speaker.",
                        "touch_and_kinesthetics": "Crisp signed court order folded inside her inner coat pocket.",
                        "smell": "Wet wool and street salt.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Countless freezing Boston mornings watching arrogant executives realize federal warrants do not care about equity."],
                    "emotions": {"surface_emotion": "unflappable brisk command", "hidden_underlying_emotion": "rare warm respect for Konrad and Miriam's integrity"},
                    "needs": ["Serve Claire's bank branch immediately and stand by for Daniel Kowalski"],
                    "intentions": "Walk straight to the bank's State Street legal desk.",
                    "internal_monologue": "Bank unfrozen by eleven, fees filed by noon. Good luck in Kendall Square, Daniel.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Laser focus holding his ground politely at Terminal E Secondary Inspection.",
                    "whole_life_pressure": "One lane closed in the Callahan Tunnel; every minute past 11:15 risks noon.",
                    "sensory_perceptions": {
                        "sight": "Dr. Brunner's burgundy wax-sealed diplomatic pouch sitting inside a clear CBP security tray behind thick glass.",
                        "hearing": "CBP supervisor explaining the automated Swiss Article 80 hold.",
                        "touch_and_kinesthetics": "Car keys sweating inside his palm.",
                        "smell": "Terminal rubber flooring and wet winter coats.",
                        "taste": "Dry mouth from sprinting.",
                    },
                    "triggered_memories": ["Waiting outside the clerk's shuttered window in Vermont."],
                    "emotions": {"surface_emotion": "polite iron patience", "hidden_underlying_emotion": "burning urgency staring at the wall clock"},
                    "needs": ["Receive Dr. Vogel's written consular scope notice on the CBP supervisor's terminal"],
                    "intentions": "Keep the CBP supervisor ready on the direct consular verification line.",
                    "internal_monologue": "I can literally see the burgundy wax seal through the glass. Come on, Dr. Vogel, send that code.",
                    "offscreen_activity": "Waits calmly at Logan Terminal E Secondary Inspection with the CBP supervisor's direct consular fax number ready.",
                },
            ],
        },
        "screenplay_beat": {"script": s114},
        "player_handoff": {
            "active_dilemma": "Halvorsen is in federal custody and Claire has launched a Kendall Square foot relay, yet Dr. Brunner's Basel pouch sits trapped in Logan Secondary Inspection under an automated Article 80 flag while Elliot Marcus and Dr. David Chen wait at the Swiss Consulate turnstile.",
            "prompt": "Reaching the stark glass foyer of the Swiss Consulate General in Kendall Square at 10:42 AM beside Miriam, Nora, and Daniel Kowalski, how do you meet David Chen and Elliot Marcus before Dr. Vogel opens at eleven?",
        },
    }
    beats.append((p114, b114))

    # =========================================================================
    # BEAT 115: Fri Dec 4, 2026 - 10:42 AM | Swiss Consulate Foyer (Kendall Square) | "The Turnstile Ambush"
    # David Chen (gaunt, facing afternoon federal allocution) and Elliot Marcus confront Konrad and Miriam
    # before 11:00 AM, telegraphing Marcus's surprise rebuttal trap while Nora relays Basel's bridge status.
    # =========================================================================
    p115 = (
        "Advancing twenty minutes across the slushy Longfellow Bridge to 10:42 AM inside the stark glass-and-birch "
        "foyer of the Swiss Consulate General in Kendall Square, I walk straight through security beside Miriam, "
        "Nora, and Daniel Kowalski with zero hesitation even as Dr. David Chen and Elliot Marcus step off the "
        "stainless elevator looking gaunt and cornered ahead of Chen's afternoon federal allocution. Ignoring "
        "Chen's icy hallway sneer completely rather than taking a single ounce of pride bait, I hand Daniel "
        "Kowalski the direct Logan Terminal E Secondary supervisor number Tobias just texted so we can lay the "
        "Zurich-versus-Basel Article Eighty distinction directly onto Dr. Annika Vogel's desk before eleven."
    )
    s115 = "\n".join([
        "INT. SWISS CONSULATE GENERAL FOYER (KENDALL SQUARE) - MORNING",
        "",
        "Cold winter light reflects off steel turnstiles and pale Swiss birch. Dr. David Chen steps off the elevator in a rumpled dark overcoat beside Elliot Marcus, halting directly across Konrad and Miriam's path. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_swiss_consulate_foyer",
            magnitude=50,
            changes={
                "lighting": "stark_white_december_snow_glare_across_birch_and_steel",
                "atmosphere": "icy_pre_hearing_hallway_friction_eighteen_minutes_before_vogel",
                "access_security": "swiss_consulate_general_security_turnstile_cambridge",
            },
            cause="Konrad, Miriam, Nora, and Kowalski confront David Chen and Elliot Marcus outside the hearing room",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=10,
            changes={
                "location": "swiss_consulate_foyer",
            },
            cause="Konrad arrives at the Swiss Consulate eighteen minutes ahead of Vogel's 11:00 AM panel",
        ),
        "",
        "DR. DAVID CHEN",
        "Enjoy the morning breeze off the river, Dr. Lindner, because at twelve-zero-one your European passport becomes a tourist souvenir. Look at Nora standing beside you waving an unaccredited Montpelier committee letter like a victory banner while federal marshals haul Grant Halvorsen down the courthouse steps. You think nobody read page fourteen of your October fifteenth Vermont dossier? Wait until Elliot finishes putting Ms. Hale under oath in eighteen minutes. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_david_chen",
            magnitude=50,
            changes={
                "location": "swiss_consulate_foyer",
                "emotional": "exposed_stung_dread -> bitter_cornered_malice",
                "knowledge_gained": "halvorsen_was_just_arrested_outside_suffolk_superior_court",
            },
            cause="Gaunt ahead of his afternoon federal allocution, Chen lashes out bitterly at Konrad, Nora, and Miriam",
        ),
        "",
        "ELLIOT MARCUS",
        "Keep moving toward the bench room, David; save your breath for two o'clock before the U.S. Attorney. Good morning, Daniel, Ms. Hale. Fair procedural courtesy before Dr. Vogel swears you in: I am not wasting eleven o'clock rehashing Montpelier coffee beans. We just entered a certified copy of your own October seventeenth Ridge Overlook index card and Dorchester's midnight library log to ask Dr. Vogel whether Mr. Lindner ran an unlicensed behavioral laboratory through his girlfriend to beat his October 2028 censure. Oh, and our Zurich liaison already heard Logan Secondary flagged Basel's courier bag under Article Eighty. Good luck clearing customs by noon. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "swiss_consulate_foyer",
                "knowledge_gained": "marcus_plans_to_weaponize_beat_16_index_card_and_dorchester_log_as_unlicensed_lab_claim",
            },
            cause="Elliot Marcus telegraphs his surprise rebuttal angle linking Beat 16's card and Dorchester to Konrad's censure",
        ),
        "",
        "NORA",
        "Funny how a man who spent ten years lecturing graduate students on omitted-variable bias forgot to mention that Amherst and Basel already certified my Montpelier audit this morning, David. Keep walking toward your federal proffer room; my replication dataset just passed four thousand downloads while your April fourteenth spline got laughed out of Massachusetts.",
        "",
        "Chen turns sharply through the frosted double doors without replying. Daniel Kowalski pockets Tobias's CBP supervisor slip cleanly.",
        "",
        "DANIEL KOWALSKI",
        "Classic Marcus intimidation five minutes before the bell, Miriam, do not let him rattle you on that Beat Sixteen card. Wait, look at what Marcus just confirmed by gloating: CBP's automated flag only tripped because Zurich's arrest notice lacks a Basel carve-out line. Nora, confirm Dr. Helene Keller and Dr. Brunner are already live on the Basel audio bridge. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_daniel_kowalski",
            magnitude=25,
            changes={
                "location": "swiss_consulate_foyer",
                "emotional": "calm_methodical_regulatory_precision -> sharp_trial_readiness",
                "knowledge_gained": "cbp_terminal_e_supervisor_code_and_marcus_beat_16_rebuttal_angle",
            },
            cause="Kowalski prepares to present the strict Zurich-only Article 80 scope code to Dr. Vogel at 10:58 AM",
        ),
        "",
        "NORA",
        "Dr. Keller and retired Dr. Brunner just checked in from Basel at sixteen-forty-five Swiss time, live and crystal clear. Dr. Keller says Bern's ninety-day restitution ledger unlocks for final public close at twelve noon sharp, and she has the Basel notary registration number ready to read straight into Dr. Vogel's ear. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "location": "swiss_consulate_foyer",
                "emotional": "luminous_unburdened_sovereignty -> sharp_protective_loyalty",
                "knowledge_gained": "basel_audio_bridge_live_with_notary_registration_number_ready",
            },
            cause="Nora confirms Basel's live bridge and notary code are primed for Vogel's 11:00 AM panel",
        ),
        "",
        "MIRIAM",
        "Let Elliot Marcus bring out Beat Sixteen's white index card in front of Dr. Annika Vogel, Konrad. He thinks quoting 'No parlor tricks, no scores kept, still choosing the room' hurts you? Watch what happens when a Swiss federal prosecutor hears the real dates behind Stowe and Dorchester. Let us go inside.",
    ])
    b115 = {
        "turn_metadata": {
            "beat_id": 115,
            "scene_title": "The Turnstile Ambush",
            "location_id": "loc_swiss_consulate_foyer",
            "in_world_timestamp": "2026-12-04T10:42:00Z",
            "in_world_day_label": "Friday, Dec 04, 2026 - 10:42 AM",
        },
        "author_simulation": {
            "time_step_duration": "20 minutes",
            "calendar_check": "Advances monotonically +20m from 2026-12-04T10:22:00Z to 2026-12-04T10:42:00Z.",
            "why_cut_here": "Pays off Chen's overnight whisper to Elliot Marcus with a sharp hallway ambush and cuts right as the team enters Dr. Vogel's birch hearing room.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Elliot Marcus and David Chen want to shake Miriam and Konrad before 11:00 AM while betting CBP Secondary delays Brunner's Basel pouch past noon.",
                    "what_if_they_fail": "Chen loses his only remaining proffer scapegoat (Konrad's Pages 1-6) ahead of his 2:00 PM federal allocution.",
                    "why_now": "10:42 AM — eighteen minutes before Dr. Annika Vogel gavels the final Censure-Review session open.",
                },
                "value_charge_flip": "psychological_leverage: contested -> sharpened",
                "active_opposition_and_clock": "Elliot Marcus's surprise Beat 16 / Dorchester rebuttal trap + Logan Secondary hold vs. 11:00 AM bell.",
                "someone_behaves_badly": "Dr. David Chen maliciously sneers at Nora's doctorate and mocks Konrad's passport in the Consulate foyer out of sheer cornered spite.",
            },
            "core_problem": "IS: Marcus intends to twist Beat 16's white index card and Dorchester's 79.4% fix into evidence of covert proxy manipulation while CBP holds Brunner's pouch. SHOULD: Empirical chronology and Basel's notary number expose both tactics cleanly.",
            "pressure_and_dilemma": "Miriam must defend her own intellectual independence under hostile oath without letting Marcus trap her into sounding protective of a censured partner.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Dr. Keller is live on the Basel audio bridge holding the Swiss notary registration number ready for 11:00 AM and noon close.",
                },
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "blocked_by_exception",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "Suppressed under Exception #1; Marcus is counting on the Logan Secondary hold preventing Brunner's notarized hash from arriving before noon.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Suppressed under Exception #1 Fifth Amendment silence, yet Chen's raw wounded academic pride is visibly cracking right before the 11:00 AM confrontation.",
                },
            ],
            "who_knows_what": {
                "npc_david_chen": {
                    "knows": ["Halvorsen was just arrested outside Suffolk", "Nora's published audit already passed 4,000 downloads"],
                    "falsely_believes": ["Elliot Marcus's surprise Beat 16 rebuttal trap will rattle Miriam and hold off Brunner's pouch past noon"],
                    "hides": ["Cold panic about his 2:00 PM federal proffer allocution if his attribution to Konrad's Pages 1-6 collapses"],
                    "must_not_know": ["That Dr. Annika Vogel will refuse to let Marcus use a Fifth-Amendment-shielded proffer as a sword without on-record authentication"],
                    "nested_tom": ["Chen believes Nora is gloating over his fall just to settle personal scores"],
                },
                "npc_miriam": {
                    "knows": ["Marcus intends to cite Beat 16's index card and Beat 107's midnight library log as an unlicensed-lab claim"],
                    "falsely_believes": ["Marcus will keep his questioning strictly chronological"],
                    "hides": ["Calm razor focus thrilled that Marcus just handed her the exact opening to contrast Konrad's daylight honesty with Chen's hidden spline"],
                    "must_not_know": ["Whether Tobias has cleared the Callahan Tunnel yet"],
                    "nested_tom": ["Miriam believes Elliot Marcus completely misread why Beat 16's card matters"],
                },
                "npc_nora": {
                    "knows": ["Basel's live bridge is open with Dr. Keller and Dr. Brunner holding the Swiss federal notary registration code"],
                    "falsely_believes": ["Chen will stay silent behind Elliot Marcus throughout the hearing"],
                    "hides": ["Quiet electric pride standing completely unintimidated in front of her former advisor"],
                    "must_not_know": ["That Chen's wounded pride is about to crack inside Vogel's room in fifty minutes"],
                    "nested_tom": ["Nora believes David Chen still cannot bear losing an econometric argument in public"],
                },
            },
            "cause_and_effect": "Because Chen whispered Beat 16's index card and Dorchester's log to Marcus overnight -> Marcus ambushes Konrad and Miriam at the Consulate turnstile -> Miriam walks into Dr. Vogel's birch room fully forewarned while Nora confirms Basel's live notary bridge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_david_chen",
                    "obvious_cliche_reaction": "Apologizes meekly to Nora before his federal plea.",
                    "original_chosen_reaction": "Sneers bitterly about Konrad's European passport and Nora's Montpelier committee, clinging to petty academic superiority even while ruined.",
                    "new_light_reframe": "Sets up his realistic pride fracture in Beat 118 without turning him into a cartoon villain.",
                    "voice_fingerprint_check": "Wounded Ivy-League venom ('your European passport becomes a tourist souvenir', 'waving an unaccredited Montpelier committee letter').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Loses her temper screaming at Chen in the lobby.",
                    "original_chosen_reaction": "Slices straight through his sneer with an omitted-variable-bias joke and her 4,000-download audit count.",
                    "new_light_reframe": "Demonstrates Nora's full Season 2 graduation into sovereign econometric stature.",
                    "voice_fingerprint_check": "Dry quantitative razor ('omitted-variable bias', 'four thousand downloads while your April fourteenth spline got laughed out').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Unruffled stillness refusing every drop of Chen's pride bait.",
                    "whole_life_pressure": "Eighteen minutes to Dr. Vogel's 11:00 AM opening bell.",
                    "sensory_perceptions": {
                        "sight": "David Chen's grey-shadowed eyes and rumpled collar under stark Consulate LEDs.",
                        "hearing": "Nora's crisp calm takedown of her former advisor.",
                        "touch_and_kinesthetics": "October 21 censure folder resting flat against his left ribs.",
                        "smell": "Cold glass, birch paneling, and winter wool.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 72's Back Bay glass atrium when Chen still looked untouchable."],
                    "emotions": {"surface_emotion": "austere steady calm", "hidden_underlying_emotion": "quiet protective pride watching Miriam and Nora stand utterly unafraid"},
                    "needs": ["Enter the birch hearing room at 10:58 AM and get CBP's Zurich-vs-Basel scope notice sent immediately"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free lucid confidence turning Marcus's threat straight into daylight proof.",
                    "whole_life_pressure": "About to take a formal Swiss consular oath under hostile cross-examination.",
                    "sensory_perceptions": {
                        "sight": "Elliot Marcus's glossy leather trial binder tucked under his arm.",
                        "hearing": "Kowalski confirming Basel's live bridge.",
                        "touch_and_kinesthetics": "Warm steady pulse in her wrists as she smooths her coat.",
                        "smell": "Fresh pine-scented floor soap and snowmelt.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Sitting on the sunlit granite bench at Alder Ridge Overlook in Beat 16 writing eleven clean words on an index card."],
                    "emotions": {"surface_emotion": "cool unhurried poise", "hidden_underlying_emotion": "bright fearless certainty"},
                    "needs": ["Step into Dr. Vogel's room cleanly and dismantle Marcus's unlicensed-lab fantasy on the tape"],
                    "intentions": "Walk straight into the birch hearing room beside Konrad.",
                    "internal_monologue": "Beat Sixteen's card is the strongest proof I have. Put me in the chair, Elliot.",
                },
                {
                    "character_id": "npc_david_chen",
                    "entity_type": "human",
                    "unconscious_effects": "Raw humiliated academic pride rubbing hard against his suppressed Belmont attribution trigger.",
                    "whole_life_pressure": "Federal criminal proffer allocution at 2:00 PM sharp across the river.",
                    "sensory_perceptions": {
                        "sight": "Nora looking right through him without a trace of student deference.",
                        "hearing": "Four thousand downloads stinging worse than the federal indictment.",
                        "touch_and_kinesthetics": "Cold perspiration under his rumpled wool overcoat.",
                        "smell": "Sharp floor polish and stale coffee.",
                        "taste": "Bitter antacid.",
                    },
                    "triggered_memories": ["His Belmont Chair portrait hanging in New Haven before November."],
                    "emotions": {"surface_emotion": "icy sneering disdain", "hidden_underlying_emotion": "burning dread that Marcus cannot hold off noon"},
                    "needs": ["Keep his proffer blame pinned on Konrad's 2024 Pages 1-6 long enough to survive 2:00 PM"],
                    "intentions": "Take his seat at Marcus's table inside the hearing room.",
                    "internal_monologue": "Four thousand downloads. Just hold the clock past twelve, Elliot, that is all we need.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Complete post-audit sovereignty free of every lingering mentor shadow.",
                    "whole_life_pressure": "Keeping Basel's encrypted audio link rock-solid through noon.",
                    "sensory_perceptions": {
                        "sight": "Chen flinching faintly at the phrase 'omitted-variable bias'.",
                        "hearing": "Dr. Keller's calm Swiss chime confirming readiness in her earbud.",
                        "touch_and_kinesthetics": "Warm tablet frame held steady against her hip.",
                        "smell": "Cold lobby air.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 87's DPU hearing room when Chen's own whiteboard subscript buried his spline."],
                    "emotions": {"surface_emotion": "cool razor poise", "hidden_underlying_emotion": "fierce protective joy backing Miriam and Konrad"},
                    "needs": ["Keep Dr. Keller and Dr. Brunner synchronized live on the Consulate console"],
                    "intentions": "Take the audio-bridge bench beside Kowalski.",
                    "internal_monologue": "David has nothing left except bluster. Basel is live and ready.",
                },
                {
                    "character_id": "npc_daniel_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned courtroom calm spotting the exact procedural path to unlock CBP Secondary.",
                    "whole_life_pressure": "Sixteen minutes to persuade austere Dr. Annika Vogel to transmit a strictly factual Article 80 scope line to Logan.",
                    "sensory_perceptions": {
                        "sight": "Tobias's neatly texted CBP supervisor line glowing on his phone.",
                        "hearing": "Marcus's overconfident parting jab about Logan customs.",
                        "touch_and_kinesthetics": "Smooth worn handle of his legal satchel.",
                        "smell": "Birch woodwork and winter wool.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Reading Dr. Vogel's steel-cold rigor on Wednesday afternoon."],
                    "emotions": {"surface_emotion": "dry methodical steadiness", "hidden_underlying_emotion": "sharp tactical focus"},
                    "needs": ["Put the CBP Zurich-vs-Basel verification straight before Dr. Vogel at 10:58 AM"],
                    "intentions": "Lead the party smoothly into the birch hearing room.",
                    "internal_monologue": "Vogel hates sloppy jurisdiction even more than Marcus loves delays. Use that straight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s115},
        "player_handoff": {
            "active_dilemma": "Elliot Marcus has telegraphed his Beat 16 / Dorchester proxy-lab rebuttal attack and is openly banking on Logan Secondary holding Dr. Brunner's Basel pouch past noon.",
            "prompt": "Stepping into Dr. Annika Vogel's birch hearing room at 10:58 AM as Basel's live audio bridge connects, what exact procedural move do you and Daniel Kowalski place before Dr. Vogel?",
        },
    }
    beats.append((p115, b115))

    # =========================================================================
    # BEAT 116: Fri Dec 4, 2026 - 10:58 AM | Swiss Consulate Hearing Room | "The Birch Table"
    # Vogel opens the final Censure-Review session; Konrad refuses to beg for any extension or censure cut,
    # Kowalski lays the strict Zurich-vs-Basel Article 80 CBP scope request before Vogel's rigor, and Vogel
    # dispatches her attaché's factual clarification to Logan while swearing Miriam in first at 11:00 AM sharp!
    # =========================================================================
    p116 = (
        "Advancing sixteen minutes to 10:58 AM inside Dr. Annika Vogel's stark birch hearing room as the wall clock "
        "ticks toward eleven and Dr. Helene Keller's encrypted Basel bridge opens quietly beside the consular "
        "stenographer, I take my chair beside Daniel Kowalski and place my October twenty-first Bern censure order "
        "face-up on the pale wood. Looking Dr. Vogel cleanly in the eye before Elliot Marcus can speak, I state "
        "for the permanent Swiss tape that I ask for zero reduction of my October 2028 censure and zero extension "
        "past twelve-zero-zero noon, asking only that the Consulate transmit one plain statutory fact to Logan "
        "Terminal E Secondary Inspection: Bern's Article Eighty arrest warrant seals Zurich's outgoing server, "
        "not retired Dr. Heinrich Brunner's notarized Basel incoming pouch."
    )
    s116 = "\n".join([
        "INT. SWISS CONSULATE HEARING ROOM (CAMBRIDGE) - MORNING",
        "",
        "Cold white light fills the austere birch room. Senior Deputy Prosecutor Dr. Annika Vogel checks her silver wristwatch against the wall clock: 10:58 AM. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_swiss_consulate_cambridge",
            magnitude=50,
            changes={
                "lighting": "stark_friday_midmorning_snowlight_over_pale_birch_table",
                "atmosphere": "razor_austere_final_hour_before_article_12_noon_cutoff",
                "access_security": "accredited_swiss_consular_inquiry_room_cambridge",
            },
            cause="Dr. Annika Vogel opens the final Friday Censure-Review session with sixty-two minutes to noon",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "swiss_consulate_cambridge",
                "emotional": "disciplined_silent_observation -> austere_unflinching_candor",
            },
            cause="Konrad places his October 2028 censure order face-up and asks for zero clock extension or favors",
        ),
        "",
        "DR. ANNIKA VOGEL",
        "Record open at ten-fifty-eight Eastern, Bern Censure-Review Docket 2026-4418, final session. Note for the tape: Zurich's outgoing 2024 mail archive remains sealed under Swiss Federal Court Article Eighty pending criminal processing of Martin Lindqvist's arrested deputy. Accordingly, this panel's routine primary-archive verification stands legally suspended under Exception One, and unless Dr. Heinrich Brunner's physically notarized Basel incoming hash reaches this table before twelve-zero-zero noon, Article Twelve's permanent European research bar transmits automatically. And Mr. Lindner, I note your statement: your October 2028 two-year censure remains legally final regardless of noon's outcome.",
        "",
        "ELLIOT MARCUS",
        "Objection, Dr. Vogel! Counsel Kowalski is trying to use this Consulate as a private customs courier for an unauthenticated bag sitting at Logan Airport. Federal border inspection operates independently; we demand Ms. Miriam Hale take the rebuttal witness chair at eleven-zero-zero sharp without any consular side-channel interference!",
        "",
        "DR. HELENE KELLER (OVER SPEAKER)",
        "Dr. Vogel, Helene Keller speaking from Basel alongside retired Dr. Heinrich Brunner strictly for Bern's public restitution ledger, reiterating zero Basel funding or sponsorship for Mr. Lindner prior to October 2028. Swiss Federal Notary registration number BS-4491-Z seals Dr. Brunner's independent Beat Eighteen incoming archive from September eighteenth, 2024. That physical pouch cleared Swiss outbound diplomacy legally last night and is wholly outside Dr. Lukas Meier's Zurich arrest warrant. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=25,
            changes={
                "location": "basel_live_consulate_audio_bridge",
                "emotional": "austere_vindicated_command -> razor_precise_statutory_clarity",
            },
            cause="Dr. Keller puts Swiss Federal Notary code BS-4491-Z onto Vogel's record while upholding Hard Invariant #1",
        ),
        "",
        "Dr. Annika Vogel studies Elliot Marcus with cold, unhurried Swiss distaste, then signs one crisp blue diplomatic slip and hands it to her seated consular attaché.",
        "",
        "DR. ANNIKA VOGEL",
        "Sit down, Mr. Marcus. This Consulate does not expedite private couriers, nor does it permit an American customs computer to misread a Swiss federal arrest warrant. Attaché Weber, transmit one single factual verification to Logan Terminal E Secondary Supervisor immediately: Federal Warrant Bern-4418-Z covers Zurich outgoing servers exclusively and places zero legal hold upon Basel Notary Seal BS-4491-Z. No favors, no priority escort, strictly accurate Swiss law. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_annika_vogel",
            magnitude=50,
            changes={
                "emotional": "cold_impressed_prosecutorial_rigor -> austere_unsparing_jurisdictional_precision",
                "knowledge_gained": "basel_notary_code_bs_4491_z_is_legally_outside_zurich_article_80_warrant",
            },
            cause="Vogel refuses favors yet enforces exact Swiss statutory boundaries by transmitting factual scope clearance to Logan CBP",
        ),
        "",
        "The wall clock clicks sharply onto 11:00 AM. Vogel turns her cool gaze straight toward Miriam.",
        "",
        "DR. ANNIKA VOGEL",
        "And Mr. Marcus gets his schedule to the second: this clock does not pause for Boston snowstorms. Ms. Miriam Hale, step forward to the rebuttal chair and take your oath. You have the witness, Mr. Marcus; keep it factual or I will cut your microphone myself.",
    ])
    b116 = {
        "turn_metadata": {
            "beat_id": 116,
            "scene_title": "The Birch Table",
            "location_id": "loc_swiss_consulate_cambridge",
            "in_world_timestamp": "2026-12-04T10:58:00Z",
            "in_world_day_label": "Friday, Dec 04, 2026 - 10:58 AM",
        },
        "author_simulation": {
            "time_step_duration": "16 minutes",
            "calendar_check": "Advances monotonically +16m from 2026-12-04T10:42:00Z to 2026-12-04T10:58:00Z (Clock 3 opening bell).",
            "why_cut_here": "Locks in Vogel's unsparing Swiss fairness (transmitting strictly factual Article 80 scope to Logan while refusing to pause the 11:00 AM clock) and cuts at the exact moment Miriam takes the rebuttal witness chair.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and Kowalski want Dr. Vogel to send accurate Swiss statutory scope to Logan CBP; Marcus wants to block customs clearance and break Miriam under oath.",
                    "what_if_they_fail": "Brunner's pouch stays frozen until 12:30 PM and Article 12 bars Konrad for life.",
                    "why_now": "10:58 AM — two minutes before 11:00 AM oath and sixty-two minutes before noon.",
                },
                "value_charge_flip": "customs_clearance: blocked -> live_race",
                "active_opposition_and_clock": "Elliot Marcus's hostile examination + Callahan Tunnel snow vs. 12:00:00 PM hard cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Article 80 still legally suppresses Vogel's Zurich verification while Boston snow delays the Basel pouch. SHOULD: Accurate Swiss law releases Basel's pouch without bending the noon clock by one second.",
            "pressure_and_dilemma": "Even with Vogel transmitting the factual scope code, Miriam must survive Elliot Marcus's hostile rebuttal live while Tobias battles snowbound tunnel traffic.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "firing",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Dr. Keller fires her public-accountability oath live from Basel to read Notary Seal BS-4491-Z onto the open record while strictly upholding Hard Invariant #1 (zero Basel support for Konrad before Oct 2028).",
                },
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "blocked_by_exception",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "Remains formally suppressed under Exception #1 until Brunner's physical notarized pouch crosses this birch table before 12:00 PM.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Remains suppressed under Fifth Amendment silence while Chen sits ten feet away beside Marcus.",
                },
            ],
            "who_knows_what": {
                "npc_annika_vogel": {
                    "knows": [
                        "Basel Notary Seal BS-4491-Z sits outside Dr. Meier's Zurich Article 80 warrant",
                        "Konrad asked for zero extension of the noon clock and zero reduction of his October 2028 censure",
                    ],
                    "falsely_believes": ["Elliot Marcus's rebuttal witness examination will be routine character impeachment"],
                    "hides": ["Cold sharp admiration for Konrad's refusal to beg or ask for special treatment"],
                    "must_not_know": ["That Chen's own pride is about to crack over his Fifth Amendment proffer in twenty minutes"],
                    "nested_tom": ["Vogel believes Elliot Marcus tried to hide behind a CBP clerical error rather than win on evidence"],
                },
                "npc_helene_keller": {
                    "knows": ["Vogel's attaché just transmitted the factual Article 80 scope notice to Logan Terminal E"],
                    "falsely_believes": ["The pouch will reach Kendall Square with fifteen minutes to spare"],
                    "hides": ["Austere protective steadiness beside retired Dr. Brunner waiting for noon's restitution close"],
                    "must_not_know": ["How severely the Callahan Tunnel lane closure is slowing Tobias right now"],
                    "nested_tom": ["Keller believes Dr. Vogel's Swiss rigor guarantees clean authentication the second that wax seal hits birch"],
                },
                "npc_miriam": {
                    "knows": ["Vogel freed the CBP scope code and is now swearing her in at 11:00 AM sharp"],
                    "falsely_believes": ["Marcus will begin gently before raising Beat 16's index card"],
                    "hides": ["Cool fearless clarity stepping into the rebuttal chair completely unconditioned and unafraid"],
                    "must_not_know": ["Exact minute Tobias clears Logan Secondary"],
                    "nested_tom": ["Miriam believes Dr. Annika Vogel respects unadorned empirical truth above courtroom theatrics"],
                },
            },
            "cause_and_effect": "Because Konrad asks for zero clock favors and Dr. Keller puts Basel Notary Seal BS-4491-Z on the tape -> Dr. Annika Vogel sends strictly factual Article 80 scope clearance to Logan CBP while holding the 11:00 AM schedule rigid -> Miriam steps into the rebuttal chair as Tobias's tunnel race begins.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_annika_vogel",
                    "obvious_cliche_reaction": "Dramatically pauses the noon deadline out of sympathy for Konrad.",
                    "original_chosen_reaction": "Refuses to pause the clock by one second, sends strictly factual Swiss statutory scope to CBP without priority favors, and warns Marcus she will cut his microphone if he grandstands.",
                    "new_light_reframe": "Keeps Dr. Vogel fiercely credible as an unsparing Swiss prosecutor rather than a convenient ally.",
                    "voice_fingerprint_check": "Austere Swiss precision ('No favors, no priority escort, strictly accurate Swiss law', 'this clock does not pause for Boston snowstorms').",
                },
                {
                    "character_id": "npc_helene_keller",
                    "obvious_cliche_reaction": "Pleads emotionally for Konrad's European future.",
                    "original_chosen_reaction": "Opens with her zero-funding compliance disclaimer and supplies Swiss Federal Notary code BS-4491-Z in two crisp sentences.",
                    "new_light_reframe": "Honors trg_bern_restitution_ledger Hard Invariant #1 to the letter.",
                    "voice_fingerprint_check": "Basel trustee formality ('Swiss Federal Notary registration number BS-4491-Z', 'wholly outside Dr. Lukas Meier's Zurich arrest warrant').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete inner equilibrium — no hidden levers, no bargains, facing noon wholly unarmored.",
                    "whole_life_pressure": "Sixty minutes until Article 12 fires automatically if Boston snow beats Tobias.",
                    "sensory_perceptions": {
                        "sight": "Attaché Weber striding briskly out to the consular dispatch terminal with Vogel's blue slip.",
                        "hearing": "The wall clock clicking squarely onto eleven-zero-zero.",
                        "touch_and_kinesthetics": "Flat matte paper of his October 21 censure order under his fingers.",
                        "smell": "Birch wood and winter radiator heat.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 39's Wednesday Bern tribunal — recognizing how much calmer truth feels when you own every scar upfront."],
                    "emotions": {"surface_emotion": "austere unblinking poise", "hidden_underlying_emotion": "deep quiet pride watching Miriam step up to the chair"},
                    "needs": ["Let Miriam stand wholly in her own voice without steering a single glance"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_annika_vogel",
                    "entity_type": "human",
                    "unconscious_effects": "Unsparing Swiss federal rigor refusing both American prosecutorial shortcuts and sentimental extensions.",
                    "whole_life_pressure": "Bern Ministry of Justice expects her signed provenance order transmitted by 18:15 CET.",
                    "sensory_perceptions": {
                        "sight": "Konrad's October 21 censure order lying flat and unexcused right in front of him.",
                        "hearing": "Dr. Helene Keller's crisp Basel notary verification over the speaker.",
                        "touch_and_kinesthetics": "Smooth steel barrel of her fountain pen tapping once on her blotter.",
                        "smell": "Fresh printer toner and pale birch.",
                        "taste": "Mineral water.",
                    },
                    "triggered_memories": ["Her mentor in Bern teaching her that a prosecutor's job is clean provenance, never easy convictions."],
                    "emotions": {"surface_emotion": "glacial procedural impartiality", "hidden_underlying_emotion": "quiet sharp respect for Konrad's discipline"},
                    "needs": ["Hear Miriam Hale's rebuttal testimony cleanly and enforce the exact 12:00:00 PM cutoff"],
                    "intentions": "Keep Marcus on a tight factual leash while watching Miriam's testimony closely.",
                    "internal_monologue": "Zero favors, zero shortcuts. If Brunner's notarized seal lands before twelve, I will read every line; if not, the law stands.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free grounded clarity stepping into the rebuttal witness chair.",
                    "whole_life_pressure": "Elliot Marcus holds Beat 16's card and Dorchester's midnight log ten feet away.",
                    "sensory_perceptions": {
                        "sight": "Dr. Vogel's sharp grey eyes studying her honestly across pale birch.",
                        "hearing": "The quiet click of the consular stenographer's keys warming up.",
                        "touch_and_kinesthetics": "Cool wooden armrests under both steady forearms.",
                        "smell": "Birch polish and cold wool.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 58's AARC chair when Martin Lindqvist tried the same game and broke against June Stowe affidavits."],
                    "emotions": {"surface_emotion": "composed ethnographic poise", "hidden_underlying_emotion": "fierce serene resolve"},
                    "needs": ["Put the complete unvarnished truth of October 15, Beat 16, June Stowe, and Dorchester onto Vogel's permanent tape"],
                    "intentions": "Take the oath cleanly and meet Elliot Marcus's first thrust head-on.",
                    "internal_monologue": "Raise your right hand, tell the whole clean truth, and let Marcus break his teeth on real dates.",
                },
                {
                    "character_id": "npc_david_chen",
                    "entity_type": "human",
                    "unconscious_effects": "Rising brittle agitation seeing Vogel send the CBP scope notice straight out the door.",
                    "whole_life_pressure": "Three hours until his 2:00 PM federal proffer hearing.",
                    "sensory_perceptions": {
                        "sight": "Attaché Weber disappearing briskly with Vogel's signed blue slip.",
                        "hearing": "Dr. Keller's calm voice reading the Basel notary code.",
                        "touch_and_kinesthetics": "Stiff fingers pressing flat against his legal pad.",
                        "smell": "Warm radiator air.",
                        "taste": "Metallic dry tension.",
                    },
                    "triggered_memories": ["April 14 late night when he pasted Lindqvist's k = 0.142 exponent straight into Beacon Grid."],
                    "emotions": {"surface_emotion": "rigid pinched focus", "hidden_underlying_emotion": "growing terror that Brunner's pouch will beat noon"},
                    "needs": ["Watch Marcus dismantle Miriam and discredit Konrad's Vermont discipline before noon"],
                    "intentions": "Slide a handwritten note about Dorchester's midnight library log across to Elliot Marcus.",
                    "internal_monologue": "She cleared the customs hold. Break Hale on the witness stand now, Elliot, before that car makes the bridge.",
                },
                {
                    "character_id": "npc_daniel_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran satisfaction watching Vogel enforce exact Swiss statutory law.",
                    "whole_life_pressure": "Keeping Marcus inside strict evidentiary bounds while Tobias races the tunnel.",
                    "sensory_perceptions": {
                        "sight": "Miriam raising her right hand completely unruffled.",
                        "hearing": "Vogel putting Marcus on a short microphone leash.",
                        "touch_and_kinesthetics": "Pen poised above his yellow legal pad.",
                        "smell": "Birch and faint coffee.",
                        "taste": "Black roast.",
                    },
                    "triggered_memories": ["Watching great witnesses turn hostile cross-examinations into their own closing arguments."],
                    "emotions": {"surface_emotion": "dry steady vigilance", "hidden_underlying_emotion": "quiet confidence in Miriam"},
                    "needs": ["Object only when Marcus misstates record dates and let Miriam own the room"],
                    "intentions": "Listen razor-sharp as Marcus opens his rebuttal examination.",
                    "internal_monologue": "The scope slip is on its way to Terminal E. Now let Miriam show Dr. Vogel who she is.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Calm alert loyalty monitoring both the Basel audio bridge and Tobias's text feed.",
                    "whole_life_pressure": "Keeping her phone silenced face-up beside the console for Tobias's release ping.",
                    "sensory_perceptions": {
                        "sight": "Her published replication audit binder resting visibly on Dr. Vogel's desk corner.",
                        "hearing": "Basel's open audio line humming cleanly.",
                        "touch_and_kinesthetics": "Cool edge of her phone lighting silently on her lap.",
                        "smell": "Birch and winter wool.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 109's sunlit corridor when her Rule 9 committee stamped through."],
                    "emotions": {"surface_emotion": "cool attentive stillness", "hidden_underlying_emotion": "fierce quiet rooting for Tobias to beat the tunnel"},
                    "needs": ["Wait for Tobias's customs-cleared ping and keep Basel's audio line clean"],
                    "intentions": "Monitor the Basel bridge silently.",
                    "internal_monologue": "Scope slip sent at eleven-zero-one. Come on, Tobias, grab that wax-sealed bag and drive.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline-sharp sprint focus the instant CBP's consular terminal pings.",
                    "whole_life_pressure": "Fifty-five minutes to clear the snow-choked Callahan Tunnel and Charles River.",
                    "sensory_perceptions": {
                        "sight": "The CBP supervisor reading Attaché Weber's incoming Swiss consular code.",
                        "hearing": "The metallic click of the Secondary security drawer unlocking.",
                        "touch_and_kinesthetics": "Heavy burgundy-wax-sealed Basel pouch finally landing in his gloved hands.",
                        "smell": "Cold Terminal E air rushing past sliding doors.",
                        "taste": "Cold snow air.",
                    },
                    "triggered_memories": ["Telling Konrad at dawn he would not drop this pouch."],
                    "emotions": {"surface_emotion": "fierce laser focus", "hidden_underlying_emotion": "exhilarated grit racing the clock"},
                    "needs": ["Reach Nora's winter car and beat the snowbound Callahan Tunnel to Kendall Square"],
                    "intentions": "Sprint straight out to the commercial lane and text Claire his live location.",
                    "internal_monologue": "Pouch in hand at eleven-zero-six! Tunnel is red on the map, Claire, meet me at Kendall plaza!",
                    "offscreen_activity": "Receives Dr. Brunner's released Basel pouch from Logan Secondary at 11:06 AM and plunges into snow-jammed Callahan Tunnel traffic.",
                },
            ],
        },
        "screenplay_beat": {"script": s116},
        "player_handoff": {
            "active_dilemma": "Dr. Annika Vogel transmitted strictly factual Article 80 scope clearance to Logan Terminal E yet refuses to pause her 11:00 AM schedule; Miriam Hale now sits under oath facing Elliot Marcus's surprise Beat 16 / Dorchester proxy-lab ambush.",
            "prompt": "Watching silently from the counsel table at 11:12 AM as Elliot Marcus lays Beat Sixteen's white index card and Boston Public Library's midnight log directly in front of Miriam under oath, how do you hold the floor steady?",
        },
    }
    beats.append((p116, b116))

    return beats


def build_beats_117_to_120() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 117-120 (Episode 2: Miriam Under Oath & The Noon Bell)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 117: Fri Dec 4, 2026 - 11:12 AM | Swiss Consulate Hearing Room | "The Hostile Rebuttal"
    # Elliot Marcus springs Chen's Beat 16 index card + Dorchester proxy-lab ambush on Miriam Hale under oath;
    # 100%-trigger-free Miriam dismantles it cleanly with June Stowe dates and Beat 107's six-foot BPL wall.
    # =========================================================================
    p117 = (
        "Advancing fourteen minutes to 11:12 AM inside the hushed Swiss Consulate hearing room as Elliot Marcus "
        "rises with a laminated copy of Beat Sixteen's creased white index card and Boston Public Library's "
        "Wednesday night sign-in sheet to accuse me of using Miriam as an unlicensed behavioral proxy around my "
        "October 2028 censure, I keep my hands folded completely motionless on the birch table without signaling "
        "Miriam by a single blink or nod. Trusting her unconditioned voice completely before Dr. Annika Vogel, "
        "I watch Miriam take Marcus's sharpest blow head-on and turn the chronology of Stowe and Dorchester right "
        "back toward Dr. David Chen's table."
    )
    s117 = "\n".join([
        "INT. SWISS CONSULATE HEARING ROOM (CAMBRIDGE) - MORNING",
        "",
        "Snow ghosts past frosted panes. Elliot Marcus lays two printed sheets squarely in front of Miriam on the birch witness stand.",
        "",
        "ELLIOT MARCUS",
        "Ms. Hale, let us stay strictly on your own field record. On October fifteenth in Vermont, Dr. Lindner secretly procured your private Montpelier coffee roast to run a social-gravity test on you. Two days later you signed a white card reading 'No parlor tricks. No scores kept. Still choosing the room.' Yet six weeks later, while he sits barred under Swiss censure from advising American utilities, you enter Boston Public Library at eleven-twenty PM right beside him and hand Meridian's former coder the exact Dorchester fix that beats NEBS. Did Dr. Lindner use you as an unlicensed Vermont laboratory and a covert Boston proxy?",
        "",
        "Miriam studies Marcus's two printed sheets calmly, then faces Dr. Annika Vogel.",
        "",
        "MIRIAM",
        "Dr. Vogel, I am an empirical anthropologist, so let us put hard dates onto your tape. First, on October fifteenth Konrad ran a clumsy parlor coffee test on me. I caught it in thirty seconds, named it to his face, and retired every parlor compact aloud on October seventeenth on that white card. It did not hide an experiment, Mr. Marcus; it ended one permanently.",
        "Second, my Stowe dairy-coop shared-farm meter ledger is timestamped June fourteenth, 2026, certified with prejudice by the American Anthropological Review Council in October. I met Konrad Lindner on October fifteenth, four full months after Stowe was archived. You cannot ghost-engineer fieldwork four months before meeting the ethnographer. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "razor_lucid_resolve -> luminous_ethnographic_command",
                "social_relational": "dismantled_marcus_hostile_rebuttal_on_permanent_swiss_consular_record",
            },
            cause="Miriam anchors Vogel's stenographic tape in indisputable June 2026 Stowe dates and Beat 107's physical six-foot wall",
        ),
        "",
        "ELLIOT MARCUS",
        "Come now, Ms. Hale, you live with the man! You expect a Swiss prosecutor to believe he never steered your Boston fix?",
        "",
        "MIRIAM",
        "Check Boston Public Library's security cameras for eleven-twenty PM Wednesday: Konrad stood six full feet back by a stone windowsill with his coat on, never touching a keyboard while Nora Lindholm pulled column nine off Boston's CSV pipe and I read my own June Stowe protocol aloud.",
        "And if you want to ask why I still choose the same room as Konrad Lindner, look across the aisle at your client. Konrad owned his six 2024 pages in daylight, asked Bern for zero days off October 2028, and stayed behind glass so sixty thousand Dorchester homes stayed warm cleanly. Dr. David Chen hid Martin Lindqvist's Page Seventeen behind a fake weather spline, froze his student's doctorate, and took the Fifth the second his equation cracked. That is the difference between a scholar who paid his debt and a fraud seeking a scapegoat. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_annika_vogel",
            magnitude=25,
            changes={
                "emotional": "austere_unsparing_jurisdictional_precision -> cold_sharp_scrutiny_of_chen_proffer",
                "knowledge_gained": "miriam_stowe_meter_ledger_predates_konrad_by_four_months_and_konrad_honored_six_foot_wall",
            },
            cause="Miriam's unadorned chronological proof strips away Marcus's proxy claim and turns Vogel's scrutiny straight onto Chen",
        ),
        "",
        "Dr. David Chen pushes back sharply in his birch chair, color flooding his collar as Elliot Marcus grabs his sleeve.",
        "",
        "DR. ANNIKA VOGEL",
        "Enough cross-talk, Mr. Marcus; your witness has answered completely. Now since Ms. Hale just raised the exact evidentiary defect sitting in front of me, Mr. Marcus, step back to your table. We are addressing Dr. David Chen's sworn American proffer right now. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_david_chen",
            magnitude=50,
            changes={
                "emotional": "bitter_cornered_malice -> stung_exposed_volatility",
            },
            cause="Miriam's public comparison before Vogel cracks Chen's brittle self-control right as Vogel pivots to his proffer",
        ),
    ])
    b117 = {
        "turn_metadata": {
            "beat_id": 117,
            "scene_title": "The Hostile Rebuttal",
            "location_id": "loc_swiss_consulate_cambridge",
            "in_world_timestamp": "2026-12-04T11:12:00Z",
            "in_world_day_label": "Friday, Dec 04, 2026 - 11:12 AM",
        },
        "author_simulation": {
            "time_step_duration": "14 minutes",
            "calendar_check": "Advances monotonically +14m from 2026-12-04T10:58:00Z to 2026-12-04T11:12:00Z.",
            "why_cut_here": "Pays off Miriam's 100%-trigger-free moral stature under Marcus's nastiest cross-examination and cuts right as Vogel turns her prosecutorial blade directly onto David Chen's proffer.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Elliot Marcus tries to paint Miriam as Konrad's covert behavioral proxy; Miriam wants Dr. Vogel's permanent tape to reflect indisputable chronology and integrity.",
                    "what_if_they_fail": "Vogel views Dorchester as a back-channel violation of Konrad's October 2028 censure, sealing Article 12 even before noon.",
                    "why_now": "11:12 AM — forty-eight minutes before noon while Tobias fights Callahan Tunnel snow.",
                },
                "value_charge_flip": "rebuttal_pressure: hostile_attack -> turned_straight_onto_chen",
                "active_opposition_and_clock": "Elliot Marcus's cross-examination + ticking 12:00 PM Article 12 clock.",
                "someone_behaves_badly": "Elliot Marcus demeans Miriam's intellectual agency ('you live with the man!') trying to reduce an accredited anthropologist to a puppet.",
            },
            "core_problem": "IS: Marcus exploits personal intimacy to smear legitimate fieldwork as covert proxy engineering. SHOULD: Hard timestamps (June 14 Stowe vs. Oct 15 meeting) and Beat 107's six-foot compliance wall settle agency cleanly.",
            "pressure_and_dilemma": "Miriam must neither disown Konrad nor soften his real October 15 parlor mistake — telling the exact unvarnished truth is the only path Dr. Vogel will trust.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Basel audio bridge stays silent and lawful during American witness testimony ahead of noon close.",
                },
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "blocked_by_exception",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "Still awaiting Dr. Brunner's physical notarized Basel pouch from snowbound Boston traffic.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Miriam's direct comparison between Konrad's candor and Chen's fake weather spline pushes Chen right up against the breaking point of his Fifth Amendment shield.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Her June 14 Stowe timestamp and Beat 107's six-foot BPL compliance wall dismantled Marcus's proxy claim cleanly before Vogel"],
                    "falsely_believes": ["Her testimony merely bought Tobias twenty more minutes"],
                    "hides": ["Fierce quiet satisfaction watching Dr. Vogel turn straight toward David Chen's proffer"],
                    "must_not_know": ["Exact intersection Tobias just reached after clearing the Callahan Tunnel"],
                    "nested_tom": ["Miriam believes Dr. Vogel recognized immediately that Marcus had zero empirical evidence"],
                },
                "npc_annika_vogel": {
                    "knows": ["Miriam's Stowe protocol predates Konrad by four months and Konrad observed a six-foot physical firewall at BPL"],
                    "falsely_believes": ["Marcus may voluntarily withdraw Chen's contested proffer once challenged on sword-and-shield symmetry"],
                    "hides": ["Sharp Swiss disdain for lawyers who try to smear credible scholars with domestic insinuations"],
                    "must_not_know": ["How close Tobias actually is to Kendall Square right now"],
                    "nested_tom": ["Vogel believes David Chen is hiding mathematical fraud behind American Fifth Amendment phrasing"],
                },
                "npc_david_chen": {
                    "knows": ["Miriam just publicly contrasted his Fifth Amendment weather spline with Konrad's candor right in front of Vogel and Nora"],
                    "falsely_believes": ["Elliot Marcus can still keep his proffer statement on the Swiss record without Chen taking direct questions"],
                    "hides": ["Boiling wounded pride threatening to override his own defense lawyer's hand on his sleeve"],
                    "must_not_know": ["That Vogel is about to force an explicit retraction-or-exclusion ultimatum on his April 14 derivation"],
                    "nested_tom": ["Chen believes everyone in this room thinks he is an incompetent hack rather than a senior econometrician"],
                },
            },
            "cause_and_effect": "Because Marcus accuses Miriam of serving as Konrad's unlicensed proxy -> Miriam dismantles the accusation with June 14 Stowe dates and contrasts Konrad's candor with Chen's fake weather spline -> Dr. Annika Vogel immediately pivots the hearing straight onto David Chen's Fifth-Amendment-shielded proffer.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gives a tearful romantic defense of Konrad's noble heart.",
                    "original_chosen_reaction": "Owns Konrad's clumsy October 15 parlor test without excuse, nails down June 14, 2026 vs. October 15 dates like an empirical scholar, and flips the contrast directly onto Chen.",
                    "new_light_reframe": "Proves Miriam is nobody's proxy — her intellectual sovereignty is the sharpest weapon in the room.",
                    "voice_fingerprint_check": "Crisp anthropological precision ('I am an empirical anthropologist, so let us put actual calendar dates onto your tape', 'You cannot ghost-engineer fieldwork four months before you meet the ethnographer').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet awe watching Miriam command an austere Swiss tribunal completely on her own terms.",
                    "whole_life_pressure": "Forty-eight minutes left until noon; zero word yet on Tobias clearing the Callahan Tunnel.",
                    "sensory_perceptions": {
                        "sight": "Miriam's calm steady posture in the witness chair; Chen's knuckles turning red against birch.",
                        "hearing": "The exact crisp cadence of June fourteenth, 2026 echoing across pale wood.",
                        "touch_and_kinesthetics": "Warm folded palms steady against the table edge.",
                        "smell": "Birch wood and dry winter heat.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 1's rainy library when Miriam first told him the ten percent is the moment someone notices gravity and chooses where to put their feet."],
                    "emotions": {"surface_emotion": "composed grave poise", "hidden_underlying_emotion": "fierce unguarded love and pride"},
                    "needs": ["Watch Dr. Vogel press Elliot Marcus and David Chen cleanly on the proffer defect"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free grounded dignity stepping down from the witness stand wholly untouched by Marcus's smears.",
                    "whole_life_pressure": "Forty-eight minutes until Bern's noon bell.",
                    "sensory_perceptions": {
                        "sight": "Elliot Marcus grabbing Chen's sleeve hard as Vogel pivots.",
                        "hearing": "Vogel's icy 'your witness has answered completely'.",
                        "touch_and_kinesthetics": "Warmth returning smoothly to her shoulders as she steps back beside Konrad.",
                        "smell": "Pale birch and faint paper ink.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 58's AARC dismissal — smiling internally at how cleanly unadorned dates always win."],
                    "emotions": {"surface_emotion": "calm luminous steadiness", "hidden_underlying_emotion": "electric relief knowing Marcus's best shot just shattered"},
                    "needs": ["Take her seat cleanly beside Nora and watch Vogel dissect Chen's proffer"],
                    "intentions": "Return quietly to the observer rail without gloating.",
                    "internal_monologue": "Done. Now let Dr. Vogel look closely at David Chen's broken spline.",
                },
                {
                    "character_id": "npc_annika_vogel",
                    "entity_type": "human",
                    "unconscious_effects": "Austere Swiss intolerance for asymmetric evidentiary games.",
                    "whole_life_pressure": "Needs to resolve every evidentiary pillar cleanly before 12:00:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Nora's published open-access replication audit open beside Chen's unsigned proffer summary.",
                        "hearing": "Chen's birch chair scraping angrily across hardwood.",
                        "touch_and_kinesthetics": "Crisp edge of Chen's proffer memo resting beneath her left thumb.",
                        "smell": "Paper and winter radiator heat.",
                        "taste": "Mineral water.",
                    },
                    "triggered_memories": ["Cross-border fraud cases where American plea summaries tried to launder commercial code theft onto junior researchers."],
                    "emotions": {"surface_emotion": "icy prosecutorial command", "hidden_underlying_emotion": "focused satisfaction exposing a flawed proffer"},
                    "needs": ["Force Marcus and Chen onto clean Swiss evidentiary parity immediately"],
                    "intentions": "Demand either Chen's open mathematical derivation or formal retraction of his Pages 1-6 attribution.",
                    "internal_monologue": "Ms. Hale just handed me the clean scalpel. Now let us see if Dr. Chen's American proffer survives five minutes of Swiss law.",
                },
                {
                    "character_id": "npc_david_chen",
                    "entity_type": "human",
                    "unconscious_effects": "Wounded academic vanity surging straight against Elliot Marcus's whispered criminal-defense leash.",
                    "whole_life_pressure": "2:00 PM federal allocution waiting across the river if his proffer collapses.",
                    "sensory_perceptions": {
                        "sight": "Vogel picking up his proffer summary with cold distaste.",
                        "hearing": "Marcus muttering urgently under his breath to shut up.",
                        "touch_and_kinesthetics": "Hot flush creeping across his collar beneath Marcus's restraining grip.",
                        "smell": "Stale starch and warm birch.",
                        "taste": "Bitter bile.",
                    },
                    "triggered_memories": ["Nora standing over his whiteboard subscript I-sub-three in Beat 87."],
                    "emotions": {"surface_emotion": "stiff offended pride", "hidden_underlying_emotion": "trapped claustrophobic panic"},
                    "needs": ["Protect his remaining federal plea credit before Vogel exposes perjury to the U.S. Attorney"],
                    "intentions": "Try to steer Marcus away from withdrawing the proffer completely.",
                    "internal_monologue": "She called me a fraud in front of a Swiss federal prosecutor and my own former student. Shut up, David, think about two o'clock!",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet fierce joy watching Miriam dismantle Marcus and seeing her own published audit open on Vogel's desk.",
                    "whole_life_pressure": "Phone silently vibrated once on her lap — Tobias just exited the Callahan Tunnel!",
                    "sensory_perceptions": {
                        "sight": "One brief silent text lighting her lap: 'OUT OF TUNNEL - STORROW STANDSTILL - CLAIRE ON FOOT AT KENDALL'.",
                        "hearing": "Vogel turning straight toward Chen's proffer.",
                        "touch_and_kinesthetics": "Warm glass of her phone pressed quietly against her thigh.",
                        "smell": "Birch polish.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 1's rainy table when she resented Miriam's chapter — marveling at how completely they stand as sisters-in-craft now."],
                    "emotions": {"surface_emotion": "cool composed vigilance", "hidden_underlying_emotion": "thrilled gratitude for Miriam and anxious hope for Claire's foot relay"},
                    "needs": ["Hold silent so nobody notices her phone and let Vogel corner Chen"],
                    "intentions": "Keep her face calm and watch the clock tick toward 11:34.",
                    "internal_monologue": "Out of the tunnel, Storrow standstill, Claire running on foot. Hold twenty more minutes, everyone.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s117},
        "player_handoff": {
            "active_dilemma": "Miriam shattered Elliot Marcus's Beat 16 / Dorchester proxy attack cleanly on the tape, turning Dr. Annika Vogel straight onto Dr. David Chen's Fifth-Amendment-shielded proffer — while Tobias is jammed on Storrow Drive and Claire Hargrove is sprinting toward the foot relay.",
            "prompt": "As Dr. Annika Vogel confronts Elliot Marcus and Dr. David Chen at 11:34 AM over using an American proffer as a sword while hiding behind Fifth Amendment silence as a shield, how do you hold steady while trg_belmont_attribution_snare reaches its final verdict?",
        },
    }
    beats.append((p117, b117))

    # =========================================================================
    # BEAT 118: Fri Dec 4, 2026 - 11:34 AM | Swiss Consulate Hearing Room | "The Fifth Amendment Fracture"
    # Vogel enforces Swiss sword-and-shield symmetry; cornered between perjury loss of his 2pm federal plea and
    # Nora's published audit, David Chen formally retracts his April 14 weather-spline attribution to Konrad's
    # Pages 1-6 on the open record — EXPLICITLY EXPIRING trg_belmont_attribution_snare! Yet Exhibit Zurich-9 remains.
    # =========================================================================
    p118 = (
        "Advancing twenty-two minutes to 11:34 AM as Dr. Annika Vogel holds Dr. David Chen's American criminal "
        "proffer directly beside Nora Lindholm's published unredacted replication audit, I stay calmly seated "
        "beside Daniel Kowalski and offer zero theatrics or triumph. When Dr. Vogel asks whether I contest "
        "responsibility for my own 2024 Pages One through Six, I answer steadily that those six baseline pages "
        "remain wholly mine and carry my October 2028 censure, while leaving Dr. Chen to choose under oath "
        "between putting his April fourteenth mathematical derivation beside Nora's open audit or formally "
        "retracting his claim that k equals zero point one four two came from my baseline."
    )
    s118 = "\n".join([
        "INT. SWISS CONSULATE HEARING ROOM (CAMBRIDGE) - MORNING",
        "",
        "Wall clock reads 11:34 AM. Dr. Annika Vogel sets Nora's published audit squarely beside Chen's signed proffer summary.",
        "",
        "DR. ANNIKA VOGEL",
        "Let us be precise on Swiss procedure, Mr. Marcus. You seek an Article Twelve permanent European bar relying on Dr. Chen's proffer blaming Mr. Lindner's 2024 Pages One through Six. Yet in Massachusetts four days ago, Dr. Chen invoked the Fifth Amendment to block cross-examination on his April fourteenth commit. Under Swiss law, you do not wield an untested proffer as a sword while hiding behind silence as a shield.",
        "Your binary choice right now, Dr. Chen: either place your complete April fourteenth mathematical derivation onto this open tape beside Dr. Lindholm's published audit proving weather noise creates a step-three manual opt-out cliff, OR formally retract your attribution to Mr. Lindner's Pages One through Six before I transmit a false-proffer notice to the U.S. Attorney ahead of your two PM allocution.",
        "",
        "Marcus grips Chen's sleeve. Chen pulls free, pale, staring down at Nora's printed equation.",
        "",
        "ELLIOT MARCUS",
        "Do not derive a single variable, David! If Vogel sends a false-proffer referral before two o'clock, your plea evaporates and you face mandatory guideline time!",
        "",
        "DR. DAVID CHEN",
        "Let go of my arm, Elliot, I can count better than any prosecutor here. Look at page nineteen of Nora's audit: nobody can derive a step-three manual opt-out indicator from weather noise once Elm City Cohort A is public. Defending it is mathematical suicide, and keeping the attribution burns my federal plea by two o'clock.",
        "Enter this cleanly onto Bern's record, Dr. Vogel, and copy the U.S. Attorney: I formally retract my April fourteenth weather-spline attribution to Konrad Lindner's 2024 Pages One through Six. The exponent k equals zero point one four two did not come from Lindner's baseline; I imported it directly from Martin Lindqvist's Page Seventeen Zurich module under Grant Halvorsen's targets. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_belmont_attribution_snare",
            trigger_id="trg_belmont_attribution_snare",
            targets=["npc_david_chen"],
            magnitude=100,
            changes={
                "activation_status": "suppressed -> expired",
                "intensity_level": "dissolved_explicitly_via_formal_on_record_retraction_of_weather_spline_defense",
            },
            cause="Cornered by Swiss sword-and-shield symmetry and Nora's published audit, Dr. David Chen formally retracts his weather-spline attribution to Konrad's Pages 1-6, satisfying Hard Invariant #2",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_david_chen",
            magnitude=100,
            changes={
                "emotional": "stung_exposed_volatility -> hollow_spent_capitulation",
                "social_relational": "formally_retracted_pages_1_to_6_blame_on_swiss_record_to_salvage_federal_plea_credit",
            },
            cause="Chen chooses stark survival and mathematical truth over burning his 2:00 PM federal plea agreement",
        ),
        "",
        "Absolute silence holds across the birch table for three seconds. Nora drops her gaze quietly without gloating. Dr. Annika Vogel stamps one line cleanly across Chen's proffer exhibit, then lifts a second folder bearing Zurich's header.",
        "",
        "DR. ANNIKA VOGEL",
        "Dr. Chen's attribution to Pages One through Six is formally stricken, and his Belmont attribution snare closes on this record. You and Mr. Marcus are excused from this room, Dr. Chen; do not be late for your two PM federal court date.",
        "Do not relax yet, Mr. Kowalski and Mr. Lindner. Dr. Chen's retraction removes only the American proffer. Martin Lindqvist's Zurich defense exhibit, Exhibit Zurich-Nine, quoting Mr. Lindner's September eighteenth, 2024 praise of a two-step confirmation pause still sits unauthenticated on this desk under Zurich's Article Eighty seal. You have twenty-six minutes until twelve-zero-zero noon. Where is Dr. Brunner's notarized Basel pouch? "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_annika_vogel",
            magnitude=25,
            changes={
                "emotional": "cold_sharp_scrutiny_of_chen_proffer -> austere_countdown_finality",
                "knowledge_gained": "chen_formally_retracted_pages_1_to_6_attribution_leaving_only_exhibit_zurich_nine_against_noon_clock",
            },
            cause="Vogel strikes Chen's proffer cleanly yet holds the final 26-minute Article 12 clock completely rigid on Exhibit Zurich-9",
        ),
    ])
    b118 = {
        "turn_metadata": {
            "beat_id": 118,
            "scene_title": "The Fifth Amendment Fracture",
            "location_id": "loc_swiss_consulate_cambridge",
            "in_world_timestamp": "2026-12-04T11:34:00Z",
            "in_world_day_label": "Friday, Dec 04, 2026 - 11:34 AM",
        },
        "author_simulation": {
            "time_step_duration": "22 minutes",
            "calendar_check": "Advances monotonically +22m from 2026-12-04T11:12:00Z to 2026-12-04T11:34:00Z.",
            "why_cut_here": "Cleanly pays off and explicitly expires trg_belmont_attribution_snare via Chen's stark survival retraction, then strips the entire Season 2 climax down to ONE final 26-minute countdown on Exhibit Zurich-9 and Tobias's pouch.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vogel forces Chen to either mathematically derive his April 14 weather spline on record or retract his Pages 1-6 blame; Chen wants to salvage his 2:00 PM federal plea agreement.",
                    "what_if_they_fail": "Chen loses his federal cooperation agreement to a perjury notice; Konrad still loses his European career if Brunner's pouch fails to beat noon.",
                    "why_now": "11:34 AM — twenty-six minutes before Article 12 fires automatically.",
                },
                "value_charge_flip": "american_proffer_threat: lethal -> eliminated (yet Swiss clock narrows to 26 minutes)",
                "active_opposition_and_clock": "Exhibit Zurich-9 under Article 80 seal + 26-minute noon countdown + Boston snow gridlock.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Chen cannot defend a fraudulent weather spline against Nora's published audit without committing perjury before his 2:00 PM federal allocution. SHOULD: Formal on-record retraction retires trg_belmont_attribution_snare cleanly, leaving pure primary-archive proof as the final hurdle.",
            "pressure_and_dilemma": "Even with Chen defeated and excised from the room, Dr. Vogel refuses to bend Swiss procedure — only physical authentication of Dr. Brunner's Basel hash before 12:00:00 PM can defeat Exhibit Zurich-9.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "expired_explicitly",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Explicitly dissolved on-record under Hard Invariant #2 as Dr. David Chen formally retracts his April 14 weather-spline attribution to Konrad's Pages 1-6 to avoid federal proffer revocation.",
                },
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "blocked_by_exception",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "Still blocked under Exception #1 Zurich Article 80 seal with strictly 26 minutes remaining until noon.",
                },
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Dr. Keller and Dr. Brunner wait silently on Basel's live bridge for physical pouch verification and noon restitution close.",
                },
            ],
            "who_knows_what": {
                "npc_david_chen": {
                    "knows": ["He formally retracted his weather-spline blame of Konrad's Pages 1-6 on Bern's record to keep his 2:00 PM federal plea alive"],
                    "falsely_believes": ["Everyone in the room will mock him as he exits"],
                    "hides": ["Empty exhausted relief realizing the lie he carried since April 14 is finally over"],
                    "must_not_know": ["Whether Tobias and Claire reach the Consulate before noon"],
                    "nested_tom": ["Chen believes Nora's quiet downward gaze hurts more than anger ever could"],
                },
                "npc_annika_vogel": {
                    "knows": ["Chen formally retracted his American proffer blame, leaving Exhibit Zurich-9 as the sole remaining basis for Article 12"],
                    "falsely_believes": ["The Boston snowstorm may genuinely prevent Brunner's Basel pouch from reaching Kendall Square by noon"],
                    "hides": ["Stern austere regret seeing an honest scholar possibly undone by forty minutes of coastal snow"],
                    "must_not_know": ["That Claire Hargrove is already sprinting up Main Street toward the Consulate lobby with Tobias right behind her"],
                    "nested_tom": ["Vogel believes Konrad will accept noon's ruling without pleading even if the pouch arrives at 12:02"],
                },
                "npc_nora": {
                    "knows": ["Her published audit broke Chen's weather-spline defense permanently on a Swiss federal record"],
                    "falsely_believes": ["She would feel triumphant watching Chen walk out"],
                    "hides": ["Unexpected sober pity watching a brilliant mentor ruin himself over vanity"],
                    "must_not_know": ["Exact minute Tobias and Claire reach the Consulate lobby elevator"],
                    "nested_tom": ["Nora believes Konrad's calm refusal to gloat is the exact reason he outlasted Chen"],
                },
            },
            "cause_and_effect": "Because Dr. Vogel enforces Swiss sword-and-shield symmetry against Chen's proffer beside Nora's published audit -> Chen formally retracts his weather-spline blame of Konrad's Pages 1-6, expiring trg_belmont_attribution_snare -> Only Exhibit Zurich-9 and twenty-six snowy minutes remain between Konrad and Article 12.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_david_chen",
                    "obvious_cliche_reaction": "Breaks into tearful remorse begging Nora and Konrad for forgiveness.",
                    "original_chosen_reaction": "Makes a cold, calculating econometric survival choice — telling Marcus he can count better than any prosecutor, retracting cleanly to save his 2:00 PM plea, and walking out empty.",
                    "new_light_reframe": "Honors trg_belmont_attribution_snare Hard Invariant #1 (zero cartoon collapse) while satisfying Hard Invariant #2 cleanly.",
                    "voice_fingerprint_check": "Cold quantitative realism ('I can count better than any prosecutor in this building', 'mathematical suicide, and keeping the attribution burns my federal plea').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet sober clarity watching Chen exit without a trace of triumphalism.",
                    "whole_life_pressure": "Twenty-six minutes to 12:00:00 PM; Tobias and Claire still out in snowbound traffic.",
                    "sensory_perceptions": {
                        "sight": "David Chen shutting his leather portfolio slowly and walking out the birch doors without looking back.",
                        "hearing": "The quiet scratch of Dr. Vogel's fountain pen striking Chen's proffer exhibit.",
                        "touch_and_kinesthetics": "October 21 censure folder resting cool under his wrist.",
                        "smell": "Birch wood and faint ink.",
                        "taste": "Plain air.",
                    },
                    "triggered_memories": ["Beat 72 when Nora walked away from Belmont's $115k chair — seeing the exact fork Chen missed years ago."],
                    "emotions": {"surface_emotion": "grave quiet composure", "hidden_underlying_emotion": "steady taut hope staring at the wall clock"},
                    "needs": ["Hold steady beside Daniel Kowalski through the final twenty-six minutes"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_david_chen",
                    "entity_type": "human",
                    "unconscious_effects": "Complete collapse of his eight-month rationalization replacing pride with cold survival math.",
                    "whole_life_pressure": "2:00 PM federal courtroom allocution across the Charles.",
                    "sensory_perceptions": {
                        "sight": "Nora lowering her eyes quietly without triumph.",
                        "hearing": "The finality of his own voice naming Martin Lindqvist's Page Seventeen.",
                        "touch_and_kinesthetics": "Heavy weight of his briefcase pulling at his right shoulder as he stands.",
                        "smell": "Cold corridor air beyond the opening birch doors.",
                        "taste": "Bitter dry exhaustion.",
                    },
                    "triggered_memories": ["The first time he taught introductory econometrics in New Haven twenty years ago, before advisory boards mattered."],
                    "emotions": {"surface_emotion": "hollow rigid exit", "hidden_underlying_emotion": "quiet devastated shame"},
                    "needs": ["Get to federal court by 2:00 PM with his cooperation credit still intact"],
                    "intentions": "Leave the Swiss Consulate silently beside Elliot Marcus.",
                    "internal_monologue": "It is done. At least the math on the public record is finally clean.",
                },
                {
                    "character_id": "npc_annika_vogel",
                    "entity_type": "human",
                    "unconscious_effects": "Unsparing Swiss clock discipline holding Exhibit Zurich-9 strictly to noon.",
                    "whole_life_pressure": "Twenty-six minutes left on her statutory consular order.",
                    "sensory_perceptions": {
                        "sight": "The slim Zurich exhibit folder lying alone at the center of pale birch.",
                        "hearing": "Heavy winter wind rattling the Consulate exterior glazing.",
                        "touch_and_kinesthetics": "Cool silver case of her wristwatch facing upward beside her blotter.",
                        "smell": "Paper and birch.",
                        "taste": "Mineral water.",
                    },
                    "triggered_memories": ["Signing a mandatory federal bar once before when a courier missed a Bern filing deadline by four minutes."],
                    "emotions": {"surface_emotion": "austere unyielding neutrality", "hidden_underlying_emotion": "quiet reluctant tension hoping Brunner's seal beats the snow"},
                    "needs": ["Give Kowalski and Konrad every lawful minute up to 12:00:00 PM and zero seconds beyond"],
                    "intentions": "Sit straight and wait out the final twenty-six minutes cleanly.",
                    "internal_monologue": "Chen folded cleanly. Now it comes down to one wax seal and twenty-six minutes of Boston snow.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected adult gravity seeing her former mentor fall cleanly without savoring cruelty.",
                    "whole_life_pressure": "Phone buzzing softly once more in her palm: 'LONGFELLOW CLEAR - TWO BLOCKS OUT'.",
                    "sensory_perceptions": {
                        "sight": "Chen's hunched shoulders disappearing past the steel turnstile.",
                        "hearing": "Vogel asking sharply where Dr. Brunner's notarized pouch is.",
                        "touch_and_kinesthetics": "Subtle steady buzz of Claire's update against her fingers.",
                        "smell": "Warm birch room.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 34's stormy lounge when Chen first threatened her defense over econometrics."],
                    "emotions": {"surface_emotion": "quiet sober poise", "hidden_underlying_emotion": "rising fierce hope as the pouch closes in"},
                    "needs": ["Keep Basel's audio bridge live and wait for the birch doors to swing open"],
                    "intentions": "Check Basel's console lights silently.",
                    "internal_monologue": "Two blocks out in blowing snow. Hold the room fifteen more minutes, Daniel.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free fierce stillness willing Tobias and Claire up Main Street.",
                    "whole_life_pressure": "Twenty-six minutes left on Konrad's entire European career.",
                    "sensory_perceptions": {
                        "sight": "Konrad's calm straight back beside Daniel Kowalski.",
                        "hearing": "Vogel's wristwatch ticking faint in the quiet room.",
                        "touch_and_kinesthetics": "Fingers laced warm and still in her lap.",
                        "smell": "Birch and cold glass.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 112 at dawn when Tobias promised he would not drop that pouch."],
                    "emotions": {"surface_emotion": "composed bright calm", "hidden_underlying_emotion": "taut unspoken urgency watching the wall clock"},
                    "needs": ["Keep calm beside Nora and greet Tobias the second the doors open"],
                    "intentions": "Watch the frosted double doors steady and silent.",
                    "internal_monologue": "Chen is gone. Twenty-six minutes left. Come on, Tobias, come on, Claire.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s118},
        "player_handoff": {
            "active_dilemma": "Dr. David Chen formally retracted his weather-spline blame of Pages 1-6 (explicitly expiring trg_belmont_attribution_snare), yet Dr. Annika Vogel holds the Article 12 clock completely rigid on Exhibit Zurich-9 with only twenty-six minutes left until noon.",
            "prompt": "With the wall clock climbing to 11:51 AM and Dr. Annika Vogel opening her final Article Twelve order folder while Daniel Kowalski fights for every remaining minute, how do you meet the final threshold before noon?",
        },
    }
    beats.append((p118, b118))

    # =========================================================================
    # BEAT 119: Fri Dec 4, 2026 - 11:54 AM | Swiss Consulate Hearing Room | "Six Minutes to Noon"
    # Time-compression crucible! At 11:51 AM Vogel uncaps her black pen to prepare the mandatory noon entry;
    # Konrad refuses to beg or ask Bern to bend its clock — at 11:54 AM snow-dusted Tobias Marsh and Claire
    # Hargrove burst through the birch doors delivering Brunner's wax-sealed Basel pouch, firing trg_bern_primary_ledger_oath!
    # =========================================================================
    p119 = (
        "Advancing twenty minutes through taut silence to 11:54 AM as snow gusts hard against the frosted Kendall "
        "Square glass and Dr. Annika Vogel quietly opens her Article Twelve statutory order folder with six minutes "
        "left on the wall clock, I place a quiet hand on Daniel Kowalski's forearm so he stops arguing for a "
        "weather grace period. Looking straight across pale birch at Dr. Vogel with my October twenty-first censure "
        "order still resting flat before me, I tell her evenly that Bern should never bend a statutory deadline "
        "for one man's convenience, and if Boston snow beats the courier to noon I will sign receipt of the order "
        "cleanly without protest, right before heavy hurried boots thunder up the outer granite hallway."
    )
    s119 = "\n".join([
        "INT. SWISS CONSULATE HEARING ROOM (CAMBRIDGE) - MORNING",
        "",
        "Wall clock hits 11:54 AM. Vogel uncaps her black pen over the Article Twelve folder.",
        "",
        "DANIEL KOWALSKI",
        "For the record, Dr. Vogel, Boston declared a coastal snow advisory twenty minutes ago and Storrow Drive is locked bumper to bumper. Under equitable administrative discretion, even a fifteen-minute weather recess costs Bern nothing, and CBP confirmed Basel's pouch already left Logan.",
        "",
        "DR. ANNIKA VOGEL",
        "Sit down, Mr. Kowalski; your client just stated Swiss law more accurately than you did. Bern does not bend statutory cutoffs for New England weather, and frankly, Mr. Lindner, watching a man refuse to beg when his European career sits six minutes from permanent closure tells me more about your character than any character witness could. Still, law is not character. Five minutes and forty seconds remain; at twelve-zero-zero-zero-one I sign.",
        "",
        "DR. HEINRICH BRUNNER (OVER SPEAKER)",
        "Do not sign a single line early, Annika! My Basel notary code BS-4491-Z cleared Logan Secondary forty-eight minutes ago; give those young people every last second on your Swiss watch!",
        "",
        "Wet boots thunder outside. Tobias Marsh and Claire Hargrove burst through snow-crusted, setting a wax-sealed pouch on birch. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_uncropped_sep_18_email",
            magnitude=100,
            changes={
                "ownership_possession": "npc_tobias_and_npc_claire_hargrove_delivered_sealed_to_dr_annika_vogel",
                "spatial_location": "swiss_consulate_cambridge_birch_table",
                "functional_or_digital_state": "physically_delivered_at_1154am_with_intact_swiss_federal_notary_wax_seal_bs_4491_z",
            },
            cause="Tobias Marsh and Claire Hargrove beat Storrow gridlock on foot to place Brunner's notarized Basel pouch onto Vogel's birch table at 11:54 AM",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "swiss_consulate_cambridge",
                "emotional": "wired_disciplined_urgency -> breathless_fierce_triumph",
            },
            cause="Tobias delivers the wax-sealed Basel pouch six full minutes ahead of Vogel's noon cutoff",
        ),
        "",
        "TOBIAS",
        "Eleven-fifty-four Eastern, Dr. Vogel, six minutes to spare! Callahan Tunnel locked dead at eleven-twenty-five, Storrow gridlocked on the ramp, so I ditched Nora's hazards on the Charles Street shoulder and ran the handoff through Kendall snow with Claire Hargrove! Intact Swiss Federal Notary wax seal BS-4491-Z, unbroken customs release tag from Logan Terminal E, signed by retired Dr. Heinrich Brunner and Basel notary public Martin Frei yesterday afternoon!",
        "",
        "CLAIRE HARGROVE",
        "Check the time stamp on your watch, Prosecutor Vogel, and forgive the snowmelt on your birch floor; running four icy blocks in courtroom wool beats sitting behind a salt truck. That seal is completely unbroken, and Judge Callahan already vacated Halvorsen's nonsense across the river an hour ago. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "location": "swiss_consulate_cambridge",
                "emotional": "scarred_exhilarated_vindication -> breathless_proud_camaraderie",
            },
            cause="Claire completes the Kendall Square snow sprint beside Tobias to deliver Konrad's primary Basel hash",
        ),
        "",
        "Vogel caps her pen, checks the Swiss wax seal, and slices the cord cleanly. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_primary_ledger_oath",
            trigger_id="trg_bern_primary_ledger_oath",
            targets=["npc_annika_vogel"],
            magnitude=100,
            changes={
                "activation_status": "suppressed -> firing",
                "intensity_level": "article_80_exception_1_pierced_by_notarized_basel_primary_hash_at_1154am",
            },
            cause="Dr. Brunner's physically notarized Basel incoming hash pierces Zurich's Article 80 arrest seal six minutes before noon, unsuppressing and firing trg_bern_primary_ledger_oath live",
        ),
        "",
        "DR. ANNIKA VOGEL",
        "Eleven-fifty-four and thirty seconds. Seal BS-4491-Z is intact and verified outside Zurich's Article Eighty warrant. Exception One stands pierced cleanly on primary cryptographic provenance. Everyone sit completely still; I am authenticating Dr. Brunner's incoming Basel hash against Exhibit Zurich-Nine right now before twelve o'clock strikes. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_annika_vogel",
            magnitude=50,
            changes={
                "emotional": "austere_countdown_finality -> electric_prosecutorial_vindication",
                "knowledge_gained": "received_intact_notarized_basel_pouch_bs_4491_z_at_1154am",
            },
            cause="Vogel verifies the unbroken Swiss notary seal and prepares to read the uncropped September 18 original onto Bern's record",
        ),
    ])
    b119 = {
        "turn_metadata": {
            "beat_id": 119,
            "scene_title": "Six Minutes to Noon",
            "location_id": "loc_swiss_consulate_cambridge",
            "in_world_timestamp": "2026-12-04T11:54:00Z",
            "in_world_day_label": "Friday, Dec 04, 2026 - 11:54 AM",
        },
        "author_simulation": {
            "time_step_duration": "20 minutes",
            "calendar_check": "Advances monotonically +20m from 2026-12-04T11:34:00Z to 2026-12-04T11:54:00Z.",
            "why_cut_here": "Delivers the full HBO triple-clock convergence — Konrad refusing to ask for bent law, Tobias and Claire arriving snow-drenched at 11:54 AM, and Vogel slicing the wax seal to pierce Exception #1 right ahead of noon's final ruling.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tobias and Claire must physically place the unbroken Basel notary seal onto Dr. Vogel's birch table before 12:00:00 PM.",
                    "what_if_they_fail": "Vogel signs Article 12 automatically at 12:00:01 PM, barring Konrad from European scholarship for life.",
                    "why_now": "11:54 AM — literally six minutes before noon.",
                },
                "value_charge_flip": "european_future: seconds_from_extinction -> primary_provenance_unlocked",
                "active_opposition_and_clock": "Boston coastal blizzard + 6-minute Article 12 statutory bell.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Six minutes stand between Konrad and a lifetime European bar under a sealed Zurich server. SHOULD: Primary Basel provenance pierces Exception #1 without asking Bern to bend its clock by a single second.",
            "pressure_and_dilemma": "Konrad proves his own ethical transformation by refusing to plead for a weather grace period seconds before his allies physically deliver the notarized truth.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "firing",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "Exception #1 (Zurich Article 80 seal) is pierced cleanly at 11:54 AM by Dr. Brunner's unbroken Basel Federal Notary wax seal BS-4491-Z; fires live as Vogel authenticates the primary incoming hash.",
                },
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Dr. Keller and Dr. Brunner wait live on the Basel audio bridge to close Bern's 90-day restitution ledger the instant noon strikes.",
                },
            ],
            "who_knows_what": {
                "npc_annika_vogel": {
                    "knows": [
                        "Basel Notary Seal BS-4491-Z arrived intact at 11:54 AM outside Zurich's Article 80 warrant",
                        "Konrad refused to ask for a single minute of weather grace before Tobias arrived",
                    ],
                    "falsely_believes": ["The uncropped text may still show partial ambiguity on Konrad's 2024 stance"],
                    "hides": ["Fierce prosecutorial satisfaction slicing open a real primary document instead of cropped defense excerpts"],
                    "must_not_know": ["The exact verbatim wording of Konrad's Paragraph Three until she unfolds the notarized page in Beat 120"],
                    "nested_tom": ["Vogel believes Martin Lindqvist's Zurich defense team is about to regret cropping a federal exhibit"],
                },
                "npc_tobias": {
                    "knows": ["He and Claire beat Storrow gridlock and placed the unbroken wax seal onto Vogel's table at 11:54 AM"],
                    "falsely_believes": ["His Burlington clerkship interview was the hardest sprint of his year"],
                    "hides": ["Pure breathless exhilaration catching Konrad's quiet grateful glance across the room"],
                    "must_not_know": ["That Dr. Vogel is about to refer Lindqvist's Zurich counsel for criminal evidence tampering in six minutes"],
                    "nested_tom": ["Tobias believes Claire Hargrove just earned permanent honorary fellowship status in this crew"],
                },
                "npc_claire_hargrove": {
                    "knows": ["The unbroken Basel wax seal is in Dr. Vogel's hands with six minutes left"],
                    "falsely_believes": ["Her breathless dash in courtroom wool looked undignified"],
                    "hides": ["Warm luminous joy feeling wholly part of an honest fight"],
                    "must_not_know": ["What exact offer Commissioner Calloway is preparing for her and Rachel this afternoon"],
                    "nested_tom": ["Claire believes Dr. Annika Vogel is already impressed beyond words by Konrad's discipline"],
                },
            },
            "cause_and_effect": "Because Konrad refuses to beg for a weather delay while Tobias and Claire abandon gridlocked Storrow Drive to sprint four snowy blocks on foot -> Dr. Brunner's unbroken Basel notary pouch lands on Vogel's birch table at 11:54 AM -> trg_bern_primary_ledger_oath unsuppresses and fires live right ahead of noon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_annika_vogel",
                    "obvious_cliche_reaction": "Smiles warmly and congratulates Konrad immediately before reading the document.",
                    "original_chosen_reaction": "Caps her pen cleanly, notes exact time to the second (11:54:30), inspects the wax seal under window light, and commands everyone to sit completely still while she authenticates the cryptographic hash.",
                    "new_light_reframe": "Preserves Vogel's austere Swiss credibility all the way through the final six minutes.",
                    "voice_fingerprint_check": "Precision Swiss proceduralism ('Eleven-fifty-four and thirty seconds', 'Exception One stands pierced cleanly on primary cryptographic provenance').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet warmth seeing Tobias and Claire stand snow-dusted and triumphant beside the birch table.",
                    "whole_life_pressure": "Six minutes to Dr. Vogel's written provenance ruling.",
                    "sensory_perceptions": {
                        "sight": "Melting snow glistening off Tobias's wool coat and Claire's lapels; burgundy Swiss notary wax parting cleanly under Vogel's brass knife.",
                        "hearing": "Dr. Heinrich Brunner's gravelly chuckle crackling over the Basel audio speaker.",
                        "touch_and_kinesthetics": "Warm steady pulse in his hands folded cleanly on birch.",
                        "smell": "Cold harbor snowmelt rushing into warm birch air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 110's dusk office when Dr. Brunner said 'do not thank an old man for keeping clean records'."],
                    "emotions": {"surface_emotion": "austere still gratitude", "hidden_underlying_emotion": "overwhelming quiet loyalty watching his friends beat a blizzard for him"},
                    "needs": ["Hear Dr. Vogel read Paragraph Three and close Bern's ledger cleanly at noon"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline-fueled joy crashing into total relief as Vogel accepts the unbroken wax seal.",
                    "whole_life_pressure": "Nora's winter car is sitting with flashers on by the Charles Street curb — worth every parking ticket in Boston.",
                    "sensory_perceptions": {
                        "sight": "Vogel's brass knife slicing cleanly through the linen courier cord.",
                        "hearing": "His own quick steadying breaths echoing lightly in the hushed room.",
                        "touch_and_kinesthetics": "Cold snowmelt soaking through his glove cuffs.",
                        "smell": "Cold wet wool and birch wood.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Beat 54's Vermont run — realizing he just topped it in a Boston blizzard."],
                    "emotions": {"surface_emotion": "breathless sharp grin", "hidden_underlying_emotion": "fierce loving relief for Konrad"},
                    "needs": ["Catch his breath beside Nora and hear Vogel clear Konrad at noon"],
                    "intentions": "Drop quietly into the back chair beside Claire.",
                    "internal_monologue": "Six minutes to spare. Nora can send me the parking ticket in Burlington.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Pure unguarded camaraderie washing away every trace of her old corporate isolation.",
                    "whole_life_pressure": "Drenched wool cuffs and a two PM meeting with Commissioner Calloway's clerk.",
                    "sensory_perceptions": {
                        "sight": "Miriam mouthing a quiet heartfelt 'thank you' from across the aisle.",
                        "hearing": "Vogel stating 11:54:30 onto the Swiss federal tape.",
                        "touch_and_kinesthetics": "Warmth returning fast to her cold hands.",
                        "smell": "Wet wool and paper.",
                        "taste": "Cold snow air.",
                    },
                    "triggered_memories": ["Running four icy Kendall blocks laughing breathlessly with Tobias when Storrow locked up."],
                    "emotions": {"surface_emotion": "breathless crisp poise", "hidden_underlying_emotion": "deep quiet joy realizing she finally belongs to a clean crew"},
                    "needs": ["Watch Dr. Vogel read the uncropped September 18 email onto Bern's record"],
                    "intentions": "Stand quietly beside Tobias at the rear rail.",
                    "internal_monologue": "We beat the snow. Now read paragraph three out loud, Prosecutor.",
                },
                {
                    "character_id": "npc_annika_vogel",
                    "entity_type": "human",
                    "unconscious_effects": "Peak Swiss prosecutorial precision verifying primary cryptographic provenance.",
                    "whole_life_pressure": "Five minutes thirty seconds until 12:00:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Crisp notarized cream Swiss letterhead sliding out of the burgundy courier envelope.",
                        "hearing": "Total hushed stillness across seven people in the birch room.",
                        "touch_and_kinesthetics": "Heavy linen paper crisp beneath her gloved fingertips.",
                        "smell": "Sealing wax and linen stationery.",
                        "taste": "Mineral water.",
                    },
                    "triggered_memories": ["The exact moment a primary ledger breaks a cover-up wide open in Bern."],
                    "emotions": {"surface_emotion": "razor cold focus", "hidden_underlying_emotion": "austere satisfaction witnessing genuine integrity triumph cleanly"},
                    "needs": ["Authenticate the SHA-256 incoming hash and issue her formal written ruling at 12:00 PM sharp"],
                    "intentions": "Cross-check the incoming 14:00:02 CET header against Exhibit Zurich-9 immediately.",
                    "internal_monologue": "Intact seal, intact hash, intact timeline. Let us see what Zurich tried to cut off this page.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free bright relief washing cleanly through her chest.",
                    "whole_life_pressure": "Five minutes until the final verdict of Season 2.",
                    "sensory_perceptions": {
                        "sight": "Claire Hargrove shaking melting snow from her dark coat sleeve beside Tobias.",
                        "hearing": "The crisp slice of Vogel's letter knife through linen cord.",
                        "touch_and_kinesthetics": "Warm hands unclasping smoothly in her lap.",
                        "smell": "Fresh snow air and birch.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 112's parlor table at dawn: 'Open the front door and let us finish this cleanly in full daylight.'"],
                    "emotions": {"surface_emotion": "bright serene calm", "hidden_underlying_emotion": "overwhelming grateful joy"},
                    "needs": ["Hear Dr. Vogel dismiss Article 12 and Dr. Keller close Basel's 90-day ledger at noon"],
                    "intentions": "Watch Konrad's calm profile as Vogel unfolds Dr. Brunner's primary page.",
                    "internal_monologue": "They made it with six minutes left. Read every word, Dr. Vogel.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s119},
        "player_handoff": {
            "active_dilemma": "At 11:54 AM, Tobias and Claire burst through the snow with Dr. Brunner's unbroken Swiss Federal Notary pouch, piercing Article 80 Exception #1 and firing trg_bern_primary_ledger_oath live six minutes before noon.",
            "prompt": "As the Consulate clock strikes 12:00 PM sharp and Dr. Annika Vogel reads your uncropped Paragraph Three aloud alongside Dr. Helene Keller's final Basel restitution ledger close, how do you receive Season Two's institutional verdict?",
        },
    }
    beats.append((p119, b119))

    # =========================================================================
    # BEAT 120: Fri Dec 4, 2026 - 12:00 PM | Swiss Consulate Hearing Room | "The Noon Bell"
    # CLIMACTIC DOUBLE TRIGGER EXPIRATION:
    # 1) Vogel authenticates 14:00:02 CET SHA-256 hash, reads Konrad's uncropped Paragraph 3 aloud, dismisses
    #    Article 12 lifetime bar WITH PREJUDICE, refers Lindqvist's Zurich counsel for criminal evidence tampering,
    #    EXPLICITLY UPHOLDS Konrad's Oct 2028 2-year censure unchanged, & EXPIRES trg_bern_primary_ledger_oath!
    # 2) At 12:00 PM EST / 18:00 CET, Dr. Helene Keller & Dr. Heinrich Brunner close Bern's 90-day restitution
    #    audit publicly on the open international peer-review ledger & EXPIRE trg_bern_restitution_ledger!
    # =========================================================================
    p120 = (
        "Advancing six minutes to 12:00 PM sharp as the Consulate wall clock strikes noon and Dr. Annika Vogel "
        "completes her line-by-line SHA-256 hash match between Dr. Heinrich Brunner's notarized Basel incoming "
        "record and Zurich's cropped exhibit, I sit completely still beside Daniel Kowalski with my October "
        "twenty-first censure order still open before me. Receiving Dr. Vogel's formal written provenance ruling "
        "without asking for one day off October 2028, I nod gravely toward the live Basel speaker as Dr. Helene "
        "Keller and retired Dr. Brunner close Bern's ninety-day restitution ledger cleanly in public daylight."
    )
    s120 = "\n".join([
        "INT. SWISS CONSULATE HEARING ROOM (CAMBRIDGE) - NOON",
        "",
        "The wall clock strikes 12:00 PM sharp. Dr. Annika Vogel sets Dr. Brunner's notarized cream sheet beside her cryptographic verification printout, voice ringingly clear across the birch table.",
        "",
        "DR. ANNIKA VOGEL",
        "Twelve-zero-zero noon, Bern Censure-Review Panel Docket 2026-4418, formal written provenance ruling. Cryptographic SHA-256 authentication of Basel Federal Notary Seal BS-4491-Z matches retired Dr. Heinrich Brunner's incoming server ledger at fourteen-hundred hours and two seconds Central European Time on September eighteenth, 2024, eleven full minutes ahead of Zurich's doctored fourteen-eleven stamp.",
        "I read Mr. Lindner's uncropped Paragraph Three onto the permanent federal record: 'I reject this pause completely as coercive opt-out friction, and note Zurich's outgoing mail relay just drifted eleven minutes fast on my send log.' Exhibit Zurich-Nine was deliberately cropped by Martin Lindqvist's Zurich defense counsel to reverse Mr. Lindner's written rejection into endorsement. Accordingly, the Article Twelve motion for a permanent European research bar is DISMISSED WITH PREJUDICE, and I am referring Zurich defense counsel to Federal Prosecutor Dr. Lukas Meier for criminal evidence tampering before evening.",
        "Equally clear for the record: Mr. Lindner's original October 21 two-year Swiss research censure regarding his 2024 Pages One through Six remains legally intact and unaltered through October 2028, with zero reduction and zero waiver. This written provenance ruling satisfies my primary ledger standard in full and closes Docket 2026-4418 permanently. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_primary_ledger_oath",
            trigger_id="trg_bern_primary_ledger_oath",
            targets=["npc_annika_vogel"],
            magnitude=100,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "dissolved_explicitly_upon_formal_written_consulate_provenance_ruling",
            },
            cause="Dr. Annika Vogel enters formal written provenance ruling dismissing Article 12 with prejudice while upholding Konrad's Oct 2028 censure, satisfying Hard Invariant #2",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_vogel_provenance_order",
            magnitude=100,
            changes={
                "functional_or_digital_state": "final_written_ruling_entered_dismissing_article_12_with_prejudice_referring_zurich_counsel_and_upholding_oct_2028_censure",
            },
            cause="Vogel stamps and enters the final Swiss Consulate provenance order at 12:00 PM",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=75,
            changes={
                "emotional": "austere_still_gratitude -> profound_settled_exoneration_with_honored_censure",
                "knowledge_gained": "article_12_lifetime_bar_dismissed_with_prejudice_while_oct_2028_censure_remains_legally_intact",
            },
            cause="Konrad's European scholarly future is preserved cleanly while honoring his real October 2028 censure without cheap reset",
        ),
        "",
        "Vogel presses the heavy Swiss consular seal down once, then nods cleanly toward the glowing Basel audio bridge.",
        "",
        "DR. HELENE KELLER (OVER SPEAKER)",
        "Eighteen-hundred Central European Time in Basel, twelve noon in Boston. Pursuant to Bern's open restitution mandate, and reiterating for the final time strictly zero Basel sponsorship, funding, or employment for Mr. Lindner prior to October 2028: Basel Foundation hereby publishes its complete 2021 through 2024 anti-coercion datasets and American export licensing trail into permanent open international peer review. Bern's ninety-day restitution audit stands formally closed in public daylight, and my restitution ledger oath stands fulfilled in full. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_restitution_ledger",
            trigger_id="trg_bern_restitution_ledger",
            targets=["npc_helene_keller"],
            magnitude=100,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "dissolved_explicitly_upon_public_close_of_bern_90_day_restitution_audit",
            },
            cause="Dr. Helene Keller closes Bern's 90-day restitution audit publicly onto open international peer review while strictly upholding Hard Invariant #1",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=50,
            changes={
                "emotional": "razor_precise_statutory_clarity -> austere_fulfilled_peace",
                "social_relational": "closed_bern_90_day_restitution_ledger_publicly_with_basel_craft_restored",
            },
            cause="Dr. Keller fulfills her public-accountability oath completely without ever breaching Konrad's 2028 rail",
        ),
        "",
        "DR. HEINRICH BRUNNER (OVER SPEAKER)",
        "Good noon to you, Konrad. Twenty-two months left on Bern, an honest book on your desk, and not one crooked page left in Zurich's drawer. Tell Ms. Hale she speaks like a proper scholar, and go buy Tobias a hot coat. Basel signing off.",
        "",
        "Miriam reaches gently across the aisle behind the rail, resting her warm fingers lightly on Konrad's sleeve as Dr. Annika Vogel closes her folder with one rare, crisp nod.",
        "",
        "DR. ANNIKA VOGEL",
        "Serve your remaining twenty-two months cleanly, Dr. Lindner, and when October 2028 arrives Europe will still have room for honest work. Hearing adjourned. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_annika_vogel",
            magnitude=50,
            changes={
                "emotional": "electric_prosecutorial_vindication -> austere_respectful_finality",
            },
            cause="Vogel adjourns Docket 2026-4418 cleanly after clearing Article 12 and preserving Bern's 2028 rail",
        ),
    ])
    b120 = {
        "turn_metadata": {
            "beat_id": 120,
            "scene_title": "The Noon Bell",
            "location_id": "loc_swiss_consulate_cambridge",
            "in_world_timestamp": "2026-12-04T12:00:00Z",
            "in_world_day_label": "Friday, Dec 04, 2026 - 12:00 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 minutes",
            "calendar_check": "Advances monotonically +6m from 2026-12-04T11:54:00Z to 2026-12-04T12:00:00Z (Exact Noon Climax).",
            "why_cut_here": "Resolves Season 2's institutional climax completely — expiring both trg_bern_primary_ledger_oath and trg_bern_restitution_ledger cleanly on-record while preserving Konrad's permanent October 2028 censure cost intact.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad, Miriam, and Basel seek complete primary-hash authentication from Dr. Vogel before noon while honoring every permanent Swiss cost.",
                    "what_if_they_fail": "Article 12 closes Europe permanently and Zurich's cropped lie stands on the federal ledger.",
                    "why_now": "12:00:00 PM EST / 18:00:00 CET — simultaneous closing bell of Bern's Consulate review and 90-day restitution audit.",
                },
                "value_charge_flip": "european_provenance: framed -> exonerated_with_honored_2028_cost",
                "active_opposition_and_clock": "Noon bell strikes cleanly; Martin Lindqvist's Zurich defense referred for criminal evidence tampering.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Cropped Zurich excerpts tried to erase Konrad's documented 2024 refusal of coercive opt-out friction. SHOULD: Primary SHA-256 provenance clears Article 12 with prejudice while keeping his real October 2028 censure intact.",
            "pressure_and_dilemma": "Season 2's entire ethical wager resolves cleanly: zero shortcuts, zero retconned costs, complete public daylight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_primary_ledger_oath",
                    "status": "expired_explicitly",
                    "targets": ["npc_annika_vogel"],
                    "interaction_or_collision": "Explicitly dissolved on-record under Hard Invariant #2 as Dr. Annika Vogel enters her formal written provenance ruling dismissing Article 12 with prejudice while keeping Konrad's October 2028 censure strictly intact.",
                },
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "expired_explicitly",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Explicitly dissolved on-record under Hard Invariant #2 as Dr. Helene Keller closes Bern's 90-day restitution audit publicly into open international peer review while honoring Hard Invariant #1 (zero Basel support for Konrad before Oct 2028).",
                },
            ],
            "who_knows_what": {
                "npc_annika_vogel": {
                    "knows": [
                        "Basel's 14:00:02 CET primary SHA-256 hash proved Konrad rejected Lindqvist's pause in Paragraph Three and flagged Zurich's 11-minute relay drift",
                        "Article 12 is dismissed with prejudice and Konrad's October 2028 two-year censure stands intact",
                    ],
                    "falsely_believes": ["Konrad will spend the next twenty-two months quietly out of international regulatory sight"],
                    "hides": ["Rare genuine respect for a censured scholar who kept his word to the millimeter"],
                    "must_not_know": ["That Brussels and Geneva digital-governance rapporteurs are already reading her December 4 ruling and Konrad's monograph outline"],
                    "nested_tom": ["Vogel believes Dr. Lukas Meier will enjoy prosecuting Martin Lindqvist's counsel for cropping a federal exhibit"],
                },
                "npc_helene_keller": {
                    "knows": ["Bern's 90-day restitution audit stands formally closed in public daylight and Basel's independent integrity is restored"],
                    "falsely_believes": ["Her transatlantic collaboration with this cohort is now finished until 2028"],
                    "hides": ["Deep quiet gratitude beside Dr. Brunner that Basel chose daylight over backroom settlements"],
                    "must_not_know": ["That Dr. Sabine Hofstetter in Geneva is about to dial Basel next Tuesday"],
                    "nested_tom": ["Keller believes retired Dr. Brunner has never sounded happier than hearing Paragraph Three read aloud in Cambridge"],
                },
                "npc_miriam": {
                    "knows": ["Article 12 is dead with prejudice, Bern's 90-day audit is closed, and every Season 2 trigger is cleanly settled"],
                    "falsely_believes": ["They finally get an uninterrupted winter in Vermont with zero outside institutions calling"],
                    "hides": ["Radiant quiet joy touching Konrad's sleeve after seven relentless weeks"],
                    "must_not_know": ["That both Geneva-Brussels and a $900k Northeast Consortium are already mailing envelopes north to Montpelier"],
                    "nested_tom": ["Miriam believes Konrad's calm reception of the remaining twenty-two months proves he is completely at peace with who he is"],
                },
            },
            "cause_and_effect": "Because Dr. Brunner's 14:00:02 CET SHA-256 primary hash proves Konrad's uncropped Paragraph Three rejection -> Dr. Vogel dismisses Article 12 with prejudice, refers Zurich counsel for tampering, upholds Oct 2028, and expires trg_bern_primary_ledger_oath while Dr. Keller closes Bern's 90-day restitution audit expiring trg_bern_restitution_ledger -> Season 2's institutional ledger settles cleanly with zero remaining Season 2 triggers.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_annika_vogel",
                    "obvious_cliche_reaction": "Erases Konrad's October 2028 censure as a dramatic reward for winning.",
                    "original_chosen_reaction": "Explicitly upholds all remaining twenty-two months of Konrad's October 2028 censure while giving him one crisp, earned nod ('when October 2028 arrives Europe will still have room for honest work').",
                    "new_light_reframe": "Honors Season 2's anti-reset discipline — victory is deeply moving precisely because the earned cost stays real.",
                    "voice_fingerprint_check": "Austere Swiss finality ('Serve your remaining twenty-two months cleanly, Dr. Lindner', 'Hearing adjourned').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded serenity — neither erased nor broken, every debt honored in full daylight.",
                    "whole_life_pressure": "Twenty-two months remaining on Bern's censure; long snowy drive north back to Vermont tonight.",
                    "sensory_perceptions": {
                        "sight": "Vogel pressing the heavy Swiss seal firmly onto the cream provenance order; Miriam's warm hand resting lightly on his wool sleeve.",
                        "hearing": "The noon bell echoing faintly outside Kendall Square glass and Dr. Brunner signing off from Basel.",
                        "touch_and_kinesthetics": "Gentle warmth of Miriam's fingers through his coat cuff.",
                        "smell": "Sealing wax, birch wood, and melting winter snow.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Beat 39's devastating Wednesday tribunal — feeling the complete arc close without a single shortcut."],
                    "emotions": {"surface_emotion": "grave quiet peace", "hidden_underlying_emotion": "deep humble belonging surrounded by people who fought beside him freely"},
                    "needs": ["Step outside into cold Kendall Square sun with his friends before driving Miriam home to Vermont"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_annika_vogel",
                    "entity_type": "human",
                    "unconscious_effects": "Complete professional fulfillment closing a transatlantic docket cleanly.",
                    "whole_life_pressure": "Transmit the tampering referral to Dr. Lukas Meier in Bern by 18:15 CET.",
                    "sensory_perceptions": {
                        "sight": "Two clean sealed orders lying square beside the Basel notary envelope.",
                        "hearing": "Dr. Helene Keller's crisp closing words from Basel.",
                        "touch_and_kinesthetics": "Cool brass handle of the consular seal clicking back into its tray.",
                        "smell": "Birch and fresh ink.",
                        "taste": "Mineral water.",
                    },
                    "triggered_memories": ["Rare cases where Swiss procedure actually protected truth rather than merely processing paper."],
                    "emotions": {"surface_emotion": "composed austere finality", "hidden_underlying_emotion": "quiet lasting respect for Konrad and Miriam"},
                    "needs": ["Transmit her written ruling and tampering referral to Bern immediately"],
                    "intentions": "Gather her dockets briskly and return to her office.",
                    "internal_monologue": "Clean hash, clean law, clean close. Martin Lindqvist's lawyers are going to have a very long weekend in Zurich.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free luminous peace touching Konrad's sleeve in plain sight.",
                    "whole_life_pressure": "Long snowy drive north up I-89 to Route 12 tonight.",
                    "sensory_perceptions": {
                        "sight": "Snow breaking into pale bright winter sun outside the tall Kendall Square windows.",
                        "hearing": "Dr. Brunner telling Konrad she speaks like a proper scholar.",
                        "touch_and_kinesthetics": "Solid steady warmth of Konrad's arm under her fingers.",
                        "smell": "Wool, birch, and snowmelt.",
                        "taste": "Plain air.",
                    },
                    "triggered_memories": ["Beat 64's November dawn — knowing this December return to Route 12 is even deeper."],
                    "emotions": {"surface_emotion": "radiant quiet steadiness", "hidden_underlying_emotion": "deep unhurried joy"},
                    "needs": ["Share one warm coffee with Claire, Rachel, Nora, Tobias, Sarah, and Daniel before heading north to Vermont"],
                    "intentions": "Step out into Kendall Square beside Konrad.",
                    "internal_monologue": "Twenty-two months left, zero lies left, and Europe still open when the clock runs out. Let us buy Tobias that hot coat.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Warm boyish pride quickly tucked back inside appellate-clerk poise.",
                    "whole_life_pressure": "Rescue Nora's winter car before Boston Parking Enforcement tows it off Charles Street.",
                    "sensory_perceptions": {
                        "sight": "Nora mouthing 'my car better still be there' with a grin.",
                        "hearing": "Dr. Brunner telling Konrad to buy him a hot coat.",
                        "touch_and_kinesthetics": "Warmth tingling back into his snow-chilled fingers.",
                        "smell": "Wet wool and birch.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 9's balcony pact — smiling at how far beyond parlor politics all of them grew."],
                    "emotions": {"surface_emotion": "bright satisfied grin", "hidden_underlying_emotion": "deep fraternal pride"},
                    "needs": ["Grab coffee on Kendall plaza and retrieve Nora's car before Monday's Burlington clerkship"],
                    "intentions": "Follow Claire and Nora out into the plaza sunshine.",
                    "internal_monologue": "Article Twelve dismissed with prejudice. Worth every parking ticket in Suffolk and Middlesex County.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded satisfaction watching all three Friday clocks settle cleanly.",
                    "whole_life_pressure": "Two PM meeting with Commissioner Diane Calloway and Rachel Solis.",
                    "sensory_perceptions": {
                        "sight": "Konrad bowing his head once in austere gratitude toward Dr. Vogel and the Basel speaker.",
                        "hearing": "The clean click of Vogel closing her folder.",
                        "touch_and_kinesthetics": "Damp wool coat warming gradually indoors.",
                        "smell": "Birch wood and winter snow.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Walking into Montpelier cafe in Beat 68 carrying Meridian's $1.8M check — grateful she chose the harder road."],
                    "emotions": {"surface_emotion": "cool luminous composure", "hidden_underlying_emotion": "warm fierce pride"},
                    "needs": ["Grab espresso outside with Rachel and the crew before meeting Calloway at two"],
                    "intentions": "Walk out into Kendall Square sun beside Sarah and Daniel.",
                    "internal_monologue": "Suffolk won, Dorchester warm, Bern closed clean. Not a bad morning for an unemployed lawyer.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unburdened joy seeing every friend standing upright in daylight.",
                    "whole_life_pressure": "January doctoral defense schedule waiting in her inbox.",
                    "sensory_perceptions": {
                        "sight": "Dr. Vogel nodding once toward Konrad with unmistakable respect.",
                        "hearing": "Basel's audio console clicking softly offline after Dr. Brunner's farewell.",
                        "touch_and_kinesthetics": "Warm tablet powered down cleanly under her arm.",
                        "smell": "Birch and cold glass.",
                        "taste": "Plain air.",
                    },
                    "triggered_memories": ["Beat 1's rainy table — remembering she once asked who was easier to read."],
                    "emotions": {"surface_emotion": "bright composed smile", "hidden_underlying_emotion": "overwhelming quiet gratitude"},
                    "needs": ["Get hot espresso on Kendall plaza and make sure Tobias did not get her Subaru towed"],
                    "intentions": "Unplug the Basel bridge cable cleanly and walk out with Tobias.",
                    "internal_monologue": "All three clocks cleared by noon. Now Tobias, you owe me a tow fee if Cambridge took my car.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s120},
        "player_handoff": {
            "active_dilemma": "Season 2's triple-clock climax settles completely at 12:00 PM sharp: Article 12 is dismissed with prejudice, Bern's 90-day restitution audit closes publicly, ALL Season 2 triggers are cleanly retired, and Konrad's October 2028 censure stays honestly intact.",
            "prompt": "Stepping out of the Swiss Consulate into bright snow-cleared Kendall Square sun at 12:35 PM beside Miriam, Claire, Rachel, Nora, Tobias, Sarah, and Daniel Kowalski, how do you meet the scarred, hard-won aftermath before the drive north?",
        },
    }
    beats.append((p120, b120))

    return beats


def build_beats_121_to_124() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 121-124 (Episode 3: Daylight Reckoning, Adult Intimacy & The Scarred Aftermath)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 121: Fri Dec 4, 2026 - 12:35 PM | Kendall Square Plaza | "Cold Air on Kendall Square"
    # Grounded prestige-TV decompression over hot espresso cups: Claire's real Delaware financial scar paired
    # with Calloway's modest public audit board beside Rachel; Tobias's Monday clerkship; Nora's Jan defense;
    # David Chen crossing the plaza alone toward 2:00 PM federal court without cheap gloating.
    # =========================================================================
    p121 = (
        "Advancing thirty-five minutes to 12:35 PM outside a sunlit corner bakery on snow-cleared Kendall Square "
        "plaza as coastal clouds finally break into sharp winter blue, I hand hot paper espresso cups around to "
        "Tobias, Claire Hargrove, Rachel Solis, Nora, Sarah Alvarez, Daniel Kowalski, and Miriam without making "
        "a victory speech. Pausing quietly beside Miriam when we spot Dr. David Chen stepping alone into Elliot "
        "Marcus's black town car across Main Street for his two PM federal allocution, I say simply to Claire "
        "and Rachel that Dorchester stayed warm because nobody in this circle traded truth for comfort, and ask "
        "what Monday morning actually looks like for each of them now that the sirens are off."
    )
    s121 = "\n".join([
        "EXT. KENDALL SQUARE PLAZA - AFTERNOON",
        "",
        "Sharp December sunlight glints off shoveled brick. Steam rises from paper espresso cups as across Main Street, Dr. David Chen ducks quietly into Elliot Marcus's waiting sedan. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_kendall_square_plaza",
            magnitude=50,
            changes={
                "lighting": "crisp_post_storm_december_sun_across_shoveled_brick_plaza",
                "atmosphere": "unsentimental_scarred_earned_camaraderie_after_triple_clock_reckoning",
                "access_security": "open_public_kendall_square_bakery_terrace",
            },
            cause="Coalition gathers outside the Swiss Consulate in bright winter air after closing all three Friday clocks",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=10,
            changes={
                "location": "kendall_square_plaza",
            },
            cause="Konrad shares quiet post-hearing espresso with his allies before driving north to Vermont",
        ),
        "",
        "CLAIRE HARGROVE",
        "Look across the crosswalk at David Chen getting into that town car and feel zero urge to cheer; a smart man traded twenty years of clean scholarship for a consulting fee and a hidden exponent. As for my Monday morning, Konrad, let us stay brutally honest: Delaware Chancery is still liquidating every dime of my six-year Meridian equity, so I am downsizing my Back Bay lease before New Year's.",
        "Still, Rachel and I just confirmed two o'clock with Commissioner Diane Calloway. Massachusetts is standing up an independent Open Civic Utility Audit Board to review every winter tariff in New England on plain public salaries, zero private-equity equity pools, zero gag clauses. Rachel writes the verification standards and I handle statutory enforcement. Less money by a factor of six, and I am going to sleep like stone. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "location": "kendall_square_plaza",
                "emotional": "breathless_proud_camaraderie -> grounded_unsentimental_renewal",
                "social_relational": "accepted_publicly_salaried_co_lead_of_massachusetts_open_civic_utility_audit_board_while_honoring_meridian_equity_loss",
            },
            cause="Claire accepts modest public-interest oversight work beside Rachel while bearing her real Meridian financial loss honestly",
        ),
        "",
        "RACHEL SOLIS",
        "My zero-PII SHA-256 verification protocol just became Massachusetts public tariff template, Konrad, and Dorchester's noon telemetry held clean at seventy-nine-point-five percent with zero triple-decker drops. Plus Sarah Alvarez just got Judge Callahan's fee order stamped so Halvorsen's estate covers every hour of my legal bill. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=25,
            changes={
                "location": "kendall_square_plaza",
                "emotional": "steady_unburdened_relief -> luminous_quiet_craft_pride",
                "social_relational": "appointed_lead_quantitative_auditor_for_massachusetts_open_civic_utility_audit_board",
            },
            cause="Rachel transitions cleanly from embattled whistleblower to independent public utility verification lead",
        ),
        "",
        "TOBIAS",
        "Good news on two fronts: Cambridge Parking Enforcement spared Nora's Subaru on Charles Street with only a forty-dollar warning ticket, and my Burlington appellate clerkship starts Monday at eight-thirty sharp. Claire, if you ever want a Vermont court clerk who can outrun Storrow Drive in snow boots, keep my number. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=25,
            changes={
                "location": "kendall_square_plaza",
                "emotional": "breathless_fierce_triumph -> warm_grounded_readiness",
                "social_relational": "begins_burlington_appellate_clerkship_monday_december_7",
            },
            cause="Tobias finishes Boston cleanly and prepares to launch his Vermont appellate clerkship Monday morning",
        ),
        "",
        "NORA",
        "Amherst and Montpelier just sent my formal Rule Nine defense date for January twenty-second, and my open replication audit hit four thousand six hundred downloads before lunch. No Belmont stipend, no glossy New Haven chair, just clean math nobody can seal. Wait until Prof. Gert hears how fast Claire ran up Main Street in wool trousers.",
        "",
        "DANIEL KOWALSKI",
        "Sarah and I are closing our files cleanly before sunset. Keep honoring that October 2028 Swiss wall cleanly up in Vermont, Konrad; Dr. Annika Vogel meant every word she said about Europe waiting when those twenty-two months run out.",
        "",
        "MIRIAM",
        "We are heading straight up Interstate Eighty-Nine before the highway freezes over tonight, everyone. Claire, Rachel, keep Dorchester warm; Nora, save us front-row seats in January; Tobias, buy warmer gloves before Monday. Let us go home to Vermont, Konrad.",
    ])
    b121 = {
        "turn_metadata": {
            "beat_id": 121,
            "scene_title": "Cold Air on Kendall Square",
            "location_id": "loc_kendall_square_plaza",
            "in_world_timestamp": "2026-12-04T12:35:00Z",
            "in_world_day_label": "Friday, Dec 04, 2026 - 12:35 PM",
        },
        "author_simulation": {
            "time_step_duration": "35 minutes",
            "calendar_check": "Advances monotonically +35m from 2026-12-04T12:00:00Z to 2026-12-04T12:35:00Z.",
            "why_cut_here": "Gives every Boston ally a crisp, scarred, earned resolution without melodrama or cheap financial resets, then pivots cleanly toward the winter drive home to Vermont.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "The coalition takes honest stock of what each person gained and permanently paid before splitting onto their winter roads.",
                    "what_if_they_fail": "Victory would ring hollow if anyone pretended the financial and institutional costs disappeared.",
                    "why_now": "12:35 PM — thirty-five minutes after Bern's noon bell, before winter dusk freezes I-89.",
                },
                "value_charge_flip": "coalition_tension: high_stakes_sprint -> grounded_adult_solidarity",
                "active_opposition_and_clock": "Permanent real-world scars (Claire's lost Meridian equity, Konrad's 22-month Bern censure, Chen's 2:00 PM federal court) keep triumph sober.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning in daylight still leaves Claire downsizing her lease, Nora without Belmont money, and Konrad serving 22 months of Bern censure. SHOULD: Honest work and unrigged belonging outlast every lost prestige perk.",
            "pressure_and_dilemma": "No cheap fairy-tale payout — every ally accepts modest, durable civic craft over lucrative silence.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["Her Meridian equity is permanently gone in Delaware", "She and Rachel are taking modestly paid public roles on Massachusetts's Open Civic Utility Audit Board"],
                    "falsely_believes": ["Her hardest public-interest battles in Boston are now behind her for the winter"],
                    "hides": ["Quiet amazed happiness feeling proud of her own name again"],
                    "must_not_know": ["That the Beacon Hill Civic Innovation Fund is already mailing a $900k consortium offer with a hidden page-three annex north to Miriam and Nora"],
                    "nested_tom": ["Claire believes Konrad and Miriam have earned every quiet winter morning waiting on Route 12"],
                },
                "npc_rachel_solis": {
                    "knows": ["Her SHA-256 verification protocol is now Massachusetts statutory template and Dorchester held 79.5% cleanly at noon"],
                    "falsely_believes": ["Utility vendors in New England will stop hiding opt-out friction once Massachusetts publishes her code"],
                    "hides": ["Bright quiet pride stepping out of Meridian's shadow permanently"],
                    "must_not_know": ["That European and American civic portals are already seeing rebranded Page 17 friction"],
                    "nested_tom": ["Rachel believes Claire Hargrove is the fiercest legal partner any engineer could ask for"],
                },
                "npc_nora": {
                    "knows": ["Her Rule 9 defense is locked for January 22 and her open audit passed 4,600 downloads"],
                    "falsely_believes": ["Academic politics will leave her alone until January"],
                    "hides": ["Deep quiet gratitude seeing David Chen drive away without feeling poisoned by bitterness"],
                    "must_not_know": ["That the Northeast Interstate Consortium is about to dangle $900,000 in front of her and Miriam tomorrow morning"],
                    "nested_tom": ["Nora believes watching Chen leave quietly proved everyone here outgrew petty status games"],
                },
            },
            "cause_and_effect": "Because all three Friday clocks resolved cleanly without breaking Konrad's Bern wall -> Claire and Rachel launch Massachusetts's Open Civic Utility Audit Board (honoring Claire's lost Meridian fortune), Tobias prepares for Monday's Burlington clerkship, and Nora locks her January defense -> Konrad and Miriam head north to Vermont.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Announces she won a massive settlement restoring her millions.",
                    "original_chosen_reaction": "States bluntly that Delaware is still stripping her six-year equity, she is downsizing her Back Bay lease, and she is taking a plain public salary at one-sixth the pay because she will sleep like stone.",
                    "new_light_reframe": "Locks in Season 2's anti-reset integrity — real virtue has real cost.",
                    "voice_fingerprint_check": "Dry unsentimental Boston candor ('downsizing my Back Bay lease before New Year's', 'Less money by a factor of six, and I am going to sleep like stone').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet sober gratitude seeing real people walk out of institutional warfare intact and uncorrupted.",
                    "whole_life_pressure": "Three-hour snowy drive north up I-89 back to Montpelier before black ice forms.",
                    "sensory_perceptions": {
                        "sight": "Bright sun sparkling on shoveled red brick; David Chen's dark sedan turning silently onto Broadway.",
                        "hearing": "Tobias laughing lightly about his forty-dollar Cambridge parking ticket.",
                        "touch_and_kinesthetics": "Warmth of a cardboard espresso sleeve against his bare fingers.",
                        "smell": "Fresh espresso, pine garlands, and cold winter wind.",
                        "taste": "Rich dark espresso.",
                    },
                    "triggered_memories": ["Beat 1's rainy seminar library — remembering how small and guarded his world felt seven weeks ago."],
                    "emotions": {"surface_emotion": "calm grounded warmth", "hidden_underlying_emotion": "deep quiet pride in every friend standing in this plaza"},
                    "needs": ["Get Miriam on the road north to Route 12 before evening freeze"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unburdened pride embracing a leaner, cleaner life.",
                    "whole_life_pressure": "Two PM meeting with Commissioner Calloway plus calling her Back Bay landlord about ending her lease cleanly.",
                    "sensory_perceptions": {
                        "sight": "Rachel smiling easily beside Sarah Alvarez without checking over her shoulder.",
                        "hearing": "Tobias teasing her about outrunning Storrow Drive.",
                        "touch_and_kinesthetics": "Hot espresso warming her snow-chilled palms.",
                        "smell": "Roasted espresso and cold harbor sun.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Signing her first Meridian partnership agreement six years ago thinking money bought autonomy."],
                    "emotions": {"surface_emotion": "dry sharp warmth", "hidden_underlying_emotion": "profound clean relief"},
                    "needs": ["Walk over to Commissioner Calloway's office with Rachel at two o'clock"],
                    "intentions": "Finish her espresso and hug Miriam briefly before heading downtown.",
                    "internal_monologue": "One-sixth the pay, zero gag clauses, and Rachel Solis beside me. Best trade I ever made.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Deep steady relief shedding three weeks of sleepless dread.",
                    "whole_life_pressure": "Drafting Massachusetts's winter verification spec before Monday.",
                    "sensory_perceptions": {
                        "sight": "Dorchester's 79.5% telemetry green on her phone screen.",
                        "hearing": "Claire accepting Calloway's public board calmly.",
                        "touch_and_kinesthetics": "Warm paper cup nestled between gloved palms.",
                        "smell": "Bakery cardamom and cold snow air.",
                        "taste": "Hot latte.",
                    },
                    "triggered_memories": ["Sliding her SHA-256 thumb drive into Sarah Alvarez's safe in Beat 78."],
                    "emotions": {"surface_emotion": "bright quiet calm", "hidden_underlying_emotion": "fierce lasting gratitude"},
                    "needs": ["Meet Commissioner Calloway beside Claire at two PM"],
                    "intentions": "Raise her cup gently toward Konrad and Miriam.",
                    "internal_monologue": "Seventy-nine-point-five percent at noon and zero triple-decker drops. Worth every sleepless hour.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free glowing quiet longing for the pine cabin and Vermont snow.",
                    "whole_life_pressure": "Three hours up I-89 before dusk glaze hits the mountain pass.",
                    "sensory_perceptions": {
                        "sight": "Bright winter sun warming Konrad's face completely free of tension.",
                        "hearing": "Nora promising front-row seats for January twenty-second.",
                        "touch_and_kinesthetics": "Warm coat shoulder leaning briefly against Konrad's arm.",
                        "smell": "Fresh espresso and cold clear air.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["The smell of birch wood smoke on Route 12."],
                    "emotions": {"surface_emotion": "warm unhurried smile", "hidden_underlying_emotion": "deep quiet joy ready to drive home"},
                    "needs": ["Say goodbye cleanly to Boston and drive north with Konrad"],
                    "intentions": "Tuck her empty cup into the bin and take Konrad's hand toward the parked car.",
                    "internal_monologue": "Everyone standing tall on clean ground. Now take me home to the snow, Konrad.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Sovereign quiet joy watching her friends scatter into earned futures.",
                    "whole_life_pressure": "Driving back to Montpelier with Tobias before he moves his boxes to Burlington Sunday.",
                    "sensory_perceptions": {
                        "sight": "Her Subaru keys dangling cheerfully off Tobias's thumb.",
                        "hearing": "Daniel Kowalski reminding Konrad about Europe waiting in October 2028.",
                        "touch_and_kinesthetics": "Warm wool scarf tucked snugly under her chin.",
                        "smell": "Espresso and fresh snow.",
                        "taste": "Hot coffee.",
                    },
                    "triggered_memories": ["Walking into Montpelier cafe in Beat 65 carrying New Haven's NDA offer."],
                    "emotions": {"surface_emotion": "luminous wry calm", "hidden_underlying_emotion": "deep enduring affection for this crew"},
                    "needs": ["Retrieve her Subaru from Charles Street and head north to Montpelier"],
                    "intentions": "Give Tobias a teasing shove toward Charles Street.",
                    "internal_monologue": "January twenty-second defense, four thousand six hundred downloads, and forty bucks in parking. Fair price.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp buoyant energy transitioning cleanly from graduate fellow to appellate clerk.",
                    "whole_life_pressure": "Unpacking his law books in Burlington before 8:30 AM Monday.",
                    "sensory_perceptions": {
                        "sight": "Bright blue winter sky over Kendall Square.",
                        "hearing": "Miriam telling him to buy warmer gloves.",
                        "touch_and_kinesthetics": "Cold metal car keys clinking warmly in his pocket.",
                        "smell": "Roasted coffee and snow.",
                        "taste": "Dark espresso.",
                    },
                    "triggered_memories": ["Sprinting four icy blocks with Claire twenty-five minutes ago."],
                    "emotions": {"surface_emotion": "easy bright humor", "hidden_underlying_emotion": "deep quiet pride"},
                    "needs": ["Pay the forty-dollar Cambridge ticket and get Nora's Subaru back to Vermont"],
                    "intentions": "Salute Konrad and Miriam warmly before walking off with Nora.",
                    "internal_monologue": "Burlington on Monday, forty-dollar ticket paid, Konrad cleared at noon. Good week.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s121},
        "player_handoff": {
            "active_dilemma": "Boston's triple-clock ordeal ends in bright winter sun with every real cost honored and every ally standing on clean ground; now the long snowy drive north returns Konrad and Miriam to Vermont.",
            "prompt": "Arriving back at the snow-quiet Route 12 cedar cabin at 7:40 PM Friday evening just as Prof. Gert steps onto the porch carrying hot spiced cider and an unexpected European envelope from Montpelier's public archive, how do you greet him?",
        },
    }
    beats.append((p121, b121))

    # =========================================================================
    # BEAT 122: Fri Dec 4, 2026 - 7:40 PM | Route 12 Cedar Cabin | "The Long Drive North"
    # Back home in snowy Vermont! Prof. Gert stops by with spiced cider, honors his permanently forfeited
    # Emeritus pension supplement with dry grace, and delivers Season 3 Hook #1: an official envelope from
    # Dr. Sabine Hofstetter's Geneva-Brussels Digital Governance Working Group inquiring about Konrad's
    # unaffiliated monograph chapters (strictly unpaid, respecting Oct 2028 censure!).
    # =========================================================================
    p122 = (
        "Advancing seven hours and five minutes up snowy Interstate Eighty-Nine to 7:40 PM Friday back inside "
        "our warm Route 12 cedar cabin as birch logs crackle steady in the iron woodstove, I open the pine porch "
        "door the instant Prof. Gert's boots crunch up the cleared walk carrying a battered stainless thermos of "
        "Ruth's spiced cider. Inviting him inside out of the Vermont wind without fussing over him, I listen "
        "quietly as he takes his permanently forfeited Emeritus pension in dry stride, congratulates Miriam on "
        "her sworn Consulate testimony, and sets a heavy cream European diplomatic envelope from Montpelier's "
        "public archive right onto the shelf above the stove."
    )
    s122 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Birch firelight warms knotty pine walls as snow settles softly against black glass. Prof. Gert stamps snow from his leather boots on the rug and sets a dented thermos beside two mugs. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=50,
            changes={
                "lighting": "warm_woodstove_glow_and_amber_table_lamp_against_deep_vermont_snow",
                "atmosphere": "quiet_homecoming_carrying_gerts_dry_grace_and_first_european_season_3_hook",
            },
            cause="Konrad and Miriam return to their off-campus Vermont cabin where Prof. Gert greets them",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "route12_cabin",
                "emotional": "calm_grounded_warmth -> deeply_settled_homecoming_stillness",
            },
            cause="Konrad returns lawfully off-campus to his Vermont study desk after clearing Bern's noon cutoff",
        ),
        "",
        "PROF. GERT",
        "Keep your chairs, I am staying five minutes flat before Ruth locks the driveway gate. Hot apple cider with clove, no brandy because you two just drove three hours through sleet. Tobias already called Margaret Hollis from the Interstate, and I must say, Miriam, reading how you dismantled Elliot Marcus with June Stowe dates gave an old ethics chair more pleasure than my lost Emeritus supplement ever bought. Yes, Konrad, the pension supplement is still permanently gone, and Ruth already traded our Zurich spring tickets for the Montreal train. Worth every cent. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=25,
            changes={
                "location": "route12_cabin",
                "emotional": "dry_unyielding_civic_vigilance -> warm_unsentimental_pride",
                "knowledge_gained": "article_12_dismissed_with_prejudice_and_halvorsen_arrested_after_callahan_rule_11_order",
            },
            cause="Gert honors his permanently forfeited Emeritus pension without self-pity while celebrating the coalition's clean daylight finish",
        ),
        "",
        "Gert reaches inside his tweed overcoat and lays a heavy cream envelope stamped with a blue Geneva-Brussels seal on the high pine mantel.",
        "",
        "PROF. GERT",
        "Before I vanish into the snow, one piece of public mail arrived at Montpelier's reading room desk this afternoon addressed to 'Konrad Lindner, Unaffiliated Author, On Social Gravity and Unrigged Choice.' Do not open it tonight; just know who sent it. Dr. Sabine Hofstetter, Rapporteur for the Geneva-Brussels European Digital Governance Working Group, writing jointly with a Washington Senate Commerce staff note.",
        "Apparently Dr. Annika Vogel's noon ruling and Nora's four-thousand-download audit crossed the Atlantic before tea. Three European welfare ministries just caught rebranded Meridian opt-out friction inside winter heating and pension portals, and Hofstetter explicitly wrote on the cover slip that she honors your October 2028 Swiss censure to the letter: zero fee, zero consulting contract, strictly requesting your published unaffiliated monograph chapters for 2027 public governance review. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_geneva_governance_inquiry",
            magnitude=75,
            changes={
                "ownership_possession": "npc_prof_gert_placed_unopened_on_cabin_pine_mantel",
                "spatial_location": "route12_cabin_pine_mantel",
                "functional_or_digital_state": "geneva_brussels_2027_digital_governance_inquiry_requesting_konrad_unaffiliated_published_monograph_strictly_honoring_oct_2028_censure",
            },
            cause="Season 3 Hook #1 arrives cleanly via Montpelier public archive without breaching Konrad's 2028 Bern censure",
        ),
        "",
        "MIRIAM",
        "Wait a minute, Arthur, we have been back inside Vermont for twenty minutes and two continents are already knocking on the Montpelier reading room? Thank you for putting it up on the high mantel where neither of us has to touch it before Saturday. Tell Ruth we owe her two loaves of rye bread next week. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "route12_cabin",
                "emotional": "warm_unhurried_smile -> amused_grounded_peace",
                "knowledge_gained": "geneva_brussels_digital_governance_group_requested_konrad_unaffiliated_monograph_chapters_strictly_honoring_2028_censure",
            },
            cause="Miriam absorbs the first Season 3 hook calmly while protecting tonight's quiet Vermont homecoming",
        ),
        "",
        "PROF. GERT",
        "Leave Geneva right up there on the wood shelf until tomorrow, both of you. Sixty thousand families in Dorchester are sleeping warm tonight because nobody in your corner cut a single ethical corner. Good night, Miriam; good night, Konrad. Latch the door behind me.",
    ])
    b122 = {
        "turn_metadata": {
            "beat_id": 122,
            "scene_title": "The Long Drive North",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-12-04T19:40:00Z",
            "in_world_day_label": "Friday, Dec 04, 2026 - 7:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 5 minutes",
            "calendar_check": "Advances monotonically +7h 05m from 2026-12-04T12:35:00Z to 2026-12-04T19:40:00Z.",
            "why_cut_here": "Anchors the Vermont homecoming, honors Prof. Gert's permanent pension sacrifice with dry dignity, plants Season 3 Hook #1 cleanly on the mantel, and leaves Konrad and Miriam alone in warm firelight.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Prof. Gert wants to check on Konrad and Miriam cleanly and deliver Geneva's inquiry without spoiling their first quiet night home.",
                    "what_if_they_fail": "They let new transatlantic stakes devour the one evening they earned.",
                    "why_now": "7:40 PM Friday — twenty minutes after Konrad and Miriam return from Boston.",
                },
                "value_charge_flip": "horizon: Boston_closed -> transatlantic_season_3_door_cracked_open",
                "active_opposition_and_clock": "Rebranded Meridian opt-out friction already surfacing across three European welfare ministries for 2027.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Even in snowbound Vermont, Konrad's unaffiliated scholarship is already drawing European and Washington attention. SHOULD: Tonight belongs solely to warm firelight and two people who survived Boston unbroken.",
            "pressure_and_dilemma": "Season 3 beckons from the pine mantel, yet both Konrad and Miriam choose presence over urgency tonight.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_prof_gert": {
                    "knows": [
                        "Dr. Annika Vogel dismissed Article 12 with prejudice and honored Konrad's Oct 2028 censure",
                        "Dr. Sabine Hofstetter of Geneva-Brussels Digital Governance sent an unpaid monograph inquiry strictly respecting Oct 2028",
                    ],
                    "falsely_believes": ["Geneva is the only new letter waiting in Montpelier's Friday post"],
                    "hides": ["Deep fatherly warmth watching Miriam and Konrad build an honest life together"],
                    "must_not_know": ["That the Northeast Interstate Consortium's $900k envelope for Miriam and Nora arrives in tomorrow morning's post"],
                    "nested_tom": ["Gert believes Konrad and Miriam will leave that Geneva envelope untouched until Saturday morning"],
                },
                "npc_miriam": {
                    "knows": ["Dr. Sabine Hofstetter in Geneva-Brussels inquired about Konrad's unaffiliated published chapters respecting his 2028 rail"],
                    "falsely_believes": ["Her own winter fieldwork can now proceed quietly without philanthropic interference"],
                    "hides": ["Warm quiet longing to lock the pine latch and pull Konrad close beside the stove"],
                    "must_not_know": ["That a $900k Northeast Interstate Consortium offer carrying a page-three annex arrives tomorrow morning"],
                    "nested_tom": ["Miriam believes Prof. Gert put that envelope on the high mantel on purpose so they would have tonight to themselves"],
                },
            },
            "cause_and_effect": "Because Dr. Vogel's noon ruling and Nora's audit circulated across Europe -> Dr. Sabine Hofstetter mails an unpaid 2027 digital-governance inquiry to Montpelier's public archive -> Prof. Gert sets Season 3 Hook #1 cleanly on the mantel and steps back into the Vermont snow, leaving Konrad and Miriam alone.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Gives a weeping sentimental monologue about passing the torch.",
                    "original_chosen_reaction": "Limits himself to five minutes before Ruth locks the driveway gate, cracks a dry joke about trading Zurich tickets for the Montreal train, and places Geneva's envelope up on the high mantel so it cannot ruin their night.",
                    "new_light_reframe": "Honors Gert's permanent pension loss with real Vermont flint and genuine affection.",
                    "voice_fingerprint_check": "Crisp dry Vermont academic wit ('Ruth locks the driveway gate', 'traded our Zurich spring tickets for the Montreal train').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded quiet settling into the warm pine cabin with zero urgency left.",
                    "whole_life_pressure": "Twenty-two months left on Bern; Chapter Four of his monograph waiting on the table.",
                    "sensory_perceptions": {
                        "sight": "Birch firelight across pine logs; the heavy cream Geneva envelope resting untouched on the mantel.",
                        "hearing": "Prof. Gert's boots crunching cheerfully down the snowy walk.",
                        "touch_and_kinesthetics": "Warm ceramic mug of clove cider warming his hands.",
                        "smell": "Wood smoke, hot spiced apple cider, and crisp Vermont pine.",
                        "taste": "Warm tart spiced cider.",
                    },
                    "triggered_memories": ["Beat 64's November morning when Gert dropped off sourdough and his Montpelier scholar card."],
                    "emotions": {"surface_emotion": "quiet warm serenity", "hidden_underlying_emotion": "deep humble gratitude looking across the room at Miriam"},
                    "needs": ["Latch the porch door cleanly and spend an unhurried winter evening completely present with Miriam"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Deep dry satisfaction seeing his two favorite scholars safe and unbroken.",
                    "whole_life_pressure": "Ruth is holding hot soup back at Montpelier.",
                    "sensory_perceptions": {
                        "sight": "Snow glittering quietly over the Route 12 pines.",
                        "hearing": "The pine cabin door latching gently behind him.",
                        "touch_and_kinesthetics": "Crisp night frost stinging his cheeks above his wool scarf.",
                        "smell": "Birch woodsmoke from Konrad's chimney.",
                        "taste": "Clove cider.",
                    },
                    "triggered_memories": ["Beat 56 when he forfeited his pension supplement — knowing tonight proved it ten times over."],
                    "emotions": {"surface_emotion": "brisk dry humor", "hidden_underlying_emotion": "warm fierce pride"},
                    "needs": ["Get home to Ruth before dinner cools"],
                    "intentions": "Walk steadily down the shoveled path to his Volvo.",
                    "internal_monologue": "Geneva knocking before dinner. Let them have tonight; Monday comes soon enough.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free warm unhurried closeness filling the silent pine cabin.",
                    "whole_life_pressure": "None tonight — every Boston clock has stopped.",
                    "sensory_perceptions": {
                        "sight": "Orange birch coals glowing steady through the iron stove grate; Konrad setting his cider mug beside his notebook.",
                        "hearing": "Soft snow ticking lightly against the cedar skylight.",
                        "touch_and_kinesthetics": "Warmth radiating off the iron stove across her wool sleeves.",
                        "smell": "Clove cider and cedar wood.",
                        "taste": "Spiced apple.",
                    },
                    "triggered_memories": ["Beat 111 in Cambridge before noon — realizing tonight carries zero subpoenas and zero dread."],
                    "emotions": {"surface_emotion": "soft bright ease", "hidden_underlying_emotion": "deep chosen desire and tenderness"},
                    "needs": ["Leave Geneva on the mantel and step completely into Konrad's warmth tonight"],
                    "intentions": "Pour two fresh cups of cider and step close beside the pine table.",
                    "internal_monologue": "Geneva can wait until Saturday. Tonight the latch is shut and the stove is warm.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s122},
        "player_handoff": {
            "active_dilemma": "Prof. Gert leaves Season 3 Hook #1 resting unopened on the high pine mantel and steps back into the Vermont snow, giving Konrad and Miriam their first wholly unthreatened winter evening since Boston began.",
            "prompt": "Latching the cedar cabin door at 9:50 PM with birch firelight warming the quiet room and Beat Sixteen's creased card resting beside your October twenty-first censure order, how do you meet Miriam tonight?",
        },
    }
    beats.append((p122, b122))

    # =========================================================================
    # BEAT 123: Fri Dec 4, 2026 - 9:50 PM | Route 12 Cedar Cabin | "No Armor Left"
    # CONSENSUAL ADULT INTIMACY SEQUENCE #1 (50% non-graphic soft-erotic literary prose paired with Beat 124's
    # crisp HBO fade-to-black). 100% trigger-free Miriam & Konrad; zero stock clichés, zero banned rolling tics!
    # =========================================================================
    p123 = (
        "Advancing two hours and ten minutes to 9:50 PM inside the hushed Route 12 cedar cabin as snow deepens "
        "silently across the skylight and orange birch coals warm the pine floor, I unfasten my wool sweater "
        "beside the iron stove and set Beat Sixteen's creased white index card cleanly beside my October "
        "twenty-first Bern censure order on the oak corner desk. Turning wholly unarmored to Miriam without a "
        "single clever line or lingering defense, I tell her quietly that she did not merely hold Dr. Annika "
        "Vogel's room today, she held the truest version of both of us in plain daylight, and draw her slowly "
        "against my chest when she sets her mug down and steps straight into my reach."
    )
    s123 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Stove coals cast warm gold across pine beams. Miriam sets her ceramic cider mug aside, slides her fingers along Konrad's open collar, and lifts her mouth warmly to his. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "emotional": "deeply_settled_homecoming_stillness -> unarmored_present_sensual_warmth",
            },
            cause="Konrad meets Miriam completely free of Boston's clocks or European armor beside the winter stove",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "amused_grounded_peace -> unhurried_radiant_chosen_desire",
                "physiological": "warm_flushed_calm_and_slow_close_breath_by_stove_glow",
            },
            cause="100% trigger-free Miriam initiates unhurried sensual closeness celebrating survival without compromise",
        ),
        "",
        "MIRIAM",
        "Look at those two pieces of paper sitting side by side on your oak desk, Konrad: October twenty-first from Bern and October seventeenth from the granite ridge, and not a single subpoena or midnight clock ticking anywhere in this cabin tonight. Come closer to the stove light and let me pull this heavy wool cleanly over your shoulders.",
        "Mmm... kiss me slow like that, right across my lips first before you brush your mouth warm along the side of my jaw and down the curve of my throat. Feel how different this feels from every tense night in Cambridge? Zero sirens outside, zero courtroom timetables waiting at seven AM, only snow on the skylight and your warm palms sliding smoothly along my waist and ribs beneath my flannel shirt.",
        "",
        "She eases her flannel shirt loose over warm shoulders, pressing close against his chest as they sink unhurriedly onto the wool quilt beside the hearth.",
        "",
        "MIRIAM",
        "Yes... trace your fingertips slowly across my collarbone and down the warm hollow along my spine, Konrad, taking every quiet minute we never got in Boston. I love the way your breath turns low and steady right beside my ear when you stop carrying two continents on your back and just feel skin warm against skin.",
        "Stay right here over me, lips lingering warm across my mouth and neck while my hands move slowly down your shoulders and back. Feel how effortless it is to pull you closer when neither of us is bracing for dawn or guarding one corner of a courtroom. Do not rush a single beat of this night, Konrad. Seven weeks ago you poured dark Sumatran coffee behind my back wondering whether anyone really chooses freely inside a warm room. Look at us tonight under pine beams with every card face-up on the desk, Geneva untouched on the mantel, and zero levers left anywhere between us. Kiss me again, slow and deep, and let the whole winter wait outside the glass until morning. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "low_warm_birch_hearth_glow_across_wool_quilt",
                "atmosphere": "deep_unhurried_chosen_adult_intimacy_after_season_2_climax",
            },
            cause="Warm hearth light settles over Konrad and Miriam's unarmored Friday night together",
        ),
    ])
    b123 = {
        "turn_metadata": {
            "beat_id": 123,
            "scene_title": "No Armor Left",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-12-04T21:50:00Z",
            "in_world_day_label": "Friday, Dec 04, 2026 - 9:50 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 10 minutes",
            "calendar_check": "Advances monotonically +2h 10m from 2026-12-04T19:40:00Z to 2026-12-04T21:50:00Z.",
            "why_cut_here": "Delivers Season 2 Finale's first earned adult sensual sequence (50% non-graphic soft-erotic literary prose) right before Beat 124's crisp HBO fade-to-black into Saturday morning's Season 3 Hook #2.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want one wholly unguarded winter night belonging purely to chosen adult closeness after seven weeks of institutional war.",
                    "what_if_they_fail": "They carry Boston's vigilance into bed and never inhabit the peace they fought to win.",
                    "why_now": "9:50 PM Friday — first night home in Vermont with every Season 2 trigger retired.",
                },
                "value_charge_flip": "intimacy: battle_eve_urgency -> unhurried_equal_belonging",
                "active_opposition_and_clock": "None tonight — Geneva's envelope sits untouched on the mantel until Saturday.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: For seven weeks, intimacy always lived inside the shadow of morning hearings or subpoenas. SHOULD: Tonight proves unrigged choice and mutual desire stand wholly on their own in quiet Vermont winter.",
            "pressure_and_dilemma": "Complete emotional parity with zero conditional triggers, zero parlor tricks, and zero scores kept.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Every Season 2 clock is finished, Konrad is cleared of Article 12, and she is 100% trigger-free"],
                    "falsely_believes": ["Saturday morning will bring nothing sharper than dark Sumatran coffee and snow shoveling"],
                    "hides": ["Overwhelming warm joy feeling completely seen and completely equal"],
                    "must_not_know": ["That Montpelier's Saturday mail carries a $900k Northeast Interstate Consortium offer with a subtle page-three confidentiality trap"],
                    "nested_tom": ["Miriam believes Konrad has finally shed the last ounce of guilt over October 15"],
                },
            },
            "cause_and_effect": "Because all three Friday clocks closed cleanly and Prof. Gert left Geneva on the mantel -> Konrad and Miriam share a wholly unguarded, trigger-free winter night beside the Vermont stove -> Crisp HBO fade-to-black carries straight into Saturday morning clarity.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Falls into breathy romance-novel stock clichés or forgets their shared intellectual history.",
                    "original_chosen_reaction": "Weaves genuine sensory warmth (lips, jaw, collarbone, waist, quiet breath) seamlessly with sharp, affectionate self-awareness about Beat 1's coffee and Beat 16's card.",
                    "new_light_reframe": "Elevates intimacy into thematic culmination — adult desire as the lived proof of unrigged choice.",
                    "voice_fingerprint_check": "Warm, lucid, intellectually grounded sensuality ('Zero sirens outside, zero courtroom timetables waiting at seven AM', 'let the whole winter wait outside the glass').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total unhurried physical and emotional presence — completely free of strategic distance.",
                    "whole_life_pressure": "None tonight; woodstove banked warm for Vermont sub-zero air.",
                    "sensory_perceptions": {
                        "sight": "Warm orange stove light curving across Miriam's collarbone and bright dark eyes.",
                        "hearing": "Her low unhurried voice and soft winter snow brushing cedar skylights.",
                        "touch_and_kinesthetics": "Warm skin, smooth flannel sliding away, steady warmth of her hands along his shoulders.",
                        "smell": "Wood smoke, cedar pine, and warm clean skin.",
                        "taste": "Warm lips and faint clove cider.",
                    },
                    "triggered_memories": ["Beat 1's guarded parlor table — marveling quietly at how completely honest love replaced control."],
                    "emotions": {"surface_emotion": "deep warm tenderness", "hidden_underlying_emotion": "quiet luminous gratitude"},
                    "needs": ["Stay wholly present beside Miriam through the winter night"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free chosen adult desire and deep serene trust.",
                    "whole_life_pressure": "None tonight.",
                    "sensory_perceptions": {
                        "sight": "Warm hearth gold reflecting in Konrad's unguarded dark eyes.",
                        "hearing": "The quiet crackle of settling birch wood and his steady breath beside her ear.",
                        "touch_and_kinesthetics": "His warm hands tracing her waist and collarbone as wool quilt folds warm beneath them.",
                        "smell": "Cedar beams, winter wool, and warm skin.",
                        "taste": "Warm slow kiss.",
                    },
                    "triggered_memories": ["Beat 16's windy granite ridge — knowing she meant every single syllable of 'still choosing the room'."],
                    "emotions": {"surface_emotion": "unhurried warm longing", "hidden_underlying_emotion": "profound settled love"},
                    "needs": ["Share tonight completely without clocks, levers, or hurry"],
                    "intentions": "Draw Konrad close into the warm hearth-lit quilt.",
                    "internal_monologue": "Every card face-up, every debt paid honestly, and all of tonight ours.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s123},
        "player_handoff": {
            "active_dilemma": "Unhurried, wholly equal adult warmth beside the winter stove fades cleanly to black across the snowy Vermont night, carrying straight into Saturday morning frost and Season 3's second surprise.",
            "prompt": "Cutting across a ten-hour-and-twenty-five-minute HBO fade-to-black into snow-bright Saturday morning at 8:15 AM as Miriam brews dark Sumatran coffee and opens Montpelier's morning post, what greets you across the pine table?",
        },
    }
    beats.append((p123, b123))

    # =========================================================================
    # BEAT 124: Sat Dec 5, 2026 - 8:15 AM | Route 12 Cedar Cabin | "Crisp Saturday Frost"
    # CRISP HBO FADE TO BLACK (+10h 25m overnight skip) -> Morning-after warmth & Season 3 Hook #2:
    # The Northeast Interstate University Consortium on Civic Metrics (backed by Beacon Hill Civic Innovation Fund)
    # offers Miriam & Nora a $900k open-fieldwork fellowship carrying a polite page-three "Model Stability
    # Confidentiality Annex" mirroring Meridian's old trade-secret denominator trap!
    # =========================================================================
    p124 = (
        "Cutting cleanly across a ten-hour-and-twenty-five-minute overnight fade-to-black into frost-bright "
        "Saturday morning at 8:15 AM, December fifth inside the sunlit Route 12 cabin, I stir the woodstove coals "
        "back to flame and carry two steaming stoneware mugs of dark Sumatran coffee to the pine table where "
        "Miriam sits wrapped in her thick cream wool cardigan sorting Friday's forwarded Montpelier mail beside "
        "Geneva's unopened diplomatic envelope. Watching her eyebrows lift sharply as she flips to page three "
        "of a glossy ivory university consortium letter, I set her mug down beside Beat Sixteen's white index "
        "card and ask softly what polite trap just crossed our threshold twenty-four hours after Boston."
    )
    s124 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "Brilliant Saturday snow glare floods pine floorboards. Miriam sits wrapped in a thick wool cardigan beside two steaming dark Sumatran mugs, tapping a crisp ivory letter open on the table. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "brilliant_saturday_dec_5_frost_sunlight_across_pine_table",
                "atmosphere": "lucid_morning_after_warmth_meeting_polite_philanthropic_season_3_hook",
            },
            cause="Crisp overnight fade-to-black cuts straight to frost-bright Saturday morning clarity",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "unarmored_present_sensual_warmth -> lucid_amused_morning_alertness",
            },
            cause="Konrad moves cleanly from warm winter sleep into sharp Saturday morning observation",
        ),
        "",
        "MIRIAM",
        "Good morning, you stove-stoking menace, and thank you for the dark Sumatran. Listen to this before we even touch Dr. Sabine Hofstetter's Geneva envelope up on the mantel. Look what arrived overnight by priority courier from the newly incorporated Northeast Interstate University Consortium on Civic Metrics, linking New Haven, Cambridge, and Amherst under a brand-new philanthropic endowment called the Beacon Hill Civic Innovation Fund.",
        "Page one reads like a dream: they want Nora Lindholm and me to co-direct a nine-hundred-thousand-dollar open-fieldwork fellowship starting January fifteenth to replicate our Stowe and Dorchester seventy-nine-point-four percent public-choice benchmarks across six northeastern states. Zero tuition stress, full research staff, guaranteed open publication of final summary rates. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_consortium_fellowship_offer",
            magnitude=75,
            changes={
                "ownership_possession": "npc_miriam_laid_open_on_cabin_pine_table",
                "spatial_location": "route12_cabin_pine_table",
                "functional_or_digital_state": "900k_northeast_interstate_consortium_offer_to_miriam_and_nora_containing_page_3_model_stability_confidentiality_annex",
            },
            cause="Season 3 Hook #2 lands on the pine table pairing $900k academic prestige with a hidden page-three corporate annex",
        ),
        "",
        "Miriam turns the crisp ivory paper cleanly around so Konrad can read footnote seven on page three without touching it.",
        "",
        "MIRIAM",
        "Now read footnote seven on page three under the soothing title 'Model Stability Confidentiality Annex.' To preserve 'commercial partner interoperability,' participating fellows agree not to disclose raw intermediate click-step dropout denominators supplied by Consortium municipal software sponsors without thirty-day advisory board review. And guess who chairs the Beacon Hill Civic Innovation Fund's philanthropic advisory board? Two former State House finance trustees who sat on Raymond Donovan's old municipal bond committee, plus a Brussels software shell calling itself Adaptive Civic Systems!",
        "Honestly, Konrad, you have to laugh at the elegance of it. We beat the loud private-equity sharks in Suffolk Superior Court yesterday at ten AM, and less than twenty-four hours later the polite university philanthropists knock on the front door carrying nine hundred thousand dollars and a quiet footnote on page three. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "unhurried_radiant_chosen_desire -> razor_amused_morning_clarity",
                "knowledge_gained": "consortium_900k_offer_contains_page_3_model_stability_annex_masking_raw_dropout_denominators",
            },
            cause="Miriam spots the exact Meridian-style denominator trap buried inside polite philanthropic prose",
        ),
        "",
        "She takes a slow, pleased sip of dark Sumatran coffee, brushing her warm foot lightly against his wool sock beneath the pine table.",
        "",
        "MIRIAM",
        "Nora already texted that her identical ivory courier packet landed on her Montpelier porch ten minutes ago, and Prof. Gert unlocked the Montpelier reading room for eleven o'clock so we can lay Geneva's envelope right beside this glossy nine-hundred-thousand-dollar snare and put Claire Hargrove on speaker from Boston. Drink your coffee warm first, Konrad. Notice how much easier it is to read polite traps when you woke up completely free?",
    ])
    b124 = {
        "turn_metadata": {
            "beat_id": 124,
            "scene_title": "Crisp Saturday Frost",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-12-05T08:15:00Z",
            "in_world_day_label": "Saturday, Dec 05, 2026 - 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 25 minutes",
            "calendar_check": "Advances monotonically +10h 25m via crisp HBO fade-to-black from 2026-12-04T21:50:00Z to 2026-12-05T08:15:00Z.",
            "why_cut_here": "Completes the 50/50 intimacy-to-aftermath HBO rhythm and launches Season 3 Hook #2 cleanly over morning Sumatran coffee without stealing Saturday's warmth.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Beacon Hill Civic Innovation Fund wants to buy Miriam and Nora's hard-won Dorchester credibility for $900k while quietly re-sealing raw step-level dropout denominators.",
                    "what_if_they_fail": "Predatory behavioral engineering simply moves from private-equity firms into respectable university philanthropies.",
                    "why_now": "8:15 AM Saturday — 24 hours after Boston's victory, while the Northeast Consortium hopes prestige fatigue makes them sign fast.",
                },
                "value_charge_flip": "morning_calm: quiet_rest -> sharp_season_3_recognition",
                "active_opposition_and_clock": "Polite corporate-philanthropic capture ($900k Northeast Interstate Consortium + Brussels 'Adaptive Civic Systems' shell) targeting January 15 launch.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Predatory opt-out architecture does not die when one private-equity firm collapses; it puts on an ivory university-consortium coat and offers $900,000. SHOULD: Daylight audit standards must follow the architecture wherever it hides.",
            "pressure_and_dilemma": "Miriam and Nora genuinely need sustainable academic research funding, making a $900k interstate fellowship with one polite footnote far subtler than Meridian's blunt threats.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "The Northeast Interstate Consortium offered her and Nora $900k starting Jan 15 carrying a page-three 'Model Stability Confidentiality Annex' hiding raw click-step dropout denominators",
                        "A Brussels software shell called Adaptive Civic Systems sits on the philanthropic advisory board",
                    ],
                    "falsely_believes": ["Geneva's envelope on the mantel and this Boston consortium offer are completely unrelated"],
                    "hides": ["Warm morning affection mixing effortlessly with sharp ethnographic amusement"],
                    "must_not_know": ["That Dr. Sabine Hofstetter's Geneva inquiry is about to link 'Adaptive Civic Systems' directly to Martin Lindqvist's former Brussels partner in Beat 126"],
                    "nested_tom": ["Miriam believes Claire Hargrove is going to laugh out loud when she hears who sits on that philanthropic board"],
                },
            },
            "cause_and_effect": "Because Boston's 79.4% open charter proved transparent civic choice works -> Polite corporate-backed philanthropists immediately offer Miriam and Nora $900k to co-opt their credibility under a page-three denominator annex -> The coalition convenes at 11:00 AM in Montpelier to audit both Season 3 horizons together.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gasps in melodramatic shock that evil never sleeps.",
                    "original_chosen_reaction": "Chuckles dryly over hot Sumatran coffee while sliding her warm foot against Konrad's wool sock, admiring how smoothly the sharks changed from private-equity suits into ivory philanthropy stationery.",
                    "new_light_reframe": "Shows how seasoned, unshakeable, and deeply bonded Konrad and Miriam are entering Season 3.",
                    "voice_fingerprint_check": "Sharp anthropological irony ('under the soothing title Model Stability Confidentiality Annex', 'you have to laugh at the elegance of it').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp lucid alertness paired with quiet morning warmth beside Miriam.",
                    "whole_life_pressure": "11:00 AM Montpelier reading room table with Nora, Tobias, Gert, and Claire on speaker.",
                    "sensory_perceptions": {
                        "sight": "Bright morning frost gleaming across white pine branches; glossy ivory stationery open beside Beat 16's creased card.",
                        "hearing": "Miriam's warm amused voice reading footnote seven aloud.",
                        "touch_and_kinesthetics": "Gentle brush of her warm wool-socked foot against his beneath the table.",
                        "smell": "Fresh coarse-ground dark Sumatran coffee and birch fire.",
                        "taste": "Rich black Sumatran roast.",
                    },
                    "triggered_memories": ["Beat 64's November morning over Briggs coffee — recognizing the exact cyclic elegance of new horizons arriving in plain daylight."],
                    "emotions": {"surface_emotion": "warm lucid calm", "hidden_underlying_emotion": "quiet sharp amusement spotting the Brussels software shell name"},
                    "needs": ["Carry both envelopes to Montpelier's public reading room at eleven without letting urgency steal breakfast"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free sunlit ease paired with razor scholarly instincts.",
                    "whole_life_pressure": "Eleven AM Montpelier table with Nora and Gert.",
                    "sensory_perceptions": {
                        "sight": "Steaming dark coffee beside crisp ivory stationery and bright snow outside.",
                        "hearing": "Birch logs settling softly inside the cast-iron stove.",
                        "touch_and_kinesthetics": "Soft heavy wool cardigan warm over her shoulders; Konrad's ankle steady beneath the pine table.",
                        "smell": "Dark Sumatran coffee and pine resin.",
                        "taste": "Bold dark roast.",
                    },
                    "triggered_memories": ["Beat 72 when Nora walked out on $115k over Annex B — smiling at how the offer just multiplied by eight."],
                    "emotions": {"surface_emotion": "warm dry amusement", "hidden_underlying_emotion": "deep grounded happiness waking up beside Konrad"},
                    "needs": ["Finish coffee unhurriedly and lay both letters before Nora, Gert, and Claire at eleven"],
                    "intentions": "Take another unhurried sip of dark Sumatran before pulling on her winter boots.",
                    "internal_monologue": "Nine hundred thousand dollars and a quiet footnote on page three. Good morning, Season Three.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s124},
        "player_handoff": {
            "active_dilemma": "Over frost-bright Saturday coffee, Season 3 Hook #2 lands squarely beside Geneva's envelope: a $900,000 Northeast Interstate Consortium fellowship for Miriam and Nora concealing a page-three denominator-secrecy annex backed by a Brussels software shell.",
            "prompt": "Meeting Nora, Tobias, Prof. Gert, and Claire Hargrove (on Boston speakerphone) inside the sunlit Montpelier Public Reading Room at 11:00 AM Saturday, how do you lay out both horizons and plant Season Three's first sunlight safeguard cleanly in daylight?",
        },
    }
    beats.append((p124, b124))

    return beats


def build_beats_125_to_128() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 125-128 (Episode 4: The Winter Ledger, Season 3 Triggers & The Closing Curtain)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 125: Sat Dec 5, 2026 - 11:00 AM | Montpelier Public Reading Room | "The Montpelier Table"
    # Coalition inspects both Season 3 hooks off-campus; Konrad stays cleanly inside Bern's 2028 wall while
    # planting Season 3 Trigger #1 (trg_consortium_sunlight_covenant) on Claire Hargrove (Massachusetts Open
    # Civic Utility Audit Board) — zero triggers on Miriam!
    # =========================================================================
    p125 = (
        "Advancing two hours and forty-five minutes to 11:00 AM Saturday inside Montpelier's sunlit public "
        "reading room wholly off Alder Ridge campus, I sit beside Miriam, Nora, Tobias, and Prof. Gert around "
        "the wide oak table with Claire Hargrove connected live on speakerphone from Boston. Setting my unopened "
        "Geneva envelope beside Nora's identical ivory Northeast Interstate Consortium packet while noting aloud "
        "that my October 2028 Bern censure keeps me strictly out of Boston's utility board, I ask Claire simply "
        "whether Massachusetts's brand-new Open Civic Utility Audit Chair intends to let a nine-hundred-thousand-"
        "dollar university philanthropy hide raw click-step dropout denominators behind a polite page-three "
        "footnote before January fifteenth."
    )
    s125 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - MORNING",
        "",
        "Bright winter sun warms tall municipal shelves and oak reading tables. Nora lays her ivory consortium packet directly beside Miriam's copy as Claire Hargrove's crisp voice fills the speakerphone. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "bright_saturday_dec_5_snow_sunlight_across_oak_archive_tables",
                "atmosphere": "lucid_off_campus_strategy_table_launching_season_3_sunlight_guard",
            },
            cause="Coalition reconvenes lawfully off-campus in Montpelier to dissect both Season 3 envelopes",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=10,
            changes={
                "location": "montpelier_reading_room",
            },
            cause="Konrad meets allies lawfully off-campus while strictly upholding his October 2028 Bern rail",
        ),
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Let me laugh once before I get angry, everyone. Yesterday afternoon Commissioner Calloway handed Rachel Solis and me statutory authority over Massachusetts's new Open Civic Utility Audit Board, and this morning I pulled the Massachusetts charity registration for that glossy 'Beacon Hill Civic Innovation Fund' dangling nine hundred thousand dollars in front of Miriam and Nora. Two trustees come straight off Raymond Donovan's former bond circle, and their technical underwriter is a Brussels software entity named Adaptive Civic Systems.",
        "Konrad, you stay cleanly on your side of Bern's 2028 wall where you belong, because you just asked the exact question my new office was built to answer. Hear my word on this public reading-room table: if any philanthropic trustee or interstate university consortium pitches that nine-hundred-thousand-dollar fellowship to Boston's municipal board or New England campuses carrying a 'Model Stability Confidentiality Annex' hiding raw step-level dropout denominators, I will publish every donor-board overlap and raw vendor exit denominator onto the Massachusetts public ledger before a single university president lifts a pen. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_consortium_sunlight_covenant",
            trigger_id="trg_consortium_sunlight_covenant",
            targets=["npc_claire_hargrove"],
            magnitude=75,
            changes={
                "name": "The Consortium Sunlight Covenant",
                "activation_status": "active",
                "condition": "Whenever philanthropic trustees or interstate university boards pitch the $900k Beacon Hill Civic Innovation Fund to New England campuses or municipal agencies carrying a Model Stability Confidentiality Annex hiding raw click-step dropout denominators, Claire Hargrove's post-Meridian public-audit vigilance compels her to publish every donor-board overlap and raw vendor exit denominator onto the Massachusetts public ledger before any university signs.",
                "exceptions": [
                    "Suspended if an active federal grand-jury seal bars premature release of subpoenaed philanthropic donor records",
                    "Does not breach Delaware Chancery confidentiality governing closed Meridian investor liquidation",
                ],
                "hard_invariants": [
                    "Claire Hargrove strictly honors Konrad Lindner's October 2028 Bern censure with zero Boston utility consulting or fees",
                    "Cannot be dissolved until the Northeast Interstate Consortium either strips its page-three confidentiality annex publicly or withdraws the offer",
                ],
                "cooldown_or_timer_hours": 720.0,
                "intensity_driver": "january_15_2027_consortium_launch_window_open",
            },
            cause="Konrad's daylight question anchors Claire Hargrove's new public-audit mandate against polite philanthropic denominator-hiding",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "emotional": "grounded_unsentimental_renewal -> razor_civic_watchdog_resolve",
                "knowledge_gained": "beacon_hill_civic_innovation_fund_traces_to_brussels_entity_adaptive_civic_systems",
            },
            cause="Claire traces the $900k philanthropic consortium to Adaptive Civic Systems and commits to public ledger disclosure",
        ),
        "",
        "NORA",
        "Good, because Miriam and I are not signing a single annex that blacks out raw intermediate dropout rates, even if they add another zero onto nine hundred thousand dollars. Better yet, why turn it down quietly when we can tell Amherst and New Haven publicly that we accept ONLY if footnote seven dies on page one?",
        "",
        "TOBIAS",
        "Wait a second, Nora, listen to the name Claire just read off the Massachusetts charity filing: Adaptive Civic Systems in Brussels. And whose blue diplomatic seal is sitting right beside your packet on Konrad's side of the table? Geneva-Brussels European Digital Governance Working Group! You do not think those two Brussels addresses are a coincidence, do you?",
        "",
        "PROF. GERT",
        "Not in a million Vermont winters, Tobias. Open that Geneva envelope right now, Konrad, and look at the Tuesday three PM public-archive call line Dr. Sabine Hofstetter offered. Dr. Helene Keller already sent word from Basel that she will introduce Hofstetter formally on the recorded municipal line Tuesday afternoon, wholly unpaid and wholly inside your October 2028 compliance rails. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=25,
            changes={
                "location": "montpelier_reading_room",
                "knowledge_gained": "consortium_900k_offer_links_to_brussels_adaptive_civic_systems_ahead_of_tuesday_geneva_call",
            },
            cause="Prof. Gert spots the transatlantic overlap connecting the $900k university consortium to Geneva's Tuesday call",
        ),
        "",
        "MIRIAM",
        "Look how clean this table is, Arthur: Nora defending her dissertation in daylight, Tobias clerking in Burlington Monday, Claire guarding Boston's open ledger, and Geneva dialing Montpelier Tuesday afternoon. Enjoy Sunday's snow first, everyone; Tuesday we ask Dr. Sabine Hofstetter who actually owns Adaptive Civic Systems.",
    ])
    b125 = {
        "turn_metadata": {
            "beat_id": 125,
            "scene_title": "The Montpelier Table",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2026-12-05T11:00:00Z",
            "in_world_day_label": "Saturday, Dec 05, 2026 - 11:00 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h 45m from 2026-12-05T08:15:00Z to 2026-12-05T11:00:00Z.",
            "why_cut_here": "Plants Season 3 Trigger #1 (trg_consortium_sunlight_covenant) cleanly on Claire Hargrove without touching Miriam's 100% trigger-free status, links both Season 3 hooks via Brussels's Adaptive Civic Systems, and bridges straight to Tuesday's Geneva call.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "The coalition wants to expose who sits behind the Beacon Hill Civic Innovation Fund's $900k page-three annex before January 15.",
                    "what_if_they_fail": "Predatory opt-out friction quietly migrates into respectable New England universities under philanthropic cover.",
                    "why_now": "11:00 AM Saturday — 40 days before the January 15 consortium launch, three days ahead of Geneva's Tuesday call.",
                },
                "value_charge_flip": "season_3_hooks: two_separate_letters -> linked_transatlantic_network",
                "active_opposition_and_clock": "January 15, 2027 Northeast Interstate Consortium launch + Brussels shell Adaptive Civic Systems.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Corporate behavioral-friction vendors have shifted from private-equity firms to glossy university philanthropies backed by Brussels software shells. SHOULD: Public ledger sunlight follows every denominator annex across borders without breaching Konrad's 2028 rail.",
            "pressure_and_dilemma": "Miriam and Nora want to counter-propose accepting the $900k ONLY if footnote seven dies publicly, forcing the Consortium's sponsors into daylight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Newly planted Season 3 trigger anchoring Claire Hargrove's Massachusetts Open Civic Utility Audit Board against philanthropic denominator-hiding while strictly honoring Konrad's Oct 2028 Bern rail.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["The Beacon Hill Civic Innovation Fund is underwritten by Brussels entity Adaptive Civic Systems and former Donovan bond trustees"],
                    "falsely_believes": ["Adaptive Civic Systems is merely a brand-new European policy startup"],
                    "hides": ["Fierce watchdog relish putting her new statutory authority straight to work"],
                    "must_not_know": ["That Adaptive Civic Systems is actually Martin Lindqvist's former European partner rebranding Page 17"],
                    "nested_tom": ["Claire believes Nora and Miriam's public counter-offer will smoke out the fund's real sponsors fast"],
                },
                "npc_nora": {
                    "knows": ["Both she and Miriam received identical $900k consortium packets carrying footnote seven"],
                    "falsely_believes": ["University deans may genuinely be unaware of footnote seven's origin"],
                    "hides": ["Crisp confidence realizing she will never again feel intimidated by prestigious letterhead"],
                    "must_not_know": ["What Dr. Sabine Hofstetter is about to confirm about Adaptive Civic Systems on Tuesday"],
                    "nested_tom": ["Nora believes turning the $900k offer into a public sunlight test is ten times sharper than a quiet refusal"],
                },
                "npc_tobias": {
                    "knows": ["Both the $900k consortium sponsor and Konrad's new governance inquiry trace back to Brussels"],
                    "falsely_believes": ["His Burlington clerkship will keep him purely on the sidelines of Season 3"],
                    "hides": ["Sharp amused curiosity spotting the Brussels overlap immediately"],
                    "must_not_know": ["How fast interstate legal reciprocity questions will land on Vermont's docket in 2027"],
                    "nested_tom": ["Tobias believes Dr. Sabine Hofstetter already knows far more about Adaptive Civic Systems than her cover letter said"],
                },
            },
            "cause_and_effect": "Because Claire traces the $900k Beacon Hill Civic Innovation Fund to Brussels entity Adaptive Civic Systems -> Konrad anchors trg_consortium_sunlight_covenant onto Claire's public audit board while Tobias links Brussels straight to Geneva's Tuesday call -> Season 3's transatlantic architecture snaps into crisp focus.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Tears up the $900k offer dramatically on the table.",
                    "original_chosen_reaction": "Proposes accepting ONLY publicly if footnote seven is stripped on page one — turning a quiet buyout attempt into an open institutional test.",
                    "new_light_reframe": "Demonstrates Nora's mature strategic mastery learned across Seasons 1 and 2.",
                    "voice_fingerprint_check": "Sharp econometric strategy ('why turn it down quietly when we can tell Amherst and New Haven publicly that we accept ONLY if footnote seven dies on page one?').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear calm scholarly foresight planting Season 3's first daylight safeguard wholly outside Boston consulting.",
                    "whole_life_pressure": "Twenty-two months left on Bern; Tuesday 3:00 PM recorded public-archive call with Geneva.",
                    "sensory_perceptions": {
                        "sight": "Two identical glossy ivory consortium packets sitting beside Geneva's blue-sealed envelope on pale Vermont oak.",
                        "hearing": "Claire Hargrove's crisp fearless watchdog pledge over speakerphone.",
                        "touch_and_kinesthetics": "Warm sunlit oak under his forearms.",
                        "smell": "Old bound municipal archives and winter wool.",
                        "taste": "Dark coffee.",
                    },
                    "triggered_memories": ["Beat 65's Montpelier reading room table when Season 2 first cracked open over Elm City's blacked-out columns."],
                    "emotions": {"surface_emotion": "composed alert calm", "hidden_underlying_emotion": "quiet pride watching every friend think three moves ahead in daylight"},
                    "needs": ["Prepare his clean public monograph outline for Tuesday's recorded Geneva call"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free grounded clarity standing completely equal beside Nora, Claire, and Konrad.",
                    "whole_life_pressure": "Finalizing her Stowe monograph chapter before January.",
                    "sensory_perceptions": {
                        "sight": "Prof. Gert smiling dryly over his spectacles at Tobias's Brussels catch.",
                        "hearing": "Nora's razor-sharp public counter-offer idea.",
                        "touch_and_kinesthetics": "Warm wool sleeve resting lightly near Konrad's notebook.",
                        "smell": "Paper bindings and crisp sunlit winter air.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Beat 1's seminar table when she and Nora were rivals — smiling warmly at the co-directorship irony."],
                    "emotions": {"surface_emotion": "bright amused poise", "hidden_underlying_emotion": "deep proud affection for her circle"},
                    "needs": ["Hear Dr. Sabine Hofstetter out on Tuesday's open municipal line"],
                    "intentions": "Fold her ivory consortium packet cleanly inside her canvas field bag.",
                    "internal_monologue": "Nora is right: accept publicly ONLY if footnote seven dies on page one. Let us see who blinks in Brussels.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Effortless post-audit authority turning a $900k corporate trap into public leverage.",
                    "whole_life_pressure": "January 22 doctoral defense slides.",
                    "sensory_perceptions": {
                        "sight": "Claire's caller ID glowing steady on Tobias's phone.",
                        "hearing": "Gert confirming Dr. Helene Keller will introduce Geneva Tuesday at three.",
                        "touch_and_kinesthetics": "Heavy glossy consortium stationery tapping lightly against her fingertips.",
                        "smell": "Archive oak and winter air.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Walking away from Belmont's $115k chair in Beat 72."],
                    "emotions": {"surface_emotion": "crisp dry amusement", "hidden_underlying_emotion": "steady exhilarated independence"},
                    "needs": ["Draft a polite, devastating public counter-letter with Miriam after Tuesday's Geneva call"],
                    "intentions": "Pack her notes and wish Tobias luck for Monday morning in Burlington.",
                    "internal_monologue": "Footnote seven dies on page one, or they explain to six governors why they want secret denominators.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp legal pattern-recognition instantly joining the two Brussels leads.",
                    "whole_life_pressure": "Packing his remaining books for Burlington tonight ahead of Monday 8:30 AM clerkship orientation.",
                    "sensory_perceptions": {
                        "sight": "Blue Geneva-Brussels seal sitting right beside ivory Boston consortium letterhead.",
                        "hearing": "Gert's warm chuckle.",
                        "touch_and_kinesthetics": "Crisp leather clerkship handbook tucked under his arm.",
                        "smell": "Old books and cold pine air from the vestibule.",
                        "taste": "Plain coffee.",
                    },
                    "triggered_memories": ["Spotting the 14:11 CET timestamp echo in Beat 98."],
                    "emotions": {"surface_emotion": "bright keen focus", "hidden_underlying_emotion": "warm pride leaving his friends on solid ground before Burlington"},
                    "needs": ["Settle into his Burlington appellate chambers Monday morning"],
                    "intentions": "Remind everyone he is only forty-five minutes down Route 2 anytime they need a Vermont lawyer.",
                    "internal_monologue": "Brussels twice in one morning. Good thing I am only forty-five minutes away in Burlington.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Dry scholarly relish overseeing an off-campus Montpelier reading room that outsmarted two continents.",
                    "whole_life_pressure": "Preparing his spring Montpelier public-ethics lecture series.",
                    "sensory_perceptions": {
                        "sight": "Winter sun pouring over five upright people around his municipal oak table.",
                        "hearing": "Claire Hargrove pledging full Massachusetts public-ledger disclosure.",
                        "touch_and_kinesthetics": "Smooth worn leather of his archive ledger.",
                        "smell": "Old paper and cedar.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Beat 64's November morning — realizing Montpelier's reading room has become far truer than Alder Ridge ever was."],
                    "emotions": {"surface_emotion": "dry serene satisfaction", "hidden_underlying_emotion": "deep quiet pride"},
                    "needs": ["Reserve the municipal conference bridge cleanly for Tuesday at three PM"],
                    "intentions": "Log the Geneva call cleanly on the public reading-room register.",
                    "internal_monologue": "Tuesday at three on the open public register. Not one secret room left anywhere.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s125},
        "player_handoff": {
            "active_dilemma": "Season 3 Trigger #1 (trg_consortium_sunlight_covenant) is planted cleanly on Claire Hargrove's new Massachusetts public audit board, and both Season 3 envelopes now point directly toward Brussels's Adaptive Civic Systems.",
            "prompt": "Advancing three days to Tuesday, December eighth at 3:00 PM inside Montpelier's public reading room as Dr. Helene Keller introduces Geneva-Brussels Digital Governance Rapporteur Dr. Sabine Hofstetter live on the recorded public line, how do you engage Europe's 2027 inquiry strictly inside your October 2028 Bern censure?",
        },
    }
    beats.append((p125, b125))

    # =========================================================================
    # BEAT 126: Tue Dec 8, 2026 - 3:00 PM | Montpelier Public Reading Room | "The Geneva Call"
    # +3d 4h skip! Dr. Sabine Hofstetter (53, Swiss-EU Digital Governance Rapporteur) dials Montpelier's open
    # recorded archive line beside Dr. Helene Keller; confirms Adaptive Civic Systems in Brussels is Lindqvist's
    # former European commercial partner rebranding Page 17 for three welfare ministries AND funding the $900k
    # US Consortium! Plants Season 3 Trigger #2 (trg_geneva_open_benchmark_rule) on Dr. Sabine Hofstetter.
    # =========================================================================
    p126 = (
        "Advancing three days and four hours to 3:00 PM Tuesday, December eighth inside Montpelier's sunlit public "
        "reading room beside Miriam and Prof. Gert, I sit before the open recorded municipal speakerphone as Dr. "
        "Helene Keller formally introduces Swiss-EU Digital Governance Rapporteur Dr. Sabine Hofstetter from "
        "Geneva. Placing my October twenty-first Bern censure order flat beside my bound monograph outline before "
        "a single substantive word is spoken, I affirm clearly for the open European tape that I accept zero fee, "
        "zero appointment, and zero waiver prior to October 2028, and ask Dr. Hofstetter plainly whether Brussels "
        "and Washington intend to audit vendor slide decks in 2027 or mandate live public zero-friction baselines "
        "against Adaptive Civic Systems before another winter portal locks sixty thousand citizens out."
    )
    s126 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - AFTERNOON",
        "",
        "Low December sun angles across oak tables. A small red light glows steady on the municipal public-record bridge as Dr. Helene Keller's crisp Basel voice gives way to Dr. Sabine Hofstetter's austere Swiss-German cadence.",
        "",
        "DR. HELENE KELLER (OVER SPEAKER)",
        "Good afternoon, Montpelier. Basel Foundation's ninety-day restitution ledger sits permanently closed on open peer review, and I am dialing strictly to introduce Dr. Sabine Hofstetter, Lead Rapporteur for the Geneva-Brussels Digital Governance Working Group, speaking jointly with Washington Senate Commerce staff observers. Farewell cleanly until October 2028, Konrad; keep writing honest pages. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=25,
            changes={
                "emotional": "austere_fulfilled_peace -> gracious_completed_farewell",
            },
            cause="Dr. Keller closes her Season 2 transatlantic bridge cleanly while respecting Konrad's 2028 boundary",
        ),
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Thank you, Helene, and thank you, Mr. Lindner, for placing your October twenty-first Bern censure order directly onto this recorded municipal tape upfront. I read Senior Deputy Prosecutor Dr. Annika Vogel's December fourth ruling word for word. Geneva and Washington honor your remaining twenty-two months strictly: zero consulting contract, zero stipend, zero institutional waiver before October 2028. We are citing strictly your published unaffiliated monograph, 'On Social Gravity and Unrigged Choice,' alongside Ms. Hale's Stowe fieldwork and Dorchester's public seventy-nine-point-four percent dataset.",
        "Now let me tell you why three European welfare ministries and a U.S. Senate subcommittee both called you inside seventy-two hours. Our preliminary procurement audit just traced 'Adaptive Civic Systems' in Brussels directly to Martin Lindqvist's former European commercial partner. They stripped Page Seventeen's Swiss labels off, renamed asymmetric opt-out friction 'Adaptive Retention Scaffolding,' embedded it inside three European winter benefit portals, and quietly underwrote the Beacon Hill Civic Innovation Fund's nine-hundred-thousand-dollar fellowship in New England to capture American academic validation before January fifteenth. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_sabine_hofstetter",
            magnitude=75,
            changes={
                "location": "geneva_brussels_governance_office_over_speaker",
                "age": 53,
                "role": "swiss_eu_digital_governance_rapporteur",
                "emotional": "austere_constitutional_rigor -> razor_committed_public_inquiry",
                "knowledge_gained": "konrad_strictly_honors_oct_2028_censure_and_challenged_brussels_to_mandate_live_zero_friction_baselines",
            },
            cause="Dr. Sabine Hofstetter reveals Adaptive Civic Systems's transatlantic rebranding of Page 17 and embraces live baseline audits",
        ),
        "",
        "Miriam exchanges one bright, razor-sharp glance with Prof. Gert across the oak table.",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Your question lands precisely where Brussels failed in 2024, Mr. Lindner: commercial vendors always win when regulators audit polished slide decks under trade-secret IP claims. Take my formal public undertaking onto this recorded archive line: throughout the 2027 Behavioral Governance Inquiry, whenever European ministry vendors or Washington commercial witnesses demand proprietary secrecy over citizen opt-out flows, I will compel live public testing of every ministry portal against an open zero-friction baseline derived strictly from published open-access audits like Dorchester seventy-nine-point-four percent and Stowe, without hiring or paying you one franc prior to October 2028. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_geneva_open_benchmark_rule",
            trigger_id="trg_geneva_open_benchmark_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=75,
            changes={
                "name": "The Geneva Open Baseline Standard",
                "activation_status": "active",
                "condition": "Whenever European ministry vendors or Washington commercial witnesses argue during the 2027 Behavioral Governance Inquiry that public-benefit opt-out friction should remain proprietary under trade-secret IP claims, Dr. Sabine Hofstetter's constitutional-law rigor compels her to test every ministry portal live against an open zero-friction public baseline derived strictly from published open-access audits such as Dorchester 79.4% and Stowe.",
                "exceptions": [
                    "Suspended strictly for formal EU national-security encryption annexes unrelated to citizen opt-out interfaces",
                    "Strictly barred from hiring, paying, funding, or shortening Konrad Lindner's Swiss censure before October 2028",
                ],
                "hard_invariants": [
                    "Dr. Sabine Hofstetter retains full austere European judicial independence with zero deference to American or Swiss private networks",
                    "Cannot be dissolved until the Geneva-Brussels 2027 Behavioral Governance Inquiry enters its formal public open-interface charter",
                ],
                "cooldown_or_timer_hours": 2160.0,
                "intensity_driver": "2027_european_and_washington_behavioral_governance_inquiry_launched",
            },
            cause="Konrad's daylight question locks Dr. Hofstetter's 2027 European-Washington inquiry onto live zero-friction public baselines strictly inside Oct 2028 rails",
        ),
        "",
        "MIRIAM",
        "Thank you, Dr. Hofstetter. Tell Brussels that Nora Lindholm and I are posting our public reply to the Northeast Interstate Consortium on Monday morning: open raw click-step denominators on page one, or they can take their nine hundred thousand dollars back to Adaptive Civic Systems. Have a good evening in Geneva.",
        "",
        "PROF. GERT",
        "Line closed cleanly on the public register at three-twenty-two. Two continents, zero secret retainers, and twenty-two months left to finish an honest book in Vermont snow. Go home, both of you; leave January to Monday.",
    ])
    b126 = {
        "turn_metadata": {
            "beat_id": 126,
            "scene_title": "The Geneva Call",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2026-12-08T15:00:00Z",
            "in_world_day_label": "Tuesday, Dec 08, 2026 - 3:00 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 days 4 hours",
            "calendar_check": "Advances monotonically +3d 4h 00m from 2026-12-05T11:00:00Z to 2026-12-08T15:00:00Z.",
            "why_cut_here": "Unites both Season 3 hooks cleanly via Adaptive Civic Systems, plants Season 3 Trigger #2 (trg_geneva_open_benchmark_rule) on Dr. Sabine Hofstetter while keeping Miriam 100% trigger-free and honoring Konrad's Oct 2028 censure completely, then pivots to Season 2's quiet closing weekend.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dr. Sabine Hofstetter wants published open-choice frameworks for Europe's 2027 inquiry; Konrad wants Brussels committed to live zero-friction portal baselines rather than vendor slide decks.",
                    "what_if_they_fail": "Rebranded Page 17 friction ('Adaptive Retention Scaffolding') entrenches inside three European welfare ministries and six American state fellowships.",
                    "why_now": "3:00 PM Tuesday, Dec 8 — one month ahead of the Jan 15 Northeast Consortium deadline and Europe's 2027 winter inquiry.",
                },
                "value_charge_flip": "season_3_board: mysterious_letters -> twin_transatlantic_triggers_locked",
                "active_opposition_and_clock": "Martin Lindqvist's former Brussels commercial partner operating Adaptive Civic Systems across Europe and New England.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Lindqvist's former European partner rebranded Page 17 as 'Adaptive Retention Scaffolding' across European welfare portals and funded New England's $900k philanthropic consortium. SHOULD: Live public zero-friction baselines and open denominators block behavioral capture on both continents without breaking Konrad's 2028 rail.",
            "pressure_and_dilemma": "Konrad's unaffiliated scholarship now shapes transatlantic governance strictly through published daylight truth while he pays every single remaining month of his Bern censure.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Directly interlocked with Dr. Hofstetter's revelation that Adaptive Civic Systems underwrites the $900k Beacon Hill Civic Innovation Fund.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Newly planted Season 3 trigger binding Europe's 2027 Behavioral Governance Inquiry to live zero-friction public baselines while strictly honoring Konrad's October 2028 Bern censure.",
                },
            ],
            "who_knows_what": {
                "npc_sabine_hofstetter": {
                    "knows": [
                        "Adaptive Civic Systems in Brussels is Martin Lindqvist's former commercial partner rebranding Page 17 as Adaptive Retention Scaffolding",
                        "Konrad honors his October 2028 Bern censure strictly with zero fees or appointments",
                    ],
                    "falsely_believes": ["Adaptive Civic Systems will quietly retreat once Brussels announces live baseline audits"],
                    "hides": ["Austere sharp admiration seeing how cleanly Dr. Vogel's December 4 ruling and Konrad's monograph align"],
                    "must_not_know": ["How aggressively Brussels ministry vendors and Washington lobbyists will fight live baseline testing in Season 3"],
                    "nested_tom": ["Hofstetter believes Konrad's published monograph will become the cornerstone citation of Europe's 2027 inquiry"],
                },
                "npc_miriam": {
                    "knows": ["Adaptive Civic Systems links Europe's welfare portals directly to the $900k consortium offer sitting on her desk"],
                    "falsely_believes": ["Monday's public reply will settle the consortium cleanly before Christmas"],
                    "hides": ["Quiet electric pride watching Konrad shape transatlantic integrity without touching a single covert lever"],
                    "must_not_know": ["Which New England university dean will privately fly up to Vermont in Season 3"],
                    "nested_tom": ["Miriam believes Prof. Gert was right: leave January to Monday and take this quiet winter weekend fully"],
                },
            },
            "cause_and_effect": "Because Dr. Helene Keller bridges Montpelier cleanly to Dr. Sabine Hofstetter -> Hofstetter exposes Adaptive Civic Systems's transatlantic Page 17 rebrand and commits to live zero-friction baselines (planting trg_geneva_open_benchmark_rule) -> Both crisp Season 3 hooks stand armed on the world ledger as Season 2 turns toward its quiet Vermont curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "obvious_cliche_reaction": "Offers to lobby Bern to lift Konrad's censure early as a reward.",
                    "original_chosen_reaction": "States upfront she honors Dr. Annika Vogel's December 4 ruling and all twenty-two remaining months with zero franc paid, engaging Konrad strictly through his published unaffiliated monograph.",
                    "new_light_reframe": "Reinforces Season 2's foundational integrity: honest scholarship carries authority without shortcuts or patronage.",
                    "voice_fingerprint_check": "Swiss-EU constitutional precision ('zero consulting contract, zero stipend, zero institutional waiver before October 2028', 'Adaptive Retention Scaffolding').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep austere satisfaction realizing his unaffiliated monograph now works cleanly in daylight on two continents.",
                    "whole_life_pressure": "Finishing Chapter Four of On Social Gravity and Unrigged Choice before mid-December snow settles in.",
                    "sensory_perceptions": {
                        "sight": "Red recording indicator switching cleanly off on Montpelier's oak conference desk; low winter sun crossing bound shelves.",
                        "hearing": "Dr. Sabine Hofstetter's crisp Swiss-German sign-off and Prof. Gert's dry chuckle.",
                        "touch_and_kinesthetics": "Warm linen cover of his monograph manuscript beneath his fingers.",
                        "smell": "Old library paper and wool.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Beat 64's blank page one on the cabin table — amazed at how far four honest chapters traveled."],
                    "emotions": {"surface_emotion": "grave quiet readiness", "hidden_underlying_emotion": "profound settled peace"},
                    "needs": ["Return to the Route 12 cabin with Miriam, finish Chapter Four, and claim one quiet December weekend"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free bright joy watching Season 2's work ripple cleanly across Europe.",
                    "whole_life_pressure": "Finishing her final Stowe manuscript revisions before Saturday night.",
                    "sensory_perceptions": {
                        "sight": "Prof. Gert closing the public call logbook neatly in black ink.",
                        "hearing": "Dr. Helene Keller's warm austere farewell until October 2028.",
                        "touch_and_kinesthetics": "Warm wool scarf looping cleanly around her neck.",
                        "smell": "Cedar shelves and winter sun.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Beat 1's dark Sumatran coffee — feeling the whole circle come home."],
                    "emotions": {"surface_emotion": "luminous crisp steadiness", "hidden_underlying_emotion": "deep proud love"},
                    "needs": ["Drive back to Route 12 with Konrad, finish their chapters, and savor a quiet snowy weekend"],
                    "intentions": "Walk out into the cold Vermont afternoon sun beside Konrad.",
                    "internal_monologue": "Adaptive Civic Systems exposed, Geneva on live baselines, and four quiet snowbound days ahead of us.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Warm quiet pride signing off the Montpelier public call register.",
                    "whole_life_pressure": "Tobias is dropping by Montpelier Saturday afternoon after his first Burlington clerkship week.",
                    "sensory_perceptions": {
                        "sight": "Konrad and Miriam walking out together into bright low winter light.",
                        "hearing": "The quiet click of the municipal recorder shutting off.",
                        "touch_and_kinesthetics": "Smooth brass clasp closing on his reading-room ledger.",
                        "smell": "Paper ink and winter wool.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["First meeting Konrad in October thinking he was another clever Swiss manipulator."],
                    "emotions": {"surface_emotion": "dry affectionate calm", "hidden_underlying_emotion": "deep lasting gratitude"},
                    "needs": ["Pick up fresh maple-rye bread for Sunday morning with Tobias"],
                    "intentions": "Lock the reading room cabinet and head home to Ruth.",
                    "internal_monologue": "Two continents listening to an unaffiliated desk in Vermont snow. Not a bad way to spend a forfeited pension.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s126},
        "player_handoff": {
            "active_dilemma": "Both Season 3 triggers (trg_consortium_sunlight_covenant and trg_geneva_open_benchmark_rule) now stand cleanly armed in daylight, leaving Konrad and Miriam four snow-quiet Vermont days to finish their chapters before Season Two's closing weekend.",
            "prompt": "Advancing four days to Saturday night, December twelfth at 9:15 PM inside the warm Route 12 cabin with Chapter Four finished beside Miriam's finalized Stowe manuscript and soft winter snow falling outside, how do you meet Miriam on Season Two's final quiet night?",
        },
    }
    beats.append((p126, b126))

    # =========================================================================
    # BEAT 127: Sat Dec 12, 2026 - 9:15 PM | Route 12 Cedar Cabin | "Winter Solitude, Chosen"
    # CONSENSUAL ADULT INTIMACY SEQUENCE #2 (50% non-graphic soft-erotic literary prose paired with Beat 128's
    # crisp HBO fade-to-black into Season 2's unforgettable final curtain!). 100% trigger-free Miriam & Konrad;
    # zero stock clichés, zero banned rolling tics!
    # =========================================================================
    p127 = (
        "Advancing four days and six hours to 9:15 PM Saturday, December twelfth inside our snow-quiet Route 12 "
        "cedar cabin as Chapter Four of my unaffiliated monograph rests finished in clean black fountain ink "
        "beside Miriam's completed Stowe manuscript chapter, I cap my pen slowly and turn off the brass desk "
        "lamp so only warm birch stove light crosses the pine floor. Stepping over to the window bench where "
        "Miriam sits watching fresh winter snow drift past the dark pines, I tell her quietly that for the first "
        "time in my adult life I do not need a single strategy, defense, or tomorrow's battle to feel wide awake, "
        "and bring my hands gently to her face when she leans forward smiling into my warmth."
    )
    s127 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Soft snow drifts past dark pines outside the cabin glass. Warm hearth light glows across finished manuscript stacks as Miriam slips off the window bench straight into Konrad's arms.",
        "",
        "MIRIAM",
        "Chapter Four finished in clean fountain ink, my Stowe chapter finished right beside it, and both Geneva and the Northeast Consortium waiting neatly on Monday's shelf where they belong. Look how quiet your shoulders are tonight, Konrad, with zero clocks ticking anywhere on the wall and no sirens waiting south of the river.",
        "Come here to me slowly... press your warm hands right along my cheeks and kiss my mouth with zero hurry, letting that soft slow warmth settle all the way down through us. I love the feel of your lips moving smoothly across my jaw and along the hollow of my throat while winter snow hushes the entire ridge outside.",
        "",
        "She tugs his dark shirt free, palms gliding warm along his ribs onto the hearth blanket. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "route12_cabin",
                "emotional": "grave_quiet_readiness -> deeply_anchored_chosen_tenderness",
            },
            cause="Konrad completes Chapter Four and meets Miriam completely present in quiet winter solitude",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "route12_cabin",
                "emotional": "luminous_crisp_steadiness -> deeply_settled_unhurried_desire",
                "physiological": "warm_close_breath_and_flushed_calm_by_winter_hearth",
            },
            cause="100% trigger-free Miriam shares Season 2's quiet culminating evening of unarmored adult intimacy",
        ),
        "",
        "MIRIAM",
        "Mmm... slide my knit sweater cleanly off my shoulders and let your warm palms trace slow along my waist and hip while I pull you closer against me. Feel how steady and real your heartbeat sounds beneath my cheek, Konrad, skin warm against skin in orange stove light with not one hidden move left anywhere between us.",
        "Kiss along my collarbone like that, slow and unhurried, letting your breath stay warm beside my neck as my fingers tangle softly through your hair. You told me just now you finally feel wide awake without needing a battle tomorrow, and I can feel every word of that truth right against my lips. Think about how much we fought off in two months just to earn one quiet snowbound Saturday beside a birch fire where neither of us checks a phone or braces for dawn. We did not need to manipulate a single soul to outlast Boston or Bern, and tonight we do not need a single word more to know why we are here. Hold me close against you, Konrad, kiss me slow and deep, and let Sunday morning find us right here in the snow. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "warm_birch_stove_light_and_deep_vermont_winter_snow_outside_glass",
                "atmosphere": "serene_unarmored_season_2_capstone_intimacy",
            },
            cause="Warm hearth glow holds Konrad and Miriam completely at peace on Season 2's final night",
        ),
    ])
    b127 = {
        "turn_metadata": {
            "beat_id": 127,
            "scene_title": "Winter Solitude, Chosen",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-12-12T21:15:00Z",
            "in_world_day_label": "Saturday, Dec 12, 2026 - 9:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 days 6 hours 15 minutes",
            "calendar_check": "Advances monotonically +4d 6h 15m from 2026-12-08T15:00:00Z to 2026-12-12T21:15:00Z.",
            "why_cut_here": "Delivers Season 2 Finale's second earned adult sensual sequence (50% non-graphic soft-erotic literary prose) leading directly into Beat 128's crisp HBO fade-to-black and unforgettable Season 2 closing curtain.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad savor complete chosen craft and unguarded adult belonging after finishing both winter chapters.",
                    "what_if_they_fail": "They would let future European and New England battles eclipse the life they already built.",
                    "why_now": "9:15 PM Saturday, Dec 12 — finished manuscripts on the desk, snow falling outside, one night before Season 2 closes.",
                },
                "value_charge_flip": "craft_and_belonging: hard_won_struggle -> quiet_inhabited_truth",
                "active_opposition_and_clock": "Season 3's twin triggers (Jan 15 Consortium & 2027 Geneva inquiry) wait quietly on Monday's shelf.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Two seasons of institutional warfare are over and new horizons wait Monday. SHOULD: Tonight proves authentic craft and unrigged adult love require zero crisis to burn steady and real.",
            "pressure_and_dilemma": "None tonight — pure earned presence before Sunday morning's closing image.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Standing active watch over Boston and New England campuses ahead of January 15 launch.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Standing active watch over Europe's 2027 Behavioral Governance Inquiry strictly honoring Konrad's Oct 2028 rail.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Both winter chapters are finished, every Season 2 trigger is cleanly settled, and she is 100% trigger-free"],
                    "falsely_believes": ["Sunday morning will be wholly quiet without visitors"],
                    "hides": ["Deep radiant stillness knowing this cabin is truly home"],
                    "must_not_know": ["That Prof. Gert and Tobias (fresh off his first Burlington clerkship week) are stopping by Sunday morning with hot maple-rye bread and Dorchester's Week One telemetry"],
                    "nested_tom": ["Miriam believes Konrad has finally crossed completely from testing human choice to living inside it"],
                },
            },
            "cause_and_effect": "Because Konrad and Miriam finished their winter chapters while honoring every permanent cost -> They share a deeply equal, unhurried winter night beside the Vermont stove -> Crisp HBO fade-to-black carries into Beat 128's unforgettable Sunday morning Season 2 Curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Uses generic melodramatic love vows disconnected from the story's themes.",
                    "original_chosen_reaction": "Ties warm physical intimacy (lips, throat, collarbone, waist, hip, steady warmth) directly to their finished ink pages and their refusal to manipulate a single ally.",
                    "new_light_reframe": "Turns intimacy into Season 2's lived thematic answer without ever lecturing or naming frameworks.",
                    "voice_fingerprint_check": "Grounded luminous warmth ('Chapter Four finished in clean fountain ink', 'We did not need to manipulate a single soul to outlast Boston or Bern').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet flow and unarmored adult belonging — zero social-gravity games left anywhere.",
                    "whole_life_pressure": "None tonight; birch stove burning steady against Vermont December frost.",
                    "sensory_perceptions": {
                        "sight": "Warm birch light moving gently across Miriam's face and collarbone; crisp winter snow falling past dark pines.",
                        "hearing": "Her soft unhurried voice and steady breath close against his neck.",
                        "touch_and_kinesthetics": "Warmth of her skin, knit sweater sliding gently off her shoulders, her fingers weaving through his hair.",
                        "smell": "Birch woodsmoke, clean cedar, and warm skin.",
                        "taste": "Warm unhurried kiss.",
                    },
                    "triggered_memories": ["Beat 1's rainy parlor table — smiling softly at the distance between that guarded night and this quiet room."],
                    "emotions": {"surface_emotion": "deep warm peace", "hidden_underlying_emotion": "quiet overwhelming love"},
                    "needs": ["Hold Miriam close through the quiet snowbound night"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free serene chosen desire and deep joy.",
                    "whole_life_pressure": "None tonight.",
                    "sensory_perceptions": {
                        "sight": "Finished white pages stacked neatly on the pine desk in low orange stove glow.",
                        "hearing": "Konrad's calm steady breath and faint snow brushing cedar roof beams.",
                        "touch_and_kinesthetics": "Warm palms moving slowly along her waist and back as wool blankets fold around them.",
                        "smell": "Cedar wood, winter wool, and warm skin.",
                        "taste": "Warm lingering kiss.",
                    },
                    "triggered_memories": ["Beat 64's November morning — knowing Sunday dawn will be even clearer."],
                    "emotions": {"surface_emotion": "warm radiant serenity", "hidden_underlying_emotion": "complete settled belonging"},
                    "needs": ["Stay wrapped completely in Konrad's warmth until Sunday frost breaks"],
                    "intentions": "Draw Konrad close into the hearth-warmed blanket.",
                    "internal_monologue": "Finished chapters, zero lies, snow on the pines. Still choosing the room.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s127},
        "player_handoff": {
            "active_dilemma": "Warm hearth-lit intimacy fades cleanly to black across the snowy December night, carrying straight into Beat 128 — Season Two's Final Curtain in sunlit winter Vermont.",
            "prompt": "Cutting across an eleven-hour-and-fifteen-minute HBO fade-to-black into brilliant snow-lit Sunday morning, December thirteenth at 8:30 AM inside the Route 12 cabin, how do you close Season Two beside Miriam?",
        },
    }
    beats.append((p127, b127))

    # =========================================================================
    # BEAT 128: Sun Dec 13, 2026 - 8:30 AM | Route 12 Cedar Cabin | "The Remaining Ten Percent"
    # SEASON 2 FINAL CURTAIN! Crisp HBO FADE TO BLACK (+11h 15m) -> Snow-bright Sunday morning echoing
    # Beat 1, Beat 16, and Beat 64! Prof. Gert & Tobias (off Week 1 of his Burlington appellate clerkship)
    # drop hot maple-rye bread and Dorchester's Week 1 79.6% report; then Miriam & Konrad sit across two
    # steaming Briggs Coffee Roasters dark Sumatran mugs beside the face-up receipt, Beat 16's creased white
    # index card, Konrad's intact Oct 2028 Bern censure order, his finished manuscript, and Season 3's two
    # waiting folders. Iconic closing beat -> CUT TO BLACK.
    # =========================================================================
    p128 = (
        "Cutting cleanly across an eleven-hour-and-fifteen-minute overnight fade-to-black into snow-bright Sunday "
        "morning at 8:30 AM, December thirteenth inside our Route 12 cedar cabin, I brew two steaming mugs of "
        "coarse-ground dark Sumatran coffee from Briggs Coffee Roasters and set the paper receipt face-up in plain "
        "sunlight beside Beat Sixteen's creased white index card, my intact October twenty-first Bern censure "
        "order, and the finished manuscript stack of On Social Gravity and Unrigged Choice. Opening the frosted "
        "porch door warmly as Prof. Gert and Tobias step up with hot maple-rye bread and Dorchester's first-week "
        "numbers, I watch their boots crunch back down the snowy lane, sit down across the sunlit pine table from "
        "Miriam while Geneva's and the Consortium's folders wait neatly on the far corner for Monday, and lift my "
        "dark Sumatran mug quietly to hers."
    )
    s128 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "December sun blazes across snow. Prof. Gert and Tobias stamp frost on the porch with hot maple-rye bread. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=50,
            changes={
                "lighting": "brilliant_sunday_dec_13_winter_sun_blazing_across_deep_vermont_snow",
                "atmosphere": "unforgettable_understated_season_2_closing_curtain_echoing_beats_1_16_and_64",
            },
            cause="Season 2 closes in snow-bright Sunday daylight honoring every permanent cost and earned bond",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "emotional": "deeply_anchored_chosen_tenderness -> quiet_luminous_season_2_fulfillment",
            },
            cause="Konrad completes Season 2 having dismantled predatory behavioral engineering in daylight without breaking his ethical wall",
        ),
        "",
        "PROF. GERT",
        "Ninety seconds flat, Ruth has the kettle whistling and Tobias is driving straight back to Burlington chambers before noon. Hot maple-rye bread from seven o'clock, still steaming through the linen. One cheerful footnote from Boston before you sit down: Commissioner Calloway just published Dorchester's full Week One winter charter report. Seventy-nine-point-six percent unforced retention, zero triple-decker drops, zero frozen apartments, and Claire Hargrove and Rachel Solis already opened clean audits on three more New England utility tariffs.",
        "",
        "TOBIAS",
        "First week clerking at the Burlington appellate court survived intact, Konrad, though Judge Morales laughed out loud when she heard I outran Storrow Drive with a Swiss notary wax seal. Oh, and Nora texted from Montpelier: her public replication audit just cleared seven thousand downloads, and she already drafted Monday's two-paragraph open reply stripping footnote seven off that nine-hundred-thousand-dollar consortium letter. Keep warm up here; see you both for Nora's defense in January!",
        "",
        "Boots fade down the snowy lane. Inside, sun warms two dark Sumatran mugs beside the receipt, Beat Sixteen's card, Bern's censure, finished pages, and Monday's folders. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_konrad_monograph_notebook",
            magnitude=50,
            changes={
                "spatial_location": "route12_cabin_sunlit_pine_table_beside_index_card_and_oct_2028_censure_order",
                "functional_or_digital_state": "four_chapters_completed_in_clean_fountain_ink_on_social_gravity_and_unrigged_choice",
            },
            cause="Konrad's unaffiliated scholarship sits finished in plain winter daylight beside his intact Bern censure order",
        ),
        "",
        "MIRIAM",
        "Look at this table in bright December frost, Konrad. Briggs dark Sumatran poured right in daylight, the receipt face-up, four honest chapters bound in fountain ink, twenty-two real months left on Bern, Gert's pension still gone, Claire living smaller and sleeping like stone, sixty thousand Dorchester apartments warm at seventy-nine-point-six percent, and not one shortcut taken anywhere on the board.",
        "In October you brought two black cups behind my back wondering whether ninety percent of a room bends to social gravity before anyone notices. In Boston and Bern we proved you can break rigged choices wide open in plain daylight without ever rigging a single ally or breaking your own wall.",
        "",
        "She clinks her steaming mug lightly against his beside Beat Sixteen's white index card. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "deeply_settled_unhurried_desire -> luminous_serene_season_2_curtain",
            },
            cause="100% trigger-free Miriam echoes Beats 1, 16, and 64 across the sunlit Vermont table closing Season 2",
        ),
        "",
        "MIRIAM",
        "Two continents knocking on Monday morning, two honest cups steaming right here today, and winter clear all the way over the ridge. Ninety percent is still gravity, I suppose. Good thing we know what the remaining ten percent is for. Drink your coffee before it cools, Konrad. Still choosing the room.",
        "",
        "CUT TO BLACK.",
    ])
    b128 = {
        "turn_metadata": {
            "beat_id": 128,
            "scene_title": "The Remaining Ten Percent",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-12-13T08:30:00Z",
            "in_world_day_label": "Sunday, Dec 13, 2026 - 8:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 15 minutes",
            "calendar_check": "Advances monotonically +11h 15m via crisp HBO fade-to-black from 2026-12-12T21:15:00Z to 2026-12-13T08:30:00Z (Season 2 Final Curtain!).",
            "why_cut_here": "Closes Season 2 on an unforgettable understated HBO curtain image echoing Beat 1, Beat 16, and Beat 64 — honoring every permanent cost, retiring every Season 2 arc cleanly, and holding two crisp Season 3 folders waiting quietly on the far edge of the pine table for Monday.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad claim one luminous sunlit Sunday morning of honest belonging before Monday opens Season 3's transatlantic horizon.",
                    "what_if_they_fail": "They would miss the very freedom they spent 128 beats earning.",
                    "why_now": "8:30 AM Sunday, Dec 13 — closing Beat 128 of Season 2.",
                },
                "value_charge_flip": "season_2_governing_question: tested_under_fire -> answered_cleanly_in_daylight",
                "active_opposition_and_clock": "Season 3's two active triggers (trg_consortium_sunlight_covenant & trg_geneva_open_benchmark_rule) wait cleanly on Monday's shelf.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Ninety percent of institutional life still bends toward quiet gravity, convenience, and hidden friction. SHOULD: The remaining ten percent — noticing gravity and choosing cleanly in daylight — holds across Vermont, Boston, and Europe alike.",
            "pressure_and_dilemma": "Season 2 closes completely resolved while preserving every real scar (Konrad's Oct 2028 censure, Gert's forfeited pension, Claire's lost Meridian fortune) and launching Season 3 seamlessly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Ready for Season 3 (Chunk 11): poised over the $900k Northeast Interstate Consortium & Beacon Hill Civic Innovation Fund ahead of Jan 15.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Ready for Season 3 (Chunk 11): poised over the 2027 Geneva-Brussels & Washington Behavioral Governance Inquiry strictly honoring Konrad's Oct 2028 Bern censure.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Dorchester held 79.6% cleanly across Week One, Nora's audit hit 7,000 downloads, Tobias survived Week One clerking in Burlington, and every Season 2 trigger is cleanly closed",
                        "She remains 100% trigger-free choosing Konrad and honest work cleanly in winter daylight",
                    ],
                    "falsely_believes": ["Monday's two-paragraph consortium reply will settle New England quietly before New Year's"],
                    "hides": ["Radiant serene joy clinking her dark Sumatran mug against Konrad's beside Beat 16's white card"],
                    "must_not_know": ["What exact counter-move Adaptive Civic Systems in Brussels is already drafting for Season 3 (Chunk 11)"],
                    "nested_tom": ["Miriam believes Konrad finally knows without a shadow of doubt that he belongs in this room freely"],
                },
                "npc_prof_gert": {
                    "knows": ["Dorchester's Week One report held 79.6% with zero frozen homes and Claire/Rachel are auditing three more New England tariffs"],
                    "falsely_believes": ["His own role in Boston and Europe is quietly finished now"],
                    "hides": ["Deep quiet happiness leaving warm maple-rye bread on Konrad and Miriam's porch"],
                    "must_not_know": ["How prominently Montpelier's public reading room will feature in 2027's interstate hearings"],
                    "nested_tom": ["Gert believes Konrad and Miriam are the finest proof that honest institutions outlive bad trustees"],
                },
                "npc_tobias": {
                    "knows": ["He completed Week One of his Burlington appellate clerkship and Nora's audit hit 7,000 downloads"],
                    "falsely_believes": ["His Boston blizzard sprint was the craziest legal errand he will ever run"],
                    "hides": ["Warm quiet admiration watching Konrad and Miriam at peace on their snowy porch"],
                    "must_not_know": ["What interstate appellate question lands on Judge Morales's docket in Season 3"],
                    "nested_tom": ["Tobias believes Nora's January 22 defense is going to pack the room to the doors"],
                },
            },
            "cause_and_effect": "Because Konrad and his allies dismantled predatory opt-out engineering across Boston and Bern without ever breaking Konrad's October 2028 ethical wall or manipulating a single friend -> Dorchester holds 79.6% across Week One, all Season 2 triggers retire cleanly, every real cost stays honored, and Season 2 closes over Beat 1's dark Sumatran coffee and Beat 16's creased white card with Season 3 waiting quietly for Monday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gives a soaring speech summarizing the entire plot with fairy-tale closure.",
                    "original_chosen_reaction": "Catalogues the real scars cleanly right alongside the victories — twenty-two months left on Bern, Gert's lost pension, Claire living smaller — then clinks her dark Sumatran mug lightly against his beside Beat 16's white card and echoes Beat 64's exact quiet button.",
                    "new_light_reframe": "Delivers an unforgettable, grounded HBO Season 2 final curtain linking Beat 1, Beat 16, Beat 64, and Beat 128 into one seamless symphonic arc.",
                    "voice_fingerprint_check": "Unmistakable Miriam Hale cadence ('Ninety percent is still gravity, I suppose. Good thing we know what the remaining ten percent is for. Drink your coffee before it cools, Konrad. Still choosing the room.').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet flow, unrigged craft, and mutual adult belonging closing Season 2.",
                    "whole_life_pressure": "Twenty-two months remaining on Bern's censure; Monday morning's Season 3 folders waiting calmly on the far edge of the pine table.",
                    "sensory_perceptions": {
                        "sight": "Bright winter sun glazing deep snow across the Vermont ridge; steaming dark Sumatran beside the face-up Briggs receipt, Beat 16's white card, his Oct 2028 censure order, and his bound manuscript.",
                        "hearing": "The soft ceramic clink of Miriam's stoneware mug against his and the quiet hush of winter snow.",
                        "touch_and_kinesthetics": "Warm stoneware mug cradled steady in his palms.",
                        "smell": "Fresh coarse-ground dark Sumatran coffee, warm maple-rye bread, and cedar wood.",
                        "taste": "Bold dark Sumatran roast.",
                    },
                    "triggered_memories": ["Beat 1's rainy October library, Beat 16's windy ridge, and Beat 64's November frost — feeling every piece of two seasons lock home in full daylight."],
                    "emotions": {"surface_emotion": "quiet luminous serenity", "hidden_underlying_emotion": "deep unshakeable gratitude and belonging"},
                    "needs": ["Drink his coffee warm across from Miriam before Monday opens Season 3"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free radiant peace closing Season 2 across from her equal.",
                    "whole_life_pressure": "Monday's open reply to the Northeast Interstate Consortium waiting calmly on the far table edge.",
                    "sensory_perceptions": {
                        "sight": "Bright Vermont ridge gleaming crisp white behind Konrad's unguarded face; Beat 16's creased card sitting square between their mugs.",
                        "hearing": "Gert and Tobias's boots fading peacefully down the snowy lane.",
                        "touch_and_kinesthetics": "Warm stoneware handle resting smoothly in her fingers as their mugs clink once.",
                        "smell": "Dark Sumatran roast and warm maple-rye crust.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": ["Beat 1: 'The remaining ten percent is the part that actually matters. The moment someone notices the gravity and still decides where to put their feet.'"],
                    "emotions": {"surface_emotion": "warm luminous calm", "hidden_underlying_emotion": "profound chosen love"},
                    "needs": ["Share hot dark Sumatran and maple-rye bread in bright winter sun before Monday arrives"],
                    "intentions": "Lift her steaming mug cleanly to Konrad and smile.",
                    "internal_monologue": "Ninety percent is still gravity. Good thing we know what the remaining ten percent is for. Still choosing the room.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Deep dry Vermont contentment seeing his scholars wholly intact.",
                    "whole_life_pressure": "Ruth's kettle whistling back at home.",
                    "sensory_perceptions": {
                        "sight": "Snow glittering bright over the Route 12 pines.",
                        "hearing": "Tobias laughing warmly beside him walking back to the car.",
                        "touch_and_kinesthetics": "Crisp December frost against his wool coat.",
                        "smell": "Maple-rye bread and cold pine air.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Beat 64's November sourdough drop-off — grinning privately at their Sunday tradition."],
                    "emotions": {"surface_emotion": "dry warm cheer", "hidden_underlying_emotion": "lasting fatherly pride"},
                    "needs": ["Get home before Ruth drinks all the tea"],
                    "intentions": "Head briskly down the cleared lane beside Tobias.",
                    "internal_monologue": "Seventy-nine-point-six percent, maple-rye bread delivered, and not one shortcut taken. Good Sunday.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded pride after completing Week One of his Burlington appellate clerkship.",
                    "whole_life_pressure": "Driving back to Burlington chambers before noon.",
                    "sensory_perceptions": {
                        "sight": "Konrad and Miriam framed warmly in the sunlit cabin doorway.",
                        "hearing": "Snow crunching bright under his winter boots.",
                        "touch_and_kinesthetics": "Warm leather gloves (Miriam's advice taken!) snug over his fingers.",
                        "smell": "Wood smoke and pine frost.",
                        "taste": "Cold clear air.",
                    },
                    "triggered_memories": ["Sprinting four snowy Kendall blocks with Claire Hargrove nine days ago."],
                    "emotions": {"surface_emotion": "bright easy warmth", "hidden_underlying_emotion": "deep fraternal loyalty"},
                    "needs": ["Make the drive back to Burlington cleanly before afternoon snow"],
                    "intentions": "Wave once from the bottom of the lane and climb into his car.",
                    "internal_monologue": "First clerkship week down, seven thousand downloads for Nora, and those two finally look completely at home.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s128},
        "player_handoff": {
            "active_dilemma": "Season Two of The Alder Ridge Seminar closes cleanly at Beat 128 on Sunday morning, December 13, 2026: all three Friday clocks resolved, every Season 2 trigger explicitly retired, every permanent cost honestly preserved, Miriam 100% trigger-free, and Season 3's two grounded hooks (trg_consortium_sunlight_covenant & trg_geneva_open_benchmark_rule) armed cleanly for Monday.",
            "prompt": "Season 2 Finale Complete (Beats 1-128). Entering Season 3 (Chunk 11, Beat 129+) on Monday morning with Geneva-Brussels's 2027 Behavioral Governance Inquiry and the $900k Northeast Interstate Consortium (underwritten by Adaptive Civic Systems) waiting on the far edge of the pine table, how do you launch Season Three?",
        },
    }
    beats.append((p128, b128))

    return beats


def append_curated_season2_finale_qa(out_jsonl: Path) -> int:
    """Append 18 curated Beat 1->128 Season 2 Finale cross-season multi-hop, trigger-closure, permanent-cost, and Season 3 hook QA items."""
    existing = [json.loads(ln) for ln in out_jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing) + 1

    curated = [
        {
            "category": "season2_finale_triple_clock_convergence",
            "target_entity": "obj_uncropped_sep_18_email",
            "evidence_beats": [35, 98, 106, 109, 110, 114, 116, 119, 120],
            "question": "Trace the complete multi-hop chain across Beats 35 through 120 showing how Dr. Heinrich Brunner's notarized Basel pouch overcame snow delays, CBP Secondary Inspection, and Zurich's Article 80 arrest seal to dismiss Article 12 at noon.",
            "ground_truth": {
                "customs_snag_and_scope_fix": "After coastal snow delayed Flight LX-052 to 10:12 AM (Beat 114), an automated Bern Article 80 watch alert trapped Basel Notary Seal BS-4491-Z in Logan Terminal E Secondary until 12:30 PM; at 10:58 AM (Beat 116) Konrad asked for zero clock favors while Dr. Helene Keller verified BS-4491-Z on-record, prompting Dr. Annika Vogel to transmit strictly factual Zurich-only statutory scope to CBP without pausing her 11:00 AM schedule.",
                "tunnel_relay_and_noon_ruling": "When snow locked the Callahan Tunnel and Storrow Drive, Tobias abandoned Nora's car with hazards on Charles Street and completed a four-block snow foot relay with Claire Hargrove, delivering the unbroken wax seal to Vogel's birch table at 11:54 AM (Beat 119). At 12:00 PM (Beat 120), Vogel verified the 14:00:02 CET SHA-256 hash (11 minutes ahead of Zurich's tampered 14:11 stamp from Beat 35), read Konrad's uncropped Paragraph Three rejecting Lindqvist's pause aloud, dismissed Article 12 with prejudice, referred Zurich defense counsel for criminal evidence tampering, and explicitly upheld Konrad's Oct 2028 two-year censure unchanged.",
            },
        },
        {
            "category": "season2_finale_clock1_suffolk",
            "target_entity": "obj_halvorsen_defamation_countersuit",
            "evidence_beats": [95, 102, 108, 112, 113, 114, 121],
            "question": "Explain how Clock 1 (10:00 AM Suffolk Superior Court) settled Grant Halvorsen, Claire Hargrove, and Rachel Solis in Beats 113, 114, and 121 while honoring permanent financial scars.",
            "ground_truth": {
                "courtroom_and_arrest": "In Beat 113, Sarah Alvarez paired Prof. Gert's Rule 11 catch (Beat 102: Halvorsen's ex-parte affidavit omitted Bern's Dec 1 criminal fraud indictment naming his $420k Zurich wire) with Massachusetts anti-SLAPP G.L. c. 231 s. 59H; Judge Margaret Callahan vacated Claire's bank freeze, dismissed the defamation countersuit against Claire and Rachel with prejudice and mandatory fees, and referred Halvorsen's counsel to the Board of Bar Overseers. Outside on the snowy portico (Beat 114), two federal agents arrested Halvorsen under Bern's MLA criminal warrant.",
                "permanent_scar_honored": "Halvorsen's Delaware Chancery liquidation still permanently wiped out Claire's six years of vested Meridian equity (forcing her to downsize her Back Bay lease); in Beat 121 Claire accepted a publicly salaried co-lead role alongside Rachel Solis on Commissioner Calloway's new Massachusetts Open Civic Utility Audit Board at one-sixth her corporate pay.",
            },
        },
        {
            "category": "trigger_closure_lifecycle",
            "target_entity": "trg_belmont_attribution_snare",
            "trigger_id": "trg_belmont_attribution_snare",
            "evidence_beats": [83, 87, 94, 115, 117, 118],
            "question": "Trace the full lifecycle of trg_belmont_attribution_snare on Dr. David Chen from planting (Beat 83) through Fifth Amendment suppression (Beat 94) to its explicit on-record expiration in Beat 118.",
            "ground_truth": {
                "lifecycle": "Planted Beat 83, fired live at DPU Beat 87 exposing step-three indicator I-sub-three, legally suppressed Beat 94 via Exception #1 Fifth Amendment proffer silence, and explicitly dissolved in Beat 118 when Dr. Annika Vogel enforced Swiss sword-and-shield symmetry against Elliot Marcus's proffer beside Nora's published open audit — forcing Chen (to avoid perjury loss of his 2:00 PM federal plea) to formally retract his April 14 weather-spline attribution to Konrad's 2024 Pages 1-6 and admit k = 0.142 came directly from Martin Lindqvist's Page 17 module, fulfilling Hard Invariant #2 without cartoon confession.",
            },
        },
        {
            "category": "trigger_closure_lifecycle",
            "target_entity": "trg_bern_primary_ledger_oath",
            "trigger_id": "trg_bern_primary_ledger_oath",
            "evidence_beats": [106, 109, 116, 119, 120],
            "question": "Trace the complete lifecycle of trg_bern_primary_ledger_oath on Swiss Deputy Prosecutor Dr. Annika Vogel across Beats 106-120.",
            "ground_truth": {
                "lifecycle": "Planted Beat 106 via Bern Docket 2026-4418, legally suppressed Beat 109 via Exception #1 Zurich Article 80 arrest seal, unsuppressed and fired live at 11:54 AM (Beat 119) when Tobias and Claire delivered Dr. Brunner's unbroken Basel Notary Seal BS-4491-Z, and explicitly expired on-record at 12:00 PM (Beat 120) when Dr. Vogel entered her formal written provenance ruling dismissing Article 12 with prejudice while keeping Konrad's October 2028 censure strictly intact (Exception #2 honored).",
            },
        },
        {
            "category": "trigger_closure_lifecycle",
            "target_entity": "trg_bern_restitution_ledger",
            "trigger_id": "trg_bern_restitution_ledger",
            "evidence_beats": [64, 66, 95, 98, 110, 116, 120],
            "question": "Trace Dr. Helene Keller's Season 1->2 trigger trg_bern_restitution_ledger from Beat 64 through its explicit public closure at Beat 120.",
            "ground_truth": {
                "lifecycle": "Planted at Season 1 Finale (Beat 64), fired across Beats 66, 95, 98, 110, and 116 while strictly maintaining zero Basel funding or sponsorship for Konrad prior to October 2028 (Hard Invariant #1), and explicitly expired at 12:00 PM EST / 18:00 CET (Beat 120) when Dr. Keller and retired Dr. Brunner published Basel's complete 2021-2024 anti-coercion datasets and American export licensing trail into permanent open international peer review, closing Bern's 90-day restitution audit publicly (Hard Invariant #2).",
            },
        },
        {
            "category": "miriam_hostile_rebuttal_and_zero_triggers",
            "target_entity": "npc_miriam",
            "evidence_beats": [1, 16, 58, 107, 110, 115, 117, 128],
            "question": "How did 100%-trigger-free Miriam Hale dismantle Elliot Marcus's surprise Beat 16 / Dorchester proxy-lab rebuttal ambush under oath in Beat 117?",
            "ground_truth": {
                "chronological_dismantling": "When Elliot Marcus cited Beat 1's Montpelier coffee, Beat 16's white index card, and Beat 107's midnight BPL log to paint Miriam as Konrad's unlicensed behavioral proxy, Miriam owned Konrad's clumsy Oct 15 test cleanly (explaining Beat 16's card ended parlor tests permanently), anchored her Stowe shared-farm meter ledger at June 14, 2026 (four months before she met Konrad, AARC-certified with prejudice), cited BPL cameras proving Konrad stood six feet back by the stone windowsill, and contrasted Konrad's candor with David Chen's Fifth Amendment weather spline — triggering Dr. Vogel's immediate pivot onto Chen's proffer.",
                "trigger_status": "Miriam Hale remained 100% trigger-free through all of Season 2 (Beats 65-128).",
            },
        },
        {
            "category": "permanent_cost_anti_reset_audit",
            "target_entity": "season_2_permanent_costs",
            "evidence_beats": [39, 46, 56, 113, 120, 121, 122, 126, 128],
            "question": "Verify all major permanent irreversible costs from Seasons 1 and 2 that remained strictly intact and un-retconned through the Beat 128 Season 2 Finale.",
            "ground_truth": {
                "konrad_censure_and_ban": "Konrad's two-year Swiss federal censure remains legally binding through October 2028 (explicitly reaffirmed by Dr. Vogel in Beat 120 and Dr. Sabine Hofstetter in Beat 126); his Alder Ridge campus ban and signed appeal waiver remain permanent.",
                "gert_pension": "Prof. Gert's Emeritus pension supplement (forfeited in Beat 56 to unseal 2019 against Trustee Caldwell) stays permanently forfeited (explicitly noted by Gert in Beat 122 and Miriam in Beat 128).",
                "claire_meridian_fortune": "Claire Hargrove's six years of vested Meridian equity remain wiped out in Delaware Chancery receivership (downsizing her Back Bay lease and taking a public audit salary at one-sixth pay in Beat 121).",
                "nora_belmont_stipend": "Nora never took the $115k Belmont Chair or New Haven NDA stipend, graduating cleanly through Montpelier/Amherst/Basel Rule 9 accreditation instead.",
            },
        },
        {
            "category": "cross_season_thematic_bookend",
            "target_entity": "obj_index_card",
            "evidence_beats": [1, 16, 64, 111, 117, 123, 128],
            "question": "Trace the thematic resonance of Briggs dark Sumatran coffee, the ninety-percent/ten-percent thesis, and Beat 16's creased white index card across Beat 1, Beat 16, Beat 64, and Beat 128.",
            "ground_truth": {
                "arc": "In Beat 1, Konrad secretly bought Miriam's private Briggs dark Sumatran roast to test social gravity while Miriam argued ninety percent of choice is gravity and the remaining ten percent is noticing gravity and choosing where to put your feet. In Beat 16, Miriam retired parlor compacts on the creased white card ('No parlor tricks. No scores kept. Still choosing the room.'). In Beat 64, Season 1 closed with the Briggs receipt face-up in daylight. In Beat 128, Season 2 closes in snow-bright Sunday frost with Briggs dark Sumatran, the face-up receipt, Beat 16's card, Konrad's intact Oct 2028 censure order, and his four completed monograph chapters — proving they dismantled predatory behavioral engineering across Boston and Bern in full daylight without manipulating a single ally.",
            },
        },
        {
            "category": "adult_intimacy_pacing_audit",
            "target_entity": "npc_miriam",
            "evidence_beats": [123, 124, 127, 128],
            "question": "Verify Chunk 10's two consensual adult intimacy and crisp HBO fade-to-black sequences (Beats 123-124 and Beats 127-128).",
            "ground_truth": {
                "sequence_1_beats_123_124": "On Friday night back in the Route 12 cabin (Beat 123) after Prof. Gert sets Geneva's envelope on the mantel, 100%-trigger-free Miriam and Konrad share unhurried non-graphic soft-erotic warmth beside the woodstove; crisp +10h 25m FADE TO BLACK cuts straight to Saturday 8:15 AM frost (Beat 124) where Miriam opens the $900k Northeast Interstate Consortium letter.",
                "sequence_2_beats_127_128": "On Saturday night Dec 12 (Beat 127) with Chapter Four and Stowe completed in clean ink, Miriam and Konrad share Season 2's quiet culminating intimacy in birch hearth glow; crisp +11h 15m FADE TO BLACK cuts directly to Sunday 8:30 AM (Beat 128) for Gert and Tobias's maple-rye visit and Season 2's closing dark Sumatran curtain.",
            },
        },
        {
            "category": "season3_hook_trigger_1",
            "target_entity": "trg_consortium_sunlight_covenant",
            "trigger_id": "trg_consortium_sunlight_covenant",
            "evidence_beats": [124, 125, 126, 128],
            "question": "Explain Season 3 Hook #1 / Trigger trg_consortium_sunlight_covenant planted in Beat 125, including its target, concealed adversary, and hard invariants.",
            "ground_truth": {
                "mechanics": "Planted on Claire Hargrove (now co-lead of Massachusetts's Open Civic Utility Audit Board) after the Northeast Interstate University Consortium (backed by Beacon Hill Civic Innovation Fund and Brussels shell Adaptive Civic Systems) offered Miriam and Nora $900k starting Jan 15 carrying a page-three 'Model Stability Confidentiality Annex' hiding raw click-step dropout denominators. Compels Claire to publish every donor-board overlap and raw vendor exit denominator onto Massachusetts's public ledger before any university signs, while strictly honoring Konrad's Oct 2028 Bern censure.",
            },
        },
        {
            "category": "season3_hook_trigger_2",
            "target_entity": "trg_geneva_open_benchmark_rule",
            "trigger_id": "trg_geneva_open_benchmark_rule",
            "evidence_beats": [122, 125, 126, 128],
            "question": "Explain Season 3 Hook #2 / Trigger trg_geneva_open_benchmark_rule planted in Beat 126 on Dr. Sabine Hofstetter and how it connects Europe's 2027 inquiry to New England's $900k consortium.",
            "ground_truth": {
                "mechanics": "Introduced by Dr. Helene Keller on Montpelier's recorded municipal bridge (Beat 126), Swiss-EU Digital Governance Rapporteur Dr. Sabine Hofstetter reveals that Brussels shell 'Adaptive Civic Systems' is Martin Lindqvist's former European commercial partner rebranding Page 17 as 'Adaptive Retention Scaffolding' inside three European welfare portals AND funding New England's $900k consortium offer. Konrad's daylight challenge binds Hofstetter to mandate live public zero-friction baseline testing (derived from published Dorchester 79.4% and Stowe audits) whenever commercial witnesses claim trade-secret IP over citizen opt-out flows, while strictly barring any funding, hiring, or shortening of Konrad's October 2028 Swiss censure.",
            },
        },
        {
            "category": "season2_cast_epilogue_ledger",
            "target_entity": "cast_season_2_epilogue",
            "evidence_beats": [113, 114, 118, 120, 121, 122, 125, 126, 128],
            "question": "Summarize the exact settled Season 2 finale standing of all key cast members and antagonists at Beat 128.",
            "ground_truth": {
                "allies": {
                    "konrad": "Article 12 dismissed with prejudice; serving remaining 22 months of Oct 2028 Bern censure lawfully off-campus in Vermont; four monograph chapters complete; cited strictly via published work by Geneva-Brussels & Washington.",
                    "miriam": "100% trigger-free; Stowe grant reinstated & chapter complete; dismantled Marcus under Swiss oath; co-drafting public reply stripping footnote seven from the $900k consortium.",
                    "nora": "Published audit passed 7,000 downloads; Rule 9 doctoral defense set for Jan 22; co-refusing footnote seven with Miriam.",
                    "tobias": "Completed Week One of his Burlington appellate clerkship under Judge Morales after outrunning Storrow Drive with Brunner's wax seal.",
                    "prof_gert": "Emeritus pension permanently forfeited; thriving as Honorary Senior Fellow running Montpelier's public reading room.",
                    "claire_and_rachel": "Cleared via Massachusetts anti-SLAPP Section 59H; Claire lost Meridian Delaware equity yet co-leads Massachusetts's Open Civic Utility Audit Board alongside Rachel; Dorchester held 79.6% across Week One and three more tariffs are under audit.",
                    "helene_keller_and_brunner": "Closed Bern's 90-day restitution audit publicly into open international peer review and bridged Montpelier to Geneva cleanly.",
                },
                "antagonists": {
                    "grant_halvorsen": "Arrested outside Suffolk Superior Court under Bern's federal MLA fraud warrant; assessed personal anti-SLAPP fees & Rule 11 bar referral against counsel.",
                    "david_chen": "Formally retracted his April 14 weather-spline blame of Konrad's Pages 1-6 on Bern's record before proceeding alone to his 2:00 PM federal criminal allocution.",
                    "martin_lindqvist": "Zurich advisory license suspended, export fraud indicted, and Zurich defense counsel referred by Dr. Annika Vogel to Dr. Lukas Meier for criminal evidence tampering over cropped Exhibit Zurich-9.",
                },
            },
        },
        {
            "category": "active_trigger_ledger_beat_128",
            "target_entity": "world_triggers_beat_128",
            "evidence_beats": [118, 120, 125, 126, 128],
            "question": "Verify the exact deterministic trigger registry state at Beat 128 closing Season 2 and launching Season 3 (Chunk 11).",
            "ground_truth": {
                "expired_in_chunk_10": [
                    "trg_belmont_attribution_snare (explicitly dissolved Beat 118 upon Dr. David Chen's on-record retraction of his April 14 weather-spline attribution)",
                    "trg_bern_primary_ledger_oath (explicitly dissolved Beat 120 upon Dr. Annika Vogel's formal written provenance ruling dismissing Article 12 while upholding Oct 2028)",
                    "trg_bern_restitution_ledger (explicitly dissolved Beat 120 upon Dr. Helene Keller's public close of Bern's 90-day restitution audit)",
                ],
                "active_season_3_triggers": [
                    "trg_consortium_sunlight_covenant (active, target: npc_claire_hargrove, planted Beat 125, 720h window toward Jan 15 Consortium launch)",
                    "trg_geneva_open_benchmark_rule (active, target: npc_sabine_hofstetter, planted Beat 126, 2160h window across 2027 Geneva-Brussels & Washington inquiry)",
                ],
                "miriam_triggers": "ZERO active triggers on Miriam Hale (100% permanently trigger-free).",
            },
        },
        {
            "category": "fog_of_war_payoff_audit",
            "target_entity": "fog_of_war_chunk_09_to_10",
            "evidence_beats": [112, 113, 114, 115, 117],
            "question": "Identify three specific Chunk 09 Fog-of-War unknowns that paid off deterministically in Chunk 10 without off-screen leaks.",
            "ground_truth": {
                "payoff_1_halvorsen_appearance_and_arrest": "Chunk 09 Fog of War noted Claire falsely believed Halvorsen would not appear physically in Boston before federal arraignment; in Beat 113 Halvorsen sat in person at Suffolk counsel table twisting his Delaware clawback threat before U.S. Marshals intercepted him outside on the snowy portico in Beat 114.",
                "payoff_2_logan_customs_obstacle": "Chunk 09 Fog of War withheld what customs/traffic obstacle awaited Tobias between Terminal E and Kendall Square; in Beat 114 an automated Zurich Article 80 watch flag kicked Brunner's Basel pouch into CBP Secondary Inspection while snow closed a Callahan Tunnel lane and gridlocked Storrow Drive.",
                "payoff_3_chen_surprise_rebuttal_question": "Chunk 09 Fog of War withheld what surprise question Chen whispered to Elliot Marcus overnight beyond Montpelier coffee; in Beats 115 and 117 Marcus weaponized Beat 16's creased white index card and Beat 107's midnight library log accusing Konrad of using Miriam as an unlicensed behavioral proxy.",
            },
        },
        {
            "category": "dorchester_week_one_verification",
            "target_entity": "obj_dorchester_open_charter",
            "evidence_beats": [107, 108, 121, 128],
            "question": "Track Dorchester's zero-friction public winter heating retention metric from midnight crisis (Beat 107) through Week One certification in Beat 128.",
            "ground_truth": {
                "progression": "Cratered to 61% at 11:20 PM Wednesday (Beat 107) due to Boston's 2009 street-address CSV collision on triple-deckers; cleared 60,000 live accounts at 79.4% after Miriam/Nora/Rachel's column-nine meter-serial patch (Beat 108); held 79.5% at Friday noon (Beat 121); and certified 79.6% unforced retention across its full first week with zero triple-decker drops and zero frozen apartments (Beat 128).",
            },
        },
        {
            "category": "vogel_institutional_credibility",
            "target_entity": "npc_annika_vogel",
            "evidence_beats": [105, 106, 116, 118, 119, 120],
            "question": "How did Beats 116-120 keep Senior Deputy Prosecutor Dr. Annika Vogel strictly credible and unsparing rather than turning her into a convenient ally?",
            "ground_truth": {
                "prosecutorial_rigor": "Vogel refused to pause her 11:00 AM clock or grant a 15-minute weather recess for Boston snow (Beats 116 & 119), transmitted strictly factual Zurich-only statutory scope to CBP with zero priority escort (Beat 116), enforced strict sword-and-shield symmetry on Chen's proffer while holding Konrad strictly to the 12:00:00 PM bell on Exhibit Zurich-9 (Beat 118), authenticated Brunner's SHA-256 hash line by line before ruling, and explicitly kept all 22 remaining months of Konrad's October 2028 censure legally intact (Beat 120).",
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
    needs_chunk_9 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 112:
            needs_chunk_9 = False
    if needs_chunk_9:
        print("=== Rebuilding Chunk 9 checkpoint idempotently (beat_count != 112) ===")
        import build_chunk_09
        build_chunk_09.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 112, f"Expected Chunk 9 checkpoint beat_count == 112, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_113_to_116()
        + build_beats_117_to_120()
        + build_beats_121_to_124()
        + build_beats_125_to_128()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 10, got {len(beats)}"

    print(f"\n=== Validating & Folding Chunk 10 - Season 2 Finale: Friday Triple-Clock Reckoning (Beats 113-128): {engine.title} ===")
    chunk10_visible_words = 0
    chunk10_dialogue_ratios: list[float] = []
    chunk10_true_dial_ratios: list[float] = []
    chunk10_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=113):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics.get("clean_words", 0)
        d_ratio = v.metrics.get("dialogue_ratio", 0.0)
        sc_count = v.metrics.get("inline_state_changes", 0)
        clean_txt, _, _ = extract_inline_state_changes(beat_json["screenplay_beat"]["script"])
        true_d = _true_dialogue_ratio(clean_txt)
        print(
            f"Beat {offset:03d} | {beat_json['turn_metadata']['in_world_timestamp']} | "
            f"{beat_json['turn_metadata']['scene_title']:28s} | "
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
        assert "—" not in clean_txt, f"Beat {offset} clean_script contains em-dash"
        assert "—" not in player_input, f"Beat {offset} player_input contains em-dash"
        assert not re.search(r"\bperma\b", clean_txt, re.IGNORECASE), f"Beat {offset} names PERMA aloud"

        engine.apply_beat(player_input, beat_json)
        assert engine.rolling_lexicon_counts == prior_lexicon_counts, (
            f"Beat {offset} introduced rolling lexicon tic(s): "
            f"before={prior_lexicon_counts}, after={engine.rolling_lexicon_counts}"
        )
        chunk10_visible_words += clean_words
        chunk10_dialogue_ratios.append(d_ratio)
        chunk10_true_dial_ratios.append(true_d)
        chunk10_sc_total += sc_count

    assert engine.beat_count == 128, f"Expected 128 cumulative beats, got {engine.beat_count}"

    # Verify Season 2 Finale trigger integrity: all 3 Season 2 triggers expired, 2 Season 3 triggers active, 0 on Miriam
    for retired_tid in ("trg_belmont_attribution_snare", "trg_bern_primary_ledger_oath", "trg_bern_restitution_ledger"):
        assert engine.triggers[retired_tid].status == "expired", (
            f"Expected {retired_tid} to be expired at Season 2 Finale, got {engine.triggers[retired_tid].status}"
        )
    active_tr = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    assert {t.trigger_id for t in active_tr} == {
        "trg_consortium_sunlight_covenant",
        "trg_geneva_open_benchmark_rule",
    }, f"Unexpected active triggers at Beat 128: {[t.trigger_id for t in active_tr]}"
    assert all("npc_miriam" not in t.targets for t in active_tr), "Miriam must remain 100% trigger-free!"

    # Append ~150-word Season 2 Finale chronicle summary for Chunk 10 (Beats 113-128)
    engine.arc_summaries.append({
        "chunk_index": 10,
        "beat_range": "113-128",
        "time_span": (
            "2026-12-04T07:30:00Z -> 2026-12-13T08:30:00Z (9d 1h 00m across Friday's triple-clock climax "
            "and Vermont's closing week, including +10h 25m and +11h 15m HBO fade-to-black skips)"
        ),
        "summary": (
            "Season 2 Finale (Friday Triple-Clock Reckoning): At 10:00 AM Suffolk Superior Court, Sarah Alvarez "
            "pairs Prof. Gert's Rule 11 catch with anti-SLAPP Section 59H as Judge Callahan vacates Claire "
            "Hargrove's bank freeze and dismisses Grant Halvorsen's defamation suit against Claire and Rachel "
            "Solis with fees; federal agents arrest Halvorsen outside while Claire accepts permanent loss of "
            "her Meridian equity to co-lead Massachusetts's Open Civic Utility Audit Board. At the Swiss "
            "Consulate, trigger-free Miriam dismantles Elliot Marcus's Beat 16 proxy trap via June Stowe dates, "
            "and Dr. Annika Vogel's sword-and-shield ruling forces Dr. David Chen to retract his weather-spline "
            "blame (expiring trg_belmont_attribution_snare). After Vogel sends factual Article 80 scope to Logan "
            "Secondary, Tobias and Claire deliver Dr. Brunner's Basel notary seal on foot at 11:54 AM; at noon "
            "Vogel dismisses Article 12 with prejudice while upholding Konrad's Oct 2028 censure (expiring "
            "trg_bern_primary_ledger_oath) as Dr. Helene Keller closes Bern's 90-day restitution ledger publicly "
            "(expiring trg_bern_restitution_ledger). Back in Vermont snow, Konrad plants two Season 3 daylight "
            "triggers (trg_consortium_sunlight_covenant; trg_geneva_open_benchmark_rule) before closing over "
            "Beat 1's coffee, Beat 16's card, and Dorchester at 79.6%."
        ),
    })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)

    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, fountain_path)
    fountain_text = fountain_path.read_text(encoding="utf-8")
    if "—" in fountain_text:
        fountain_text = fountain_text.replace("—", " - ")
        fountain_path.write_text(fountain_text, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("—") == 0, "FULL_SCREENPLAY.fountain still contains em-dashes"

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    export_benchmark_qa(engine, qa_path)
    import build_chunk_06
    import build_chunk_07
    import build_chunk_08
    import build_chunk_09
    build_chunk_06.append_curated_season1_finale_qa(qa_path)
    build_chunk_07.append_curated_season2_act1_qa(qa_path)
    build_chunk_08.append_curated_season2_act2_qa(qa_path)
    build_chunk_09.append_curated_season2_act3_qa(qa_path)
    total_qa = append_curated_season2_finale_qa(qa_path)
    assert total_qa >= 450, f"Expected >= 450 total QA items, got {total_qa}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=11,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_11_handoff.md",
    )
    season3_launchpad = """
---

## 3. Season 2 Finale Settled Ledger & Season 3 Launchpad (Entering Beat 129)

- **Cumulative Status:** **128 cumulative beats** (`2026-10-15T19:30:00Z` -> `2026-12-13T08:30:00Z`, 59 days across **Season 1 [Beats 1-64]** + **Season 2 [Beats 65-128]** — Season 2 Complete!).
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon in Season 3):**
  1. **Konrad Lindner (`pc_konrad`):** Article 12 lifetime European bar **dismissed with prejudice** (Beat 120), **YET** his two-year Swiss federal censure remains legally binding through **October 2028** (22 months left, explicitly reaffirmed by both Dr. Annika Vogel and Dr. Sabine Hofstetter); Alder Ridge campus ban & `obj_konrad_appeal_waiver` permanent; works lawfully off-campus in Vermont completing *On Social Gravity and Unrigged Choice* (4 chapters finished in clean ink) with zero consulting fees or institutional waivers.
  2. **Miriam Hale (`npc_miriam`, age 25):** Stowe grant reinstated in full & manuscript chapter finished; dismantled Elliot Marcus's hostile rebuttal under Swiss oath (Beat 117); **100% TRIGGER-FREE (permanently zero active triggers)**. Co-drafting Monday's public reply to the $900k Northeast Interstate Consortium demanding footnote seven die on page one.
  3. **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement **permanently forfeited** (honored without self-pity in Beats 122 & 128); thrives as zero-dollar Honorary Senior Fellow chairing Montpelier's public reading room.
  4. **Claire Hargrove (`npc_claire_hargrove`, age 41) & Rachel Solis (`npc_rachel_solis`, age 34):** Cleared with prejudice under Massachusetts anti-SLAPP Section 59H (Beat 113); Claire's six-year Meridian equity remains **permanently wiped out in Delaware Chancery** (downsizing her Back Bay lease, Beat 121); co-leading Commissioner Calloway's publicly salaried **Massachusetts Open Civic Utility Audit Board** as Dorchester holds **79.6%** across Week One and three more New England utility tariffs enter open audit.
  5. **Nora Lindholm (`npc_nora`, age 24):** Published unredacted replication audit cleared **7,000+ downloads**; Montpelier/Amherst/Basel Rule 9 doctoral defense locked for **January 22, 2027** (zero Belmont NDA stipend taken).
  6. **Tobias Marsh (`npc_tobias`, age 26):** Completed Week One of his **Burlington Vermont Appellate Clerkship** under Judge Morales after outrunning Storrow Drive in snow with Dr. Brunner's Basel notary wax seal (Beat 119).
  7. **Season 2 Antagonists Settled:** **Grant Halvorsen** arrested outside Suffolk Superior Court under Bern's federal MLA fraud warrant (Beat 114); **Dr. David Chen** formally retracted his April 14 weather-spline attribution on Bern's record before his federal criminal allocution (Beat 118); **Martin Lindqvist** indicted in Bern with Zurich defense counsel referred for criminal evidence tampering over cropped Exhibit Zurich-9 (Beat 120).
- **All Season 2 Triggers Cleanly Retired in Chunk 10:**
  - `trg_belmont_attribution_snare` (`expired` Beat 118 — Chen's formal on-record retraction)
  - `trg_bern_primary_ledger_oath` (`expired` Beat 120 — Vogel's formal written provenance ruling)
  - `trg_bern_restitution_ledger` (`expired` Beat 120 — Keller's public close of Bern's 90-day restitution audit)
- **Exact Two Crisp, Grounded Season 3 Hooks / Active Triggers Entering Chunk 11 (Beat 129+):**
  1. **`trg_consortium_sunlight_covenant` (`active`, target: `npc_claire_hargrove`, planted Beat 125, 720h clock toward Jan 15 launch):** The newly formed **Northeast Interstate University Consortium on Civic Metrics** (backed by the **Beacon Hill Civic Innovation Fund** and Brussels shell **Adaptive Civic Systems**) offered Miriam and Nora a **$900,000** open-fieldwork fellowship starting Jan 15 carrying a polite page-three **"Model Stability Confidentiality Annex"** hiding raw click-step dropout denominators. Claire's public-audit covenant compels her to publish every donor-board overlap and raw vendor exit denominator onto Massachusetts's public ledger before any university signs (strictly honoring Konrad's Oct 2028 Bern censure).
  2. **`trg_geneva_open_benchmark_rule` (`active`, target: `npc_sabine_hofstetter`, planted Beat 126, 2160h clock across 2027 inquiry):** Swiss-EU Digital Governance Rapporteur **Dr. Sabine Hofstetter** (jointly with Washington Senate Commerce staff observers) traced Brussels's **Adaptive Civic Systems** directly to Martin Lindqvist's former European commercial partner rebranding Page 17 as **"Adaptive Retention Scaffolding"** inside three European winter welfare portals AND funding New England's $900k consortium. Compels live public zero-friction baseline testing (derived strictly from published Dorchester 79.4% and Stowe audits) whenever commercial witnesses claim trade-secret IP, while strictly barring any funding, hiring, or waiver of Konrad's Oct 2028 Bern censure.
"""
    handoff_path.write_text(handoff_path.read_text(encoding="utf-8") + season3_launchpad, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_10_beats": 16,
        "chunk_10_visible_words": chunk10_visible_words,
        "chunk_10_avg_dialogue_ratio": round(sum(chunk10_dialogue_ratios) / len(chunk10_dialogue_ratios), 3),
        "chunk_10_avg_true_dialogue_ratio": round(sum(chunk10_true_dial_ratios) / len(chunk10_true_dial_ratios), 3),
        "chunk_10_inline_state_changes": chunk10_sc_total,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": sp_info["approx_visible_tokens"],
        "cumulative_words_with_notes": total_words_with_notes,
        "active_or_suppressed_triggers_count": len(active_triggers),
        "active_or_suppressed_trigger_ids": [f"{t.trigger_id} ({t.status})" for t in active_triggers],
        "expired_trigger_ids": [t.trigger_id for t in expired_triggers],
        "qa_items_count": total_qa,
        "fountain_em_dashes": fountain_path.read_text(encoding="utf-8").count("—"),
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "arc_summary_chunk10_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_10.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_11_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 10 (SEASON 2 FINALE) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
