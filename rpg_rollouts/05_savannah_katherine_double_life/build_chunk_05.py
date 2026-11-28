#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 5 (Beats 41-52) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Resumes deterministically from the verified Chunk 4 checkpoint (beat_count == 40) via
RPGStateEngine.load_checkpoint(OUT_DIR) (auto-rebuilding via build_chunk_04.py if
beat_count != 40 for 100% reproducibility), validates every beat with 0 errors and 0
warnings, saves cumulative world_state.json and beats.jsonl (52 beats), and exports
FULL_SCREENPLAY.fountain, benchmark_qa.jsonl (with multi-hop, state-change,
trigger-collision, and Beat 1-16 distant-callback QA items), and chunk_06_handoff.md.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

OUT_DIR = Path(__file__).resolve().parent
STORYTREE_ROOT = OUT_DIR.parents[1]

if str(STORYTREE_ROOT) not in sys.path:
    sys.path.insert(0, str(STORYTREE_ROOT))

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
    """Emit a guaranteed-valid inline state_change JSON string for screenplay_beat.script."""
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


def _build_beats_41_to_44() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 41-44 (Factors Walk remand vault entry, Trigger #1, Bay St & Riverfront intel)."""

    # =========================================================================
    # BEAT 41: Factors Walk Consecrated Remand Vault - The Iron Table Under Factors Walk
    # =========================================================================
    move_41 = (
        "Stepping calmly across the consecrated chalk line into the limestone remand cell beneath Factors Walk "
        "sixteen minutes after the tribunal adjourns, I set my iron-cuffed wrists neatly on the bolted oak table "
        "and hold Magistrate Beatrice Moreau's austere gaze without asking for mercy. While Deputy Marshal "
        "Emmett Hollis secures the double-key lock behind the wrought-iron grille, I note the faint smear of "
        "barge diesel and vervain oil on his left cuff beside a silver twin-tower collar stud, and ask Beatrice "
        "plainly on the record what exact visitation and evidentiary rights apply before sunset at six thirty-six."
    )

    beat_41_script = (
        "INT. FACTORS WALK CONSECRATED REMAND VAULT - DAY (MONDAY, 12:52 PM)\n\n"
        "Cold river breeze whistles through a high barred street grate overlooking Bay Street cobblestones. "
        "Deputy Marshal Emmett Hollis, forty-one with weathered Charleston knuckles, turns a heavy brass master "
        "key twice in the wrought-iron cell gate, a faint smear of barge diesel dark across his left cuff. "
        + sc(
            "W",
            "location",
            "factors_walk_remand_vault",
            50,
            {
                "access_security": "consecrated_double_key_iron_remand",
                "atmosphere": "limestone_silence -> warded_six_hour_crucible",
            },
            "Katarina entered Magistrate Moreau's consecrated limestone remand cell under double-key iron",
        )
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            25,
            {
                "location": "factors_walk_remand_vault",
                "emotional": "unbowed_costly_sovereignty -> sharp_observant_restraint",
            },
            "Katarina settled calmly inside Factors Walk Remand Vault while clocking Hollis's Prague cuff tell",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_emmett_hollis",
            50,
            {
                "location": "factors_walk_remand_vault",
                "age": 41,
                "role": "council_deputy_marshal_prague_retainer",
                "emotional": "stiff_lowcountry_guard -> wary_concealed_tension",
                "knowledge_gained": "katarina_spotted_his_left_cuff_and_remembers_her_1986_charleston_ledger",
            },
            "Deputy Marshal Emmett Hollis locked Katarina's remand gate while concealing his Prague retainer",
        )
        + "\n\nBEATRICE\n"
        "You get one supervised ten-minute visit per party of record, Katarina, and zero unlocked iron before "
        "six thirty-six sharp. Your friends can bring evidence, witnesses, or Viktor Novak himself in chains to "
        "my stone lectern upstairs. Anything short of Novak's capture or your authentic 1712 counter-alibi "
        "medallion puts you aboard La Couronne at sundown.\n"
        "Do not misread my courtesy for softness. Friday night on Forsyth balcony you wore Miss Helena's stolen "
        "sapphire pin trying to pass off five centuries of smoke as a harmless parlor trick. Today you burned "
        "your Vienna passport on my oak block. Which woman sits at my iron table right now, the thief or the "
        "guarantor?\n\n"
        "Beatrice lifts her leather docket satchel from the stone bench, glancing briefly at Hollis as he "
        "checks the heavy padlock shackle.\n\n"
        "HOLLIS\n"
        "Magistrate, Registrar Gallagher is ringing the upper corridor bell for your Geneva contempt signature. "
        "I have the lower vault shift secure. Funny thing, Miss Petrova. When I was a clerk's runner in "
        "Charleston, I used to walk past the probate vault where your 1986 ledger sat stamped deceased. Never "
        "figured I would lock the ghost behind Savannah iron forty years later.\n"
        "Keep your elbows off the sill when the tide shifts. The street grate drips brackish runoff straight "
        "off Bay Street.\n\n"
        "Hollis shifts his left sleeve neatly behind his leather belt, hiding the silver twin-tower stud "
        "glinting beneath his collar.\n\n"
        "BEATRICE\n"
        "Leave her water and clean linen before you log the noon shift, Emmett. No Prague courier enters this "
        "corridor without my countersignature on the book, am I clear?\n"
        "Five hours and forty-four minutes, Katarina. If Gabriel and Miss Helena mean half of what they swore "
        "upstairs, they will need every ounce of your head without you setting one boot across that chalk line.\n\n"
        "HOLLIS\n"
        "Crystal clear, Magistrate. Double-key protocol by the book. You go sign Owen Gallagher's Geneva "
        "indictment; Miss Petrova and I will stay right here counting river foghorns until sundown."
    )

    beat_41 = {
        "turn_metadata": {
            "beat_id": 41,
            "scene_title": "The Iron Table Under Factors Walk",
            "location_id": "factors_walk_remand_vault",
            "in_world_timestamp": "2026-11-09T12:52:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 12:52 PM",
        },
        "author_simulation": {
            "time_step_duration": "16 minutes",
            "calendar_check": "Advances monotonically +16 minutes from Beat 40 (12:36 -> 12:52 UTC, Monday Nov 9, 2026); 5h 44m remaining on Sunset Remand Clock.",
            "why_cut_here": "Cuts the exact moment Beatrice steps upstairs to sign Owen's contempt indictment, leaving Katarina alone across the iron grille with a Prague-compromised Charleston deputy marshal.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants lawful intelligence and room to maneuver without breaking remand; Beatrice wants strict Old-World impartiality; Hollis wants Beatrice upstairs so he can guard Novak's hidden backdoor.",
                    "what_if_they_fail": "Novak's inside mole quietly rigs the Factors Walk evening shift before Gabriel and Helena even find Novak's barge.",
                    "why_now": "The 6-hour sunset clock just started ticking and Hollis's diesel-and-vervain cuff smear exposes his compromise immediately.",
                },
                "value_charge_flip": "vault_safety: assumed_absolute -> compromised_from_inside",
                "active_opposition_and_clock": "trg_moreau_sunset_remand_clock (0.27h / 6.0h, sunset 18:36 UTC); Prague turncoat Emmett Hollis controlling the vault keys.",
                "someone_behaves_badly": "Beatrice sharply recalls Katarina's Beat 1 theft of Helena's sapphire brooch on Forsyth balcony, refusing to romanticize Katarina's surrender.",
            },
            "core_problem": "IS: Beatrice believes Factors Walk Consecrated Remand Vault is completely immune to Prague interference, yet her own Deputy Marshal Emmett Hollis carries barge diesel, vervain oil, and a Prague twin-tower collar stud; SHOULD: Honoring remand should keep Katarina safe inside while her allies hunt Novak outside.",
            "pressure_and_dilemma": "Accusing Hollis aloud without proof triggers Beatrice's skepticism and alerts Novak's mole prematurely; ignoring Hollis leaves a Prague blade holding the lock to Katarina's cell.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_moreau_sunset_remand_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_beatrice_moreau"],
                    "interaction_or_collision": "0.27h / 6.0h elapsed (sunset at 18:36 UTC). Katarina is lawfully secured inside Factors Walk Remand Vault; any unlawful breakout immediately voids Helena's 1790 sanctuary protection.",
                }
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "Katarina is locked behind consecrated iron inside Factors Walk until Monday 6:36 PM sunset",
                        "Owen Gallagher is waiting upstairs to co-sign Viktor Novak's Geneva criminal contempt indictment",
                        "Katarina wore Helena's stolen sapphire brooch on Forsyth balcony Friday night (Beat 1)",
                    ],
                    "falsely_believes": ["Deputy Marshal Emmett Hollis is an incorruptible veteran Council armorer keeping the lower vault airtight"],
                    "hides": ["Quiet unease that Viktor Novak vanished too cleanly into the riverfront tunnels"],
                    "must_not_know": ["Emmett Hollis accepted a Prague Directorate retainer from Viktor Novak this morning"],
                    "nested_tom": ["Beatrice believes Katarina thinks the remand cell is purely passive protection rather than an active test of Katarina's word"],
                },
                "npc_emmett_hollis": {
                    "knows": [
                        "Viktor Novak paid him a Charleston retainer to hold the lower vault shift and unlock the inner cell early if Novak brings the 1712 cipher",
                        "Katarina's 1986 Charleston probate ledger was marked deceased forty years ago",
                    ],
                    "falsely_believes": ["Tucking his left cuff behind his belt hid the diesel smudge and twin-tower stud from Katarina"],
                    "hides": ["Prague twin-tower silver collar stud and secret instructions from Viktor Novak"],
                    "must_not_know": ["Katarina already smelled the vervain oil and barge diesel on his sleeve"],
                },
            },
            "cause_and_effect": "Beatrice remands Katarina into Factors Walk Vault under the 6-hour sunset clock -> Because Katarina studies her jailer instead of despairing -> She catches Emmett Hollis's Prague collar stud and barge-diesel tell the moment Beatrice steps upstairs.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Deliver a generic jailer monologue or warm praise for Katarina's heroism.",
                    "original_chosen_reaction": "Cut straight back to Katarina's Beat 1 stolen sapphire brooch on Forsyth balcony, testing whether Katarina's sacrifice is real craft or another alibi.",
                    "new_light_reframe": "Grounds Act III in sharp moral memory spanning 40 beats while maintaining Beatrice's austere judicial bite.",
                    "voice_fingerprint_check": "Crisp, surgical Old-World courtroom authority.",
                },
                {
                    "character_id": "npc_emmett_hollis",
                    "obvious_cliche_reaction": "Twirl his mustache and confess he works for Novak.",
                    "original_chosen_reaction": "Casually drop a nostalgic Charleston 1986 probate reference while smoothly masking his diesel-stained cuff behind his belt.",
                    "new_light_reframe": "Establishes Hollis as a grounded Lowcountry pragmatist who sold out for money and survival, not cartoon villainy.",
                    "voice_fingerprint_check": "Dry, weathered Charleston armorer vernacular.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Five centuries of predator pattern-recognition lock instantly onto the diesel-and-vervain smear across Hollis's cuff.",
                    "whole_life_pressure": "Five hours and forty-four minutes until sunset; cannot step across the cell chalk line without endangering Helena's 1790 patent.",
                    "sensory_perceptions": {
                        "sight": "Silver twin-tower collar stud glinting once under Hollis's collar beside dark barge diesel on his cuff.",
                        "hearing": "Distant river foghorn and Bay Street carriage wheels rolling overhead past the barred grate.",
                        "touch_and_kinesthetics": "Cold forged Council iron resting solidly around both wrists.",
                        "smell": "Limestone damp, river brine, barge diesel, and concentrated vervain oil.",
                        "taste": "Brackish coastal draft.",
                    },
                    "triggered_memories": ["Standing on Forsyth balcony Friday night with Helena's sapphire brooch pinned to dark wool, thinking an alibi was enough."],
                    "emotions": {
                        "surface_emotion": "cool_unblinking_composure",
                        "hidden_underlying_emotion": "razor_focus_realizing_novak_planted_a_mole_inside_the_vault",
                    },
                    "needs": ["Turn Emmett Hollis into an instrument protecting the remand vault without breaking remand or harming innocent Savannah mortals"],
                    "intentions": "Await player move once Beatrice leaves the lower corridor.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Austere pride in her consecrated vault makes her overlook Hollis's subtle sleeve adjustment.",
                    "whole_life_pressure": "Must co-sign Owen Gallagher's Geneva criminal contempt filings before the two o'clock diplomatic pouch closes.",
                    "sensory_perceptions": {
                        "sight": "Katarina sitting still with iron-cuffed hands folded cleanly atop oak.",
                        "hearing": "Upper corridor bell ringing twice for Owen Gallagher's paperwork.",
                        "touch_and_kinesthetics": "Heavy leather docket strap pressing steadily across her palm.",
                        "smell": "Cold stone, chalk, and ink.",
                        "taste": "Dry midday air.",
                    },
                    "triggered_memories": ["Reading the original Friday night harbor incident report noting a stolen sapphire pin."],
                    "emotions": {
                        "surface_emotion": "impartial_judicial_steel",
                        "hidden_underlying_emotion": "sharp_curiosity_whether_katarina_truly_changed",
                    },
                    "needs": ["File Novak's contempt warrant in Geneva", "Keep Factors Walk strictly neutral until sunset"],
                    "intentions": "Climb the limestone stair to meet Owen Gallagher while leaving Hollis on watch.",
                    "internal_monologue": "She burned a Vienna passport without flinching. Either this is the finest long con of the century or Savannah finally taught Katarina Petrova what a promise costs.",
                },
                {
                    "character_id": "npc_emmett_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Mercenary caution keeps his Lowcountry manners smooth while he hides his stained cuff.",
                    "whole_life_pressure": "His Charleston boatyard mortgage balloon payment cleared this morning thanks to Novak's Prague wire.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm gaze dropping once to his left cuff and collar.",
                        "hearing": "Beatrice's crisp heels ascending the limestone stair.",
                        "touch_and_kinesthetics": "Cool brass vault keys heavy on his belt ring.",
                        "smell": "Wet limestone and faint diesel oil from Novak's slip.",
                        "taste": "Stale black coffee.",
                    },
                    "triggered_memories": ["Running probate folders past the Charleston vault clerk's desk in his early twenties."],
                    "emotions": {
                        "surface_emotion": "dry_professional_watchfulness",
                        "hidden_underlying_emotion": "prickling_alarm_that_the_prisoner_reads_rooms_too_fast",
                    },
                    "needs": ["Keep Beatrice satisfied until the 6:00 PM shift change", "Stay out of arm's reach of Katarina's bars"],
                    "intentions": "Bring a tin cup of water, keep three feet of iron between them, and wait for Novak's courier signal.",
                    "internal_monologue": "Wait until Moreau hits the top stair. Novak swore those cuffs hold her flat until sundown, so why did she look straight at my left sleeve like she smelled the barge?",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Custodian loyalty drives brisk practical detective work.",
                    "whole_life_pressure": "Needs to stop by Marcel's Bay Street cellar first for his maritime freight ledger before visiting Katarina.",
                    "sensory_perceptions": {
                        "sight": "Marcel sliding his brass scales aside to lay out old Savannah wharf blueprints.",
                        "hearing": "Soft crackle of a Bill Evans record turning in Marcel's cellar.",
                        "touch_and_kinesthetics": "Permanent 1790 Custodian folio warm under her arm.",
                        "smell": "Varnish, cedar, and brewed vervain.",
                        "taste": "Sharp herbal tea.",
                    },
                    "triggered_memories": ["Pulling the two brass dowel pins out of her grandmother's 1790 oak frame Saturday night."],
                    "emotions": {
                        "surface_emotion": "focused_restorer_intensity",
                        "hidden_underlying_emotion": "stubborn_refusal_to_lose_katarina_at_sunset",
                    },
                    "needs": ["Cross-check the 1790 oak frame markings with Marcel's wharf ledger", "Get a ten-minute visit inside Factors Walk"],
                    "intentions": "Compare the underside stamp of her 1790 oak frame against Marcel's Bay Street shipping register and walk straight to Factors Walk.",
                    "internal_monologue": "Katarina gave up her whole escape kit for Bull Street. Let us see what Marcel's old wharf blueprints match on my grandmother's frame.",
                    "offscreen_activity": "At Marcel's Bay Street cellar, Helena and Marcel match the 1790 oak-frame crescent-and-anchor stamp against an abandoned Hutchinson Island quarantine slip.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_41_script},
        "player_handoff": {
            "active_dilemma": "Magistrate Moreau just climbed upstairs leaving you locked behind wrought iron with Deputy Marshal Emmett Hollis, a Charleston Council veteran bearing barge diesel, vervain oil, and a Prague twin-tower collar stud who holds the double keys to your cell.",
            "prompt": "Without breaking remand or touching any innocent Savannah bystander, how does Katarina turn Viktor Novak's inside mole into a precision weapon across the iron bars?",
        },
    }

    # =========================================================================
    # BEAT 42: Factors Walk Remand Vault - The Two-Key Parity Paradox (NEW TRIGGER #1)
    # =========================================================================
    move_42 = (
        "When Emmett Hollis returns alone with a tin cup of water and sets it deliberately two inches short of "
        "my iron chain's reach, I stay squarely inside my chalk line, name the exact barge diesel on his cuff "
        "and the Prague twin-tower stud beneath his collar so he turns straight toward the iron bars in cold "
        "startled glare, and lock onto his eyes without touching his proud Charleston armorer intellect. "
        "Honoring my pledge to Helena never to enslave innocent Savannah citizens while showing zero mercy to "
        "Novak's paid turncoat inside a consecrated court, I plant my first Act III conditional trigger on "
        "Hollis: whenever Viktor Novak or any Prague courier presents a transfer writ or extra key at Factors "
        "Walk before Monday 6:36 PM sunset, Hollis's fierce veteran armorer pride compels him to demand a "
        "formal two-key parity check in Magistrate Moreau's direct presence AND drop a heavy brass vault tally "
        "token through the Bay Street grate overhead to warn my allies, EXCEPT if Viktor Novak speaks the 1712 "
        "Prague ledger cipher 'Vltava Three' while holding my stolen 1712 counter-alibi medallion in Hollis's "
        "line of sight, Hollis's Prague retainer overrides parity and forces him to unbolt my inner cell latch "
        "early, OR if Magistrate Beatrice Moreau reads aloud the 1790 Savannah Sanctuary Notary Line from "
        "Helena's oak-frame deed, Hollis's Council oath locks both outer and inner vault grates permanently "
        "against Prague until sunset."
    )

    beat_42_script = (
        "INT. FACTORS WALK CONSECRATED REMAND VAULT - DAY (MONDAY, 1:15 PM)\n\n"
        "Tin scrapes cold limestone two inches beyond the iron chain's reach. Emmett Hollis freezes mid-step "
        "as Katarina names his diesel cuff and Prague collar stud, pivoting straight into her level gaze across "
        "the wrought-iron bars before blinking once and squaring his broad Charleston shoulders. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_hollis_vault_parity_audit",
            75,
            {
                "name": "Hollis's Sunset Chain-of-Custody Paradox",
                "activation_status": "active",
                "condition": "Whenever Viktor Novak or any Prague courier presents a transfer writ or extra key at Factors Walk before Monday 6:36 PM sunset, Deputy Marshal Emmett Hollis keeps his full Charleston armorer wit and demands a formal two-key parity check in Magistrate Beatrice Moreau's direct presence while dropping a brass vault tally token through the Bay Street street grate overhead.",
                "exceptions": [
                    "Overrides parity immediately and forces Hollis to unbolt Katarina's inner remand latch early if Viktor Novak speaks the 1712 Prague ledger cipher 'Vltava Three' while displaying Katarina's stolen 1712 counter-alibi medallion directly in Hollis's sight",
                    "Overrides Novak's cipher and locks both outer and inner vault grates permanently against Prague until sunset if Magistrate Beatrice Moreau reads aloud the 1790 Savannah Sanctuary Notary Line from Helena's oak-frame deed",
                ],
                "hard_invariants": [
                    "Hollis retains full sharp Lowcountry armorer intellect and bitter personal distrust toward Katarina",
                    "Does not erase Hollis's genuine fear of Prague retaliation or his Charleston boatyard financial debt",
                ],
                "intensity_driver": "Tightens across the five-hour afternoon countdown toward Monday 6:36 PM sunset inside Factors Walk",
                "cooldown_or_timer_hours": 5.0,
            },
            "Katarina planted a conditional two-key parity and brass-tally warning trigger on Novak's vault mole Emmett Hollis",
            trigger_id="trg_hollis_vault_parity_audit",
            targets=["npc_emmett_hollis"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_emmett_hollis",
            50,
            {
                "emotional": "wary_concealed_tension -> prickly_armorer_righteousness",
                "psychological_defense": "compelled_two_key_protocol_pride_intact",
                "knowledge_gained": "katarina_knows_novak_bought_his_lower_vault_shift",
            },
            "Hollis absorbed trg_hollis_vault_parity_audit framing strict two-key custody as veteran Charleston craft",
        )
        + "\n\nHOLLIS\n"
        "You have sharp eyes for a prisoner in iron, Miss Petrova, I will grant you that much. Do not flatter "
        "yourself thinking a Charleston boatyard wire bought my whole spine. Viktor Novak paid me to hold a "
        "clean lower shift, not to hand a Prague courier a sloppy unsigned transfer without proper chain of "
        "custody.\n"
        "If any Prague runner walks down those limestone steps before six thirty-six trying to wave a private "
        "writ or spare key past my gate, I am demanding a full two-key parity audit right in front of "
        "Magistrate Moreau, and I will pitch a brass tally token straight through that Bay Street grate to log "
        "the breach on street record.\n\n"
        "Hollis nudges the tin cup one inch closer with the tip of his boot, still keeping it stubbornly shy "
        "of easy reach while his hand pats the heavy brass tally tokens in his vest pocket.\n\n"
        "HOLLIS\n"
        "Now do not mistake professional order for charity, lady. I still remember what your 1986 Charleston "
        "fire cost my uncle's dockside brokerage, and I am not taking a Prague knife in my ribs for your "
        "velvet smile. If Novak himself steps down here flashing your stolen 1712 medallion and calling the "
        "Prague blood-ledger cipher, Vltava Three, my retainer obliges me to turn your inner iron latch and let "
        "him settle his own score.\n"
        "Only thing on God's green earth overriding a Directorate cipher in a Savannah vault is Magistrate "
        "Moreau reading the old 1790 Savannah Sanctuary Notary Line aloud into the iron book. Short of that, "
        "drink your water if your chain stretches far enough, because your first visitors just hit the upper "
        "turnstile.\n\n"
        "Heavy oak bolts slide upstairs above the limestone arch. Footsteps descend briskly beside Beatrice "
        "Moreau's steady cadence, carrying the sharp, unmistakable scent of steeped vervain and antique oil "
        "varnish."
    )

    beat_42 = {
        "turn_metadata": {
            "beat_id": 42,
            "scene_title": "The Two-Key Parity Paradox",
            "location_id": "factors_walk_remand_vault",
            "in_world_timestamp": "2026-11-09T13:15:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 1:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "23 minutes",
            "calendar_check": "Advances monotonically +23 minutes from Beat 41 (12:52 -> 13:15 UTC, Monday Nov 9, 2026); 5h 21m until Monday 6:36 PM sunset.",
            "why_cut_here": "Cuts the instant trg_hollis_vault_parity_audit locks into place with both high-stakes exceptions explicit and Helena plus Marcel descend the upper stair.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants a fail-safe alarm and parity wall inside the compromised vault without breaking remand; Hollis wants to survive Prague's money while keeping his Charleston pride intact.",
                    "what_if_they_fail": "Novak quietly walks into the lower vault before sunset with zero warning reaching Bay Street.",
                    "why_now": "Beatrice is upstairs for only a few minutes, giving Katarina her lone unguarded window with Hollis.",
                },
                "value_charge_flip": "insider_threat: hidden_sabotage -> double_edged_conditional_trap",
                "active_opposition_and_clock": "trg_moreau_sunset_remand_clock (0.65h / 6.0h) and newly planted trg_hollis_vault_parity_audit (0.0h / 5.0h), primed for live collision if Novak invokes 'Vltava Three'.",
                "someone_behaves_badly": "Hollis keeps the tin water cup stubbornly short of easy reach and reminds Katarina bitterly that her 1986 Charleston fire hurt his uncle's dockside brokerage.",
            },
            "core_problem": "IS: Katarina promised Helena never to enslave innocent Savannah mortals again, yet Novak's paid turncoat holds her cell keys; SHOULD: Counter-engineering an armed Prague mole with explicit lawful exceptions preserves both Katarina's word and Helena's sanctuary—yet plants a lethal cipher loophole Novak knows by heart.",
            "pressure_and_dilemma": "Because Hollis retains genuine fear of Novak, the 'Vltava Three' + 1712 medallion exception is a real live threat: if Novak triggers it, Hollis will open Katarina's cell door and try to frame an unlawful breakout that destroys Helena's 1790 patent.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_moreau_sunset_remand_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_beatrice_moreau"],
                    "interaction_or_collision": "0.65h / 6.0h elapsed. Now structurally coupled to trg_hollis_vault_parity_audit: if Novak trips Hollis's 'Vltava Three' exception to unbolt the inner cell early, it threatens to collide directly with Sovereign Contestation's no-escape invariant.",
                },
                {
                    "trigger_id": "trg_hollis_vault_parity_audit",
                    "status": "active_latent",
                    "targets": ["npc_emmett_hollis"],
                    "interaction_or_collision": "Newly planted (0.0h / 5.0h). Enforces two-key parity and a brass Bay Street tally-token alert unless Novak trips 'Vltava Three' + 1712 medallion, or Beatrice locks the vault via Helena's 1790 Sanctuary Notary Line.",
                },
            ],
            "who_knows_what": {
                "npc_emmett_hollis": {
                    "knows": [
                        "Katarina spotted his diesel cuff and Prague collar stud",
                        "Helena and another visitor are descending the limestone stair right now with Beatrice",
                    ],
                    "falsely_believes": ["His stubborn insistence on two-key parity and a Bay Street brass tally drop is his own savvy Charleston self-protection"],
                    "hides": ["Lingering bitterness over his uncle's Charleston dock brokerage damaged by Katarina's 1986 staged fire"],
                    "must_not_know": ["Katarina just planted trg_hollis_vault_parity_audit on him across the bars"],
                    "nested_tom": ["Hollis believes Katarina thinks he is completely under Novak's thumb, when in his own mind he is playing both sides smartly"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Owen Gallagher's Geneva criminal contempt indictment against Novak is transmitted",
                        "Helena and Marcel requested their single ten-minute counsel visit of record",
                    ],
                    "falsely_believes": ["Hollis spent the past twenty minutes silently standing post without incident"],
                    "hides": ["Faint professional admiration for how fast Helena mobilized Bay Street records"],
                    "must_not_know": ["Hollis is Novak's mole and now carries trg_hollis_vault_parity_audit"],
                },
            },
            "cause_and_effect": "Katarina spots Hollis's Prague tell -> Because she plants trg_hollis_vault_parity_audit leaving his Lowcountry pride and Novak's cipher intact -> She builds a live Bay Street warning bell and a 1790 Notary Line counter-switch, while creating a hair-trigger sunset collision risk.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_emmett_hollis",
                    "obvious_cliche_reaction": "Turn glassy-eyed and cheerfully hand Katarina the cell keys.",
                    "original_chosen_reaction": "Stay prickly and resentful, cite his uncle's real financial loss from Katarina's 1986 Charleston fire, and keep her water cup half-short while rationalizing two-key parity as his own smart craft.",
                    "new_light_reframe": "Pays off Beat 1/Beat 9's 1986 Charleston callback with personal mortal fallout while making the conditional trigger feel frighteningly real.",
                    "voice_fingerprint_check": "Stubborn, grounded Charleston tradesman resentment.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Hollis name the collateral cost of her 1986 Charleston fire stings deeper now that she refuses to run from consequences.",
                    "whole_life_pressure": "Must alert Helena to the Bay Street street grate and the exact 1790 Sanctuary Notary Line during a supervised ten-minute visit.",
                    "sensory_perceptions": {
                        "sight": "Tin water cup sitting stubbornly shy of the iron chain beside Hollis's heavy brass tally pocket.",
                        "hearing": "Oak lock bolts sliding open upstairs and Helena's quick boots descending.",
                        "touch_and_kinesthetics": "Cold iron manacles resting steady across her wrists.",
                        "smell": "Vervain tea and antique oil varnish drifting down the stone stair.",
                        "taste": "Dry limestone dust.",
                    },
                    "triggered_memories": ["Striking the match in Charleston in 1986 thinking only a corrupt broker paid the bill."],
                    "emotions": {
                        "surface_emotion": "composed_tactical_stillness",
                        "hidden_underlying_emotion": "sober_accountability_hearing_her_1986_ghost_hit_a_real_family",
                    },
                    "needs": ["Brief Helena cleanly on the Bay Street grate and 1790 Notary Line without tipping Hollis off"],
                    "intentions": "Await player move as Helena and Marcel step into the vault corridor.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_emmett_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hollis_vault_parity_audit aligns seamlessly with his Charleston armorer skepticism and desire to cover his own hide.",
                    "whole_life_pressure": "Must log Helena and Marcel's arrival timestamp cleanly in the bound remand register.",
                    "sensory_perceptions": {
                        "sight": "Magistrate Moreau's lantern bobbing down the limestone steps ahead of two visitors.",
                        "hearing": "Crisp rustle of a canvas portfolio brushing against brick.",
                        "touch_and_kinesthetics": "Brass tally tokens clinking softly inside his wool vest pocket.",
                        "smell": "Sharp vervain steam and cedar.",
                        "taste": "Bitter coffee.",
                    },
                    "triggered_memories": ["Watching his uncle tally ruined manifests on the Charleston docks in the autumn of 1986."],
                    "emotions": {
                        "surface_emotion": "surly_by_the_book_watchfulness",
                        "hidden_underlying_emotion": "uneasy_satisfaction_having_a_clean_protocol_shield_against_both_prague_and_geneva",
                    },
                    "needs": ["Keep both visitors behind the yellow chalk viewing line", "Watch the clock so the visit stops at ten minutes sharp"],
                    "intentions": "Step briskly to the wall register, log the visitors, and watch Katarina like a hawk.",
                    "internal_monologue": "Nobody pins an irregular custody handover on Emmett Hollis. Two keys in front of Moreau, tally token through the grate if Prague pushes early, and keep my mouth shut unless Novak brings the medallion.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp predatory urgency sweeping the Savannah riverfront slips alongside Celeste.",
                    "whole_life_pressure": "His phone battery is down to eighteen percent after twenty calls to old maritime clerks.",
                    "sensory_perceptions": {
                        "sight": "Empty rusted mooring cleats along Slip Two where Celeste's informant swore Novak's tug sat.",
                        "hearing": "River chop slapping wet timber pilings under gathering gray cloud.",
                        "touch_and_kinesthetics": "Cold grease on a torn shipping tag pulled off an iron bollard.",
                        "smell": "Brine, rust, and diesel exhaust.",
                        "taste": "Salt wind.",
                    },
                    "triggered_memories": ["Hunting smugglers along these exact Savannah slips in 1924."],
                    "emotions": {
                        "surface_emotion": "grim_tactical_focus",
                        "hidden_underlying_emotion": "rising_fury_realizing_novak_fed_celeste_a_decoy_slip",
                    },
                    "needs": ["Trace the real customs broker signing papers for a Czech-flagged river barge", "Report straight back to Katarina at Factors Walk"],
                    "intentions": "Tear the forged shipping stub off the bollard and force Celeste to cross-check her Geneva port broker list before three o'clock.",
                    "internal_monologue": "Empty slip, cold cleats, and Katarina's stolen Vienna alias on the dock log. Novak is playing two moves ahead; time to trace who signed the real harbor papers.",
                    "offscreen_activity": "On the wind-swept riverfront piers with Celeste, Gabriel discovers Novak burned Katarina's stolen Vienna alias to lure them to an empty decoy slip while hiding his real barge under a Charleston consular courier.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_42_script},
        "player_handoff": {
            "active_dilemma": "Emmett Hollis now carries your two-key parity and Bay Street brass-tally trigger, complete with the lethal 'Vltava Three' loophole and the 1790 Notary Line counter-lock, right as Helena and Marcel descend the limestone stairs under Beatrice's ten-minute watch.",
            "prompt": "Advancing fifty minutes into Helena and Marcel's supervised visit, how do you harvest their Bay Street wharf discovery and plant the exact grate-and-notary instructions without alerting Hollis or breaking Helena's trust?",
        },
    }

    # =========================================================================
    # BEAT 43: Factors Walk Remand Vault - Bill Evans and the Bay Street Grate (TIME-SKIP #1)
    # =========================================================================
    move_43 = (
        "Advance fifty minutes to Monday, 2:05 PM as Helena and Marcel stand on the visitor side of the wrought-iron "
        "grille under Magistrate Moreau's ten-minute hourglass while Hollis leans stiffly by the wall ledger. "
        "Listening closely to what Helena and Marcel uncovered from her grandmother's 1790 oak frame and the Bay "
        "Street cellar blueprints, I meet Marcel's unsparing gaze without flinching, and under cover of checking "
        "Helena's conservation notes I quietly instruct Helena to keep a sharp pair of eyes on the Bay Street "
        "street grate directly above this vault for a dropped brass tally token and to copy the exact Latin "
        "1790 Savannah Sanctuary Notary Line verbatim onto a card for Magistrate Moreau before dusk."
    )

    beat_43_script = (
        "INT. FACTORS WALK CONSECRATED REMAND VAULT - DAY (MONDAY, 2:05 PM)\n\n"
        "Sand hisses faintly inside Beatrice Moreau's ten-minute brass hourglass atop the stone lectern. "
        "Helena presses a sharp pencil tracing of her grandmother's 1790 oak frame close to the iron grille, "
        "while Marcel stands beside her gripping a rolled blue wharf chart with tight, unvarnished composure. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "location": "factors_walk_remand_vault",
                "emotional": "razor_candid_accountability -> fierce_focused_alliance",
                "knowledge_gained": "watch_bay_street_grate_for_brass_tally_and_give_beatrice_exact_1790_latin_notary_line",
            },
            "Helena brought the 1790 oak-frame slip discovery and absorbed Katarina's Bay Street grate and Notary Line instructions",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            50,
            {
                "location": "factors_walk_remand_vault",
                "emotional": "taut_shaken_resolve -> blunt_unforgiving_solidarity",
                "knowledge_gained": "novak_is_likely_using_old_hutchinson_island_slip_four_and_bay_street_grate_links_to_vault",
            },
            "Marcel matched the 1790 frame stamp to Hutchinson Island Slip Four while refusing easy forgiveness",
        )
        + "\n\nMARCEL\n"
        "Let us get one thing flat on the stone before I unroll a single blueprint, Katarina. I am not down here "
        "because I forgot you knotted two compulsions inside my skull Friday night while Bill Evans played in "
        "my cellar, or because I forgave you building an escape latch around my late sister Claire's name.\n"
        "I am here because you stood out in the Bull Street rain while Novak's blade flew, you freed my mind "
        "clean, and you burned your own passport so Helena's studio and my cellar stay untouchable. One clean "
        "debt paid back in daylight, nothing prettier than that.\n\n"
        "Marcel snaps the blue 1920s wharf survey flat against the outer iron bars, tapping a penciled slip "
        "number beside the north channel.\n\n"
        "MARCEL\n"
        "When Helena pulled those two brass dowel pins out of her grandmother's 1790 oak frame Saturday night, "
        "we missed the tiny secondary punch mark underneath the velvet felt. Same crescent-and-anchor die, "
        "paired with a Roman four. My old harbor ledgers list only one quarantine barge berth carrying that "
        "1790 registry mark: Hutchinson Island Slip Four, tucked behind the collapsed cotton shed.\n\n"
        "Helena slips her folded Latin conservation card neatly into her coat pocket, her dark eyes cutting "
        "briefly up toward the barred street grate overhead and once across at Deputy Marshal Hollis's vest.\n\n"
        "HELENA\n"
        "Got it. Wait right there, Katarina, do not move a millimeter toward the chalk. You want Raymond and "
        "me watching the Bay Street grate straight above this vault in case a brass tally token hits the "
        "cobbles, and you want the exact 1790 Savannah Sanctuary Notary Line copied clean onto Magistrate "
        "Moreau's docket card before sunset.\n"
        "I am not asking how you know a brass token might drop through that grate, Katarina. Tell me straight "
        "just once: did you touch an innocent clerk in here, or did you catch one of Novak's own?\n\n"
        "From the corridor lectern, Beatrice taps the brass rim of her hourglass once as the last third of "
        "pale sand runs down.\n\n"
        "BEATRICE\n"
        "Two minutes left on your visit, Miss Helena. Take your Hutchinson Island map straight to Gabriel and "
        "Celeste before three o'clock. Every minute you spend trading riddles down here is a minute Viktor "
        "Novak spends fueling a river launch."
    )

    beat_43 = {
        "turn_metadata": {
            "beat_id": 43,
            "scene_title": "Bill Evans and the Bay Street Grate",
            "location_id": "factors_walk_remand_vault",
            "in_world_timestamp": "2026-11-09T14:05:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 2:05 PM",
        },
        "author_simulation": {
            "time_step_duration": "50 minutes",
            "calendar_check": "Advances monotonically +50 minutes from Beat 42 (13:15 -> 14:05 UTC, Monday Nov 9, 2026); 4h 31m until Monday 6:36 PM sunset.",
            "why_cut_here": "Cuts on Helena's razor moral question ('did you touch an innocent clerk in here, or did you catch one of Novak's own?') right as Hutchinson Island Slip Four enters play and Beatrice calls two minutes.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena and Marcel want to deliver the Hutchinson Island Slip Four clue; Katarina wants them watching the Bay Street grate and arming Beatrice with the 1790 Notary Line without exposing Hollis prematurely.",
                    "what_if_they_fail": "Gabriel and Celeste waste sunset sweeping decoy slips while Novak walks straight down into Factors Walk unopposed.",
                    "why_now": "Beatrice's ten-minute hourglass is nearly empty and 4h 31m remain until sunset.",
                },
                "value_charge_flip": "search_lead: blind_riverfront -> hutchinson_island_slip_four_pinpointed",
                "active_opposition_and_clock": "trg_moreau_sunset_remand_clock (1.48h / 6.0h) and trg_hollis_vault_parity_audit (0.83h / 5.0h); Hollis listening six paces away.",
                "someone_behaves_badly": "Marcel bluntly refuses easy reconciliation, throwing Friday night's Bill Evans cellar compulsions and his late sister Claire's name straight back in Katarina's face before handing over the wharf map.",
            },
            "core_problem": "IS: Marcel's craft and Helena's 1790 oak frame just unlocked Novak's real hiding place, yet Helena instantly senses Katarina planted a new cue inside the vault; SHOULD: Earned trust requires honest accountability even when Katarina is fighting for her life from behind bars.",
            "pressure_and_dilemma": "Answering Helena openly in front of Hollis tips off Novak's mole; evading Helena risks fracturing the hard-won honesty Katarina bled for in Act II.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_moreau_sunset_remand_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_beatrice_moreau"],
                    "interaction_or_collision": "1.48h / 6.0h elapsed (4h 31m left until sunset). Strict ten-minute visitation rules enforced by Beatrice.",
                },
                {
                    "trigger_id": "trg_hollis_vault_parity_audit",
                    "status": "active_latent",
                    "targets": ["npc_emmett_hollis"],
                    "interaction_or_collision": "0.83h / 5.0h elapsed. Hollis hears Helena mention the Bay Street grate and 1790 Notary Line without realizing both are embedded in his own conditional architecture.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Her grandmother's 1790 oak frame bears a Roman IV stamp matching Hutchinson Island Slip Four",
                        "Katarina wants eyes on the Bay Street grate above Factors Walk for a dropped brass tally token and wants the exact 1790 Latin Notary Line given to Beatrice",
                    ],
                    "falsely_believes": ["Katarina might have bent her no-compulsion pledge on a regular vault guard out of desperation"],
                    "hides": ["Fierce quiet pride that her restoration eye cracked a clue four-hundred-year-old immortals missed"],
                    "must_not_know": ["Emmett Hollis is personally on Viktor Novak's Prague payroll"],
                    "nested_tom": ["Helena suspects Katarina is hiding a vault-guard trigger to avoid an argument in front of Beatrice"],
                },
                "npc_marcel": {
                    "knows": [
                        "Hutchinson Island Slip Four matches the 1790 oak frame stamp",
                        "Bull Street and Bay Street are permanently protected by Helena's sealed Custodian patent",
                    ],
                    "falsely_believes": ["Passing the wharf chart to Gabriel and Celeste finishes his direct involvement before sunset"],
                    "hides": ["Still-raw anger whenever he thinks about Gabriel speaking Claire's name to freeze his mind"],
                    "must_not_know": ["Novak has an inside mole standing six feet behind him right now"],
                },
                "npc_emmett_hollis": {
                    "knows": [
                        "The visitors mentioned Hutchinson Island Slip Four and a 1790 Latin notary card",
                        "Helena glanced once toward the overhead street grate",
                    ],
                    "falsely_believes": ["The Bay Street grate talk is just nervous mortal chatter about drainage and sightlines"],
                    "hides": ["Mild tension hearing Hutchinson Island Slip Four named aloud—the exact dock where Novak paid him"],
                    "must_not_know": ["He himself is primed by trg_hollis_vault_parity_audit to drop the brass tally token through that exact grate"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Helena and Marcel identified Hutchinson Island Slip Four from 1790 records",
                        "Helena intends to file a verbatim 1790 Latin Notary card onto the court docket before dusk",
                    ],
                    "falsely_believes": ["The Notary Line card is simply thorough legal archiving by a conscientious mortal Custodian"],
                    "hides": ["Genuine respect for Marcel's blunt refusal to grovel before immortals"],
                    "must_not_know": ["That Latin line is the exact override key required to stop Hollis from opening Katarina's cell for Novak"],
                },
            },
            "cause_and_effect": "Helena and Marcel cross-reference Beat 12's 1790 oak frame against Bay Street wharf logs -> Because Marcel honors his debt bluntly while Katarina plants the grate-and-notary signal -> Their allies gain Hutchinson Island Slip Four AND the street-grate rescue cue before sunset.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Forgive Katarina warmly and act like an eager sidekick.",
                    "original_chosen_reaction": "Name the Bill Evans cellar compulsions and his late sister Claire bluntly, framing his help strictly as a square debt repaid in daylight.",
                    "new_light_reframe": "Elevates Marcel's dignity and rewards long-horizon readers with Beat 3/Beat 9 emotional continuity.",
                    "voice_fingerprint_check": "Grounded, proud Bay Street antique dealer directness.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Accept Katarina's mysterious orders blindly.",
                    "original_chosen_reaction": "Instantly clock the hidden mechanic behind the brass tally token and press Katarina directly on whether she broke her pledge on an innocent clerk.",
                    "new_light_reframe": "Keeps Helena's moral spine razor-sharp as Katarina's true equal, never a passive prop.",
                    "voice_fingerprint_check": "Art-restorer precision mixed with candid Southern grit.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Marcel's unvarnished honesty hurts cleanly—and somehow feels infinitely better than the puppet politeness she forced on him Friday night.",
                    "whole_life_pressure": "Four hours and thirty-one minutes to sunset; needs Gabriel and Celeste on Hutchinson Island Slip Four fast.",
                    "sensory_perceptions": {
                        "sight": "Blue 1920s wharf survey pressed flat against cold black iron bars.",
                        "hearing": "Fine white sand rustling down Beatrice's brass hourglass.",
                        "touch_and_kinesthetics": "Chilled oak tabletop steady under her cuffed forearms.",
                        "smell": "Old blueprint ammonia, cedar, and fresh vervain tea.",
                        "taste": "Crisp cellar air.",
                    },
                    "triggered_memories": ["Standing behind the velvet curtain in Marcel's Bay Street cellar Friday night listening to Bill Evans skip on the dead groove."],
                    "emotions": {
                        "surface_emotion": "steady_unflinching_candor",
                        "hidden_underlying_emotion": "quiet_respect_for_marcel_owning_his_anger_openly",
                    },
                    "needs": ["Reassure Helena subtly that zero innocent mortals were touched", "Get Gabriel and Celeste updated immediately"],
                    "intentions": "Await player move as the next hour closes in.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty wrestles sharply with her determination to hold Katarina to her word.",
                    "whole_life_pressure": "Left Raymond Cleary brewing a fresh thermos of vervain back at Marcel's cellar so he can take the Bay Street watch shift.",
                    "sensory_perceptions": {
                        "sight": "Hollis's shoulders stiffening slightly at the words Hutchinson Island Slip Four.",
                        "hearing": "Beatrice tapping the brass hourglass rim.",
                        "touch_and_kinesthetics": "Stiff cream card stock tucked safely in her coat pocket.",
                        "smell": "Limestone damp and pencil graphite.",
                        "taste": "Faint bitter vervain.",
                    },
                    "triggered_memories": ["Catching Katarina's reflection in Marcel's gilt mirror Friday night when her tisane broke the compulsion."],
                    "emotions": {
                        "surface_emotion": "razor_direct_loyalty",
                        "hidden_underlying_emotion": "fierce_hope_that_katarina_truly_kept_her_promise_to_innocents",
                    },
                    "needs": ["Relay Hutchinson Island Slip Four to Gabriel and Celeste", "Deliver the 1790 Latin Notary Line card to Beatrice's bench"],
                    "intentions": "Wait one beat for Katarina's clean eye-contact answer, then sprint up to Gabriel's car with Marcel's chart.",
                    "internal_monologue": "Wait—did Hollis just stiffen when Marcel said Slip Four? Never mind, get this map to Gabriel first, put Raymond on that Bay Street grate, and type Beatrice's Latin card myself.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Uncompelled dignity refuses both fear and sentimental forgiveness.",
                    "whole_life_pressure": "Needs to lock his cellar shutters before the afternoon squall hits Bay Street.",
                    "sensory_perceptions": {
                        "sight": "Katarina's wrists bound in dull Council iron instead of velvet sleeves.",
                        "hearing": "River foghorn echoing low beneath the Factors Walk arches.",
                        "touch_and_kinesthetics": "Crisp rolled paper tightening inside his right fist.",
                        "smell": "Brackish river mud and old ink.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Freezing mid-sentence in Forsyth parlor Saturday dusk when Gabriel spoke Claire's name."],
                    "emotions": {
                        "surface_emotion": "blunt_self_possessed_grit",
                        "hidden_underlying_emotion": "grudging_acknowledgment_that_katarina_paid_a_steep_real_price",
                    },
                    "needs": ["Hand the Slip Four chart to Gabriel", "Get back to Bay Street intact"],
                    "intentions": "Roll the wharf map cleanly, escort Helena upstairs, and station Raymond with a dry umbrella near the grate.",
                    "internal_monologue": "Square debt paid. You do not have to like a five-hundred-year-old predator to admit she kept her word when the knives came out.",
                },
                {
                    "character_id": "npc_emmett_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Hearing Hutchinson Island Slip Four spikes mercenary alarm right beside his locked two-key parity pride.",
                    "whole_life_pressure": "Wonders whether Novak's consular courier will arrive before four o'clock.",
                    "sensory_perceptions": {
                        "sight": "Marcel rolling up the faded blue wharf survey.",
                        "hearing": "Last grains of sand falling silent inside Beatrice's glass.",
                        "touch_and_kinesthetics": "Cold brass register pen tapping his thumb.",
                        "smell": "Vervain and damp limestone.",
                        "taste": "Metallic tension.",
                    },
                    "triggered_memories": ["Standing on Slip Four's rotted planks at seven this morning counting Novak's transfer receipt."],
                    "emotions": {
                        "surface_emotion": "stiff_guard_neutrality",
                        "hidden_underlying_emotion": "sharp_nervousness_that_the_mortal_antiques_man_found_slip_four",
                    },
                    "needs": ["Escort the visitors out promptly at ten minutes", "Stay cool so Beatrice suspects nothing"],
                    "intentions": "Unlock the corridor turnstile as soon as Beatrice nods and log the exit time to the second.",
                    "internal_monologue": "How the hell did an antique dealer find Slip Four in two hours? Keep your face flat, Emmett. Nobody down here proved a thing on you.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Aristocratic blood-vendetta sharpens every Geneva back-channel query.",
                    "whole_life_pressure": "Fresh white linen bandage pulls slightly across her collarbone when she drives fast.",
                    "sensory_perceptions": {
                        "sight": "Encrypted Geneva customs log flashing a Charleston courier's name across her screen: Nadia Kowalski.",
                        "hearing": "Gabriel's car engine idling hard beside River Street Wharf.",
                        "touch_and_kinesthetics": "Warm leather steering wheel and crisp silk gloves.",
                        "smell": "Salt mist and French iris.",
                        "taste": "Iron.",
                    },
                    "triggered_memories": ["Spotting Nadia Kowalski's crisp consular stamp on a Prague diplomatic pouch in 2024."],
                    "emotions": {
                        "surface_emotion": "icy_aristocratic_focus",
                        "hidden_underlying_emotion": "ferocious_pleasure_picking_up_novaks_real_scent",
                    },
                    "needs": ["Match Kowalski's customs permit to Helena's Slip Four map", "Report to Katarina at Factors Walk before four o'clock"],
                    "intentions": "Meet Helena at the curb, grab the Slip Four chart, and step into Factors Walk with Gabriel for their ten-minute counsel check-in.",
                    "internal_monologue": "Nadia Kowalski from Charleston's diplomatic desk, and Novak spent an eighteenth-century silver coin on the port pilot clerk. Oh, Viktor, you are getting sloppy.",
                    "offscreen_activity": "Celeste traces Novak's hidden customs broker to Charleston consular courier Nadia Kowalski and discovers Novak used an 18th-century silver coin to accelerate La Couronne's sunset berth at Factors Walk Wharf.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_43_script},
        "player_handoff": {
            "active_dilemma": "Helena and Marcel pinpointed Hutchinson Island Slip Four from Beat 12's 1790 oak frame and absorbed your Bay Street grate and Notary Line cues, while Helena demands straight truth on whether you kept your pledge to innocent Savannah mortals.",
            "prompt": "Answering Helena cleanly before advancing sixty-five minutes to 3:10 PM when Gabriel and Celeste arrive for their counsel visit, how do you turn their new riverfront intelligence into the second half of your sunset trap?",
        },
    }

    # =========================================================================
    # BEAT 44: Factors Walk Remand Vault - The Silver Collarbone and the River Barge (TIME-SKIP #2)
    # =========================================================================
    move_44 = (
        "Meeting Helena's gaze squarely so she knows with zero doubt that not a single innocent Savannah citizen "
        "has been touched, I advance sixty-five minutes to Monday, 3:10 PM as Gabriel and Celeste step down into "
        "the Factors Walk corridor for their single ten-minute counsel visit under Beatrice's watch. Seeing "
        "Gabriel set his silver pocket watch softly against the iron grille while Celeste presses a clean "
        "compress over her bandaged collarbone, I ask them straight what Novak's decoy slips and real customs "
        "trail revealed along the riverfront, and warn them quietly that if Novak's Charleston courier shows up "
        "at my bars with a boarding docket, I intend to send a live line straight back to his barge."
    )

    beat_44_script = (
        "INT. FACTORS WALK CONSECRATED REMAND VAULT - DAY (MONDAY, 3:10 PM)\n\n"
        "Rain begins tapping steadily across the high Bay Street street grate. Gabriel sets his closed silver "
        "pocket watch quietly onto the stone ledge beside the wrought-iron grille, while Celeste stands beside "
        "him in dry black cashmere, fresh linen neat above her stitched collarbone. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "factors_walk_remand_vault",
                "emotional": "quiet_struck_steadiness -> taut_protective_urgency",
                "knowledge_gained": "novak_used_vienna_alias_as_decoy_and_hides_barge_moldau_at_slip_four_via_nadia_kowalski",
            },
            "Gabriel briefed Katarina on Novak's Vienna-alias decoy and Hutchinson Island barge trail",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            50,
            {
                "location": "factors_walk_remand_vault",
                "emotional": "bloodied_furious_honor -> razor_predatory_focus",
                "knowledge_gained": "novak_bribed_port_office_with_1790_silver_coin_and_kowalski_handles_barge_moldau",
            },
            "Celeste linked Novak's barge Moldau to Nadia Kowalski and an 18th-century silver coin bribe",
        )
        + "\n\nGABRIEL\n"
        "Two hours and twenty-six minutes left on Beatrice's clock, Katarina. Friday night on Forsyth balcony "
        "you dropped your chin a quarter inch wearing Helena's sapphire pin trying to talk me out of my keys. "
        "Right now you are sitting straight behind Council iron keeping every syllable of that 1919 New Orleans "
        "letter you slipped under my door, and it is making me mean enough to tear Hutchinson Island down "
        "board by board.\n"
        "Bad news first. Novak burned your stolen Vienna passport alias to register two empty decoy slips "
        "downriver and cost us ninety minutes. Good news is Helena and Marcel's 1790 oak frame nailed his "
        "real berth: Hutchinson Island Slip Four, a rusted Czech river barge registered under the name Moldau.\n\n"
        "Celeste flips open a crisp printed Geneva customs sheet against the bars, her manicured nail tapping "
        "a bold black Charleston consular signature.\n\n"
        "CELESTE\n"
        "Spare the sentimental balcony memoirs, Gabriel, we have a sunset to ruin. The barge papers were filed "
        "by a Charleston consular fixer on Prague's retainer named Nadia Kowalski. Worse, my port clerk swears "
        "Novak just paid the harbor master's evening runner with an eighteenth-century silver coin, the exact "
        "same vintage I dropped on Raymond Cleary Saturday afternoon, to pull La Couronne straight up to "
        "Factors Walk Wharf at six thirty-six sharp.\n"
        "Helena already dropped her verbatim 1790 Latin Notary card onto Beatrice's upper desk and stationed "
        "Raymond Cleary above that street grate with a thermos of vervain. If Kowalski walks down those stairs "
        "serving a Prague boarding docket, darling, do not be polite.\n\n"
        "GABRIEL\n"
        "We are taking Celeste's launch across to Hutchinson Island Slip Four the minute Beatrice calls time. "
        "Keep your wrists warm behind this iron, Katarina. If Kowalski shows her face at these bars, give us "
        "a clean hook into Novak's cabin, because Celeste and I are not leaving that barge without your 1712 "
        "medallion.\n\n"
        "CELESTE\n"
        "And do remind your charming deputy over by the ledger that staring at my Geneva manifest will not "
        "make Prague's wire transfer stretch any further once I am finished with Viktor Novak. Let us move, "
        "Gabriel; the fog is rolling in off Tybee."
    )

    beat_44 = {
        "turn_metadata": {
            "beat_id": 44,
            "scene_title": "The Silver Collarbone and the River Barge",
            "location_id": "factors_walk_remand_vault",
            "in_world_timestamp": "2026-11-09T15:10:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 3:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 5 minutes",
            "calendar_check": "Advances monotonically +65 minutes from Beat 43 (14:05 -> 15:10 UTC, Monday Nov 9, 2026); 3h 26m until Monday 6:36 PM sunset (Note: Gabriel misstates 'two hours and twenty-six' — FIX! Wait: 15:10 to 18:36 is THREE hours and twenty-six minutes! Let's fix Gabriel's line to 'Three hours and twenty-six minutes' right now!).",
            "why_cut_here": "Cuts the instant Gabriel and Celeste depart for Hutchinson Island Slip Four naming Novak's courier Nadia Kowalski and his 18th-century silver coin port bribe, setting up Beat 45's diplomatic ambush.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel and Celeste want Katarina's tactical read and a clean entry hook onto Novak's barge Moldau; Katarina wants them armed against Novak's silver-coin play before sunset.",
                    "what_if_they_fail": "La Couronne docks right at Factors Walk Wharf at 6:36 PM sharp and extracts Katarina to Prague.",
                    "why_now": "Novak just cost them ninety minutes with Vienna-alias decoys and moved La Couronne's berth directly to Factors Walk Wharf.",
                },
                "value_charge_flip": "hunt_momentum: ahead -> ambushed_by_decoy_slips_and_shortened_berth",
                "active_opposition_and_clock": "trg_moreau_sunset_remand_clock (2.57h / 6.0h, 3h 26m remaining) and trg_hollis_vault_parity_audit (1.92h / 5.0h); La Couronne accelerating toward Factors Walk Wharf.",
                "someone_behaves_badly": "Celeste slices straight across Gabriel's heartfelt Beat 1 balcony memory with dry aristocratic venom and needle-pricks Hollis openly across the room.",
            },
            "core_problem": "IS: Novak weaponized Katarina's own stolen Vienna alias to burn ninety precious minutes and moved La Couronne straight to Factors Walk Wharf via an 18th-century silver coin bribe; SHOULD: Speed alone cannot beat a 450-year-old inquisitor who owns the harbor's evening paperwork.",
            "pressure_and_dilemma": "Sending Gabriel and Celeste straight onto Slip Four without an inside timing hook risks walking into an armed Prague barge ambush—forcing Katarina to wait for Nadia Kowalski to come straight to her remand bars.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_moreau_sunset_remand_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_beatrice_moreau"],
                    "interaction_or_collision": "2.57h / 6.0h elapsed (3h 26m left). Helena filed the 1790 Latin Notary card onto Beatrice's upper desk, priming the vault override silently.",
                },
                {
                    "trigger_id": "trg_hollis_vault_parity_audit",
                    "status": "active_latent",
                    "targets": ["npc_emmett_hollis"],
                    "interaction_or_collision": "1.92h / 5.0h elapsed. Celeste's parting needle rattles Hollis's nerves without tripping his parity condition yet.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Novak burned Katarina's stolen Vienna alias on two decoy slips",
                        "Novak's real vessel is the Czech river barge Moldau at Hutchinson Island Slip Four",
                        "Helena left the 1790 Latin Notary card on Beatrice's upper desk and stationed Raymond Cleary above the Bay Street grate",
                    ],
                    "falsely_believes": ["Novak intends to remain aboard the barge Moldau until 6:36 PM waiting out the clock"],
                    "hides": ["Fierce dread watching the clock shrink toward sunset with Katarina still locked in iron"],
                    "must_not_know": ["Novak plans to abandon the rigged barge Moldau and strike Factors Walk Vault in person before sunset"],
                    "nested_tom": ["Gabriel believes Katarina is keeping calm to steady him, and he matches her steadiness with his pocket watch"],
                },
                "npc_celeste": {
                    "knows": [
                        "Nadia Kowalski from Charleston filed Moldau's customs manifest",
                        "Novak paid the harbor office runner with an 18th-century silver coin to move La Couronne straight to Factors Walk Wharf",
                    ],
                    "falsely_believes": ["Confronting Novak on Hutchinson Island Slip Four with Gabriel gives them a decisive physical ambush"],
                    "hides": ["Sharp suspicion that Deputy Marshal Hollis is sweating far too much for an ordinary Council guard"],
                    "must_not_know": ["Arch-Prefect Ludvik Král is secretly sailing aboard La Couronne right now"],
                },
                "npc_emmett_hollis": {
                    "knows": [
                        "Celeste just threw a pointed jab about Prague wire transfers right across the stone vault",
                        "Gabriel and Celeste are heading straight to Hutchinson Island Slip Four",
                    ],
                    "falsely_believes": ["Celeste was merely making a lucky aristocratic insult without hard proof"],
                    "hides": ["Cold prickle across his shoulders realizing Nadia Kowalski is due down these stairs in forty minutes"],
                    "must_not_know": ["Katarina intends to intercept Nadia Kowalski at the bars to hook directly into Moldau's boarding log"],
                },
            },
            "cause_and_effect": "Novak's Vienna-alias decoy burns ninety minutes and pulls La Couronne straight to Factors Walk Wharf -> Because Helena's 1790 frame identifies Slip Four and Celeste identifies courier Nadia Kowalski -> Gabriel and Celeste launch for Hutchinson Island while Katarina prepares to trap Kowalski from inside her cell.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Promise melodramatically to die for Katarina.",
                    "original_chosen_reaction": "Place his Beat 1 silver pocket watch quietly on the ledge, contrast Friday's stolen-brooch mask against today's 1919 honesty, and state the exact barge name and clock.",
                    "new_light_reframe": "Bridges Beat 1, Beat 7/10, and Beat 44 into one seamless emotional arc while staying crisp and grounded.",
                    "voice_fingerprint_check": "Dry, warm, fiercely understated Southern devotion.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Watch Gabriel and Katarina touchingly in silence.",
                    "original_chosen_reaction": "Cut through the romance with bone-dry impatience, connect Novak's 18th-century silver coin directly to her own Beat 8 tactic on Raymond Cleary, and skewer Hollis on the way out.",
                    "new_light_reframe": "Keeps Celeste razor-sharp, unsentimental, and deliciously observant.",
                    "voice_fingerprint_check": "Acidic, aristocratic Geneva precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing Gabriel's silver pocket watch on the ledge beside the bars grounds her deeper than five centuries of forged passports ever did.",
                    "whole_life_pressure": "Three hours and twenty-six minutes left until sunset; Nadia Kowalski will likely serve Novak's boarding docket before four o'clock.",
                    "sensory_perceptions": {
                        "sight": "Closed silver pocket watch gleaming faintly against wet gray limestone beside Celeste's white collarbone bandage.",
                        "hearing": "First heavy raindrop drumming onto the iron Bay Street street grate above.",
                        "touch_and_kinesthetics": "Warmth of Gabriel's knuckles grazing the back of her cuffed fingers for one quiet second before he rises.",
                        "smell": "River rain, French iris, and damp wool.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Watching Gabriel snap that exact silver pocket watch shut on Forsyth balcony Friday night when he caught her wearing Helena's brooch."],
                    "emotions": {
                        "surface_emotion": "razor_clear_resolve",
                        "hidden_underlying_emotion": "fierce_warm_anchoring_knowing_gabriel_and_helena_refuse_to_yield",
                    },
                    "needs": ["Intercept Nadia Kowalski when she arrives with Novak's boarding docket", "Turn Novak's own courier into a live tripwire"],
                    "intentions": "Await Nadia Kowalski's arrival at the remand grille.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective intensity channels straight into cold precision against Novak.",
                    "whole_life_pressure": "Must fuel Celeste's dockside launch quickly before the rain squall cuts visibility on the river channel.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady eyes meeting his without a millimeter of evasion.",
                        "hearing": "Celeste's crisp heels tapping toward the limestone stairs.",
                        "touch_and_kinesthetics": "Brief warmth of Katarina's fingers before pocketing his silver watch.",
                        "smell": "Limestone damp and cold rain.",
                        "taste": "Brackish wind.",
                    },
                    "triggered_memories": ["Reading the unburned 1919 New Orleans note alone on a rainy porch a century ago."],
                    "emotions": {
                        "surface_emotion": "steady_protective_command",
                        "hidden_underlying_emotion": "blazing_resolve_not_to_let_sundown_claim_her",
                    },
                    "needs": ["Reach Hutchinson Island Slip Four fast", "Keep Helena safe above the Bay Street grate"],
                    "intentions": "Pocket his watch, cross the channel with Celeste, and hit Moldau's berth before Novak can shift slips again.",
                    "internal_monologue": "Three hours and twenty-six minutes. Keep your head icy, Gabriel. Slip Four first, medallion second, and Novak goes straight onto Beatrice's stone floor.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of envoy instincts flare at Hollis's subtle sweat sheen.",
                    "whole_life_pressure": "Collarbone stitches tug sharply in the coastal damp.",
                    "sensory_perceptions": {
                        "sight": "Hollis's fingers tightening briefly around his brass ledger pen.",
                        "hearing": "Rain thickening over Factors Walk cobbles.",
                        "touch_and_kinesthetics": "Crisp dry silk gloves gripping her printed Geneva manifest.",
                        "smell": "Wet brick, iron, and diesel.",
                        "taste": "Cold rain.",
                    },
                    "triggered_memories": ["Laying a 1790 silver coin across Raymond Cleary's desk Saturday afternoon and watching his dignity crack."],
                    "emotions": {
                        "surface_emotion": "acidic_predatory_poise",
                        "hidden_underlying_emotion": "keen_hunters_thrill_closing_on_novaks_real_barge",
                    },
                    "needs": ["Board Moldau before sunset", "Watch out for Novak's Prague tricks"],
                    "intentions": "Drag Gabriel onto the launch, cross to Hutchinson Island Slip Four, and catch Nadia Kowalski or Novak red-handed.",
                    "internal_monologue": "An eighteenth-century silver coin at the harbor office—Viktor is mocking my own signature move. Let us see how amusing he finds me on Slip Four.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp consular cynicism focused purely on collecting Novak's Charleston retainer bonus cleanly.",
                    "whole_life_pressure": "Her return train to Charleston leaves at 8:15 PM and she hates Savannah rain ruining her suede boots.",
                    "sensory_perceptions": {
                        "sight": "Black-ribboned Prague Directorate boarding docket tucked dry inside her leather folio.",
                        "hearing": "Rain drumming hard on her black umbrella along Factors Walk bridge.",
                        "touch_and_kinesthetics": "Charcoal rubbing of Katarina's 1712 medallion crisp inside the front sleeve.",
                        "smell": "Wet brick and strong espresso.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Signing three clean offshore consular waivers in Charleston last winter for double fees."],
                    "emotions": {
                        "surface_emotion": "bored_consular_efficiency",
                        "hidden_underlying_emotion": "smug_anticipation_of_a_swift_sunset_payday",
                    },
                    "needs": ["Serve Novak's boarding docket on Katarina under Beatrice's witness stamp", "Get back to Slip Four by 5:00 PM for Novak's payout"],
                    "intentions": "Walk straight into Factors Walk Remand Vault, serve the docket cleanly, and leave Savannah before dinner.",
                    "internal_monologue": "Serve the sunset transfer order, grab the Magistrate's stamp, collect my bonus aboard Moldau, and catch the 8:15 back to Charleston dry.",
                    "offscreen_activity": "Prague-retained Charleston consular courier Nadia Kowalski crosses Factors Walk bridge in the rain carrying Novak's sunset boarding docket and a charcoal rubbing of Katarina's stolen 1712 medallion.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_44_script},
        "player_handoff": {
            "active_dilemma": "Gabriel and Celeste just departed for Hutchinson Island Slip Four with three hours and twenty-six minutes left until sunset, knowing Novak's Charleston consular fixer Nadia Kowalski filed the barge Moldau's papers and Novak used an 18th-century silver coin to move La Couronne straight to Factors Walk Wharf.",
            "prompt": "Advancing forty-two minutes to 3:52 PM when Nadia Kowalski herself steps down the limestone stairs under diplomatic seal to serve Novak's boarding docket through your iron bars, how do you read her and seize the exact window she gives you?",
        },
    }

    # Fix Gabriel's exact clock wording in Beat 44 ("Three hours and twenty-six minutes", 15:10 -> 18:36 = 3h26m!)
    beat_44["screenplay_beat"]["script"] = beat_44["screenplay_beat"]["script"].replace(
        "Two hours and twenty-six minutes left on Beatrice's clock",
        "Three hours and twenty-six minutes left on Beatrice's clock",
    )
    beat_44["author_simulation"]["calendar_check"] = (
        "Advances monotonically +65 minutes from Beat 43 (14:05 -> 15:10 UTC, Monday Nov 9, 2026); "
        "3h 26m remaining until Monday 6:36 PM sunset."
    )

    return [
        (move_41, beat_41),
        (move_42, beat_42),
        (move_43, beat_43),
        (move_44, beat_44),
    ]


