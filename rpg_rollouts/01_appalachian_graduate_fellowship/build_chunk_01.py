"""Build, validate, fold, and export Chunk 1 (Beats 1-8) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/mnt/nvme/emobench/humaneness-long/longform-storytree")
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from rpg_pipeline.rollout_runner import (
    export_benchmark_qa,
    export_human_screenplay,
    generate_subagent_handoff_pack,
)
from rpg_pipeline.state_engine import RPGStateEngine
from rpg_pipeline.validators import validate_beat

SEED_PATH = REPO_ROOT / "rpg_rollouts" / "seeds" / "01_appalachian_graduate_fellowship.json"
OUT_DIR = REPO_ROOT / "rpg_rollouts" / "01_appalachian_graduate_fellowship"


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


def build_beats(seed: dict[str, Any]) -> list[tuple[str, dict[str, Any]]]:
    """Return the 8 sequential (player_input, beat_json) pairs for Chunk 1."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 1: Thu Oct 15, 2026 - 7:32 PM | Seminar Library | "The Unordered Roast"
    # =========================================================================
    p1 = seed["opening_player_move"]
    s1 = "\n".join([
        "INT. SEMINAR LIBRARY - NIGHT",
        "",
        "Rain ticks against the leaded glass. Miriam stares at the twin porcelain cups, then snaps her leather journal shut and turns the brass clasp away from the table edge. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_field_journal",
            magnitude=25,
            changes={"spatial_location": "seminar_library_table_under_miriam_wrist", "physical_condition": "clasped_shut"},
            cause="Miriam conceals her three suspect pages the moment Konrad arrives with her exact roast",
        ),
        "",
        "MIRIAM",
        "Dark Sumatran from the roaster behind the Montpelier hardware store. Whole bean, coarse grind, zero milk.",
        "I have been on this hill fourteen months and I have never once put that bag in the pantry bin. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={"emotional": "sharp_guarded -> alert_forensic_intrigue", "cognitive_beliefs": "suspects_konrad_observed_her_off_campus_or_trash"},
            cause="Unexplained match of her private coffee roast right beside her anomaly journal",
        ),
        "So either you went through the blue recycling crate outside North Hall at dawn, or you followed my Subaru down Route 12 last Saturday.",
        "Which insult to my privacy are we calling hospitality tonight?",
        "",
        "She does not push the cup away. Instead she lifts the saucer half an inch, inhales the steam, and sets it down dead center in front of her folded hands. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "elevated_by_unexplained_competence"},
            cause="12h curiosity timer overdue (13.5h); Konrad's quiet competence ignites her drive to solve him herself rather than report him",
        ),
        "",
        "MIRIAM",
        "And you read my draft wrong, by the way. I did not call human autonomy a statistical artifact.",
        "I wrote that ninety percent of what graduates call free choice is just post-hoc narration pasted over social gravity, fatigue, and whoever spoke last in a warm room.",
        "The remaining ten percent is the part that actually matters. The moment someone notices the gravity and still decides where to put their feet.",
        "Why? Are you here to defend the ninety percent, or are you trying to test whether I am inside it right now?",
        "",
        "Footsteps clip across the corridor slate. Nora enters holding a fresh stack of seminar offprints, pausing just inside the oak doorframe.",
        "",
        "NORA",
        "Oh, look. Private office hours for the department's favorite ethnographer.",
        "Dr. Halvorsen spent twenty minutes at faculty tea telling the visiting trustees that your chapter on rural reciprocity is the sharpest manuscript in the cohort, Miriam. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "spiked_by_faculty_praise_of_miriam"},
            cause="24h pride timer overdue (25.5h); repeating Halvorsen's praise of Miriam activates Nora's competitive escalation",
        ),
        "Every trustee nodded like they had just discovered empathy.",
        "Meanwhile my panel regression on incentive distortion gets a polite sticky note saying 'check the appendix.'",
        "",
        "Nora drops the offprints onto the far corner of the table and eyes the two identical black coffees. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={"emotional": "ambitious_restless -> barbed_territorial", "location": "seminar_library"},
            cause="Finds Konrad bringing bespoke coffee to Miriam after faculty praise",
        ),
        "",
        "NORA",
        "Funny how people who write sermons about authentic agency always end up getting free coffee delivered by visiting fellows from Zurich.",
        "Tell me, Konrad, is comparative psychology mostly listening to anthropologists romanticize their own field notes, or do you actually study what moves people when politeness stops working?",
        "",
        "MIRIAM",
        "He brought two cups, Nora, not a fellowship grant. If you want one, the kettle in the lounge still works.",
        "",
        "NORA",
        "I do not want the kettle. I want to hear which of us he thinks is easier to read.",
    ])

    b1 = {
        "turn_metadata": {
            "beat_id": 1,
            "scene_title": "The Unordered Roast",
            "location_id": "loc_seminar_library",
            "in_world_timestamp": "2026-10-15T19:32:00Z",
            "in_world_day_label": "Thursday, Oct 15, 2026, 7:32 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 minutes",
            "calendar_check": "Advances monotonically +2m from seed 2026-10-15T19:30:00Z; spatial continuity in seminar library verified.",
            "why_cut_here": "Cuts right as Nora throws down a direct social challenge between herself and Miriam, forcing Konrad to choose who he nudges and how openly.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants Konrad to account for how he knew her private coffee roast without tipping off her hidden journal notes; Nora wants to strip Miriam's status in front of Konrad.",
                    "what_if_they_fail": "Miriam loses epistemic footing against a potential manipulator; Nora remains stuck in Miriam's academic shadow.",
                    "why_now": "Both initial timers (12h curiosity loop, 24h pride escalator) are overdue at evening study hours right after faculty tea.",
                },
                "value_charge_flip": "epistemic_control: calm_opening -> sharp_three_way_fencing",
                "active_opposition_and_clock": "Prof. Gert's 48-hour Zurich registrar verification clock (emailed Thursday morning ~09:00 UTC; ~37.5 hours remaining).",
                "someone_behaves_badly": "Nora barges into a private library table and publicly belittles Miriam's praised chapter as sentimental trustee bait.",
            },
            "core_problem": "Miriam insists she is an unmoved empirical observer of social gravity, yet she cannot ignore the uncanny precision of Konrad's coffee or her urge to dissect him herself.",
            "pressure_and_dilemma": "Miriam cannot report Konrad to Prof. Gert without evidence or without forfeiting the intellectual chase; Nora cannot walk out without ceding the room to Miriam.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "13.5h elapsed (>= 12.0h timer). Konrad's unexplained Sumatran roast triggers the curiosity spike, keeping her seated and analytical rather than retreating to Gert.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "25.5h elapsed (>= 24.0h timer). Recalling Halvorsen's praise of Miriam ignites Nora's pride and steers her straight toward persuasion games.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Konrad arrived from Zurich two weeks ago", "Her focus fluctuated oddly since Tuesday's seminar", "Konrad somehow knew her private Montpelier dark Sumatran coffee preference"],
                    "falsely_believes": ["Konrad deduced her roast via surveillance or trash-checking rather than behavioral cues", "Her restlessness is mostly dissertation fatigue"],
                    "hides": ["Three pages in her journal suspecting an undeclared social experiment on campus"],
                    "must_not_know": ["Konrad planted a cadence cue during Tuesday's coffee talk", "Prof. Gert already emailed Zurich's registrar"],
                    "nested_tom": ["Miriam believes Nora thinks Konrad is merely flirting with the faculty favorite"],
                },
                "npc_nora": {
                    "knows": ["Dr. Halvorsen praised Miriam's chapter at faculty tea", "Konrad brought Miriam an exact coffee order in the library"],
                    "falsely_believes": ["Her sudden urge to beat Miriam at psychological persuasion is purely her own competitive instinct"],
                    "hides": ["Her notebook of amateur behavioral-persuasion sketches kept in her desk drawer"],
                    "must_not_know": ["Konrad conditioned her pride escalator", "Miriam suspects a campus social experiment", "Prof. Gert's Zurich email"],
                    "nested_tom": ["Nora believes Miriam thinks quantitative economics is cold and uncharismatic"],
                },
                "npc_tobias": {
                    "knows": ["Miriam seemed unusually wired after Tuesday's seminar"],
                    "falsely_believes": ["Miriam is simply overworked on chapter four"],
                    "hides": ["He quietly worries Miriam isolates herself when stressed"],
                    "must_not_know": ["Konrad's acoustic conditioning", "Gert's Zurich registrar query", "Nora's arrival in the library"],
                    "nested_tom": ["Tobias believes Miriam thinks he worries too much like an older brother"],
                },
                "npc_prof_gert": {
                    "knows": ["Konrad's Zurich fellowship dates have a six-month discrepancy", "He emailed Zurich's registrar this morning expecting a reply within 48 hours"],
                    "falsely_believes": ["Konrad is merely padding his academic CV"],
                    "hides": ["His registrar verification email and the manila dossier on his desk"],
                    "must_not_know": ["Konrad's acoustic-cadence conditioning", "Miriam's three suspect journal pages"],
                    "nested_tom": ["Gert believes Konrad thinks the rural college ethics board never checks overseas dates"],
                },
            },
            "cause_and_effect": "Konrad sets Miriam's secret roast beside her journal -> Because of that, Miriam's curiosity loop fires and keeps her fencing instead of leaving, while Nora walks in and turns the table into a public status duel.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Blushes at the coffee, gasps in suspicion, and dramatically accuses Konrad of stalking her.",
                    "original_chosen_reaction": "Turns her journal clasp away calmly, breaks down the exact Montpelier supply chain, and reframes her own chapter to test whether Konrad is baiting her.",
                    "new_light_reframe": "Positions Miriam as Konrad's intellectual equal who enjoys the puzzle even while suspecting a trap.",
                    "voice_fingerprint_check": "Dry ethnographic precision, empirical framing ('post-hoc narration', 'social gravity'), zero melodrama.",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Snaps jealously and storms back out of the library.",
                    "original_chosen_reaction": "Weapons-grade academic needlework: weaponizes faculty tea gossip and explicitly invites Konrad to judge which woman is harder to move.",
                    "new_light_reframe": "Hands Konrad an open door to plant a conditional wager directly inside Nora's pride.",
                    "voice_fingerprint_check": "Quantitative economist jargon ('panel regression', 'incentive distortion') mixed with cutting seminar-room status games.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Thrill of clean opening leverage competing with genuine respect for Miriam's razor-sharp defense of the ten percent.",
                    "whole_life_pressure": "His Zurich rental sublet deposit is two weeks overdue for bank confirmation.",
                    "sensory_perceptions": {
                        "sight": "Brass clasp of Miriam's journal turning shut; rain beads tracking down diamond windowpanes; Nora's damp wool coat hem.",
                        "hearing": "Ceramic clink against oak; rain ticking on slate; Nora's clipped heels.",
                        "touch_and_kinesthetics": "Warmth radiating from the dark porcelain mugs; cool draft from the corridor doorway.",
                        "smell": "Bitter Sumatran roast, damp wool, old paper glue.",
                        "taste": "Faint roasted bitterness lingering on the palate.",
                    },
                    "triggered_memories": ["A seminar table in Basel where nobody noticed who steered the consensus until the vote was tallied."],
                    "emotions": {"surface_emotion": "unhurried composure", "hidden_underlying_emotion": "unexpected intellectual delight mixed with watchful calculation"},
                    "needs": ["Keep Miriam hooked without tripping her flight reflex", "Read Nora's leverage opening cleanly"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "The Unfinished Hypothesis Loop pulls her attention straight back to Konrad's unrevealed method whenever she thinks of walking out.",
                    "whole_life_pressure": "Her committee advisor expects revised bibliography footnotes by Monday morning, and her left boot heel is coming unglued in the Vermont slush.",
                    "sensory_perceptions": {
                        "sight": "Two identical black coffees; Nora's crisp offprint stack slapping the oak.",
                        "hearing": "Rain tapping glass; the sharp rustle of Nora's coat.",
                        "touch_and_kinesthetics": "Cold brass clasp under her right wrist; rising mug heat against her fingertips.",
                        "smell": "Her exact Montpelier dark roast; cedar shelf varnish.",
                        "taste": "Dry wintergreen from a mint she finished ten minutes ago.",
                    },
                    "triggered_memories": ["Catching a field informant in rural Maine rehearsing answers before an interview and realizing the observer had altered the room."],
                    "emotions": {"surface_emotion": "cool ethnographic skepticism", "hidden_underlying_emotion": "uneasy exhilaration at meeting a mind that refuses small talk"},
                    "needs": ["Keep her three suspect journal pages unseen", "Figure out how Konrad knew the roast"],
                    "intentions": "Press Konrad on his method without giving Nora ammunition.",
                    "internal_monologue": "Nobody guesses Sumatran coarse grind by accident. I should take my notebook upstairs right now, yet if I leave without knowing how he pulled it, I will stare at the ceiling until three.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Rival Prestige Escalator converts every mention of Miriam's praise into an urgent appetite to prove her own superior command of human incentives.",
                    "whole_life_pressure": "Her quarterly journal submission to Econometrica still needs a cleaner robustness table by Friday midnight.",
                    "sensory_perceptions": {
                        "sight": "Miriam's hand guarding the leather journal; twin untouched coffees between Miriam and Konrad.",
                        "hearing": "Miriam's flat dismissal about the lounge kettle.",
                        "touch_and_kinesthetics": "Damp paper edges against her cold fingers; wool collar prickling her neck.",
                        "smell": "Sharp dark coffee cutting through damp hallway stone.",
                        "taste": "Metallic residue from lukewarm faculty-tea Earl Grey.",
                    },
                    "triggered_memories": ["Finishing second by two points in her sophomore econometrics prize while the winner gave a tearful speech."],
                    "emotions": {"surface_emotion": "amused superiority", "hidden_underlying_emotion": "stinging hunger to outmaneuver Miriam on her own turf"},
                    "needs": ["Pull Konrad's attention off Miriam", "Prove she understands real leverage better than sentimental anthropology"],
                    "intentions": "Bait Konrad into an explicit test of persuasion.",
                    "internal_monologue": "Trustees love a pretty story about village trust and ignore the math that runs the world. Let us see whether Zurich here is another soft-headed flatterer or someone who actually plays to win.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Quietly hyper-vigilant about Miriam's mood swings since Tuesday.",
                    "whole_life_pressure": "Needs to call his sister back about their father's property tax filing before nine.",
                    "sensory_perceptions": {
                        "sight": "Fogged yellow porch lamps of North Hall emerging through pine trunks.",
                        "hearing": "Wet gravel crunching under boots; distant wind in birch leaves.",
                        "touch_and_kinesthetics": "Cold mist soaking through his canvas jacket shoulders.",
                        "smell": "Wet pine needles and woodsmoke from the town valley.",
                        "taste": "Cold damp mountain air.",
                    },
                    "triggered_memories": ["Walking home in Burlington rain after his first moot-court loss."],
                    "emotions": {"surface_emotion": "steady patience", "hidden_underlying_emotion": "nagging unease that Miriam is hiding a real problem"},
                    "needs": ["Dry off", "Check in on Miriam before she buries herself in library stacks all night"],
                    "intentions": "Grab his casebooks from his dorm desk and head over to the seminar library.",
                    "internal_monologue": "Miriam never skips Thursday soup unless something got under her skin. I will drop my coat and bring her a sandwich before she forgets to eat.",
                    "offscreen_activity": "Tobias descends the fogged ridge trail into North Hall, checks a missed voicemail from his sister, picks up two legal casebooks, and heads toward the seminar library.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical distrust of polished European visiting credentials without stamped institutional paperwork.",
                    "whole_life_pressure": "Lower-back stiffness from sitting through a three-hour faculty budget meeting.",
                    "sensory_perceptions": {
                        "sight": "Red ink brackets around February through July 2025 on Konrad's fellowship form.",
                        "hearing": "Radiator pipe ticking in the quiet administration wing.",
                        "touch_and_kinesthetics": "Stiff paper tab of the manila dossier between thumb and forefinger.",
                        "smell": "Old radiator dust and peppermint tea.",
                        "taste": "Mild dry peppermint.",
                    },
                    "triggered_memories": ["A visiting lecturer in 2019 whose fabricated grant letter nearly cost the ethics board its accreditation."],
                    "emotions": {"surface_emotion": "bureaucratic calm", "hidden_underlying_emotion": "cold satisfaction at catching a date gap early"},
                    "needs": ["Receive official Zurich registrar verification before Monday's seminar"],
                    "intentions": "Log the open registrar query in his desk ledger and finish reviewing Monday's ethics agenda.",
                    "internal_monologue": "Six months missing between winter term and August. Probably vanity over a stalled chapter, though vanity rarely stays small once it settles on a hilltop.",
                    "offscreen_activity": "Professor Gert checks his university email inbox for any early reply from Zurich's registrar, sees none yet, and files Konrad's visiting-fellow dossier under his brass desk weight.",
                },
            ],
        },
        "screenplay_beat": {"script": s1},
        "player_handoff": {
            "active_dilemma": "Nora has openly dared you to weigh her persuasion instincts against Miriam's autonomy thesis while Miriam watches your every cue like a hawk.",
            "prompt": "What do you say or do next?",
        },
    }
    beats.append((p1, b1))

    # =========================================================================
    # BEAT 2: Thu Oct 15, 2026 - 7:37 PM | Seminar Library | "The Three-Second Pause"
    # Plants NEW TRIGGER #1: trg_velvet_mirror_cadence on npc_nora
    # =========================================================================
    p2 = (
        "I lower my voice into a slow, three-beat rhythm, praise Nora's appendix on incentive design as the only unsentimental "
        "work on the hill, tap the porcelain rim of my cup twice, and tell her softly that anyone who truly commands leverage can "
        "coax a stubborn peer into trading a genuine favor or secret within eighteen hours, except when faculty are watching or "
        "when someone asks her plainly why she wants it. Then I leave my final comparison to Miriam unfinished and step two paces "
        "toward the archive shelf to give them air."
    )
    s2 = "\n".join([
        "INT. SEMINAR LIBRARY - NIGHT",
        "",
        "The double ceramic tap hangs in the damp air. Nora stops tapping her offprint stack. Her shoulders drop half an inch as she leans toward the table lamp. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_velvet_mirror_cadence",
            trigger_id="trg_velvet_mirror_cadence",
            targets=["npc_nora"],
            magnitude=75,
            changes={
                "name": "The Double-Tap Wager",
                "activation_status": "active",
                "condition": "Whenever Nora hears a double-tap on ceramic or glass or recalls Konrad's eighteen-hour wager, she feels an intense, self-authored drive to extract an unguarded concession or access favor from a skeptical peer and showcase the triumph to Konrad.",
                "exceptions": [
                    "Suppressed immediately in the physical presence of Prof. Gert or formal faculty members",
                    "Blocked if anyone asks her plainly in flat uncadenced speech whether winning the bet actually makes her happy or leaves her empty",
                ],
                "hard_invariants": [
                    "Nora retains full quantitative rigor and rationalizes every gambit as empirical field research",
                    "Cannot be dissolved without explicit counter-cue or direct self-recognition",
                ],
                "intensity_driver": "Compounds with Rival Prestige Escalator whenever Nora thinks of outscoring Miriam",
                "cooldown_or_timer_hours": 18.0,
                "targets": ["npc_nora"],
            },
            cause="Konrad embeds an eighteen-hour double-tap persuasion wager inside Nora's competitive pride",
        ),
        "",
        "NORA",
        "Eighteen hours? That is generous. Most people on this hill hand over their passwords if you simply agree with their favorite grievance for ninety seconds.",
        "And thank you for actually reading the appendix, Konrad. Half the seminar skimmed the abstract and called it cynical because it did not mention feelings.",
        "You want an empirical demonstration of real incentive design instead of pastoral folklore? Fine. Watch what happens between now and tomorrow night. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={"emotional": "barbed_territorial -> sleek_predatory_focus", "cognitive_beliefs": "views_18h_wager_as_her_own_empirical_proof"},
            cause="Collision of Rival Prestige Escalator and newly planted Double-Tap Wager",
        ),
        "",
        "Without asking, Nora reaches across Miriam's leather journal, lifts Miriam's untouched Sumatran mug, and takes a deliberate sip.",
        "",
        "NORA",
        "Over-extracted. Burnt around the edges. Funny how people mistake bitterness for depth when they think nobody else can get it.",
        "Do not stay up too late waiting for the ten percent to save the room, Miriam. Some of us actually test our hypotheses in the wild.",
        "",
        "Nora sets Miriam's cup back down off its saucer, collects her offprints, and walks briskly out into the slate hall, the double tap already humming in her stride. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={"location": "grad_lounge_corridor"},
            cause="Exits to hunt a peer target for her eighteen-hour proof",
        ),
        "",
        "Silence settles over the lamp-lit oak. Miriam stares at the wet ring Nora left on the wood, then turns her gaze cleanly up to Konrad by the archive stacks.",
        "",
        "MIRIAM",
        "Do you know what I just heard?",
        "Tuesday afternoon in the pantry, right before my focus went sideways for four hours, you paused three beats before the last clause and tapped your thumb twice against the sugar jar.",
        "Tonight you just ran the exact same meter on Nora over a porcelain rim, and she walked out that door looking like someone handed her a loaded dice cup. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "emotional": "alert_forensic_intrigue -> electrified_suspicion",
                "knowledge_gained": "identified_konrads_three_beat_cadence_and_double_tap_pattern",
                "trust_in_konrad": "dangerous_fascination",
            },
            cause="Observed Konrad deploy the same acoustic cadence on Nora that preceded her own Tuesday fog",
        ),
        "",
        "Miriam slides her chair back two inches so she faces him squarely, her hand resting flat atop her closed journal.",
        "",
        "MIRIAM",
        "Now do not insult either of us by pretending that was casual small talk.",
        "And notice I am still sitting here instead of walking down the hall to Professor Gert's office.",
        "Which raises a fairly ugly question about me, does it not?",
        "Why did you stop half a sentence before comparing me to her, Konrad? Are you recruiting a lab partner, or am I the control group that forgot to notice the glass?",
    ])

    b2 = {
        "turn_metadata": {
            "beat_id": 2,
            "scene_title": "The Three-Second Pause",
            "location_id": "loc_seminar_library",
            "in_world_timestamp": "2026-10-15T19:37:00Z",
            "in_world_day_label": "Thursday, Oct 15, 2026, 7:37 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 minutes",
            "calendar_check": "Advances monotonically +5m to 2026-10-15T19:37:00Z; Nora moves to corridor/lounge while Miriam and Konrad remain in seminar library.",
            "why_cut_here": "Cuts at the exact instant Miriam names Konrad's Tuesday cadence aloud and confronts her own inability to walk down the hall to Gert.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants an honest account of Konrad's cadence method from Konrad before deciding whether he is a threat or a peer.",
                    "what_if_they_fail": "If Konrad deflects cheaply, Miriam treats him as a predator; if he admits too much, she holds verbal testimony for Gert.",
                    "why_now": "Miriam just witnessed the exact Tuesday acoustic pattern deployed live on Nora seconds ago.",
                },
                "value_charge_flip": "plausible_deniability: intact -> pierced_by_miriam",
                "active_opposition_and_clock": "Tobias is minutes away from entering the library; Gert's Zurich registrar reply is ~37.4 hours out.",
                "someone_behaves_badly": "Nora picks up Miriam's untouched coffee without permission, drinks from it, insults the roast, and abandons it off the saucer.",
            },
            "core_problem": "Konrad's acoustic cue works cleanly on Nora, yet deploying it in front of a trained ethnographer immediately exposes the craft to Miriam.",
            "pressure_and_dilemma": "Miriam's intact analytical mind just caught the pattern, yet her curiosity trigger makes staying to dissect Konrad feel far more compelling than reporting him.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam explicitly notes she is still seated instead of visiting Gert; Konrad's half-finished sentence keeps the curiosity spike pinned high while her critical intellect stays 100% sharp.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Stacks directly with newly planted trg_velvet_mirror_cadence, doubling Nora's determination to beat Miriam via a real-world persuasion coup.",
                },
                {
                    "trigger_id": "trg_velvet_mirror_cadence",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Newly planted 18h conditional wager; double-tap cue locks onto Nora's pride while retaining faculty-presence and happiness-probe scope exceptions.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Konrad used an identical three-beat pause and double-tap on Tuesday before her focus wavered", "Konrad just steered Nora into an eighteen-hour persuasion challenge", "She feels an oddly strong pull to keep questioning Konrad instead of going to Gert"],
                    "falsely_believes": ["Konrad might be running an unauthorized behavioral study for his Zurich department"],
                    "hides": ["The exact contents of the three suspect pages in her leather journal"],
                    "must_not_know": ["Prof. Gert already emailed Zurich's registrar", "The exact scope exceptions of Nora's new trigger"],
                    "nested_tom": ["Miriam believes Konrad thinks she missed the double-tap while distracted by Nora's rudeness"],
                },
                "npc_nora": {
                    "knows": ["Konrad praised her appendix and proposed an eighteen-hour empirical demonstration", "She humiliated Miriam briefly by drinking her coffee"],
                    "falsely_believes": ["The eighteen-hour wager is entirely her own intellectual triumph over Miriam"],
                    "hides": ["How deeply Halvorsen's dismissal of her appendix stung"],
                    "must_not_know": ["Konrad deliberately planted a conditioned trigger on her", "Miriam caught the cadence cue"],
                    "nested_tom": ["Nora believes Konrad thinks Miriam is all talk and no empirical nerve"],
                },
                "npc_tobias": {
                    "knows": ["He is carrying two casebooks toward the seminar library to check on Miriam"],
                    "falsely_believes": ["Miriam is alone working on chapter four"],
                    "hides": ["His mild jealousy whenever Miriam finds a new academic sparring partner"],
                    "must_not_know": ["Nora's wager", "Miriam's discovery of the cadence cue", "Gert's Zurich email"],
                    "nested_tom": ["Tobias believes Miriam thinks he only drops by to borrow highlighters"],
                },
                "npc_prof_gert": {
                    "knows": ["Konrad's Zurich dates have a six-month discrepancy", "His registrar email is out"],
                    "falsely_believes": ["Konrad is spending a quiet evening reading in the library"],
                    "hides": ["His plan to test Konrad casually about Zurich's 2025 library renovation"],
                    "must_not_know": ["Any behavioral conditioning occurring downstairs"],
                    "nested_tom": ["Gert believes the fellows think he goes home at six every evening"],
                },
            },
            "cause_and_effect": "Konrad plants the double-tap wager on Nora in front of Miriam -> Because of that, Nora stalks out to hunt a peer target, and Miriam recognizes the exact Tuesday rhythm and confronts Konrad directly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Eagerly asks Konrad for secret mind-control lessons like an obedient minion.",
                    "original_chosen_reaction": "Asserts ownership of the wager, drinks Miriam's coffee to mark territory, and leaves on her own high-status terms.",
                    "new_light_reframe": "Shows how intact-mind conditioning feels like pure personal ambition from the inside.",
                    "voice_fingerprint_check": "Sharp status aggression ('pastoral folklore', 'over-extracted') that only Nora would deliver.",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Panics, yells 'What did you do to my brain!', and runs out screaming.",
                    "original_chosen_reaction": "Catalogues the Tuesday pantry cue with ethnographic calm and turns the scalpel on her own compulsion to stay seated.",
                    "new_light_reframe": "Raises the romantic and intellectual stakes: she is aroused by the clarity of the duel, not reduced to a victim.",
                    "voice_fingerprint_check": "Self-implicating analytical candor ('control group that forgot to notice the glass').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Caught off guard by how quickly Miriam mapped the Tuesday sugar-jar cue; finds her resistance far more compelling than Nora's eager compliance.",
                    "whole_life_pressure": "Needs to return an interlibrary monograph to the administration drop-box before the dean's wing locks at nine.",
                    "sensory_perceptions": {
                        "sight": "Wet coffee ring left by Nora; Miriam's steady dark eyes holding his across six feet of oak.",
                        "hearing": "Fading click of Nora's shoes down the slate corridor; quiet hiss of library radiators.",
                        "touch_and_kinesthetics": "Cool wood edge of the archive shelf against his palm.",
                        "smell": "Bitter coffee steam cooling in the draft; old linen bindings.",
                        "taste": "Clean air, faintly dusty from the archive aisle.",
                    },
                    "triggered_memories": ["A chess opponent in Vienna who saw a three-move sacrifice coming and played into it anyway just to see the endgame."],
                    "emotions": {"surface_emotion": "still attentiveness", "hidden_underlying_emotion": "sharp respect laced with sudden vulnerability"},
                    "needs": ["Respond to Miriam without insulting her intellect", "Protect his wider cover from Gert"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop fuses with genuine admiration for Konrad's nerve, keeping her rooted in the chair.",
                    "whole_life_pressure": "Has not eaten dinner since noon and feels a light caffeine edge behind her ribs.",
                    "sensory_perceptions": {
                        "sight": "Konrad standing motionless by the archive shelves, hands visible; Nora's stray coffee ring drying on oak.",
                        "hearing": "Rain thickening on the leaded windows; quiet hum of the desk lamp.",
                        "touch_and_kinesthetics": "Warm leather grain of her journal beneath her palm.",
                        "smell": "Dark Sumatran roast and wet slate.",
                        "taste": "Faint copper tang of hunger.",
                    },
                    "triggered_memories": ["Staying up until dawn with her undergraduate thesis advisor arguing over Milgram's debriefing transcripts."],
                    "emotions": {"surface_emotion": "incisive poise", "hidden_underlying_emotion": "unsettled thrill at being truly seen and provoked"},
                    "needs": ["Force Konrad off his script", "Determine whether her own curiosity is authentic or engineered"],
                    "intentions": "Watch Konrad's exact next choice for telltale evasion or real candor.",
                    "internal_monologue": "Nora swallowed the bait whole and called it her own idea. And here I am, seeing the hook clearly and still refusing to leave the chair. Show me what you actually are, Konrad.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Double-Tap Wager + Rival Prestige Escalator driving her to identify an impressive peer target immediately.",
                    "whole_life_pressure": "Econometrica robustness table still waiting on her laptop screen.",
                    "sensory_perceptions": {
                        "sight": "Yellow glow spilling from the graduate lounge doorway ahead.",
                        "hearing": "Voices and clinking mugs inside the lounge.",
                        "touch_and_kinesthetics": "Crisp cardboard corner of her offprint folder pressed against her ribs.",
                        "smell": "Roasted squash from the kitchen hall.",
                        "taste": "Lingering bitter roast from Miriam's stolen sip.",
                    },
                    "triggered_memories": ["Negotiating a dorm room swap freshman year by letting the other student think they won."],
                    "emotions": {"surface_emotion": "brisk confidence", "hidden_underlying_emotion": "restless craving to prove superiority to Konrad"},
                    "needs": ["Pick a high-value skeptic on the hill who holds something real"],
                    "intentions": "Scan the graduate lounge for a worthwhile target to test within eighteen hours.",
                    "internal_monologue": "Not a first-year pushover. Someone stubborn. Tobias guards his faculty-archive privileges like state secrets; getting that keycard out of his pocket by tomorrow night would shut Miriam up for a month.",
                    "offscreen_activity": "Nora enters the graduate lounge, spots a visiting postdoc chatting about Tobias's restricted archive clearance, and starts planning an approach on Tobias.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty toward Miriam heightened by the rainy night.",
                    "whole_life_pressure": "Forgot to sign the library reserve slip for a constitutional-law treatise.",
                    "sensory_perceptions": {
                        "sight": "Wet flagstones leading up the library vestibule steps.",
                        "hearing": "Nora's heels fading down the opposite hallway.",
                        "touch_and_kinesthetics": "Heavy law casebooks tucked under one damp elbow.",
                        "smell": "Wet wool and library floor wax.",
                        "taste": "Cold rainwater mist.",
                    },
                    "triggered_memories": ["Pulling Miriam out of the archives at midnight during comps week last spring."],
                    "emotions": {"surface_emotion": "easygoing concern", "hidden_underlying_emotion": "quiet protectiveness"},
                    "needs": ["Check on Miriam and hand her a spare apple from his bag"],
                    "intentions": "Push open the seminar library door in the next few minutes.",
                    "internal_monologue": "Was that Nora leaving the library looking like she just won a fellowship? Better see if Miriam survived the crossfire.",
                    "offscreen_activity": "Tobias pauses in the vestibule to shake water off his jacket, notices Nora striding briskly toward the grad lounge, and walks toward the seminar library door.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet territorial stewardship over Alder Ridge's academic reputation.",
                    "whole_life_pressure": "Must lock up the administration wing before nine and drive down the foggy ridge road.",
                    "sensory_perceptions": {
                        "sight": "Frosted glass panel of his office door facing the dim second-floor hallway.",
                        "hearing": "Soft click of his fountain pen capping.",
                        "touch_and_kinesthetics": "Warm ceramic teapot lid.",
                        "smell": "Peppermint steam and archival cardboard.",
                        "taste": "Cool mint.",
                    },
                    "triggered_memories": ["Checking a fellowship applicant's Swiss references by phone in 2018."],
                    "emotions": {"surface_emotion": "measured patience", "hidden_underlying_emotion": "wary curiosity"},
                    "needs": ["Prepare his dossier notes before heading home"],
                    "intentions": "Stay at his desk another half hour to finish signing ethics-board minutes.",
                    "internal_monologue": "If Lindner comes up to the drop-box tonight with that interlibrary volume, I might just ask him how the Zurich reading room looked in April.",
                    "offscreen_activity": "Professor Gert pulls Konrad's stamped manila dossier to the top of his desk blotter and brews a second cup of tea.",
                },
            ],
        },
        "screenplay_beat": {"script": s2},
        "player_handoff": {
            "active_dilemma": "Miriam just exposed your Tuesday acoustic cadence to your face and asked whether she is a lab partner or an unwitting test subject.",
            "prompt": "How do you answer Miriam before anyone else walks in?",
        },
    }
    beats.append((p2, b2))

    # =========================================================================
    # BEAT 3: Thu Oct 15, 2026 - 7:45 PM | Seminar Library | "The Marginalia Wager"
    # Plants NEW TRIGGER #2: trg_honest_counterweight on npc_miriam
    # =========================================================================
    p3 = (
        "I step back to the table, lay a blank index card beside her clasped journal without touching the leather, and speak "
        "plainly without any parlor tricks: I tell her that if she thinks someone on this hill is nudging choices, she should "
        "not settle for polite distance; she should test the hypothesis on me directly. I propose a mutual rule: whenever she "
        "feels an uncharacteristic pull toward me over the next twenty-four hours, she asks aloud whether it is hollow appetite "
        "or something she would still choose if every trick vanished, and she keeps her raw journal pages out of Professor Gert's "
        "hands until she has run her own control group."
    )
    s3 = "\n".join([
        "INT. SEMINAR LIBRARY - NIGHT",
        "",
        "Miriam looks down at the blank white index card, then up at Konrad's open hands resting a clear foot away from her notebook. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_index_card",
            magnitude=25,
            changes={"spatial_location": "seminar_library_table_beside_journal", "physical_condition": "blank_crisp"},
            cause="Konrad places the blank index card as the physical anchor for their candor compact",
        ),
        "",
        "MIRIAM",
        "You really are shameless, you know that? You just dressed a non-disclosure request up as experimental methodology and handed me a blank card like a wedding invitation. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_honest_counterweight",
            trigger_id="trg_honest_counterweight",
            targets=["npc_miriam"],
            magnitude=75,
            changes={
                "name": "The Honest Counterweight Compact",
                "activation_status": "active",
                "condition": "Whenever Miriam notices an uncharacteristic pull toward Konrad or considers escalating her suspicion to Prof. Gert within 24 hours, she feels compelled to interrogate aloud whether the draw is hollow appetite or genuine chosen meaning, withholding raw journal pages from Gert until she tests Konrad directly.",
                "exceptions": [
                    "Inactive immediately if physical safety or coercive harm threatens any fellow",
                    "Does not prevent sharing high-level methodological doubts with Tobias",
                ],
                "hard_invariants": [
                    "Preserves Miriam's full critical skepticism and forbids uncritical compliance",
                    "Intensifies authentic relational tension whenever Konrad drops performative poise",
                ],
                "intensity_driver": "Oscillates with The Unfinished Hypothesis Loop whenever Konrad offers real vulnerability instead of games",
                "cooldown_or_timer_hours": 24.0,
                "targets": ["npc_miriam"],
            },
            cause="Konrad frames an explicit 24h candor-and-control-group compact that collides with Miriam's existing curiosity loop",
        ),
        "And the worst part is it almost sounds reasonable. Keep it out of Gert's hands until I run a control group.",
        "Fine. Let us run trial one right now, while nobody else is in the room.",
        "If every trick vanished off this ridge tonight, Konrad, no cues, no Montpelier coffee stunts, no smug little chess game with Nora, what would you actually be sitting at this table for?",
        "",
        "She leans an inch closer across the oak. Her sleeve brushes the white index card. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "electrified_suspicion -> razor_edged_intimacy",
                "cognitive_beliefs": "accepts_24h_testing_compact_while_testing_konrads_own_motive",
            },
            cause="Honest Counterweight Compact engages and turns the test immediately back onto Konrad",
        ),
        "",
        "MIRIAM",
        "Because people who chase control usually turn out to be bored to death five minutes after somebody says yes.",
        "Tell me you are not just collecting compliant graduate students like butterflies, or I am going to be deeply disappointed.",
        "",
        "The heavy oak door swings open before a single syllable can settle. Tobias steps in shaking rain off his canvas jacket, two thick casebooks tucked under his arm.",
        "",
        "TOBIAS",
        "I brought a Honeycrisp from the dining hall because somebody skipped Thursday soup again, and wait. Two coffees?",
        "Did the pantry magically learn how to brew real dark roast while I was up on the ridge?",
        "",
        "Tobias's glance drops from Konrad's face to the untouched second mug, then to the blank index card sitting beside Miriam's clasped leather journal. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={"location": "seminar_library", "emotional": "earnest_protective -> quietly_alarmed", "cognitive_beliefs": "notices_unusual_intimacy_and_tension_between_miriam_and_konrad"},
            cause="Walks in on charged silence, twin coffees, and Nora's abandoned mug ring",
        ),
        "",
        "MIRIAM",
        "Nora took a sip of mine and left a critique, Tobias. Konrad was just arguing that my chapter underestimates confounded variables.",
        "Actually, walk with me to the reserve desk in five minutes? I want a second pair of eyes on a sampling problem that has been bugging me since Tuesday.",
        "",
        "Miriam slides the blank index card briskly into her coat pocket without breaking eye contact with Konrad. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_index_card",
            magnitude=25,
            changes={"spatial_location": "miriam_coat_pocket"},
            cause="Miriam pockets the card while using her Tobias scope exception",
        ),
        "",
        "TOBIAS",
        "Since Tuesday? You told me Tuesday was just sleep debt.",
        "Konrad, hope I am not breaking up a private tutorial. Professor Gert mentioned at lunch he was still waiting on a monograph return from your shelf before the admin wing locks at nine.",
    ])

    b3 = {
        "turn_metadata": {
            "beat_id": 3,
            "scene_title": "The Marginalia Wager",
            "location_id": "loc_seminar_library",
            "in_world_timestamp": "2026-10-15T19:45:00Z",
            "in_world_day_label": "Thursday, Oct 15, 2026, 7:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 minutes",
            "calendar_check": "Advances monotonically +8m to 2026-10-15T19:45:00Z; Tobias enters seminar library from vestibule.",
            "why_cut_here": "Cuts right as Miriam pockets Konrad's candor card, exercises her scope exception to loop Tobias in partially, and Tobias hands Konrad a timely excuse/warning about Gert's wing closing at nine.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants real truth from Konrad without surrendering her safety net; Tobias wants to protect Miriam and read Konrad's intentions.",
                    "what_if_they_fail": "Miriam could be manipulated if she isolates herself; Konrad risks Tobias digging into his cover if he crowds Miriam.",
                    "why_now": "Tobias interrupts the exact second Miriam's new candor compact turns the philosophical scalpel back onto Konrad.",
                },
                "value_charge_flip": "private_intimacy: rising -> triangulated_under_scrutiny",
                "active_opposition_and_clock": "Admin wing locks at 9:00 PM (75 minutes); Prof. Gert's Zurich registrar reply is ~37.25 hours away.",
                "someone_behaves_badly": "Tobias subtly nudges Konrad toward the door by citing Prof. Gert's nine-o'clock monograph deadline in front of Miriam.",
            },
            "core_problem": "Konrad's new Honest Counterweight compact prevents Miriam from running blindly to Gert, yet it collides with his own habit of staying unreadable because she immediately demands to know what he wants beyond empty control.",
            "pressure_and_dilemma": "Miriam accepts the 24-hour test while keeping her Tobias exception alive; Konrad must decide whether to hover over Miriam or give her space and probe Gert upstairs.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Collides with newly planted trg_honest_counterweight; Miriam explicitly exercises her scope exception ('Does not stop her from confiding partial doubts to Tobias') by inviting Tobias to inspect her 'Tuesday sampling problem'.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Active off-screen in the graduate lounge as Nora stalks Tobias's reputation and access habits.",
                },
                {
                    "trigger_id": "trg_velvet_mirror_cadence",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "18h clock ticking off-screen (0.13h / 18.0h); Nora is actively preparing a play for Tobias's archive keycard.",
                },
                {
                    "trigger_id": "trg_honest_counterweight",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Newly planted 24h oscillation trigger; fires instantly as Miriam asks Konrad aloud whether he chases hollow control or real meaning.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Konrad proposed a 24h candor-and-control-group compact anchored by the blank index card", "Konrad did not deny using cues on Nora", "Tobias picked up on the room's tension"],
                    "falsely_believes": ["Konrad is primarily testing her intellectual resilience rather than hiding an institutional cover flaw"],
                    "hides": ["The three suspect pages inside her clasped journal", "The exact terms of the index-card compact from Tobias"],
                    "must_not_know": ["Gert emailed Zurich's registrar this morning", "Nora is already targeting Tobias's archive keycard"],
                    "nested_tom": ["Miriam believes Tobias thinks Konrad is simply making a bold romantic play in the library"],
                },
                "npc_tobias": {
                    "knows": ["Miriam and Konrad were sitting in charged silence over two bespoke coffees and a blank index card", "Miriam's 'sampling problem' started Tuesday, contradicting her earlier sleep-debt claim", "Gert mentioned waiting on Konrad's interlibrary monograph"],
                    "falsely_believes": ["Konrad is an arrogant visiting fellow pushing Miriam's boundaries"],
                    "hides": ["His sudden urge to verify Konrad's visiting bio through the faculty archive"],
                    "must_not_know": ["Konrad's acoustic conditioning", "Gert's Zurich registrar email", "Nora's plan to target his archive keycard"],
                    "nested_tom": ["Tobias believes Miriam thinks he did not notice her hiding the index card in her pocket"],
                },
                "npc_nora": {
                    "knows": ["She has eighteen hours to prove real persuasion on a stubborn peer"],
                    "falsely_believes": ["Tobias is an easy moralist whose protective vanity can be steered cleanly"],
                    "hides": ["Her intention to borrow Tobias's restricted archive keycard"],
                    "must_not_know": ["Miriam and Konrad's index-card compact", "Gert's Zurich email"],
                    "nested_tom": ["Nora believes Tobias thinks she only cares about econometrics"],
                },
                "npc_prof_gert": {
                    "knows": ["Konrad still owes an interlibrary monograph to the admin drop-box", "Zurich registrar verification is pending"],
                    "falsely_believes": ["Konrad is unaware anyone noticed the six-month gap"],
                    "hides": ["The manila dossier on his blotter"],
                    "must_not_know": ["Miriam's journal suspicions", "Nora's wager"],
                    "nested_tom": ["Gert believes Konrad thinks small New England colleges never audit visiting files"],
                },
            },
            "cause_and_effect": "Konrad offers Miriam an explicit candor compact -> Because of that, Miriam flips the test onto Konrad's own motives and pockets the card, just as Tobias arrives, catches the Tuesday discrepancy, and reminds Konrad of Gert's nine-o'clock wing lock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Melts into flattered romantic surrender or snaps the index card in half dramatically.",
                    "original_chosen_reaction": "Calls out the manipulation-as-methodology framing with dry wit, pockets the card anyway, and uses her Tobias exception cleanly without breaking the compact.",
                    "new_light_reframe": "Reveals that hollow control bores her, whereas genuine intellectual nerve genuinely draws her in.",
                    "voice_fingerprint_check": "Dry, piercing philosophical bluntness ('collecting compliant graduate students like butterflies').",
                },
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Puffs his chest out and tells Konrad to stay away from Miriam.",
                    "original_chosen_reaction": "Enters with an apple, clocks every physical detail like a trial lawyer, catches the Tuesday timeline mismatch, and uses Gert's monograph rule to politely move Konrad.",
                    "new_light_reframe": "Establishes Tobias as a genuinely sharp procedural counterweight rather than a jealous trope.",
                    "voice_fingerprint_check": "Warm, observant legal cross-examination disguised as campus courtesy.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Miriam's question about whether control leaves him bored five minutes after 'yes' hits closer to a real nerve than he expected.",
                    "whole_life_pressure": "The interlibrary monograph is sitting in his coat satchel right now; missing the nine-o'clock return creates unnecessary paperwork with Gert.",
                    "sensory_perceptions": {
                        "sight": "Miriam tucking the white card into her wool coat pocket; red Honeycrisp apple in Tobias's damp hand.",
                        "hearing": "Heavy oak door swinging shut; Tobias's wet boots squeaking on stone.",
                        "touch_and_kinesthetics": "Cool breeze drifting in from the vestibule.",
                        "smell": "Wet canvas, fresh apple skin, cooling coffee.",
                        "taste": "Faint bitter roast.",
                    },
                    "triggered_memories": ["Walking out of a seminar dinner in Geneva because winning an argument everyone yielded too fast felt oddly hollow."],
                    "emotions": {"surface_emotion": "easy poise", "hidden_underlying_emotion": "unexpected sting of recognition at Miriam's question"},
                    "needs": ["Decide whether to let Miriam and Tobias speak privately", "Check Gert's administration wing before nine"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Both The Unfinished Hypothesis Loop and Honest Counterweight Compact pull her simultaneously toward testing Konrad and keeping Tobias as an honest anchor.",
                    "whole_life_pressure": "Still has not eaten; the apple in Tobias's hand actually looks dangerously appealing.",
                    "sensory_perceptions": {
                        "sight": "Tobias clocking the two cups in half a second; Konrad's unhurried stillness.",
                        "hearing": "Tobias saying 'Since Tuesday?' with sudden quiet precision.",
                        "touch_and_kinesthetics": "Crisp cardboard corner of the blank index card tucked against her palm inside her pocket.",
                        "smell": "Rain-soaked canvas and cold crisp apple.",
                        "taste": "Dry mouth from talking fast.",
                    },
                    "triggered_memories": ["Letting Tobias proofread her NSF grant budget when she was too proud to admit she missed a column error."],
                    "emotions": {"surface_emotion": "composed control", "hidden_underlying_emotion": "divided thrill between loyalties"},
                    "needs": ["Keep Tobias grounded without violating her 24h test on Konrad", "Watch whether Konrad tries to smother her talk with Tobias"],
                    "intentions": "Test whether Konrad trusts his own compact enough to walk away cleanly.",
                    "internal_monologue": "If he tries to block me from talking to Tobias, I have my answer and I go straight to Gert. If he actually walks out and lets me think, then God help me, I am going to want to finish that conversation.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Legal pattern-recognition firing on the mismatch between Miriam's Tuesday excuse and tonight's tension.",
                    "whole_life_pressure": "Still needs to return his sister's voicemail before nine.",
                    "sensory_perceptions": {
                        "sight": "Two identical dark coffees, Nora's coffee ring, the white index card disappearing into Miriam's coat.",
                        "hearing": "Miriam's careful phrasing ('confounded variables', 'sampling problem').",
                        "touch_and_kinesthetics": "Cold smooth apple skin in his palm; heavy casebooks dragging his left shoulder.",
                        "smell": "Sumatran coffee and wet stone.",
                        "taste": "Cool rain air.",
                    },
                    "triggered_memories": ["Watching a witness in his summer clerkship adjust a date by two days and realizing the story was curated."],
                    "emotions": {"surface_emotion": "genial collegiality", "hidden_underlying_emotion": "sharp protective suspicion toward Konrad"},
                    "needs": ["Get Miriam alone for five minutes", "Check why Konrad seems so comfortably wired into her routine"],
                    "intentions": "Use Gert's monograph reminder to clear the table without causing a scene.",
                    "internal_monologue": "Tuesday was sleep debt until thirty seconds ago. Now it is a sampling problem, and she just hid a blank index card in her pocket like evidence. Let us see how fast Zurich takes the hint.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Double-Tap Wager + Rival Prestige Escalator driving focused social reconnaissance.",
                    "whole_life_pressure": "Her phone vibrates with a reminder about Friday's seminar discussant slides.",
                    "sensory_perceptions": {
                        "sight": "Warm brass lamps of the graduate lounge; visiting postdoc Martin nursing tea near the fireplace.",
                        "hearing": "Low crackle of birch logs; muffled debate about faculty committee minutes.",
                        "touch_and_kinesthetics": "Dry radiator heat warming her cold wrists.",
                        "smell": "Woodsmoke and cinnamon tea.",
                        "taste": "Clean water from a glass tumbler.",
                    },
                    "triggered_memories": ["Persuading a lab coordinator at Chicago to give her overnight server access."],
                    "emotions": {"surface_emotion": "effortless charm", "hidden_underlying_emotion": "cool tactical glee"},
                    "needs": ["Learn when Tobias uses the restricted faculty archive room"],
                    "intentions": "Pump Martin casually for Tobias's Friday archive schedule.",
                    "internal_monologue": "Martin loves feeling indispensable. Three compliments about his archival cataloguing and he will tell me the exact hour Tobias signs out the restricted keycard tomorrow.",
                    "offscreen_activity": "Nora chats warmly with visiting postdoc Martin in the graduate lounge and learns Tobias keeps a faculty-sanctioned archive keycard for his law-history research.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Habitual insistence on closing administrative loops before bedtime.",
                    "whole_life_pressure": "Fog advisory just popped up on his weather radio for the valley road.",
                    "sensory_perceptions": {
                        "sight": "Muted green desk lamp reflecting off the frosted glass door.",
                        "hearing": "Quiet chime of the hall clock striking a quarter to eight.",
                        "touch_and_kinesthetics": "Dry paper edge of Konrad's visiting fellowship form.",
                        "smell": "Cedar drawer polish and cold tea.",
                        "taste": "Faint peppermint.",
                    },
                    "triggered_memories": ["Waiting out an evasive visiting fellow in 2019 until the overseas transcript arrived."],
                    "emotions": {"surface_emotion": "dry composure", "hidden_underlying_emotion": "quiet vigilance"},
                    "needs": ["Collect the overdue interlibrary volume and lock the wing by nine"],
                    "intentions": "Review the Zurich 2025 renovation dates he printed out earlier so his casual question lands cleanly.",
                    "internal_monologue": "The University of Zurich closed its main comparative-psychology reading wing from March to June 2025 for asbestos abatement. If Lindner claims he worked there in April, I will know before the registrar even replies.",
                    "offscreen_activity": "Professor Gert reviews a printed Zurich library renovation notice tucked inside Konrad's manila dossier.",
                },
            ],
        },
        "screenplay_beat": {"script": s3},
        "player_handoff": {
            "active_dilemma": "Miriam is watching to see if you honor her space with Tobias, while Tobias just reminded you that Professor Gert is waiting on your interlibrary monograph upstairs.",
            "prompt": "Do you stay at the table, or leave them to talk and head up to Gert's corridor?",
        },
    }
    beats.append((p3, b3))

    # =========================================================================
    # BEAT 4: Thu Oct 15, 2026 - 8:10 PM | Dean Hallway | "The Zurich Six-Month Gap"
    # Active Opposition & Prof. Gert's 48h Zurich Registrar Clock!
    # =========================================================================
    p4 = (
        "I nod once to Miriam without adding a single parting cue, leave her and Tobias undisturbed so her scope exception runs "
        "cleanly, and carry the overdue interlibrary monograph upstairs to the administration corridor. At the drop-box outside "
        "Professor Gert's frosted glass door, I set the heavy volume down with an audible thud to see whether Gert is still "
        "working late and what he is holding back."
    )
    s4 = "\n".join([
        "INT. ADMINISTRATION HALLWAY - NIGHT",
        "",
        "The corridor lamp buzzes over waxed slate. Two seconds after the monograph hits the drop-box tray, the frosted glass door clicks open. Professor Gert stands in his wool cardigan holding a stamped manila dossier under one forearm. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_zurich_dossier",
            magnitude=25,
            changes={"spatial_location": "prof_gert_forearm_dean_hallway", "owner": "npc_prof_gert", "functional_or_digital_state": "contains_zurich_renovation_notice_and_date_gap"},
            cause="Gert steps into the hallway carrying Konrad's visiting-fellow dossier",
        ),
        "",
        "PROF. GERT",
        "Ah. Mr. Lindner. Punctual to within fifty minutes of lockup. That puts you ahead of three tenured faculty members.",
        "Step to the threshold a second, will you? No need to sit, the fog down in the hollow is already eating the white lines on Route 100 and my wife hates when I drive blind.",
        "",
        "Gert slides the returned monograph onto the credenza beside his doorway, never letting the manila folder tilt far enough to show its tab. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=25,
            changes={"location": "dean_hallway", "emotional": "suspicious_methodical -> polite_forensic_probe"},
            cause="Catches Konrad at the drop-box and initiates his Zurich reading-room trap",
        ),
        "",
        "PROF. GERT",
        "I was tidying the visiting-fellowship roster for Monday's ethics committee. Purely routine housekeeping, mind you. Vermont accreditation boards love neat dates.",
        "I noticed your faculty bio lists your comparative-psychology residency in Zurich running straight through spring and summer of 2025.",
        "You must have had the devil's own time getting quiet hours in the old north reading wing that April. How did your advisor handle the overflow?",
        "",
        "Gert folds his hands calmly over the dossier, eyes steady behind his steel-rimmed spectacles. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={"location": "dean_hallway", "knowledge_gained": "gert_is_actively_probing_2025_zurich_dates"},
            cause="Gert springs a targeted factual trap regarding Zurich's spring 2025 calendar",
        ),
        "",
        "PROF. GERT",
        "Wait. Do not rush an answer on an empty stomach. You look like a man who has been downstairs drinking black coffee with our brightest anthropologist.",
        "Miriam is remarkable, by the way. Sharpest field observer we have admitted in five years. Also stubborn as an old birch root when she thinks somebody is muddying her data.",
        "If you two are collaborating on any informal pilot trials outside the syllabus, do bring the protocol sheet up to my desk before Saturday morning.",
        "I should have the rest of the overseas paperwork tidied by Saturday anyway. Funny how fast European registrars move once you catch them on a weekday morning. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=50,
            changes={"social_relational": "signals_saturday_morning_paperwork_horizon_to_konrad", "emotional": "polite_forensic_probe -> dry_institutional_command"},
            cause="Deliberately lets Konrad glimpse the Saturday morning registrar clock without showing the email",
        ),
        "",
        "Gert glances toward the stairwell as distant laughter rises from the graduate lounge below.",
        "",
        "PROF. GERT",
        "Have a quiet Friday, Mr. Lindner. Think about that April reading room, and bring me the protocol sheet if there is anything I ought to know before the weekend mail lands.",
    ])

    b4 = {
        "turn_metadata": {
            "beat_id": 4,
            "scene_title": "The Zurich Six-Month Gap",
            "location_id": "loc_dean_hallway",
            "in_world_timestamp": "2026-10-15T20:10:00Z",
            "in_world_day_label": "Thursday, Oct 15, 2026, 8:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "25 minutes",
            "calendar_check": "Advances monotonically +25m to 2026-10-15T20:10:00Z; Konrad moves from seminar library to administration hallway.",
            "why_cut_here": "Cuts at the exact moment Gert drops both the Zurich April reading-room trap and the Saturday-morning registrar deadline, turning a clever campus game into a live 37-hour countdown.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Prof. Gert wants to gauge whether Konrad improvises a lie about the closed Zurich reading room and warn him that official paperwork arrives Saturday.",
                    "what_if_they_fail": "If Gert tips his hand crudely, Konrad can fabricate an excuse early; if Konrad stumbles now, his cover collapses before his triggers mature.",
                    "why_now": "Konrad literally stepped up to Gert's drop-box 50 minutes before the administration wing locks.",
                },
                "value_charge_flip": "cover_security: assumed_safe -> ticking_countdown",
                "active_opposition_and_clock": "Prof. Gert's 48-hour Zurich registrar email (~36.8 hours left until Saturday morning ~09:00 UTC) plus his trap about Zurich's closed April 2025 reading wing.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Konrad can steer peers through subtle incentives, yet an unimpressed fifty-four-year-old ethics chair armed with calendars and overseas registrars cannot be charmed away with a three-beat cadence.",
            "pressure_and_dilemma": "Konrad now knows Gert expects overseas verification by Saturday morning and is already testing his Zurich cover; he must manage the institutional clock without panic-controlling Miriam or triggering Gert's formal inquiry.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Downstairs with Tobias, Miriam withholds her raw journal pages from Gert while sharing partial doubts under her scope exception.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Simmering in the grad lounge as Nora learns Tobias's archive habits.",
                },
                {
                    "trigger_id": "trg_velvet_mirror_cadence",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "0.55h / 18.0h elapsed; Nora plans her Friday approach to borrow Tobias's restricted archive keycard.",
                },
                {
                    "trigger_id": "trg_honest_counterweight",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "0.42h / 24.0h elapsed; Konrad walking away cleanly without hovering increases Miriam's conflicted respect.",
                },
            ],
            "who_knows_what": {
                "npc_prof_gert": {
                    "knows": ["Konrad's Zurich dates have a six-month discrepancy", "Zurich's north reading wing was closed in April 2025", "Konrad returned his monograph at 8:10 PM", "Registrar verification is expected Saturday morning"],
                    "falsely_believes": ["Konrad is merely covering an embarrassed CV gap or informal pilot study"],
                    "hides": ["The exact text of his Zurich registrar email and the printed closure notice inside his dossier"],
                    "must_not_know": ["Konrad's acoustic-cadence conditioning", "Miriam's three suspect pages", "Nora's wager"],
                    "nested_tom": ["Gert believes Konrad thinks the April reading-room question was casual academic small talk"],
                },
                "npc_miriam": {
                    "knows": ["Konrad honored her space and walked out cleanly", "She told Tobias half the truth: Konrad knew her Montpelier roast and uses an uncanny vocal cadence"],
                    "falsely_believes": ["Konrad is strictly an academic eccentric testing social-influence theory"],
                    "hides": ["The blank index card in her pocket and the three raw pages in her journal from Tobias"],
                    "must_not_know": ["Gert's Zurich registrar email", "Gert's hallway conversation with Konrad right now"],
                    "nested_tom": ["Miriam believes Tobias thinks she is overreacting slightly out of dissertation fatigue"],
                },
                "npc_tobias": {
                    "knows": ["Miriam says Konrad knew her private Montpelier roast and used a weird repeated pause on Tuesday and tonight", "Miriam refuses to go to Gert yet"],
                    "falsely_believes": ["Konrad might simply be an invasive rival researcher fishing for Miriam's field data"],
                    "hides": ["His plan to pull Konrad's public visiting-fellow bio tomorrow morning"],
                    "must_not_know": ["Konrad's actual conditioning rules", "Nora's plan to target his archive keycard", "Gert's Zurich email"],
                    "nested_tom": ["Tobias believes Miriam thinks he will drop the matter if she changes the subject"],
                },
                "npc_nora": {
                    "knows": ["Tobias holds a restricted faculty-archive keycard for his legal history project"],
                    "falsely_believes": ["Borrowing Tobias's keycard for two hours tomorrow will prove her persuasion dominance with zero blowback"],
                    "hides": ["Her real motive for engaging Tobias tomorrow"],
                    "must_not_know": ["Miriam confided partial doubts to Tobias", "Gert's Zurich inquiry"],
                    "nested_tom": ["Nora believes Konrad expects an audacious proof rather than a small parlor trick"],
                },
            },
            "cause_and_effect": "Konrad leaves Miriam and Tobias to talk and tests Gert at the drop-box -> Because of that, Gert springs the Zurich April reading-room probe and exposes his Saturday morning paperwork clock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Slams the dossier onto a desk and snarls 'I know your Zurich credentials are fake!'",
                    "original_chosen_reaction": "Speaks with dry Vermont politeness about foggy roads and neat accreditation dates while dropping a lethal factual trap about a closed reading room.",
                    "new_light_reframe": "Makes institutional competence feel genuinely scary and grounded, blocking any effortless power-fantasy escape.",
                    "voice_fingerprint_check": "Laconic New England elder cadence ('stubborn as an old birch root', 'eating the white lines on Route 100').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Instant adrenaline clarity recognizing the April 2025 reading-room trap and the Saturday deadline.",
                    "whole_life_pressure": "His phone battery is down to nine percent in his coat pocket.",
                    "sensory_perceptions": {
                        "sight": "Steel-rimmed spectacles catching corridor bulb glare; red margin ink barely visible along the dossier lip.",
                        "hearing": "Low hum of the hallway fluorescent; distant graduate-lounge laughter below.",
                        "touch_and_kinesthetics": "Cool slate tile under his soles; sudden lightness after setting down the heavy monograph.",
                        "smell": "Floor polish, dry wool cardigan, faint peppermint.",
                        "taste": "Dry neutral palate.",
                    },
                    "triggered_memories": ["A customs officer in Basel asking an overly polite question about a conference stamp that did not match the calendar."],
                    "emotions": {"surface_emotion": "courteous stillness", "hidden_underlying_emotion": "taut strategic alarm"},
                    "needs": ["Avoid stepping into Gert's April trap", "Use the next 24 hours strategically while the triggers mature"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Decades of quiet committee skepticism keeping him completely immune to glossy charisma.",
                    "whole_life_pressure": "His wife Ruth expects him down in town before the fog closes the valley overlook.",
                    "sensory_perceptions": {
                        "sight": "Konrad's unhurried posture under the hallway bulb; rain streaking the stairwell transom.",
                        "hearing": "Dull thud of the monograph settling; faint voices downstairs.",
                        "touch_and_kinesthetics": "Stiff lower back protesting the long day; crisp folder edge tucked against his ribs.",
                        "smell": "Old monograph leather and radiator dust.",
                        "taste": "Faint cooling peppermint.",
                    },
                    "triggered_memories": ["Signing off on a sloppy visiting appointment in 2019 and spending two semesters cleaning up the board's reprimand."],
                    "emotions": {"surface_emotion": "neighborly dry civility", "hidden_underlying_emotion": "quiet steel determination to verify every line"},
                    "needs": ["Drive home safely through the fog", "See whether Konrad's face twitches at the mention of April or Saturday mail"],
                    "intentions": "Let the question hang overnight and wait for Zurich's official reply.",
                    "internal_monologue": "He did not jump at April, which means he is either honest or much smoother than the 2019 fool. Either way, Zurich's registrar does not care how smooth a young man talks.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Honest Counterweight Compact deepens her respect because Konrad actually walked away without hovering.",
                    "whole_life_pressure": "Finally eating Tobias's crisp apple while walking toward the reserve desk.",
                    "sensory_perceptions": {
                        "sight": "Yellow stairwell glow illuminating Tobias's furrowed brow.",
                        "hearing": "Tobias's low steady voice asking follow-up dates.",
                        "touch_and_kinesthetics": "Blank index card tucked safely inside her coat pocket.",
                        "smell": "Crisp apple and rain-damp stone.",
                        "taste": "Tart Honeycrisp juice.",
                    },
                    "triggered_memories": ["Working late with Tobias last winter when the heating failed in North Hall."],
                    "emotions": {"surface_emotion": "measured pragmatism", "hidden_underlying_emotion": "unsettled warmth that Konrad trusted her space"},
                    "needs": ["Give Tobias enough truth to stay honest without handing him the raw journal or breaking her 24h test"],
                    "intentions": "Spend Friday cataloging every timed observation in her field journal.",
                    "internal_monologue": "He walked out cleanly. No parting hook, no territorial glare. Tobias is right to stay sharp, though I am not handing Gert a half-baked hunch until I know what I am actually looking at.",
                    "offscreen_activity": "Miriam walks to the reserve desk with Tobias, tells him about the Montpelier coffee roast and Konrad's repeated vocal rhythm, and refuses to escalate to Gert before logging another day of observations.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Procedural instinct locked onto finding concrete paper facts about Konrad.",
                    "whole_life_pressure": "Missed his sister's call window and texts her to talk Friday morning.",
                    "sensory_perceptions": {
                        "sight": "Miriam taking measured bites of the apple while keeping her journal clasped under her arm.",
                        "hearing": "Her dry precision recounting the Montpelier roast.",
                        "touch_and_kinesthetics": "Weight of his archive keycard clipped inside his wallet.",
                        "smell": "Wet wool and library dust.",
                        "taste": "Dry corridor air.",
                    },
                    "triggered_memories": ["Cross-checking witness timelines during his summer clerkship in Burlington."],
                    "emotions": {"surface_emotion": "calm support", "hidden_underlying_emotion": "stubborn resolve to vet Konrad quietly"},
                    "needs": ["Respect Miriam's autonomy while quietly checking Konrad's background"],
                    "intentions": "Pull Konrad's public visiting-fellow bio tomorrow morning before seminar.",
                    "internal_monologue": "Montpelier roast she never mentioned, plus a repeated vocal rhythm that lined up with Nora leaving like a wind-up toy. Miriam wants data before calling Gert. Fine. Tomorrow I pull his visiting bio.",
                    "offscreen_activity": "Tobias listens closely to Miriam's partial account at the reserve desk and decides to inspect Konrad's visiting-fellow profile Friday morning.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Double-Tap Wager + Rival Prestige Escalator sharpening her Friday plan.",
                    "whole_life_pressure": "Still has two hours of regression code to clean before sleep.",
                    "sensory_perceptions": {
                        "sight": "Firelight flickering across the graduate lounge rug.",
                        "hearing": "Martin rambling happily about restricted faculty filing cabinets.",
                        "touch_and_kinesthetics": "Warm ceramic mug between her fingers.",
                        "smell": "Birch smoke and dry paper.",
                        "taste": "Cinnamon herbal tea.",
                    },
                    "triggered_memories": ["Winning her first undergraduate debate trophy by baiting an overconfident opponent."],
                    "emotions": {"surface_emotion": "bright engagement", "hidden_underlying_emotion": "sleek anticipation"},
                    "needs": ["Borrow Tobias's restricted archive keycard tomorrow afternoon cleanly"],
                    "intentions": "Catch Tobias after Friday morning colloquium when he is tired and eager to look generous.",
                    "internal_monologue": "Tobias hates turning down a fellow who frames a favor as protecting departmental fairness. By Friday dinner I will have that keycard in my blazer pocket.",
                    "offscreen_activity": "Nora wraps up her chat with Martin in the grad lounge, noting Tobias's Friday colloquium routine, and heads to her dorm to polish both her regression table and her approach to Tobias.",
                },
            ],
        },
        "screenplay_beat": {"script": s4},
        "player_handoff": {
            "active_dilemma": "Professor Gert just tested your Zurich April timeline and signaled that official verification lands by Saturday morning, while all four conditional triggers are now ticking downstairs.",
            "prompt": "Do you answer Gert tonight, or play the long game and skip ahead to observe twenty-five hours of cascading fallout?",
        },
    }
    beats.append((p4, b4))

    # =========================================================================
    # BEAT 5: Fri Oct 16, 2026 - 9:15 PM (+25h 5m TIME-SKIP!) | Grad Lounge | "Twenty-Five Hours of Drift"
    # =========================================================================
    p5 = (
        "I deliberately skip ahead twenty-five hours, keeping a low profile through Friday's methods colloquium and working "
        "alone in my room so every planted trigger and Professor Gert's registrar clock can ferment without interference. "
        "At 9:15 PM Friday night, I walk into the firelit graduate lounge carrying a single stoneware mug, set it down once "
        "on the oak sideboard with no second tap, and watch calmly to see who broke first."
    )
    s5 = "\n".join([
        "INT. GRADUATE LOUNGE - NIGHT",
        "",
        "Birch logs snap in the stone hearth. Rain drums against the tall valley windows. Nora sits near the fire beside Tobias, a bone teacup balanced on her knee. At the far reading table, Miriam's leather journal lies open past page nineteen. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_field_journal",
            magnitude=25,
            changes={"spatial_location": "grad_lounge_reading_table", "entries_count": 19, "physical_condition": "open_annotated_timestamps"},
            cause="Miriam spent twenty-five hours logging every timed interaction across campus",
        ),
        "",
        "The moment Konrad sets his mug down once, Nora lifts her teacup and taps the porcelain saucer twice, crisp and deliberate. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_velvet_mirror_cadence",
            trigger_id="trg_velvet_mirror_cadence",
            targets=["npc_nora"],
            magnitude=75,
            changes={"activation_status": "firing", "intensity_level": "peak_triumph_after_25h_wager_success"},
            cause="18h wager timer exceeded (25.6h); Nora signals her successful acquisition to Konrad",
        ),
        "",
        "NORA",
        "Look who finally rejoined the living after hiding in North Hall all Friday. Did Zurich teach you that disappearing for a day raises your market price, Konrad?",
        "Because if you were waiting for empirical results, eighteen hours turned out to be wildly generous. I wrapped mine up before four o'clock. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_archive_keycard",
            magnitude=50,
            changes={"ownership_possession": "npc_tobias_lent_unreturned", "spatial_location": "nora_blazer_pocket", "functional_or_digital_state": "used_in_restricted_faculty_archive_4pm"},
            cause="Nora talked Tobias into lending his restricted faculty archive keycard during Friday afternoon",
        ),
        "",
        "She pats the outside of her tweed blazer pocket with two neat fingers, never breaking her bright, victorious smile at Miriam across the rug. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "peaked_public_display_before_miriam"},
            cause="24h pride timer exceeded (25.6h); Nora flaunts her persuasion win directly in front of Miriam",
        ),
        "",
        "TOBIAS",
        "Hold on, Nora. You told me at three-thirty you needed my archive card for twenty minutes to check a 2022 fellowship ledger before the clerk locked up.",
        "You said you slid it back under my dorm door before dinner. Why did you just pat your blazer pocket, and why did you tap your saucer at Konrad like a bridge partner?",
        "",
        "Tobias sets his notebook hard onto the ottoman, his glance whipping between Nora's teacup and Konrad's single untouched mug. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=75,
            changes={
                "location": "grad_lounge",
                "emotional": "quietly_alarmed -> sharp_betrayed_clarity",
                "knowledge_gained": "deduced_nora_kept_keycard_and_signaled_konrad_with_double_tap",
            },
            cause="Caught Nora's double-tap cue and realized his archive keycard was never returned",
        ),
        "",
        "NORA",
        "Relax, Tobias, your precious faculty clearance is completely safe. I got sidetracked printing two citations and forgot to drop it off.",
        "Honestly, you should be flattered. You lasted longer than anyone else in the cohort before your civic pride did the work for me.",
        "",
        "Miriam does not look at Nora. She closes her fountain pen, folds her forearms along the edge of the reading table, and speaks straight across the firelight to Konrad. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_honest_counterweight",
            trigger_id="trg_honest_counterweight",
            targets=["npc_miriam"],
            magnitude=75,
            changes={"activation_status": "firing", "intensity_level": "sharpened_by_25h_absence"},
            cause="24h candor compact timer overdue (25.5h); Miriam interrogates her own anger at missing him aloud",
        ),
        "",
        "MIRIAM",
        "Nineteen entries, Konrad. Every time-stamp since Tuesday, including twenty-five hours of complete radio silence while Nora worked Tobias like a freshman seminar.",
        "And here is the part that actually irritates me, since we agreed to say the ugly things aloud.",
        "I spent half of Friday morning furious that you did not sit across from me at colloquium. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={"location": "grad_lounge", "emotional": "razor_edged_intimacy -> fierce_conflicted_candor"},
            cause="Publicly confronts the oscillation between engineered scarcity and genuine attraction",
        ),
        "So answer the question from your own index card before Tobias asks it with a subpoena: is staged scarcity the whole trick, or did you actually stay away because Professor Gert rattled you last night?",
        "",
        "TOBIAS",
        "Wait. Professor Gert? Miriam, what happened with Gert last night, and Nora, put my keycard on this table right now.",
        "",
        "Heavy deliberate footsteps echo down the slate vestibule outside the lounge archway. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_grad_lounge",
            magnitude=50,
            changes={"atmosphere": "taut_three_way_standoff_interrupted_by_faculty_approach"},
            cause="Prof. Gert approaches the graduate lounge doorway just as the keycard dispute erupts",
        ),
    ])

    b5 = {
        "turn_metadata": {
            "beat_id": 5,
            "scene_title": "Twenty-Five Hours of Drift",
            "location_id": "loc_grad_lounge",
            "in_world_timestamp": "2026-10-16T21:15:00Z",
            "in_world_day_label": "Friday, Oct 16, 2026, 9:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "25 hours 5 minutes",
            "calendar_check": "Advances monotonically +25h 5m from Thu Oct 15 20:10Z to Fri Oct 16 21:15Z; all four triggers now past cooldown thresholds; Zurich 48h clock down to under 12 hours.",
            "why_cut_here": "Cuts at peak convergence: Nora's stolen archive keycard is exposed, Miriam calls out both her own longing and Konrad's run-in with Gert, and Gert's footsteps echo in the outer vestibule.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tobias wants his archive keycard back from Nora; Miriam wants radical honesty from Konrad; Nora wants Konrad's admiration for her coup.",
                    "what_if_they_fail": "If Gert enters while the keycard is out, Tobias loses faculty clearance and Nora faces an ethics inquiry.",
                    "why_now": "Twenty-five hours of unsupervised drift just collided in one room seconds before Prof. Gert steps through the doorway.",
                },
                "value_charge_flip": "hidden_experiment: contained -> exposed_triangle_under_gerts_doorstep",
                "active_opposition_and_clock": "Prof. Gert is literally in the vestibule outside (seconds away), and his Zurich registrar pre-verification notice just arrived with automated unlock set for 06:00 UTC Saturday (8h 45m away).",
                "someone_behaves_badly": "Nora smugly mocks Tobias's civic pride in public while refusing to hand back his restricted faculty archive keycard.",
            },
            "core_problem": "Leaving four active triggers unattended for twenty-five hours worked too well: Nora escalated past harmless persuasion into restricted faculty archives, and Miriam's forced candor just pierced Konrad's armor in front of witnesses.",
            "pressure_and_dilemma": "Konrad has mere seconds before Gert walks through the archway; he can test Nora's scope exceptions right now or let the room detonate in front of the ethics chair.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "25.6h elapsed (>= 12.0h). Kept Miriam logging 19 time-stamped entries all Friday instead of surrendering her notebook to Gert.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "25.6h elapsed (>= 24.0h). Collides with trg_velvet_mirror_cadence, driving Nora to brag aloud before Miriam about outsmarting Tobias.",
                },
                {
                    "trigger_id": "trg_velvet_mirror_cadence",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "25.6h elapsed (>= 18.0h). Nora fires the saucer double-tap herself to claim her wager victory, though Gert's approaching footsteps are seconds from triggering the faculty-presence suppression.",
                },
                {
                    "trigger_id": "trg_honest_counterweight",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "25.5h elapsed (>= 24.0h). Forces Miriam to voice her anger at missing Konrad aloud while checking whether his absence was tactical scarcity or fear of Gert.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Konrad avoided her for 25 hours after going upstairs toward Gert's wing", "Nora manipulated Tobias out of his archive keycard and used the exact double-tap cue", "She kept 19 detailed journal entries without handing them to Gert"],
                    "falsely_believes": ["Nora only took Tobias's keycard as a shallow parlor dare, not knowing what Nora actually printed"],
                    "hides": ["How keenly she felt Konrad's absence during Friday morning colloquium, until she just voiced half of it"],
                    "must_not_know": ["What specific files Nora printed from the restricted archive", "Gert's Zurich automated verification unlocking at 06:00 UTC"],
                    "nested_tom": ["Miriam believes Tobias thinks she is protecting Konrad out of infatuation rather than testing a hypothesis"],
                },
                "npc_nora": {
                    "knows": ["She borrowed Tobias's keycard at 3:30 PM and printed two explosive archived documents from the restricted faculty files", "Tobias just caught her keeping the card"],
                    "falsely_believes": ["Konrad will admire her boldness rather than recoil from the fallout", "Her prideful urge was entirely self-authored"],
                    "hides": ["The folded archive printout tucked inside her seminar portfolio beside the chair"],
                    "must_not_know": ["Konrad deliberately planted trg_velvet_mirror_cadence on her", "Miriam and Konrad's index-card compact"],
                    "nested_tom": ["Nora believes Miriam thinks she only pulled routine fellowship rosters"],
                },
                "npc_tobias": {
                    "knows": ["Nora lied about sliding his archive keycard under his door", "Nora double-tapped her saucer directly at Konrad", "Miriam suspects something happened between Konrad and Gert last night"],
                    "falsely_believes": ["Nora is acting as Konrad's willing accomplice to raid the archive"],
                    "hides": ["That he pulled Konrad's public visiting bio this morning and found no Zurich publications listed for spring 2025"],
                    "must_not_know": ["What Nora actually printed inside the archive", "Gert's Zurich registrar email"],
                    "nested_tom": ["Tobias believes Konrad thinks nobody noticed his sparse 2025 publication list"],
                },
                "npc_prof_gert": {
                    "knows": ["Zurich's automated registrar ledger sent a pre-verification ping: full transcript report unlocks at 06:00 UTC Saturday and requests confirmation of Konrad's middle name and dissertation advisor"],
                    "falsely_believes": ["The graduate lounge is simply having a routine Friday evening fire"],
                    "hides": ["The printed Zurich pre-verification email folded in his coat pocket"],
                    "must_not_know": ["Nora used Tobias's keycard to enter the restricted faculty archive at 4 PM", "Nora pulled Gert's 2019 ethics-board reprimand"],
                    "nested_tom": ["Gert believes Konrad thinks the weekend will buy him until Monday morning"],
                },
            },
            "cause_and_effect": "Konrad stays absent for twenty-five hours -> Because of that, all four triggers mature off-screen: Nora raids the faculty archive with Tobias's keycard and double-taps her saucer in public, Tobias deduces a link, Miriam confronts Konrad aloud, and Gert walks down the hall toward them.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Secretly whispers her triumph to Konrad in a dark corner.",
                    "original_chosen_reaction": "Taps her own saucer aloud in the middle of the firelit lounge and boasts in front of Miriam and Tobias because her pride demands witnesses.",
                    "new_light_reframe": "Shows how stacking two triggers on one proud adult creates dangerous over-correction rather than neat obedience.",
                    "voice_fingerprint_check": "Economics bravado ('raises your market price', 'wildly generous') dripping with status vanity.",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Pouts silently in the corner or angrily accuses Konrad of cheating with Nora.",
                    "original_chosen_reaction": "Turns her own irritation at missing him into live empirical data and names it across the firelight to test whether Konrad is a coward or an equal.",
                    "new_light_reframe": "Elevates the tension from petty jealousy into a fierce philosophical interrogation of genuine desire versus engineered scarcity.",
                    "voice_fingerprint_check": "Unflinching self-auditing candor ('nineteen entries', 'staged scarcity').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Genuinely startled by the electricity of Miriam's public candor and by how far Nora pushed the wager into Tobias's restricted clearance.",
                    "whole_life_pressure": "Slept barely four hours Thursday night reviewing how to explain his real six-month absence from Zurich.",
                    "sensory_perceptions": {
                        "sight": "Birch flames reflecting off Nora's porcelain saucer; Miriam's steady gaze across the reading table; Tobias's knuckles flat on his notebook.",
                        "hearing": "Crack of hearth logs; Nora's crisp double-tap; Gert's measured boots echoing in the vestibule outside.",
                        "touch_and_kinesthetics": "Warm stoneware mug handle cooling against his fingers.",
                        "smell": "Woodsmoke, rain-wet wool, faint citrus polish.",
                        "taste": "Clean spring water.",
                    },
                    "triggered_memories": ["Realizing in Vienna that an experiment left unmonitored overnight always invents its own variables."],
                    "emotions": {"surface_emotion": "quiet command", "hidden_underlying_emotion": "sharp mix of exhilaration and immediate tactical urgency"},
                    "needs": ["Defuse Nora's reckless bravado before Gert steps through the doorway", "Answer Miriam's honesty without cheap games"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Double-Tap Wager + Rival Prestige Escalator flooding her with intoxicating certainty that she just outplayed everyone on the hill.",
                    "whole_life_pressure": "Her Econometrica submission is still only eighty percent formatted on her desk upstairs.",
                    "sensory_perceptions": {
                        "sight": "Konrad setting down a single mug; Miriam shutting her fountain pen; Tobias's sudden rigid posture.",
                        "hearing": "The chime of her own porcelain saucer; Tobias demanding his card back.",
                        "touch_and_kinesthetics": "Hard plastic corner of Tobias's archive keycard inside her tweed pocket.",
                        "smell": "Birch smoke and lavender wool soap.",
                        "taste": "Sweet chamomile tea.",
                    },
                    "triggered_memories": ["Standing on stage receiving her undergraduate fellowship medal while her rival clapped politely in row three."],
                    "emotions": {"surface_emotion": "radiant smugness", "hidden_underlying_emotion": "wire-thin hunger for Konrad's approval"},
                    "needs": ["Watch Konrad acknowledge her superiority over Miriam", "Keep her folded archive printout hidden until she chooses the moment"],
                    "intentions": "Play off Tobias's anger smoothly until she can show Konrad what she actually pulled.",
                    "internal_monologue": "Wait until Konrad sees what I actually lifted out of that cabinet. Miriam writes essays about human choice while I walk out with the ethics chair's own skeleton.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Honest Counterweight Compact + Unfinished Hypothesis Loop pulling her toward raw truth even in front of witnesses.",
                    "whole_life_pressure": "Her committee advisor emailed a reminder about Monday's bibliography revisions two hours ago.",
                    "sensory_perceptions": {
                        "sight": "Konrad standing still beside the sideboard; Nora patting her pocket; amber firelight across her open journal.",
                        "hearing": "Nora's double ceramic tap; heavy footsteps approaching outside the archway.",
                        "touch_and_kinesthetics": "Cool metal clip of her fountain pen pressed between thumb and forefinger.",
                        "smell": "Woodsmoke and damp cedar.",
                        "taste": "Bitter leftover coffee from dinner.",
                    },
                    "triggered_memories": ["Realizing during her Maine fieldwork that pretending not to care about a subject's fate made her notes flatter, not truer."],
                    "emotions": {"surface_emotion": "cool incisive challenge", "hidden_underlying_emotion": "fierce unsettled vulnerability at admitting she missed him"},
                    "needs": ["Know whether Konrad's absence was manipulative theater or real human caution", "Keep Tobias from blowing up before Gert walks in"],
                    "intentions": "Watch how Konrad handles both Nora and Gert in the next thirty seconds.",
                    "internal_monologue": "Nora is waving a stolen keycard like a trophy and Gert is ten paces down the hall. Let us see whether Konrad protects his toys or actually owns what he started.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Betrayed trust colliding with sharp legal instincts.",
                    "whole_life_pressure": "Still has a moot-brief critique due Saturday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Nora's smug smile; Konrad's calm stance; Miriam's numbered journal pages.",
                        "hearing": "Nora's two porcelain taps; Gert's footsteps coming up the slate hall.",
                        "touch_and_kinesthetics": "Stiff paper edge of his legal notebook under his palm.",
                        "smell": "Woodsmoke and rain on wool.",
                        "taste": "Flat dry tea.",
                    },
                    "triggered_memories": ["Catching a fellow clerk misquoting a deposition transcript during his 2L summer."],
                    "emotions": {"surface_emotion": "controlled anger", "hidden_underlying_emotion": "stinging embarrassment at having been played by Nora"},
                    "needs": ["Recover his archive keycard before Gert sees it missing", "Find out what Nora copied under his clearance log"],
                    "intentions": "Force Nora to hand the card back immediately and check the archive access log tomorrow.",
                    "internal_monologue": "She played my own decency for a wager with Zurich, and my ID number is stamped on whatever cabinet she opened at four o'clock. If Gert walks through that arch right now, my clearance is toast.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Heightened vigilance after Zurich's automated pre-verification email hit his inbox ten minutes ago.",
                    "whole_life_pressure": "Rain soaked his coat hem walking back from the faculty annex to fetch his spare umbrella.",
                    "sensory_perceptions": {
                        "sight": "Warm orange glow spilling out of the graduate lounge archway ahead.",
                        "hearing": "Tobias's raised voice mentioning a keycard just before he rounds the corner.",
                        "touch_and_kinesthetics": "Folded pre-verification printout tucked inside his tweed breast pocket; wet wooden umbrella crook.",
                        "smell": "Wet slate and fireplace smoke.",
                        "taste": "Cool autumn air.",
                    },
                    "triggered_memories": ["Catching a junior fellow forging a sign-out sheet in the restricted stacks back in 2019."],
                    "emotions": {"surface_emotion": "measured evening civility", "hidden_underlying_emotion": "razor alert curiosity at hearing Tobias's tension"},
                    "needs": ["Confirm Konrad's middle name and Zurich advisor before the 06:00 UTC automated transcript unlock", "Check why Tobias sounded sharp inside the lounge"],
                    "intentions": "Step casually into the lounge archway and observe the room.",
                    "internal_monologue": "Zurich's automated ledger releases the full enrollment record at six in the morning. Meanwhile someone inside that lounge just sounded remarkably unhappy about a keycard.",
                    "offscreen_activity": "Professor Gert pauses two steps outside the graduate lounge archway with his umbrella and the folded Zurich pre-verification notice in his pocket, catching the tail end of Tobias's voice.",
                },
            ],
        },
        "screenplay_beat": {"script": s5},
        "player_handoff": {
            "active_dilemma": "Professor Gert is steps from the doorway, Nora is riding high on your double-tap wager with Tobias's archive keycard in her pocket, and Miriam just challenged your honesty in front of everyone.",
            "prompt": "How do you play the next ten seconds before Gert crosses the threshold?",
        },
    }
    beats.append((p5, b5))

    # =========================================================================
    # BEAT 6: Fri Oct 16, 2026 - 9:24 PM | Grad Lounge | "The Exception Test"
    # Tests BOTH Nora's Scope Exceptions + Prof. Gert's 06:00 UTC Zurich Clock!
    # =========================================================================
    p6 = (
        "Before Professor Gert crosses the threshold, I test both scope exceptions on Nora at once: I step past her chair and "
        "ask quietly in a completely flat, uncadenced voice whether winning small bets like Tobias's keycard actually makes her "
        "happy, or if the room feels empty five minutes after the hand closes. Then I turn to Miriam and tell her plainly that "
        "I have zero desire to keep playing parlor tricks on her if she would rather hand her field journal to Professor Gert tonight."
    )
    s6 = "\n".join([
        "INT. GRADUATE LOUNGE - NIGHT",
        "",
        "The smug lift drops clean out of Nora's shoulders. For three silent seconds she stares into her cooling chamomile tea, her hand freezing halfway to her blazer pocket. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_velvet_mirror_cadence",
            trigger_id="trg_velvet_mirror_cadence",
            targets=["npc_nora"],
            magnitude=75,
            changes={"activation_status": "suppressed", "intensity_level": "blocked_by_direct_happiness_probe_and_faculty_presence"},
            cause="Both scope exceptions fire simultaneously: Konrad's flat happiness probe plus Prof. Gert stepping into the archway",
        ),
        "",
        "NORA",
        "(low, clipped)",
        "Do not talk to me like a priest after handing me the dice, Konrad. You think you are the only person on this ridge who notices how quiet a room gets after you win? "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={"emotional": "sleek_predatory_focus -> hollow_stung_defensiveness", "psychological_defense": "bravado_cracked_briefly"},
            cause="Sudden suppression of both pride and wager triggers leaves Nora exposed to the emptiness beneath status-chasing",
        ),
        "",
        "Professor Gert steps cleanly into the archway, shaking rain off a black wool umbrella into the brass stand. Nora smoothly draws Tobias's plastic keycard from her blazer and slides it half-way beneath her cork coaster. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=50,
            changes={"activation_status": "suppressed", "intensity_level": "inactive_during_faculty_presence"},
            cause="Formal faculty presence (Prof. Gert) triggers the scope exception on Rival Prestige Escalator",
        ),
        "",
        "PROF. GERT",
        "Good evening, all. Do not let an old committee chair chill the hearth. I only came back for my spare spectacles and happened to catch the rain.",
        "Nora, careful with that cork coaster. The moisture warps the magnetic strips on faculty archive cards, and the registrar charges forty dollars to re-issue them. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_archive_keycard",
            magnitude=25,
            changes={"spatial_location": "under_cork_coaster_spotted_by_gert"},
            cause="Prof. Gert immediately spots the pale blue corner of the restricted archive card peeking out",
        ),
        "",
        "Tobias reaches across the low table, plucks the card out from beneath Nora's coaster, and slips it flat into his breast pocket without looking away from Gert.",
        "",
        "TOBIAS",
        "My fault, Professor. I lent Nora my clearance for a 2022 fellowship table and forgot to log the return slip before dinner.",
        "",
        "PROF. GERT",
        "Generous of you, Tobias. Just make sure the logbook matches the swipe stamps by Monday morning. Our accreditation visitors have no sense of humor about unsigned archive entries.",
        "",
        "Gert turns his spectacles neatly toward Miriam's leather notebook on the reading table, then over to Konrad beside the sideboard.",
        "",
        "PROF. GERT",
        "Miriam, speaking of Monday's ethics-board review, I trust those informal field notes you have been keeping are strictly self-observation and not an unapproved study on your fellow residents?",
        "And Mr. Lindner, a small piece of good luck before I head down the mountain. Zurich's registrar uses an automated early-morning European verification ledger. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=50,
            changes={"location": "grad_lounge", "social_relational": "tightens_zurich_deadline_to_0600_utc_saturday", "emotional": "dry_institutional_command -> quiet_checkmate_courtesy"},
            cause="Gert announces the automated Zurich verification unlocking before dawn and pressures Miriam publicly",
        ),
        "Their pre-verification ping landed twenty minutes ago. The full enrollment transcript unlocks automatically at six tomorrow morning, eight and a half hours from now.",
        "They only asked me to double-check your middle initial and your spring 2025 advisor's surname before the file closes. Shall I put down Dr. Brunner, or did you switch chairs before that quiet April?",
        "",
        "Miriam lays her palm flat across her closed journal, looking directly at Gert without flinching, then angles her chin once toward the rain-streaked balcony door. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={"emotional": "fierce_conflicted_candor -> steady_protective_resolve", "knowledge_gained": "learned_konrads_zurich_transcript_unlocks_at_0600_utc_saturday"},
            cause="Hears Gert's dawn transcript deadline and refuses to hand over her journal under pressure",
        ),
        "",
        "MIRIAM",
        "Strictly self-observation, Professor. Mostly about how quickly smart adults mistake institutional anxiety for virtue.",
        "Goodnight, Professor. Drive slow past the switchbacks.",
        "",
        "PROF. GERT",
        "Always do, Miriam. Goodnight, everyone. Mr. Lindner, my study lamp stays on until ten if you remember that advisor's name.",
    ])

    b6 = {
        "turn_metadata": {
            "beat_id": 6,
            "scene_title": "The Exception Test",
            "location_id": "loc_grad_lounge",
            "in_world_timestamp": "2026-10-16T21:24:00Z",
            "in_world_day_label": "Friday, Oct 16, 2026, 9:24 PM",
        },
        "author_simulation": {
            "time_step_duration": "9 minutes",
            "calendar_check": "Advances monotonically +9m to Fri Oct 16 21:24Z; Zurich automated transcript unlock is 8 hours 36 minutes away (Sat Oct 17 06:00Z).",
            "why_cut_here": "Cuts right as Gert exits after pinning the dawn Zurich clock on Konrad, Nora's triggers drop into suppression leaving her raw and cornered with Tobias, and Miriam signals the balcony.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gert wants Konrad to blink over the advisor's name and wants Miriam to disclose any rogue study; Tobias wants to shield his clearance while cornering Nora once Gert leaves.",
                    "what_if_they_fail": "If Miriam yields her journal now, Konrad's cover and conditioning both implode before midnight; if Konrad bluffs the advisor name, Zurich's 06:00 UTC file proves deliberate fraud.",
                    "why_now": "Zurich's pre-verification notice just compressed the 48-hour clock down to 8.5 hours.",
                },
                "value_charge_flip": "nora_dominance: euphoric -> stripped_hollow; zurich_clock: vague_weekend -> 8h36m_razor_edge",
                "active_opposition_and_clock": "Zurich automated registrar transcript unlocks at 06:00 UTC Saturday (8h 36m remaining); Gert's study lamp stays on until 10:00 PM.",
                "someone_behaves_badly": "Prof. Gert puts Miriam on the spot in front of her peers over Monday's ethics review while publicly flagging the hidden keycard under Nora's coaster.",
            },
            "core_problem": "Konrad's exception test strips Nora's artificial euphoria cleanly, proving she still has a bruised human conscience underneath, right as Gert's dawn transcript clock removes every comfortable exit.",
            "pressure_and_dilemma": "Konrad must decide whether to walk onto the balcony and tell Miriam the unvarnished truth before dawn, while inside Tobias is about to interrogate Nora over what she actually accessed in the restricted archive.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam withholds her journal from Gert, though now out of deliberate self-authored poise as much as curiosity.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Explicit scope exception ('Inactive during formal faculty evaluations / presence') shuts down Nora's pride escalator the instant Gert enters.",
                },
                {
                    "trigger_id": "trg_velvet_mirror_cadence",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "BOTH scope exceptions fire at once: Konrad's flat uncadenced happiness probe AND Gert's physical presence drop the wager into suppressed state, exposing Nora's hollow ache.",
                },
                {
                    "trigger_id": "trg_honest_counterweight",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Konrad offering her an unguarded exit to hand her journal to Gert spikes Miriam's chosen loyalty, prompting her subtle balcony signal.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": ["Konrad's flat question stripped the thrill out of her wager in one breath", "Gert spotted the archive keycard under her coaster", "Tobias covered for her in front of Gert only to corner her alone next", "Konrad faces a 06:00 UTC Zurich verification crisis"],
                    "falsely_believes": ["Konrad asked that cruel question only to humiliate her in front of Miriam"],
                    "hides": ["The folded archive printout inside her portfolio containing Gert's 2019 reprimand and Konrad's strange sponsorship letter"],
                    "must_not_know": ["The exact mechanics of Konrad's acoustic conditioning", "What Konrad will confess to Miriam on the balcony"],
                    "nested_tom": ["Nora believes Tobias thinks she only pulled routine 2022 fellowship budgets"],
                },
                "npc_miriam": {
                    "knows": ["Konrad gave her full permission to hand her notebook to Gert", "Zurich's transcript ledger unlocks at 06:00 UTC tomorrow and Gert doubts Konrad's spring 2025 advisor", "Konrad rattled Nora with one flat honest question"],
                    "falsely_believes": ["Konrad's Zurich gap might be an academic dispute or quiet burnout"],
                    "hides": ["Her three suspect journal pages and her rising pull toward Konrad"],
                    "must_not_know": ["What Nora actually printed inside the restricted faculty archive"],
                    "nested_tom": ["Miriam believes Gert thinks she is covering for a romantic crush rather than holding an active ethical line"],
                },
                "npc_tobias": {
                    "knows": ["Gert saw the archive card under Nora's coaster and expects the logbook to match by Monday", "Zurich's registrar is about to verify Konrad's spring 2025 gap at dawn", "Miriam just signaled Konrad toward the balcony"],
                    "falsely_believes": ["Nora took something minor from the archive purely to impress Konrad"],
                    "hides": ["His determination to search Nora's portfolio the second Gert's footsteps clear the hall"],
                    "must_not_know": ["Gert's 2019 ethics-board reprimand hidden in Nora's folder"],
                    "nested_tom": ["Tobias believes Nora thinks covering for her in front of Gert means she is off the hook"],
                },
                "npc_prof_gert": {
                    "knows": ["Nora had Tobias's restricted archive card under a coaster", "Miriam refused to hand over her journal cleanly", "Konrad did not volunteer Dr. Brunner's name or a replacement"],
                    "falsely_believes": ["Nora merely borrowed the card carelessly for economics tables"],
                    "hides": ["That Dr. Brunner retired from Zurich in late 2024, making the name another quiet trap"],
                    "must_not_know": ["Nora already pulled his 2019 ethics-board reprimand out of the restricted cabinet"],
                    "nested_tom": ["Gert believes Konrad thinks he has until Monday if he stays quiet tonight"],
                },
            },
            "cause_and_effect": "Konrad triggers both of Nora's scope exceptions right as Gert enters -> Because of that, Nora's engineered bravado collapses and Gert spots the hidden keycard, compresses the Zurich clock to 06:00 UTC Saturday, and pushes Miriam to invite Konrad onto the balcony.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Breaks down weeping on the hearth rug and confesses all her insecurities.",
                    "original_chosen_reaction": "Snaps back with dry stung bitterness ('Do not talk to me like a priest after handing me the dice') and smoothly hides the card under cork the second Gert walks in.",
                    "new_light_reframe": "Preserves Nora's sharp dignity while making the sudden hollowness beneath her status games ache credibly.",
                    "voice_fingerprint_check": "Sharp gambler-economist wit even when cornered.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Confiscates Tobias's keycard and puts Konrad under campus arrest.",
                    "original_chosen_reaction": "Notes the forty-dollar re-issue fee with neighborly calm, plants a second factual trap with a retired advisor's name (Dr. Brunner), and lets the 06:00 UTC clock do the violence.",
                    "new_light_reframe": "Heightens dread through quiet institutional inevitability rather than yelling.",
                    "voice_fingerprint_check": "Gentle rural academic menace ('moisture warps the magnetic strips', 'drive slow past the switchbacks').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sobered by seeing Nora's hollowness once the wager dropped, and unexpectedly moved by Miriam's refusal to fold under Gert's gaze.",
                    "whole_life_pressure": "Eight hours and thirty-six minutes before Zurich's automated transcript report hits Gert's inbox.",
                    "sensory_perceptions": {
                        "sight": "Pale blue corner of Tobias's keycard slipping under cork; Miriam's hand flat over her leather journal; rain streaking the balcony glass.",
                        "hearing": "Rain tapping the French doors; Gert's umbrella dripping into brass; Nora's low bitter retort.",
                        "touch_and_kinesthetics": "Dry heat of the hearth against his left side; cool draft leaking through the balcony door frame.",
                        "smell": "Wet wool umbrella, birch ash, cooling chamomile.",
                        "taste": "Dry neutral air.",
                    },
                    "triggered_memories": ["Watching a colleague in Zurich burn his bridges cleanly rather than keep maintaining a half-true fellowship biography."],
                    "emotions": {"surface_emotion": "composed gravity", "hidden_underlying_emotion": "quiet fatigue with parlor games and sudden pull toward telling Miriam the real truth"},
                    "needs": ["Step onto the balcony with Miriam without leaving another trick on the table", "Decide how to face the 06:00 UTC deadline"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Both conditional triggers abruptly suppressed, leaving an eerie, unbuffered crash from high euphoria into stinging self-awareness.",
                    "whole_life_pressure": "Her Econometrica deadline is now two and a half hours away and she has not touched a single table since lunch.",
                    "sensory_perceptions": {
                        "sight": "Tobias's fingers lifting the blue card from under her coaster; Miriam tilting her chin toward the balcony for Konrad.",
                        "hearing": "Konrad's flat uncadenced question echoing in the sudden quiet.",
                        "touch_and_kinesthetics": "Cold damp cork ring clinging briefly to her fingertip.",
                        "smell": "Warm woodsmoke turning faintly sour with anxiety.",
                        "taste": "Flat lukewarm chamomile.",
                    },
                    "triggered_memories": ["Sitting alone in her Chicago dorm room at midnight after winning an honors prize and realizing nobody stayed to eat pizza with her."],
                    "emotions": {"surface_emotion": "stiff composure", "hidden_underlying_emotion": "raw humiliation curdling into dangerous fury"},
                    "needs": ["Get past Tobias's impending interrogation", "Regain leverage over both Konrad and Miriam"],
                    "intentions": "Wait for Gert to leave, then decide whether to show Tobias the archive printout so she is not the only one bleeding tonight.",
                    "internal_monologue": "He used a parlor tone to wind me up, watched me steal a keycard, and then looked at me like a sad case study right before giving Miriam a quiet balcony invitation. Fine. Let Tobias see what is inside my folder.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Honest Counterweight Compact harmonizing with her own independent defiance of institutional bullying.",
                    "whole_life_pressure": "Her damp left boot sole squeaks faintly against the slate hearthstone.",
                    "sensory_perceptions": {
                        "sight": "Gert's spectacles catching firelight; Nora's sudden brittle slump; fog pressing thick against the balcony panes.",
                        "hearing": "Gert naming 6:00 AM tomorrow with surgical gentleness.",
                        "touch_and_kinesthetics": "Cool smooth leather cover of her journal under her palm.",
                        "smell": "Rain air seeping under the French door weatherstripping.",
                        "taste": "Clean cool air.",
                    },
                    "triggered_memories": ["Standing up to a department chair during her master's defense when he tried to dismiss her rural informants as anecdotal."],
                    "emotions": {"surface_emotion": "unflinching grace", "hidden_underlying_emotion": "fierce protective curiosity toward Konrad"},
                    "needs": ["Get Konrad outside into the fog away from witnesses", "Hear the real truth about those six months before sunrise"],
                    "intentions": "Move toward the slate balcony the moment Gert clears the vestibule.",
                    "internal_monologue": "He handed me the exit in front of Gert and did not flinch once. Whatever happened in Zurich for six months, I am going to hear it from his own mouth out on the wet slate.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp legal damage-control mode overriding social politeness.",
                    "whole_life_pressure": "His archive clearance is tied directly to his spring law-review fellowship stipend.",
                    "sensory_perceptions": {
                        "sight": "Pale blue keycard edge sticking out from cork; Nora's thick leather portfolio leaning against her chair leg.",
                        "hearing": "Gert warning him about unsigned swipe stamps.",
                        "touch_and_kinesthetics": "Cool laminated card slipping safely back into his breast pocket.",
                        "smell": "Wet umbrella wool and woodsmoke.",
                        "taste": "Bitter metallic tension.",
                    },
                    "triggered_memories": ["Having to explain a misfiled exhibit stamp to a federal clerk during summer internship."],
                    "emotions": {"surface_emotion": "clipped procedural calm", "hidden_underlying_emotion": "cold determination to force the truth out of Nora"},
                    "needs": ["See every single page Nora copied under his swipe ID right now"],
                    "intentions": "Block Nora from leaving the lounge the instant Gert closes the vestibule door.",
                    "internal_monologue": "I covered for you in front of Gert so my own stipend did not go up in smoke, Nora. The second his boots hit the stairwell, you are opening that portfolio.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet academic pride in catching discrepancies without ever raising his voice.",
                    "whole_life_pressure": "Needs to pick up his spare spectacles from his study desk and drive down Route 100 before freezing mist sets in.",
                    "sensory_perceptions": {
                        "sight": "Blue keycard peeking from under Nora's coaster; Miriam shielding her journal; Konrad's still posture.",
                        "hearing": "Tobias's quick cover story; Miriam's crisp barb about institutional anxiety.",
                        "touch_and_kinesthetics": "Cold wet umbrella handle sliding into the brass stand and back out.",
                        "smell": "Birch hearth smoke and rain.",
                        "taste": "Dry cool night air.",
                    },
                    "triggered_memories": ["Remembering Dr. Brunner's retirement dinner notice from Zurich two autumns ago."],
                    "emotions": {"surface_emotion": "polite elder irony", "hidden_underlying_emotion": "cold certainty that Konrad's story has a hole"},
                    "needs": ["Return to his study until ten and be online at 06:00 UTC for the Zurich transcript"],
                    "intentions": "Retire to his study to log the keycard sighting and wait for Konrad to either confess or hang himself.",
                    "internal_monologue": "Brunner retired in December 2024. If Lindner comes upstairs before ten claiming Brunner signed off on his spring term, I will not even need the six-o'clock email.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s6},
        "player_handoff": {
            "active_dilemma": "Gert has retreated to his study with the 06:00 UTC Zurich clock live, Tobias is already turning on Nora over the archive card, and Miriam is stepping toward the rain-slick slate balcony.",
            "prompt": "Do you follow Miriam onto the balcony and drop the chessmaster armor, or stay inside to contain Nora and Tobias?",
        },
    }
    beats.append((p6, b6))

    # =========================================================================
    # BEAT 7: Fri Oct 16, 2026 - 9:40 PM | Slate Balcony | "Fog on the Slate Rail"
    # Genuine Candor, Sensual Adult HBO Subtext, Unspoken Hedonism vs. Meaning Tension
    # =========================================================================
    p7 = (
        "I leave Tobias to press Nora inside and follow Miriam out onto the rain-slick slate balcony overlooking the dark "
        "Green Mountain valley. I shut the French door behind us, plant both open palms flat on the wet stone railing with zero "
        "cadence cues and zero unfinished sentences, and tell her plainly that Zurich's transcript will show a six-month gap "
        "before sunrise because I walked away from my fellowship to study how smart adults surrender their own agency, and "
        "because Dr. Brunner retired before spring even started."
    )
    s7 = "\n".join([
        "EXT. GRADUATE LOUNGE SLATE BALCONY - NIGHT",
        "",
        "Thick autumn fog swallows the valley pines below. Warm amber light spills weakly across the wet slate from the French glass behind them, turning rain beads along Miriam's dark wool collar into silver pins. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_slate_balcony",
            magnitude=25,
            changes={"lighting": "dim_amber_window_spill_in_thick_fog", "atmosphere": "hushed_exposed_intimacy"},
            cause="Konrad and Miriam step into the cold fog away from the lounge politics",
        ),
        "",
        "Miriam steps up beside him at the stone rail, close enough that her damp wool sleeve brushes his coat forearm. She does not step back.",
        "",
        "MIRIAM",
        "Dr. Brunner retired before spring. So Gert laid a neat little New England snare right in front of the fire, and instead of walking upstairs to spin him a story, you came out here in the rain and handed me the real knife.",
        "Stop moving for two seconds, Konrad. Leave your hand right where it is on the slate.",
        "",
        "She turns half-inward toward him and presses two cool fingers, then the full flat of her palm, cleanly over the back of his knuckles and wrist on the wet railing. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "slate_balcony",
                "emotional": "steady_protective_resolve -> raw_ambivalent_intimacy",
                "knowledge_gained": "konrads_six_month_zurich_gap_was_deliberate_and_brunner_retired",
                "trust_in_konrad": "volatile_earned_closeness",
            },
            cause="Konrad abandons acoustic tricks and hands her the unvarnished truth about Zurich",
        ),
        "",
        "MIRIAM",
        "Ninety-six beats a minute, maybe a hundred. You are not calm at all.",
        "Do you have any idea how irritating it is to spend forty-eight hours building a clean ethnographic case that a man is a hollow chessmaster, only to find out his pulse gives him away in the fog? "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_honest_counterweight",
            trigger_id="trg_honest_counterweight",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "deepened_into_genuine_vulnerability"},
            cause="Konrad's unguarded candor turns the candor compact from a test of manipulation into real human friction",
        ),
        "",
        "Her palm stays over his hand a full beat longer than any field test requires before she slides her fingers slowly back into her coat pocket. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=25,
            changes={"activation_status": "suppressed", "intensity_level": "momentarily_undercut_by_plain_candor"},
            cause="Konrad left zero riddles or unfinished sentences, quieting the curiosity hook so Miriam's own chosen desire speaks",
        ),
        "",
        "MIRIAM",
        "Answer me straight, while there is no porcelain rim within ten feet of us.",
        "I saw what happened to Nora in there five minutes ago when you asked her whether winning made her happy. She looked like someone had pulled the floorboards out from under a staged apartment.",
        "Is that what you spent six months away from Zurich learning? That getting people to jump on cue feels thrilling for three minutes and tastes like wet ash by midnight?",
        "",
        "She leans one shoulder lightly against the stone pillar, facing him directly in the mist, voice dropping low enough to vanish under the rain.",
        "",
        "MIRIAM",
        "Because I am going to tell you my part of the compact, and I am only saying it once.",
        "The thing that scared me most since Tuesday was not suspecting you were nudging the room. It was realizing how wide awake my own mind felt whenever you refused to treat me like fragile porcelain.",
        "If this confession right here is just your highest-grade move, tell me now so I can hate you cleanly before six o'clock. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={"location": "slate_balcony", "emotional": "composed_gravity -> unguarded_human_reckoning"},
            cause="Miriam meets his confession with fierce adult honesty and physical closeness",
        ),
        "And if it is not a move, then what on earth are you going to do when that French door opens behind us?",
    ])

    b7 = {
        "turn_metadata": {
            "beat_id": 7,
            "scene_title": "Fog on the Slate Rail",
            "location_id": "loc_slate_balcony",
            "in_world_timestamp": "2026-10-16T21:40:00Z",
            "in_world_day_label": "Friday, Oct 16, 2026, 9:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "16 minutes",
            "calendar_check": "Advances monotonically +16m to Fri Oct 16 21:40Z; 8 hours 20 minutes remain before Zurich's 06:00 UTC automated transcript unlock.",
            "why_cut_here": "Cuts at the height of adult romantic and philosophical honesty right before the unseen explosion inside the lounge reaches the balcony door.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants to verify with her own hands and sharp questions whether Konrad's confession is authentic human presence or his highest-order trick.",
                    "what_if_they_fail": "If Konrad retreats into smooth performance, Miriam closes the door on him forever; if he stays real, he risks genuine attachment right as his cover collapses.",
                    "why_now": "Eight hours before dawn, alone in the cold mountain fog with zero cues left in play.",
                },
                "value_charge_flip": "relational_truth: engineered_duel -> fragile_earned_intimacy",
                "active_opposition_and_clock": "Zurich 06:00 UTC transcript unlock (8h 20m); meanwhile inside the lounge, Tobias is forcing Nora to open her portfolio and discovering the restricted archive printout.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Once every acoustic cue and chess trick is laid down, both Konrad and Miriam have to confront the terrifying question of whether real connection can survive being born inside an experiment.",
            "pressure_and_dilemma": "Miriam refuses to surrender her analytical pride, yet her own body and mind recognize genuine aliveness; inside the lounge, Nora's hurt pride is about to turn Tobias into a nuclear third party.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "suppressed_by_context",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Konrad spoke plainly with zero riddles or unfinished sentences, momentarily quieting the curiosity-hook so Miriam's reaction comes from unforced clarity.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Gert has left the lounge; inside, Tobias's confrontation rekindles Nora's pride into defensive retaliation using her archive printout.",
                },
                {
                    "trigger_id": "trg_velvet_mirror_cadence",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Still dampened from Konrad's flat happiness probe; Nora feels bitter clarity rather than playful euphoria as she hands Tobias the printout.",
                },
                {
                    "trigger_id": "trg_honest_counterweight",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Fires at its deepest philosophical register: Miriam openly contrasts empty three-minute control thrills against feeling wide awake beside an equal.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Konrad deliberately left Zurich for six months to study how smart adults trade away agency", "Dr. Brunner retired before spring 2025, making Gert's question a deliberate snare", "Konrad's physical pulse raced under her palm in the fog"],
                    "falsely_believes": ["Tobias and Nora inside are merely arguing over an unsigned library logbook"],
                    "hides": ["How strongly she wanted to stay closer when she pulled her hand off his wrist"],
                    "must_not_know": ["Nora just handed Tobias a restricted archive printout containing Gert's 2019 reprimand and Konrad's mysterious sponsorship letter"],
                    "nested_tom": ["Miriam believes Konrad thinks she is still deciding whether to protect him or expose him at dawn"],
                },
                "npc_tobias": {
                    "knows": ["He just forced Nora to open her leather portfolio inside the lounge", "The printout inside contains Prof. Gert's sealed 2019 ethics-board reprimand AND Konrad's original visiting-fellow sponsorship letter carrying an unrecognized external signature"],
                    "falsely_believes": ["Konrad might have been placed on Alder Ridge by an undisclosed outside sponsor to run covert behavioral trials"],
                    "hides": ["His shock at seeing Gert's own buried 2019 reprimand alongside Konrad's letter"],
                    "must_not_know": ["What Konrad just confessed privately to Miriam on the balcony"],
                    "nested_tom": ["Tobias believes Miriam thinks Konrad is merely a charming academic rogue rather than someone backed by a phantom signatory"],
                },
                "npc_nora": {
                    "knows": ["Tobias just read both pages of her restricted archive printout", "Konrad and Miriam have been alone together in the dark fog on the balcony for sixteen minutes"],
                    "falsely_believes": ["Konrad played her purely as disposable distraction while wooing Miriam"],
                    "hides": ["The quiet stab of shame beneath her cold anger"],
                    "must_not_know": ["Konrad dropped every cue on the balcony and confessed his real vulnerability"],
                    "nested_tom": ["Nora believes Konrad thinks she is too rattled by Gert to retaliate tonight"],
                },
                "npc_prof_gert": {
                    "knows": ["He is seated in his study waiting until ten to see if Konrad knocks", "Zurich's full transcript arrives at 06:00 UTC"],
                    "falsely_believes": ["His 2019 ethics-board reprimand remains safely sealed inside the restricted cabinet"],
                    "hides": ["His old 2019 accreditation lapse"],
                    "must_not_know": ["Nora copied his sealed 2019 file and Tobias is holding it ten yards from the balcony"],
                    "nested_tom": ["Gert believes the fellows are finishing a quiet evening downstairs"],
                },
            },
            "cause_and_effect": "Konrad drops every trick and confesses the real Zurich gap on the foggy balcony -> Because of that, Miriam tests his pulse with her bare palm and voices genuine earned intimacy, while inside the lounge Tobias uncovers Nora's restricted archive printout.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Swoons into an instant breathless kiss the moment he confesses a dark secret.",
                    "original_chosen_reaction": "Uses her anthropologist instincts to check his radial pulse on the wet slate, mocks her own case file dryly, and names the difference between empty control and genuine aliveness without surrendering her edge.",
                    "new_light_reframe": "Makes the sensual tension electric precisely because she stays 100% lucid, adult, and un-subjugated.",
                    "voice_fingerprint_check": "Dry empirical intimacy ('ninety-six beats a minute', 'tastes like wet ash by midnight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Disarmed by the quiet warmth of Miriam's hand staying over his knuckles a beat too long; realizes winning Nora's wager felt thin beside one honest minute in the rain.",
                    "whole_life_pressure": "Cold mountain damp seeping through his coat cuffs; 8 hours 20 minutes to sunrise verification.",
                    "sensory_perceptions": {
                        "sight": "Silver rain beads along Miriam's dark wool collar; mist blurring the valley ridge into pewter.",
                        "hearing": "Steady soft hiss of rain in pine needles; muffled sharp voices briefly rising inside the lounge glass.",
                        "touch_and_kinesthetics": "Cool wet slate under his palms; lingering warmth across his knuckles where Miriam's hand rested.",
                        "smell": "Cold Vermont spruce, wet stone, faint dark cedar from Miriam's wool coat.",
                        "taste": "Clean cold fog.",
                    },
                    "triggered_memories": ["Standing on an autumn bridge in Basel wishing someone would argue back without flinching."],
                    "emotions": {"surface_emotion": "open unhurried steadiness", "hidden_underlying_emotion": "deep unnerving pull toward genuine connection over control"},
                    "needs": ["Know what Miriam chooses for her journal before sunrise", "Prepare for whatever happens when the balcony door opens"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Curiosity trigger quieted by plain truth, leaving her own unforced attraction and sharp ethical spine fully in charge.",
                    "whole_life_pressure": "Her wool coat hem is soaking through in the mountain mist.",
                    "sensory_perceptions": {
                        "sight": "Konrad's hands flat and open on the dark slate; pale mist rolling past his shoulders.",
                        "hearing": "Rain drumming softly on balcony eaves; faint click of a chair scraping inside the lounge.",
                        "touch_and_kinesthetics": "The steady thrum of his wrist pulse still tingling against her palm inside her pocket; wool brushing wool.",
                        "smell": "Wet slate, spruce resin, faint dark coffee still clinging to his collar.",
                        "taste": "Cold clean rainwater air.",
                    },
                    "triggered_memories": ["Looking out at foggy coastal pines in Maine and realizing she did not want a safe, predictable life."],
                    "emotions": {"surface_emotion": "lucid unguarded candor", "hidden_underlying_emotion": "fierce adult longing fighting clean skepticism"},
                    "needs": ["Know whether Konrad truly means what he just put on the rail", "Decide what to do with her journal before dawn"],
                    "intentions": "Listen to Konrad's next answer with zero armor.",
                    "internal_monologue": "Ninety-six beats a minute and his hands stayed flat on the stone. No double-tap, no half-finished lure. If I walk back inside with him, I am choosing it with both eyes wide open.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Protective alarm spiking into full trial-lawyer adrenaline.",
                    "whole_life_pressure": "His archive swipe log is tied directly to the two pages now trembling in his hand.",
                    "sensory_perceptions": {
                        "sight": "Two crisp laser-printed archive sheets under the hearth lamp: Gert's 2019 sealed reprimand and Konrad's sponsorship letter with an unfamiliar signatory.",
                        "hearing": "Nora's quiet furious voice explaining where she found them.",
                        "touch_and_kinesthetics": "Sharp paper edges pressed between his damp thumbs.",
                        "smell": "Toner ink and birch smoke.",
                        "taste": "Dry copper edge of shock.",
                    },
                    "triggered_memories": ["Finding an undisclosed conflict-of-interest memo buried in a discovery box during summer clerkship."],
                    "emotions": {"surface_emotion": "grim focus", "hidden_underlying_emotion": "fierce alarm for Miriam out on that balcony"},
                    "needs": ["Confront Konrad in front of Miriam immediately", "Keep Nora from burning down everyone's career in blind anger"],
                    "intentions": "Step out onto the slate balcony with the printout right now.",
                    "internal_monologue": "Gert buried a 2019 reprimand, and somebody outside the university signed Konrad's fellowship endorsement under a seal nobody here recognizes. Miriam needs to see this paper before she trusts a single word he says.",
                    "offscreen_activity": "Tobias forces Nora to open her portfolio inside the lounge, reads both pages of the restricted archive printout in grim disbelief, and walks straight toward the balcony French door with Nora right behind him.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Wounded pride re-igniting sharply as she sees Konrad and Miriam's silhouettes standing close through the rain-beaded balcony glass.",
                    "whole_life_pressure": "Her Econometrica robustness table is officially abandoned for tonight.",
                    "sensory_perceptions": {
                        "sight": "Two dark silhouettes standing inches apart by the wet stone rail beyond the glass.",
                        "hearing": "Tobias's boots striding across the rug toward the brass latch.",
                        "touch_and_kinesthetics": "Cold empty leather portfolio tucked under her arm.",
                        "smell": "Fireplace ash and rain draft.",
                        "taste": "Bitter dry pride.",
                    },
                    "triggered_memories": ["Refusing to blink when a senior professor cut her funding proposal in half."],
                    "emotions": {"surface_emotion": "icy poise", "hidden_underlying_emotion": "burning resentment at realizing she was treated as a test piece while Miriam got honesty"},
                    "needs": ["Put the real leverage on the table in front of all three of them", "Refuse to play the fool for another second"],
                    "intentions": "Follow Tobias to the balcony threshold and watch Konrad explain the mystery signatory.",
                    "internal_monologue": "You asked me if winning felt empty five minutes later, Konrad. Let us see how full your hands feel when you explain who signed your sponsorship letter.",
                    "offscreen_activity": "Nora hands Tobias the folded archive printout in cold defiance and follows him directly to the balcony French door.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical satisfaction waiting out the final twenty minutes before ten o'clock.",
                    "whole_life_pressure": "Ruth texted asking if he left the ridge yet because fog visibility dropped below fifty yards.",
                    "sensory_perceptions": {
                        "sight": "Brass desk clock ticking toward 9:40 PM; quiet green banker's lamp.",
                        "hearing": "Rain steady against the administration wing roof.",
                        "touch_and_kinesthetics": "Warm wool sleeves resting on his mahogany desk.",
                        "smell": "Old ledger ink and cooling tea.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Locking his office door at ten sharp every Friday for twenty years."],
                    "emotions": {"surface_emotion": "patient resolve", "hidden_underlying_emotion": "quiet vigilance"},
                    "needs": ["Text Ruth he is leaving at ten sharp", "Check his inbox at six tomorrow morning"],
                    "intentions": "Pack his briefcase at 10:00 PM and drive carefully down Route 100.",
                    "internal_monologue": "Twenty minutes left before I turn off the lamp. If Lindner chooses silence tonight, Zurich speaks for him at six.",
                    "offscreen_activity": "Professor Gert texts his wife Ruth that he will leave campus at ten sharp and double-checks that his Zurich pre-verification email is flagged for 06:00 UTC.",
                },
            ],
        },
        "screenplay_beat": {"script": s7},
        "player_handoff": {
            "active_dilemma": "Miriam just met your confession with lucid, unguarded honesty and asked what happens when the balcony door opens behind you.",
            "prompt": "What do you ask Miriam before stepping back inside?",
        },
    }
    beats.append((p7, b7))

    # =========================================================================
    # BEAT 8: Fri Oct 16, 2026 - 9:52 PM | Slate Balcony | "The Two-Key Reckoning"
    # Cliffhanger / Crisis: Tobias & Nora Emerge with Archive Printout (Gert's 2019 Reprimand + Konrad's Sponsor Letter!)
    # =========================================================================
    p8 = (
        "I do not ask Miriam to lie for me or cover the Zurich gap. I keep my voice low and ask what she actually wants to do "
        "with her field journal before six o'clock: stay above the hill as an observer, burn the three suspect pages, or step "
        "back inside beside me right now and face whatever Tobias and Nora just dragged out of the faculty archive."
    )
    s8 = "\n".join([
        "EXT. GRADUATE LOUNGE SLATE BALCONY - NIGHT",
        "",
        "Miriam draws a quiet breath in the mist, her hand lifting half an inch from her coat pocket as if to speak, when the brass latch snaps sharply behind them. The French door swings wide, spilling warm amber light over both of them in the fog.",
        "",
        "Tobias steps straight out onto the wet slate without his coat, holding two crisp laser-printed archive sheets shielded under one forearm. Nora stands framed right behind him in the warm doorway, pale, composed, and utterly stripped of her earlier smugness. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_archive_printout",
            magnitude=75,
            changes={
                "ownership_possession": "npc_tobias_holding_copied_by_nora",
                "spatial_location": "slate_balcony_in_tobias_hand",
                "functional_or_digital_state": "contains_gert_2019_reprimand_and_konrad_mystery_sponsor_letter",
            },
            cause="Tobias brings Nora's restricted archive printout onto the balcony to confront Konrad in front of Miriam",
        ),
        "",
        "TOBIAS",
        "Saves you the walk inside, Konrad. And Miriam, before you decide what to burn or keep for six o'clock, you should see what Nora pulled out of the restricted faculty cabinet under my swipe ID at four this afternoon. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={"location": "slate_balcony", "emotional": "sharp_betrayed_clarity -> cold_trial_confrontation"},
            cause="Catches Konrad and Miriam standing close in the fog while holding explosive archive proof",
        ),
        "Page one is Professor Gert's sealed 2019 ethics-board reprimand for approving an unvetted visiting fellow without registrar confirmation. That is why the old man is sweating blood over your Zurich dates tonight.",
        "Page two is your own original visiting-fellow sponsorship letter for Alder Ridge. Not signed by Dr. Brunner. Not signed by any Zurich chair on the public roster.",
        "Signed by an external private foundation in Basel whose signatory line was stamped 'Confidential Trustee Override' three weeks before you ever set foot on this ridge.",
        "",
        "Tobias holds the second sheet up toward the amber window glare so Miriam can read the crisp bold seal without stepping away from the rail. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "emotional": "raw_ambivalent_intimacy -> stunned_razor_focus",
                "knowledge_gained": "learned_gerts_2019_reprimand_and_konrads_basel_trustee_override_letter",
            },
            cause="Discovers Konrad omitted a confidential Basel sponsorship override even during his balcony confession",
        ),
        "",
        "MIRIAM",
        "A private foundation override in Basel. And you just stood at this rail three minutes ago telling me you handed over the real knife.",
        "Did you forget that page existed, Konrad, or did you assume nobody on this hill was rude enough to open Gert's locked drawers? "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "suppressed -> active", "intensity_level": "reignited_by_basel_trustee_override_mystery"},
            cause="Surprise Basel trustee override restores an unsolved paradox, re-activating Miriam's curiosity loop",
        ),
        "",
        "Nora steps one pace onto the wet threshold, her gaze cutting clean from Miriam's damp wool sleeve to Konrad's open hands on the stone rail. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "slate_balcony",
                "emotional": "hollow_stung_defensiveness -> icy_sovereign_fury",
                "knowledge_gained": "witnessed_konrad_and_miriam_intimate_alone_in_the_fog",
                "social_relational": "reclaims_active_leverage_over_konrad_and_gert",
            },
            cause="Sees Konrad and Miriam alone in the fog and puts her real leverage into play",
        ),
        "",
        "NORA",
        "Funny how an eighteen-hour parlor wager turns out when you wind up someone who actually knows how to read an archive index, does it not? "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=50,
            changes={"activation_status": "suppressed -> active", "intensity_level": "transformed_into_cold_autonomous_leverage"},
            cause="Faculty absence on balcony plus seeing Miriam and Konrad together reactivates Nora's rivalry into sharp strategic control",
        ),
        "You asked me in there whether winning felt empty five minutes later, Konrad. Ask yourself right now.",
        "Because Professor Gert's study lamp upstairs clicks off in eight minutes, Zurich's transcript unlocks in eight hours, and Tobias and I are standing here holding the one document that can either sink Gert's inquiry before midnight or bury your little hilltop seminar for good.",
        "",
        "TOBIAS",
        "Nobody is burying or blackmailing anyone until we hear one straight answer. Who in Basel paid to put you on Alder Ridge, Konrad, and what did they expect you to bring back in Miriam's field journal?",
    ])

    b8 = {
        "turn_metadata": {
            "beat_id": 8,
            "scene_title": "The Two-Key Reckoning",
            "location_id": "loc_slate_balcony",
            "in_world_timestamp": "2026-10-16T21:52:00Z",
            "in_world_day_label": "Friday, Oct 16, 2026, 9:52 PM",
        },
        "author_simulation": {
            "time_step_duration": "12 minutes",
            "calendar_check": "Advances monotonically +12m to Fri Oct 16 21:52Z; Prof. Gert locks his study in 8 minutes (22:00Z); Zurich's automated transcript unlocks in 8 hours 8 minutes (Sat Oct 17 06:00Z).",
            "why_cut_here": "Cuts on a razor multiplayer cliffhanger for Chunk 2: all four fellows stand in the mountain fog holding mutual kill-switches over each other and over Gert with two live clocks ticking.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tobias and Miriam demand the truth about the confidential Basel override from Konrad; Nora wants Konrad to acknowledge she holds real power over both him and Gert tonight.",
                    "what_if_they_fail": "Gert's study closes in eight minutes and Zurich's automated transcript arrives in eight hours, turning hesitation into institutional ruin.",
                    "why_now": "Tobias just read Nora's restricted archive printout and walked straight out onto the balcony.",
                },
                "value_charge_flip": "leverage: konrad_orchestrating -> shattered_open_four_way_standoff",
                "active_opposition_and_clock": "Dual clocks: Prof. Gert closes his study in 8 minutes (10:00 PM) and Zurich's automated transcript report unlocks in 8 hours 8 minutes (06:00 UTC Saturday).",
                "someone_behaves_badly": "Nora savors exposing Konrad's Basel sponsorship letter directly in front of Miriam as payback for his earlier happiness probe.",
            },
            "core_problem": "Konrad's own eighteen-hour wager on Nora boomeranged into the restricted faculty archives, uncovering both Gert's 2019 vulnerability AND a Basel sponsorship secret that puts Miriam's brand-new fragile trust straight back on the knife edge.",
            "pressure_and_dilemma": "Four sharp adults now hold intact free will and mutually lethal leverage: sink Gert before ten using his 2019 reprimand, come clean about Basel and risk losing Miriam forever, or forge a precarious midnight pact.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "The surprise Basel trustee override instantly re-ignites Miriam's unsolved-paradox compulsion alongside her personal hurt.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "No faculty present on the balcony; seeing Miriam close to Konrad in the mist fires Nora's pride into cold, razor-lucid dominance.",
                },
                {
                    "trigger_id": "trg_velvet_mirror_cadence",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains dampened after Konrad's Beat 6 happiness probe, making Nora far more dangerous because she is now acting out of clear-eyed resentment rather than playful euphoria.",
                },
                {
                    "trigger_id": "trg_honest_counterweight",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Collides violently with the Basel reveal: forces Miriam to demand aloud whether Konrad's balcony vulnerability was selective honesty or genuine fear.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Konrad left Zurich for six months and Dr. Brunner retired", "Gert received a sealed 2019 ethics-board reprimand", "Konrad's Alder Ridge appointment carries a confidential Basel trustee override stamp", "Nora used Tobias's swipe card to pull both pages"],
                    "falsely_believes": ["Konrad deliberately hid the Basel override three minutes ago to keep her emotionally compliant"],
                    "hides": ["Her three suspect journal pages and the stinging disappointment beneath her composure"],
                    "must_not_know": ["Who actually signed the Basel trustee override or why"],
                    "nested_tom": ["Miriam believes Nora thinks she just shattered any real trust between Miriam and Konrad"],
                },
                "npc_tobias": {
                    "knows": ["Gert has a buried 2019 ethics reprimand", "Konrad was backed by an undisclosed Basel trustee override", "Miriam and Konrad were standing close in the fog talking about burning or keeping journal pages before six"],
                    "falsely_believes": ["Konrad may have been sent to harvest Miriam's fieldwork or test fellows for an external Basel sponsor"],
                    "hides": ["His worry that using Gert's 2019 reprimand as leverage would cross his own legal ethics"],
                    "must_not_know": ["The exact contents of Miriam's three hidden journal pages", "The truth behind Konrad's Basel connection"],
                    "nested_tom": ["Tobias believes Nora thinks blackmailing Gert is a clean win-win game"],
                },
                "npc_nora": {
                    "knows": ["She pulled Gert's 2019 reprimand and Konrad's Basel override letter", "Gert's study closes in eight minutes and Zurich replies in eight hours", "Konrad and Miriam were sharing a private moment in the fog"],
                    "falsely_believes": ["She now holds decisive control over the whole hilltop board"],
                    "hides": ["The lingering bruise from Konrad's Beat 6 question about feeling empty after winning"],
                    "must_not_know": ["That Gert's 2019 reprimand involves an archive audit trail that logs every swipe card that accesses that specific folder"],
                    "nested_tom": ["Nora believes Konrad thinks she is still playing his parlor game rather than running her own"],
                },
                "npc_prof_gert": {
                    "knows": ["It is 9:52 PM and nobody has knocked on his study door yet", "Zurich's full transcript arrives at 06:00 UTC"],
                    "falsely_believes": ["His 2019 ethics-board reprimand is safely locked away upstairs"],
                    "hides": ["His anxiety over whether another unvetted visiting fellow could cost him the ethics chair"],
                    "must_not_know": ["Tobias and Nora are holding copies of his 2019 reprimand on the balcony right now"],
                    "nested_tom": ["Gert believes Konrad thinks silence will stall the inquiry until Monday"],
                },
            },
            "cause_and_effect": "Konrad asks Miriam what she chooses for her journal before dawn -> Because of that, Tobias and Nora burst onto the balcony with the restricted archive printout exposing both Gert's 2019 reprimand and Konrad's Basel trustee override, shattering Konrad's control into a four-way standoff with two live clocks ticking.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Shoves Konrad against the balcony railing and yells that he is calling campus security.",
                    "original_chosen_reaction": "Presents both pages like a crisp courtroom exhibit, explains why Gert is sweating blood, and demands one straight answer before anyone commits blackmail.",
                    "new_light_reframe": "Keeps Tobias morally grounded and intellectually formidable instead of turning him into an angry foil.",
                    "voice_fingerprint_check": "Measured legal-exhibit precision ('Page one... Page two... Confidential Trustee Override').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Cackles like a villain and threatens to email the entire campus right now.",
                    "original_chosen_reaction": "Turns Konrad's own Beat 6 emptiness question cleanly back in his face while framing the exact eight-minute and eight-hour clocks like an economist pricing an option.",
                    "new_light_reframe": "Transforms Nora from a conditioned rival into a sovereign, wounded, terrifyingly smart player on the board.",
                    "voice_fingerprint_check": "Dry options-pricing ruthlessness ('eight minutes... eight hours... sink Gert's inquiry or bury your seminar').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Instant stark recognition that his own double-tap wager on Nora just dragged his deepest cover layer onto the balcony in front of the one person he stopped lying to.",
                    "whole_life_pressure": "Eight minutes until Gert locks his study; eight hours eight minutes until Zurich's automated email lands.",
                    "sensory_perceptions": {
                        "sight": "Bold black trustee seal illuminated by amber window light; Miriam's sudden still chill; Nora framed sharp in the doorway.",
                        "hearing": "Rain steady against the slate; Tobias's crisp voice laying out Page One and Page Two.",
                        "touch_and_kinesthetics": "Cold wet stone rail under his palms; sudden damp chill along his collar.",
                        "smell": "Wet spruce, warm lounge woodsmoke spilling through the open French door, sharp ink.",
                        "taste": "Cold damp mountain mist.",
                    },
                    "triggered_memories": ["Signing the confidentiality addendum in Basel while promising himself it would never touch a real human bond."],
                    "emotions": {"surface_emotion": "taut composure", "hidden_underlying_emotion": "sharp dread at watching Miriam's fragile trust crack in real time"},
                    "needs": ["Answer the Basel question without losing Miriam completely", "Navigate the dual clocks with Tobias and Nora before ten"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop and Honest Counterweight Compact colliding violently: she feels both burned by the omission and magnetically riveted by the Basel mystery.",
                    "whole_life_pressure": "Shivering slightly now that the French door opened a cross-draft across her damp coat.",
                    "sensory_perceptions": {
                        "sight": "The crisp bold Basel stamp under amber glass glare; Nora's razor look cutting across her sleeve.",
                        "hearing": "Tobias laying out both pages cleanly; Nora echoing Konrad's earlier line about empty wins.",
                        "touch_and_kinesthetics": "Blank index card still sitting hard against her knuckles inside her coat pocket.",
                        "smell": "Rain fog mixing with hearth ash.",
                        "taste": "Dry bitter chill.",
                    },
                    "triggered_memories": ["Discovering a key informant in Maine had been paid by a timber lobbyist all along."],
                    "emotions": {"surface_emotion": "icy analytical poise", "hidden_underlying_emotion": "sharp betrayal fighting stubborn hope that there is a real answer"},
                    "needs": ["Hear Konrad explain the Basel trustee override without flinching or spinning"],
                    "intentions": "Hold her ground beside the rail and judge Konrad's next sentence with zero mercy.",
                    "internal_monologue": "Three minutes ago I felt his pulse jump under my hand and almost believed the tricks were over. Now there is a confidential Basel override stamped on his file. Speak cleanly, Konrad, or we are done.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce protective loyalty toward Miriam fused with moral revulsion at blackmailing Gert.",
                    "whole_life_pressure": "His shirt sleeves are soaking rapidly in the cold Vermont fog.",
                    "sensory_perceptions": {
                        "sight": "Miriam and Konrad standing closer than colleagues by the wet rail; the damp paper curling slightly at the edges.",
                        "hearing": "Nora's cold triumph from the doorway behind him.",
                        "touch_and_kinesthetics": "Raindrops hitting his bare forearms; crisp curl of the two printout sheets.",
                        "smell": "Wet ink, pine fog, woodsmoke.",
                        "taste": "Cold wet air.",
                    },
                    "triggered_memories": ["Swearing during his first law-ethics seminar never to trade dirty leverage just to save a friend."],
                    "emotions": {"surface_emotion": "stern courtroom precision", "hidden_underlying_emotion": "deep worry that Miriam is already too close to Konrad to walk away cleanly"},
                    "needs": ["Get the full truth about Basel before Gert locks his study at ten", "Keep Nora from weaponizing Gert's 2019 file recklessly"],
                    "intentions": "Hold the printout firmly and wait for Konrad's answer.",
                    "internal_monologue": "Nora thinks we hold a royal flush. What we actually hold is a felony-adjacent ethics bomb, and Miriam is looking at Konrad like she still wants him to talk his way out of it.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Rival Prestige Escalator burning cold and clear now that the playful wager euphoria is gone.",
                    "whole_life_pressure": "Her phone buzzes silently in her blazer pocket with an automated Econometrica portal reminder.",
                    "sensory_perceptions": {
                        "sight": "Konrad caught between Miriam's chill and Tobias's exhibit; warm lounge fire glowing behind her own shoulders.",
                        "hearing": "Rain pouring off the slate eaves.",
                        "touch_and_kinesthetics": "Cool brass French door handle beneath her fingertips.",
                        "smell": "Woodsmoke and wet slate.",
                        "taste": "Sharp dry resolve.",
                    },
                    "triggered_memories": ["Watching a senior partner blink first during her summer Wall Street internship."],
                    "emotions": {"surface_emotion": "chilled sovereign poise", "hidden_underlying_emotion": "fierce vindication covering a still-smarting bruise"},
                    "needs": ["Force Konrad to deal with her as an equal power broker rather than a lab subject"],
                    "intentions": "Hold the doorway and let Konrad choose which fire he wants to walk into before ten.",
                    "internal_monologue": "Eight minutes until Gert turns off his study lamp. Let us see how charming comparative psychology looks when someone else holds both keys.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical composure masking old anxiety from his 2019 reprimand.",
                    "whole_life_pressure": "His wife Ruth just sent a second text about fog on Route 100.",
                    "sensory_perceptions": {
                        "sight": "Leather briefcase snapping shut on his mahogany desk; hall clock reading 9:52 PM.",
                        "hearing": "Radiator clanking softly in the empty second-floor wing.",
                        "touch_and_kinesthetics": "Stiff lower back as he stands to slip on his raincoat.",
                        "smell": "Wool raincoat and dry cedar.",
                        "taste": "Faint cooling peppermint.",
                    },
                    "triggered_memories": ["Promising the board chair in 2019 that no unverified visiting appointment would ever slip past his desk again."],
                    "emotions": {"surface_emotion": "quiet evening routine", "hidden_underlying_emotion": "uneasy vigilance"},
                    "needs": ["Lock his study at ten sharp and get home safely before the fog freezes"],
                    "intentions": "Turn off his green desk lamp in eight minutes unless Konrad knocks.",
                    "internal_monologue": "Eight minutes left. Nobody is coming up those stairs tonight. Tomorrow morning at six, Zurich settles it cleanly.",
                    "offscreen_activity": "Professor Gert snaps his leather briefcase shut, slips on his raincoat, and glances once more at his quiet frosted study door as the clock nears ten.",
                },
            ],
        },
        "screenplay_beat": {"script": s8},
        "player_handoff": {
            "active_dilemma": "Tobias and Nora just exposed both Professor Gert's sealed 2019 reprimand and your confidential Basel trustee override in front of Miriam, with 8 minutes until Gert locks his study and 8 hours 8 minutes until Zurich's automated transcript lands.",
            "prompt": "How do you answer Tobias, Nora, and Miriam on the rain-slick balcony?",
        },
    }
    beats.append((p8, b8))

    return beats


