"""Build, validate, fold, and export Chunk 2 (Beats 9-16) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 1 checkpoint (beat_count == 8), rebuilding Chunk 1 first
if world_state.json is absent or already advanced past beat 8.
"""

from __future__ import annotations

import json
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
from rpg_pipeline.state_engine import RPGStateEngine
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


def build_chunk_02_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return the 8 sequential (player_input, beat_json) pairs for Chunk 2 (Beats 9-16)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 9: Fri Oct 16, 2026 - 9:55 PM | Slate Balcony | "The Basel Ledger"
    # Plants NEW TRIGGER #1: trg_procedural_mercy_bind on npc_tobias
    # =========================================================================
    p9 = (
        "I step into the amber threshold light with both hands open and answer Tobias without dodging a single fact: "
        "I tell all three of them that Dr. Helene Keller at the Basel Institute signed the trustee override after I "
        "resigned from Zurich in February when Dr. Brunner retired and the new chair pushed a commercial behavioral-compliance "
        "contract I refused to sign, and that nobody in Basel ever asked for a line of Miriam's fieldwork. Then I warn Tobias "
        "quietly that the sealed 2019 reprimand cabinet carries an automated IT swipe audit tied to his clearance badge, and "
        "I propose a strict legal rule to him: judge my Basel file and Nora's unauthorized archive pull by the exact same written "
        "standard of verifiable evidence over the next twelve hours, unless Miriam tells him plainly to walk away or university "
        "counsel intervenes."
    )
    s9 = "\n".join([
        "EXT. GRADUATE LOUNGE SLATE BALCONY - NIGHT",
        "",
        "Rain mists off the stone coping onto the crisp laser sheets in Tobias's hand. He lowers the Basel override page an inch, staring at the bottom seal while Nora freezes half a pace behind him.",
        "",
        "TOBIAS",
        "Wait a second. Hold everything. Did you just say the sealed 2019 ethics cabinet triggers an automated swipe-card audit? "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "emotional": "cold_trial_confrontation -> alarmed_procedural_reckoning",
                "knowledge_gained": "learned_basel_sponsor_dr_helene_keller_and_archive_swipe_audit_trail",
            },
            cause="Konrad reveals Dr. Helene Keller's Basel override truth and exposes the archive audit trail tied to Tobias's badge",
        ),
        "Nora, you told me the restricted faculty cabinet only logged door entry at the front desk.",
        "If IT pulls the shelf-level badge stamp from four o'clock this afternoon, my name is sitting right next to Professor Gert's sealed reprimand before Monday's dean review.",
        "",
        "Nora tucks her chin up, refusing to step back into the lounge warmth. She folds her arms tight over her blazer pocket. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "emotional": "icy_sovereign_fury -> cornered_defiant_calculation",
                "knowledge_gained": "learned_sealed_2019_folder_has_automated_swipe_audit_trail",
                "social_relational": "leverage_partially_neutralized_by_mutual_exposure",
            },
            cause="Realizes her 4 PM archive pull left an automated audit trail under Tobias's clearance",
        ),
        "",
        "NORA",
        "Oh, do not start drafting your own disbarment brief in the rain, Tobias. The front clerk barely knows how to reset the copier.",
        "And notice how smoothly Konrad just pivoted the spotlight off himself.",
        "He stood out here with you three minutes ago, Miriam, playing the wounded truth-teller about Zurich, and he still left Dr. Helene Keller and a Swiss foundation override off the ledger until we shoved the paper under his nose. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=25,
            changes={"activation_status": "firing", "intensity_level": "defensive_counterstrike_against_miriam_trust"},
            cause="Nora strikes back at Miriam's closeness to Konrad to salvage status after the audit reveal",
        ),
        "Convenient how heroic his February resignation sounds once someone else catches him with the trustee stamp.",
        "",
        "Miriam steps away from the wet rail and pulls her coat collar tighter. She looks directly at Konrad, ignoring Nora's smirk entirely. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "sharpened_by_commercial_compliance_contract_clue"},
            cause="Mention of a commercial behavioral-compliance contract Konrad refused to sign hooks Miriam's analytical drive",
        ),
        "",
        "MIRIAM",
        "A commercial behavioral-compliance contract. That is a remarkably polite phrase for something you fled across an ocean to avoid.",
        "You did not lie about Brunner retiring, Konrad, and you did not ask me to cover for you. I will grant you that much.",
        "Yet you still left the sponsor's name out until Tobias forced it into the open. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_honest_counterweight",
            trigger_id="trg_honest_counterweight",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "demanding_unfiltered_account_of_omission"},
            cause="Honest Counterweight compels Miriam to test whether Konrad hid Basel out of pride or manipulation",
        ),
        "So tell me straight: did you skip Basel because it was private, or because you liked watching how close I stepped before I knew the whole balance sheet?",
        "",
        "Tobias steps between Nora and the rail, folding both archive sheets crisp and flat against his palm. His shoulders square into courtroom stillness. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_procedural_mercy_bind",
            trigger_id="trg_procedural_mercy_bind",
            targets=["npc_tobias"],
            magnitude=75,
            changes={
                "name": "The Procedural Scales Bind",
                "activation_status": "active",
                "condition": "Whenever Tobias considers exposing Konrad's Basel override or concealing Nora's unauthorized archive pull to protect his own badge, his legal rigor compels him to hold both files to the exact same written standard of verifiable evidence and fair hearing over the next twelve hours.",
                "exceptions": [
                    "Suspended immediately if Miriam asks him plainly in uncadenced speech to step out of the dispute",
                    "Overridden if formal university legal counsel or an official dean directive intervenes",
                ],
                "hard_invariants": [
                    "Tobias retains 100 percent of his evidentiary skepticism and protective loyalty toward Miriam",
                    "Cannot be dissolved unless Konrad breaks an explicit written commitment",
                ],
                "intensity_driver": "Reinforced by Tobias's guilt over lending his restricted badge without logging it",
                "cooldown_or_timer_hours": 12.0,
                "targets": ["npc_tobias"],
            },
            cause="Konrad binds Tobias's legal conscience to an equal-evidence standard across both the Basel override and Nora's archive pull",
        ),
        "",
        "TOBIAS",
        "Enough. You are right about one thing, Konrad, and I hate admitting it on a wet balcony.",
        "If I wave Gert's 2019 reprimand upstairs like a club to save my own clearance, I am no better than Nora.",
        "Same evidentiary standard for both files until morning. Written proof, no backdoor whispers, and nobody cuts a deal behind Miriam's back. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_archive_printout",
            magnitude=25,
            changes={
                "ownership_possession": "npc_tobias_secured_inside_shirt_pocket",
                "spatial_location": "tobias_breast_pocket_balcony",
            },
            cause="Tobias pockets both archive sheets so Nora cannot deploy them unilaterally",
        ),
        "Which leaves you exactly four minutes before Professor Gert clicks off his study lamp upstairs. Are you walking up there empty-handed, or are you finally putting your real name on the table?",
    ])

    b9 = {
        "turn_metadata": {
            "beat_id": 9,
            "scene_title": "The Basel Ledger",
            "location_id": "loc_slate_balcony",
            "in_world_timestamp": "2026-10-16T21:55:00Z",
            "in_world_day_label": "Friday, Oct 16, 2026, 9:55 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 minutes",
            "calendar_check": "Advances monotonically +3m from 2026-10-16T21:52:00Z to 2026-10-16T21:55:00Z; all four remain on the wet slate balcony with 5 minutes until Prof. Gert's 10:00 PM lockup.",
            "why_cut_here": "Cuts at Tobias securing the archive sheets under the new equal-evidence pact and putting the four-minute countdown to Gert's study lamp squarely in Konrad's hands.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tobias wants to protect his law fellowship and Miriam without compromising his ethics; Nora wants to shatter Miriam's trust before her own archive exposure lands; Miriam wants to know why Konrad withheld Basel.",
                    "what_if_they_fail": "Tobias loses his clearance on Monday; Nora gets isolated with a stolen file; Miriam risks misjudging Konrad right before Gert locks his door.",
                    "why_now": "Only five minutes remain before Gert's 10:00 PM lockup, and the archive printout is live in Tobias's hands.",
                },
                "value_charge_flip": "nora_leverage: triumphant_command -> exposed_by_audit_trail",
                "active_opposition_and_clock": "Prof. Gert's 10:00 PM study lockup (5 minutes remaining) and Saturday 06:00 UTC Zurich registrar unlock (8 hours 5 minutes remaining).",
                "someone_behaves_badly": "Nora refuses to take responsibility for exposing Tobias's badge and twists Konrad's omission to needle Miriam in public.",
            },
            "core_problem": "Nora insists she holds clean leverage over the hill, yet her own 4 PM swipe left a forensic trail under Tobias's clearance.",
            "pressure_and_dilemma": "Tobias cannot blackmail Gert without violating his legal ethics or betraying Miriam, yet exposing Nora alone invites institutional fallout on himself.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Konrad's disclosure of a Zurich commercial behavioral-compliance contract sharpens Miriam's curiosity loop rather than closing it.",
                },
                {
                    "trigger_id": "trg_honest_counterweight",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Collides directly with trg_sisyphus_curiosity; pushes Miriam to interrogate aloud why Konrad omitted Dr. Helene Keller three minutes earlier.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Stung by the archive audit trail, Nora channels competitive pride into undermining Miriam's trust in Konrad.",
                },
                {
                    "trigger_id": "trg_velvet_mirror_cadence",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains suppressed from Beat 6's flat happiness probe; Nora operates from raw pride and self-preservation instead of the double-tap wager.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "firing",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Newly planted 12h equal-evidence pact; channels Tobias's legal rigor into pocketing the printouts and rejecting backroom blackmail.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Dr. Helene Keller of the Basel Institute signed Konrad's trustee override",
                        "Konrad claims he resigned from Zurich in February after Dr. Brunner retired over a commercial behavioral-compliance contract",
                        "The sealed 2019 reprimand cabinet logs shelf-level swipe audits tied to Tobias's badge",
                    ],
                    "falsely_believes": [
                        "Konrad may still be holding back the full scope of what the Zurich compliance contract actually built",
                    ],
                    "hides": [
                        "Her three suspect journal pages and the fact that she is already debating walking upstairs behind him",
                    ],
                    "must_not_know": [
                        "Whether Prof. Gert already requested the IT archive swipe log tonight",
                    ],
                    "nested_tom": [
                        "Miriam believes Tobias thinks she is being blinded by romantic tension on the balcony",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Konrad named Dr. Helene Keller as the Basel signatory",
                        "Nora's 4 PM archive pull on Gert's 2019 cabinet likely triggered a shelf-level IT swipe log under his badge",
                        "He holds both printed archive sheets securely in his breast pocket",
                    ],
                    "falsely_believes": [
                        "IT will not inspect the swipe audit until Monday morning's dean review",
                    ],
                    "hides": [
                        "His sharp jealousy at seeing Miriam stand so calmly beside Konrad after his confession",
                    ],
                    "must_not_know": [
                        "That Prof. Gert spotted the blue badge under Nora's coaster and will pull the swipe log tonight",
                    ],
                    "nested_tom": [
                        "Tobias believes Nora thinks he will swallow the blame to keep the peace",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Gert's 2019 cabinet may carry an automated swipe audit tied to Tobias's card",
                        "Konrad named Dr. Helene Keller and a Zurich compliance contract",
                        "Tobias just pocketed the printed copies out of her reach",
                    ],
                    "falsely_believes": [
                        "The archive clerk is too sloppy to pull a shelf-level log before Monday",
                    ],
                    "hides": [
                        "Her sudden recognition of the commercial behavioral-compliance research ecosystem in Zurich",
                    ],
                    "must_not_know": [
                        "That Prof. Gert is already preparing an IT swipe-log request tonight",
                    ],
                    "nested_tom": [
                        "Nora believes Konrad thinks he just cornered her with the audit warning",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "It is 9:55 PM and his study lamp clicks off in five minutes",
                        "Zurich's full transcript arrives at 06:00 UTC Saturday",
                    ],
                    "falsely_believes": [
                        "Nobody on the hilltop knows about his sealed 2019 ethics-board reprimand",
                    ],
                    "hides": [
                        "The draft email on his desktop asking campus IT for Friday afternoon's restricted-archive badge log",
                    ],
                    "must_not_know": [
                        "Tobias is carrying laser copies of his 2019 reprimand two floors below",
                    ],
                    "nested_tom": [
                        "Gert believes Konrad thinks waiting out the night buys time until Monday",
                    ],
                },
            },
            "cause_and_effect": "Tobias and Nora confront Konrad with the Basel override -> Because of that, Konrad discloses Dr. Helene Keller and exposes the archive audit trail, binding Tobias to an equal-evidence standard and leaving four minutes to catch Gert before lockup.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Shouts at Nora in panic and begs Konrad to destroy the archive printout.",
                    "original_chosen_reaction": "Pockets both sheets calmly, owns his ethical boundary aloud, and turns the four-minute clock back onto Konrad.",
                    "new_light_reframe": "Shows Tobias as a real legal thinker whose integrity makes him formidable rather than pliant.",
                    "voice_fingerprint_check": "Courtroom discipline ('disbarment brief', 'same evidentiary standard', 'backdoor whispers').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Breaks down apologizing for taking Tobias's keycard.",
                    "original_chosen_reaction": "Dismisses the clerk's competence and pivots straight at Konrad's omission to drive a wedge between him and Miriam.",
                    "new_light_reframe": "Keeps Nora dangerous and sharp-tongued even when her leverage fractures.",
                    "voice_fingerprint_check": "Acerbic financial framing ('off the ledger', 'market price' edge, contempt for institutional clerks).",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Storms off furious that Konrad hid a single detail.",
                    "original_chosen_reaction": "Separates what Konrad told honestly from what he omitted and asks the surgical question about his motive.",
                    "new_light_reframe": "Deepens the intellectual erotic tension: she refuses to be charmed or played off by Nora.",
                    "voice_fingerprint_check": "Exact, unsentimental inquiry ('the whole balance sheet', 'commercial behavioral-compliance contract').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Relief at dropping the Basel half-truth competing with sharp awareness of how close he came to losing Miriam's respect.",
                    "whole_life_pressure": "His Swiss phone still carries an unread voicemail from Dr. Helene Keller's assistant.",
                    "sensory_perceptions": {
                        "sight": "Rain beading along Tobias's folded archive sheets; Nora's knuckles tucked under her sleeves; Miriam's steady gaze under the amber doorframe glow.",
                        "hearing": "Distant chime of the chapel quarter-hour bell; rain dripping from the balcony cornice.",
                        "touch_and_kinesthetics": "Cold mist settling into his wool coat shoulders; damp slate beneath his soles.",
                        "smell": "Wet autumn hemlock, faint birch smoke from the lounge hearth.",
                        "taste": "Cold damp mountain air.",
                    },
                    "triggered_memories": ["Signing his resignation letter in Zurich while rain drummed on the limmat-side glass."],
                    "emotions": {"surface_emotion": "measured steadiness", "hidden_underlying_emotion": "braced urgency as the ten o'clock clock narrows"},
                    "needs": ["Reach Prof. Gert before 10:00 PM", "Meet Miriam's candor without retreating into stagecraft"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "The newly bound Procedural Scales rule locks seamlessly into his genuine law-school ethics, making hypocrisy feel intolerable.",
                    "whole_life_pressure": "His father's property-tax filing is still waiting on his signature by Saturday noon.",
                    "sensory_perceptions": {
                        "sight": "Amber light catching the crisp fold of the two archive pages; Miriam standing noticeably closer to Konrad than to him.",
                        "hearing": "Rain hissing on the pine slope; Nora's sharp dismissal of the archive clerk.",
                        "touch_and_kinesthetics": "Chill soaking straight through his cotton shirt without a jacket; paper edges pressing against his chest pocket.",
                        "smell": "Wet stone and hearth cedar.",
                        "taste": "Dry metallic tension.",
                    },
                    "triggered_memories": ["His legal-ethics professor failing a top moot-court finalist for hiding an adverse precedent."],
                    "emotions": {"surface_emotion": "clipped courtroom authority", "hidden_underlying_emotion": "cold dread over his badge audit mixed with bruised pride"},
                    "needs": ["Lock down the printed pages", "Verify what IT actually logs before Monday"],
                    "intentions": "Hold both sides to verifiable facts and watch whether Konrad actually faces Gert before ten.",
                    "internal_monologue": "My name on Gert's 2019 folder at four o'clock. If I try to bury that by threatening an old man, I deserve to lose my fellowship. Let Konrad walk upstairs first and prove he is not another smooth operator.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Rival Prestige Escalator burns hot beneath her composure while the suppressed Double-Tap Wager leaves an uneasy hollow ring.",
                    "whole_life_pressure": "Her Econometrica revision deadline is midnight tonight, two hours away.",
                    "sensory_perceptions": {
                        "sight": "Tobias sliding the printout out of her reach; Miriam ignoring her completely.",
                        "hearing": "Konrad's flat mention of a commercial behavioral-compliance contract in Zurich.",
                        "touch_and_kinesthetics": "Cold doorway draft against her bare ankles above her loafers; wool blazer cuffs.",
                        "smell": "Cooling chamomile from inside the lounge; wet pine.",
                        "taste": "Bitter leftover tea.",
                    },
                    "triggered_memories": ["Reading an anonymous Econometrica referee report last month that used suspiciously similar Zurich behavioral-compliance phrasing."],
                    "emotions": {"surface_emotion": "cool sardonic poise", "hidden_underlying_emotion": "sharp alarm at both the audit trail and a sudden suspicion about Zurich"},
                    "needs": ["Keep Tobias from handing her name over first", "Check her laptop notes on the Zurich compliance syndicate"],
                    "intentions": "Needle Miriam's trust while quietly retreating to cross-check Zurich names before midnight.",
                    "internal_monologue": "Commercial behavioral-compliance contract in Zurich. Wait. That phrase was in my referee correspondence last month. If Tobias starts playing boy scout with my badge log, I need my own numbers straight before sunrise.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop and Honest Counterweight lock together, refusing both cheap outrage and blind sympathy.",
                    "whole_life_pressure": "Her bibliography footnotes are still half-unedited on her desk in North Hall.",
                    "sensory_perceptions": {
                        "sight": "Konrad stepping fully into the amber doorway spill with open hands; Nora's tense stillness.",
                        "hearing": "The clean, unhurried precision of Tobias setting the four-minute countdown.",
                        "touch_and_kinesthetics": "Raindrops cooling on her wool collar; the crisp white index card still tucked inside her coat pocket.",
                        "smell": "Wet slate and faint dark Sumatran coffee clinging to her coat cuff.",
                        "taste": "Clean cold rain mist.",
                    },
                    "triggered_memories": ["Watching a senior ethnographer refuse to publish a donor-funded study when the sponsor tried to edit the consent section."],
                    "emotions": {"surface_emotion": "incisive calm", "hidden_underlying_emotion": "fierce conflicted pull toward walking upstairs beside him"},
                    "needs": ["Hear why Konrad held back Basel", "Decide whether to let Gert ambush him alone at ten"],
                    "intentions": "Test Konrad's motive directly and watch his next step toward the stairs.",
                    "internal_monologue": "He walked out on a commercial compliance contract, which explains why he hates parlor obedience so much. Still, he kept Basel quiet until Tobias put paper in the light. Four minutes until ten. Let us see whether he runs or knocks.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Old 2019 reprimand scar pushing him toward airtight documentary thoroughness.",
                    "whole_life_pressure": "His wife Ruth's third text reminding him the ridge fog turns slick below nine hundred feet.",
                    "sensory_perceptions": {
                        "sight": "Cursor blinking over the Send button on a short email to campus IT requesting Friday's restricted-archive swipe log.",
                        "hearing": "Wall clock ticking toward 9:56 PM.",
                        "touch_and_kinesthetics": "Dry wool cuff brushing the mahogany blotter.",
                        "smell": "Cedar desk drawer and peppermint.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["The accreditation inspector in 2019 asking why a faculty keycard had never been audited."],
                    "emotions": {"surface_emotion": "tired diligence", "hidden_underlying_emotion": "stubborn resolve not to be caught off guard twice"},
                    "needs": ["Send the IT swipe-log check and lock up at ten sharp"],
                    "intentions": "Hit Send on the IT query, switch off the green lamp at 10:00 PM, and head home.",
                    "internal_monologue": "That blue archive card under Nora's coaster had no business near the lounge fire. One quick IT query takes ten seconds and saves me an ugly surprise Monday.",
                    "offscreen_activity": "Prof. Gert hits Send on an automated request to campus IT for Friday afternoon's restricted faculty-archive badge log, closes his laptop, and reaches toward his green desk lamp.",
                },
            ],
        },
        "screenplay_beat": {"script": s9},
        "player_handoff": {
            "active_dilemma": "Tobias has locked the archive printouts under an equal-evidence pact, Miriam is demanding to know why you omitted Basel, and Prof. Gert's study lamp clicks off in four minutes.",
            "prompt": "What do you say to Miriam and do with the final four minutes before ten?",
        },
    }
    beats.append((p9, b9))

    # =========================================================================
    # BEAT 10: Fri Oct 16, 2026 - 9:59 PM | Prof. Gert's Study | "One Minute to Ten"
    # Plants NEW TRIGGER #2: trg_mirror_of_2019 on npc_prof_gert
    # =========================================================================
    p10 = (
        "I tell Miriam plainly that I omitted Basel because pride hates owing a rescue to a private trustee, not to play her, "
        "then walk straight up the stone stairwell alone and knock on Professor Gert's frosted door at 9:59 PM right before his "
        "lamp goes dark. Inside, I spring his Dr. Brunner snare openly by stating Dr. Brunner retired in January 2025, handing "
        "over my unvarnished account of the six-month Zurich resignation and Dr. Helene Keller's Basel override before dawn's "
        "transcript arrives, and challenging Gert on his own formal ethics standard: remind him without threat or blackmail that "
        "rushed backroom verdicts are exactly what cost committees their credibility, so whatever lands at six tomorrow deserves "
        "a documented formal hearing with Miriam's full consent rather than a midnight summary expulsion."
    )
    s10 = "\n".join([
        "INT. PROF. GERT'S STUDY - NIGHT",
        "",
        "Gert's hand halts half an inch above the brass pull-chain of his green banker's lamp. His dark raincoat is already buttoned to the collar, leather briefcase resting beside his wool umbrella. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={"location": "prof_gert_study"},
            cause="Konrad reaches Gert's study with one minute to spare and discloses Brunner's retirement plus the Basel override",
        ),
        "",
        "PROF. GERT",
        "One minute before ten, Mr. Lindner. And you actually knew Dr. Brunner retired in January. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=50,
            changes={
                "emotional": "quiet_checkmate_courtesy -> arrested_professional_respect",
                "knowledge_gained": "konrad_voluntarily_disclosed_brunner_retirement_and_dr_keller_basel_override",
            },
            cause="Konrad breaks the Brunner snare voluntarily and puts the Basel override on the desk before 06:00 UTC",
        ),
        "Sit down? No, stand if you prefer. My wife is already convinced I skidded off Route 100.",
        "I have chaired ethics panels for nineteen years, and men who falsify visiting credentials do not knock at nine fifty-nine to hand me the missing chair's retirement date.",
        "They wait until morning and claim a clerical error. So let us speak like two adults who dislike wasting ink.",
        "",
        "Gert sets his briefcase back flat on the blotter and taps one steady knuckle beside Konrad's manila dossier. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_mirror_of_2019",
            trigger_id="trg_mirror_of_2019",
            targets=["npc_prof_gert"],
            magnitude=75,
            changes={
                "name": "The Mirror of 2019",
                "activation_status": "active",
                "condition": "Whenever Prof. Gert reviews the 06:00 UTC Zurich registrar file or contemplates a summary dismissal of Konrad within sixteen hours, the institutional memory of his 2019 rushed-approval reprimand compels him to grant a formal documented review hearing with full written record and Miriam's explicit consent rather than backroom removal.",
                "exceptions": [
                    "Bypassed immediately if any graduate fellow files a formal written complaint alleging coercion or harm",
                    "Nullified if Dr. Helene Keller's Basel foundation refuses to authenticate Konrad's resignation memo",
                ],
                "hard_invariants": [
                    "Gert retains 100 percent of his institutional authority, skepticism, and accreditation rigor",
                    "Cannot be dissolved without an explicit breach of procedural honesty by Konrad",
                ],
                "intensity_driver": "Anchored in Gert's lifelong refusal to repeat a procedural shortcut",
                "cooldown_or_timer_hours": 16.0,
                "targets": ["npc_prof_gert"],
            },
            cause="Konrad appeals cleanly to formal due process, binding Gert's institutional pride to a documented review rather than summary dismissal",
        ),
        "",
        "PROF. GERT",
        "You mentioned rushed backroom verdicts costing committees their credibility. Careful where you step with broad maxims, Mr. Lindner, though I happen to agree with the principle.",
        "No summary expulsion at six in the morning. When Zurich's ledger unlocks, I will read every line, wire Dr. Helene Keller in Basel for authentication, and convene a formal documented review at nine sharp tomorrow morning.",
        "",
        "Quiet footsteps stop outside the open frosted door. Miriam steps into the warm frame, her leather field journal tucked firmly under her left arm, rain still darkening her shoulders. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "prof_gert_study_doorway",
                "emotional": "stunned_razor_focus -> deliberate_steady_alliance",
                "trust_in_konrad": "tested_hard_won_respect",
            },
            cause="Miriam follows Konrad upstairs on her own terms and backs formal due process without surrendering her private pages",
        ),
        "",
        "MIRIAM",
        "Make it nine sharp with a witness, Professor. If the ethics committee is reviewing whether visiting fellows treat graduate students like lab mice, the anthropologist in the room ought to sit at the table.",
        "I am not handing over unpublished field notes tonight, and I am not vouching for Zurich's paperwork either. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_honest_counterweight",
            trigger_id="trg_honest_counterweight",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "sovereign_refusal_of_coercion_or_blind_loyalty"},
            cause="Miriam asserts full independent judgment before both Gert and Konrad",
        ),
        "I am simply telling you on the record that nobody on this hill has coerced a single sentence out of me.",
        "",
        "Gert studies Miriam over his steel-rimmed spectacles, then glances briefly from her leather notebook back to Konrad. A dry, almost rueful line creases the corner of his mouth.",
        "",
        "PROF. GERT",
        "Nine o'clock sharp in the second-floor seminar room, then. Both of you may bring whatever signed records you consider relevant.",
        "Oh, and Miriam, since you are walking back down to North Hall anyway, do mention to Tobias that I sent a routine swipe-log request to campus IT five minutes ago regarding Friday afternoon's restricted faculty archive. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_archive_keycard",
            magnitude=50,
            changes={"functional_or_digital_state": "it_swipe_audit_requested_by_gert_at_2155"},
            cause="Gert reveals he already triggered the automated IT badge audit for Friday afternoon",
        ),
        "A damp cork coaster is an awfully loud way to tell a committee chair that someone forgot to sign the logbook. Goodnight, you two. Get some dry wool on before midnight.",
    ])

    b10 = {
        "turn_metadata": {
            "beat_id": 10,
            "scene_title": "One Minute to Ten",
            "location_id": "loc_prof_gert_study",
            "in_world_timestamp": "2026-10-16T21:59:00Z",
            "in_world_day_label": "Friday, Oct 16, 2026, 9:59 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 minutes",
            "calendar_check": "Advances monotonically +4m from 2026-10-16T21:55:00Z to 2026-10-16T21:59:00Z; Konrad and Miriam move from the slate balcony upstairs to Prof. Gert's study in the administration wing.",
            "why_cut_here": "Cuts on Gert's devastating parting shot: he already sent the IT swipe-log request five minutes ago, flipping the immediate crisis onto Tobias and Nora while securing the 9:00 AM formal review.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants a formal documented review instead of a summary dawn expulsion from Gert; Gert wants institutional integrity and clean records from Konrad and Miriam.",
                    "what_if_they_fail": "Konrad is dismissed summarily at 06:00 UTC without a hearing; Gert risks another 2019-style procedural failure.",
                    "why_now": "It is 9:59 PM—sixty seconds before Gert locks up and heads home for the night.",
                },
                "value_charge_flip": "gert_snare: airtight_expulsion -> formal_9am_review_plus_it_audit_bomb",
                "active_opposition_and_clock": "06:00 UTC Saturday Zurich transcript unlock (8h 1m), 09:00 UTC Saturday formal review hearing (11h 1m), and IT's automated swipe-log email landing before dawn.",
                "someone_behaves_badly": "Prof. Gert casually drops the IT swipe-log bomb on Miriam as a parting courtesy while buttoning his raincoat, letting Tobias sweat all night.",
            },
            "core_problem": "Gert expects evasive academic spin from Konrad, yet voluntary disclosure backed by Miriam's fierce independence forces him to honor due process—while his own earlier IT request sets a second fire downstairs.",
            "pressure_and_dilemma": "Konrad wins a fair 9:00 AM hearing, yet the cost is immediate: Tobias's clearance badge is now officially under IT audit before sunrise.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam watches Konrad handle institutional authority with zero bluster, keeping her curiosity focused on who he really is offstage.",
                },
                {
                    "trigger_id": "trg_honest_counterweight",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Governs Miriam's exact stance in the doorway: she refuses to surrender her raw pages to Gert yet refuses to shield Konrad blindly.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora is absent downstairs checking her laptop notes; pride continues driving her independent contingency plan.",
                },
                {
                    "trigger_id": "trg_velvet_mirror_cadence",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains suppressed; absent from this room.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "active_latent",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Tobias downstairs is still bound to equal evidence and unaware Gert already queried IT.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "firing",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "Newly planted 16h procedural integrity trigger; binds Gert to a formal 9:00 AM documented review rather than summary removal.",
                },
            ],
            "who_knows_what": {
                "npc_prof_gert": {
                    "knows": [
                        "Konrad voluntarily acknowledged Dr. Brunner's January 2025 retirement and Dr. Helene Keller's Basel override",
                        "Miriam insists on attending the 9:00 AM Saturday formal review and states she was not coerced",
                        "He already emailed campus IT at 9:55 PM for Friday afternoon's restricted-archive swipe log",
                    ],
                    "falsely_believes": [
                        "Tobias and Nora merely pulled an old fellowship ledger without touching his sealed 2019 reprimand",
                    ],
                    "hides": [
                        "His sharp private relief that Konrad appears far more principled than the 2019 visitor",
                    ],
                    "must_not_know": [
                        "That Tobias is holding printed copies of his 2019 reprimand right now",
                        "What Miriam wrote on her three suspect journal pages",
                    ],
                    "nested_tom": [
                        "Gert believes Konrad thinks the IT swipe query is just minor library housekeeping",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Konrad answered Gert without a single bluff or threat",
                        "Formal review is set for 9:00 AM Saturday",
                        "Gert already sent an IT swipe-log request five minutes ago regarding Friday afternoon's restricted archive",
                    ],
                    "falsely_believes": [
                        "Tobias still has until morning to sort out the swipe log cleanly",
                    ],
                    "hides": [
                        "The real reason she climbed the stairs behind Konrad instead of staying with Tobias",
                    ],
                    "must_not_know": [
                        "That Zurich's incoming chair attached a retaliatory memo to the 06:00 UTC verification file",
                    ],
                    "nested_tom": [
                        "Miriam believes Gert thinks she came upstairs out of student solidarity rather than personal reckoning",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Konrad went upstairs to face Gert before ten and Miriam followed shortly after",
                        "He has both archive sheets locked in his dorm desk",
                    ],
                    "falsely_believes": [
                        "Gert locked up at ten without noticing anything unusual about the archive card",
                    ],
                    "hides": [
                        "How much it stung watching Miriam walk up the stairwell after Konrad without looking back",
                    ],
                    "must_not_know": [
                        "That Gert already requested the IT swipe log at 9:55 PM",
                    ],
                    "nested_tom": [
                        "Tobias believes Miriam thinks he is overreacting about the badge audit",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Konrad mentioned a Zurich commercial behavioral-compliance contract",
                        "She left the lounge for her dorm room to cross-check her Econometrica referee files",
                    ],
                    "falsely_believes": [
                        "Gert has no idea which restricted cabinet was opened at 4 PM",
                    ],
                    "hides": [
                        "Her mounting suspicion that her anonymous Econometrica reviewer is tied to Zurich's behavioral-compliance syndicate",
                    ],
                    "must_not_know": [
                        "That Gert already requested Friday's IT swipe log and scheduled a 9:00 AM formal review",
                    ],
                    "nested_tom": [
                        "Nora believes Tobias thinks she is hiding in her room panicking over the badge",
                    ],
                },
            },
            "cause_and_effect": "Konrad knocks at 9:59 PM and breaks the Brunner trap honestly while Miriam backs formal due process -> Because of that, Gert commits to a formal 9:00 AM review under the Mirror of 2019 instead of summary expulsion, yet reveals he already requested IT's swipe log for Friday afternoon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Explodes in indignation or caves immediately upon hearing a vague hint about 2019.",
                    "original_chosen_reaction": "Respects the candor, locks in a strict 9:00 AM formal hearing with Basel authentication, and calmly drops the IT swipe-log grenade on his way out.",
                    "new_light_reframe": "Elevates Gert into a formidable institutional counterweight who plays fair and still draws blood.",
                    "voice_fingerprint_check": "Dry New England restraint ('dislike wasting ink', 'damp cork coaster is an awfully loud way').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Defends Konrad unconditionally like a smitten sidekick.",
                    "original_chosen_reaction": "Draws a crisp boundary refusing both Gert's pressure and blind vouching, insisting on a seat at the table as an autonomous scholar.",
                    "new_light_reframe": "Proves her intimacy with Konrad makes her sharper, not compliant.",
                    "voice_fingerprint_check": "Grounded academic spine ('treat graduate students like lab mice', 'not vouching for Zurich's paperwork either').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet shock at seeing Miriam choose to step into Gert's doorway without a single nudge or cue.",
                    "whole_life_pressure": "His wet coat collar is dripping onto his shirt neck.",
                    "sensory_perceptions": {
                        "sight": "Green glass lamp shade casting emerald glare across Gert's manila dossier; Miriam framed in the doorway with her leather notebook tucked tight.",
                        "hearing": "Heavy wall clock ticking to ten; distant wind rattling the sash.",
                        "touch_and_kinesthetics": "Warm radiator heat drying the damp wool along his sleeves.",
                        "smell": "Old mahogany polish, wet wool, peppermint tea.",
                        "taste": "Clean dry indoor air.",
                    },
                    "triggered_memories": ["Standing before Zurich's faculty board in February with no one in the doorway behind him."],
                    "emotions": {"surface_emotion": "composed directness", "hidden_underlying_emotion": "unexpected gratitude sharpened by the IT audit blow"},
                    "needs": ["Warn Tobias or assess the damage", "Face Miriam honestly once they leave the admin wing"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "The Mirror of 2019 anchors his pride in strict formal process, blocking any impulse toward a hasty midnight dismissal.",
                    "whole_life_pressure": "Lower-back ache from standing too long and Ruth waiting up by the stove.",
                    "sensory_perceptions": {
                        "sight": "Konrad's steady posture; Miriam's firm hand across her leather journal.",
                        "hearing": "The chapel bell striking ten slow strokes across the ridge.",
                        "touch_and_kinesthetics": "Cool leather briefcase handle in his left grip.",
                        "smell": "Rainwater brought in off two wool coats.",
                        "taste": "Faint dry peppermint.",
                    },
                    "triggered_memories": ["Signing the 2019 censure response and swearing never to run an informal corridor trial again."],
                    "emotions": {"surface_emotion": "dry institutional courtesy", "hidden_underlying_emotion": "begrudging respect mixed with vigilance over the archive card"},
                    "needs": ["Verify Dr. Helene Keller's Basel signature", "Drive safely down Route 100 before frost"],
                    "intentions": "Lock the study door, wait for 06:00 UTC Zurich data, and convene the 9:00 AM review.",
                    "internal_monologue": "Well. Either Mr. Lindner has the finest nerve I have seen in a decade, or he is telling the plain truth. Nine o'clock tomorrow will sort out which, and IT will tell me what Nora was really doing in my archive.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Honest Counterweight holds steady: choosing to climb these stairs felt completely self-authored, zero fog, zero parlor hook.",
                    "whole_life_pressure": "Her damp left boot sole squeaked on every marble riser up the stairwell.",
                    "sensory_perceptions": {
                        "sight": "Gert's briefcase settling onto the blotter; Konrad's shoulders visibly unguarded under the green desk lamp.",
                        "hearing": "Gert casually dropping the five-minute-old IT swipe-log request.",
                        "touch_and_kinesthetics": "Stiff leather spine of her journal against her ribs; cold rain chilling her coat sleeves.",
                        "smell": "Cedar desk varnish and wet wool.",
                        "taste": "Faint lingering bitterness from evening coffee.",
                    },
                    "triggered_memories": ["Standing up in an undergrad department meeting to demand a colleague's hearing be put on written minutes."],
                    "emotions": {"surface_emotion": "calm scholarly steel", "hidden_underlying_emotion": "electric clarity about wanting Konrad in her attic room tonight without games"},
                    "needs": ["Get out of the administration wing", "Settle the unfinished compact with Konrad in private before dawn"],
                    "intentions": "Walk back across the wet yard with Konrad and bring him upstairs to her North Hall study.",
                    "internal_monologue": "He did not bluff once. Not about Brunner, not about Basel, not about 2019. And now Tobias's badge is already in IT's queue. Before sunrise blows this whole ridge open, I am getting one completely unmasked hour with Konrad Lindner.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Procedural Scales Bind keeps him methodically reviewing archive policy rather than acting on panic.",
                    "whole_life_pressure": "Missed a second call from his sister about their father's Vermont land-tax envelope.",
                    "sensory_perceptions": {
                        "sight": "Yellow desk lamp illuminating the fellowship handbook's archive access clause.",
                        "hearing": "Rain drumming hard on North Hall's slate sill.",
                        "touch_and_kinesthetics": "Cold fingertips resting on the folded archive sheets locked inside his desk drawer.",
                        "smell": "Old wool rug and radiator iron.",
                        "taste": "Plain tap water.",
                    },
                    "triggered_memories": ["Reading statute footnotes at midnight during 1L year."],
                    "emotions": {"surface_emotion": "methodical focus", "hidden_underlying_emotion": "stubborn ache watching the stairwell stay empty"},
                    "needs": ["Confirm exact penalty tiers for lending a restricted keycard"],
                    "intentions": "Check his university inbox before sleep and wait for Miriam's knock.",
                    "internal_monologue": "Section four says unauthorized keycard transfer draws formal probation unless the folder is sealed. I will wait up until eleven in case Miriam comes back with news from Gert.",
                    "offscreen_activity": "Tobias locks both archive printouts in his North Hall desk drawer, reads the fellowship archive-conduct handbook, and checks his inbox without seeing any IT notice yet.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Rival Prestige Escalator collides with real career alarm as she searches her Econometrica correspondence.",
                    "whole_life_pressure": "Two hours until her Econometrica revision upload closes.",
                    "sensory_perceptions": {
                        "sight": "Bright laptop screen showing PDF metadata on an anonymous Econometrica referee attachment.",
                        "hearing": "Cooling fan whirring on her desk.",
                        "touch_and_kinesthetics": "Cold heels tucked under her desk chair.",
                        "smell": "Sharp mint lip balm and dry radiator heat.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["A Zurich visiting seminar speaker last spring whose footnote style matched her anonymous referee report word for word."],
                    "emotions": {"surface_emotion": "razor concentration", "hidden_underlying_emotion": "cold shock as a pattern snaps into view"},
                    "needs": ["Verify the metadata author tag on her Econometrica referee PDF"],
                    "intentions": "Inspect the PDF properties and cross-check the Zurich chair's consulting partners.",
                    "internal_monologue": "There it is. Author tag 'M. Lindqvist, Zurich Behavioral Advisory.' The same compliance syndicate Konrad walked away from is sitting on my Econometrica panel.",
                    "offscreen_activity": "Nora opens the raw PDF metadata of her harsh Econometrica referee report, uncovers Dr. Martin Lindqvist's Zurich Behavioral Advisory tag, and prints two cross-reference sheets from Miriam's seminar bibliography.",
                },
            ],
        },
        "screenplay_beat": {"script": s10},
        "player_handoff": {
            "active_dilemma": "You secured a formal 9:00 AM Saturday review instead of dawn expulsion, Miriam stepped into the doorway beside you on her own terms, and Gert revealed he already requested IT's Friday archive swipe log.",
            "prompt": "After Gert locks up and heads down the mountain, what do you do with Miriam on the walk back to North Hall?",
        },
    }
    beats.append((p10, b10))

    # =========================================================================
    # BEAT 11: Fri Oct 16, 2026 - 10:28 PM | Miriam's Attic Study | "The Quiet After Ten"
    # INTIMACY BEAT #1: 50% NON-GRAPHIC LITERARY SENSUAL SUBTEXT
    # =========================================================================
    p11 = (
        "After Gert's headlights disappear down the foggy switchbacks and we leave a concise warning note under Tobias's dorm "
        "door about the IT swipe query, I accept Miriam's quiet gesture up the narrow attic stairs to her study in North Hall. "
        "Inside, I hang my wet coat by the door, keep zero distance tricks and zero unfinished sentences, and ask her plainly "
        "why she climbed up to Gert's study behind me at nine fifty-nine when she could have let him finish me cleanly, and "
        "whether she still wants to keep or burn her three suspect journal pages before sunrise."
    )
    s11 = "\n".join([
        "INT. MIRIAM'S ATTIC STUDY, NORTH HALL - NIGHT",
        "",
        "Rain drums steady against the pitched eaves. A single brass desk lamp pools warm honey light over stacked ethnographies and a steaming enamel kettle. Miriam hangs her damp wool coat over a wooden chair and kicks off her squeaking boots by the rug. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_miriam_study",
            magnitude=25,
            changes={
                "lighting": "warm_single_brass_desk_lamp_under_rain_eaves",
                "atmosphere": "hushed_unmasked_adult_intimacy",
            },
            cause="Konrad and Miriam withdraw from institutional politics into her quiet attic study",
        ),
        "",
        "MIRIAM",
        "You slipped that note under Tobias's door without signing it with a flourish or knocking to collect gratitude. That is twice in one evening you failed to audition for applause. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={"location": "miriam_attic_study", "emotional": "unguarded_human_reckoning -> present_vulnerable_focus"},
            cause="Steps into Miriam's private space without tactical cues",
        ),
        "As for why I climbed those stairs at nine fifty-nine, do not flatter yourself into thinking it was charity.",
        "I have watched tenured committees ruin blunt people while praising smooth ones for six years. If Gert was going to put you on trial, I wanted the real record in the room, not his 2019 nerves.",
        "",
        "She sets her leather field journal flat beneath the brass lamp, unfastens the clasp, and turns straight to three densely inked pages. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_field_journal",
            magnitude=25,
            changes={"spatial_location": "miriam_attic_desk_open_to_suspect_pages", "physical_condition": "unclasped_shared_voluntarily"},
            cause="Miriam opens her three private anomaly pages in front of Konrad by choice",
        ),
        "",
        "MIRIAM",
        "And no, I am not burning these. Look at the bottom margin of Tuesday night. Read what I actually wrote before you ever brought Sumatran coffee into the library.",
        "I wrote that every polite conversation on this ridge feels like moving painted cardboard around a stage, and that for twenty minutes beside a pantry sink someone finally spoke to me as if my mind could carry real weight.",
        "Then I spent forty-eight hours trying to decide whether that clarity belonged to me or to your Swiss parlor tricks. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_honest_counterweight",
            trigger_id="trg_honest_counterweight",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "transformed_into_chosen_intimate_candor"},
            cause="Miriam confronts the boundary between engineered pull and authentic chosen presence",
        ),
        "",
        "Miriam closes the leather cover gently without latching it. She steps around the corner of the oak desk until she stands close enough that the wool of her dark sweater brushes his dry shirt cuff. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "miriam_attic_study",
                "emotional": "deliberate_steady_alliance -> charged_unmasked_desire",
                "trust_in_konrad": "deep_consensual_reckoning",
            },
            cause="Closes the physical distance voluntarily with full lucidity",
        ),
        "",
        "MIRIAM",
        "Here is what makes tonight dangerous for you, Konrad, not Professor Gert and not Zurich's six o'clock ledger.",
        "Winning small bets makes people like Nora feel clever for five minutes and hollow by midnight. Chasing control is just a faster way to stay alone in a crowded room.",
        "I am twenty-five years old, completely awake, and nobody tapped a teacup to bring me across this rug.",
        "",
        "Her fingers catch the dry wool edge of his collar lightly, pulling him half a step inward until her gaze holds his without blinking, voice dropping to a warm quiet gravel under the rain.",
        "",
        "MIRIAM",
        "So tell me before I click that brass lamp off: are you still looking for someone you can steer, or are you willing to stay in a room where you do not hold the wheel at all?",
        "",
        "Her free hand rests squarely over the brass lamp switch beside the open journal, waiting on his answer.",
    ])

    b11 = {
        "turn_metadata": {
            "beat_id": 11,
            "scene_title": "The Quiet After Ten",
            "location_id": "loc_miriam_study",
            "in_world_timestamp": "2026-10-16T22:28:00Z",
            "in_world_day_label": "Friday, Oct 16, 2026, 10:28 PM",
        },
        "author_simulation": {
            "time_step_duration": "29 minutes",
            "calendar_check": "Advances monotonically +29m from 2026-10-16T21:59:00Z to 2026-10-16T22:28:00Z; Gert departed down Route 100, note slipped under Tobias's door, Konrad and Miriam now inside Miriam's North Hall attic study.",
            "why_cut_here": "Cuts at the exact threshold of consenting adult intimacy—non-graphic literary sensual subtext peaking as Miriam's hand rests on the brass lamp switch, handing Konrad the choice to cross cleanly into fade-to-black.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants an unmasked human surrender of control from Konrad before letting him into her night.",
                    "what_if_they_fail": "If Konrad retreats into poise or evasion, the fragile authenticity between them collapses back into a game.",
                    "why_now": "Gert is gone until 06:00 UTC and for the first time since Tuesday nobody else is in earshot.",
                },
                "value_charge_flip": "intimacy: defensive_sparring -> unmasked_mutual_threshold",
                "active_opposition_and_clock": "06:00 UTC Saturday Zurich registrar transcript unlock (7h 32m remaining) and Tobias's imminent discovery of the IT swipe-log note downstairs.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Konrad built his survival around staying two steps ahead of every room, yet authentic desire with Miriam requires stepping into the dark without steering.",
            "pressure_and_dilemma": "Accepting Miriam on equal ground means risking real emotional stakes seven hours before a Zurich file could dismantle his fellowship.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "suppressed_by_context",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Zero riddles or withheld cues in the attic room quiet the curiosity loop so Miriam's conscious adult choice leads.",
                },
                {
                    "trigger_id": "trg_honest_counterweight",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Reaches its fullest depth: Miriam names the hollowness of control aloud and demands real presence before clicking the lamp off.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora is absent in her dorm compiling the Lindqvist Zurich metadata.",
                },
                {
                    "trigger_id": "trg_velvet_mirror_cadence",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains suppressed; absent from scene.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "active_latent",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Tobias is one floor below, about to notice the slipped warning note.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "active_latent",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "Prof. Gert is driving home down Route 100 committed to the 9:00 AM formal review.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Konrad left a clean unsigned warning note for Tobias without grandstanding",
                        "She voluntarily showed Konrad the core truth inside her three suspect pages",
                        "Dawn brings both the 06:00 UTC Zurich file and the 9:00 AM formal review",
                    ],
                    "falsely_believes": [
                        "Zurich's 06:00 UTC ledger will simply confirm Dr. Brunner's retirement and Konrad's voluntary resignation",
                    ],
                    "hides": [
                        "How long it has been since she wanted anyone close enough to risk her composure",
                    ],
                    "must_not_know": [
                        "That Zurich's incoming chair attached a hostile disciplinary note to the morning ledger",
                        "That Nora discovered Dr. Martin Lindqvist's metadata tag on her referee PDF",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad thinks she is still grading him on an ethnographic rubric",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "He just spotted a folded slip of paper pushed under his North Hall door warning him Gert requested Friday's IT swipe log",
                    ],
                    "falsely_believes": [
                        "Miriam went straight to her room alone to sleep",
                    ],
                    "hides": [
                        "His rising panic as he refreshes his university email for an automated IT alert",
                    ],
                    "must_not_know": [
                        "That Konrad is currently upstairs in Miriam's attic study",
                    ],
                    "nested_tom": [
                        "Tobias believes Nora thinks she is safe until Monday",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Dr. Martin Lindqvist's Zurich Behavioral Advisory tag sits inside her harsh Econometrica referee report",
                        "She printed two cross-reference sheets from Miriam's bibliography to check grant overlap",
                    ],
                    "falsely_believes": [
                        "Konrad is spending the night drafting a legal defense alone in his room",
                    ],
                    "hides": [
                        "Her growing suspicion that she needs to confront Prof. Gert early Saturday morning with the Lindqvist conflict",
                    ],
                    "must_not_know": [
                        "That Gert already triggered an automated IT swipe audit on Friday afternoon's archive",
                    ],
                    "nested_tom": [
                        "Nora believes Konrad thinks she is still nursing bruised vanity over Tobias's badge",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "He made it safely down Route 100 in the fog and emailed Dr. Helene Keller's Basel office requesting authentication before 9:00 AM",
                    ],
                    "falsely_believes": [
                        "The campus is quiet for the night until 06:00 UTC",
                    ],
                    "hides": [
                        "His genuine fatigue and hope that Konrad's explanation holds water tomorrow",
                    ],
                    "must_not_know": [
                        "That his 2019 reprimand is locked in Tobias's desk drawer",
                    ],
                    "nested_tom": [
                        "Gert believes Miriam thinks he is merely defending institutional turf",
                    ],
                },
            },
            "cause_and_effect": "Konrad warns Tobias quietly and follows Miriam up to her attic study without stagecraft -> Because of that, Miriam opens her private journal voluntarily and offers unmasked adult intimacy on the condition that Konrad relinquishes control.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Melts silently into Konrad's arms with breathless cliché romance prose.",
                    "original_chosen_reaction": "Reads her own candid margin note aloud, contrasts hollow winning against real presence, catches his collar lightly, and makes mutual loss of control an explicit adult terms-of-entry question.",
                    "new_light_reframe": "Turns sensual intimacy into the thematic crucible of the entire story: mastery versus genuine connection.",
                    "voice_fingerprint_check": "Unsparing adult clarity ('moving painted cardboard around a stage', 'nobody tapped a teacup to bring me across this rug').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Every habit of tactical detachment falls away under the quiet heat of being met at equal voltage.",
                    "whole_life_pressure": "Seven and a half hours until Zurich's automated mail tests everything he left behind.",
                    "sensory_perceptions": {
                        "sight": "Amber glow under the brass shade; dark rain-darkened stray strands by Miriam's temple; her steady fingers resting on his collar edge.",
                        "hearing": "Steady rain drumming across the attic slate; low hiss of the cooling enamel kettle.",
                        "touch_and_kinesthetics": "Warmth of her wool sweater brushing his sleeve; crisp pull of her fingers against his collar.",
                        "smell": "Rain-washed wool, old paper glue, faint cedar from the eaves.",
                        "taste": "Clean warm indoor air.",
                    },
                    "triggered_memories": ["Realizing in February that winning an argument in a seminar room never once made the walk home feel less hollow."],
                    "emotions": {"surface_emotion": "quiet unguarded stillness", "hidden_underlying_emotion": "startling relief at dropping every calculation"},
                    "needs": ["Answer Miriam's threshold question honestly without a single trick"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Honest Counterweight aligns completely with her own chosen appetite; zero compulsion, full agency.",
                    "whole_life_pressure": "Her damp boots are leaving a dark wet crescent on the braided rug beside the door.",
                    "sensory_perceptions": {
                        "sight": "Konrad's unguarded face inches from hers in warm lamplight; the brass switch under her right fingertips.",
                        "hearing": "Rain rushing down the gutter spout outside the dormer.",
                        "touch_and_kinesthetics": "Dry linen and wool warmth beneath her fingertips at his collar; radiator heat humming behind her calves.",
                        "smell": "Wet pine, warm lamp brass, dark Sumatran faint on his coat by the door.",
                        "taste": "Warm mint fading cleanly.",
                    },
                    "triggered_memories": ["Sitting on a Maine porch at twenty-one realizing she preferred one real confrontation over ten polite dinners."],
                    "emotions": {"surface_emotion": "steady warm daring", "hidden_underlying_emotion": "rare unguarded hunger to be fully present without keeping score"},
                    "needs": ["Know Konrad is choosing this room without steering it", "Click off the lamp on equal footing"],
                    "intentions": "Wait for Konrad's honest answer and switch off the brass lamp.",
                    "internal_monologue": "No cadence, no double-tap, no smug chess match. Just rain on the roof and a man who finally stopped hiding behind his own cleverness. Say yes without a trick, Konrad, and let the room go dark.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Procedural Scales Bind steadies him even as the IT warning hits hard.",
                    "whole_life_pressure": "Needs six hours of sleep before his Saturday morning constitutional-law draft.",
                    "sensory_perceptions": {
                        "sight": "A crisp folded sheet slid halfway across his oak threshold under the hall bulb.",
                        "hearing": "Floorboards creaking softly from the attic corridor overhead.",
                        "touch_and_kinesthetics": "Cool paper edge between thumb and forefinger.",
                        "smell": "Floor wax and damp hall plaster.",
                        "taste": "Dry tap water.",
                    },
                    "triggered_memories": ["Checking his bar-exam ethics checklist line by line."],
                    "emotions": {"surface_emotion": "grim alertness", "hidden_underlying_emotion": "frustrated anger at Nora for putting his clearance in the line of fire"},
                    "needs": ["Stay awake for any early IT notification", "Confront Nora at dawn"],
                    "intentions": "Set his phone volume high on his desk and wait for the automated campus IT log.",
                    "internal_monologue": "Gert already pulled the Friday swipe log at nine fifty-five. At least Konrad had the decency to slip the warning under my door instead of letting me walk in blind.",
                    "offscreen_activity": "Tobias picks up Konrad's unsigned warning note from under his dorm door, switches his university email alerts to audible, and prepares to catch Nora first thing at dawn.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Pride giving way to sharp strategic focus over the Lindqvist syndicate discovery.",
                    "whole_life_pressure": "Uploads her revised Econometrica appendix with ninety minutes to spare.",
                    "sensory_perceptions": {
                        "sight": "Green upload-confirmed banner on her browser beside two printed bibliography cross-reference sheets.",
                        "hearing": "Rain tapping steadily on her window glass.",
                        "touch_and_kinesthetics": "Stiff neck from hunching over PDF headers.",
                        "smell": "Cold room air and faint coffee grounds.",
                        "taste": "Dry chamomile.",
                    },
                    "triggered_memories": ["Realizing her mentor warned her never to trust consulting money hiding behind anonymous peer review."],
                    "emotions": {"surface_emotion": "cool determination", "hidden_underlying_emotion": "quiet hollow ache remembering Konrad's question about feeling empty after winning"},
                    "needs": ["Intercept Prof. Gert early Saturday morning with the Lindqvist conflict before anyone frames her as a mere petty thief"],
                    "intentions": "Set a 5:30 AM alarm to walk up to the administration portico before morning faculty hours.",
                    "internal_monologue": "Econometrica is uploaded. Now I sleep five hours, walk up to the portico before seven, and see whether Gert realizes whose Zurich consulting cartel is trying to bury Konrad.",
                    "offscreen_activity": "Nora uploads her Econometrica revision, packs her printed Lindqvist metadata and bibliography cross-references into a weatherproof folio, and sets her alarm for 5:30 AM.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Mirror of 2019 keeps his inquiry scrupulously documented.",
                    "whole_life_pressure": "Ruth handed him a mug of warm cider and told him to stay off email until morning.",
                    "sensory_perceptions": {
                        "sight": "Sent-mail confirmation to Dr. Helene Keller's Basel office on his home laptop.",
                        "hearing": "Kitchen kettle humming downstairs.",
                        "touch_and_kinesthetics": "Warm knit cardigan over dry shoulders.",
                        "smell": "Spiced cider and hearth oak.",
                        "taste": "Warm tart apple.",
                    },
                    "triggered_memories": ["Driving home in October fog the night his 2019 board censure came down."],
                    "emotions": {"surface_emotion": "quiet domestic tiredness", "hidden_underlying_emotion": "wary curiosity about what Zurich's six o'clock ledger will actually say"},
                    "needs": ["Sleep until 5:50 AM and read the automated Zurich verification cleanly"],
                    "intentions": "Close his home laptop and wake early for the 06:00 UTC registrar unlock.",
                    "internal_monologue": "Sent the Basel query. Whatever Zurich sends at six, we handle it in daylight with written minutes.",
                    "offscreen_activity": "Prof. Gert arrives safely home, sends a formal authentication query to Dr. Helene Keller's Basel office, and turns in for the night ahead of the 06:00 UTC unlock.",
                },
            ],
        },
        "screenplay_beat": {"script": s11},
        "player_handoff": {
            "active_dilemma": "Miriam's fingers rest on your collar and on the brass lamp switch, offering unmasked adult intimacy if you are willing to drop control completely before dawn's Zurich ledger lands.",
            "prompt": "How do you answer Miriam, and do you let the night skip forward to the 06:00 UTC Zurich unlock?",
        },
    }
    beats.append((p11, b11))

    # =========================================================================
    # BEAT 12: Sat Oct 17, 2026 - 6:15 AM | Miriam's Attic Study | "Fifteen Minutes Past Zurich"
    # STRATEGIC TIME-SKIP (+7h 47m past 06:00 UTC) + INTIMACY BEAT #2: CRISP HBO FADE-TO-BLACK
    # =========================================================================
    p12 = (
        "I tell Miriam plainly that I have zero interest in holding the wheel tonight, meet her honesty without a single cue "
        "or protective mask as the brass lamp clicks off, and skip ahead seven hours and forty-seven minutes across the dark "
        "mountain night straight past Saturday's 06:00 UTC Zurich registrar unlock to 6:15 AM, waking to grey dawn rain against "
        "the attic eaves to see what landed from Zurich and what changed between us."
    )
    s12 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. MIRIAM'S ATTIC STUDY, NORTH HALL - DAWN",
        "",
        "Grey October light filters across wet eaves. Two ceramic mugs steam beside the unclasped leather journal. Miriam sits curled on the radiator ledge in an oversized charcoal cardigan with rolled-up wool sleeves, watching fog peel off the valley pines. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_miriam_study",
            magnitude=25,
            changes={
                "lighting": "pale_grey_saturday_dawn_through_rain_eaves",
                "atmosphere": "quiet_grounded_morning_after_intimacy",
            },
            cause="Crisp fade-to-black skips 7h 47m past 06:00 UTC into Saturday morning aftermath",
        ),
        "",
        "MIRIAM",
        "Six fifteen. You slept like a man who forgot how to check his watch, which I am choosing to classify as statistically improbable.",
        "And since we have a rule about saying the blunt things out loud before coffee wears off, here is my morning field note.",
        "Five minutes after the lamp clicked off, and six hours after that, the room did not feel empty once. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "emotional": "charged_unmasked_desire -> luminous_grounded_candor",
                "trust_in_konrad": "earned_mutual_devotion_without_blindness",
                "cognitive_beliefs": "confirms_attraction_is_authentic_chosen_meaning_not_engineered_appetite",
            },
            cause="Morning-after clarity confirms real unmanipulated connection rather than hollow control",
        ),
        "Which is frankly terrible for my academic cynicism, Konrad. Drink your tea before it turns lukewarm.",
        "",
        "She reaches down from the sill, presses her warm knuckles briefly along his forearm without rushing, then freezes as her phone chimes twice on the oak desk.",
        "",
        "Miriam lifts the phone, unlocks the screen, and her relaxed shoulders snap straight into sharp daylight focus. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "luminous_grounded_candor -> sharp_crisis_alertness",
                "knowledge_gained": "zurich_0600_ledger_confirmed_brunner_retirement_but_attached_hostile_chair_memo",
            },
            cause="Reads Prof. Gert's 06:07 UTC formal hearing docket and Tobias's 06:11 AM foyer text",
        ),
        "",
        "MIRIAM",
        "Well. So much for a slow Saturday morning. Two messages, four minutes apart.",
        "First is Professor Gert's formal nine o'clock review docket, timestamped six-oh-seven. Zurich's automated ledger confirmed Dr. Brunner retired in January, exactly like you said.",
        "Here is the teeth-baring part. Zurich's incoming chair attached a sealed disciplinary addendum accusing you of unauthorized protocol disruption and breach of research confidentiality right before your February resignation. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_zurich_dossier",
            magnitude=75,
            changes={
                "spatial_location": "prof_gert_digital_docket_0607_utc",
                "functional_or_digital_state": "brunner_retirement_confirmed_plus_hostile_zurich_chair_disciplinary_addendum",
            },
            cause="06:00 UTC automated Zurich transcript arrives with a retaliatory chair addendum attached",
        ),
        "Gert wrote that he is keeping the nine o'clock hearing strictly formal and waiting on Basel's reply before drawing conclusions. Whatever you said to that old man at nine fifty-nine actually held.",
        "",
        "She scrolls once with her thumb, and a dry sharp line deepens between her brows.",
        "",
        "MIRIAM",
        "Second text is Tobias from four minutes ago. Campus IT sent an automated overnight audit flag straight to his inbox at five-forty citing his badge on a sealed faculty cabinet.",
        "He is standing in the cold foyer downstairs right now with the printed email in his coat pocket.",
        "And Tobias says Nora's dorm door is wide open, her desk lamp is off, and she walked out toward the administration wing twenty minutes ago carrying printouts from my seminar bibliography. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "emotional": "present_vulnerable_focus -> razor_daylight_urgency",
                "knowledge_gained": "zurich_chair_filed_retaliatory_memo_and_nora_headed_to_admin_wing",
            },
            cause="Dawn crisis erupts simultaneously across Zurich, IT audit, and Nora's early departure",
        ),
        "Grab your boots, Konrad. We have two hours and forty-five minutes before nine, and Tobias looks ready to put someone through a drywall partition.",
    ])

    b12 = {
        "turn_metadata": {
            "beat_id": 12,
            "scene_title": "Fifteen Minutes Past Zurich",
            "location_id": "loc_miriam_study",
            "in_world_timestamp": "2026-10-17T06:15:00Z",
            "in_world_day_label": "Saturday, Oct 17, 2026, 6:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 47 minutes",
            "calendar_check": "Strategic time-skip +7h 47m across midnight from Friday 2026-10-16T22:28:00Z past Saturday 06:00 UTC Zurich unlock to Saturday 2026-10-17T06:15:00Z; spatial continuity in Miriam's attic study verified.",
            "why_cut_here": "Cuts cleanly after crisp HBO fade-to-black morning tenderness is shattered by the triple dawn detonation: Zurich's retaliatory chair memo, Tobias's 05:40 IT audit flag downstairs, and Nora marching toward the administration wing.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want to protect their newly earned honesty while containing three simultaneous morning fires before 9:00 AM.",
                    "what_if_they_fail": "Tobias detonates the coalition downstairs, Nora cuts a hostile deal with Gert, and Zurich's retaliatory memo sinks Konrad's fellowship.",
                    "why_now": "06:00 UTC just passed; Gert's formal 9:00 AM docket landed at 06:07 UTC, Tobias is waiting in the foyer right now, and Nora left twenty minutes ago.",
                },
                "value_charge_flip": "morning_peace: authentic_grounded_intimacy -> triple_front_crisis",
                "active_opposition_and_clock": "09:00 UTC formal Saturday ethics hearing (2 hours 45 minutes remaining) and Nora heading toward Prof. Gert's office early.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Konrad's honest night with Miriam proved real connection beats hollow control, yet the external world immediately retaliates with a hostile Zurich disciplinary addendum and a live archive audit.",
            "pressure_and_dilemma": "Konrad and Miriam must walk downstairs together into Tobias's crosshairs without lying about where they spent the night, then intercept Nora before she reaches Gert.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "8.33h / 12.0h ticking; Zurich's 'unauthorized protocol disruption' memo reignites Miriam's analytical need to read the real February Zurich dossier.",
                },
                {
                    "trigger_id": "trg_honest_counterweight",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "8.27h / 24.0h ticking; Miriam explicitly states the night left zero emptiness, turning the compact from suspicion into shared ground.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "8.33h / 24.0h ticking; Nora is already up the gravel path toward the administration portico.",
                },
                {
                    "trigger_id": "trg_velvet_mirror_cadence",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains suppressed from Beat 6; Nora's dawn move is driven by her Lindqvist discovery rather than the double-tap wager.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "active_latent",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "8.33h / 12.0h ticking; Tobias downstairs is furious over the 5:40 AM IT flag yet still bound to equal evidentiary standards.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "firing",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "8.27h / 16.0h ticking; explicitly holds at 06:07 UTC—even with Zurich's hostile addendum, Gert refuses summary expulsion and keeps the 9:00 AM formal hearing.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Brunner's retirement was verified at 06:00 UTC, but Zurich's incoming chair attached a disciplinary addendum alleging protocol disruption and breach of confidentiality",
                        "Prof. Gert kept the 9:00 AM review strictly formal pending Basel authentication",
                        "Campus IT sent Tobias an automated audit alert at 5:40 AM and Tobias is waiting downstairs",
                        "Nora walked toward the administration wing twenty minutes ago with sheets from Miriam's bibliography",
                    ],
                    "falsely_believes": [
                        "Nora might be walking up to trade Miriam's seminar bibliography for amnesty with Prof. Gert",
                    ],
                    "hides": [
                        "How fiercely protective she suddenly feels over the genuine clarity they found last night",
                    ],
                    "must_not_know": [
                        "That Nora is actually carrying Dr. Martin Lindqvist's Econometrica metadata tying Zurich's chair to a consulting conflict",
                    ],
                    "nested_tom": [
                        "Miriam believes Tobias thinks she slept through the IT alert upstairs alone",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Campus IT flagged his badge at 5:40 AM for accessing a sealed faculty archive folder at 4:00 PM Friday",
                        "Nora left her room before six carrying printed sheets referencing Miriam's seminar bibliography",
                    ],
                    "falsely_believes": [
                        "Nora went upstairs to pin the entire archive breach on him or trade Miriam's notes for immunity",
                    ],
                    "hides": [
                        "His dread that his law-fellowship record could carry a permanent ethics stain",
                    ],
                    "must_not_know": [
                        "That Konrad spent the night in Miriam's attic study",
                        "What Zurich's 06:00 UTC retaliatory memo says",
                    ],
                    "nested_tom": [
                        "Tobias believes Miriam thinks he is calmly asleep before Saturday classes",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "She is standing under the wet administration portico waiting for Prof. Gert's early arrival with Lindqvist's PDF metadata and bibliography cross-references",
                    ],
                    "falsely_believes": [
                        "She still has an hour before Tobias notices anything about the archive swipe log",
                    ],
                    "hides": [
                        "That waking up at 5:30 AM felt unexpectedly stark and lonely after chasing wins all week",
                    ],
                    "must_not_know": [
                        "That campus IT already sent Tobias an automated badge flag at 5:40 AM",
                        "That Zurich's chair already attached a retaliatory addendum at 06:00 UTC",
                    ],
                    "nested_tom": [
                        "Nora believes Tobias thinks she fled campus or hid in the library",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Zurich confirmed Dr. Brunner retired in January 2025 but attached a sharp disciplinary addendum from the incoming chair",
                        "Campus IT's automated overnight system flagged Tobias's keycard accessing the sealed 2019 ethics cabinet at 4:00 PM Friday",
                        "Dr. Helene Keller's Basel office sent an urgent reply promising personal authentication",
                    ],
                    "falsely_believes": [
                        "Tobias himself opened the 2019 reprimand cabinet out of misplaced loyalty to Konrad",
                    ],
                    "hides": [
                        "His cold anger upon seeing which exact sealed cabinet Tobias's badge opened at 4 PM",
                    ],
                    "must_not_know": [
                        "That Nora was the one holding Tobias's badge at 4 PM",
                        "That Nora is already waiting outside his wing with evidence of Lindqvist's conflict",
                    ],
                    "nested_tom": [
                        "Gert believes Konrad thinks the IT query only checks the outer archive door",
                    ],
                },
            },
            "cause_and_effect": "Konrad accepts Miriam's terms and the night skips past 06:00 UTC -> Because of that, Mirror of 2019 holds Gert to a formal 9:00 AM hearing despite Zurich's hostile addendum, while IT's 5:40 AM badge flag brings Tobias to the foyer and Nora's dawn departure triggers an immediate race.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gushes sentimentally over the night and then panics when the phone buzzes.",
                    "original_chosen_reaction": "Delivers her morning-after verdict as a wry, honest field note with zero hollowness, then pivots straight into tactical clarity the instant the docket lands.",
                    "new_light_reframe": "Proves HBO fade-to-black aftermath carries deeper emotional weight than explicit description ever could.",
                    "voice_fingerprint_check": "Dry ethnographic tenderness ('statistically improbable', 'terrible for my academic cynicism', 'teeth-baring part').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep unfamiliar calm from a genuinely unmasked night colliding sharply with Zurich's retaliatory ambush.",
                    "whole_life_pressure": "His Zurich resignation documentation is folded inside his briefcase downstairs in North Hall.",
                    "sensory_perceptions": {
                        "sight": "Grey valley fog curling past the dormer window; Miriam in charcoal knit perched on the radiator ledge holding her lit phone.",
                        "hearing": "Soft morning rain dripping off pine needles; double chime of Miriam's phone.",
                        "touch_and_kinesthetics": "Warm ceramic mug between his palms; brief steady press of Miriam's knuckles against his forearm.",
                        "smell": "Black tea steam, rain-cooled cedar, warm wool.",
                        "taste": "Clean brisk black tea.",
                    },
                    "triggered_memories": ["The incoming Zurich chair's cold smile in February saying quiet resignations rarely stay quiet."],
                    "emotions": {"surface_emotion": "steady morning clarity", "hidden_underlying_emotion": "protective resolve sharpened by real stakes"},
                    "needs": ["Face Tobias honestly in the foyer", "Intercept Nora before Gert arrives", "Bring the real Zurich refusal dossier into 9:00 AM"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Honest Counterweight resonates cleanly with genuine chosen intimacy; curiosity loop wakes sharply at Zurich's 'protocol disruption' accusation.",
                    "whole_life_pressure": "Has not brushed her hair yet and her bibliography file is still open on her desk.",
                    "sensory_perceptions": {
                        "sight": "Bright email docket glowing on her phone screen; pale grey light catching Konrad's dry shirt sleeve.",
                        "hearing": "Distant radiator hiss in North Hall pipes; faint footsteps down in the stairwell.",
                        "touch_and_kinesthetics": "Warm wool sleeves pushed up to her forearms; cold painted sill beneath her heels.",
                        "smell": "Steeped black tea and cool mountain fog.",
                        "taste": "Brisk bergamot.",
                    },
                    "triggered_memories": ["Waking up before dawn on an archival dig knowing a funding audit was waiting at breakfast."],
                    "emotions": {"surface_emotion": "crisp dry focus", "hidden_underlying_emotion": "quiet fierce gladness that she does not regret a single minute of last night"},
                    "needs": ["Get downstairs to Tobias before he explodes", "Find out why Nora took her seminar bibliography sheets up the hill"],
                    "intentions": "Pull on her boots and walk straight down to the North Hall foyer alongside Konrad.",
                    "internal_monologue": "Well, Zurich's chair bit back right on schedule. And Nora took my bibliography up the hill before sunrise. Whatever Tobias thinks when he sees us come down the attic stairs together, he is going to hear the truth straight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Procedural Scales Bind struggles against raw betrayal as he holds the printed IT alert.",
                    "whole_life_pressure": "Slept barely four hours and skipped breakfast.",
                    "sensory_perceptions": {
                        "sight": "Grey morning rain streaking the foyer transom glass; printed IT audit email creased in his grip.",
                        "hearing": "Stairwell footsteps overhead in North Hall.",
                        "touch_and_kinesthetics": "Cold flagstone biting through his boot soles.",
                        "smell": "Damp slate and old coat wool.",
                        "taste": "Stale dry morning mouth.",
                    },
                    "triggered_memories": ["Being warned by his dean that a single ethics footnote follows a law graduate into bar character review."],
                    "emotions": {"surface_emotion": "clipped rigid fury", "hidden_underlying_emotion": "fear for his legal future colliding with loyalty to Miriam"},
                    "needs": ["Get Miriam's eyes on the IT flag", "Stop Nora before she trades everyone else to Gert"],
                    "intentions": "Wait at the foot of the North Hall stairs for Miriam.",
                    "internal_monologue": "Five-forty AM from campus IT: sealed ethics cabinet, four PM Friday, my badge number. And Nora walked out the front door twenty minutes ago with Miriam's printouts. Where is Miriam?",
                    "offscreen_activity": "Tobias paces the cold stone foyer of North Hall holding the printed 5:40 AM IT audit notice, watching the staircase for Miriam.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Direct self-recognition is quietly building under the wet portico as the emptiness of status-chasing catches up with her.",
                    "whole_life_pressure": "Skipped coffee and forgot gloves in the 42-degree mountain mist.",
                    "sensory_perceptions": {
                        "sight": "Empty wet gravel turnaround outside the administration portico; dark pines shrouded in low mist.",
                        "hearing": "Water dripping off the stone arch; distant jay calling down the slope.",
                        "touch_and_kinesthetics": "Chilled fingers wrapped around her weatherproof folio.",
                        "smell": "Cold wet gravel and pine resin.",
                        "taste": "Cold damp fog.",
                    },
                    "triggered_memories": ["Konrad's flat voice asking whether winning small bets left the room empty five minutes later."],
                    "emotions": {"surface_emotion": "cool braced watchfulness", "hidden_underlying_emotion": "bleak exhaustion with her own scoreboard"},
                    "needs": ["Decide whether to hand the Lindqvist dossier to Gert alone or force Konrad to explain it first"],
                    "intentions": "Wait under the portico shelter until Gert's Volvo appears or someone intercepts her.",
                    "internal_monologue": "I am standing on wet stone at six in the morning with no coffee trying to outplay a Swiss consulting cartel. Five minutes after I got Tobias's badge yesterday, I felt nothing at all. Konrad was right about that part, damn him.",
                    "offscreen_activity": "Nora waits beneath the stone portico outside the administration wing clutching her Lindqvist PDF metadata and bibliography cross-references in the morning mist.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Mirror of 2019 holds firm even as seeing his own 2019 cabinet on the IT log sets his spine rigid.",
                    "whole_life_pressure": "Gulping black coffee in his kitchen while Ruth warns him the fog is still thick on the ridge.",
                    "sensory_perceptions": {
                        "sight": "Two printed pages on his kitchen island: Zurich's disciplinary addendum and campus IT's 4:00 PM badge log naming Tobias on the 2019 cabinet.",
                        "hearing": "Rain tapping his porch tin roof.",
                        "touch_and_kinesthetics": "Warm ceramic mug against his dry knuckles.",
                        "smell": "Toasted rye and dark coffee.",
                        "taste": "Bitter morning roast.",
                    },
                    "triggered_memories": ["The day in 2019 he locked that sealed reprimand drawer thinking it would stay closed until retirement."],
                    "emotions": {"surface_emotion": "grave formal composure", "hidden_underlying_emotion": "stinging betrayal that a law fellow opened his sealed reprimand"},
                    "needs": ["Reach his study early by 7:15 AM to read Dr. Helene Keller's incoming Basel cable before the 9:00 AM hearing"],
                    "intentions": "Finish his coffee, pack both files, and drive up the hill early.",
                    "internal_monologue": "Tobias's badge on my 2019 drawer at four o'clock yesterday. And Zurich's chair calling Konrad a security risk. Still, we put every page on the formal table at nine, not in the dark.",
                    "offscreen_activity": "Prof. Gert prints Zurich's retaliatory addendum and campus IT's swipe log naming Tobias on the 2019 cabinet, sends out the 06:07 UTC formal hearing docket, and prepares to drive up to campus early.",
                },
            ],
        },
        "screenplay_beat": {"script": s12},
        "player_handoff": {
            "active_dilemma": "Zurich's 06:00 UTC ledger confirmed Dr. Brunner's retirement yet attached a retaliatory disciplinary memo; Tobias is waiting in the North Hall foyer with a 5:40 AM IT badge flag; and Nora left twenty minutes ago toward the administration wing with Miriam's bibliography sheets.",
            "prompt": "How do you face Tobias in the foyer downstairs and handle Nora's head start?",
        },
    }
    beats.append((p12, b12))

    # =========================================================================
    # BEAT 13: Sat Oct 17, 2026 - 6:32 AM | North Hall Foyer | "The Swipe-Log Ultimatum"
    # =========================================================================
    p13 = (
        "I pull on my coat, collect my folded February Zurich resignation memo from my briefcase on the second-floor landing, "
        "and walk straight down the North Hall stairs beside Miriam into the cold stone foyer without hiding where we spent "
        "the night. Facing Tobias head-on, I read the Zurich chair's retaliatory addendum aloud word for word, acknowledge "
        "the IT audit notice openly, and hold him to last night's equal-evidence pact while asking exactly what Nora printed "
        "before she walked out toward the administration wing."
    )
    s13 = "\n".join([
        "INT. NORTH HALL FOYER - MORNING",
        "",
        "Grey rain streaks the tall transom glass above the heavy oak door. Tobias stands beside the cast-iron radiator in a wrinkled oxford shirt, the printed IT alert folded sharp between two fingers. His gaze tracks Konrad and Miriam stepping off the bottom stair together in yesterday's damp coats. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={"location": "north_hall_foyer"},
            cause="Konrad descends openly with Miriam to confront Tobias and inspect Nora's printer trail",
        ),
        "",
        "TOBIAS",
        "Six thirty-two in the morning, coming down from the attic stairs together in the same wool coats you wore at ten last night. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "north_hall_foyer",
                "emotional": "cold_trial_confrontation -> stung_bitter_defensiveness",
                "knowledge_gained": "saw_konrad_and_miriam_descend_from_attic_together_and_heard_zurich_retaliatory_memo",
            },
            cause="Realizes Konrad spent the night in Miriam's attic while his own badge drew an IT audit flag",
        ),
        "Congratulations, Konrad. My badge just triggered a five-forty automated audit on Professor Gert's sealed 2019 cabinet, Zurich's chair is calling you a confidentiality breach, and you still managed to keep the evening comfortable.",
        "",
        "Tobias slaps the printed campus IT email flat onto the oak radiator bench, his voice cutting hard enough to echo up the empty stairwell.",
        "",
        "MIRIAM",
        "Stop right there, Tobias. Do not stand in this hallway talking about where I slept as if I were a lost library volume someone forgot to check out. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "north_hall_foyer",
                "emotional": "sharp_crisis_alertness -> fierce_protective_clarity",
            },
            cause="Rebukes Tobias's possessive tone cleanly without retreating an inch",
        ),
        "I climbed those stairs at nine fifty-nine on my own two feet, I invited Konrad up to my study on my own terms, and he slid the warning under your door before eleven so you would not walk into this blind.",
        "If you want to be angry at someone for your keycard, look at the empty dorm room down the hall where Nora packed up before sunrise. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_honest_counterweight",
            trigger_id="trg_honest_counterweight",
            targets=["npc_miriam"],
            magnitude=25,
            changes={"activation_status": "firing", "intensity_level": "public_unashamed_ownership_of_choice"},
            cause="Miriam owns her chosen closeness aloud with zero evasiveness or guilt",
        ),
        "",
        "Tobias stares at the radiator bench for two quiet seconds, his knuckles loosening off the edge of the IT printout. He exhales sharply through his nose and pulls two curled printer waste sheets from his trouser pocket. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_procedural_mercy_bind",
            trigger_id="trg_procedural_mercy_bind",
            targets=["npc_tobias"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "checks_personal_jealousy_with_evidentiary_duty"},
            cause="Procedural Scales Bind stops Tobias from letting wounded pride derail fair evidentiary triage",
        ),
        "",
        "TOBIAS",
        "Fair enough, Miriam. That was out of line, and you are right. You are not mine to chaperone.",
        "Same evidentiary bar for everybody, just like we shook on last night. Even when I hate how the room looks.",
        "So look at what I pulled out of the dorm printer jam tray at six-oh-five when I saw Nora's light already dark.",
        "",
        "He spreads two crumpled toner-streaked test sheets beside the IT email. Highlighted citations from Miriam's rural-reciprocity bibliography sit directly beneath a blurred PDF header line.",
        "",
        "TOBIAS",
        "Page one is the grant-acknowledgment footer from your bibliography, Miriam. Page two is a metadata dump from an Econometrica referee file stamped 'M. Lindqvist, Zurich Behavioral Advisory.' "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_printer_waste_sheets",
            magnitude=50,
            changes={
                "ownership_possession": "npc_tobias_shared_on_foyer_bench",
                "spatial_location": "north_hall_foyer_radiator_bench",
                "functional_or_digital_state": "links_miriam_bibliography_to_m_lindqvist_zurich_behavioral_advisory",
            },
            cause="Tobias produces Nora's jammed printer sheets connecting Zurich Behavioral Advisory to Miriam's citations",
        ),
        "Nora walked out the front door at five fifty-five heading straight up the gravel drive toward the administration portico.",
        "If Professor Gert drives up early to read Basel's email before nine, she is going to catch him alone in ten minutes. So who is walking up that wet drive right now, and what on earth is Martin Lindqvist doing inside Miriam's footnotes?",
    ])

    b13 = {
        "turn_metadata": {
            "beat_id": 13,
            "scene_title": "The Swipe-Log Ultimatum",
            "location_id": "loc_north_hall_foyer",
            "in_world_timestamp": "2026-10-17T06:32:00Z",
            "in_world_day_label": "Saturday, Oct 17, 2026, 6:32 AM",
        },
        "author_simulation": {
            "time_step_duration": "17 minutes",
            "calendar_check": "Advances monotonically +17m from 2026-10-17T06:15:00Z to 2026-10-17T06:32:00Z; Konrad and Miriam descend from Miriam's attic study to North Hall's ground-floor foyer where Tobias waits.",
            "why_cut_here": "Cuts on Tobias laying down the printer-tray bombshell linking 'M. Lindqvist, Zurich Behavioral Advisory' to Miriam's bibliography while giving Konrad a ten-minute window to intercept Nora before Gert arrives.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants Tobias's cooperation and Nora's trail without hiding last night; Tobias wants honesty and legal clarity despite bruised loyalty.",
                    "what_if_they_fail": "Tobias fractures the coalition permanently or Nora meets Gert alone without Konrad's refusal dossier on the table.",
                    "why_now": "It is 6:32 AM, Nora has been up at the portico since 5:55 AM, and Prof. Gert drives up early before 7:15 AM.",
                },
                "value_charge_flip": "foyer_trust: brittle_resentment -> uneasy_tactical_alignment_plus_lindqvist_clue",
                "active_opposition_and_clock": "Prof. Gert's early campus arrival (~7:15 AM) and the 9:00 AM formal ethics hearing (2 hours 28 minutes remaining).",
                "someone_behaves_badly": "Tobias lashes out with bitter sarcasm at seeing Konrad and Miriam descend together at 6:32 AM while his own clearance burns.",
            },
            "core_problem": "Tobias's genuine care for Miriam collides painfully with seeing her choose Konrad openly, right as his own law-fellow badge faces an automated IT audit.",
            "pressure_and_dilemma": "Tobias wants to blame Konrad for every fire on the hill, yet his Procedural Scales Bind and Miriam's unashamed candor force him to share the Lindqvist printer sheets honestly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "8.62h / 12.0h ticking; seeing 'M. Lindqvist, Zurich Behavioral Advisory' next to her own bibliography snaps Miriam's curiosity onto Zurich's wider reach.",
                },
                {
                    "trigger_id": "trg_honest_counterweight",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "8.55h / 24.0h ticking; Miriam owns her adult choice publicly in front of Tobias without flinching or apologizing.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "8.62h / 24.0h ticking; Nora is waiting up at the administration portico.",
                },
                {
                    "trigger_id": "trg_velvet_mirror_cadence",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains suppressed from Beat 6; Nora absent from foyer.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "firing",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "8.62h / 12.0h ticking; pulls Tobias back from jealous sabotage so he honors the equal-evidence rule and hands over Nora's printer-tray evidence.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "active_latent",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "8.55h / 16.0h ticking; Prof. Gert is preparing to drive up Route 100 early.",
                },
            ],
            "who_knows_what": {
                "npc_tobias": {
                    "knows": [
                        "Konrad and Miriam spent the night upstairs on Miriam's unashamed terms",
                        "Zurich's incoming chair attached a retaliatory confidentiality addendum at 06:00 UTC",
                        "Campus IT flagged his badge at 5:40 AM on Gert's sealed 2019 cabinet",
                        "Nora printed Miriam's bibliography footer alongside PDF metadata reading 'M. Lindqvist, Zurich Behavioral Advisory' before walking toward the administration wing at 5:55 AM",
                    ],
                    "falsely_believes": [
                        "Nora may be preparing to hand the Lindqvist link to Gert to blame Konrad for attracting outside corporate scrutiny",
                    ],
                    "hides": [
                        "How sharply Miriam's rebuke hurt even though he knows she was right",
                    ],
                    "must_not_know": [
                        "That Dr. Martin Lindqvist is actually Nora's hostile Econometrica referee and a rival syndicate figure",
                    ],
                    "nested_tom": [
                        "Tobias believes Miriam thinks he only objects to Konrad out of jealousy rather than legal risk",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Nora printed Miriam's grant-acknowledgment bibliography footer alongside 'M. Lindqvist, Zurich Behavioral Advisory'",
                        "Tobias's badge audit hit at 5:40 AM naming the sealed 2019 cabinet",
                        "Nora is already up at the administration portico ahead of Gert",
                    ],
                    "falsely_believes": [
                        "Nora might still be looking for a way to trade Miriam's research footnotes for immunity",
                    ],
                    "hides": [
                        "Her quiet unease seeing a Swiss behavioral-advisory name linked to her own rural-reciprocity grant footer",
                    ],
                    "must_not_know": [
                        "That Nora has begun questioning her own hollow scoreboard under the portico",
                    ],
                    "nested_tom": [
                        "Miriam believes Tobias thinks Konrad talked her into defending him upstairs",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "She is waiting under the cold administration portico with the Lindqvist metadata and bibliography sheets",
                    ],
                    "falsely_believes": [
                        "Nobody noticed the jammed test prints she left in the dorm printer tray",
                    ],
                    "hides": [
                        "How chilled and weary she feels holding onto a grudge that no longer pays out",
                    ],
                    "must_not_know": [
                        "That Tobias already pulled her jammed sheets and showed Konrad and Miriam in the foyer",
                    ],
                    "nested_tom": [
                        "Nora believes Konrad thinks she is solely trying to save her own skin from the archive audit",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "He is starting his Volvo in the mist to arrive at campus shortly after 7:10 AM",
                        "Dr. Helene Keller's Basel cable confirmed she is booking an urgent Burlington flight",
                    ],
                    "falsely_believes": [
                        "No students will be waiting outside the administration wing at seven in the morning",
                    ],
                    "hides": [
                        "His astonishment that a Basel foundation director would cross the Atlantic over one visiting fellow",
                    ],
                    "must_not_know": [
                        "That Dr. Martin Lindqvist's Zurich Behavioral Advisory name is about to blow the Zurich chair's neutrality wide open",
                    ],
                    "nested_tom": [
                        "Gert believes Tobias thinks the IT archive audit will stay buried until Monday",
                    ],
                },
            },
            "cause_and_effect": "Konrad and Miriam descend openly into the foyer -> Because of that, Tobias's jealousy flares briefly before Miriam's boundary and his Procedural Scales Bind force him to turn over Nora's jammed printer sheets exposing 'M. Lindqvist, Zurich Behavioral Advisory.'",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Throws a punch at Konrad or storms out vowing eternal revenge.",
                    "original_chosen_reaction": "Delivers one stinging, humanly ugly barb about their coats, takes Miriam's rebuke on the chin, and still puts the jammed printer sheets onto the bench because he refuses to break his own evidentiary word.",
                    "new_light_reframe": "Makes Tobias genuinely noble and tragic rather than a jealous cardboard rival.",
                    "voice_fingerprint_check": "Self-correcting legal grit ('out of line', 'same evidentiary bar for everybody, even when I hate how the room looks').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Blushes awkwardly and tries to soften Tobias's feelings with half-truths.",
                    "original_chosen_reaction": "Cuts off his possessiveness in two crisp sentences and redirects his gaze straight to the real problem down the hall.",
                    "new_light_reframe": "Reinforces her complete adult sovereignty inside the relationship.",
                    "voice_fingerprint_check": "Dry, unmistakable Miriam ('as if I were a lost library volume someone forgot to check out').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp protective steadiness seeing Miriam stand up to Tobias cleanly, instantly locked onto the name 'M. Lindqvist.'",
                    "whole_life_pressure": "His February Zurich refusal dossier is tucked inside his coat, and Gert's car will climb the hill in minutes.",
                    "sensory_perceptions": {
                        "sight": "Toner-streaked jam sheets spread over the radiator bench; Tobias's pale tired face beneath the foyer bulb; Miriam's firm stance.",
                        "hearing": "Rain lashing the transom glass; Tobias's sharp exhale.",
                        "touch_and_kinesthetics": "Cold slate floor under his boot soles; folded February memo pressing inside his inner jacket pocket.",
                        "smell": "Wet limestone, toner dust, radiator iron.",
                        "taste": "Faint lingering black tea.",
                    },
                    "triggered_memories": ["Martin Lindqvist sitting at the far end of the Zurich conference table in February calling ethical consent 'friction loss.'"],
                    "emotions": {"surface_emotion": "cool tactical alertness", "hidden_underlying_emotion": "fierce recognition now that Lindqvist's hand is visible on this ridge"},
                    "needs": ["Reach Nora under the administration portico before Prof. Gert's Volvo arrives", "Keep Tobias and Miriam synchronized for 9:00 AM"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Procedural Scales Bind holds his legal honor upright even while watching Miriam choose Konrad cuts deep.",
                    "whole_life_pressure": "Has not eaten since Thursday dinner except half a Honeycrisp and cold toast.",
                    "sensory_perceptions": {
                        "sight": "Miriam's chin raised without an ounce of apology; two damp wool coats; toner streaks on the waste paper.",
                        "hearing": "The clean finality of Miriam's rebuke echoing off stone.",
                        "touch_and_kinesthetics": "Stiff cold shoulders; crumpled paper warming slightly on the radiator top.",
                        "smell": "Wet wool, old dorm radiator paint.",
                        "taste": "Bitter sleepless dryness.",
                    },
                    "triggered_memories": ["Swearing during moot court that personal resentment never gets to edit the evidentiary record."],
                    "emotions": {"surface_emotion": "clipped sober dignity", "hidden_underlying_emotion": "quiet heartache mixed with dread for his bar record"},
                    "needs": ["Know why Lindqvist's name touches Miriam's grant footer", "Draft a clean factual statement about his badge before 9:00 AM"],
                    "intentions": "Send Konrad up the drive to intercept Nora while he and Miriam inspect the grant footer details.",
                    "internal_monologue": "She chose him with both eyes wide open. Fine. Swallow the pride, Tobias, and win the case in front of you. If Nora drops that metadata in Gert's lap before we read it, all three of us drown at nine.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Honest Counterweight and curiosity loop fuse cleanly: zero shame about last night, razor focus on seeing Lindqvist tied to her rural-reciprocity grant footer.",
                    "whole_life_pressure": "Her damp hair is still pinned back carelessly and she skipped breakfast.",
                    "sensory_perceptions": {
                        "sight": "Her own bibliography citation underlined in pencil beneath 'Zurich Behavioral Advisory.'",
                        "hearing": "Tobias stepping back from his outburst into courtroom discipline.",
                        "touch_and_kinesthetics": "Warm wool sleeves pulled down over her wrists against the foyer chill.",
                        "smell": "Laser toner and cold rain seeping under the door sweep.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Wondered last spring why a Swiss co-funder added a strange data-sharing rider to her Vermont rural-reciprocity fellowship grant."],
                    "emotions": {"surface_emotion": "unflinching clarity", "hidden_underlying_emotion": "cold shock realizing Zurich's advisory group already touched her bibliography"},
                    "needs": ["Get Konrad up to the portico to stop Nora before Gert pulls in", "Check her original fellowship grant rider upstairs with Tobias"],
                    "intentions": "Back Konrad going after Nora alone while she checks her grant rider with Tobias.",
                    "internal_monologue": "Zurich Behavioral Advisory on my grant footer. So this never started on Tuesday in the pantry. Go catch Nora in the rain, Konrad; Tobias and I will find out what rider they slipped into my funding letter.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Empty hollowness after winning yesterday's badge bet continues eroding her old bravado.",
                    "whole_life_pressure": "Her toes are numb inside thin leather loafers on wet granite.",
                    "sensory_perceptions": {
                        "sight": "Mist curling around the birch trunks lining the gravel drive.",
                        "hearing": "Rain dripping off the portico gutter.",
                        "touch_and_kinesthetics": "Stiff fingers clutching her weatherproof folio.",
                        "smell": "Wet gravel and cold mountain moss.",
                        "taste": "Cold damp mist.",
                    },
                    "triggered_memories": ["Sitting alone in her dorm at 5:30 AM staring at her uploaded Econometrica confirmation and feeling zero joy."],
                    "emotions": {"surface_emotion": "braced solitude", "hidden_underlying_emotion": "weary readiness to drop the petty games if someone finally talks straight"},
                    "needs": ["Warm coffee and a straight accounting of Martin Lindqvist before Gert arrives"],
                    "intentions": "Hold her ground under the portico until Gert arrives or Konrad climbs the drive.",
                    "internal_monologue": "Ten more minutes and Gert's Volvo clears the trees. Funny how all week I wanted to win the hill, and now I just want to know who tried to sink my Econometrica paper behind a Swiss shell.",
                    "offscreen_activity": "Nora shifts from foot to foot beneath the wet stone portico outside the administration wing, watching the foggy gravel driveway for Prof. Gert's headlights.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Mirror of 2019 holds his temper inside crisp formal boundaries.",
                    "whole_life_pressure": "Wipers squeaking across cold autumn mist along Route 100 switchbacks.",
                    "sensory_perceptions": {
                        "sight": "Yellow fog lights reflecting off wet birch bark along the ridge road.",
                        "hearing": "Steady rhythmic slap of windshield wipers.",
                        "touch_and_kinesthetics": "Cool leather steering wheel beneath wool driving gloves.",
                        "smell": "Car heater dust and wet wool coat.",
                        "taste": "Lingering black kitchen coffee.",
                    },
                    "triggered_memories": ["Driving these exact switchbacks in 2019 wishing someone had brought him clean facts before the board met."],
                    "emotions": {"surface_emotion": "grave calm", "hidden_underlying_emotion": "alert determination to get the entire truth on record at nine"},
                    "needs": ["Reach the faculty lot by 7:12 AM and review Dr. Helene Keller's full Basel authentication cable"],
                    "intentions": "Climb the ridge road carefully and unlock the administration wing early.",
                    "internal_monologue": "Twenty minutes to the top. Helene Keller does not fly into Burlington over a clerical typo. Something larger than a fellowship date gap is sitting on my mountain.",
                    "offscreen_activity": "Prof. Gert drives his dark Volvo steadily up the fog-bound Route 100 switchbacks toward Alder Ridge, roughly forty minutes from pulling into the faculty lot.",
                },
            ],
        },
        "screenplay_beat": {"script": s13},
        "player_handoff": {
            "active_dilemma": "Tobias's printer-tray evidence just linked 'M. Lindqvist, Zurich Behavioral Advisory' to Miriam's bibliography and Nora's referee file, and Nora is waiting alone at the wet administration portico ahead of Prof. Gert's early arrival.",
            "prompt": "How do you intercept Nora up at the administration portico before Prof. Gert's headlights clear the trees?",
        },
    }
    beats.append((p13, b13))

    # =========================================================================
    # BEAT 14: Sat Oct 17, 2026 - 7:05 AM | Admin Portico | "The Preemptive Broker"
    # EXPLICITLY DISSOLVES trg_velvet_mirror_cadence via direct self-recognition!
    # =========================================================================
    p14 = (
        "Leaving Miriam and Tobias to inspect her grant rider in North Hall, I swing past the dining-hall side counter for "
        "two hot paper coffees and walk up the wet gravel drive to the administration portico with zero parlor cues and zero "
        "double-taps. I hand Nora a plain hot cup without tapping the cardboard lid, speak in completely flat uncadenced tones, "
        "and lay my February Zurich resignation dossier on the stone parapet beside her folio: I tell her I know Martin "
        "Lindqvist's syndicate is the same group I walked away from, and ask her plainly whether she climbed this hill at six "
        "in the morning to play one more hollow status wager against Miriam or because she is finally tired of winning rooms "
        "that leave her empty."
    )
    s14 = "\n".join([
        "EXT. ADMINISTRATION WING PORTICO - MORNING",
        "",
        "Mist clings to the granite pillars. Nora stares down at the plain steaming paper cup resting on the wet parapet beside Konrad's folded Zurich dossier. Neither of them taps a lid. Slowly, she wraps both chilled hands around the cardboard warmth. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_admin_portico",
            magnitude=25,
            changes={
                "lighting": "silver_morning_fog_under_stone_arches",
                "atmosphere": "stripped_truce_before_faculty_arrival",
            },
            cause="Konrad meets Nora in flat uncadenced candor before Gert arrives",
        ),
        "",
        "NORA",
        "No double-tap. No three-beat cadence. Just burnt dining-hall roast and a February resignation dossier.",
        "You really are irritating when you stop performing, Konrad. It takes away my favorite excuse to despise you.",
        "I sat in my dorm room at five-thirty this morning staring at an Econometrica submission receipt, thinking about how proud I felt at four o'clock yesterday walking out of that restricted archive with Tobias's badge. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_velvet_mirror_cadence",
            trigger_id="trg_velvet_mirror_cadence",
            targets=["npc_nora"],
            magnitude=75,
            changes={
                "activation_status": "expired",
                "intensity_level": "dissolved_explicitly_by_direct_self_recognition",
            },
            cause="Nora recognizes the hollowness of the eighteen-hour wager directly, fulfilling its explicit dissolution invariant",
        ),
        "Five minutes after I printed those pages, the room felt like an empty airport gate. That whole eighteen-hour wager was a cheap mirror trick, and I am done playing it for you or for Miriam.",
        "",
        "She takes one slow sip of hot coffee, her posture settling out of brittle defiance into crisp, unsentimental economist precision. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "admin_portico",
                "emotional": "cornered_defiant_calculation -> clear_eyed_autonomous_resolve",
                "psychological_defense": "dropped_performative_wager_bravado",
                "social_relational": "shifts_from_rival_saboteur_to_unsentimental_tactical_ally",
            },
            cause="Dissolves her conditioned wager through direct self-recognition and confronts the real external threat",
        ),
        "",
        "NORA",
        "And no, before you ask, I did not climb this wet hill to sell out Miriam for badge amnesty. You have a remarkably low opinion of my math if you think I trade a real cartel conflict for a forty-dollar keycard penalty.",
        "Open my folio. Page two.",
        "Last month an anonymous Econometrica referee gutted my incentive-distortion paper for arguing that covert behavioral nudges collapse once subjects detect institutional coercion.",
        "Last night after you mentioned Zurich's commercial compliance contract, I stripped the PDF metadata off that referee report. Author tag: 'M. Lindqvist, Zurich Behavioral Advisory.' "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=50,
            changes={
                "activation_status": "suppressed",
                "intensity_level": "eclipsed_by_direct_career_threat_from_lindqvist",
            },
            cause="Petty status rivalry with Miriam recedes completely beside a real institutional threat from Lindqvist",
        ),
        "",
        "Nora lifts the second printed sheet, Miriam's rural-reciprocity grant footer, and holds it straight under the grey portico light.",
        "",
        "NORA",
        "Now look at the Swiss co-sponsor line buried at the bottom of Miriam's seminar bibliography. Same Zurich Behavioral Advisory shell that funded Dr. Lindqvist, sitting two signatures away from the incoming chair who just sent Gert a hit piece at six o'clock.",
        "They are not auditing your dates because they care about Vermont accreditation, Konrad. They want you off this ridge before you or Miriam notice what data-sharing rider they tucked into her rural-reciprocity grant. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "admin_portico",
                "knowledge_gained": "lindqvist_is_noras_hostile_referee_and_linked_to_miriam_grant_rider",
            },
            cause="Nora reveals Martin Lindqvist's Econometrica metadata and the Swiss shell linked to Miriam's grant",
        ),
        "",
        "Twin yellow headlights sweep abruptly through the wet birch trees along the lower drive. Tires crunch steadily across soaked gravel toward the faculty lot.",
        "",
        "NORA",
        "Professor Gert, ten minutes early. Look at me, Konrad. If I put Lindqvist's metadata onto that formal ethics table at nine, my Econometrica submission is dead on arrival and I take my archive sanction standing up.",
        "So we do not play cute games inside that room. Do you have Dr. Helene Keller's actual signature backing your February refusal memo, or are we walking into nine o'clock armed with nothing but nerve?",
    ])

    b14 = {
        "turn_metadata": {
            "beat_id": 14,
            "scene_title": "The Preemptive Broker",
            "location_id": "loc_admin_portico",
            "in_world_timestamp": "2026-10-17T07:05:00Z",
            "in_world_day_label": "Saturday, Oct 17, 2026, 7:05 AM",
        },
        "author_simulation": {
            "time_step_duration": "33 minutes",
            "calendar_check": "Advances monotonically +33m from 2026-10-17T06:32:00Z to 2026-10-17T07:05:00Z; Konrad picks up two dining-hall coffees and intercepts Nora under the wet administration portico right as Gert's Volvo climbs the drive.",
            "why_cut_here": "Cuts right as Nora dissolves her conditioned wager via honest self-recognition, exposes Dr. Martin Lindqvist's double link to both her Econometrica paper and Miriam's grant rider, and Gert's headlights sweep across the wet gravel.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants Nora to drop petty sabotage and share her Lindqvist discovery; Nora wants proof Konrad's Basel memo is rock-solid before sacrificing her Econometrica paper at 9:00 AM.",
                    "what_if_they_fail": "Nora withholds the Lindqvist metadata to save her journal publication, leaving Zurich's chair unchallenged at 9:00 AM.",
                    "why_now": "Prof. Gert's headlights just turned into the faculty lot, leaving less than two hours before the formal hearing convenes.",
                },
                "value_charge_flip": "nora_stance: rival_informant -> clear_eyed_costed_ally",
                "active_opposition_and_clock": "Prof. Gert arriving at 7:05 AM; formal Saturday ethics review at 9:00 AM (1 hour 55 minutes remaining); Martin Lindqvist's Zurich Behavioral Advisory syndicate moving from afar.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Everyone assumed Nora climbed the hill to betray Miriam for amnesty, yet her quantitative rigor uncovered the true institutional adversary linking Zurich's retaliatory memo, her Econometrica review, and Miriam's grant.",
            "pressure_and_dilemma": "Putting Dr. Martin Lindqvist's metadata into the 9:00 AM Vermont ethics minutes neutralizes Zurich's smear—yet costs Nora her Econometrica publication and exposes her to real career retaliation.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "9.17h / 12.0h ticking; Miriam is downstairs in North Hall uncovering the exact same Swiss co-sponsor rider with Tobias.",
                },
                {
                    "trigger_id": "trg_honest_counterweight",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "9.10h / 24.0h ticking; Miriam absent in North Hall.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "9.17h / 24.0h; suppressed cleanly as genuine career threat from Lindqvist eclipses petty status rivalry against Miriam.",
                },
                {
                    "trigger_id": "trg_velvet_mirror_cadence",
                    "status": "expired_explicitly",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "EXPLICITLY DISSOLVED via direct self-recognition invariant: Nora names the emptiness of the eighteen-hour wager aloud and retires it permanently.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "active_latent",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "9.17h / 12.0h ticking; Tobias is in North Hall drafting a clean factual log of his badge loan.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "active_latent",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "9.10h / 16.0h ticking; Gert pulls into the faculty lot committed to formal written procedure.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": [
                        "Konrad brought unrigged coffee and his February Zurich resignation dossier without cues",
                        "Dr. Martin Lindqvist (Zurich Behavioral Advisory) wrote her hostile Econometrica referee report and sits behind the Swiss co-sponsor rider on Miriam's bibliography",
                        "Putting Lindqvist's metadata on the 9:00 AM record will likely tank her Econometrica paper and draw real sanction on the archive swipe",
                        "Prof. Gert's Volvo just arrived in the faculty lot",
                    ],
                    "falsely_believes": [
                        "Dr. Helene Keller is only sending an email authentication rather than flying in person to Vermont",
                    ],
                    "hides": [
                        "Her quiet relief at finally dropping the scoreboard and standing on solid intellectual ground",
                    ],
                    "must_not_know": [
                        "That Dr. Helene Keller is already en route to Burlington tonight",
                        "What happened privately in Miriam's attic study last night",
                    ],
                    "nested_tom": [
                        "Nora believes Konrad thinks she needed to be managed rather than leveled with",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "He just pulled into the faculty lot at 7:05 AM and sees Konrad and Nora standing together under the stone portico with paper coffees",
                        "Dr. Helene Keller's Basel authentication cable landed overnight",
                    ],
                    "falsely_believes": [
                        "Konrad and Nora are scrambling to align their alibis over Tobias's archive swipe before nine",
                    ],
                    "hides": [
                        "His dry curiosity at seeing Nora and Konrad talking calmly instead of snarling",
                    ],
                    "must_not_know": [
                        "That Nora holds Dr. Martin Lindqvist's Econometrica conflict metadata linking Zurich's chair to a commercial shell",
                    ],
                    "nested_tom": [
                        "Gert believes Nora thinks she can talk her way out of the 4 PM archive audit",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Inside North Hall, she and Tobias just pulled her original rural-reciprocity grant rider and confirmed a Swiss behavioral-advisory data clause tucked in appendix C",
                    ],
                    "falsely_believes": [
                        "Nora may still be trying to cut an independent side deal with Gert up at the portico",
                    ],
                    "hides": [
                        "Her sharp anger that a commercial behavioral-advisory shell slipped a rider onto her fieldwork grant",
                    ],
                    "must_not_know": [
                        "That Nora just turned ally and brought Lindqvist's Econometrica PDF metadata to Konrad",
                    ],
                    "nested_tom": [
                        "Miriam believes Nora thinks Konrad will abandon her to the archive sanction at nine",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Miriam's grant appendix C contains an unusual third-party Swiss behavioral-advisory data rider",
                        "He is typing a signed factual disclosure admitting he lent his badge at 3:30 PM Friday without logging the return",
                    ],
                    "falsely_believes": [
                        "Nora will deny opening the 2019 reprimand drawer when Gert puts the swipe log on the table",
                    ],
                    "hides": [
                        "His quiet pride in facing his own probation honestly without hiding behind excuses",
                    ],
                    "must_not_know": [
                        "That Nora already chose to take her archive sanction standing up alongside Konrad",
                    ],
                    "nested_tom": [
                        "Tobias believes Gert thinks he opened the 2019 cabinet himself",
                    ],
                },
            },
            "cause_and_effect": "Konrad meets Nora with zero parlor cues and lays down his Zurich dossier -> Because of that, Nora dissolves the Double-Tap Wager through honest self-recognition and reveals Martin Lindqvist's double link to her Econometrica review and Miriam's grant right as Prof. Gert pulls into the lot.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Confesses tearfully that she only acted out of jealousy and begs Konrad to forgive her.",
                    "original_chosen_reaction": "Names the emptiness of the wager with crisp dry candor ('an empty airport gate'), defends her own intelligence, lays down Lindqvist's PDF proof, and demands hard documentary verification from Konrad before staking her career.",
                    "new_light_reframe": "Completes Nora's evolution from a triggered rival into an authentic, formidable adult partner on equal terms.",
                    "voice_fingerprint_check": "Sharp unsentimental economist clarity ('remarkably low opinion of my math', 'dead on arrival', 'armed with nothing but nerve').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep satisfaction not from controlling Nora, but from watching her break out of his own earlier parlor wager completely intact.",
                    "whole_life_pressure": "Less than two hours to unite all four fellows' documentary records before 9:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Nora's chilled fingers warming around the paper coffee cup; yellow Volvo fog lights sweeping across wet birch trunks.",
                        "hearing": "Gravel crunching under radial tires; mist dripping off granite eaves.",
                        "touch_and_kinesthetics": "Cold granite parapet under his forearm; dry dossier pages tucked under his thumb.",
                        "smell": "Burnt dining-hall coffee, wet pine needles, cold exhaust faint from the lower lot.",
                        "taste": "Clean damp mountain mist.",
                    },
                    "triggered_memories": ["Remembering Helene Keller telling him in Basel that smart allies only stay loyal when you stop managing them."],
                    "emotions": {"surface_emotion": "steady unhurried calm", "hidden_underlying_emotion": "genuine respect for Nora's nerve and alarm at Lindqvist's reach onto Miriam's grant"},
                    "needs": ["Show Nora the Basel verification cleanly", "Walk into the 9:00 AM hearing united with Miriam, Tobias, and Nora"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Double-Tap Wager cleanly dissolved; Rival Prestige Escalator suppressed beneath clear-headed professional survival and real craft pride.",
                    "whole_life_pressure": "Zero breakfast, chilled feet, and an Econometrica submission she spent eight months building now on the chopping block.",
                    "sensory_perceptions": {
                        "sight": "Headlights cutting through silver fog; Konrad's dry February dossier lying open on wet stone.",
                        "hearing": "Car door thudding shut down in the faculty lot.",
                        "touch_and_kinesthetics": "Heat from the paper cup finally reaching her stiff knuckles.",
                        "smell": "Strong cheap coffee and damp granite.",
                        "taste": "Hot bitter roast cutting the morning chill.",
                    },
                    "triggered_memories": ["The professor who taught her graduate microeconomics saying bad incentives rot a journal faster than bad math."],
                    "emotions": {"surface_emotion": "crisp unsentimental nerve", "hidden_underlying_emotion": "unexpected steadiness at fighting for real work instead of cheap status points"},
                    "needs": ["Confirm Konrad has solid Basel documentation", "Prepare her clean formal testimony for 9:00 AM"],
                    "intentions": "Walk back down with Konrad once he confirms the Basel documentation so all four enter 9:00 AM prepared.",
                    "internal_monologue": "Eight months of panel regressions going up in smoke the second I name Martin Lindqvist on a Vermont ethics record. Still feels cleaner than stealing a classmate's badge for a parlor trick. Let us see what Helene Keller signed.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Mirror of 2019 steadies him as he climbs the steps past the portico without making an informal scene.",
                    "whole_life_pressure": "Stiff hip stepping out of the Volvo in wet mist.",
                    "sensory_perceptions": {
                        "sight": "Konrad and Nora standing under the portico arches with paper coffees as he locks his car.",
                        "hearing": "Gravel settling beneath his rubber overshoes.",
                        "touch_and_kinesthetics": "Heavy leather briefcase pulling at his left shoulder.",
                        "smell": "Cold wet birch and car exhaust.",
                        "taste": "Dry coffee aftertaste.",
                    },
                    "triggered_memories": ["Unlocking the empty administration wing before dawn ahead of his 2019 review."],
                    "emotions": {"surface_emotion": "dry watchful courtesy", "hidden_underlying_emotion": "sharp intrigue at seeing Nora and Konrad standing peacefully together"},
                    "needs": ["Print Dr. Helene Keller's full Basel authentication cable and set up the second-floor seminar room for 9:00 AM"],
                    "intentions": "Head straight inside his study via the faculty side door and prepare the formal hearing table.",
                    "internal_monologue": "Well. Mr. Lindner and Ms. Callahan sharing dining-hall coffee in the fog at seven-oh-five. Nine o'clock is going to be far livelier than a clerical date check.",
                    "offscreen_activity": "Prof. Gert parks his Volvo, notes Konrad and Nora quietly from the lot, enters via the faculty side door, and prints Dr. Helene Keller's urgent Basel authentication cable.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Curiosity loop now focused squarely on the Swiss behavioral-advisory data clause in Appendix C of her fellowship letter.",
                    "whole_life_pressure": "Needs real food and clean shoes before sitting across from Prof. Gert at nine.",
                    "sensory_perceptions": {
                        "sight": "Fine-print Appendix C of her fellowship funding letter laid out on Tobias's desk.",
                        "hearing": "Tobias's laptop keys clacking steadily as he types his signed badge statement.",
                        "touch_and_kinesthetics": "Warm knit sleeves pushed up while she highlights three lines in pencil.",
                        "smell": "Dry paper and radiator warmth.",
                        "taste": "Plain buttered toast from the dorm pantry.",
                    },
                    "triggered_memories": ["Skimming Appendix C fourteen months ago because her advisor called it boilerplate international co-funding."],
                    "emotions": {"surface_emotion": "cool forensic anger", "hidden_underlying_emotion": "deep gratitude that Konrad refused to treat her like a bystander"},
                    "needs": ["Copy Appendix C for the 9:00 AM record", "Hear what Konrad learned from Nora up at the portico"],
                    "intentions": "Print two clean copies of Appendix C and prepare her signed consent attestation for the 9:00 AM hearing.",
                    "internal_monologue": "'Third-party behavioral-advisory access to anonymized interaction transcripts upon sponsor request.' Boilerplate my foot. Wait until Gert reads Appendix C beside Zurich's innocent little memo.",
                    "offscreen_activity": "Miriam pulls her original fellowship funding letter from her North Hall files, highlights the Swiss behavioral-advisory data clause in Appendix C, and drafts her signed attestation of full consensual agency.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Procedural Scales Bind holds his legal craft razor sharp.",
                    "whole_life_pressure": "Drafting a clean disclosure that will sit in his fellowship folder until graduation.",
                    "sensory_perceptions": {
                        "sight": "Crisp one-page sworn factual statement emerging from the dorm printer.",
                        "hearing": "Printer rollers humming.",
                        "touch_and_kinesthetics": "Warm newly printed sheet between his fingers.",
                        "smell": "Fresh laser toner.",
                        "taste": "Black pantry coffee.",
                    },
                    "triggered_memories": ["His legal-ethics mentor saying the cover-up always draws twice the sanction of the mistake."],
                    "emotions": {"surface_emotion": "calm courtroom resolve", "hidden_underlying_emotion": "steady quiet pride in standing upright under fire"},
                    "needs": ["Present a clean, honest timeline of Friday's keycard loan and challenge Zurich's hearsay addendum on evidentiary grounds"],
                    "intentions": "Sign his factual disclosure and accompany Miriam to the second-floor seminar room before nine.",
                    "internal_monologue": "Signed and dated. I lent the badge without logging the return, I take the probation cleanly, and then I tear Zurich's unsigned disciplinary addendum to pieces on hearsay grounds.",
                    "offscreen_activity": "Tobias prints and signs his honest one-page disclosure regarding Friday's keycard transfer and prepares his evidentiary objection to Zurich's unsigned addendum.",
                },
            ],
        },
        "screenplay_beat": {"script": s14},
        "player_handoff": {
            "active_dilemma": "Nora has dissolved the Double-Tap Wager through direct self-recognition and revealed Dr. Martin Lindqvist's link to both her Econometrica review and Miriam's grant rider, right as Prof. Gert arrives early for the 9:00 AM formal ethics hearing.",
            "prompt": "Do you show Nora your Basel documentation, coordinate all four fellows, and step into the 9:00 AM formal ethics review?",
        },
    }
    beats.append((p14, b14))

    # =========================================================================
    # BEAT 15: Sat Oct 17, 2026 - 8:55 AM | Ethics Review Room | "The Formal Record"
    # CLIMAX: All 5 characters present; Mirror of 2019 + Procedural Scales + Honest Counterweight pay off!
    # =========================================================================
    p15 = (
        "I show Nora Dr. Helene Keller's signed Basel authorization, walk back down to coordinate our clean documentary packet "
        "with Miriam and Tobias, and advance an hour and fifty minutes to 8:55 AM as all four of us walk together into the "
        "second-floor ethics seminar room with zero covert signals and zero backroom threats. When Prof. Gert opens the formal "
        "record with Zurich's retaliatory addendum and Friday's IT swipe log side by side, I waive off-the-record protection, "
        "place my February Zurich refusal memo directly into the minutes, and invite Gert to hold every single party on this "
        "table to the same documented accreditation standard."
    )
    s15 = "\n".join([
        "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - MORNING",
        "",
        "Pale sun breaks faintly through thinning ridge mist across the long oak conference table. Prof. Gert sits at the head with a brass stenographer's timer, Zurich's 06:00 UTC addendum on his left, and IT's 4:00 PM swipe log on his right. All four fellows sit squarely opposite him. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ethics_chamber",
            magnitude=25,
            changes={
                "lighting": "clearing_saturday_morning_light_across_oak_table",
                "atmosphere": "formal_high_wire_evidentiary_reckoning",
            },
            cause="All five principals convene on the formal written record for the 9:00 AM ethics review",
        ),
        "",
        "PROF. GERT",
        "Eight fifty-five, and all four of you arrived early with matching manila folders. Either I am chairing a miracle or an ambush.",
        "Before anyone speaks, let the minutes record that Mr. Lindner waived informal counsel and placed his February Zurich refusal memo on the table beside the registrar's 06:00 UTC addendum.",
        "They also record campus IT's overnight flag showing Tobias's archive badge opening my sealed 2019 cabinet at four o'clock yesterday. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_mirror_of_2019",
            trigger_id="trg_mirror_of_2019",
            targets=["npc_prof_gert"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "holds_strictly_to_formal_minutes_despite_personal_sting"},
            cause="Gert honors formal procedure even while staring at an unauthorized breach of his own 2019 cabinet",
        ),
        "In 2019 I let informal haste stain an ethics review. I will not repeat that mistake today, even when my own locked drawer is sitting on the table. Tobias, start with the badge.",
        "",
        "Tobias slides his signed single-page statement calmly across the polished oak, meeting Gert's spectacles without blinking. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_procedural_mercy_bind",
            trigger_id="trg_procedural_mercy_bind",
            targets=["npc_tobias"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "clean_sworn_accountability_plus_hearsay_challenge"},
            cause="Tobias owns his keycard transfer honestly and challenges Zurich's unsigned addendum on evidentiary grounds",
        ),
        "",
        "TOBIAS",
        "Signed and dated, Professor. I lent my archive card at three-thirty without logging the transfer, and I accept formal library probation without appeal.",
        "Since we are putting every standard on the same scale, however, I formally object to weighing Zurich's unsigned chair addendum as fact when its author failed to disclose an external commercial conflict.",
        "",
        "Nora lays two crisp sheets directly beside Tobias's statement: the PDF metadata strip and Miriam's Appendix C grant rider. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "emotional": "clear_eyed_autonomous_resolve -> steady_costed_courage",
                "social_relational": "puts_career_on_line_to_expose_lindqvist_on_formal_record",
            },
            cause="Nora accepts responsibility for the 4 PM pull and places Lindqvist's conflict metadata into the official minutes",
        ),
        "",
        "NORA",
        "I made the four o'clock swipe, Professor, not Tobias. Put my sanction on the minutes cleanly.",
        "Then read page two. 'M. Lindqvist, Zurich Behavioral Advisory' sits inside the metadata of my anonymous Econometrica referee report, inside the Swiss co-sponsor rider attached to Miriam's grant, and directly beside the Zurich chair who sent your six o'clock smear.",
        "",
        "Miriam sets her leather journal flat beside her signed one-page attestation, keeping her palm steady on the cover. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_honest_counterweight",
            trigger_id="trg_honest_counterweight",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "signed_adult_attestation_of_uncoerced_agency"},
            cause="Miriam enters formal written testimony of full consensual autonomy without surrendering private pages",
        ),
        "",
        "MIRIAM",
        "My private notes remain mine, Professor, and my signed attestation is yours. Nobody on this hill coerced me. The only undisclosed intervention on my fieldwork was Appendix C of my own fellowship grant.",
        "",
        "Silence settles cleanly across the long oak table. Gert lifts his spectacles, rubs the bridge of his nose once, and turns over a third crisp cable sheet from beneath his blotter. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=75,
            changes={
                "location": "ethics_chamber",
                "emotional": "arrested_professional_respect -> sober_institutional_resolve",
                "knowledge_gained": "learned_nora_made_4pm_swipe_and_lindqvist_links_zurich_chair_to_miriam_grant_rider",
                "social_relational": "suspends_summary_expulsion_orders_provisional_inquiry_and_formal_probation",
            },
            cause="Gert weighs the documented Lindqvist conflict, issues clean sanctions, and reveals Helene Keller's imminent arrival",
        ),
        "",
        "PROF. GERT",
        "Summary expulsion is suspended. Mr. Lindner remains on formal provisional status pending Monday's full trustee call. Tobias and Nora both receive written archive-clearance probation letters in their permanent files, and Nora, you know perfectly well what putting Lindqvist on an official record will cost your journal review.",
        "Now here is the piece none of you brought into this room. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "spiked_by_helene_keller_transatlantic_arrival"},
            cause="Announcement of Dr. Helene Keller flying to Burlington specifically to meet Konrad and Miriam reignites Miriam's analytical curiosity",
        ),
        "Dr. Helene Keller did not merely authenticate your February resignation from Basel at seven this morning, Mr. Lindner. She is flying into Burlington tonight, and she formally requested a private meeting with both you and Miriam before Monday's trustee vote. Adjourned until she lands.",
    ])

    b15 = {
        "turn_metadata": {
            "beat_id": 15,
            "scene_title": "The Formal Record",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2026-10-17T08:55:00Z",
            "in_world_day_label": "Saturday, Oct 17, 2026, 8:55 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 50 minutes",
            "calendar_check": "Advances monotonically +1h 50m from 2026-10-17T07:05:00Z to 2026-10-17T08:55:00Z; all five principals assemble in the second-floor ethics seminar room five minutes before the 9:00 AM gavel.",
            "why_cut_here": "Cuts on Prof. Gert's steep-cost verdict and bombshell reveal: Konrad avoids summary expulsion, Tobias and Nora absorb real permanent archive sanctions, and Dr. Helene Keller is flying across the Atlantic tonight demanding a private meeting with both Konrad and Miriam.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The four fellows want Prof. Gert to reject Zurich's biased smear on documented evidence; Gert wants clean institutional accountability for both the 4 PM archive breach and the Zurich conflict.",
                    "what_if_they_fail": "Konrad is expelled immediately and Zurich Behavioral Advisory buries Appendix C unexamined.",
                    "why_now": "The formal 9:00 AM Saturday ethics review is live, with every document—Zurich's addendum, IT's badge log, Lindqvist's metadata, and Keller's Basel cable—on the same oak table.",
                },
                "value_charge_flip": "fellowship_survival: summary_removal -> provisional_reprieve_at_steep_cost",
                "active_opposition_and_clock": "Monday's full trustee vote, Lindqvist's impending career retaliation against Nora, and Dr. Helene Keller's imminent arrival from Basel.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Institutional justice is never free: surviving Zurich's ambush requires exposing every hidden hand on the formal record and paying real costs in probation, career risk, and Basel's sudden physical arrival.",
            "pressure_and_dilemma": "Konrad wins a clean procedural reprieve without blackmailing Gert, yet Tobias and Nora carry formal probation marks and Dr. Helene Keller's unannounced flight raises a sharper question: why does Basel want Miriam in the room too?",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "11.0h / 12.0h; Gert's reveal that Dr. Helene Keller flew across an ocean asking specifically for Miriam spikes Miriam's analytical drive onto Basel's true motive.",
                },
                {
                    "trigger_id": "trg_honest_counterweight",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "10.93h / 24.0h; Miriam enters a crisp signed attestation of full consensual agency without handing over her private pages.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Formal faculty evaluation exception fires cleanly; Nora acts from sovereign career nerve rather than petty rivalry.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "firing",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "11.0h / 12.0h; Tobias honors equal evidentiary standards completely, accepting probation honestly while dismantling Zurich's hearsay memo.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "firing",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "10.93h / 16.0h; holds rock-solid even when his own 2019 drawer is exposed—Gert refuses backroom punishment and keeps every word on formal minutes.",
                },
            ],
            "who_knows_what": {
                "npc_prof_gert": {
                    "knows": [
                        "Nora executed the 4 PM swipe using Tobias's badge, and both accepted written archive probation honestly",
                        "Dr. Martin Lindqvist (Zurich Behavioral Advisory) links Zurich's incoming chair, Nora's Econometrica review, and Appendix C of Miriam's grant",
                        "Miriam signed a formal attestation of uncoerced agency",
                        "Dr. Helene Keller authenticated Konrad's resignation and is flying into Burlington tonight asking to meet Konrad and Miriam privately",
                    ],
                    "falsely_believes": [
                        "Dr. Helene Keller's Burlington flight will not arrive until late Saturday evening",
                    ],
                    "hides": [
                        "His genuine admiration for how cleanly all four fellows stood their ground on the formal record",
                    ],
                    "must_not_know": [
                        "That Dr. Helene Keller caught an earlier Zurich-Boston-Burlington connection and will reach Route 100 six hours ahead of schedule",
                    ],
                    "nested_tom": [
                        "Gert believes Konrad thinks Dr. Keller is flying over purely as a supportive former mentor",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Summary expulsion is suspended pending Monday's trustee vote",
                        "Tobias and Nora took formal archive probation letters",
                        "Dr. Helene Keller is flying into Burlington specifically requesting a private meeting with both Konrad and Miriam",
                    ],
                    "falsely_believes": [
                        "They have until tonight to prepare calmly before Keller arrives on the mountain",
                    ],
                    "hides": [
                        "Her sharp suspicion over why a Basel foundation director wants to inspect her personally before Monday's vote",
                    ],
                    "must_not_know": [
                        "That Keller's livery sedan is already leaving Burlington ahead of schedule",
                    ],
                    "nested_tom": [
                        "Miriam believes Gert thinks she only signed the attestation to rescue Konrad's residency",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "He and Nora both carry formal written archive-clearance probation letters",
                        "Konrad remains on provisional status until Monday",
                        "Dr. Helene Keller is flying in from Basel to meet Konrad and Miriam",
                    ],
                    "falsely_believes": [
                        "He has the afternoon free to draft Monday's legal brief with Nora without immediate interruption",
                    ],
                    "hides": [
                        "His quiet relief that his integrity stayed intact even with the probation letter on file",
                    ],
                    "must_not_know": [
                        "That Keller is landing hours early and Gert will call an emergency 1:00 PM parlor session",
                    ],
                    "nested_tom": [
                        "Tobias believes Nora thinks he still resents her for using his badge",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "She formally placed Martin Lindqvist's conflict metadata into the Vermont ethics minutes and accepted her archive probation standing up",
                        "Her Econometrica submission is almost certainly burned by naming Lindqvist",
                        "Dr. Helene Keller is flying in from Basel tonight",
                    ],
                    "falsely_believes": [
                        "She will have all Saturday afternoon to organize her rebuttal brief with Tobias before Monday",
                    ],
                    "hides": [
                        "An unfamiliar quiet lightness at finally fighting a real fight instead of rigging dorm-room bets",
                    ],
                    "must_not_know": [
                        "That Keller's sedan is already hours ahead of schedule",
                    ],
                    "nested_tom": [
                        "Nora believes Gert thinks she only confessed to minimize her penalty",
                    ],
                },
            },
            "cause_and_effect": "All four fellows place sworn evidence and Lindqvist's conflict metadata on the formal record -> Because of that, Mirror of 2019 holds Gert to suspending summary expulsion at steep cost (probation for Tobias and Nora, career jeopardy for Nora) and Gert reveals Dr. Helene Keller is flying in from Basel to meet Konrad and Miriam privately.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Dramatically tears up the charges and praises the students as heroes.",
                    "original_chosen_reaction": "Suspends expulsion yet still hands down real written probation letters to Tobias and Nora, reminds Nora squarely of the price she just paid, and drops Helene Keller's transatlantic arrival as the closing gavel.",
                    "new_light_reframe": "Preserves true HBO institutional weight: every victory carries real scars and opens a bigger board.",
                    "voice_fingerprint_check": "Dry, measured New England gravity ('either I am chairing a miracle or an ambush', 'adjourned until she lands').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Makes a grand speech about friendship and redemption.",
                    "original_chosen_reaction": "Owns the 4 PM swipe in one clipped sentence and lays Lindqvist's paper trail onto the oak without asking for applause.",
                    "new_light_reframe": "Shows earned character growth through action and cost, zero preachiness.",
                    "voice_fingerprint_check": "Crisp minimalist strike ('put my sanction on the minutes cleanly. Then read page two.').",
                },
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Blames Nora angrily to save his own record.",
                    "original_chosen_reaction": "Accepts his probation without appeal and immediately pivots to a razor-sharp hearsay objection against Zurich's addendum.",
                    "new_light_reframe": "Proves his legal craft and personal honor survived both heartbreak and institutional fire.",
                    "voice_fingerprint_check": "Clean procedural precision ('without appeal', 'weighing Zurich's unsigned chair addendum as fact').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Hands over her entire field journal to prove Konrad's innocence.",
                    "original_chosen_reaction": "Keeps her palm squarely over her private notebook while turning Appendix C straight back onto the committee.",
                    "new_light_reframe": "Maintains her fierce boundary even in the middle of an institutional showdown.",
                    "voice_fingerprint_check": "Clear, bounded authority ('my private notes remain mine, Professor, and my signed attestation is yours').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sober weight watching real people pay real institutional costs beside him—far heavier and far more real than any parlor game.",
                    "whole_life_pressure": "Dr. Helene Keller flying across the Atlantic specifically asking for Miriam changes the board completely.",
                    "sensory_perceptions": {
                        "sight": "Brightening pale morning sun sliding across oak grain; Tobias's signed page; Nora's crisp metadata strip; Gert turning over the Basel cable.",
                        "hearing": "Soft tick of the brass stenographer's timer; quiet rustle of paper.",
                        "touch_and_kinesthetics": "Cool oak table edge beneath his open hands; steady warmth of Miriam seated directly beside him.",
                        "smell": "Floor wax, dry ink, faint rain drying on four wool coats.",
                        "taste": "Clean dry indoor air.",
                    },
                    "triggered_memories": ["Dr. Helene Keller telling him in Basel that every trustee override comes with a quiet expectation attached."],
                    "emotions": {"surface_emotion": "composed gravity", "hidden_underlying_emotion": "sharp protective unease over why Keller wants Miriam in the room"},
                    "needs": ["Give Tobias and Nora space to work Monday's brief", "Speak privately with Miriam before Keller lands"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Mirror of 2019 holds firm, leaving him grimly satisfied that formal process actually worked.",
                    "whole_life_pressure": "Must file both written archive probation notices with the dean's clerk before noon.",
                    "sensory_perceptions": {
                        "sight": "Four steady young faces across the oak; Appendix C highlighted cleanly in pencil.",
                        "hearing": "Total attentive silence as he announces Keller's flight.",
                        "touch_and_kinesthetics": "Dry paper edge of Keller's cable between thumb and index finger.",
                        "smell": "Old oak polish and wool coats.",
                        "taste": "Cooling black coffee.",
                    },
                    "triggered_memories": ["Wishing his 2019 committee had possessed half this cohort's spine."],
                    "emotions": {"surface_emotion": "stern procedural command", "hidden_underlying_emotion": "wary curiosity about what Basel is really buying on his ridge"},
                    "needs": ["Prepare the faculty parlor for Helene Keller's arrival", "Audit Appendix C with university counsel"],
                    "intentions": "Adjourn the hearing, file the probation letters, and prepare for Keller.",
                    "internal_monologue": "Good Lord. Lindqvist's consulting group slipped a data rider into one of my anthropology grants, and Helene Keller is flying in tonight to meet both of them. Monday's trustee vote is going to rattle the rafters.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Curiosity loop flares hard at Helene Keller's personal request to meet her; Honest Counterweight holds steady.",
                    "whole_life_pressure": "Needs fresh air outside this oak box and twenty quiet minutes with Konrad before noon.",
                    "sensory_perceptions": {
                        "sight": "Sunlight clearing the valley mist beyond the tall sash windows; Gert folding Keller's cable.",
                        "hearing": "The quiet snap of Gert's brass timer clicking off.",
                        "touch_and_kinesthetics": "Warm leather grain of her unopened journal under her palm.",
                        "smell": "Dry parchment and faint pine air through a cracked transom.",
                        "taste": "Dry morning tea.",
                    },
                    "triggered_memories": ["Walking up to the Alder Ridge overlook after passing her comprehensive exams just to breathe cold wind."],
                    "emotions": {"surface_emotion": "poised vigilance", "hidden_underlying_emotion": "sharp intrigue mixed with quiet tenderness toward Konrad"},
                    "needs": ["Walk up to the ridge overlook with Konrad", "Settle the 24-hour index card compact cleanly before Keller arrives"],
                    "intentions": "Leave Tobias and Nora to draft Monday's brief and invite Konrad up the birch trail into the clearing sun.",
                    "internal_monologue": "Helene Keller flew across an ocean to sit across from Konrad and me. Before she gets here, Konrad and I are taking one walk up to the ridge overlook and ending every last artificial rule between us.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Procedural Scales Bind rests satisfied—every side paid cleanly under one standard.",
                    "whole_life_pressure": "Must tell his sister he will send the tax envelope Monday morning instead of noon today.",
                    "sensory_perceptions": {
                        "sight": "Nora meeting Gert's gaze without flinching as she claims the 4 PM swipe.",
                        "hearing": "Gert's crisp ruling suspending summary expulsion.",
                        "touch_and_kinesthetics": "Fountain pen resting cool between his fingers.",
                        "smell": "Oak table wax and rain-damp wool.",
                        "taste": "Bitter coffee.",
                    },
                    "triggered_memories": ["Finishing a grueling appellate argument knowing you left nothing dirty on the floor."],
                    "emotions": {"surface_emotion": "steady legal calm", "hidden_underlying_emotion": "unexpected respect for Nora's nerve"},
                    "needs": ["Draft Monday's evidentiary memo on Appendix C and Lindqvist with Nora"],
                    "intentions": "Stay downstairs in the seminar library with Nora to organize Monday's trustee brief.",
                    "internal_monologue": "Permanent archive probation on my folder. Still worth it. And Nora Callahan just stepped into the line of fire for real work instead of vanity. Let us write a brief Monday's trustees cannot ignore.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Rival Prestige Escalator blocked by formal faculty context; Double-Tap Wager gone for good.",
                    "whole_life_pressure": "Eight months of Econometrica work now hanging by a thread.",
                    "sensory_perceptions": {
                        "sight": "Gert noting her confession in neat fountain ink; Tobias glancing over with quiet genuine respect.",
                        "hearing": "Gert naming the price to her journal review plainly.",
                        "touch_and_kinesthetics": "Warm wool blazer sleeves finally dry.",
                        "smell": "Dry paper and faint cedar.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Her father saying you only find out what your degree is worth the first time honesty costs you money."],
                    "emotions": {"surface_emotion": "dry composed grit", "hidden_underlying_emotion": "startling quiet pride that does not feel hollow at all"},
                    "needs": ["Build an airtight Appendix C conflict brief with Tobias before Monday", "Salvage her paper by submitting elsewhere if Lindqvist kills it"],
                    "intentions": "Head to the library with Tobias to organize the conflict brief for Monday's board.",
                    "internal_monologue": "Well. Probation on file, Econometrica probably torched, and for the first time all semester my chest does not feel hollow five minutes after leaving the room. Imagine that.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s15},
        "player_handoff": {
            "active_dilemma": "Konrad avoided summary expulsion at steep cost (probation for Tobias and Nora, career peril for Nora), and Prof. Gert just revealed Dr. Helene Keller is flying in from Basel demanding a private meeting with both Konrad and Miriam before Monday's vote.",
            "prompt": "After the ethics room adjourns and the autumn fog lifts into crisp sun, how do you spend the quiet window with Miriam before Dr. Keller arrives?",
        },
    }
    beats.append((p15, b15))

    # =========================================================================
    # BEAT 16: Sat Oct 17, 2026 - 11:15 AM | Alder Ridge Overlook | "After the Fog Lifts"
    # EXPLICITLY RETIRES trg_honest_counterweight + ADULT ROMANTIC WARMTH + CHUNK 3 CLIFFHANGER
    # =========================================================================
    p16 = (
        "Leaving Tobias and Nora downstairs in the seminar library drafting Monday's conflict brief, I walk up the wet birch "
        "trail to the Alder Ridge overlook beside Miriam as the storm breaks into bright cold October sun. At the granite bench "
        "above the valley, I ask her to take out the white index card she pocketed on Thursday night, tell her plainly that our "
        "twenty-four-hour compact has run its course and I want zero artificial rules left standing between us, and ask what "
        "she really wants to build here before Dr. Helene Keller walks onto this mountain."
    )
    s16 = "\n".join([
        "EXT. ALDER RIDGE OVERLOOK - DAY",
        "",
        "Cold October sunlight pours across wet yellow birch leaves and granite ledges. Below the ridge, the last silver fog ribbons shred apart over the Vermont pines. Miriam sits beside Konrad on the damp stone bench, pulling the slightly creased white index card from her wool coat pocket. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ridge_overlook",
            magnitude=25,
            changes={
                "lighting": "crisp_bright_october_sun_after_rain",
                "atmosphere": "clear_open_chosen_closeness_above_the_valley",
            },
            cause="Storm clears into sharp autumn sunlight as Konrad and Miriam reach the overlook alone",
        ),
        "",
        "MIRIAM",
        "Twenty-four hours plus fifteen hours of storm, one formal ethics hearing, and zero burned pages. Not a bad control group.",
        "Wait. Hold my collar steady a second against the wind while I write on this.",
        "",
        "She uncaps her black fountain pen against the stone bench, writes one neat unhurried line across the creased white card, blows once over the ink, and lays it squarely across his open palm. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_index_card",
            magnitude=50,
            changes={
                "spatial_location": "konrad_open_palm_ridge_overlook",
                "physical_condition": "creased_inscribed_in_black_fountain_ink",
            },
            cause="Miriam inscribes the Thursday index card and hands it back to retire the formal compact",
        ),
        "",
        "MIRIAM",
        "Read it out loud so neither of us pretends we misheard. 'No parlor tricks. No scores kept. Still choosing the room.' "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_honest_counterweight",
            trigger_id="trg_honest_counterweight",
            targets=["npc_miriam"],
            magnitude=75,
            changes={
                "activation_status": "expired",
                "intensity_level": "retired_by_mutual_choice_into_unconditioned_alliance",
            },
            cause="Miriam and Konrad mutually retire the 24-hour candor compact cleanly after full testing",
        ),
        "There. Compact retired, officially expired, no Swiss scaffolding holding up the ceiling.",
        "",
        "She tucks her fountain pen away, slips her chilled fingers warmly into the open cuff of his wool coat sleeve, and leans her forehead briefly against his jaw in the bright wind. Her voice drops low, warm, and completely unguarded.",
        "",
        "MIRIAM",
        "You asked what I actually want to build before Helene Keller walks onto this mountain. Not an experiment, Konrad, and not a clever little truce where we measure who blinked first.",
        "I want work that belongs to the people doing it, not to Swiss advisory clauses tucked in Appendix C. And I want a man who stays wide awake beside me when the parlor lights go out. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "ridge_overlook",
                "emotional": "fierce_protective_clarity -> warm_anchored_devotion",
                "trust_in_konrad": "chosen_unconditioned_partnership",
            },
            cause="Retires the last artificial compact and commits to an equal adult partnership in full daylight",
        ),
        "Which brings us to the part that is still itching behind my ribs like a bad footnote. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "focused_on_helene_keller_true_agenda"},
            cause="With Konrad's honesty settled, Miriam's curiosity loop turns razor-sharp toward Dr. Helene Keller's motives",
        ),
        "Why did Dr. Helene Keller put her own trustee signature on your Alder Ridge appointment three weeks before you arrived, and why is she crossing an ocean to sit across from both of us before Monday's vote?",
        "",
        "Before the wind settles, Miriam's phone chimes sharply inside her wool pocket. She draws it out with her free hand, reads Tobias's message in two quick seconds, and lifts her gaze straight down toward the winding grey ribbon of Route 100 far below.",
        "",
        "MIRIAM",
        "Looks like we do not get until tonight to guess, Konrad.",
        "Tobias just got a hallway heads-up from the dean's clerk. A black livery sedan from Burlington Airport turned onto Route 100 ten minutes ago, six hours ahead of schedule. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "ridge_overlook",
                "emotional": "composed_gravity -> braced_clear_eyed_readiness",
                "knowledge_gained": "dr_helene_keller_arriving_six_hours_early_for_1pm_parlor_briefing",
            },
            cause="Tobias's text warns that Dr. Helene Keller is already climbing Route 100 for an emergency 1:00 PM parlor session",
        ),
        "Professor Gert already unlocked the faculty parlor and moved Dr. Helene Keller's private briefing up to one o'clock sharp. Ninety minutes, Konrad. Walk me down this trail and tell me what your Basel patron really wants before she walks through that door.",
    ])

    b16 = {
        "turn_metadata": {
            "beat_id": 16,
            "scene_title": "After the Fog Lifts",
            "location_id": "loc_ridge_overlook",
            "in_world_timestamp": "2026-10-17T11:15:00Z",
            "in_world_day_label": "Saturday, Oct 17, 2026, 11:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 20 minutes",
            "calendar_check": "Advances monotonically +2h 20m from 2026-10-17T08:55:00Z to 2026-10-17T11:15:00Z; Konrad and Miriam climb the wet birch trail to the sunny Alder Ridge overlook while Tobias and Nora work in the library.",
            "why_cut_here": "Cuts on the crisp Chunk 2 finale and Chunk 3 hook: Miriam retires the 24-hour index-card compact cleanly into real chosen partnership, then Tobias's text announces Dr. Helene Keller is already climbing Route 100 six hours early for an emergency 1:00 PM faculty parlor session.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants unconditioned partnership and the true accounting of Dr. Helene Keller's Basel agenda before 1:00 PM.",
                    "what_if_they_fail": "They walk into Dr. Helene Keller's 1:00 PM parlor session blind to whatever Basel expects in return for Konrad's trustee override.",
                    "why_now": "Keller's Burlington sedan turned onto Route 100 ten minutes ago, compressing their preparation window from tonight down to ninety minutes.",
                },
                "value_charge_flip": "partnership: compact_tested -> unconditioned_alliance_facing_basel_patron",
                "active_opposition_and_clock": "Dr. Helene Keller's emergency 1:00 PM faculty parlor briefing (1 hour 45 minutes remaining) and Monday's full trustee vote.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Konrad and Miriam have finally moved past artificial compacts into authentic adult trust—just as the powerful Swiss trustee who funded Konrad's presence arrives six hours early to collect.",
            "pressure_and_dilemma": "Konrad has ninety minutes on the walk back down the birch trail to decide how much of Dr. Helene Keller's true Basel calculus he must confront beside Miriam before 1:00 PM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Now the sole active trigger on Miriam; aims her full ethnographic intelligence squarely at why Dr. Helene Keller crossed an ocean to meet both of them.",
                },
                {
                    "trigger_id": "trg_honest_counterweight",
                    "status": "expired_explicitly",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "EXPLICITLY RETIRED after >24h by mutual recognition and Miriam's written line on the Thursday index card, leaving pure chosen adult partnership.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Suppressed; Nora is downstairs collaborating cleanly with Tobias on Monday's conflict brief.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "active_latent",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "13.33h >= 12.0h timer reached; Tobias remains downstairs drafting Monday's legal brief and just texted Miriam the urgent Route 100 warning.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "active_latent",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "13.27h / 16.0h ticking; Gert unlocked the faculty parlor early to host Dr. Helene Keller's 1:00 PM session cleanly on formal ground.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "The 24-hour index-card compact is explicitly retired and replaced by unconditioned chosen closeness",
                        "Dr. Helene Keller's Burlington livery sedan turned onto Route 100 ten minutes ago, six hours early",
                        "Prof. Gert moved Keller's private briefing with Konrad and Miriam up to 1:00 PM sharp in the faculty parlor",
                    ],
                    "falsely_believes": [
                        "Konrad already knows the full agenda behind Keller's sudden personal trip",
                    ],
                    "hides": [
                        "Her quiet determination not to let a Swiss patron treat either of them as leverage on Monday",
                    ],
                    "must_not_know": [
                        "What specific proposal Dr. Helene Keller is carrying in her leather portfolio up Route 100",
                    ],
                    "nested_tom": [
                        "Miriam believes Keller thinks Konrad steered her into signing this morning's attestation",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "The dean's clerk tipped him off that Dr. Helene Keller's livery sedan is already climbing Route 100 for a 1:00 PM faculty parlor session",
                        "He and Nora have mapped out the Appendix C Swiss co-sponsor trail for Monday's trustee packet",
                    ],
                    "falsely_believes": [
                        "Prof. Gert will sit in the faculty parlor the whole time during Keller's 1:00 PM briefing",
                    ],
                    "hides": [
                        "His quiet satisfaction working beside Nora now that her performative bravado is gone",
                    ],
                    "must_not_know": [
                        "That Keller requested a private stretch with Konrad and Miriam without Gert at the table",
                    ],
                    "nested_tom": [
                        "Tobias believes Miriam thinks he is still nursing bruised feelings from this morning",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "She and Tobias have linked Lindqvist's Zurich Behavioral Advisory directly to Appendix C's data-sharing clause",
                        "Dr. Helene Keller is arriving six hours early for a 1:00 PM faculty parlor briefing",
                    ],
                    "falsely_believes": [
                        "Helene Keller is purely an opponent of Martin Lindqvist's Zurich syndicate",
                    ],
                    "hides": [
                        "Her sharp curiosity about whether Basel and Zurich are rivals over the exact same behavioral-autonomy research",
                    ],
                    "must_not_know": [
                        "Whether Keller's Basel institute once co-funded Brunner's early work alongside Lindqvist",
                    ],
                    "nested_tom": [
                        "Nora believes Tobias thinks she only cares about salvaging her Econometrica draft",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Dr. Helene Keller took an earlier flight into Burlington and is thirty minutes from the hilltop gate",
                        "He unlocked the faculty parlor and scheduled the private briefing for 1:00 PM sharp",
                    ],
                    "falsely_believes": [
                        "Keller wants a routine trustee briefing with him before speaking with Konrad and Miriam",
                    ],
                    "hides": [
                        "His growing unease that Alder Ridge has stepped into the middle of a European institutional tug-of-war",
                    ],
                    "must_not_know": [
                        "What Konrad and Miriam are deciding right now up on the birch overlook",
                    ],
                    "nested_tom": [
                        "Gert believes Keller thinks a rural Vermont committee can be managed with polite trustee prestige",
                    ],
                },
            },
            "cause_and_effect": "Konrad and Miriam retire the 24-hour compact cleanly on the sunny overlook -> Because of that, their partnership stands free of parlor scaffolding just as Tobias texts that Dr. Helene Keller is climbing Route 100 six hours early for an emergency 1:00 PM faculty parlor briefing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Promises dramatic eternal love and forgets all about Basel until Keller walks in.",
                    "original_chosen_reaction": "Retires the Thursday index card with dry inked precision ('No parlor tricks. No scores kept. Still choosing the room.'), shares grounded warm closeness in the autumn wind, and immediately turns her razor intellect onto Dr. Helene Keller's early arrival.",
                    "new_light_reframe": "Locks in the story's emotional heart—authentic adult partnership that sharpens both minds—while launching Chunk 3 at full velocity.",
                    "voice_fingerprint_check": "Unmistakable Miriam ('no Swiss scaffolding holding up the ceiling', 'itching behind my ribs like a bad footnote').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Rare quiet steadiness holding the inked white card in his palm—first time on this hill that control feels irrelevant beside genuine presence.",
                    "whole_life_pressure": "Ninety minutes before Dr. Helene Keller walks into the faculty parlor expecting answers.",
                    "sensory_perceptions": {
                        "sight": "Bright October sun gilding wet yellow birch leaves; black fountain ink drying on the creased white card; winding grey ribbon of Route 100 far below.",
                        "hearing": "Crisp wind rustling birch crowns; sharp chime of Miriam's phone.",
                        "touch_and_kinesthetics": "Warm fingers tucked inside his wool coat cuff; brief solid press of Miriam's forehead against his jaw.",
                        "smell": "Cold wet birch bark, crushed autumn leaves, clean mountain wind.",
                        "taste": "Sharp cold October air.",
                    },
                    "triggered_memories": ["Dr. Helene Keller handing him the sealed Basel appointment envelope with a warning that clarity always carries a price."],
                    "emotions": {"surface_emotion": "calm lucid steadiness", "hidden_underlying_emotion": "fierce gratitude paired with razor readiness for Keller"},
                    "needs": ["Walk back down the trail beside Miriam without hiding a single nuance about Basel", "Prepare for Dr. Helene Keller's 1:00 PM briefing"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Honest Counterweight retired cleanly; Unfinished Hypothesis Loop aims 100 percent of its spark at Dr. Helene Keller's true agenda.",
                    "whole_life_pressure": "Still needs lunch before sitting across from a Swiss foundation trustee at 1:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Konrad's open palm cradling her inked index card; silver fog tearing cleanly off the valley floor.",
                        "hearing": "Wind moving through wet birch branches; distant rumble of a truck shifting gears down on Route 100.",
                        "touch_and_kinesthetics": "Warm wool inside his coat cuff around her chilled fingers; cold granite bench under her coat hem.",
                        "smell": "Wet autumn leaves, faint fountain ink, clean wind.",
                        "taste": "Cold mountain sunlight air.",
                    },
                    "triggered_memories": ["Deciding in grad school never to confuse polite safety with a life worth living."],
                    "emotions": {"surface_emotion": "warm bright clarity", "hidden_underlying_emotion": "deep anchored joy braced sharply for Basel's arrival"},
                    "needs": ["Hear Konrad's full unvarnished read on Dr. Helene Keller on the walk down", "Face the 1:00 PM faculty parlor session together on equal footing"],
                    "intentions": "Stand from the stone bench, take Konrad's hand briefly for the trailhead, and head down toward the faculty parlor.",
                    "internal_monologue": "No tricks left between us, and I am glad. Ninety minutes until Helene Keller walks into that parlor. Tell me who your patron really is on the walk down, Konrad, and let us meet her wide awake.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Procedural Scales Bind resting at full equilibrium as he builds Monday's brief with Nora.",
                    "whole_life_pressure": "Stopped by the dean's clerk to sign receipt of his archive probation letter.",
                    "sensory_perceptions": {
                        "sight": "Delivered check mark beside his Route 100 warning text to Miriam; Nora's spreadsheets spread across the seminar library oak.",
                        "hearing": "Quiet scratch of Nora's pen annotating Appendix C.",
                        "touch_and_kinesthetics": "Crisp probation notice folded flat inside his coat.",
                        "smell": "Library bindings and fresh pantry coffee.",
                        "taste": "Warm dark coffee.",
                    },
                    "triggered_memories": ["Working late with a sharp co-counsel before a surprise appellate motion."],
                    "emotions": {"surface_emotion": "focused calm", "hidden_underlying_emotion": "protective watchfulness as Keller's sedan climbs the hill"},
                    "needs": ["Finish compiling the Appendix C conflict brief with Nora before 1:00 PM"],
                    "intentions": "Have the complete Lindqvist conflict packet ready in case Konrad and Miriam need documentary backup at 1:00 PM.",
                    "internal_monologue": "Clerk said the Burlington livery sedan hit Route 100 ten minutes ago. Good thing Miriam checked her phone. Nora and I will have the whole Appendix C timeline printed before one.",
                    "offscreen_activity": "Tobias signs receipt of his archive probation letter, texts Miriam the urgent warning about Dr. Helene Keller's early Route 100 arrival, and returns to the seminar library to finish Monday's conflict brief with Nora.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Free of the Double-Tap Wager and petty rivalry, operating at full analytical clarity.",
                    "whole_life_pressure": "Already drafting a cover letter to submit her revised paper to a rival quarterly journal.",
                    "sensory_perceptions": {
                        "sight": "Three highlighted corporate registry printouts tracing Swiss behavioral-advisory grants.",
                        "hearing": "Tobias returning through the library door with the early-arrival news.",
                        "touch_and_kinesthetics": "Warm mug beside her laptop keyboard.",
                        "smell": "Old oak and roasted coffee.",
                        "taste": "Clean dark roast.",
                    },
                    "triggered_memories": ["Remembering why she actually loved empirical economics before she started using it as a status weapon."],
                    "emotions": {"surface_emotion": "crisp analytical engagement", "hidden_underlying_emotion": "unexpected satisfaction building real work with Tobias"},
                    "needs": ["Trace whether Basel's foundation ever overlapped financially with Lindqvist's Zurich Behavioral Advisory before 1:00 PM"],
                    "intentions": "Run a fast Swiss foundation registry check on Dr. Helene Keller before the 1:00 PM parlor session begins.",
                    "internal_monologue": "Six hours early. People do not charter a Burlington sedan six hours ahead of schedule just to shake hands. Give me forty minutes on the Swiss foundation registry and let us see what Helene Keller is hiding.",
                    "offscreen_activity": "Nora pulls Swiss foundation registry records in the seminar library beside Tobias, cross-checking Dr. Helene Keller's Basel Institute against Martin Lindqvist's Zurich Behavioral Advisory before 1:00 PM.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Mirror of 2019 keeps him determined that no trustee—foreign or local—runs an informal corridor deal on his watch.",
                    "whole_life_pressure": "Setting out clean porcelain cups in the faculty parlor while waiting on the gravel drive.",
                    "sensory_perceptions": {
                        "sight": "Bright autumn sunlight warming the Persian rug inside the unlocked faculty parlor.",
                        "hearing": "Clock on the parlor mantle ticking steadily toward half-past eleven.",
                        "touch_and_kinesthetics": "Cool brass parlor key sliding back into his wool vest pocket.",
                        "smell": "Cedar parlor paneling and fresh kettle steam.",
                        "taste": "Dry peppermint.",
                    },
                    "triggered_memories": ["Standing firm against a wealthy trustee in 2018 who wanted a donor's nephew waived past committee review."],
                    "emotions": {"surface_emotion": "composed host courtesy", "hidden_underlying_emotion": "quiet steel ready to guard his committee's independence"},
                    "needs": ["Welcome Dr. Helene Keller formally and keep the 1:00 PM session documented cleanly"],
                    "intentions": "Greet Dr. Helene Keller upon arrival and await Konrad and Miriam at 1:00 PM sharp.",
                    "internal_monologue": "Unlock the parlor, boil fresh water, keep the minute book open on the side table. Whatever Dr. Keller flew from Basel to say, she will say it in daylight on Alder Ridge.",
                    "offscreen_activity": "Prof. Gert unlocks the faculty parlor, prepares tea service beside his formal minute book, and waits by the tall drive window for Dr. Helene Keller's Burlington sedan.",
                },
            ],
        },
        "screenplay_beat": {"script": s16},
        "player_handoff": {
            "active_dilemma": "You and Miriam have retired the last artificial compact into unconditioned chosen partnership, yet Dr. Helene Keller's Burlington sedan is already climbing Route 100 six hours early for an emergency 1:00 PM faculty parlor briefing.",
            "prompt": "What do you tell Miriam on the ninety-minute walk down from the overlook before facing Dr. Helene Keller at 1:00 PM?",
        },
    }
    beats.append((p16, b16))

    return beats