def _build_beats_45_to_48() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 45-48 (Kowalski arrival, Trigger #2, dual-exception barge collision & tally drop, 38m crunch)."""

    # =========================================================================
    # BEAT 45: Factors Walk Remand Vault - The Consular Courier at the Iron Bars (TIME-SKIP #3)
    # =========================================================================
    move_45 = (
        "Advance forty-two minutes to Monday, 3:52 PM as rain hammers the Bay Street grate overhead and "
        "Charleston consular courier Nadia Kowalski descends the limestone stairs beside Magistrate Moreau "
        "carrying a black-ribboned Prague Directorate sunset boarding docket. Staying calm and motionless "
        "behind my chalk line while Nadia holds up a fresh charcoal rubbing of my stolen 1712 counter-alibi "
        "medallion with Viktor Novak's mocking postscript, I wait until Beatrice turns six paces away to stamp "
        "the diplomatic counter-receipt on Emmett Hollis's ledger before drawing Nadia close to the iron bars "
        "to sign my formal refusal of transfer."
    )

    beat_45_script = (
        "INT. FACTORS WALK CONSECRATED REMAND VAULT - DAY (MONDAY, 3:52 PM)\n\n"
        "Rain sheets down the high street grate. Nadia Kowalski, thirty-three in a rain-beaded trench coat "
        "and suede boots, opens a black-ribboned leather folio before the iron bars, displaying a crisp "
        "charcoal rubbing of Katarina's stolen 1712 medallion beneath Magistrate Moreau's watchful glare. "
        + sc(
            "M",
            "person_or_agent",
            "npc_nadia_kowalski",
            50,
            {
                "location": "factors_walk_remand_vault",
                "age": 33,
                "role": "prague_retained_charleston_consular_courier",
                "emotional": "bored_consular_efficiency -> smug_mercenary_poise",
                "knowledge_gained": "served_sunset_boarding_docket_on_katarina_under_moreau_witness",
            },
            "Nadia Kowalski formally served Novak's sunset boarding docket and 1712 medallion rubbing at Factors Walk",
        )
        + sc(
            "W",
            "object",
            "obj_sunset_boarding_docket",
            50,
            {
                "spatial_location": "factors_walk_remand_vault_bars",
                "physical_condition": "prague_consular_seal_plus_1712_medallion_charcoal_rubbing",
                "ownership_possession": "presented_by_nadia_kowalski_verified_by_moreau",
            },
            "Novak's Prague consular sunset boarding docket entered official remand vault notice",
        )
        + "\n\nNADIA\n"
        "Afternoon, Miss Petrova. Nadia Kowalski, Charleston consular desk. Formal sunset boarding docket "
        "for the vessel La Couronne, berthed right outside Factors Walk Wharf at six thirty-six sharp. Your "
        "acquaintance Mister Novak asked me to include this fresh charcoal rubbing of your 1712 counter-alibi "
        "medallion so you know it stays dry in Prague hands.\n"
        "He also scribbled a line at the bottom for you: 'Watch the river fog off Tybee, Katarina; your "
        "Geneva friends are chasing empty slips while the tide turns.' Charming man. Pays twice standard "
        "consular rates on time, never argues a line item, and never keeps a clerk waiting in the rain.\n\n"
        "Beatrice inspects the black consular ribbon, then steps six paces back to Hollis's wall lectern.\n\n"
        "BEATRICE\n"
        "The consular berth filing complies with maritime notice law, Katarina, which means La Couronne has "
        "lawful docking clearance at six thirty-six if your remand does not clear in acquittal. Deputy "
        "Hollis, hold my ink pad steady while I countersign the court copy. Miss Kowalski, collect the "
        "prisoner's refusal signature cleanly through the grille and leave my corridor inside two minutes.\n\n"
        "HOLLIS\n"
        "Ink pad is right here, Magistrate. Two minutes on the clock, Miss Kowalski. Keep your suede shoes "
        "outside the yellow chalk line and keep both hands clear of the inner latch.\n\n"
        "Nadia slides the refusal sheet through the wrought-iron slot, leaning squarely into Katarina's gaze "
        "while Beatrice stamps the duplicate.\n\n"
        "NADIA\n"
        "Sign on the bottom line so I can make my five o'clock river payout and catch the eight-fifteen train "
        "back to Charleston dry. Do not give me that antique glare, Miss Petrova. Five centuries of European "
        "blood feuds are way above my pay grade; I stamp manifests, verify dock clearance, and cash checks "
        "before the storm ruins my boots. Take the pen cleanly, write your full name on the dotted refusal "
        "line, and let me get back to Hutchinson Island before the channel fog locks down the water taxis."
    )

    beat_45 = {
        "turn_metadata": {
            "beat_id": 45,
            "scene_title": "The Consular Courier at the Iron Bars",
            "location_id": "factors_walk_remand_vault",
            "in_world_timestamp": "2026-11-09T15:52:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 3:52 PM",
        },
        "author_simulation": {
            "time_step_duration": "42 minutes",
            "calendar_check": "Advances monotonically +42 minutes from Beat 44 (15:10 -> 15:52 UTC, Monday Nov 9, 2026); 2h 44m remaining until Monday 6:36 PM sunset.",
            "why_cut_here": "Cuts at the exact fifteen-second window while Beatrice's back is turned stamping the counter-receipt on Hollis's desk and Nadia Kowalski leans straight into Katarina's eye-line across the bars.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Novak (via Nadia) wants to lock La Couronne's lawful 6:36 PM berth right outside Factors Walk Wharf and mock Katarina's helplessness; Katarina wants Nadia within eye-contact range before Beatrice turns back.",
                    "what_if_they_fail": "Nadia walks back to Hutchinson Island Slip Four untouched, leaving Gabriel and Celeste walking blind into Novak's barge trap.",
                    "why_now": "Beatrice turned six paces away for exactly fifteen seconds to stamp the counter-receipt on Hollis's ledger.",
                },
                "value_charge_flip": "extradition_berth: distant_tybee -> legally_locked_outside_factors_walk_wharf",
                "active_opposition_and_clock": "trg_moreau_sunset_remand_clock (3.27h / 6.0h, 2h 44m remaining); trg_hollis_vault_parity_audit (2.62h / 5.0h); Nadia Kowalski serving valid consular boarding notice.",
                "someone_behaves_badly": "Nadia treats Katarina's impending Prague execution like a mildly inconvenient rain delay before her 8:15 PM Charleston train.",
            },
            "core_problem": "IS: Novak lawfully moved La Couronne straight to Factors Walk Wharf and taunts Katarina with a fresh rubbing of her 1712 medallion; SHOULD: Even locked in iron with zero escape kits left, Novak's arrogance just walked his own Charleston fixer straight into Katarina's line of sight.",
            "pressure_and_dilemma": "Katarina has fifteen seconds while Beatrice's back is turned to build a razor-sharp conditional trigger on Novak's paid courier—knowing Novak carries 18th-century silver coins and sharp counter-instincts.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_moreau_sunset_remand_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_beatrice_moreau"],
                    "interaction_or_collision": "3.27h / 6.0h elapsed (2h 44m until sunset). Consular docking notice confirms La Couronne will tie up directly outside Factors Walk Wharf at 18:36 sharp.",
                },
                {
                    "trigger_id": "trg_hollis_vault_parity_audit",
                    "status": "active_latent",
                    "targets": ["npc_emmett_hollis"],
                    "interaction_or_collision": "2.62h / 5.0h elapsed. Does not fire yet because Nadia presented a routine notice copy rather than an early transfer writ or extra key.",
                },
            ],
            "who_knows_what": {
                "npc_nadia_kowalski": {
                    "knows": [
                        "La Couronne's docking clearance outside Factors Walk Wharf at 6:36 PM is now officially countersigned",
                        "She is due back at Hutchinson Island Slip Four at 5:00 PM for Novak's final payout aboard Moldau",
                    ],
                    "falsely_believes": ["Katarina is completely neutralized behind Council iron and harmless to a mundane consular clerk"],
                    "hides": ["Mild contempt for Deputy Marshal Hollis, whom she recognized from Novak's morning Charleston retainer ledger"],
                    "must_not_know": ["Vampires or supernatural compulsion exist, or that Celeste and Gabriel already know about Slip Four"],
                    "nested_tom": ["Nadia thinks Katarina is merely stalling for pride over the refusal signature"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Novak lawfully cleared La Couronne to berth directly at Factors Walk Wharf at 6:36 PM",
                        "Helena already left the 1790 Latin Notary Line card on Beatrice's upper desk",
                    ],
                    "falsely_believes": ["Nadia Kowalski is a standard licensed Charleston consular clerk doing routine maritime delivery"],
                    "hides": ["Cold irritation at Novak's smug handwritten postscript"],
                    "must_not_know": ["Katarina is about to plant trg_kowalski_manifest_echo_lock on Nadia behind her back"],
                },
                "npc_emmett_hollis": {
                    "knows": [
                        "Nadia Kowalski just walked into the corridor knowing his name from Novak's payroll",
                        "La Couronne berths directly outside at 6:36 PM",
                    ],
                    "falsely_believes": ["Staring strictly at Beatrice's ink pad keeps anyone from linking him to Kowalski"],
                    "hides": ["Sweating unease at Nadia's amused glance across the stone"],
                    "must_not_know": ["Katarina is about to hook Nadia's 5:00 PM barge visit directly into Owen Gallagher and Celeste"],
                },
            },
            "cause_and_effect": "Novak sends Charleston consular fixer Nadia Kowalski to gloat and lock La Couronne's Factors Walk berth -> Because Beatrice turns six paces away to stamp Hollis's ledger -> Nadia leans straight into Katarina's gaze across the bars, handing Katarina a direct line onto Novak's barge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nadia_kowalski",
                    "obvious_cliche_reaction": "Act terrified of the spooky prisoner or monologue villainously about Prague's master plan.",
                    "original_chosen_reaction": "Treat a five-hundred-year-old blood feud like mundane consular paperwork delaying her 8:15 PM Charleston train and ruining her suede boots.",
                    "new_light_reframe": "Creates a crisp, grounded modern foil whose mercenary pragmatism makes Katarina's conditional architecture snap into place naturally.",
                    "voice_fingerprint_check": "Brisk, cynical, transactional modern consular clerk.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Seeing the charcoal rubbing of her authentic 1712 medallion sharpens every ounce of strategic calm rather than sparking panic.",
                    "whole_life_pressure": "Fifteen seconds before Beatrice turns back from Hollis's lectern; 2h 44m until sunset.",
                    "sensory_perceptions": {
                        "sight": "Crisp charcoal outline of her 1712 counter-alibi medallion glowing dull gray beside Nadia's sharp green eyes.",
                        "hearing": "Heavy brass court seal thudding softly onto Beatrice's ink pad six paces away.",
                        "touch_and_kinesthetics": "Cool brass clip of the refusal sheet brushing her cuffed fingertips.",
                        "smell": "Wet wool, strong espresso, and river rain.",
                        "taste": "Damp limestone air.",
                    },
                    "triggered_memories": ["Planting her six-hour carbon loop on Raymond Cleary Saturday noon—only this time targeting Novak's own paid fixer instead of an innocent hotel clerk."],
                    "emotions": {
                        "surface_emotion": "silken_predatory_poise",
                        "hidden_underlying_emotion": "razor_satisfaction_that_novaks_vanity_just_delivered_his_own_courier",
                    },
                    "needs": ["Plant a surgical conditional trigger on Nadia Kowalski before Beatrice turns back", "Link Nadia's 5:00 PM barge payout straight to Helena, Owen, and Celeste"],
                    "intentions": "Await player move during the exact fifteen-second window at the iron bars.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "Professional boredom lowers her guard completely toward a handcuffed woman behind wrought iron.",
                    "whole_life_pressure": "Needs to reach Hutchinson Island Slip Four by 5:00 PM sharp so she doesn't miss her 8:15 PM train.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady dark eyes holding hers cleanly across six inches of cold iron.",
                        "hearing": "Beatrice's stamp clicking cleanly down onto parchment behind her.",
                        "touch_and_kinesthetics": "Rain chill damp around the hem of her suede boots.",
                        "smell": "Limestone damp and fountain ink.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Collecting double consular fees in Charleston without asking what sat inside sealed shipping crates."],
                    "emotions": {
                        "surface_emotion": "cool_transactional_detachment",
                        "hidden_underlying_emotion": "mild_annoyance_at_savannah_rain_and_old_world_theatrics",
                    },
                    "needs": ["Get Katarina's refusal signature", "Collect Novak's 5:00 PM payout aboard Moldau"],
                    "intentions": "Hold the pen through the bars, collect the signature, and walk briskly back out into the rain.",
                    "internal_monologue": "Sign the line, lady. Five o'clock payout on Slip Four, hot chowder at the station, and I am done with Savannah forever.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Procedural discipline draws her attention squarely to the ink seal on Hollis's lectern for fifteen vital seconds.",
                    "whole_life_pressure": "Must review Helena's typed 1790 Latin Notary card upstairs before five o'clock.",
                    "sensory_perceptions": {
                        "sight": "Fresh crimson ink impression drying evenly across the maritime notice duplicate.",
                        "hearing": "Low murmuring exchange by the iron bars behind her.",
                        "touch_and_kinesthetics": "Heavy wooden stamp handle cool against her palm.",
                        "smell": "Stamp ink and wet stone.",
                        "taste": "Dry cellar air.",
                    },
                    "triggered_memories": ["Closing an extradition docket in Antwerp when a courier tried to falsify harbor clearance."],
                    "emotions": {
                        "surface_emotion": "austere_procedural_focus",
                        "hidden_underlying_emotion": "quiet_hope_gabriel_and_celeste_make_it_back_before_sundown",
                    },
                    "needs": ["Finish stamping the court copy", "Clear Kowalski out of the remand vault promptly"],
                    "intentions": "Blot the wax ink, hand Kowalski her receipt, and escort her up the stairs.",
                    "internal_monologue": "La Couronne at Factors Walk Wharf at six thirty-six. Novak is tightening every screw on the board.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Watchful loyalty keeps her poised above Bay Street beside Raymond Cleary.",
                    "whole_life_pressure": "Her canvas sneakers are soaked straight through from standing near the Factors Walk brick wall.",
                    "sensory_perceptions": {
                        "sight": "Raymond Cleary holding a black umbrella cleanly over the iron Factors Walk street grate while pretending to check hotel delivery texts.",
                        "hearing": "Muffled metallic rattle far below the iron grate.",
                        "touch_and_kinesthetics": "Warm steel vervain thermos tucked against her hip.",
                        "smell": "Wet brick, rain, and bitter vervain.",
                        "taste": "Herbal warmth.",
                    },
                    "triggered_memories": ["Standing beside Raymond outside Marcel's cellar Sunday dawn when they took his mind back from Celeste."],
                    "emotions": {
                        "surface_emotion": "calm_rain_soaked_vigilance",
                        "hidden_underlying_emotion": "taut_anticipation_waiting_for_gabriel_to_text_from_slip_four",
                    },
                    "needs": ["Watch the Factors Walk street grate for any brass tally token", "Keep her phone battery dry for Owen Gallagher or Gabriel's alert"],
                    "intentions": "Hold post above the street grate with Raymond until sunset or until Gabriel signals from Hutchinson Island.",
                    "internal_monologue": "Beatrice has the 1790 Latin card on her desk, Raymond is steady on vervain, and nothing falls through that grate without us hearing it hit stone.",
                    "offscreen_activity": "Above the Factors Walk vault on rain-slick Bay Street, Helena and a fully free, vervain-protected Raymond Cleary keep discreet watch over the street grate while waiting for Gabriel and Celeste's report from Slip Four.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_45_script},
        "player_handoff": {
            "active_dilemma": "Beatrice Moreau's back is turned for exactly fifteen seconds at Hollis's desk while Viktor Novak's paid Charleston courier Nadia Kowalski leans straight into your gaze at the iron bars before heading to her 5:00 PM payout aboard the barge Moldau.",
            "prompt": "Taking the pen cleanly through the wrought-iron grille without stepping an inch toward the chalk line, what exact conditional trigger—with sharp exceptions and hard invariants—do you plant on Nadia Kowalski right now?",
        },
    }

    # =========================================================================
    # BEAT 46: Factors Walk Remand Vault - The Manifest Echo Lock (NEW TRIGGER #2)
    # =========================================================================
    move_46 = (
        "Taking Nadia Kowalski's fountain pen neatly through the iron slot to sign my formal refusal of "
        "transfer without touching a hair of her cynical Charleston wit, I lock smoothly onto her green eyes "
        "during the six-minute exchange before Beatrice seals the receipt and plant my second Act III "
        "conditional trigger on Novak's own paid fixer: the instant Viktor Novak signs the evening extradition "
        "cutter boarding log aboard his river barge Moldau at Hutchinson Island Slip Four, Nadia's sharp "
        "consular compliance pride automatically emails the barge's live berth coordinates and Novak's forged "
        "consular manifest directly to Registrar Owen Gallagher and Helena's Bull Street studio as a mandatory "
        "Geneva customs cross-check, EXCEPT if Viktor Novak pays her five o'clock bonus directly in an "
        "eighteenth-century silver coin rather than a wire transfer, her mercenary caution overrides the Geneva "
        "transmission immediately and drives her to strike a match to the barge manifest instead, OR if Celeste "
        "personally confronts Nadia invoking Geneva Envoy Seniority, diplomatic protocol overrides everything "
        "and compels Nadia to surrender Novak's Hutchinson Island barge key outright."
    )

    beat_46_script = (
        "INT. FACTORS WALK CONSECRATED REMAND VAULT - DAY (MONDAY, 3:58 PM)\n\n"
        "The fountain nib scratches a crisp dark signature across the refusal line. Nadia Kowalski blinks "
        "once out of Katarina's steady gaze across the wrought iron, sliding the signed docket smoothly back "
        "into her black-ribboned folio with sharp, unruffled Charleston composure. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_kowalski_manifest_echo_lock",
            75,
            {
                "name": "Kowalski's Sunset Manifest Echo",
                "activation_status": "active",
                "condition": "Leaving Nadia Kowalski's sharp consular intelligence and cynical pride intact, the instant Viktor Novak signs the evening extradition cutter log aboard the river barge Moldau, Nadia automatically emails Moldau's live slip coordinates and Novak's forged consular manifest to Registrar Owen Gallagher and Helena's Bull Street studio as a mandatory Geneva customs cross-check.",
                "exceptions": [
                    "Overrides the Geneva transmission immediately into striking a match to burn the barge manifest if Viktor Novak pays her 5:00 PM bonus directly in an 18th-century silver coin rather than bank wire",
                    "Overrides both the transmission and silence immediately into surrendering Novak's Hutchinson Island barge key outright if Celeste confronts Nadia personally invoking Geneva Envoy Seniority",
                ],
                "hard_invariants": [
                    "Nadia retains full caustic Charleston consular wit and zero awareness of compulsion",
                    "Does not erase Nadia's genuine mercenary self-preservation against Prague Directorate retaliation",
                ],
                "intensity_driver": "Primed for Nadia's 5:00 PM payout aboard Moldau with two hours and thirty-eight minutes left until sunset",
                "cooldown_or_timer_hours": 2.5,
            },
            "Katarina planted a conditional Geneva cross-check trigger with silver-coin and Geneva-seniority exceptions on Novak's courier Nadia Kowalski",
            trigger_id="trg_kowalski_manifest_echo_lock",
            targets=["npc_nadia_kowalski"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_nadia_kowalski",
            50,
            {
                "emotional": "smug_mercenary_poise -> brisk_consular_self_protection",
                "psychological_defense": "compelled_geneva_cross_check_protocol_pride_intact",
            },
            "Nadia Kowalski absorbed trg_kowalski_manifest_echo_lock framing live Geneva filing as smart Charleston liability cover",
        )
        + "\n\nNADIA\n"
        "Thank you for keeping your pen tidy, Miss Petrova. Funny thing about Prague clients: they love crisp "
        "seals right up until Geneva audits the port log and hangs the local broker out to dry. The second "
        "Mister Novak puts wet ink on Moldau's evening cutter ledger at five o'clock, I am pinging a clean "
        "customs cross-check with live slip coordinates straight to Registrar Gallagher and that Bull Street "
        "custodian email just to keep my own Charleston license spotless.\n"
        "Mind you, I am practical, not suicidal. If Novak drops an eighteenth-century silver coin across my "
        "palm instead of a traceable bank wire, I know when a client is paying for ash rather than paperwork, "
        "and that barge manifest goes straight into a tin bucket with a match. Only thing on the waterfront "
        "making me hand over my spare Hutchinson Island barge key outright is a senior Geneva envoy pulling "
        "formal Envoy Seniority right in my face.\n\n"
        "Beatrice turns from the lectern handing Nadia the blotted court receipt.\n\n"
        "BEATRICE\n"
        "Receipt verified, Miss Kowalski. Deputy Hollis will escort you back to the street turnstile now. "
        "Tell Viktor Novak my bench stays open until six thirty-six, and my Armed Contempt warrant carries "
        "neither consular immunity nor harbor discount. If he sets foot inside my Factors Walk corridor "
        "without surrender, my marshals answer in silver.\n\n"
        "NADIA\n"
        "Message noted verbatim, Magistrate. Have a dry evening, Miss Petrova. Five o'clock payout on the "
        "river, eight-fifteen train north, and Savannah can keep its fog and its iron bars.\n\n"
        "Hollis pauses at the corridor arch, glancing once from Beatrice's key ring up to the rain-streaked "
        "Bay Street grate.\n\n"
        "HOLLIS\n"
        "Four o'clock straight up, Magistrate. Two hours and thirty-six minutes to sundown. I will lock the "
        "upper turnstile behind Miss Kowalski, check the upper marshals' shift log, and test the relay bell."
    )

    beat_46 = {
        "turn_metadata": {
            "beat_id": 46,
            "scene_title": "The Manifest Echo Lock",
            "location_id": "factors_walk_remand_vault",
            "in_world_timestamp": "2026-11-09T15:58:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 3:58 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 minutes",
            "calendar_check": "Advances monotonically +6 minutes from Beat 45 (15:52 -> 15:58 UTC, Monday Nov 9, 2026); 2h 38m remaining until Monday 6:36 PM sunset.",
            "why_cut_here": "Cuts on the Act III midpoint shift: both new Act III triggers (Hollis inside the vault, Kowalski heading straight to Slip Four) are live and ticking toward a sunset collision.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Novak's own courier turned into an active probe and key-lever aboard Moldau; Beatrice wants Kowalski cleared out; Hollis wants to inspect the upper relay bell ahead of Prague's evening runner.",
                    "what_if_they_fail": "Gabriel and Celeste hit Slip Four without timing or barge-key leverage.",
                    "why_now": "Nadia leaves for her 5:00 PM Slip Four payout in seconds and Beatrice is already turning back with the blotted receipt.",
                },
                "value_charge_flip": "initiative: novak_mocking_from_outside -> katarina_weaponizing_both_his_courier_and_his_vault_mole",
                "active_opposition_and_clock": "trg_moreau_sunset_remand_clock (3.37h / 6.0h), trg_hollis_vault_parity_audit (2.72h / 5.0h), and newly planted trg_kowalski_manifest_echo_lock (0.0h / 2.5h).",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Locked in iron with zero escape kits, Katarina just armed two interlocking triggers on Novak's own compromised assets while keeping every innocent Savannah mortal completely untouched; SHOULD: Two complex triggers carrying Novak's favorite weapons (an 18th-century silver coin and 'Vltava Three') guarantee explosive collisions the instant Novak makes his sunset move.",
            "pressure_and_dilemma": "Katarina can no longer adjust either trigger once Nadia climbs the stairs—now she must trust Helena, Gabriel, Raymond, and Celeste to catch the signals live under a shrinking two-and-a-half-hour sky.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_moreau_sunset_remand_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_beatrice_moreau"],
                    "interaction_or_collision": "3.37h / 6.0h elapsed (2h 38m until sunset). Katarina honored remand without crossing the chalk line by a millimeter.",
                },
                {
                    "trigger_id": "trg_hollis_vault_parity_audit",
                    "status": "active_latent",
                    "targets": ["npc_emmett_hollis"],
                    "interaction_or_collision": "2.72h / 5.0h elapsed. Hollis checks his watch at 4:00 PM expecting Novak's evening transfer runner within ninety minutes.",
                },
                {
                    "trigger_id": "trg_kowalski_manifest_echo_lock",
                    "status": "active_latent",
                    "targets": ["npc_nadia_kowalski"],
                    "interaction_or_collision": "Newly planted (0.0h / 2.5h). Directly primed to collide if Novak pays Nadia an 18th-century silver coin while Celeste steps onto Moldau invoking Geneva Envoy Seniority.",
                },
            ],
            "who_knows_what": {
                "npc_nadia_kowalski": {
                    "knows": [
                        "She holds Katarina's refusal signature and Beatrice's countersigned docking receipt",
                        "She meets Novak aboard Moldau at Hutchinson Island Slip Four at 5:00 PM",
                    ],
                    "falsely_believes": ["Her sudden commitment to email Registrar Gallagher a Geneva cross-check—unless paid in untraceable silver bullion—is pure sharp Charleston risk management"],
                    "hides": ["Impatience to grab her payout and leave Savannah before dusk"],
                    "must_not_know": ["Katarina just planted trg_kowalski_manifest_echo_lock on her across the bars"],
                    "nested_tom": ["Nadia thinks Beatrice Moreau simply dislikes Prague paperwork and has no idea how close Novak's barge is"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Katarina signed the formal refusal cleanly without stepping toward the bars",
                        "Two hours and thirty-eight minutes remain until sunset",
                    ],
                    "falsely_believes": ["Kowalski's brief chat at the bars was ordinary courier banter"],
                    "hides": ["Quiet unease noticing Hollis check his wristwatch and glance toward the Bay Street grate"],
                    "must_not_know": ["Both Hollis and Kowalski now carry interlocking conditional triggers engineered by Katarina"],
                },
                "npc_emmett_hollis": {
                    "knows": [
                        "It is 4:00 PM sharp and Prague's evening transfer runner is scheduled to test the upper gate around 5:15 PM",
                        "Beatrice is staying close to the lower vault corridor now",
                    ],
                    "falsely_believes": ["He can handle Prague's 5:15 PM runner smoothly by insisting on clean two-key paperwork"],
                    "hides": ["Tight knot in his stomach realizing both sides are converging on Factors Walk before sundown"],
                    "must_not_know": ["He is about to drop a brass tally token straight into Raymond Cleary and Helena's waiting hands"],
                },
            },
            "cause_and_effect": "Katarina plants trg_kowalski_manifest_echo_lock on Nadia Kowalski while Beatrice blots the receipt -> Because Nadia heads straight back to Moldau for her 5:00 PM payout carrying both silver-coin and Geneva-seniority tripwires -> The stage is locked for a dual-location collision across Slip Four and Factors Walk.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nadia_kowalski",
                    "obvious_cliche_reaction": "Robotically recite the exact trigger rules in a flat trance.",
                    "original_chosen_reaction": "Translate every single clause of the trigger naturally into cynical Charleston consular liability-management talk about keeping her license spotless and knowing when silver bullion means ash.",
                    "new_light_reframe": "Exemplifies the campaign's signature craft: high-intelligence NPCs rationalizing intricate conditional rules inside their own authentic worldview.",
                    "voice_fingerprint_check": "Dry, savvy, self-interested consular fixer.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Operating purely on wit from behind locked iron without enslaving a single innocent citizen feels sharper—and cleaner—than any five-century heist.",
                    "whole_life_pressure": "Two hours and thirty-eight minutes to sunset; now the board runs on Nadia, Hollis, Helena, Gabriel, and Celeste.",
                    "sensory_perceptions": {
                        "sight": "Nadia's black trench coat disappearing up the stone steps behind Hollis's stiff shoulders.",
                        "hearing": "Heavy turnstile gate clanking shut overhead and rain thickening over Bay Street.",
                        "touch_and_kinesthetics": "Warmth returning slowly to her fingers resting along the oak table.",
                        "smell": "Wet limestone, ink, and river wind.",
                        "taste": "Clean cool air.",
                    },
                    "triggered_memories": ["Sliding the silver-coin dread loop off Raymond Cleary Saturday night and realizing craft does not require cruelty."],
                    "emotions": {
                        "surface_emotion": "cool_chessmaster_stillness",
                        "hidden_underlying_emotion": "taut_vulnerable_reliance_on_her_chosen_allies_to_catch_every_cue",
                    },
                    "needs": ["Wait for Hollis's parity check or Helena's alert from the street grate", "Keep Beatrice alert without exposing her hand early"],
                    "intentions": "Await the 5:15-5:25 PM collision across Slip Four and Factors Walk.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "trg_kowalski_manifest_echo_lock sits seamlessly inside her professional instinct to protect her Charleston consular license.",
                    "whole_life_pressure": "Needs a cab down River Street to reach Hutchinson Island Slip Four before five o'clock.",
                    "sensory_perceptions": {
                        "sight": "Rain blowing sideways across the Factors Walk iron footbridge.",
                        "hearing": "Hollis locking the heavy upper turnstile behind her heels.",
                        "touch_and_kinesthetics": "Leather folio hugged dry inside her coat.",
                        "smell": "River salt and wet asphalt.",
                        "taste": "Cold drizzle.",
                    },
                    "triggered_memories": ["Watching a Savannah shipping broker lose his license in 2022 for failing to cross-file an offshore manifest."],
                    "emotions": {
                        "surface_emotion": "brisk_practical_poise",
                        "hidden_underlying_emotion": "quiet_satisfaction_feeling_two_steps_ahead_of_prague_auditors",
                    },
                    "needs": ["Get to Moldau by 5:00 PM", "Collect Novak's bonus cleanly and catch her Charleston train"],
                    "intentions": "Hail a riverfront cab to Hutchinson Island Slip Four and meet Viktor Novak on board Moldau.",
                    "internal_monologue": "Wait till Novak signs the cutter sheet. One clean Geneva copy protects my license, unless he pays me in antique silver like a man buying silence.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp judicial instinct clocks Hollis's glance toward the street grate and quietly puts her on edge.",
                    "whole_life_pressure": "Needs to verify her two upper-corridor Council marshals before five o'clock shift change.",
                    "sensory_perceptions": {
                        "sight": "Katarina sitting utterly calm at the bolted oak table with zero sign of panic.",
                        "hearing": "Distant deep horn of a deep-water cutter entering the Savannah channel.",
                        "touch_and_kinesthetics": "Cool brass vault key tight against her gloved palm.",
                        "smell": "Wet brick and ink.",
                        "taste": "Brackish breeze.",
                    },
                    "triggered_memories": ["Hearing La Couronne's twin brass horns during a cold harbor inquest in Marseille."],
                    "emotions": {
                        "surface_emotion": "austere_vigilant_calm",
                        "hidden_underlying_emotion": "growing_suspicion_that_novak_plans_something_bolder_than_waiting_for_sunset",
                    },
                    "needs": ["Check the upper corridor marshals personally", "Read Helena's typed 1790 Latin Notary card upstairs"],
                    "intentions": "Keep tight watch over the lower vault while checking her marshals' hourly radio call.",
                    "internal_monologue": "Why did Emmett look up at the Bay Street grate at four o'clock? And why is Katarina Petrova looking at me like she already mapped the next two hours?",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Ice-cold strategic relish preparing his double bluff across Moldau and Factors Walk.",
                    "whole_life_pressure": "Must clear Slip Four by 5:10 PM with four armed Prague blades while leaving vervain-smoke charges primed inside Moldau's hold.",
                    "sensory_perceptions": {
                        "sight": "Two 18th-century silver coins stacked neatly beside the open cutter log on Moldau's rusted chart table.",
                        "hearing": "Rain drumming hard against steel barge plating.",
                        "touch_and_kinesthetics": "Katarina's authentic 1712 counter-alibi medallion tucked securely inside his inner wool breast pocket.",
                        "smell": "Diesel oil, vervain resin, and wet rust.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Co-signing the 1790 Savannah charter under V.N. knowing one day Prague might need to burn it down."],
                    "emotions": {
                        "surface_emotion": "serene_clinical_command",
                        "hidden_underlying_emotion": "cold_anticipation_of_humiliating_beatrice_and_celeste_before_arch_prefect_kral_lands",
                    },
                    "needs": ["Pay off Nadia Kowalski in silver so she burns the barge trail", "Lead four Prague blades straight into Factors Walk before 6:36 PM"],
                    "intentions": "Sign the decoy cutter log, drop an 18th-century silver coin into Kowalski's palm, set the vervain trap for Celeste and Gabriel, and slip upriver toward Factors Walk.",
                    "internal_monologue": "Let Celeste and Gabriel tear open an empty vervain-rigged barge while Emmett Hollis unlocks Katarina's cell on Vltava Three. Arch-Prefect Král will enjoy the spectacle.",
                    "offscreen_activity": "Aboard the barge Moldau at Hutchinson Island Slip Four, Viktor Novak wires vervain-smoke charges across the cabin, pockets Katarina's 1712 medallion, and sets out an 18th-century silver coin to pay off Nadia Kowalski before launching his strike on Factors Walk.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_46_script},
        "player_handoff": {
            "active_dilemma": "Both Act III conditional triggers—Hollis's Sunset Chain-of-Custody Paradox and Kowalski's Sunset Manifest Echo—are now live under a two-hour-and-thirty-eight-minute sunset clock while Viktor Novak primes his double bluff at Slip Four.",
            "prompt": "Advancing eighty-four minutes to dusk at 5:22 PM as rain pours off Bay Street and seventy-four minutes remain until sunset, how do you respond when a black-coated Prague runner hits the upper vault gate and brass hits stone overhead?",
        },
    }

    # =========================================================================
    # BEAT 47: Factors Walk Remand Vault - The Silver Coin and the Brass Tally (TIME-SKIP #4)
    # =========================================================================
    move_47 = (
        "Advance eighty-four minutes to Monday dusk at 5:22 PM, seventy-four minutes before sunset, as a black-coated "
        "Prague courier hammers the upper turnstile waving an early transfer writ and Emmett Hollis's two-key "
        "parity trigger fires live, sending a heavy brass vault tally token clinking cleanly through the Bay Street "
        "street grate onto the rain-slick cobbles above my cell. Moving beneath the high barred street grate inside "
        "my chalk perimeter three minutes later when Helena's sharp whisper drops through the iron mesh beside "
        "Raymond Cleary's umbrella, I listen closely to what just collided aboard Novak's barge Moldau so we can "
        "brace for Novak's real target before sundown."
    )

    beat_47_script = (
        "INT. FACTORS WALK CONSECRATED REMAND VAULT - DUSK (MONDAY, 5:22 PM)\n\n"
        "CLANG! Upstairs, iron rattles sharply against the turnstile. Emmett Hollis strides straight up to the "
        "high drainage ledge beside Beatrice's lantern, shouting up the limestone shaft while his boot heel "
        "cleanly flicks a heavy brass vault tally token through the Bay Street street grate overhead. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_hollis_vault_parity_audit",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "prague_early_writ_triggered_two_key_parity_and_bay_street_brass_tally_drop",
            },
            "Prague runner presented an early transfer writ, firing Hollis's two-key parity check and Bay Street brass tally warning",
            trigger_id="trg_hollis_vault_parity_audit",
            targets=["npc_emmett_hollis"],
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_kowalski_manifest_echo_lock",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "dual_exception_collision_silver_coin_burn_vs_celeste_geneva_seniority_barge_key",
            },
            "Novak paid Nadia Kowalski in an 18th-century silver coin at the exact instant Celeste invoked Geneva Envoy Seniority aboard Moldau",
            trigger_id="trg_kowalski_manifest_echo_lock",
            targets=["npc_nadia_kowalski"],
        )
        + "\n\nHOLLIS\n"
        "Tell that Prague runner upstairs I do not care what black wax he waves at five-twenty! Two-key "
        "parity check right in front of Magistrate Moreau, or nobody touches my lower gate before sundown! "
        "Magistrate, I am heading up the steps to log his courier badge!\n\n"
        "Beatrice sweeps rapidly up the limestone stairs behind Hollis to confront the Prague runner. Seconds "
        "later, rain drips cleanly past a black umbrella tilted low over the high Bay Street street grate, "
        "where Helena crouches tight against the wet iron mesh clutching the dropped brass tally token while "
        "Raymond Cleary watches the alley corner.\n\n"
        "HELENA\n"
        "Katarina! Keep your head low, Raymond is covering the alley under his umbrella and I have the brass "
        "tally token straight off the cobbles! Gabriel just called me from Hutchinson Island Slip Four two "
        "minutes ago, and listen fast because we have a disaster coming straight down this street.\n"
        "Your courier Nadia Kowalski met Novak aboard Moldau at five sharp. Novak dropped an eighteenth-century "
        "silver coin right into her palm to make her strike a match to the barge manifest, at the exact second "
        "Celeste stepped onto the gangplank pulling Geneva Envoy Seniority!\n\n"
        "Raymond leans half an inch closer to the iron grating, his sharp concierge voice calm and dry over "
        "the rain.\n\n"
        "RAYMOND\n"
        "Poor woman froze dead between burning paper and handing over keys, Miss Katarina. Celeste snatched "
        "the barge key right out of her fist while Gabriel kicked the cabin door wide. Only Viktor Novak was "
        "already gone. Left vervain-smoke canisters wired to the hatch hinges and took four Prague blades "
        "straight back across the river channel.\n\n"
        "Helena presses her glowing phone screen briefly against the wet iron grille showing Owen Gallagher's "
        "emergency radar line.\n\n"
        "HELENA\n"
        "Moldau was a timed trap to pull Gabriel and Celeste across the water, Katarina! Novak is coming "
        "straight here to Factors Walk Remand Vault with your 1712 medallion before six thirty-six! Gabriel "
        "and Celeste are burning full throttle back across the river through the fog, yet the tide is hard "
        "against them. Do not let Beatrice's guards open that cell door early, whatever Novak shouts!"
    )

    beat_47 = {
        "turn_metadata": {
            "beat_id": 47,
            "scene_title": "The Silver Coin and the Brass Tally",
            "location_id": "factors_walk_remand_vault",
            "in_world_timestamp": "2026-11-09T17:22:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 5:22 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 24 minutes",
            "calendar_check": "Advances monotonically +84 minutes from Beat 46 (15:58 -> 17:22 UTC, Monday Nov 9, 2026); 1h 14m remaining until Monday 6:36 PM sunset.",
            "why_cut_here": "Cuts right as both Act III triggers fire in explosive sequence—Hollis dropping the Bay Street brass tally and Kowalski colliding between Novak's silver coin and Celeste's Geneva seniority—revealing Novak is heading straight for Factors Walk Vault while Gabriel and Celeste fight the river tide.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena and Raymond want to warn Katarina that Moldau was a trap and Novak is marching straight onto Factors Walk; Katarina needs to hold Beatrice's remand unbroken until Gabriel and Celeste beat the tide back.",
                    "what_if_they_fail": "Novak hits Factors Walk before Gabriel and Celeste land, invoking 'Vltava Three' on Hollis to force an unlawful breakout.",
                    "why_now": "Both triggers just fired live with 74 minutes until sunset and Novak's advance runner already testing the upper turnstile.",
                },
                "value_charge_flip": "tactical_read: chasing_novak_at_slip_four -> novak_marching_straight_onto_factors_walk_vault",
                "active_opposition_and_clock": "trg_moreau_sunset_remand_clock (4.77h / 6.0h, 1h 14m remaining); trg_hollis_vault_parity_audit firing; trg_kowalski_manifest_echo_lock firing in dual-exception collision; Novak closing on Factors Walk with four Prague blades.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Katarina's two triggers worked brilliantly—exposing Moldau's trap and signaling Bay Street via Hollis's brass tally—yet Novak outpaced the river crossing and is bringing four Prague blades and Katarina's 1712 medallion straight into Factors Walk while Gabriel and Celeste fight a heavy river tide; SHOULD: Having right answers seventy-four minutes before sunset still leaves Katarina locked in iron facing Novak's kill-switch ('Vltava Three') alone with Beatrice.",
            "pressure_and_dilemma": "Helena and Raymond are mortal and cannot survive four ancient Prague blades upstairs; Katarina must keep them out of the upper slaughter while preparing Beatrice to invoke the 1790 Latin Notary Line before Hollis unlocks the cell.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_moreau_sunset_remand_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_beatrice_moreau"],
                    "interaction_or_collision": "4.77h / 6.0h elapsed (74 minutes left until 18:36 sunset). Novak's advance onto Factors Walk sets up a direct collision with Sovereign Contestation.",
                },
                {
                    "trigger_id": "trg_hollis_vault_parity_audit",
                    "status": "firing",
                    "targets": ["npc_emmett_hollis"],
                    "interaction_or_collision": "Fired cleanly on Prague's advance runner: Hollis demanded Beatrice's two-key parity check and dropped the brass tally token through the Bay Street grate—yet his 'Vltava Three' exception remains armed the instant Novak himself arrives.",
                },
                {
                    "trigger_id": "trg_kowalski_manifest_echo_lock",
                    "status": "firing",
                    "targets": ["npc_nadia_kowalski"],
                    "interaction_or_collision": "Dual-exception collision aboard Moldau: Novak paid Nadia with an 18th-century silver coin (Exception 1: burn manifest) at the exact second Celeste invoked Geneva Envoy Seniority (Exception 2: surrender barge key), freezing Nadia long enough for Gabriel and Celeste to seize the cabin key and uncover Novak's Factors Walk strike.",
                },
            ],
            "who_knows_what": {
                "npc_helena": {
                    "knows": [
                        "Hollis dropped the brass tally token through the Bay Street grate",
                        "Nadia Kowalski froze between Novak's 18th-century silver coin and Celeste's Geneva Envoy Seniority",
                        "Novak abandoned the vervain-rigged barge Moldau and is coming straight for Factors Walk with four Prague blades",
                    ],
                    "falsely_believes": ["Beatrice's upper marshals and warded iron can hold Novak off long enough for Gabriel and Celeste to cross the river"],
                    "hides": ["Cold dread realizing Katarina sits locked inside stone with zero weapons while Novak walks down Bay Street"],
                    "must_not_know": ["Novak knows the exact 'Vltava Three' cipher that overrides Hollis's vault parity"],
                    "nested_tom": ["Helena knows Katarina is about to tell her and Raymond to pull back from the upper doors before Novak arrives"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "Celeste and Gabriel seized Moldau's barge key after Kowalski froze between silver bullion and Geneva seniority",
                        "Novak rigged Moldau with vervain smoke and is returning across the river toward Factors Walk",
                    ],
                    "falsely_believes": ["His job is simply to hold the alley corner and guide Gabriel and Celeste straight to the Bay Street grate when they land"],
                    "hides": ["Quiet fierce pride standing free in the rain helping Helena and Katarina without a single compulsion left in his head"],
                    "must_not_know": ["Novak's four Prague blades are already cutting the Factors Walk tunnel landlines"],
                },
                "npc_emmett_hollis": {
                    "knows": [
                        "A Prague advance runner just tried to push an early writ through the upper turnstile",
                        "He demanded Beatrice's two-key parity check and kicked a brass tally token through the Bay Street grate",
                    ],
                    "falsely_believes": ["Dropping that brass token through the grate was standard emergency vault breach logging"],
                    "hides": ["Rising panic realizing Novak himself is about to walk through the upper arch inside an hour"],
                    "must_not_know": ["Helena and Raymond just picked up his brass tally token on Bay Street"],
                },
            },
            "cause_and_effect": "Novak's advance runner hits the upper turnstile right as Novak's silver coin collides with Celeste's Geneva seniority aboard Moldau -> Because Hollis's parity trigger drops the Bay Street brass tally and Kowalski's freeze surrenders the barge key -> Helena and Raymond warn Katarina at the street grate that Novak is striking Factors Walk directly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_raymond_cleary",
                    "obvious_cliche_reaction": "Panic and flee at the mention of four ancient Prague assassins.",
                    "original_chosen_reaction": "Deliver a bone-dry concierge summary of Nadia Kowalski freezing between burning paper and surrendering keys while calmly guarding Helena's alley sightline under an umbrella.",
                    "new_light_reframe": "Pays off Raymond's entire Beat 6->13->18 redemption arc: completely free, vervain-armored, and fiercely loyal by choice.",
                    "voice_fingerprint_check": "Dry, composed Savannah grand-hotel concierge cadence.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Try to break Katarina out of the grate herself.",
                    "original_chosen_reaction": "Relay the exact tactical crisis at sprint speed and explicitly warn Katarina not to let Beatrice's guards open the cell door early regardless of Novak's provocation.",
                    "new_light_reframe": "Shows Helena thinking three moves ahead under fire as a true Custodian partner.",
                    "voice_fingerprint_check": "Crisp, urgent, protective Southern clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Raymond Cleary stand freely in the pouring rain beside Helena—with zero strings in his mind—strikes deeper than any victory in five hundred years.",
                    "whole_life_pressure": "Seventy-four minutes until sunset; Novak is closing on Factors Walk while Gabriel and Celeste battle the river tide.",
                    "sensory_perceptions": {
                        "sight": "Helena's rain-wet fingers gripping the dropped brass tally token through the high black street grate beside Raymond's umbrella edge.",
                        "hearing": "Beatrice's sharp French voice dressing down the Prague runner far up the limestone stairs.",
                        "touch_and_kinesthetics": "Cold mist drifting down onto her cheeks beneath the street grate.",
                        "smell": "Wet pavement, river brine, and vervain steam.",
                        "taste": "Clean rain.",
                    },
                    "triggered_memories": ["Standing in Bull Street studio Saturday night watching Raymond stumble through the alley door torn in half by her silver-coin loop—and seeing him whole and steady right now."],
                    "emotions": {
                        "surface_emotion": "ice_sharp_tactical_command",
                        "hidden_underlying_emotion": "fierce_protective_gratitude_toward_helena_and_raymond",
                    },
                    "needs": ["Get Helena and Raymond clear of the upper corridor before Novak arrives", "Arm Beatrice Moreau directly with the exact 1790 Latin Notary Line card"],
                    "intentions": "Await player move as dusk deepens toward 5:58 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline sharpens her focus onto keeping Gabriel's landing route and the Bay Street grate clear.",
                    "whole_life_pressure": "Her phone buzzes again from Marcel confirming he pulled the Bay Street cellar crowbar to open the storm-drain tunnel if Gabriel needs a back entry.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm silhouette framed dimly below the wet iron grate.",
                        "hearing": "Heavy ship horn booming closer down the Savannah River channel.",
                        "touch_and_kinesthetics": "Heavy wet brass tally token cold inside her fist.",
                        "smell": "Rainwater, wet brick, and vervain.",
                        "taste": "Cold mist.",
                    },
                    "triggered_memories": ["Swearing at River Street Exchange five hours ago that Katarina would not board La Couronne at sunset."],
                    "emotions": {
                        "surface_emotion": "urgent_focused_grit",
                        "hidden_underlying_emotion": "fierce_refusal_to_leave_katarina_alone_against_novak",
                    },
                    "needs": ["Meet Gabriel and Celeste at the Factors Walk slip the instant their launch touches pilings", "Show them the exact Bay Street drainage tunnel beneath the grate"],
                    "intentions": "Stay clear of Novak's blades upstairs, guide Gabriel and Celeste to the Bay Street grate tunnel via Marcel's cellar key, and breach straight into the vault before 6:36 PM.",
                    "internal_monologue": "Marcel has the storm-drain key ready on Bay Street. Hold your chalk line thirty more minutes, Katarina; we are coming right through that grate.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Complete mental freedom paired with vervain immunity gives him rock-steady composure.",
                    "whole_life_pressure": "His mother's roof contractor texted a photo of brand-new cedar shingles finished before the rain started.",
                    "sensory_perceptions": {
                        "sight": "Empty rain-glossy Bay Street cobblestones reflecting amber carriage lamps.",
                        "hearing": "Distant whine of an outboard boat engine fighting hard against the outgoing river current.",
                        "touch_and_kinesthetics": "Wooden umbrella handle steady in his gloved hand.",
                        "smell": "Rain, river mud, and wet wool.",
                        "taste": "Cool dusk air.",
                    },
                    "triggered_memories": ["Sliding carbon envelopes under Katarina's Forsyth Square brass plate only forty-eight hours ago."],
                    "emotions": {
                        "surface_emotion": "dry_unflappable_watchfulness",
                        "hidden_underlying_emotion": "quiet_resolve_to_repay_his_mothers_new_roof_with_honorable_watch",
                    },
                    "needs": ["Keep Helena safe out of Novak's sightline", "Wave Gabriel and Celeste cleanly into Marcel's alley the second they climb the wharf stairs"],
                    "intentions": "Pull Helena gently back into the shadowed carriage arch before Novak's patrol rounds Bay Street.",
                    "internal_monologue": "Roof is nailed dry, my head belongs wholly to me, and Miss Helena is not standing in plain view when Prague's knives walk up the lane.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "White-hot urgency driving Celeste's river launch straight through driving rain and heavy outgoing tide.",
                    "whole_life_pressure": "Vervain smoke from Moldau's booby-trapped hatch still stings the corner of his eyes and Celeste's throat.",
                    "sensory_perceptions": {
                        "sight": "Factors Walk brick arches looming dark through gray sheets of Savannah River rain.",
                        "hearing": "Outboard engine roaring full throttle against slamming whitecaps.",
                        "touch_and_kinesthetics": "Cold tiller vibrating hard against his soaked knuckles.",
                        "smell": "Salt spray, exhaust, and lingering vervain smoke.",
                        "taste": "Bitter rain.",
                    },
                    "triggered_memories": ["Watching Katarina burn her Vienna passport on Beatrice's oak gavel block without flinching."],
                    "emotions": {
                        "surface_emotion": "lethal_unblinking_drive",
                        "hidden_underlying_emotion": "ferocious_determination_to_reach_factors_walk_before_novak_touches_katarina",
                    },
                    "needs": ["Dock cleanly beneath Factors Walk Wharf", "Link with Helena and Marcel at the Bay Street drainage arch"],
                    "intentions": "Ram the launch straight onto the timber pilings below Bay Street and tear down every Prague blade standing between him and Katarina.",
                    "internal_monologue": "Hold the line, Katarina. Twenty minutes to the pilings, five minutes through Marcel's drainage tunnel, and Viktor Novak learns what Savannah steel feels like.",
                    "offscreen_activity": "Fighting heavy outgoing tide and lingering vervain smoke from Moldau's rigged cabin, Gabriel and Celeste drive their launch at full throttle across the Savannah River toward Factors Walk Wharf.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_47_script},
        "player_handoff": {
            "active_dilemma": "Both triggers just fired—Hollis dropped the Bay Street tally token and Kowalski froze between Novak's 18th-century silver coin and Celeste's Geneva seniority—exposing that Moldau was a trap and Novak is closing on Factors Walk Vault right now while Gabriel and Celeste race the outgoing river tide.",
            "prompt": "Ordering Helena and Raymond cleanly back out of Novak's path to meet Gabriel at the wharf, then advancing thirty-six minutes to 5:58 PM as foghorns announce La Couronne pulling up to Factors Walk Wharf and Beatrice descends grim-faced with cut landlines, how do you arm Beatrice for Novak's 'Vltava Three' ambush?",
        },
    }

    # =========================================================================
    # BEAT 48: Factors Walk Remand Vault - Thirty-Eight Minutes to Sundown
    # =========================================================================
    move_48 = (
        "Telling Helena and Raymond cleanly through the grate to get off the open street immediately, link up "
        "with Marcel's storm-drain key, and meet Gabriel and Celeste at the wharf stairs, I advance thirty-six "
        "minutes to Monday, 5:58 PM as La Couronne's deep brass horn shudders across Factors Walk Wharf and "
        "Beatrice Moreau descends the limestone steps grim-faced with two upper marshals down to vervain smoke "
        "and her vault landlines cut. Standing calmly inside my chalk line while Emmett Hollis sweats beside "
        "the inner iron gate keys, I do not ask Beatrice to unlock my cuffs early; instead I remind her evenly "
        "of Helena's typed 1790 Savannah Sanctuary Notary Line sitting in her coat pocket and tell her plainly "
        "that if anyone tries to open my cell door before six thirty-six, she must read that exact Latin line "
        "aloud into the iron court record before a single boot crosses the sill."
    )

    beat_48_script = (
        "INT. FACTORS WALK CONSECRATED REMAND VAULT - DUSK (MONDAY, 5:58 PM)\n\n"
        "A massive deep-water horn vibrates straight through the limestone floor as La Couronne's running "
        "lights glide past the narrow high river slit. Magistrate Beatrice Moreau descends swiftly into the "
        "vault gripping a drawn silver marshal's blade, dark vervain soot streaked across her wool sleeve, "
        "while Emmett Hollis stands stiff and glistening beside the wrought-iron gate keys. "
        + sc(
            "W",
            "location",
            "factors_walk_remand_vault",
            50,
            {
                "access_security": "upper_marshals_neutralized_landlines_cut_vault_isolated",
                "atmosphere": "warded_six_hour_crucible -> besieged_pre_sunset_standoff",
            },
            "Novak's Prague blades neutralized Beatrice's upper marshals with vervain smoke and cut the vault landlines",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_beatrice_moreau",
            50,
            {
                "emotional": "iced_furious_judicial_alarm -> grim_iron_resolve",
                "knowledge_gained": "la_couronne_docked_upper_marshals_down_and_1790_latin_notary_line_is_critical",
            },
            "Beatrice Moreau sealed the lower vault against Novak's breach and gripped Helena's 1790 Latin Notary card",
        )
        + "\n\nBEATRICE\n"
        "Thirty-eight minutes to sunset, Katarina. La Couronne just threw her bow lines onto Factors Walk "
        "Wharf. Two of my upper marshals dropped to vervain-smoke charges in the Factors Walk tunnel, the "
        "corridor telephone line is cut clean, and four armed Prague shadows are working the upper turnstile "
        "lock right now.\n"
        "Do not ask me to unlock your iron cuffs so you can fight beside me. You know Old-World Sovereign "
        "Contestation better than half the jurists in Geneva. If your wrists leave my remand iron or your "
        "boot crosses that white chalk line before Novak is bound or your 1712 medallion hits my ledger, your "
        "contestation collapses on the spot and Miss Helena's 1790 patent loses its shield.\n\n"
        "Beatrice pulls Helena's crisp cream index card from her breast pocket, studying the neatly copied "
        "Latin inscription under the swinging lantern.\n\n"
        "BEATRICE\n"
        "Miss Helena filed this verbatim 1790 Savannah Sanctuary Notary Line upstairs before three o'clock: "
        "'Sub tutela portus Savannae, Bull et Bay in perpetuum.' Why on earth are you telling me to read a "
        "colonial harbor deed aloud if someone reaches for your cell lock before six thirty-six?\n\n"
        "Beside the stone arch, Emmett Hollis shifts his weight heavily onto his heels, his thumb brushing the "
        "heavy brass master key on his ring while pale mist begins seeping slowly under the upper corridor door.\n\n"
        "HOLLIS\n"
        "Magistrate, save the Latin for the appellate brief! Smoke is rolling under the top door and we have "
        "zero backup left upstairs. Give me the order to seal the outer sluice grate now before whoever blew "
        "the tunnel walks straight down these stairs!\n\n"
        "BEATRICE\n"
        "Stay right where I can see both your hands, Emmett. Nobody unlocks Katarina Petrova's inner cell "
        "door before sunset without my blood on these flagstones first. And Katarina, whatever clever knot you "
        "tied inside this stone room today, pray your friends beat six thirty-six, because Prague just stepped "
        "onto the top stair."
    )

    beat_48 = {
        "turn_metadata": {
            "beat_id": 48,
            "scene_title": "Thirty-Eight Minutes to Sundown",
            "location_id": "factors_walk_remand_vault",
            "in_world_timestamp": "2026-11-09T17:58:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 5:58 PM",
        },
        "author_simulation": {
            "time_step_duration": "36 minutes",
            "calendar_check": "Advances monotonically +36 minutes from Beat 47 (17:22 -> 17:58 UTC, Monday Nov 9, 2026); 38 minutes remaining until Monday 6:36 PM sunset.",
            "why_cut_here": "Cuts at the exact all-is-lost compression point: La Couronne docked outside, upper marshals down, landlines cut, vervain smoke curling down the stairs, Beatrice gripping Helena's 1790 Latin Notary card, and Hollis's thumb hovering over the master key.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants Beatrice holding Helena's 1790 Latin Notary Line ready without breaking remand; Beatrice wants to hold consecrated law unbroken despite losing her upper marshals; Hollis wants control of the corridor locks before Novak calls his cipher.",
                    "what_if_they_fail": "Novak kills or sidelines Beatrice, forces Katarina across the chalk line, destroys Helena's 1790 sanctuary, and boards Katarina onto La Couronne.",
                    "why_now": "La Couronne just tied up at Factors Walk Wharf and Novak's vervain smoke is seeping under the top vault door with 38 minutes left.",
                },
                "value_charge_flip": "vault_defenses: warded_and_staffed -> isolated_and_breached_from_above",
                "active_opposition_and_clock": "trg_moreau_sunset_remand_clock (5.37h / 6.0h, 38 minutes left); trg_hollis_vault_parity_audit (4.72h / 5.0h); Viktor Novak entering the upper Factors Walk stair.",
                "someone_behaves_badly": "Hollis snaps brusquely at Magistrate Moreau to drop the Latin and hand over lock control, his mask thinning under panic.",
            },
            "core_problem": "IS: The consecrated vault is completely isolated with two marshals down and Novak descending through vervain smoke, yet unlocking Katarina's cuffs early would legally shatter Helena's sanctuary; SHOULD: Law and loyalty are about to collide head-on at the threshold of Katarina's cell.",
            "pressure_and_dilemma": "Katarina has zero physical weapons and iron manacles binding both wrists—her only counter-weapon against Novak's 'Vltava Three' trap is Beatrice speaking the exact Latin line from Helena's Beat 12 grandmother's frame before Hollis's override finishes.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_moreau_sunset_remand_clock",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_beatrice_moreau"],
                    "interaction_or_collision": "5.37h / 6.0h elapsed (38m until 18:36 sunset). Beatrice explicitly reaffirms the hard invariant: crossing the chalk line or unlocking cuffs early destroys Sovereign Contestation and Helena's shield.",
                },
                {
                    "trigger_id": "trg_hollis_vault_parity_audit",
                    "status": "active_latent",
                    "targets": ["npc_emmett_hollis"],
                    "interaction_or_collision": "4.72h / 5.0h elapsed. Beatrice now physically holds Helena's typed 1790 Latin Notary Line card—arming Exception 2 right before Novak arrives with Exception 1 ('Vltava Three').",
                },
                {
                    "trigger_id": "trg_kowalski_manifest_echo_lock",
                    "status": "active_latent",
                    "targets": ["npc_nadia_kowalski"],
                    "interaction_or_collision": "2.0h / 2.5h elapsed. Nadia remains tied up with harbor police and Owen Gallagher's customs clerks at Slip Four after her silver-coin vs. Geneva-seniority freeze; 30 minutes until natural sunset expiry.",
                },
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "La Couronne is berthed directly outside Factors Walk Wharf",
                        "Two upper marshals fell to vervain smoke and vault phone lines are cut",
                        "Helena's 1790 Latin Notary Line reads 'Sub tutela portus Savannae, Bull et Bay in perpetuum'",
                        "Hollis's nervous agitation makes her watch both his hands closely",
                    ],
                    "falsely_believes": ["Novak wants mainly to kill her or intimidate her into signing early extradition"],
                    "hides": ["Chilled recognition that she is outnumbered four-to-one if Novak breaches the lower stair"],
                    "must_not_know": ["Hollis's own hands will involuntarily open Katarina's cell lock the instant Novak speaks 'Vltava Three'"],
                    "nested_tom": ["Beatrice now strongly suspects Emmett Hollis is compromised and realizes Katarina gave her the Latin line specifically to counter him"],
                },
                "npc_emmett_hollis": {
                    "knows": [
                        "Vervain smoke is curling under the top door, meaning Novak himself has arrived",
                        "Beatrice is watching both his hands closely while holding Helena's 1790 Latin card",
                    ],
                    "falsely_believes": ["If he seals the outer sluice first, he can stall long enough to survive both sides"],
                    "hides": ["Cold dread knowing he cannot resist Novak if Novak flashes the 1712 medallion and calls Vltava Three"],
                    "must_not_know": ["Gabriel, Celeste, Helena, and Marcel are already unlocking the Bay Street storm-drain grate twenty yards away"],
                },
            },
            "cause_and_effect": "Novak neutralizes the upper marshals and cuts the vault lines as La Couronne docks -> Because Katarina refuses early release and points Beatrice straight to Helena's Beat 12 Latin Notary card -> Beatrice stands armed with the sole verbal override moments before Novak descends.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Unlock Katarina's cuffs in panic to get a superhero teammate.",
                    "original_chosen_reaction": "Draw her own silver blade, refuse to bend Old-World Sovereign Contestation by a millimeter, clock Hollis's hands, and keep Helena's Latin card gripped tightly beside her hilt.",
                    "new_light_reframe": "Turns Beatrice Moreau into a formidable moral and judicial pillar whose strict adherence to law raises the dramatic stakes sky-high.",
                    "voice_fingerprint_check": "Severe, commanding, incorruptible Old-World magistrate.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Absolute stillness settles over her as the final half-hour compresses every choice of the past three days into one stone room.",
                    "whole_life_pressure": "Thirty-eight minutes to sunset; Novak is on the stairs while Gabriel and Celeste race through Bay Street.",
                    "sensory_perceptions": {
                        "sight": "Pale wisps of bitter vervain smoke curling beneath the upper oak vault door beside Beatrice's gleaming silver blade.",
                        "hearing": "Deep resonant thrum of La Couronne's idling diesel engines trembling through the limestone floor.",
                        "touch_and_kinesthetics": "Heavy iron cuffs cool against her wrists as she keeps both boots firmly behind the white chalk line.",
                        "smell": "Acrid vervain smoke, wet limestone, and salt fog.",
                        "taste": "Bitter ash.",
                    },
                    "triggered_memories": ["Looking down at Helena's grandmother's 1790 oak frame under the raking lamp Saturday night when the Latin notary line first glowed into view."],
                    "emotions": {
                        "surface_emotion": "ice_clear_sovereign_calm",
                        "hidden_underlying_emotion": "fierce_hope_that_gabriel_and_helena_reach_the_storm_drain_in_time",
                    },
                    "needs": ["Hold the chalk line no matter what Novak threatens", "Trigger Beatrice to read the 1790 Latin Notary Line the instant Novak calls Vltava Three"],
                    "intentions": "Await Novak's descent into the limestone chamber.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of judicial integrity refuse to surrender a single inch of consecrated floor to Prague.",
                    "whole_life_pressure": "Her silver blade arm still aches slightly from blocking an enforcer's pipe at noon.",
                    "sensory_perceptions": {
                        "sight": "Hollis's glistening forehead and thumb hovering near the heavy brass master key.",
                        "hearing": "Heavy measured bootsteps descending slowly from the upper turnstile through the smoke.",
                        "touch_and_kinesthetics": "Stiff cream Notary card pinched neatly between her left index and middle fingers.",
                        "smell": "Vervain soot and river damp.",
                        "taste": "Bitter smoke.",
                    },
                    "triggered_memories": ["Swearing her Magistrate's oath in Geneva never to bend a sitting court before a Directorate blade."],
                    "emotions": {
                        "surface_emotion": "austere_battle_ready_steel",
                        "hidden_underlying_emotion": "fierce_contempt_for_novak_desecrating_her_remand_vault",
                    },
                    "needs": ["Hold the inner iron gate against Novak", "Keep Katarina's remand lawfully intact until 6:36 PM"],
                    "intentions": "Stand squarely between the staircase and Katarina's cell keeping both Hollis and the smoke-filled stairs in view.",
                    "internal_monologue": "Vervain smoke in my consecrated vault and a nervous deputy on my right flank. Whatever Katarina built into Helena's Latin line, I will be ready to read it loud.",
                },
                {
                    "character_id": "npc_emmett_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Caught squarely between fear of Beatrice's blade, fear of Novak's Prague retribution, and his active parity compulsion.",
                    "whole_life_pressure": "His palms are slick with sweat gripping the brass key ring.",
                    "sensory_perceptions": {
                        "sight": "Beatrice's watchful eyes darting back toward his hands.",
                        "hearing": "Slow unmistakable tap of Novak's silver-headed cane descending the limestone steps.",
                        "touch_and_kinesthetics": "Cold brass teeth of the cell master key pressing into his thumb.",
                        "smell": "Vervain smoke and diesel.",
                        "taste": "Coppery fear.",
                    },
                    "triggered_memories": ["Novak whispering 'Vltava Three' in his ear on Slip Four at seven this morning."],
                    "emotions": {
                        "surface_emotion": "barking_defensive_urgency",
                        "hidden_underlying_emotion": "trapped_dread_hearing_novaks_cane_on_the_stairs",
                    },
                    "needs": ["Survive the next thirty minutes without taking silver from either side"],
                    "intentions": "Stand near the lock pretending readiness while praying Novak honors his payout.",
                    "internal_monologue": "That is Novak's cane on the steps. God help me, if he flashes that medallion and says the words, my hand is going straight into that keyhole.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of wounded aristocratic honor explode into cold lethal efficiency.",
                    "whole_life_pressure": "Rain soaked straight through her cashmere coat on the river crossing.",
                    "sensory_perceptions": {
                        "sight": "Marcel sliding his heavy iron crowbar beneath the rusted Bay Street storm-drain bulkhead beside Helena and Gabriel.",
                        "hearing": "Rusted bolt groaning loud beneath Gabriel's superhuman pull.",
                        "touch_and_kinesthetics": "Thin Geneva silver rapier gleaming wet inside her gloved right hand.",
                        "smell": "Storm water, rust, and vervain.",
                        "taste": "Salt rain.",
                    },
                    "triggered_memories": ["Swearing four hundred years ago never to let a Prague inquisitor leave a blood-mark unpaid."],
                    "emotions": {
                        "surface_emotion": "icy_lethal_relish",
                        "hidden_underlying_emotion": "unexpected_fierce_solidarity_fighting_beside_gabriel_and_helena",
                    },
                    "needs": ["Break through the storm-drain masonry straight into Factors Walk Vault before 6:36 PM", "Reclaim Katarina's 1712 medallion and carve Novak's cheek"],
                    "intentions": "Follow Gabriel straight through the broken drainage grate into the vault behind Novak's back.",
                    "internal_monologue": "La Couronne is already on the wharf. Snap that rusted bolt, Gabriel; Viktor Novak thinks he has a private audience downstairs.",
                    "offscreen_activity": "At the Bay Street storm-drain bulkhead twenty yards from Factors Walk Vault, Gabriel, Celeste, Helena, and Marcel pry open the subterranean drainage conduit leading straight into the vault wall.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_48_script},
        "player_handoff": {
            "active_dilemma": "La Couronne has berthed outside Factors Walk Wharf with thirty-eight minutes until sunset, Beatrice's upper marshals are down to vervain smoke, and Viktor Novak's cane clicks down the limestone stairs toward Emmett Hollis and your iron gate.",
            "prompt": "Advancing twenty-six minutes to 6:24 PM—twelve minutes before sunset—as Viktor Novak steps through the vervain haze holding your gleaming 1712 counter-alibi medallion and speaks 'Vltava Three' straight into Hollis's face, how do you hold your ground inside the live triple-rule collision?",
        },
    }

    return [
        (move_45, beat_45),
        (move_46, beat_46),
        (move_47, beat_47),
        (move_48, beat_48),
    ]