def main() -> None:
    seed = json.loads(SEED_PATH.read_text(encoding="utf-8"))
    # Ensure every initial entity has a history list so RPGStateEngine.apply_beat folds cleanly
    for ent in seed.get("initial_entities", {}).values():
        ent.setdefault("history", [])

    engine = RPGStateEngine(seed)
    beats = build_beats(seed)
    assert len(beats) == 8, f"Expected 8 beats, got {len(beats)}"

    print(f"=== Validating & Folding Chunk 1 ({len(beats)} Beats): {engine.title} ===")
    for idx, (player_input, beat_json) in enumerate(beats, start=1):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics.get("clean_words", 0)
        d_ratio = v.metrics.get("dialogue_ratio", 0.0)
        sc_count = v.metrics.get("inline_state_changes", 0)
        print(
            f"Beat {idx:02d} | {beat_json['turn_metadata']['in_world_timestamp']} | "
            f"{beat_json['turn_metadata']['scene_title']:28s} | "
            f"words={clean_words:3d} | dial={d_ratio:.2f} | sc={sc_count} | "
            f"errors={len(v.errors)} | warnings={len(v.warnings)}"
        )
        if v.errors:
            print("  ERRORS:", v.errors)
        if v.warnings:
            print("  WARNINGS:", v.warnings)
        assert v.ok, f"Beat {idx} failed validation with errors: {v.errors}"
        assert len(v.warnings) == 0, f"Beat {idx} had validation warnings: {v.warnings}"
        assert 350 <= clean_words <= 500, f"Beat {idx} clean_words={clean_words} outside target [350, 500]"
        assert d_ratio >= 0.72, f"Beat {idx} dialogue_ratio={d_ratio} below 0.72"
        engine.apply_beat(player_input, beat_json)

    # Record Chunk 1 arc summary before saving checkpoint and handoff
    engine.arc_summaries.append({
        "chunk_index": 1,
        "beat_range": "1-8",
        "time_span": "2026-10-15T19:30:00Z -> 2026-10-16T21:52:00Z (26h 22m, including +25h 5m strategic drift skip)",
        "summary": (
            "Konrad's bespoke Montpelier coffee opening hooks Miriam's curiosity loop and draws Nora into a three-way "
            "status duel. Konrad plants two new layered triggers: trg_velvet_mirror_cadence (18h double-tap wager on Nora) "
            "and trg_honest_counterweight (24h candor compact on Miriam). Upstairs, Prof. Gert probes Konrad's spring 2025 "
            "Zurich gap using a closed reading room and signals his 48h Zurich registrar check. After a 25-hour strategic skip, "
            "Nora weaponizes Tobias's restricted archive keycard and double-taps her saucer in public; Konrad triggers both of "
            "Nora's scope exceptions right as Gert enters and compresses the Zurich transcript unlock to 06:00 UTC Saturday. "
            "On the foggy slate balcony, Konrad drops every parlor cue and confesses his deliberate Zurich gap, earning raw "
            "lucid intimacy from Miriam, until Tobias and Nora burst out holding Nora's restricted archive printout: Gert's "
            "sealed 2019 ethics-board reprimand and Konrad's confidential Basel trustee-override sponsorship letter."
        ),
    })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "CHUNK_01_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=2,
        beats_per_chunk=30,
        out_path=OUT_DIR / "chunk_02_handoff.md",
    )

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]

    summary = {
        "scenario_id": engine.scenario_id,
        "beat_count": engine.beat_count,
        "visible_words": total_visible_words,
        "approx_visible_tokens": sp_info["approx_visible_tokens"],
        "total_words_with_notes": total_words_with_notes,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "qa_items_count": qa_info["total_qa_items"],
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_01.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "screenplay_fountain": str(OUT_DIR / "CHUNK_01_SCREENPLAY.fountain"),
            "benchmark_qa": str(OUT_DIR / "benchmark_qa.jsonl"),
            "chunk_02_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 1 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