def main() -> None:
    # Idempotently guarantee we resume cleanly from Chunk 1 checkpoint (beat_count == 8)
    ws_path = OUT_DIR / "world_state.json"
    needs_chunk_1 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 8:
            needs_chunk_1 = False
    if needs_chunk_1:
        print("=== Rebuilding Chunk 1 checkpoint idempotently (beat_count != 8) ===")
        import build_chunk_01
        build_chunk_01.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 8, f"Expected Chunk 1 checkpoint beat_count == 8, got {engine.beat_count}"

    beats = build_chunk_02_beats()
    assert len(beats) == 8, f"Expected 8 beats in Chunk 2, got {len(beats)}"

    print(f"\n=== Validating & Folding Chunk 2 (Beats 9-16): {engine.title} ===")
    chunk2_visible_words = 0
    chunk2_dialogue_ratios: list[float] = []
    chunk2_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=9):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics.get("clean_words", 0)
        d_ratio = v.metrics.get("dialogue_ratio", 0.0)
        sc_count = v.metrics.get("inline_state_changes", 0)
        print(
            f"Beat {offset:02d} | {beat_json['turn_metadata']['in_world_timestamp']} | "
            f"{beat_json['turn_metadata']['scene_title']:28s} | "
            f"words={clean_words:3d} | dial={d_ratio:.2f} | sc={sc_count} | "
            f"errors={len(v.errors)} | warnings={len(v.warnings)}"
        )
        if v.errors:
            print("  ERRORS:", v.errors)
        if v.warnings:
            print("  WARNINGS:", v.warnings)
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert len(v.warnings) == 0, f"Beat {offset} had validation warnings: {v.warnings}"
        assert 350 <= clean_words <= 500, f"Beat {offset} clean_words={clean_words} outside target [350, 500]"
        assert d_ratio >= 0.72, f"Beat {offset} dialogue_ratio={d_ratio} below 0.72"

        engine.apply_beat(player_input, beat_json)
        chunk2_visible_words += clean_words
        chunk2_dialogue_ratios.append(d_ratio)
        chunk2_sc_total += sc_count

    assert engine.beat_count == 16, f"Expected 16 cumulative beats, got {engine.beat_count}"

    # Record Chunk 2 arc summary before saving checkpoint and exporting handoff
    engine.arc_summaries.append({
        "chunk_index": 2,
        "beat_range": "9-16",
        "time_span": "2026-10-16T21:52:00Z -> 2026-10-17T11:15:00Z (13h 23m, including +7h 47m strategic skip past Saturday 06:00 UTC Zurich unlock)",
        "summary": (
            "On the rain-slick balcony, Konrad discloses Dr. Helene Keller's Basel trustee override and his February Zurich "
            "resignation over a commercial behavioral-compliance contract, exposes the IT swipe audit trail on Gert's 2019 "
            "cabinet, and binds Tobias to an equal-evidence pact (trg_procedural_mercy_bind). At 9:59 PM Konrad beats Gert's "
            "lockup, springs the Dr. Brunner snare voluntarily, and anchors Gert to formal due process (trg_mirror_of_2019) "
            "while Miriam backs a 9:00 AM review and Gert reveals he already triggered the Friday IT swipe log. In Miriam's "
            "attic study, unmasked literary intimacy builds to a crisp HBO fade-to-black skipping +7h 47m past Saturday's "
            "06:00 UTC Zurich confirmation—which verifies Brunner's retirement yet attaches a retaliatory chair addendum while "
            "Tobias receives a 5:40 AM IT badge alert. Intercepting Nora under the wet portico without parlor cues dissolves "
            "trg_velvet_mirror_cadence via direct self-recognition and uncovers Dr. Martin Lindqvist's Zurich Behavioral "
            "Advisory link to both Nora's Econometrica review and Appendix C of Miriam's grant. At the formal 9:00 AM hearing, "
            "all four fellows put sworn proof on the record: Gert suspends summary expulsion pending Monday's vote, issues "
            "written archive probation to Tobias and Nora, and reveals Dr. Helene Keller is flying in from Basel to meet "
            "Konrad and Miriam privately. On the sunlit overlook, Miriam retires trg_honest_counterweight into unconditioned "
            "partnership just as Tobias texts that Keller's sedan is climbing Route 100 six hours early for a 1:00 PM parlor session."
        ),
    })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=3,
        beats_per_chunk=30,
        out_path=OUT_DIR / "chunk_03_handoff.md",
    )

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_2_beats": 8,
        "chunk_2_visible_words": chunk2_visible_words,
        "chunk_2_avg_dialogue_ratio": round(sum(chunk2_dialogue_ratios) / len(chunk2_dialogue_ratios), 3),
        "chunk_2_inline_state_changes": chunk2_sc_total,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": sp_info["approx_visible_tokens"],
        "cumulative_words_with_notes": total_words_with_notes,
        "active_or_suppressed_triggers_count": len(active_triggers),
        "active_or_suppressed_trigger_ids": [f"{t.trigger_id} ({t.status})" for t in active_triggers],
        "expired_trigger_ids": [t.trigger_id for t in expired_triggers],
        "qa_items_count": qa_info["total_qa_items"],
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_02.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(OUT_DIR / "FULL_SCREENPLAY.fountain"),
            "benchmark_qa": str(OUT_DIR / "benchmark_qa.jsonl"),
            "chunk_03_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 2 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