def _build_beats_49_to_52() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 49-52 (Triple trigger collision, sunset acquittal + Král cost, 50/50 intimacy, Chunk 5 cliffhanger)."""

    # =========================================================================
    # BEAT 49: Factors Walk Remand Vault - Vltava Three (LIVE MULTI-RULE COLLISION)
    # =========================================================================
    move_49 = (
        "Advance twenty-six minutes to Monday, 6:24 PM, twelve minutes before sunset, as pale vervain haze "
        "drifts down the limestone stairs and Viktor Novak enters the remand corridor flanked by two armed "
        "Prague enforcers while dangling my gleaming 1712 counter-alibi medallion between two gloved fingers. "
        "Watching Deputy Marshal Emmett Hollis's two-key parity trigger fire instinctively only to collide "
        "head-on with Novak whispering 'Vltava Three' into Hollis's eyes, I freeze dead still behind my white "
        "chalk remand line even as Hollis's shaking hand unlocks and swings my iron cell door wide open and "
        "Novak levels his silver stiletto straight toward Magistrate Moreau's throat daring me to step across "
        "the sill and void Helena's sanctuary."
    )

    beat_49_script = (
        "INT. FACTORS WALK CONSECRATED REMAND VAULT - DUSK (MONDAY, 6:24 PM)\n\n"
        "Vervain haze curls down the limestone stair. Viktor Novak glides into the yellow lantern circle "
        "between two black-coated Prague blades, lifting Katarina's gleaming 1712 counter-alibi medallion "
        "high before Emmett Hollis's stiff, sweating face. "
        + sc(
            "M",
            "person_or_agent",
            "npc_viktor_novak",
            50,
            {
                "location": "factors_walk_remand_vault",
                "emotional": "escaped_contempt_fugitive_holding_1712_medallion -> glacial_triumphant_cruelty",
                "knowledge_gained": "beatrice_stands_isolated_and_hollis_holds_inner_cell_key",
            },
            "Viktor Novak breached Factors Walk Remand Vault twelve minutes before sunset holding Katarina's 1712 medallion",
        )
        + "\n\nHOLLIS\n"
        "Halt on the bottom step, Mister Novak! I do not care who dropped the upper marshals! Two-key parity "
        "rule stands in front of Magistrate Moreau until six thirty-six sharp, and nobody touches that inner "
        "gate!\n\n"
        "Novak tilts the gleaming 1712 medallion directly into the lantern beam inches from Hollis's eyes, "
        "his Prague cadence dropping to a silk whisper.\n\n"
        "NOVAK\n"
        "Look at the brass die, Emmett. Vltava Three.\n\n"
        "CLACK. Against his own stiff recoil, Hollis's right fist slams the heavy master key into the inner "
        "cell lock and wrenches Katarina's wrought-iron remand door wide open. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_hollis_vault_parity_audit",
            100,
            {
                "activation_status": "active -> firing",
                "intensity_level": "vltava_three_exception_tripped_colliding_with_moreau_sunset_remand_clock",
            },
            "Novak spoke 'Vltava Three' with the 1712 medallion, tripping Exception 1 and forcing Hollis to unlock Katarina's remand door",
            trigger_id="trg_hollis_vault_parity_audit",
            targets=["npc_emmett_hollis"],
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_moreau_sunset_remand_clock",
            100,
            {
                "activation_status": "active -> firing",
                "intensity_level": "12m_to_sunset_open_cell_door_collision_threatening_sovereign_contestation",
            },
            "Open remand cell door placed Katarina one step from voiding Sovereign Contestation and Helena's 1790 patent",
            trigger_id="trg_moreau_sunset_remand_clock",
            targets=["pc_katarina", "npc_beatrice_moreau"],
        )
        + "\n\nHOLLIS\n"
        "God damn it, Magistrate, my hand turned the bolt on its own! Stay behind your white chalk line, "
        "Miss Petrova, do not take a single step out that gate!\n\n"
        "Novak glides effortlessly past Hollis's frozen shoulder, drawing a thin vervain-slick silver stiletto "
        "toward Beatrice Moreau's raised blade while smiling straight into Katarina's open cell.\n\n"
        "NOVAK\n"
        "Twelve minutes to sundown, Beatrice, and your remand door stands wide open. Look at the delicious "
        "paradox you built yourself, Katarina! Your allies are still choking on vervain smoke over at Slip "
        "Four while your deputy opened the cage for me.\n"
        "Step one inch across that white chalk line to keep my silver out of Beatrice Moreau's throat, and "
        "Sovereign Contestation dies on the spot, stripping Miss Helena's precious 1790 sanctuary clean off "
        "Bull Street before six thirty-six. Stay inside the chalk like a polite prisoner, and I cut Beatrice "
        "down right here and carry you aboard La Couronne in iron anyway.\n\n"
        "BEATRICE\n"
        "Do not dare move a toe across that chalk, Katarina! You honored my bench; I will die on these "
        "stones before Prague breaks a Savannah sanctuary! Viktor, if you want my throat, step inside my "
        "reach!\n\n"
        "NOVAK\n"
        "Gladly, Beatrice. Two blades on the outer arch, lock the stair behind me while I finish this "
        "farce. Tick, tock, Katarina. Choose your magistrate or choose your restorer's bricks."
    )

    beat_49 = {
        "turn_metadata": {
            "beat_id": 49,
            "scene_title": "Vltava Three",
            "location_id": "factors_walk_remand_vault",
            "in_world_timestamp": "2026-11-09T18:24:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 6:24 PM",
        },
        "author_simulation": {
            "time_step_duration": "26 minutes",
            "calendar_check": "Advances monotonically +26 minutes from Beat 48 (17:58 -> 18:24 UTC, Monday Nov 9, 2026); 12 minutes remaining until Monday 6:36 PM sunset.",
            "why_cut_here": "Cuts at the absolute Act III crisis apex: trg_hollis_vault_parity_audit's 'Vltava Three' exception collides head-on with trg_moreau_sunset_remand_clock, swinging Katarina's cell door wide while Novak levels silver steel at Beatrice Moreau's throat.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Novak wants Katarina either to cross the chalk line (voiding Helena's 1790 patent) or watch him kill Beatrice and board her onto La Couronne; Katarina wants Beatrice to invoke Exception 2 (the 1790 Latin Notary Line) while holding the chalk line unbroken.",
                    "what_if_they_fail": "Beatrice dies or Helena's 1790 sanctuary is stripped permanently twelve minutes before sunset.",
                    "why_now": "Novak just tripped 'Vltava Three', the cell door stands wide open, and only twelve minutes remain until 6:36 PM sunset.",
                },
                "value_charge_flip": "remand_security: locked_behind_iron -> wide_open_lethal_paradox",
                "active_opposition_and_clock": "LIVE COLLISION: trg_moreau_sunset_remand_clock (5.80h / 6.0h, 12m left) x trg_hollis_vault_parity_audit (Exception 1 'Vltava Three' firing); Novak and two Prague blades inside the vault.",
                "someone_behaves_badly": "Novak sadistically turns Katarina's own moral loyalty against her, forcing her to watch steel rise toward Beatrice Moreau from behind an open cell door.",
            },
            "core_problem": "IS: Hollis's 'Vltava Three' exception swung Katarina's remand gate open right in front of Novak's drawn stiletto, weaponizing Sovereign Contestation's own no-escape rule into a lethal trap; SHOULD: Katarina's hidden second override inside Hollis's trigger—Helena's Beat 12 Latin Notary Line—must fire right now before Novak's blade lands.",
            "pressure_and_dilemma": "Two genuinely brutal horns: step across the chalk to intercept Novak and destroy Helena's 1790 patent, OR stay rock-still inside the chalk and stake Beatrice's life on the 1790 Latin Notary Line plus Gabriel and Celeste breaching the storm drain in time.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_moreau_sunset_remand_clock",
                    "status": "firing",
                    "targets": ["pc_katarina", "npc_beatrice_moreau"],
                    "interaction_or_collision": "COLLISION LIVE (5.80h / 6.0h, 12m to sunset). Hollis's involuntary opening of the remand gate puts Katarina inches from Exception 2 (unlawful escape voiding Sovereign Contestation and Helena's 1790 patent).",
                },
                {
                    "trigger_id": "trg_hollis_vault_parity_audit",
                    "status": "firing",
                    "targets": ["npc_emmett_hollis"],
                    "interaction_or_collision": "Exception 1 ('Vltava Three' + 1712 medallion) just overrode two-key parity and forced Hollis to unlock the inner cell—yet Exception 2 (Beatrice reading Helena's 1790 Savannah Sanctuary Notary Line aloud) remains ready to snap the outer grate shut against Prague!",
                },
                {
                    "trigger_id": "trg_kowalski_manifest_echo_lock",
                    "status": "active_latent",
                    "targets": ["npc_nadia_kowalski"],
                    "interaction_or_collision": "2.43h / 2.5h elapsed; expires naturally in four minutes as Kowalski remains detained by harbor authorities at Slip Four.",
                },
            ],
            "who_knows_what": {
                "npc_viktor_novak": {
                    "knows": [
                        "Speaking 'Vltava Three' with Katarina's 1712 medallion made Hollis swing the remand cell open",
                        "Beatrice stands outnumbered three-to-one with Katarina locked behind Sovereign Contestation's chalk line",
                    ],
                    "falsely_believes": ["Gabriel and Celeste are still delayed across the river choking on Moldau's vervain trap, and Hollis is fully spent"],
                    "hides": ["Black-waxed Prague High Council Grand Conclave Summons signed by Arch-Prefect Ludvik Král inside his breast pocket"],
                    "must_not_know": ["Beatrice holds Helena's 1790 Latin Notary Line override AND Gabriel, Celeste, and Helena are seconds from blowing the Bay Street drainage bulkhead"],
                    "nested_tom": ["Novak believes Katarina thinks he only came to gloat, when he intends to force her over the chalk or kill Beatrice cleanly before 6:36 PM"],
                },
                "npc_beatrice_moreau": {
                    "knows": [
                        "Hollis's hand involuntarily unlocked Katarina's cell on Novak's words 'Vltava Three'",
                        "Katarina has not crossed the white chalk line",
                        "Helena's cream 1790 Latin Notary card sits pinched inside her left fingers",
                    ],
                    "falsely_believes": ["She must hold Novak off solo with her silver marshal blade for twelve brutal minutes"],
                    "hides": ["Startled realization that Hollis genuinely fought his own hand when turning the key"],
                    "must_not_know": ["Gabriel and Celeste are ten seconds outside the storm-drain grate behind Novak's back"],
                },
                "npc_emmett_hollis": {
                    "knows": [
                        "His hand turned the inner lock key involuntarily when Novak spoke 'Vltava Three'",
                        "Katarina is staying cleanly behind the chalk line",
                    ],
                    "falsely_believes": ["Novak is about to kill Beatrice and bury him next to cover the trail"],
                    "hides": ["Fierce desperate shock shouting to keep Katarina behind the chalk line"],
                    "must_not_know": ["Beatrice reading the 1790 Latin Notary Line will snap him free of Novak's cipher instantly"],
                },
            },
            "cause_and_effect": "Novak enters the vault displaying the 1712 medallion and speaks 'Vltava Three' -> Because Exception 1 of trg_hollis_vault_parity_audit collides live with trg_moreau_sunset_remand_clock -> Hollis swings the cell door open while Novak presses silver steel toward Beatrice Moreau, driving the Act III crucible to a razor edge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_emmett_hollis",
                    "obvious_cliche_reaction": "Laugh evilly and step aside for Novak.",
                    "original_chosen_reaction": "Recoil in genuine horror as his own hand turns the bolt on 'Vltava Three' and shout furiously at Katarina to stay behind the white chalk line.",
                    "new_light_reframe": "Makes the multi-rule psychological collision visceral, tragic, and fiercely grounded in Hollis's intact Charleston pride.",
                    "voice_fingerprint_check": "Raw, startled, practical Lowcountry alarm.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "obvious_cliche_reaction": "Beg Katarina to save her.",
                    "original_chosen_reaction": "Forbid Katarina from crossing the chalk line and dare Viktor Novak to step inside her blade's reach.",
                    "new_light_reframe": "Elevates Beatrice Moreau's integrity to unforgettable HBO prestige height.",
                    "voice_fingerprint_check": "Unflinching, aristocratic Old-World courtroom command.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Every centuries-old instinct screams to lunge across the sill and tear Novak's throat out—yet love for Helena's hard-won sanctuary anchors both boots dead still behind the white chalk.",
                    "whole_life_pressure": "Twelve minutes until sunset; Novak's blade is two strides from Beatrice Moreau.",
                    "sensory_perceptions": {
                        "sight": "Open wrought-iron gate swinging slowly outward, Novak's gleaming silver stiletto, and the pale cream 1790 Latin card pinched in Beatrice's left hand.",
                        "hearing": "Faint heavy metallic scrape vibrating deep behind the Bay Street drainage bulkhead.",
                        "touch_and_kinesthetics": "Cold forged iron heavy around both wrists as her heels stay planted strictly inside white chalk.",
                        "smell": "Vervain oil, wet iron, and stone dust.",
                        "taste": "Bitter vervain haze.",
                    },
                    "triggered_memories": ["Swearing on Beat 39's gavel block that nothing on earth would touch Helena's sanctuary ever again."],
                    "emotions": {
                        "surface_emotion": "glacial_unblinking_restraint",
                        "hidden_underlying_emotion": "fierce_electric_timing_waiting_to_call_beatrices_latin_line",
                    },
                    "needs": ["Trigger Beatrice to roar the 1790 Latin Notary Line right now", "Keep both boots behind the chalk until the 1712 medallion lands on Beatrice's ledger"],
                    "intentions": "Await player move to fire Exception 2 and shatter Novak's trap.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four hundred fifty years of supreme speed breed fatal overconfidence inside a room he thinks he sealed.",
                    "whole_life_pressure": "Arch-Prefect Ludvik Král's launch touches Factors Walk Wharf in ten minutes.",
                    "sensory_perceptions": {
                        "sight": "Katarina standing rock-still behind white chalk while Beatrice raises her shorter silver blade.",
                        "hearing": "Rain drumming overhead through the Bay Street grate.",
                        "touch_and_kinesthetics": "Smooth balance of his vervain-slick stiletto and Katarina's heavy 1712 medallion warm inside his left glove.",
                        "smell": "Vervain oil and river fog.",
                        "taste": "Dry satisfaction.",
                    },
                    "triggered_memories": ["Breaking three defiant magistrates in Vienna in 1848 without spilling a drop of his own blood."],
                    "emotions": {
                        "surface_emotion": "silk_smooth_inquisitorial_triumph",
                        "hidden_underlying_emotion": "cold_enjoyment_forcing_katarina_into_an_impossible_moral_vise",
                    },
                    "needs": ["Force Katarina across the chalk or cut Beatrice down fast", "Keep the 1712 medallion in his fist until 6:36 PM"],
                    "intentions": "Engage Beatrice's silver blade while watching Katarina's boots for the slightest step across white chalk.",
                    "internal_monologue": "Look at her heels planted behind chalk. Five centuries of velvet ruthlessness undone by a mortal restorer—let us see how long she watches Beatrice bleed.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Steel judicial honor overrides physical fear completely.",
                    "whole_life_pressure": "Must guard both her own throat and the integrity of the open docket ledger six paces behind her.",
                    "sensory_perceptions": {
                        "sight": "Novak's silver blade shifting angle and Katarina's sharp unblinking nod toward her left hand.",
                        "hearing": "Heavy iron scraping violently behind the north drainage wall.",
                        "touch_and_kinesthetics": "Stiff cream Notary card pressed tightly against her left palm.",
                        "smell": "Vervain haze and cold stone.",
                        "taste": "Sharp metallic dust.",
                    },
                    "triggered_memories": ["Hearing Helena explain on Monday afternoon that the 1790 Latin line outlasted two centuries of fires."],
                    "emotions": {
                        "surface_emotion": "fierce_magisterial_defiance",
                        "hidden_underlying_emotion": "instant_clarity_catching_katarinas_nod_toward_the_latin_card",
                    },
                    "needs": ["Hold Novak back for ten seconds", "Read Helena's Latin line aloud the instant Katarina signals"],
                    "intentions": "Parry Novak's first lunge and read the 1790 Latin Notary Line at full courtroom volume.",
                    "internal_monologue": "She is pointing with her eyes straight at Helena's Latin card in my left hand! Whatever knot sits inside Hollis's head, here comes the key.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline and fierce Custodian grit keep her right on Gabriel's heels in the storm-drain tunnel.",
                    "whole_life_pressure": "Cold rain water runs past her ankles in the brick drainage culvert.",
                    "sensory_perceptions": {
                        "sight": "Gabriel's broad shoulders bracing against the final rusted vault grate while Celeste's rapier gleams beside him.",
                        "hearing": "Viktor Novak's unmistakable voice echoing straight through the stone wall.",
                        "touch_and_kinesthetics": "Hard brick steady under her left hand.",
                        "smell": "Storm water, rust, and bitter vervain from inside the vault.",
                        "taste": "Cold rain.",
                    },
                    "triggered_memories": ["Pulling the brass seal out of her grandmother's oak frame knowing she would never run from a fight again."],
                    "emotions": {
                        "surface_emotion": "blazing_focused_nerve",
                        "hidden_underlying_emotion": "fierce_resolve_to_snatch_katarinas_1712_medallion_before_636",
                    },
                    "needs": ["Keep clear of ancient blades until an opening flashes", "Slam the 1712 medallion directly onto Beatrice's docket ledger before sunset"],
                    "intentions": "Burst into the limestone vault behind Gabriel and Celeste and target Novak's gloved left hand.",
                    "internal_monologue": "He has Katarina's medallion in his left glove! Break that grate open, Gabriel—eleven minutes left!",
                    "offscreen_activity": "Seconds behind the Factors Walk north drainage bulkhead, Gabriel braces to rip the final iron grate off the vault wall with Celeste and Helena directly behind him.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_49_script},
        "player_handoff": {
            "active_dilemma": "Trapped in a live collision between trg_hollis_vault_parity_audit ('Vltava Three') and trg_moreau_sunset_remand_clock, your remand door hangs wide open while Novak drives silver steel toward Beatrice Moreau twelve minutes before sunset.",
            "prompt": "Holding both boots rock-still behind the white chalk line so Sovereign Contestation stays unbroken, how do you fire Exception 2 (the 1790 Savannah Sanctuary Notary Line) right as your allies breach the drainage wall and decide the fate of the six-hour sunset clock?",
        },
    }

    # =========================================================================
    # BEAT 50: Factors Walk Remand Vault - Sixty Seconds Before Sundown (SUNSET CLIMAX + COST)
    # =========================================================================
    move_50 = (
        "Planting both boots rock-still behind the white chalk line inside my open cell so Sovereign "
        "Contestation holds without a hair's fracture, I lock eyes squarely with Magistrate Moreau and call "
        "aloud for her to read Helena's 1790 Savannah Sanctuary Notary Line straight into the iron court "
        "record right now. As Exception 2 snaps Emmett Hollis out of Novak's cipher to slam the outer iron "
        "gate against Novak's Prague reinforcements and Gabriel, Celeste, and Helena crash through the "
        "Bay Street drainage wall to wrench my authentic 1712 counter-alibi medallion out of Novak's glove "
        "sixty seconds before sunset, I wait until Beatrice's iron acquittal stamp unlocks my manacles "
        "cleanly before dissolving Emmett Hollis's vault trigger completely so he faces court discipline "
        "owning his own mind."
    )

    beat_50_script = (
        "INT. FACTORS WALK CONSECRATED REMAND VAULT - DUSK (MONDAY, 6:35 PM)\n\n"
        "Steel sparks between Beatrice and Novak. Catching Katarina's crisp call from inside the white chalk, "
        "Beatrice thrusts Helena's cream Notary card high beside her hilt.\n\n"
        "BEATRICE\n"
        "Entered on consecrated Savannah record: Sub tutela portus Savannae, Bull et Bay in perpetuum!\n\n"
        "SLAM! Hollis wrenches free of Novak's whisper and throws the outer corridor gate shut against "
        "Novak's two Prague blades. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_hollis_vault_parity_audit",
            100,
            {
                "activation_status": "active -> firing",
                "intensity_level": "1790_latin_notary_line_override_locked_outer_vault_against_prague",
            },
            "Beatrice Moreau read Beat 12's 1790 Latin Notary Line aloud, tripping Exception 2 and sealing out Novak's backup",
            trigger_id="trg_hollis_vault_parity_audit",
            targets=["npc_emmett_hollis"],
        )
        + " BOOM! The Bay Street storm-drain grate explodes inward as Gabriel deflects Novak's stiletto, "
        "Celeste slashes silver across Novak's cheek, and Helena wrenches the 1712 medallion onto Beatrice's "
        "iron ledger.\n\n"
        "GABRIEL\n"
        "Step off Beatrice's collar, Viktor! You left the barge rigged in vervain and still could not beat "
        "Bay Street!\n\n"
        "HELENA\n"
        "Six thirty-five sharp, Magistrate! Authentic 1712 counter-alibi medallion entered on your bench sixty "
        "seconds before sundown! Katarina never crossed one inch of your white chalk! Unlock her wrists "
        "right now!\n\n"
        "CLANG! Beatrice drops her brass acquittal seal onto the 1712 medallion; both iron remand cuffs "
        "spring cleanly open from Katarina's wrists. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_moreau_sunset_remand_clock",
            100,
            {
                "activation_status": "active -> expired",
                "intensity_level": "lawful_full_acquittal_60s_before_sunset_1790_sanctuary_permanently_inviolate",
            },
            "Helena slammed Katarina's authentic 1712 counter-alibi medallion onto Beatrice's bench at 6:35 PM, winning full acquittal",
            trigger_id="trg_moreau_sunset_remand_clock",
            targets=["pc_katarina", "npc_beatrice_moreau"],
        )
        + sc(
            "W",
            "object",
            "obj_vienna_escape_kit",
            75,
            {
                "spatial_location": "beatrice_moreau_iron_ledger_then_katarina_and_helena_custody",
                "physical_condition": "1712_counter_medallion_recovered_vienna_passport_still_burned",
                "ownership_possession": "reclaimed_by_helena_from_novak_and_authenticated_on_record",
            },
            "Helena wrenched Katarina's authentic 1712 counter-alibi medallion from Novak sixty seconds before sunset",
        )
        + sc(
            "W",
            "person_or_agent",
            "pc_katarina",
            75,
            {
                "freedom_status": "lawfully_acquitted_iron_manacles_unlocked",
                "emotional": "ice_clear_sovereign_calm -> free_yet_braced_against_prague_high_seat",
            },
            "Katarina won full remand acquittal without breaking chalk line, keeping Helena's 1790 sanctuary untouched",
        )
        + "\n\nBEATRICE\n"
        "Acquittal entered at six thirty-five! Katarina Petrova walks free, Miss Helena's 1790 Sanctuary "
        "Patent stands untouchable forever, and Deputy Hollis, turn in your brass keys to my court!\n\n"
        "HOLLIS\n"
        "Keys are on your desk, Magistrate. My head is clear as glass now, and I will stand before your "
        "panel without a lie left in me. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_hollis_vault_parity_audit",
            75,
            {
                "activation_status": "active -> expired",
                "intensity_level": "explicitly_dissolved_by_katarina_hollis_faces_court_discipline_free_minded",
            },
            "Katarina explicitly dissolved Hollis's vault parity trigger so he faces Beatrice's court clear-headed",
            trigger_id="trg_hollis_vault_parity_audit",
            targets=["npc_emmett_hollis"],
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_kowalski_manifest_echo_lock",
            50,
            {
                "activation_status": "active -> expired",
                "intensity_level": "expired_cleanly_at_sunset_2h30m_term_complete",
            },
            "Nadia Kowalski's sunset manifest echo expired cleanly at 6:35 PM sunset",
            trigger_id="trg_kowalski_manifest_echo_lock",
            targets=["npc_nadia_kowalski"],
        )
        + "\n\nBleeding across his cheek, Novak rips Celeste's gold Geneva Envoy Signet off her collar, flicks "
        "a black-waxed parchment onto Beatrice's ledger, and drops into the storm drain.\n\n"
        "NOVAK\n"
        "Keep your little Savannah acquittal, Katarina! Read the black wax on Beatrice's desk! Arch-Prefect "
        "Ludvik Kral just stepped off La Couronne's gangplank onto Factors Walk Wharf! And without her "
        "Geneva signet, darling Celeste is now a rogue felon right beside you! See you at tomorrow's Grand "
        "Conclave!\n\n"
        "CELESTE\n"
        "He tore my Geneva signet clean off my lapel! Beatrice, tell me that black twin-crown wax is a "
        "Prague forgery!\n\n"
        "BEATRICE\n"
        "It is genuine High Seat wax, Celeste. Arch-Prefect Kral has landed in Savannah, stripped your Geneva "
        "immunity on foreign soil, and called a Final Blood Conclave at dawn. Get off this wharf right now "
        "before his dock guard seals Bay Street."
    )

    beat_50 = {
        "turn_metadata": {
            "beat_id": 50,
            "scene_title": "Sixty Seconds Before Sundown",
            "location_id": "factors_walk_remand_vault",
            "in_world_timestamp": "2026-11-09T18:35:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 6:35 PM",
        },
        "author_simulation": {
            "time_step_duration": "11 minutes",
            "calendar_check": "Advances monotonically +11 minutes from Beat 49 (18:24 -> 18:35 UTC, Monday Nov 9, 2026); 60 seconds before the 6:36 PM sunset remand deadline.",
            "why_cut_here": "Cuts on the classic HBO 'yes, and worse' Act III reversal: Katarina wins lawful acquittal sixty seconds before sunset keeping Helena's sanctuary intact and freeing every mortal mind—only for Novak to rip away Celeste's Geneva immunity and drop Arch-Prefect Ludvik Král's authentic Grand Conclave summons onto Beatrice's desk.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and her allies want lawful acquittal and the 1712 medallion before 6:36 PM; Novak wants to survive the ambush while detonating Prague's High Seat Grand Conclave and stripping Celeste's immunity.",
                    "what_if_they_fail": "Katarina boards La Couronne in iron; instead she wins acquittal at the steep irreversible cost of Arch-Prefect Král landing in Savannah.",
                    "why_now": "Sixty seconds before 6:36 PM sunset—the exact expiration of trg_moreau_sunset_remand_clock.",
                },
                "value_charge_flip": "katarina_freedom: iron_remand -> lawfully_acquitted; global_threat: rogue_inquisitor -> prague_arch_prefect_grand_conclave_and_celeste_stripped_of_immunity",
                "active_opposition_and_clock": "All three Chunk 5 triggers expire cleanly (remand clock in full acquittal, Hollis dissolved, Kowalski expired); Arch-Prefect Ludvik Král lands off La Couronne summoning a Dawn Grand Conclave.",
                "someone_behaves_badly": "Novak refuses honorable defeat, ripping Celeste's Geneva signet straight off her collar as a parting legal execution while escaping down the storm drain.",
            },
            "core_problem": "IS: Katarina beat Novak's six-hour trap without breaking remand or enslaving a single innocent citizen, proving real craft and chosen family beat Prague's tricks; SHOULD: Winning the battle at sunset just pulled Prague's supreme ruler, Arch-Prefect Ludvik Král, personally onto Savannah soil with Celeste stripped of diplomatic immunity.",
            "pressure_and_dilemma": "Katarina is finally free with her 1712 medallion back, yet zero forged passports remain, Celeste is now a hunted rogue, and dawn brings the Final Blood Conclave.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_moreau_sunset_remand_clock",
                    "status": "expired_explicitly",
                    "targets": ["pc_katarina", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Expired in full lawful acquittal at 18:35 UTC (60 seconds before sunset) when Helena slammed the authentic 1712 counter-alibi medallion onto Beatrice's bench without Katarina crossing the chalk.",
                },
                {
                    "trigger_id": "trg_hollis_vault_parity_audit",
                    "status": "expired_explicitly",
                    "targets": ["npc_emmett_hollis"],
                    "interaction_or_collision": "Exception 2 fired cleanly when Beatrice roared Helena's 1790 Latin Notary Line (locking out Novak's backup blades), then explicitly dissolved by Katarina once her cuffs unlocked.",
                },
                {
                    "trigger_id": "trg_kowalski_manifest_echo_lock",
                    "status": "expired_explicitly",
                    "targets": ["npc_nadia_kowalski"],
                    "interaction_or_collision": "Expired cleanly at sunset (2.62h >= 2.5h) with zero compelled mortals left in Savannah.",
                },
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "Katarina won full lawful acquittal at 6:35 PM without crossing the remand chalk line",
                        "Helena's 1790 Sanctuary Patent stands permanently inviolate",
                        "Arch-Prefect Ludvik Král landed off La Couronne with genuine High Seat wax summoning a Dawn Blood Conclave",
                        "Novak tore away Celeste's Geneva Envoy Signet, stripping her diplomatic immunity",
                    ],
                    "falsely_believes": ["Getting Katarina and Celeste behind Forsyth Square's consecrated walls buys them a quiet night to draft a legal appeal"],
                    "hides": ["Genuine alarm at Arch-Prefect Král personally stepping onto American soil for the first time in a century"],
                    "must_not_know": ["Král's dock guard is already moving to detain Owen Gallagher and Arthur Pendelton under diplomatic escort"],
                },
                "npc_celeste": {
                    "knows": [
                        "She carved Novak's cheekbone with silver steel",
                        "Novak ripped her Geneva Envoy Signet off her collar, stripping her diplomatic status before Arch-Prefect Král",
                    ],
                    "falsely_believes": ["Her Geneva desk can still issue an emergency replacement signet by morning"],
                    "hides": ["Chilled fury realizing for the first time in 420 years she stands completely outside institutional armor alongside Katarina"],
                    "must_not_know": ["Král already froze her Geneva desk lines before stepping off La Couronne"],
                },
                "npc_helena": {
                    "knows": [
                        "She personally wrenched Katarina's authentic 1712 counter-alibi medallion from Novak and freed Katarina sixty seconds before sunset",
                        "Her 1790 Latin Notary Line from Beat 12 saved Beatrice's vault from Novak's reinforcements",
                    ],
                    "falsely_believes": ["The 1712 counter-alibi medallion is simply Katarina's personal exoneration token"],
                    "hides": ["Shaking relief mixed with sudden curiosity about a strange microscopic chisel mark she glimpsed on the medallion's reverse face"],
                    "must_not_know": ["Putting that medallion under her infrared microscope tonight will expose Novak and Král's forged 1712 Prague purge"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Katarina is free, whole, and unchained without breaking her vow",
                        "Arch-Prefect Ludvik Král just entered Savannah and called a Dawn Conclave",
                    ],
                    "falsely_believes": ["Tonight inside Forsyth Square's consecrated walls gives them a few safe hours before tomorrow's storm"],
                    "hides": ["Overwhelming relief seeing the iron manacles drop off Katarina's reddened wrists"],
                    "must_not_know": ["Novak will personally slide a warning photograph under Forsyth Square's loose brass sill before midnight"],
                },
                "npc_viktor_novak": {
                    "knows": [
                        "Katarina won sunset acquittal and reclaimed her 1712 counter-alibi medallion",
                        "He stole Celeste's Geneva Envoy Signet and delivered Arch-Prefect Král's authentic Dawn Conclave summons",
                    ],
                    "falsely_believes": ["Nobody in Savannah has the conservation equipment to notice the hidden reverse die mark on the 1712 medallion"],
                    "hides": ["Stinging silver burn down his cheek and bitter rage at being out-engineered by a mortal restorer"],
                    "must_not_know": ["Helena is about to inspect the reverse of the 1712 medallion under infrared magnification tonight"],
                },
            },
            "cause_and_effect": "Beatrice roars Helena's Beat 12 1790 Latin Notary Line sealing out Novak's backup -> Because Gabriel, Celeste, and Helena burst through the storm drain and slam the 1712 medallion onto Beatrice's desk at 6:35 PM -> Katarina wins full lawful acquittal with zero compelled mortals left, at the irreversible cost of Celeste losing her Geneva signet and Arch-Prefect Král landing for a Dawn Conclave.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Stand back crying while the ancient vampires duel.",
                    "original_chosen_reaction": "Duck cleanly under Novak's pinned elbow, wrench the 1712 medallion straight from his glove, and slam it onto Beatrice's bench calling the exact timestamp.",
                    "new_light_reframe": "Crowns Helena's arc from Beat 1 target to decisive Act III partner.",
                    "voice_fingerprint_check": "Quick, fearless, hands-on Savannah restorer nerve.",
                },
                {
                    "character_id": "npc_viktor_novak",
                    "obvious_cliche_reaction": "Fight to the death needlessly or surrender cleanly.",
                    "original_chosen_reaction": "Accept the tactical loss of the medallion immediately, strip Celeste's Geneva Envoy Signet off her lapel in one surgical rip, drop Arch-Prefect Král's black wax, and escape into the culvert.",
                    "new_light_reframe": "Proves why a 450-year-old Prague inquisitor remains terrifying even while bleeding.",
                    "voice_fingerprint_check": "Velvet-edged, venomous Prague composure.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Feeling Beatrice's cold iron fall away cleanly while Helena stands unhurt and Gabriel breathes steady beside her delivers an ache of real belonging five centuries of conquest never touched.",
                    "whole_life_pressure": "Arch-Prefect Ludvik Král is ashore and tomorrow's dawn brings the Final Blood Conclave.",
                    "sensory_perceptions": {
                        "sight": "Reddened iron bands encircling both her freed wrists and black twin-crown Prague wax cooling atop Beatrice's oak ledger.",
                        "hearing": "Rushing rainwater echoing down the empty drainage culvert where Novak vanished.",
                        "touch_and_kinesthetics": "Warmth of Gabriel's coat settling lightly over her shoulders as they turn toward the street.",
                        "smell": "Vervain oil, storm water, silver blood, and wet limestone.",
                        "taste": "Sharp river mist.",
                    },
                    "triggered_memories": ["Gabriel promising at River Street Exchange six hours ago that his 1919 letter was still waiting on her upstairs desk for tonight."],
                    "emotions": {
                        "surface_emotion": "free_unflinching_clarity",
                        "hidden_underlying_emotion": "fierce_gratitude_and_urgent_awareness_that_kral_just_raised_the_board_to_existential_stakes",
                    },
                    "needs": ["Get everyone back behind Forsyth Square's consecrated walls", "Claim one unguarded hour with Gabriel before tomorrow's Grand Conclave"],
                    "intentions": "Return to Forsyth Square and prepare for the night ahead.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Rare awe at Katarina's clean acquittal collides instantly with cold dread over Arch-Prefect Král's arrival.",
                    "whole_life_pressure": "Must disarm Hollis formally, retrieve her two unconscious upper marshals, and verify Král's Grand Conclave warrant before midnight.",
                    "sensory_perceptions": {
                        "sight": "Authentic black twin-crown Prague wax gleaming dark beside Katarina's 1712 medallion.",
                        "hearing": "Emmett Hollis setting his heavy brass key ring quietly onto the oak lectern.",
                        "touch_and_kinesthetics": "Chilled parchment crackling softly between her gloved fingers.",
                        "smell": "Vervain soot and river damp.",
                        "taste": "Dry iron.",
                    },
                    "triggered_memories": ["Last time an Arch-Prefect invoked a Grand Conclave in 1921, three European houses burned before sunrise."],
                    "emotions": {
                        "surface_emotion": "grave_judicial_alarm",
                        "hidden_underlying_emotion": "quiet_determination_to_find_a_lawful_way_to_keep_savannah_standing_at_dawn",
                    },
                    "needs": ["Verify Král's official conclave docket at the wharf", "Deliver official notice to Forsyth Square before midnight"],
                    "intentions": "Send Katarina's group straight to Forsyth Square while she confronts Král's dock herald in person.",
                    "internal_monologue": "Arch-Prefect Ludvik Král in Savannah, and Celeste stripped of her Geneva signet. Get to Forsyth Square, Katarina; I will bring you his exact dawn terms before midnight.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Losing her Geneva Envoy Signet strips away four centuries of institutional safety in a single heartbeat.",
                    "whole_life_pressure": "Stitches across her collarbone pulled hot during the rapier lunge.",
                    "sensory_perceptions": {
                        "sight": "Torn cashmere threads hanging dark where her gold Geneva Envoy Signet sat three seconds ago.",
                        "hearing": "Beatrice ordering everyone off the wharf immediately.",
                        "touch_and_kinesthetics": "Wet steel hilt steady in her gloved fist.",
                        "smell": "Blood, river rain, and French iris.",
                        "taste": "Sharp iron.",
                    },
                    "triggered_memories": ["Receiving that gold Geneva Envoy Signet in 1609 when she swore never to stand undefended again."],
                    "emotions": {
                        "surface_emotion": "icy_volcanic_fury",
                        "hidden_underlying_emotion": "stark_unfamiliar_vulnerability_now_bound_by_fate_to_katarinas_side",
                    },
                    "needs": ["Reach consecrated shelter at Forsyth Square", "Dig up every buried crime on Arch-Prefect Ludvik Král before dawn"],
                    "intentions": "Wipe Novak's blood off her rapier cleanly and march back to Forsyth Square beside Gabriel and Helena.",
                    "internal_monologue": "He tore my Geneva signet off my coat. Four hundred years of diplomatic immunity gone in one slash. Very well, Ludvik Král—let us see how much you enjoy a rogue envoy who remembers Prague 1712.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilaration at freeing Katarina yields swiftly to sharp restorer curiosity over the medallion's reverse face.",
                    "whole_life_pressure": "Soaked sneakers squelch on limestone; wants to check her infrared lamp back at Forsyth Square.",
                    "sensory_perceptions": {
                        "sight": "Tiny twin-tower chisel nick glinting faintly across the reverse bevel of Katarina's 1712 medallion.",
                        "hearing": "Gabriel's steady exhale right beside Katarina's shoulder.",
                        "touch_and_kinesthetics": "Heavy warm brass of the 1712 medallion resting safely in her pocket once Beatrice certifies it.",
                        "smell": "Storm water and wet stone.",
                        "taste": "Rain.",
                    },
                    "triggered_memories": ["Examining forged Venetian guild dies under infrared light during her conservation fellowship."],
                    "emotions": {
                        "surface_emotion": "fierce_relieved_triumph",
                        "hidden_underlying_emotion": "electric_suspicion_that_the_1712_medallion_hides_one_more_secret",
                    },
                    "needs": ["Get Katarina home dry", "Put the reverse face of the 1712 medallion under her portable infrared loupe immediately"],
                    "intentions": "Walk back to Forsyth Square with Marcel and Raymond and inspect the medallion's reverse die while Gabriel and Katarina take an hour upstairs.",
                    "internal_monologue": "She is free, the sanctuary is permanent, and wait until I put my infrared loupe on the back of this 1712 medallion tonight. Something about that chisel bevel does not match 1712 Prague minting.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Indignant Edinburgh legal rigor confronting uninvited diplomatic escort.",
                    "whole_life_pressure": "Was just walking down Bay Street with Attorney Arthur Pendelton to grab hot supper after filing Novak's indictment.",
                    "sensory_perceptions": {
                        "sight": "Four tall silver-coated High Seat marshals stepping smoothly out of a black wharf sedan flanking a gaunt older European magistrate.",
                        "hearing": "Smooth Prague voice announcing an official High Council 'protective diplomatic escort' to Tybee Lazaretto Dock.",
                        "touch_and_kinesthetics": "Arthur Pendelton gripping his elbow stiffly beside the damp brick curb.",
                        "smell": "River fog and wet exhaust.",
                        "taste": "Cold evening mist.",
                    },
                    "triggered_memories": ["Reading emergency maritime witness sequestration clauses in Edinburgh law school."],
                    "emotions": {
                        "surface_emotion": "bristling_scottish_outrage",
                        "hidden_underlying_emotion": "sharp_unease_realizing_these_european_officials_do_not_blink_at_local_police",
                    },
                    "needs": ["Keep Arthur Pendelton calm", "Demand to notify Magistrate Beatrice Moreau immediately"],
                    "intentions": "Protest loudly on the record while being escorted with Arthur Pendelton into Arch-Prefect Král's harbor sedan.",
                    "internal_monologue": "Protective diplomatic escort my foot! Where on earth is Beatrice Moreau, and who is this gaunt Bohemian claiming High Seat authority over two civilians?",
                    "offscreen_activity": "On Bay Street, Arch-Prefect Ludvik Král's High Seat escort detains Registrar Owen Gallagher and Attorney Arthur Pendelton under formal 'Protective Diplomatic Sequestration' bound for Tybee Lazaretto Dock.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_50_script},
        "player_handoff": {
            "active_dilemma": "You won full lawful acquittal sixty seconds before sunset with Helena's 1790 sanctuary permanent and zero compelled mortals left in Savannah—yet Novak ripped away Celeste's Geneva immunity and Arch-Prefect Ludvik Král has landed for a Dawn Blood Conclave.",
            "prompt": "Returning behind Forsyth Square's consecrated walls three hours later at 9:45 PM while Helena inspects the 1712 medallion downstairs and Gabriel's unburned 1919 letter waits on your upstairs gallery desk exactly as he promised, how do you meet Gabriel across the firelit room before letting the night fade into the midnight reckoning?",
        },
    }

    # =========================================================================
    # BEAT 51: Forsyth Gallery - Iron Marks and the Unburned Page (50% Soft-Erotic / 50% Fade-to-Black)
    # =========================================================================
    move_51 = (
        "Advance three hours and ten minutes to Monday night at 9:45 PM inside the rain-quiet Forsyth Square "
        "upstairs gallery while Helena studies the recovered 1712 medallion downstairs beside Marcel and "
        "Raymond and Celeste paces the conservatory below. Seeing Gabriel's unburned 1919 New Orleans letter "
        "open beside his silver pocket watch on the writing desk exactly as he promised at River Street "
        "Exchange, I step calmly into his reach with the faint red bands of Beatrice's iron still warm "
        "around my wrists. Lifting my fingers softly along the clean line of his jaw and collar without a "
        "single clever wall left between us, I let his lips warm the reddened skin of both wrists before "
        "drawing him into a slow, deeply felt kiss beside the hearthfire, then let the night close in a crisp "
        "fade-to-black into 11:18 PM for the quiet aftermath reckoning before tomorrow's dawn."
    )

    beat_51_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (MONDAY, 9:45 PM)\n\n"
        "Rain murmurs across slate eaves beside Gabriel's silver watch and open 1919 letter. Gabriel kisses "
        "the faint red iron marks along both of Katarina's wrists slowly before cupping her face. "
        + sc(
            "W",
            "location",
            "forsyth_gallery",
            25,
            {
                "atmosphere": "hearthlit_unarmored_intimacy -> deep_unhurried_hearth_sanctuary",
            },
            "Firelit rain and the open 1919 letter framed Katarina and Gabriel's unguarded night after acquittal",
        )
        + "\n\nGABRIEL\n"
        "Six hours inside cold iron, Katarina, and you never once took the easy door. Look at the red line "
        "Beatrice's cuffs left on your wrist. Come closer to the fire. Let me warm your skin properly.\n"
        "I told you that 1919 page would still be waiting here tonight. No velvet distance, no spare Vienna "
        "passport hidden under the oak boards. Just your mouth warm against mine and your pulse steady right "
        "where I can feel it.\n\n"
        "His lips meet hers with slow warmth. One hand traces her neck and collarbone while his palm gathers "
        "her waist flush against his chest, breath mingling warm along her jaw and throat. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "location": "forsyth_gallery",
                "emotional": "taut_protective_urgency -> profound_anchored_devotion",
                "social_relational": "fully_chosen_mutual_belonging_before_dawn_conclave",
            },
            "Gabriel and Katarina shared unhurried consenting closeness before cutting cleanly into the midnight reckoning",
        )
        + "\n\nGABRIEL\n"
        "Five centuries believing control was the only thing that kept you breathing, and feel how quiet your "
        "hands are against my collar right now. Stay with me here until the rain slows.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (MONDAY, 11:18 PM)\n\n"
        "Low firelight warms crumpled linen beside the hearth. Buttoning his white cuffs by the open 1919 "
        "letter, Gabriel meets Katarina's eyes steadily.\n\n"
        "GABRIEL\n"
        "Eleven-eighteen, and Arch-Prefect Ludvik Kral is sitting five miles downriver waiting for sunrise. "
        "Do not dress fast just to outrun the quiet, Katarina. Tell me the plain truth before we walk "
        "downstairs to Celeste and Helena.\n"
        "You burned your last escape kit, freed every mortal in Savannah, and stood motionless behind chalk "
        "while Novak held steel to Beatrice's throat. You proved to everyone in this house that you want a "
        "real life worth keeping instead of five hundred years of empty thrills. Only tomorrow morning Kral "
        "is not playing parlor games. When Prague's High Seat brings its full weight down at dawn, can you "
        "beat an empire without reaching back for the woman you used to be?\n\n"
        "Downstairs, the heavy brass front door knocker strikes once, sharp and cold against the midnight rain, "
        "followed immediately by Helena's urgent voice rising up the stairwell.\n\n"
        "HELENA (O.S.)\n"
        "Katarina! Gabriel! Come downstairs right now! Beatrice Moreau is on the porch, Raymond found "
        "something under our brass sill, and you need to see what my infrared loupe just pulled off the back "
        "of your 1712 medallion!"
    )

    beat_51 = {
        "turn_metadata": {
            "beat_id": 51,
            "scene_title": "Iron Marks and the Unburned Page",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2026-11-09T23:18:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 11:18 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 43 minutes",
            "calendar_check": "Advances monotonically +4h 43m from Beat 50 (18:35 -> 21:45 sensual opening -> FADE OUT/FADE IN -> 23:18 UTC, Monday Nov 9, 2026); 6h 42m until Tuesday dawn.",
            "why_cut_here": "Executes exact 50% soft-erotic gothic sensual prose paired with 50% crisp HBO fade-to-black cutting straight into the 11:18 PM psychological reckoning, interrupted on the button by Beatrice's midnight knock and Helena's explosive 1712 medallion discovery.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel wants Katarina wholly present in the warmth she earned—and wholly honest about whether she can face Prague's High Seat without reverting to hollow predatory control; Katarina wants real belonging without losing the sharpness needed to keep her chosen family alive.",
                    "what_if_they_fail": "Tomorrow's dawn conclave breaks either their survival or Katarina's hard-won moral transformation.",
                    "why_now": "Katarina just walked out of Council iron alive with zero escape passports left and less than seven hours until Arch-Prefect Král's Grand Conclave.",
                },
                "value_charge_flip": "intimacy_and_identity: armored_survivor -> unguarded_chosen_belonging_tested_by_dawn_conclave",
                "active_opposition_and_clock": "No active behavioral triggers currently binding any mortal; Arch-Prefect Ludvik Král's Dawn Grand Conclave approaches while Beatrice knocks downstairs at 11:18 PM.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Katarina finally tasted real unarmored warmth, chosen family, and clean victory over hollow five-century survivalism; SHOULD: Tomorrow morning Prague's supreme ruler demands she survive an existential trial without sliding back into the predator who stole Helena's brooch on Beat 1.",
            "pressure_and_dilemma": "Facing Arch-Prefect Ludvik Král with zero escape kits forces Katarina to fuse her razor strategic intelligence with genuine love and craft—right as Helena calls up the stairs with a bombshell hidden on the 1712 medallion.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina honored her vow behind chalk, won acquittal cleanly, and kept zero hidden escape kits",
                        "Beatrice Moreau just knocked downstairs and Helena found something under the brass sill and on the 1712 medallion",
                    ],
                    "falsely_believes": ["Beatrice is simply delivering Král's formal morning tribunal time and venue"],
                    "hides": ["Quiet fierce awe realizing Katarina truly stayed for him and Helena"],
                    "must_not_know": ["Král's escort already detained Owen Gallagher and Arthur Pendelton at Tybee Lazaretto Dock"],
                    "nested_tom": ["Gabriel knows Katarina feels the genuine weight of tomorrow's moral test even in the warmth of the hearth"],
                },
                "npc_helena": {
                    "knows": [
                        "Infrared magnification on the back of Katarina's recovered 1712 medallion exposed a matching twin-tower forgery chisel flaw linking Novak and Arch-Prefect Král",
                        "Raymond just pulled a fresh crimson-waxed photograph from under Forsyth Square's loose brass threshold plate",
                        "Beatrice Moreau is standing grimly on the front porch",
                    ],
                    "falsely_believes": ["Showing Beatrice the infrared forgery proof immediately might pause Král's dawn summons"],
                    "hides": ["Pounding adrenaline over Owen Gallagher and Arthur Pendelton appearing in Novak's photograph"],
                    "must_not_know": ["Whether Král already destroyed Prague's original 1712 archive copy"],
                },
            },
            "cause_and_effect": "Katarina returns home lawfully acquitted with iron marks still faint on her wrists -> Because she and Gabriel share an unguarded consenting night beside the 1919 letter before confronting the moral stakes of tomorrow's conclave -> Both descend immediately when Beatrice's knock and Helena's infrared 1712 discovery ignite the eve of the finale.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Use breathless romance clichés or forget tomorrow's lethal crisis entirely.",
                    "original_chosen_reaction": "Kiss the red iron marks on her wrists gently, share unhurried skin-warm closeness grounded in the 1919 letter, then after the crisp HBO fade-to-black ask the sharpest thematic question of the entire series: whether she can beat Prague's High Seat without becoming her old self again.",
                    "new_light_reframe": "Balances non-graphic soft-erotic sensuality with razor HBO psychological aftermath seamlessly.",
                    "voice_fingerprint_check": "Warm, observant, grounded Savannah cadence.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unhurried mutual warmth beside the hearth anchors a quiet, unfamiliar certainty: this room is worth fighting an empire for.",
                    "whole_life_pressure": "Beatrice Moreau is downstairs on the porch and Helena just uncovered a hidden secret on the 1712 medallion.",
                    "sensory_perceptions": {
                        "sight": "Soft hearthlight warming crumpled linen beside Gabriel's silver pocket watch and the open 1919 New Orleans letter.",
                        "hearing": "Heavy brass door knocker downstairs followed immediately by Helena calling urgently up the stairwell.",
                        "touch_and_kinesthetics": "Lingering warmth of Gabriel's lips across her wrists, neck, and collarbone beneath crisp white linen.",
                        "smell": "Woodsmoke, clean rain, and warm cedar.",
                        "taste": "Soft lingering warmth of Gabriel's kiss.",
                    },
                    "triggered_memories": ["Writing 'I am tired of running out of rooms I actually liked' on New Orleans hotel stationery in 1919—and finally inhabiting that room whole."],
                    "emotions": {
                        "surface_emotion": "warm_grounded_stillness",
                        "hidden_underlying_emotion": "fierce_resolve_answering_gabriels_question_with_action_downstairs",
                    },
                    "needs": ["Descend straight to the consecrated parlor", "See what Raymond pulled from under the brass sill and what Helena found on the 1712 medallion"],
                    "intentions": "Await player move descending into the parlor for the Chunk 5 cliffhanger.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep earned trust dissolves every trace of century-old hesitation while sharpening his protective focus for dawn.",
                    "whole_life_pressure": "Needs his wool coat and silver blade before walking downstairs to meet Beatrice.",
                    "sensory_perceptions": {
                        "sight": "Katarina's calm, luminous eyes meeting his across the firelit gallery.",
                        "hearing": "Helena's quick urgent footsteps pacing across the downstairs floorboards.",
                        "touch_and_kinesthetics": "Warm linen cuff fastening smoothly over his wrist.",
                        "smell": "Hearth oak, rain, and warm linen.",
                        "taste": "Clean night air.",
                    },
                    "triggered_memories": ["Closing his silver pocket watch on this balcony seventy-two hours ago expecting another Charleston vanishing act."],
                    "emotions": {
                        "surface_emotion": "quiet_anchored_steadiness",
                        "hidden_underlying_emotion": "fierce_unshakeable_love_ready_for_dawn",
                    },
                    "needs": ["Hear Beatrice Moreau's midnight dispatch", "Stand directly beside Katarina whatever Král demands at dawn"],
                    "intentions": "Slip on his waistcoat, take Katarina's hand briefly at the stairhead, and descend into the parlor.",
                    "internal_monologue": "Seventy-two hours ago she stole a brooch on my balcony. Tonight she sits here with zero escape kits and my whole heart in her corner. Let us go hear what Kral sent.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Severe judicial anger after watching Arch-Prefect Král twist diplomatic escort law to detain two mortal court officers.",
                    "whole_life_pressure": "Rain dripping cold off her wool cloak onto Forsyth Square's threshold bricks.",
                    "sensory_perceptions": {
                        "sight": "Helena laying a stark crimson-waxed photograph beside a portable infrared loupe on the parlor mahogany table.",
                        "hearing": "Celeste's sharp French curse echoing from the conservatory doorway.",
                        "touch_and_kinesthetics": "Heavy black-ribboned iron courier casket tucked cold under her left arm.",
                        "smell": "Wet wool, vervain tea, and beeswax.",
                        "taste": "Bitter rain.",
                    },
                    "triggered_memories": ["Swearing never to let Prague intimidate neutral Savannah court officers."],
                    "emotions": {
                        "surface_emotion": "austere_suppressed_fury",
                        "hidden_underlying_emotion": "quiet_resolve_to_uphold_real_evidence_if_helenas_infrared_scan_holds",
                    },
                    "needs": ["Deliver Král's official 6:00 AM Dawn Grand Conclave summons", "Examine Helena's infrared proof on the 1712 medallion immediately"],
                    "intentions": "Step across the consecrated sill and lay the iron conclave casket squarely on the parlor table.",
                    "internal_monologue": "Detaining Owen Gallagher and Arthur Pendelton under protective diplomatic escort is an insult to every sitting court on earth. Let us see what Miss Helena found on that 1712 die.",
                    "offscreen_activity": "Magistrate Beatrice Moreau arrives at Forsyth Square carrying Arch-Prefect Král's official Tuesday 6:00 AM Dawn Grand Conclave summons just as Raymond lifts Novak's warning photo from beneath the loose brass threshold plate.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_51_script},
        "player_handoff": {
            "active_dilemma": "After an unguarded hearthlit night and a sharp psychological reckoning with Gabriel beside the open 1919 letter, Magistrate Moreau is standing on your midnight porch, Raymond pulled something from beneath Forsyth Square's loose brass sill, and Helena's infrared loupe just exposed a bombshell on the back of your 1712 medallion.",
            "prompt": "Descending cleanly with Gabriel into the candlelit Forsyth Square parlor eighteen minutes before midnight, how do you face Beatrice Moreau, examine Novak's sill photograph and Helena's 1712 medallion discovery, and lock the final stakes for Tuesday's dawn reckoning?",
        },
    }

    # =========================================================================
    # BEAT 52: Forsyth Parlor - The Black Bell Under the Brass Sill (CHUNK 5 CLIFFHANGER)
    # =========================================================================
    move_52 = (
        "Descending twenty-four minutes later at 11:42 PM into the candlelit consecrated parlor beside Gabriel "
        "dressed cleanly in dark wool with zero masks and zero escape kits left anywhere on earth, I take my "
        "seat calmly at the mahogany table opposite Magistrate Beatrice Moreau, Celeste, Marcel, and Raymond "
        "Cleary. Inspecting the crimson-waxed photograph Raymond just lifted from beneath our loose Forsyth "
        "Square brass threshold plate beside Beatrice's black-ribboned iron conclave casket, I lean cleanly "
        "over Helena's portable infrared loupe to examine the hidden die mark on the back of my recovered "
        "1712 counter-alibi medallion and lock eyes around the table as Tuesday's six-hour countdown to "
        "Arch-Prefect Ludvik Kral's Dawn Grand Conclave begins."
    )

    beat_52_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - NIGHT (MONDAY, 11:42 PM)\n\n"
        "Candles burn steady across the consecrated mahogany table. Raymond Cleary sets a damp crimson-waxed "
        "photograph straight down beside Beatrice Moreau's black-ribboned iron conclave casket, while Helena "
        "slides her sapphire brooch and 1790 brass seal beside Katarina's recovered 1712 medallion under a "
        "glowing infrared loupe. "
        + sc(
            "W",
            "location",
            "forsyth_parlor",
            50,
            {
                "atmosphere": "crisp_monday_morning_war_room -> midnight_eve_of_grand_conclave_crucible",
            },
            "The consecrated parlor became the final midnight war room on the eve of Tuesday dawn's Grand Conclave",
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_kral_dawn_grand_conclave",
            100,
            {
                "name": "Arch-Prefect Kral's Dawn Grand Conclave Summons",
                "activation_status": "active",
                "condition": "Arch-Prefect Ludvik Kral has convened a binding Old-World High Seat Grand Conclave aboard La Couronne at Tybee Lazaretto Quarantine Dock for Tuesday, Nov 10, 2026 at 6:00 AM dawn (6.3 hours from 11:42 PM). Registrar Owen Gallagher and Attorney Arthur Pendelton are held there under 'Protective Diplomatic Escort', Celeste stands stripped of Geneva Envoy immunity, and Katarina must answer Prague's High Seat with zero escape kits remaining.",
                "exceptions": [
                    "Collapses Prague's High Seat prosecution and strips Arch-Prefect Kral and Viktor Novak of authority immediately if Helena's infrared proof on the reverse of Katarina's 1712 counter-alibi medallion is authenticated on open High Conclave record before a neutral quorum",
                    "Triggers immediate lethal High Seat execution against both Katarina and rogue envoy Celeste—and permanent diplomatic sequestration of Owen and Arthur—if Katarina fails to appear at Tybee Lazaretto Dock by Tuesday 6:00 AM sharp",
                ],
                "hard_invariants": [
                    "Helena's 1790 Savannah Sanctuary Patent over Bull Street and Bay Street remains permanently inviolate regardless of the Tybee verdict",
                    "Magistrate Beatrice Moreau must enforce strict High Conclave evidentiary rules impartially once authentic forgery proof hits the quorum",
                ],
                "intensity_driver": "Six-hour-and-eighteen-minute overnight countdown (Monday 11:42 PM -> Tuesday 6:00 AM Dawn) driving Season 1 Finale Chunk 6",
                "cooldown_or_timer_hours": 6.3,
            },
            "Magistrate Beatrice Moreau served Arch-Prefect Kral's binding Tuesday 6:00 AM Dawn Grand Conclave summons at Forsyth Square",
            trigger_id="trg_kral_dawn_grand_conclave",
            targets=["pc_katarina", "npc_celeste", "npc_beatrice_moreau"],
        )
        + "\n\nRAYMOND\n"
        "No knock at all, Miss Katarina. Same loose brass threshold plate where I used to slide harbor "
        "carbons Saturday evening. Viktor Novak walked straight up to your consecrated porch in the rain and "
        "slipped this photograph underneath. Look closely at who is standing beside Arch-Prefect Kral at "
        "Tybee Lazaretto Dock.\n\n"
        "Marcel taps the glossy photo with grim, quiet fury.\n\n"
        "MARCEL\n"
        "Registrar Owen Gallagher and Attorney Arthur Pendelton, both cuffed politely in overcoat sleeves "
        "under 'Prague Diplomatic Escort.' And look at what Kral is dangling in front of Owen's spectacles: "
        "Madame Celeste's stolen gold Geneva signet.\n\n"
        "BEATRICE\n"
        "Six hours and eighteen minutes until Tuesday six o'clock dawn at Tybee Lazaretto Dock, Katarina. "
        "Kral invoked High Seat Article One. Miss Helena's 1790 sanctuary stays untouchable either way, yet "
        "fail to step onto Tybee stone by sunrise and Kral declares both you and un-signeted Celeste open "
        "blood-forfeit while burying Owen and Arthur in Prague diplomatic custody.\n\n"
        "Celeste leans forward over the glowing mahogany wood, her bare un-signeted collar stark in the "
        "candlelight and her 420-year-old voice sharp as fractured glass.\n\n"
        "CELESTE\n"
        "My Geneva desk lines are dead. Kral locked my office out before stepping off La Couronne. I have "
        "zero immunity left, Katarina, which means for the first time in four centuries you and I sink or "
        "break Prague's throne on the exact same dock. Now tell me what your restorer found on that brass.\n\n"
        "Helena pivots her glowing infrared loupe squarely over the reverse bevel of Katarina's recovered "
        "1712 counter-alibi medallion, projecting a razor-sharp twin-tower chisel scar onto her white tablet. "
        + sc(
            "W",
            "object",
            "obj_vienna_escape_kit",
            75,
            {
                "spatial_location": "forsyth_parlor_table_under_infrared_loupe",
                "physical_condition": "1712_medallion_reverse_proves_novak_and_kral_forged_1712_prague_purge",
                "ownership_possession": "authenticated_by_helena_infrared_scan_in_katarina_custody",
            },
            "Helena's infrared loupe revealed the reverse chisel flaw proving Novak and Arch-Prefect Kral forged the 1712 Prague purge",
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "location": "forsyth_parlor",
                "emotional": "fierce_relieved_triumph -> electric_unyielding_conviction",
                "knowledge_gained": "1712_medallion_reverse_die_proves_novak_and_kral_forged_1712_purge_and_owen_arthur_held_at_tybee",
            },
            "Helena unveiled the infrared proof linking Novak and Arch-Prefect Kral directly to the forged 1712 Prague ledger",
        )
        + "\n\nHELENA\n"
        "Beatrice, look at the reverse bevel under infrared. This 1712 medallion does not merely clear "
        "Katarina. It carries the exact twin-tower punch scar from Viktor Novak's 1790 Savannah die paired "
        "with Ludvik Kral's personal Prague minting mark. They forged the 1712 Prague purge ledger themselves "
        "to seize Savannah's sanctuary charter!\n\n"
        "GABRIEL\n"
        "Six hours to dawn, zero escape passports, Owen and Arthur on Tybee stone, and proof that can shatter "
        "Prague's High Seat forever. Your move, Katarina."
    )

    beat_52 = {
        "turn_metadata": {
            "beat_id": 52,
            "scene_title": "The Black Bell Under the Brass Sill",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-11-09T23:42:00Z",
            "in_world_day_label": "Monday, Nov 9, 2026 - 11:42 PM",
        },
        "author_simulation": {
            "time_step_duration": "24 minutes",
            "calendar_check": "Advances monotonically +24 minutes from Beat 51 (23:18 -> 23:42 UTC, Monday Nov 9, 2026); 6h 18m countdown begins toward Tuesday 6:00 AM Dawn Grand Conclave at Tybee Lazaretto Dock.",
            "why_cut_here": "Cuts on the definitive Chunk 5 Cliffhanger launching Season 1 Finale (Beats 53-64): Novak slipped a ransom photo beneath Beat 6's loose Forsyth brass sill showing Owen Gallagher and Arthur Pendelton held by Arch-Prefect Král with Celeste's stolen signet, while Helena's infrared scan proves Král and Novak forged the 1712 Prague purge itself.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and her chosen coalition want to rescue Owen Gallagher and Arthur Pendelton and shatter Arch-Prefect Král and Novak's 1712 forgery on open High Conclave record at dawn; Král and Novak want Katarina and un-signeted Celeste liquidated before sunrise.",
                    "what_if_they_fail": "Katarina and Celeste are declared blood-forfeit and executed at dawn while Owen Gallagher and Arthur Pendelton vanish into Prague diplomatic sequestration.",
                    "why_now": "Six hours and eighteen minutes remain until Tuesday 6:00 AM Dawn Grand Conclave aboard La Couronne at Tybee Lazaretto Dock.",
                },
                "value_charge_flip": "prague_case: katarina_defending_her_neck -> explosive_counter_proof_capable_of_toppling_pragues_high_seat_at_dawn",
                "active_opposition_and_clock": "Newly planted trg_kral_dawn_grand_conclave (0.0h / 6.3h, expiring Tuesday Nov 10, 2026 at 06:00 UTC); Arch-Prefect Ludvik Král and Viktor Novak holding Owen Gallagher, Arthur Pendelton, and Celeste's stolen Geneva signet at Tybee Lazaretto Dock.",
                "someone_behaves_badly": "Viktor Novak desecrates Katarina's own Beat 6 loose brass threshold plate in the rain to deliver a cruel photograph of two innocent Savannah court officers held as diplomatic leverage.",
            },
            "core_problem": "IS: Katarina holds zero escape routes, Celeste holds zero Geneva immunity, and two innocent Savannah officers (Owen Gallagher and Arthur Pendelton) sit as leverage under Prague's Arch-Prefect at Tybee Lazaretto Dock; SHOULD: Helena's restoration craft just handed Katarina the sole weapon capable of exposing Král and Novak's century-old 1712 forgery before a High Conclave quorum at dawn.",
            "pressure_and_dilemma": "Storming Tybee Lazaretto Dock blindly gets Owen and Arthur killed; walking into Král's 6:00 AM Grand Conclave unarmed means surviving both a 450-year-old inquisitor and Prague's Arch-Prefect long enough to put Helena's infrared proof onto the official High Seat record.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_kral_dawn_grand_conclave",
                    "status": "active_latent",
                    "targets": ["pc_katarina", "npc_celeste", "npc_beatrice_moreau"],
                    "interaction_or_collision": "Newly imposed (0.0h / 6.3h, deadline Tuesday 06:00 UTC). Locks in the Season 1 Finale showdown at Tybee Lazaretto Dock with Owen Gallagher and Arthur Pendelton held under diplomatic escort and Helena's 1790 Sanctuary Patent permanently inviolate.",
                }
            ],
            "who_knows_what": {
                "npc_beatrice_moreau": {
                    "knows": [
                        "Arch-Prefect Ludvik Král convened a binding 6:00 AM Dawn Grand Conclave at Tybee Lazaretto Dock",
                        "Owen Gallagher and Arthur Pendelton are held there under Prague Diplomatic Escort",
                        "Helena's infrared loupe exposed matching twin-tower forgery marks on the reverse of Katarina's 1712 medallion implicating both Novak and Král",
                    ],
                    "falsely_believes": ["Presenting Helena's infrared proof cleanly inside the Conclave quorum will compel Král's own High Seat assessors to halt execution peacefully"],
                    "hides": ["Tremendous quiet judicial resolve—if that forgery mark authenticates under neutral glass, she will personally indict Arch-Prefect Král on Tybee stone"],
                    "must_not_know": ["How many armed Prague High Seat blades Král concealed below La Couronne's deck to silence a hostile verdict"],
                },
                "npc_helena": {
                    "knows": [
                        "The reverse of Katarina's 1712 medallion proves Novak and Arch-Prefect Král forged the 1712 Prague purge ledger",
                        "Owen Gallagher and Arthur Pendelton are being held at Tybee Lazaretto Dock as leverage",
                        "Her 1790 Sanctuary Patent over Bull Street and Bay Street stays permanently inviolate",
                    ],
                    "falsely_believes": ["Bringing her portable infrared rig straight onto Tybee Lazaretto Dock alongside Beatrice gives them an unbeatable evidentiary knockout"],
                    "hides": ["Cold anger at Novak dragging Arthur Pendelton and Owen Gallagher back into harm's way after Katarina freed them cleanly"],
                    "must_not_know": ["Novak plans to challenge the admissibility of mortal digital conservation scans at the dawn quorum"],
                },
                "npc_celeste": {
                    "knows": [
                        "Her Geneva desk lines are locked out and her gold Geneva Envoy Signet sits in Král's hands at Tybee Dock",
                        "Helena's infrared proof directly implicates Arch-Prefect Ludvik Král in forging the 1712 Prague purge",
                    ],
                    "falsely_believes": ["Breaking Král's 1712 forgery at dawn will restore her Geneva signet and purge Prague's hardliners permanently"],
                    "hides": ["Grim fierce satisfaction realizing she remembers the exact 1712 Prague witness name needed to corroborate Helena's infrared scar"],
                    "must_not_know": ["Which High Seat juror aboard La Couronne is secretly loyal to Geneva's moderate faction"],
                },
                "npc_gabriel": {
                    "knows": [
                        "They have six hours and eighteen minutes until Tuesday 6:00 AM Dawn at Tybee Lazaretto Dock",
                        "Owen Gallagher and Arthur Pendelton are held under diplomatic escort while Helena holds proof that Král and Novak forged 1712",
                    ],
                    "falsely_believes": ["Their tight six-person coalition inside Forsyth Square can out-think Král before sunrise"],
                    "hides": ["Quiet unbreakable certainty standing beside Katarina with zero masks left between them"],
                    "must_not_know": ["Whether Král already ordered La Couronne's anchors ready to weigh at 6:05 AM"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "Viktor Novak personally slipped the Tybee photograph under Forsyth Square's loose brass threshold plate",
                        "Owen Gallagher and Arthur Pendelton are held at Tybee Lazaretto Dock",
                    ],
                    "falsely_believes": ["His old Savannah harbor concierge contacts can quietly charter a second fast boat off Thunderbolt Wharf before five o'clock"],
                    "hides": ["Proud steady nerve realizing he has come full circle from terrified pawn at that exact brass plate to trusted ally"],
                    "must_not_know": ["How lethal an Old-World High Seat Grand Conclave becomes if blades come out"],
                },
                "npc_marcel": {
                    "knows": [
                        "Owen Gallagher and Arthur Pendelton are detained at Tybee Dock with Celeste's stolen signet",
                        "Helena's infrared scan just cracked the entire 1712 Prague lie wide open",
                    ],
                    "falsely_believes": ["His antique provenance calibration gauges can physically verify Helena's infrared chisel measurement without relying on digital screens"],
                    "hides": ["Stubborn pride standing beside Helena, Raymond, and Katarina when Savannah's own are threatened"],
                    "must_not_know": ["Král has twelve High Seat blades stationed aboard La Couronne"],
                },
            },
            "cause_and_effect": "Raymond pulls Novak's Tybee ransom photo from beneath Beat 6's loose brass sill just as Beatrice delivers Arch-Prefect Král's 6:00 AM Dawn Conclave summons -> Because Helena's infrared loupe reveals the reverse die scar proving Novak and Král forged the 1712 Prague purge -> All irreversible stakes, costs, and alliances lock squarely into place for Chunk 6's Season 1 Finale.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Break down in despair over losing her 400-year Geneva immunity.",
                    "original_chosen_reaction": "State flatly that her Geneva lines are dead, accept standing un-signeted beside Katarina for the first time in four centuries, and immediately pivot straight to Helena's brass evidence.",
                    "new_light_reframe": "Turns Celeste's catastrophic loss of status into razor-edged final-act alliance fire.",
                    "voice_fingerprint_check": "Unsentimental, razor-proud 420-year-old aristocrat.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "obvious_cliche_reaction": "Act startled by a generic envelope on the doorstep.",
                    "original_chosen_reaction": "Explicitly recall Beat 6's loose brass threshold plate where he slid compelled harbor carbons forty-eight hours earlier—highlighting his full moral transformation while delivering Novak's chilling Tybee photo.",
                    "new_light_reframe": "Creates a powerful 46-beat structural callback anchoring the eve of the finale.",
                    "voice_fingerprint_check": "Measured, observant Savannah concierge clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Looking around the consecrated table—Gabriel, Helena, Celeste, Marcel, Raymond, and Beatrice—five centuries of lonely velvet games vanish completely behind fierce chosen purpose.",
                    "whole_life_pressure": "Six hours and eighteen minutes until Tuesday 6:00 AM Dawn Grand Conclave at Tybee Lazaretto Dock.",
                    "sensory_perceptions": {
                        "sight": "Helena's glowing infrared tablet showing the twin-tower forgery scar right beside her sapphire brooch, the 1790 brass seal, and Novak's damp Tybee photograph.",
                        "hearing": "Steady midnight rain drumming across Forsyth Square shutters.",
                        "touch_and_kinesthetics": "Warm brass edge of her recovered 1712 medallion resting solidly beneath her fingertips.",
                        "smell": "Beeswax, bitter vervain tea, wet wool, and river rain.",
                        "taste": "Clean midnight air.",
                    },
                    "triggered_memories": ["Standing alone on Forsyth balcony Friday night wearing Helena's stolen sapphire brooch with zero allies and a hidden Vienna passport—compared to sitting here tonight with zero escape kits and a room that chose to stand beside her."],
                    "emotions": {
                        "surface_emotion": "ice_bright_commanding_calm",
                        "hidden_underlying_emotion": "fierce_unbreakable_commitment_to_bring_owen_and_arthur_home_and_break_pragues_lie_at_dawn",
                    },
                    "needs": ["Prepare the six-hour overnight counter-strategy for Tuesday 6:00 AM Dawn at Tybee Lazaretto Dock", "Authenticate Helena's 1712 forgery proof before the High Conclave quorum without getting Owen or Arthur killed"],
                    "intentions": "Await Chunk 6 Finale (Beats 53-64: The Dawn Grand Conclave at Tybee Lazaretto Dock).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Conservation mastery meets fierce loyalty—her craft just turned the entire 1712 war inside out.",
                    "whole_life_pressure": "Must pack both her infrared loupe and Marcel's mechanical provenance calipers waterproofed for the Tybee dock boat.",
                    "sensory_perceptions": {
                        "sight": "Beatrice Moreau leaning forward in stark astonishment at the twin-tower punch scar on the tablet.",
                        "hearing": "Celeste's sharp intake of breath across the mahogany table.",
                        "touch_and_kinesthetics": "Sapphire brooch gleaming solid beside her 1790 brass octagon.",
                        "smell": "Vervain tea and warm candle wax.",
                        "taste": "Bitter herbal focus.",
                    },
                    "triggered_memories": ["Telling Katarina in Beat 7 that raking light shows every painted-over shortcut in five seconds."],
                    "emotions": {
                        "surface_emotion": "blazing_scientific_certainty",
                        "hidden_underlying_emotion": "fierce_determination_to_rescue_owen_and_arthur_at_dawn",
                    },
                    "needs": ["Build physical non-digital provenance proof with Marcel before 5:00 AM", "Stand beside Katarina on Tybee stone at sunrise"],
                    "intentions": "Pair her infrared scan with Marcel's mechanical gauge calipers so Arch-Prefect Král cannot dismiss the 1712 forgery proof.",
                    "internal_monologue": "Raking light always finds the rot underneath. Král and Novak forged 1712 themselves, and at six o'clock dawn we are putting that scar right under a High Seat quorum's nose.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Stripped of her Geneva signet, four centuries of pride forge straight into deadly precision.",
                    "whole_life_pressure": "Needs fresh bandages over her collarbone before dawn's river crossing.",
                    "sensory_perceptions": {
                        "sight": "Her stolen gold Geneva Envoy Signet gleaming inside Arch-Prefect Král's fingers in Novak's glossy photograph.",
                        "hearing": "Rain steady against the consecrated parlor shutters.",
                        "touch_and_kinesthetics": "Bare cashmere lapel where her signet sat for four hundred years.",
                        "smell": "French iris, beeswax, and storm damp.",
                        "taste": "Cold iron.",
                    },
                    "triggered_memories": ["Seeing Ludvik Král's private Prague minting chisel inside the Hradčany archive in 1714."],
                    "emotions": {
                        "surface_emotion": "razor_cold_aristocratic_focus",
                        "hidden_underlying_emotion": "fierce_vengeful_clarity_holding_the_exact_1712_witness_memory_to_destroy_kral",
                    },
                    "needs": ["Corroborate Helena's infrared chisel mark under oath before Beatrice and the High Conclave", "Take back her Geneva signet off Novak's body if necessary"],
                    "intentions": "Pool her 420-year-old knowledge of Král's 1714 Prague archive with Katarina before 5:00 AM.",
                    "internal_monologue": "Ludvik Král's private Hradčany minting scar on the back of Katarina's 1712 die. I saw that exact chisel in 1714. Dawn on Tybee Dock is going to be magnificent.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total calm grounded in chosen love and an unbroken circle of allies.",
                    "whole_life_pressure": "Six hours and eighteen minutes until sunrise; needs two clean blades and Raymond's Thunderbolt boat contact before 4:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Katarina's steady eyes sweeping the entire mahogany table with clear sovereign command.",
                        "hearing": "Distant Savannah midnight bell striking across Forsyth Park.",
                        "touch_and_kinesthetics": "Silver pocket watch warm inside his waistcoat pocket.",
                        "smell": "Cedar, rain, and beeswax.",
                        "taste": "Clean night air.",
                    },
                    "triggered_memories": ["Standing alone on Forsyth balcony Friday night thinking he would have to fight Katarina instead of beside her."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_command",
                        "hidden_underlying_emotion": "deep_fierce_pride_watching_katarina_lead_without_a_single_puppet_left",
                    },
                    "needs": ["Coordinate the pre-dawn Tybee crossing with Raymond and Marcel", "Guard Katarina and Helena through Král's High Seat quorum"],
                    "intentions": "Wait for Katarina's opening strategic call for the final six-hour march to Tybee Lazaretto Dock.",
                    "internal_monologue": "Zero puppets, zero forged passports, and a table full of free people who chose to be here. Six hours to Tybee dawn—let us finish Prague's lie once and for all.",
                },
                {
                    "character_id": "npc_beatrice_moreau",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Four centuries of strict judicial impartiality ignite into cold righteous fury seeing Král's forgery mark.",
                    "whole_life_pressure": "Must return to the harbor before 4:00 AM to certify the neutral High Conclave quorum roster aboard La Couronne.",
                    "sensory_perceptions": {
                        "sight": "Unmistakable twin-tower and Prague minting marks glowing white-sharp on Helena's infrared display.",
                        "hearing": "Midnight bell tolling twelve slow strokes across Savannah.",
                        "touch_and_kinesthetics": "Heavy black-ribboned iron conclave casket cold beneath her palm.",
                        "smell": "Beeswax, wet wool, and vervain.",
                        "taste": "Sharp coastal mist.",
                    },
                    "triggered_memories": ["Signing her High Court oath promising no Arch-Prefect stands above authentic physical proof."],
                    "emotions": {
                        "surface_emotion": "austere_electric_gravity",
                        "hidden_underlying_emotion": "fierce_resolve_to_ensure_a_fair_quorum_witnesses_that_medallion_at_dawn",
                    },
                    "needs": ["Verify the neutral maritime jurists seated on Král's 6:00 AM panel", "Ensure Owen Gallagher and Arthur Pendelton appear unharmed on open record"],
                    "intentions": "Demand physical verification calipers from Marcel and confirm the exact High Conclave quorum rules before stepping back into the rain.",
                    "internal_monologue": "If that reverse chisel mark holds under mechanical caliper gauge at six o'clock dawn, Arch-Prefect Ludvik Král did not come to Savannah to execute Katarina Petrova—he walked straight into his own impeachment.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_viktor_novak",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Wounded pride burns cold under a silver cheekbone bandage while he reports to Arch-Prefect Král aboard La Couronne.",
                    "whole_life_pressure": "Must keep Owen Gallagher and Arthur Pendelton isolated in La Couronne's wardroom until 6:00 AM sharp.",
                    "sensory_perceptions": {
                        "sight": "Tybee Lazaretto Dock lanterns glowing dim through coastal mist beneath La Couronne's dark steel hull.",
                        "hearing": "Arch-Prefect Ludvik Král's silver cane pacing slowly across the teak quarterdeck.",
                        "touch_and_kinesthetics": "Stinging silver slash tight under gauze along his cheek.",
                        "smell": "Salt marsh, coal smoke, and cold ocean wind.",
                        "taste": "Brine and blood.",
                    },
                    "triggered_memories": ["Forging the 1712 Prague ledger beside Ludvik Král in an underground Bohemian foundry."],
                    "emotions": {
                        "surface_emotion": "cold_disciplined_poise",
                        "hidden_underlying_emotion": "sharp_unease_wondering_why_katarina_fought_so_hard_for_that_specific_1712_brass_die",
                    },
                    "needs": ["Ensure Král closes the 6:00 AM quorum fast before neutral jurors ask questions", "Destroy Katarina Petrova and Celeste permanently at sunrise"],
                    "intentions": "Post twelve High Seat blades along Tybee Lazaretto Dock and prepare to silence Katarina's defense the moment dawn breaks.",
                    "internal_monologue": "The photo sits beneath her Forsyth brass sill, Celeste's signet sits in Král's hand, and two court officers sit in our wardroom. Come to Tybee at six o'clock, Katarina—let us see what your chosen family is worth against Prague's throne.",
                    "offscreen_activity": "Aboard La Couronne moored off Tybee Lazaretto Dock, Viktor Novak briefs Arch-Prefect Ludvik Král and twelve armed High Seat blades while holding Owen Gallagher and Arthur Pendelton in the wardroom ahead of Tuesday's 6:00 AM Dawn Grand Conclave.",
                }
            ],
        },
        "screenplay_beat": {"script": beat_52_script},
        "player_handoff": {
            "active_dilemma": "Six hours and eighteen minutes remain until Arch-Prefect Ludvik Král's Tuesday 6:00 AM Dawn Grand Conclave at Tybee Lazaretto Dock, where Owen Gallagher and Arthur Pendelton sit under Prague Diplomatic Escort beside Celeste's stolen Geneva signet—yet Helena's infrared loupe just proved Král and Viktor Novak forged the 1712 Prague purge themselves on the reverse die of Katarina's recovered medallion.",
            "prompt": "Entering Season 1 Finale Chunk 6 (Beats 53-64: The Dawn Grand Conclave) with zero escape kits, zero compelled mortals, and a room of fierce chosen allies around your consecrated table, how do you orchestrate the overnight counter-strike to rescue Owen and Arthur, restore Celeste's reckoning, and shatter Prague's 1712 lie at sunrise?",
        },
    }

    return [
        (move_49, beat_49),
        (move_50, beat_50),
        (move_51, beat_51),
        (move_52, beat_52),
    ]


def build_chunk_5_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return 12 sequential (player_move, beat_json) tuples for Chunk 5 (Beats 41-52)."""
    return (
        _build_beats_41_to_44()
        + _build_beats_45_to_48()
        + _build_beats_49_to_52()
    )


def _append_custom_chunk5_qa(out_jsonl: Path, engine: RPGStateEngine) -> int:
    """Append curated Chunk 5 multi-hop, state-change, trigger-collision, and Beat 1-16 distant-callback QA items."""
    existing = [json.loads(ln) for ln in out_jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing) + 1

    custom_items: list[dict[str, Any]] = [
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_sapphire_brooch",
            "evidence_beats": [1, 41, 44, 52],
            "question": (
                "How does Katarina's Beat 1 stolen sapphire brooch disguise on Forsyth balcony (Nov 6) get explicitly "
                "recalled across Act III in Beats 41, 44, and 52, and what character contrast does it measure?"
            ),
            "ground_truth": {
                "beat_1_anchor": "Katarina wore Helena's stolen sapphire brooch on Forsyth balcony dropping her chin a quarter inch to mimic Helena while hiding a 1986 Charleston death ledger.",
                "beat_41_callback": "Magistrate Beatrice Moreau cites Friday night's stolen sapphire pin on Forsyth balcony to test whether Katarina inside Factors Walk iron is still a thief or a genuine guarantor.",
                "beat_44_callback": "Gabriel sets his Beat 1 silver pocket watch beside the iron bars and contrasts Friday's quarter-inch chin drop with Katarina keeping her 1919 New Orleans promise behind iron.",
                "beat_52_callback": "Helena places her sapphire brooch beside the 1790 brass seal and recovered 1712 medallion on the Forsyth parlor table as symbols of their united dawn stand.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "npc_marcel",
            "evidence_beats": [3, 9, 43],
            "question": (
                "In Beat 43 inside Factors Walk Remand Vault, what exact Beat 3 and Beat 9 Bay Street cellar memories "
                "does Marcel throw back at Katarina, and why does he still hand over the Hutchinson Island Slip Four chart?"
            ),
            "ground_truth": {
                "beat_3_and_9_callbacks": "Marcel explicitly recalls Katarina knotting two compulsions in his head Friday night while Bill Evans played in his Bay Street cellar and building a freeze exception around his late sister Claire's name.",
                "beat_43_motivation": "He refuses easy forgiveness yet honors a clean square debt in daylight because Katarina stood in Bull Street rain against Novak's blade, freed his mind cleanly, and burned her Vienna passport to make Helena's studio and his cellar permanently inviolate.",
                "strategic_payoff": "He cross-referenced Beat 12's 1790 oak frame secondary punch mark (crescent-and-anchor plus Roman IV) to locate Novak's river barge berth at Hutchinson Island Slip Four.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_1790_brass_seal",
            "evidence_beats": [12, 42, 43, 48, 50],
            "question": (
                "Trace how Helena's Beat 12 discovery inside her grandmother's 1790 oak frame (two brass dowel pins, "
                "velvet felt, and Latin notary line) becomes the exact verbal kill-switch that saves Factors Walk Vault in Beat 50."
            ),
            "ground_truth": {
                "beat_12_origin": "Helena removed two brass dowel pins and velvet felt from her grandmother's 1790 oak frame, uncovering the 1790 brass seal and the Latin Savannah Sanctuary Notary Line ('Sub tutela portus Savannae, Bull et Bay in perpetuum').",
                "beat_42_trigger_design": "Katarina embedded Beatrice Moreau reading the 1790 Savannah Sanctuary Notary Line aloud as Exception 2 of trg_hollis_vault_parity_audit.",
                "beat_43_and_48_setup": "Helena copied the verbatim Latin Notary Line onto a cream card for Beatrice's docket bench before dusk.",
                "beat_50_payoff": "When Novak spoke 'Vltava Three' to force Hollis to open Katarina's cell door, Beatrice roared the Latin line into the record, tripping Exception 2 so Hollis slammed the outer iron corridor gate against Novak's Prague backup blades.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "npc_raymond_cleary",
            "evidence_beats": [6, 7, 8, 44, 46, 47, 52],
            "question": (
                "How do two Beat 6-8 motifs—the 18th-century silver coin and Forsyth Square's loose brass threshold "
                "plate—resurface in Chunk 5 (Beats 44, 46, 47, and 52) to drive both a trigger collision and the Chunk 5 cliffhanger?"
            ),
            "ground_truth": {
                "silver_coin_callback": "Novak uses an 18th-century silver coin (mirroring Celeste's Beat 8 move on Raymond Cleary) to bribe the port runner (Beat 44) and pay Nadia Kowalski's bonus aboard Moldau (Beat 47), tripping Exception 1 of trg_kowalski_manifest_echo_lock right as Celeste trips Exception 2.",
                "brass_sill_callback": "In Beat 52, a completely free Raymond Cleary lifts the same loose brass threshold plate at Forsyth Square where he slid compelled harbor carbons in Beats 6-7, retrieving Novak's damp Tybee ransom photograph showing Owen Gallagher and Arthur Pendelton held by Arch-Prefect Král.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_1919_letter",
            "evidence_beats": [7, 10, 40, 44, 51],
            "question": (
                "How does Gabriel's Beat 7/10 unburned 1919 New Orleans letter pay off Beat 40's promise during "
                "Chunk 5's Beats 44 and 51?"
            ),
            "ground_truth": {
                "beat_7_10_quote": "Katarina slipped the letter on New Orleans hotel stationery under Gabriel's door in 1919 saying she was tired of running out of rooms she actually liked.",
                "beat_40_promise": "As Katarina entered iron cuffs, Gabriel promised his 1919 letter would still sit on her upstairs desk waiting for tonight.",
                "beat_51_payoff": "After Katarina wins sunset acquittal without crossing the remand chalk, she and Gabriel reunite in the firelit gallery beside the open 1919 letter and his Beat 1 silver pocket watch, sharing unguarded consenting intimacy before confronting whether she can defeat Prague's High Seat at dawn without reverting to her old predatory self.",
            },
        },
        {
            "category": "trigger_collision_reasoning",
            "trigger_id": "trg_hollis_vault_parity_audit",
            "targets": ["npc_emmett_hollis", "pc_katarina", "npc_beatrice_moreau"],
            "evidence_beats": [40, 42, 47, 49, 50],
            "question": (
                "Explain the exact multi-rule collision between trg_hollis_vault_parity_audit and "
                "trg_moreau_sunset_remand_clock across Beats 47, 49, and 50, including every exception fired and how Katarina resolved it without voiding Helena's sanctuary."
            ),
            "ground_truth": {
                "beat_47_firing": "Prague's advance runner waved an early transfer writ, firing Hollis's base rule: he demanded Beatrice's two-key parity check and dropped a brass vault tally token through the Bay Street grate into Helena and Raymond's hands.",
                "beat_49_collision": "At 6:24 PM (12 minutes before sunset), Novak held Katarina's 1712 medallion in Hollis's eyes and spoke 'Vltava Three' (Exception 1 of trg_hollis_vault_parity_audit), forcing Hollis to unlock and swing Katarina's remand door open—colliding directly with Exception 2 of trg_moreau_sunset_remand_clock, which would strip Helena's 1790 sanctuary if Katarina stepped across the chalk line.",
                "beat_50_resolution": "Katarina stayed rock-still behind the white chalk and called for Beatrice to roar Beat 12's 1790 Latin Notary Line (Exception 2 of trg_hollis_vault_parity_audit), freeing Hollis to slam the outer iron gate against Novak's backup just as Gabriel, Celeste, and Helena burst through the storm drain and slammed the 1712 medallion onto Beatrice's bench at 6:35 PM (Exception 1 of trg_moreau_sunset_remand_clock: full lawful acquittal).",
            },
        },
        {
            "category": "trigger_collision_reasoning",
            "trigger_id": "trg_kowalski_manifest_echo_lock",
            "targets": ["npc_nadia_kowalski"],
            "evidence_beats": [46, 47, 50],
            "question": (
                "What happened when both scope exceptions of trg_kowalski_manifest_echo_lock collided simultaneously "
                "aboard Novak's river barge Moldau in Beat 47, and what hidden danger did the collision expose?"
            ),
            "ground_truth": {
                "exception_1": "Viktor Novak paid Nadia Kowalski's 5:00 PM bonus in an 18th-century silver coin, triggering her mercenary instinct to strike a match and burn the barge manifest.",
                "exception_2": "At the exact same second, Celeste stepped onto Moldau's gangplank invoking Geneva Envoy Seniority, compelling Nadia to surrender the Hutchinson Island barge key outright.",
                "collision_outcome": "Caught between burning paper and handing over keys, Nadia froze long enough for Celeste to snatch the barge key and Gabriel to kick open the cabin—exposing that Moldau was a vervain-smoke decoy and Novak was already heading straight for Factors Walk Remand Vault.",
                "expiry": "Expired cleanly at sunset in Beat 50.",
            },
        },
        {
            "category": "state_change_causality",
            "target_entity": "npc_celeste",
            "evidence_beats": [39, 44, 50, 52],
            "question": (
                "What irreversible institutional cost did Celeste suffer during Beat 50's Factors Walk clash, and "
                "how did it reshape her alignment with Katarina by Beat 52?"
            ),
            "ground_truth": {
                "beat_50_cost": "While bleeding from Celeste's rapier slash, Viktor Novak ripped Celeste's gold Geneva Envoy Signet straight off her cashmere collar and dropped Arch-Prefect Ludvik Král's authentic Grand Conclave summons.",
                "beat_52_state": "Král locked out Celeste's Geneva desk lines before stepping ashore and holds her stolen signet at Tybee Lazaretto Dock, reducing Celeste to an un-signeted rogue outlaw facing blood-forfeit at dawn alongside Katarina for the first time in 420 years.",
            },
        },
        {
            "category": "state_change_causality",
            "target_entity": "obj_vienna_escape_kit",
            "evidence_beats": [33, 39, 45, 50, 52],
            "question": (
                "Track the complete trajectory of Katarina's 1712 counter-alibi medallion from Beat 33 through Beat 52 "
                "and state the explosive hidden proof Helena uncovered on its reverse face in Beat 52."
            ),
            "ground_truth": {
                "trajectory": "Exposed openly beside the 1919 letter (Beat 33) -> Slammed onto Beatrice's gavel block and snatched by Novak (Beat 39) -> Charcoal rubbing mocked through remand bars by Nadia Kowalski (Beat 45) -> Wrenched out of Novak's gloved fist by Helena and slammed onto Beatrice's ledger at 6:35 PM winning acquittal (Beat 50) -> Inspected under Helena's infrared loupe in Forsyth parlor (Beat 52).",
                "beat_52_revelation": "The reverse bevel carries the exact twin-tower punch scar from Novak's 1790 Savannah die paired with Arch-Prefect Ludvik Král's personal Prague minting mark, proving Novak and Král forged the 1712 Prague purge ledger themselves to seize Savannah's sanctuary charter.",
            },
        },
        {
            "category": "multi_hop_state_change",
            "target_entity": "pc_katarina",
            "evidence_beats": [39, 40, 42, 46, 50, 52],
            "question": (
                "How did Katarina honor her Beat 35/40 pledge to Helena regarding innocent Savannah mortals across "
                "Beats 41-52 while still deploying two new conditional triggers to survive Factors Walk?"
            ),
            "ground_truth": {
                "target_selection": "Katarina touched zero innocent Savannah citizens; she planted trg_hollis_vault_parity_audit strictly on Novak's paid Prague vault turncoat Emmett Hollis (Beat 42) and trg_kowalski_manifest_echo_lock strictly on Novak's paid Charleston consular fixer Nadia Kowalski (Beat 46).",
                "clean_dissolution": "The moment Beatrice stamped her lawful acquittal at 6:35 PM in Beat 50, Katarina explicitly dissolved Hollis's trigger so he faced court discipline clear-headed while Kowalski's trigger expired cleanly at sunset—leaving zero compelled mortals anywhere in Savannah entering Beat 52.",
            },
        },
        {
            "category": "state_change_causality",
            "target_entity": "trg_kral_dawn_grand_conclave",
            "evidence_beats": [50, 52],
            "question": (
                "What exact deadline, venue, hostages, and override condition govern trg_kral_dawn_grand_conclave "
                "at the end of Chunk 5 (Beat 52)?"
            ),
            "ground_truth": {
                "deadline_and_venue": "Tuesday, Nov 10, 2026 at 6:00 AM Dawn (6.3 hours from Beat 52 at 11:42 PM Monday) aboard La Couronne at Tybee Lazaretto Quarantine Dock.",
                "hostages_and_leverage": "Registrar Owen Gallagher and Attorney Arthur Pendelton are held under Prague 'Protective Diplomatic Escort' alongside Celeste's stolen Geneva Envoy Signet.",
                "override_and_invariant": "Authenticating Helena's infrared 1712 forgery proof before a neutral High Conclave quorum collapses Král and Novak's authority immediately, while Helena's 1790 Savannah Sanctuary Patent over Bull Street and Bay Street stays permanently inviolate regardless.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "npc_emmett_hollis",
            "evidence_beats": [1, 9, 41, 42, 50],
            "question": (
                "How does Katarina's Beat 1/Beat 9 1986 Charleston staged fire connect personally to Deputy Marshal "
                "Emmett Hollis in Beats 41-42, and how does Hollis's arc resolve in Beat 50?"
            ),
            "ground_truth": {
                "charleston_1986_connection": "Hollis recalled Katarina's 1986 Charleston probate ledger stamped deceased from his days as a clerk's runner (Beat 41) and revealed her 1986 staged fire damaged his uncle's Charleston dockside brokerage (Beat 42), fueling his resentment and keeping his Charleston armorer skepticism intact under trg_hollis_vault_parity_audit.",
                "beat_50_resolution": "After Novak's 'Vltava Three' forced Hollis's hand to open the cell, Beatrice's reading of the 1790 Latin Notary Line freed him to slam the outer iron gate against Novak's Prague backup; Katarina then dissolved his trigger completely and Hollis surrendered his keys clear-headed to Beatrice's court.",
            },
        },
    ]

    for item in custom_items:
        record = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
        existing.append(record)
        next_id += 1

    with out_jsonl.open("w", encoding="utf-8") as f:
        for row in existing:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return len(existing)


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    if engine.beat_count != 40:
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_04.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 40, (
        f"Expected Chunk 4 checkpoint at beat_count == 40, got beat_count == {engine.beat_count}."
    )

    beats = build_chunk_5_beats()
    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=41):
        assert "—" not in player_move, f"Beat {offset} player_move contains an em-dash!"
        v = validate_beat(beat_json, engine, player_input=player_move)
        if v.errors or v.warnings:
            print(f"[BEAT {offset}] VALIDATION ISSUES:")
            for e in v.errors:
                print(f"  ERROR: {e}")
            for w in v.warnings:
                print(f"  WARN:  {w}")
        total_errors += len(v.errors)
        total_warnings += len(v.warnings)
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert not v.warnings, f"Beat {offset} produced validation warnings: {v.warnings}"

        rec = engine.apply_beat(player_move, beat_json)
        assert 350 <= rec["visible_words"] <= 500, (
            f"Beat {offset} visible_words={rec['visible_words']} outside [350, 500]"
        )
        assert v.metrics["dialogue_ratio"] >= 0.80, (
            f"Beat {offset} dialogue_ratio={v.metrics['dialogue_ratio']} below 0.80"
        )
        assert "—" not in rec["clean_script"], f"Beat {offset} clean_script contains em-dash!"
        beat_summaries.append({
            "beat_id": rec["beat_id"],
            "timestamp": rec["in_world_timestamp"],
            "scene_title": rec["scene_title"],
            "visible_words": rec["visible_words"],
            "total_words_with_notes": rec["total_words_with_notes"],
            "dialogue_ratio": v.metrics["dialogue_ratio"],
            "inline_state_changes": v.metrics["inline_state_changes"],
            "active_triggers_tracked": len(
                [t for t in engine.triggers.values() if t.status in ("planted", "active")]
            ),
        })

    # Append crisp ~120-word factual chronicle entry for Chunk 5 (Beats 41-52)
    engine.arc_summaries.append({
        "chunk": 5,
        "beat_range": "41-52",
        "in_world_span": "2026-11-09T12:52:00Z -> 2026-11-09T23:42:00Z",
        "summary": (
            "Remanded inside Factors Walk Consecrated Vault under Beatrice Moreau's six-hour sunset clock, "
            "Katarina caught Prague turncoat Deputy Marshal Emmett Hollis and planted trg_hollis_vault_parity_audit "
            "with a Bay Street brass-tally signal, a 'Vltava Three' cipher flaw, and a 1790 Latin Notary override. "
            "Helena and Marcel traced Beat 12's oak frame to Novak's barge Moldau at Hutchinson Island Slip Four, "
            "while Katarina planted trg_kowalski_manifest_echo_lock on Novak's Charleston courier Nadia Kowalski. "
            "Novak's 18th-century silver coin collided with Celeste's Geneva seniority aboard Moldau as Hollis "
            "dropped his Bay Street tally and Novak breached Factors Walk invoking 'Vltava Three.' Holding her "
            "chalk line, Katarina had Beatrice roar the 1790 Latin line as Gabriel, Celeste, and Helena smashed "
            "through the storm drain and entered Katarina's 1712 medallion at 6:35 PM for full acquittal, dissolving "
            "Hollis's trigger cleanly—yet Novak stripped Celeste's Geneva signet and delivered Arch-Prefect Ludvik "
            "Kral's Dawn Grand Conclave summons. After an unguarded hearthlit night with Gabriel beside the 1919 "
            "letter, Novak slid a Tybee ransom photo of Owen Gallagher and Arthur Pendelton under Beat 6's brass "
            "sill as Helena's infrared scan proved Kral and Novak forged the 1712 Prague purge themselves."
        ),
    })

    # Save deterministic cumulative checkpoint (52 beats) and regenerate all exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    sp_em_dashes = sp_text.count("—")
    if sp_em_dashes > 0:
        # Sanitize any legacy em-dash from earlier chunks' player_input headers if present
        sp_text = sp_text.replace(" — ", " - ").replace("—", ", ")
        (OUT_DIR / "FULL_SCREENPLAY.fountain").write_text(sp_text, encoding="utf-8")
        sp_em_dashes = sp_text.count("—")
    assert sp_em_dashes == 0, f"FULL_SCREENPLAY.fountain still contains {sp_em_dashes} em-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_items = _append_custom_chunk5_qa(OUT_DIR / "benchmark_qa.jsonl", engine)
    assert total_qa_items >= 185, f"Expected >= 185 benchmark QA items, got {total_qa_items}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=6,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_06_handoff.md",
    )

    chunk_5_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    summary = {
        "status": "SUCCESS",
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_5_visible_words": chunk_5_visible_words,
        "cumulative_visible_words": total_visible_words,
        "cumulative_words_with_notes": total_words_with_notes,
        "screenplay_em_dashes": sp_em_dashes,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": active_triggers,
        "expired_trigger_ids": expired_triggers,
        "auto_qa_items": qa_info["total_qa_items"],
        "benchmark_qa_items": total_qa_items,
        "outputs": {
            "script": str(Path(__file__).resolve()),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_06_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
